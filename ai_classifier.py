import os
from openai import OpenAI


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def redact_sensitive_values(text):
    # مبدئيًا بنخفي القيم الحساسة قبل AI
    import re

    text = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', '[EMAIL]', text)
    text = re.sub(r'(?:\+966|00966|0)?5\d{8}', '[MOBILE]', text)
    text = re.sub(r'\b[12]\d{9}\b', '[SAUDI_ID]', text)
    text = re.sub(r'\bSA\d{22}\b', '[IBAN]', text)

    return text


def get_ai_classification(file_name, extension, findings, rule_classification, risk_score, content):
    safe_content = redact_sensitive_values(content)

    # ما نرسل الملف كامل، بس أول جزء بعد إخفاء القيم
    safe_sample = safe_content[:1500]

    prompt = f"""
You are a data classification assistant.

Classify the file based on the following policy:
- Public: safe to share externally
- Internal: internal business document
- Confidential: contains business-sensitive information such as salary, strategy, contracts, financials
- Personal Data: contains personal identifiers such as email, phone, customer information
- Sensitive Personal Data: contains national ID, IBAN, highly sensitive personal identifiers

File name: {file_name}
Extension: {extension}
Rule findings: {findings}
Rule classification: {rule_classification}
Risk score: {risk_score}

Redacted file sample:
{safe_sample}

Return only:
AI Classification:
AI Reason:
Confidence:
"""

    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )

    return response.output_text
