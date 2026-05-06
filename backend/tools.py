# tools.py

def extract_id_info(document_text: str):
    """
    Simulates extracting user info from ID (OCR result)
    """
    return {
        "name": "John Doe",
        "dob": "1990-01-01",
        "document_number": "ABC123456"
    }


def risk_score(user_data: dict):
    score = 0.0
    reasons = []

    # Example checks
    if user_data["name"] == "Suspicious":
        score += 0.5
        reasons.append("Name flagged")

    if len(user_data["document_number"]) < 6:
        score += 0.3
        reasons.append("Invalid document number")

    if "test" in user_data["document_number"].lower():
        score += 0.2
        reasons.append("Test document detected")

    return score, reasons


def create_account(user_data: dict):
    """
    Simulates account creation
    """
    return {
        "status": "approved",
        "account_id": "ACC123456"
    }