def classify_file(findings):

    if "Saudi ID" in findings or "IBAN" in findings:
        return "Sensitive Personal Data"

    elif "Salary Information" in findings:
        return "Confidential"

    elif "Email" in findings or "Mobile Number" in findings or "Customer Data" in findings:
        return "Personal Data"

    elif "Confidential Keyword" in findings:
        return "Confidential"

    elif "Policy Document" in findings:
        return "Internal"

    else:
        return "Unclassified"
    


def calculate_risk_score(findings):

    score = 0

    if "Email" in findings:
        score += 10

    if "Mobile Number" in findings:
        score += 15

    if "Saudi ID" in findings:
        score += 50

    if "IBAN" in findings:
        score += 40

    if "Salary Information" in findings:
        score += 30

    if "Customer Data" in findings:
        score += 10

    if "Confidential Keyword" in findings:
        score += 20

    if "Policy Document" in findings:
        score += 5

    if score > 100:
        score = 100

    return score   