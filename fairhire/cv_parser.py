
import re
from pypdf import PdfReader
from io import BytesIO


def extract_pdf_text(uploaded_file):
    reader = PdfReader(BytesIO(uploaded_file.getvalue()))

    pages = []

    for page in reader.pages:
        pages.append(page.extract_text() or "")

    text = "\n".join(pages).strip()

    if not text:
        raise ValueError(
            "No selectable text was found. This PDF may be scanned; use a text-based PDF."
        )

    return text


def extract_contact_details(raw_text):
    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        raw_text
    )

    lines = [line.strip() for line in raw_text.splitlines() if line.strip()]

    name = lines[0][:100] if lines else "Unknown candidate"

    return name, email_match.group(0) if email_match else ""


def anonymize_cv_text(raw_text):

    text = raw_text

    # Remove email addresses
    text = re.sub(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        "[EMAIL REMOVED]",
        text
    )

    # Remove phone numbers
    text = re.sub(
        r"\+?\d[\d\s().-]{7,}\d",
        "[PHONE REMOVED]",
        text
    )

    lines = []

    for line in text.splitlines():

        stripped = line.strip()
        low = stripped.lower()

        # Remove gender information
        if low in {"male", "female", "non-binary", "nonbinary"}:
            continue

        if re.match(r"(?i)^(gender|sex)\s*:", stripped):
            continue

        # Remove university and college information
        if any(word in low for word in [
            "university",
            "college",
            "institute of technology"
        ]):

            if any(k in low for k in [
                "bachelor",
                "master",
                "bs ",
                "ms ",
                "degree",
                "computer science",
                "software engineering"
            ]):

                line = re.sub(
                    r"(?i)(at|from|,)?\s*[A-Z][A-Za-z&.' -]*(University|College|Institute)[A-Za-z&.' -]*",
                    "[INSTITUTION REMOVED]",
                    line
                )

            else:
                continue

        lines.append(line)

    text = "\n".join(lines)

    # Replace gendered pronouns
    text = re.sub(
        r"(?i)\b(he|she|him|her|his|hers)\b",
        "[PRONOUN]",
        text
    )

    # Replace the first non-empty line (candidate name)
    cleaned = text.splitlines()

    for i, line in enumerate(cleaned):

        if line.strip():
            cleaned[i] = "[CANDIDATE NAME REMOVED]"
            break

    return "\n".join(cleaned)
