from src.parser import build_xml_url, matches_filters, parse_form_d_xml

SAMPLE_XML = """<?xml version="1.0"?>
<edgarSubmission>
  <submissionType>D</submissionType>
  <primaryIssuer>
    <cik>0002169969</cik>
    <entityName>Acme Quantum AI Inc.</entityName>
    <issuerAddress>
      <street1>500 Market St</street1>
      <city>SAN FRANCISCO</city>
      <stateOrCountry>CA</stateOrCountry>
      <zipCode>94105</zipCode>
    </issuerAddress>
    <issuerPhoneNumber>415-555-0199</issuerPhoneNumber>
    <jurisdictionOfInc>DELAWARE</jurisdictionOfInc>
    <entityType>Corporation</entityType>
    <yearOfInc><value>2025</value></yearOfInc>
  </primaryIssuer>
  <relatedPersonsList>
    <relatedPersonInfo>
      <relatedPersonName><firstName>Jane</firstName><lastName>Founder</lastName></relatedPersonName>
      <relatedPersonRelationshipList><relationship>Executive Officer</relationship><relationship>Director</relationship></relatedPersonRelationshipList>
    </relatedPersonInfo>
  </relatedPersonsList>
  <offeringData>
    <industryGroup><industryGroupType>Other Technology</industryGroupType></industryGroup>
    <issuerSize><revenueRange>$1 - $1,000,000</revenueRange></issuerSize>
    <federalExemptionsExclusions><item>06b</item></federalExemptionsExclusions>
    <typeOfFiling>
      <newOrAmendment><isAmendment>false</isAmendment></newOrAmendment>
      <dateOfFirstSale><value>2026-11-15</value></dateOfFirstSale>
    </typeOfFiling>
    <typesOfSecuritiesOffered><isEquityType>true</isEquityType></typesOfSecuritiesOffered>
    <minimumInvestmentAccepted>25000</minimumInvestmentAccepted>
    <offeringSalesAmounts>
      <totalOfferingAmount>5000000</totalOfferingAmount>
      <totalAmountSold>3250000</totalAmountSold>
      <totalRemaining>1750000</totalRemaining>
    </offeringSalesAmounts>
    <investors><totalNumberAlreadyInvested>14</totalNumberAlreadyInvested></investors>
    <signatureBlock>
      <signature>
        <nameOfSigner>Jane Founder</nameOfSigner>
        <signatureTitle>Chief Executive Officer</signatureTitle>
        <signatureDate>2026-12-11</signatureDate>
      </signature>
    </signatureBlock>
  </offeringData>
</edgarSubmission>
"""


def test_build_xml_url():
    assert build_xml_url("0002169969", "0002169969-26-000001") == (
        "https://www.sec.gov/Archives/edgar/data/2169969/000216996926000001/primary_doc.xml"
    )


def test_parse_form_d_xml():
    row = parse_form_d_xml(SAMPLE_XML, accession_number="0002169969-26-000001", file_date="2026-12-11")
    assert row["companyName"] == "Acme Quantum AI Inc."
    assert row["industryGroup"] == "Other Technology"
    assert row["amountSoldUsd"] == 3250000.0
    assert row["totalOfferingUsd"] == 5000000.0
    assert row["investorCount"] == 14
    assert row["exemption"] == "Rule 506(b)"
    assert row["signerName"] == "Jane Founder"
    assert row["signerTitle"] == "Chief Executive Officer"
    assert row["executives"] == ["Jane Founder"]
    assert row["phone"] == "415-555-0199"
    assert row["state"] == "CA"


def test_matches_filters():
    startup = {"industryGroup": "Other Technology", "amountSoldUsd": 3250000.0, "state": "CA"}
    fund = {"industryGroup": "Pooled Investment Fund", "amountSoldUsd": 10000000.0, "state": "NY"}
    assert matches_filters(startup, exclude_pooled=True, industry_groups=["Technology"], min_amount_sold=1000000, states=["CA"])
    assert not matches_filters(fund, exclude_pooled=True, industry_groups=[], min_amount_sold=0, states=[])
    assert not matches_filters(startup, exclude_pooled=True, industry_groups=[], min_amount_sold=5000000, states=[])
