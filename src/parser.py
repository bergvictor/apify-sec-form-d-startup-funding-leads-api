"""Pure SEC EDGAR Form D XML parsing and filter helpers."""
from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import Any

EXEMPTION_MAP = {
    "06b": "Rule 506(b)",
    "06c": "Rule 506(c)",
    "04": "Rule 504",
    "05": "Rule 505",
    "3C": "Section 3(c)",
    "3C.1": "Section 3(c)(1)",
    "3C.7": "Section 3(c)(7)",
}


def _txt(node: ET.Element | None, path: str) -> str | None:
    if node is None:
        return None
    el = node.find(path)
    if el is None or el.text is None:
        return None
    val = el.text.strip()
    return val or None


def _num(raw: str | None) -> float | None:
    if not raw or raw.lower() == "indefinite":
        return None
    try:
        return float(raw.replace(",", "").strip())
    except ValueError:
        return None


def _int_val(raw: str | None) -> int | None:
    n = _num(raw)
    return int(round(n)) if n is not None else None


def build_xml_url(cik: str, accession_number: str) -> str | None:
    cik_clean = str(cik or "").lstrip("0")
    adsh_nodash = str(accession_number or "").replace("-", "").strip()
    if not cik_clean or not adsh_nodash:
        return None
    return f"https://www.sec.gov/Archives/edgar/data/{cik_clean}/{adsh_nodash}/primary_doc.xml"


def parse_form_d_xml(
    xml_text: str,
    *,
    accession_number: str,
    file_date: str | None = None,
    sec_url: str | None = None,
) -> dict[str, Any]:
    root = ET.fromstring(xml_text)
    issuer = root.find("primaryIssuer")
    addr = issuer.find("issuerAddress") if issuer is not None else None
    offering = root.find("offeringData")
    sales = offering.find("offeringSalesAmounts") if offering is not None else None
    investors = offering.find("investors") if offering is not None else None
    sig = offering.find("signatureBlock/signature") if offering is not None else None
    sec_types_node = offering.find("typesOfSecuritiesOffered") if offering is not None else None

    cik = (_txt(issuer, "cik") or "").zfill(10) if _txt(issuer, "cik") else None
    company_name = _txt(issuer, "entityName") or ""

    # Related persons (founders / executives / directors)
    executives: list[dict[str, Any]] = []
    for rp in root.findall("relatedPersonsList/relatedPersonInfo"):
        first = _txt(rp, "relatedPersonName/firstName") or ""
        middle = _txt(rp, "relatedPersonName/middleName") or ""
        last = _txt(rp, "relatedPersonName/lastName") or ""
        full_name = " ".join(p for p in (first, middle, last) if p).strip()
        rels = [
            el.text.strip()
            for el in rp.findall("relatedPersonRelationshipList/relationship")
            if el.text and el.text.strip()
        ]
        if full_name:
            executives.append({"name": full_name, "roles": rels})

    # Federal exemptions
    exemptions_raw = [
        el.text.strip()
        for el in (offering.findall("federalExemptionsExclusions/item") if offering is not None else [])
        if el.text and el.text.strip()
    ]
    exemptions = [EXEMPTION_MAP.get(code, code) for code in exemptions_raw]

    # Security types
    sec_types: list[str] = []
    if sec_types_node is not None:
        for child in sec_types_node:
            if (child.text or "").strip().lower() == "true" and child.tag.startswith("is"):
                label = child.tag[2:].replace("Type", "")
                if label:
                    sec_types.append(label)

    # Year of incorporation
    year_inc = _txt(issuer, "yearOfInc/value")
    if not year_inc:
        if (_txt(issuer, "yearOfInc/overFiveYears") or "").lower() == "true":
            year_inc = "Over 5 years"
        elif (_txt(issuer, "yearOfInc/yetToBeFormed") or "").lower() == "true":
            year_inc = "Yet to be formed"

    is_amendment = (_txt(offering, "typeOfFiling/newOrAmendment/isAmendment") or "").lower() == "true"
    total_offering = _num(_txt(sales, "totalOfferingAmount"))
    amount_sold = _num(_txt(sales, "totalAmountSold"))
    remaining = _num(_txt(sales, "totalRemaining"))
    industry_group = _txt(offering, "industryGroup/industryGroupType")
    signer_name = _txt(sig, "nameOfSigner") or _txt(sig, "signatureName")
    signer_title = _txt(sig, "signatureTitle")
    if not signer_name and executives:
        signer_name = executives[0]["name"]

    return {
        "accessionNumber": accession_number,
        "cik": cik,
        "formType": _txt(root, "submissionType") or ("D/A" if is_amendment else "D"),
        "isAmendment": is_amendment,
        "fileDate": file_date or _txt(sig, "signatureDate"),
        "dateOfFirstSale": _txt(offering, "typeOfFiling/dateOfFirstSale/value"),
        "companyName": company_name,
        "entityType": _txt(issuer, "entityType"),
        "jurisdiction": _txt(issuer, "jurisdictionOfInc"),
        "yearOfInc": year_inc,
        "industryGroup": industry_group,
        "revenueRange": _txt(offering, "issuerSize/revenueRange"),
        "exemption": exemptions[0] if exemptions else None,
        "exemptions": exemptions,
        "securityTypes": sec_types,
        "totalOfferingUsd": total_offering,
        "amountSoldUsd": amount_sold,
        "amountRemainingUsd": remaining,
        "minInvestmentUsd": _num(_txt(offering, "minimumInvestmentAccepted")),
        "investorCount": _int_val(_txt(investors, "totalNumberAlreadyInvested")),
        "signerName": signer_name,
        "signerTitle": signer_title,
        "executives": [e["name"] for e in executives],
        "relatedPersons": executives,
        "phone": _txt(issuer, "issuerPhoneNumber"),
        "street": _txt(addr, "street1"),
        "city": _txt(addr, "city"),
        "state": _txt(addr, "stateOrCountry"),
        "zipCode": _txt(addr, "zipCode"),
        "secUrl": sec_url or build_xml_url(cik or "", accession_number),
    }


def matches_filters(
    row: dict[str, Any],
    *,
    exclude_pooled: bool,
    industry_groups: list[str],
    min_amount_sold: float,
    states: list[str],
) -> bool:
    ind = str(row.get("industryGroup") or "").lower()
    if exclude_pooled and "pooled investment" in ind:
        return False
    if industry_groups and not any(g.lower() in ind for g in industry_groups):
        return False
    if min_amount_sold > 0 and (row.get("amountSoldUsd") or 0.0) < min_amount_sold:
        return False
    if states:
        st = str(row.get("state") or "").upper()
        if st not in {s.upper() for s in states}:
            return False
    return True
