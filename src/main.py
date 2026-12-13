"""Apify Actor entry point for SEC Form D Startup Funding & Executive Leads API."""
from __future__ import annotations

import asyncio
import datetime as dt
from typing import Any

import httpx
from apify import Actor

from .parser import build_xml_url, matches_filters, parse_form_d_xml

EFTS_URL = "https://efts.sec.gov/LATEST/search-index"
HEADERS = {
    "User-Agent": "VimplementSecFormDAPI/1.0 (victor.berg@vimplement.com)",
    "Accept": "application/json, application/xml, */*",
}
SEEN_KEY = "SEEN_ACCESSION_NUMBERS"


async def _search_efts(
    client: httpx.AsyncClient,
    *,
    query: str,
    start_date: str,
    end_date: str,
    forms: str,
    target_hits: int,
) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    page_size = min(100, max(25, target_hits))
    max_pages = min(5, (target_hits // page_size) + 2)

    for page in range(max_pages):
        params: dict[str, Any] = {
            "forms": forms,
            "dateRange": "custom",
            "startdt": start_date,
            "enddt": end_date,
            "from": page * page_size,
            "size": page_size,
        }
        if query:
            params["q"] = query
        try:
            r = await client.get(EFTS_URL, params=params, timeout=20.0)
            r.raise_for_status()
            payload = r.json()
        except Exception as exc:
            Actor.log.warning(f"SEC EFTS search error (page={page}): {exc}")
            break

        batch = (payload.get("hits") or {}).get("hits") or []
        if not batch:
            break
        hits.extend(batch)
        if len(batch) < page_size or len(hits) >= target_hits:
            break

    return hits


async def _fetch_and_parse(
    client: httpx.AsyncClient,
    sem: asyncio.Semaphore,
    hit: dict[str, Any],
) -> dict[str, Any] | None:
    src = hit.get("_source") or {}
    adsh = str(src.get("adsh") or "").strip()
    ciks = src.get("ciks") or []
    cik = str(ciks[0]) if ciks else ""
    xml_url = build_xml_url(cik, adsh)
    if not xml_url:
        return None
    async with sem:
        await asyncio.sleep(0.12)  # stay comfortably under SEC EDGAR's 10 req/s ceiling
        try:
            r = await client.get(xml_url, timeout=18.0)
            if r.status_code != 200:
                return None
            return parse_form_d_xml(
                r.text,
                accession_number=adsh,
                file_date=str(src.get("file_date") or "").strip() or None,
                sec_url=xml_url,
            )
        except Exception as exc:
            Actor.log.debug(f"XML parse skipped for {adsh}: {exc}")
            return None


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        query = str(inp.get("query") or "").strip()
        days_back = max(1, min(90, int(inp.get("daysBack", 7))))
        states = [str(s).strip().upper() for s in (inp.get("states") or []) if str(s).strip()]
        industry_groups = [str(g).strip() for g in (inp.get("industryGroups") or []) if str(g).strip()]
        exclude_pooled = bool(inp.get("excludePooledFunds", True))
        min_amount_sold = max(0.0, float(inp.get("minAmountSoldUsd", 0) or 0))
        include_amendments = bool(inp.get("includeAmendments", False))
        only_new = bool(inp.get("onlyNew", False))
        state_store_name = str(inp.get("stateStoreName") or "sec-form-d-seen").strip() or "sec-form-d-seen"
        max_results = max(1, min(300, int(inp.get("maxResults", 25))))
        max_concurrency = max(1, min(5, int(inp.get("maxConcurrency", 4))))

        today = dt.date.today()
        start_date = (today - dt.timedelta(days=days_back)).isoformat()
        end_date = today.isoformat()
        forms = "D,D/A" if include_amendments else "D"

        seen_store = None
        seen_adsh: set[str] = set()
        if only_new:
            seen_store = await Actor.open_key_value_store(name=state_store_name)
            prev = await seen_store.get_value(SEEN_KEY)
            if isinstance(prev, list):
                seen_adsh = {str(x) for x in prev}

        # Oversample EFTS hits when filters (pooled fund exclusion, states, industry, minAmountSold) will drop items
        filter_multiplier = 4 if (industry_groups or min_amount_sold > 0 or states) else (2 if exclude_pooled else 1)
        target_hits = min(400, max(25, max_results * filter_multiplier))

        async with httpx.AsyncClient(headers=HEADERS, timeout=20.0) as client:
            raw_hits = await _search_efts(
                client,
                query=query,
                start_date=start_date,
                end_date=end_date,
                forms=forms,
                target_hits=target_hits,
            )

            # Pre-filter by state (biz_states) and deduplicate accession numbers before fetching XML
            candidates: list[dict[str, Any]] = []
            local_seen: set[str] = set()
            state_set = set(states)
            for h in raw_hits:
                src = h.get("_source") or {}
                adsh = str(src.get("adsh") or "").strip()
                if not adsh or adsh in local_seen or (only_new and adsh in seen_adsh):
                    continue
                if state_set:
                    biz_states = {str(s).upper() for s in (src.get("biz_states") or [])}
                    if biz_states and not (biz_states & state_set):
                        continue
                local_seen.add(adsh)
                candidates.append(h)

            sem = asyncio.Semaphore(max_concurrency)
            final_rows: list[dict[str, Any]] = []
            # Fetch XML in chunks so we stop early once max_results is reached
            chunk_size = max(12, max_results)
            for i in range(0, len(candidates), chunk_size):
                if len(final_rows) >= max_results:
                    break
                chunk = candidates[i : i + chunk_size]
                parsed = await asyncio.gather(*[_fetch_and_parse(client, sem, h) for h in chunk])
                for row in parsed:
                    if not row:
                        continue
                    if not matches_filters(
                        row,
                        exclude_pooled=exclude_pooled,
                        industry_groups=industry_groups,
                        min_amount_sold=min_amount_sold,
                        states=states,
                    ):
                        continue
                    final_rows.append(row)
                    if len(final_rows) >= max_results:
                        break

        if final_rows:
            await Actor.push_data(final_rows)
            try:
                await Actor.charge(event_name="filing-extracted", count=len(final_rows))
            except Exception:
                pass
            if only_new and seen_store is not None:
                seen_adsh.update(r["accessionNumber"] for r in final_rows if r.get("accessionNumber"))
                await seen_store.set_value(SEEN_KEY, sorted(seen_adsh)[-5000:])

        total_raised = round(sum((r.get("amountSoldUsd") or 0.0) for r in final_rows), 2)
        await Actor.set_value(
            "OUTPUT",
            {
                "ok": len(final_rows),
                "total": len(final_rows),
                "totalAmountSoldUsd": total_raised,
                "query": query or None,
                "daysBack": days_back,
                "onlyNew": only_new,
            },
        )
