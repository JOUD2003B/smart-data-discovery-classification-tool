import re


def detect_sensitive_data(text):

    text_lower = text.lower()

    email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
    mobile_pattern = r'(?:\+966|00966|0)?5\d{8}'
    id_pattern = r'\b[12]\d{9}\b'
    iban_pattern = r'\bSA\d{22}\b'

    findings = []

    if re.search(email_pattern, text):
        findings.append("Email")

    if re.search(mobile_pattern, text):
        findings.append("Mobile Number")

    if re.search(id_pattern, text):
        findings.append("Saudi ID")

    if re.search(iban_pattern, text):
        findings.append("IBAN")

    if "salary" in text_lower or "payroll" in text_lower:
        findings.append("Salary Information")

    if "confidential" in text_lower:
        findings.append("Confidential Keyword")

    if "policy" in text_lower or "procedure" in text_lower:
        findings.append("Policy Document")

    if "customer" in text_lower:
        findings.append("Customer Data")

    return findings
