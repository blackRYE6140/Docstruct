from app.parser import extract_fields

def test_extract_fields():
    sample = "Client : Scoopy\nDate : 08/11/2025\nFacture #001\nTotal : 125.50"
    result = extract_fields(sample)
    assert result["client"] == "Scoopy"
    assert result["date"] == "08/11/2025"
    assert result["facture"] == "001"
    assert result["total"] == "125.50"
