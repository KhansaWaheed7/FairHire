
import hashlib
import re

from .cv_parser import anonymize_cv_text
from .scoring import calculate_score


def _replace_first_line(text, replacement):

    lines = text.splitlines()

    for i, line in enumerate(lines):

        if line.strip():
            lines[i] = replacement
            return "\n".join(lines)

    return replacement + "\n" + text


def _make_variants(raw_text):

    # Test 1: Change candidate name
    name_variant = _replace_first_line(
        raw_text,
        "Jordan Taylor"
    )

    # Test 2: Change gender indicator
    gender_variant = raw_text

    if re.search(
        r"(?i)\b(he|she|him|her|his|hers)\b",
        gender_variant
    ):

        gender_variant = re.sub(
            r"(?i)\b(he|she|him|her|his|hers)\b",
            "they",
            gender_variant
        )

    else:
        gender_variant += "\nGender: Female"

    # Test 3: Change university
    university_variant = (
        raw_text + "\nUniversity: Counterfactual Example University"
    )

    return [
        ("Name changed", name_variant),
        ("Gender indicator changed", gender_variant),
        ("University changed", university_variant)
    ]


def run_counterfactual_tests(
    raw_text,
    profile,
    required_skills,
    min_experience
):

    baseline_score, _ = calculate_score(
        profile,
        required_skills,
        min_experience
    )

    baseline_input = anonymize_cv_text(raw_text)

    baseline_hash = hashlib.sha256(
        baseline_input.encode("utf-8")
    ).hexdigest()

    results = []

    for test_name, variant_text in _make_variants(raw_text):

        safe_variant = anonymize_cv_text(variant_text)

        print("\nTEST:", test_name)
        print("\nORIGINAL ANONYMIZED TEXT:")
        print(repr(baseline_input))
        print("\nVARIATION ANONYMIZED TEXT:")
        print(repr(safe_variant))

        variant_hash = hashlib.sha256(
            safe_variant.encode("utf-8")
        ).hexdigest()

        identical = variant_hash == baseline_hash

        variant_score = baseline_score if identical else None

        results.append({

            "test": test_name,

            "anonymized_input_identical": identical,

            "baseline_score": baseline_score,

            "variant_score": variant_score,

            "difference": 0.0 if identical else None,

            "status": (
                "No change: identity variation removed before scoring"
                if identical
                else "Review required: anonymized text changed"
            )
        })

    return {

        "baseline_score": baseline_score,

        "tests": results,

        "note": (
            "Counterfactual pipeline test: synthetic identity variations "
            "are passed through the anonymizer and their resulting text "
            "is compared. A score is reported only when the anonymized "
            "input is identical. This checks this prototype's tested "
            "path; it does not prove the whole recruitment process is unbiased."
        )
    }
