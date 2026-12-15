"""English <-> Hindi/Urdu translation QA: numeric preservation, length ratio, and script check."""

from __future__ import annotations

import re


def audit_translation_pair(source_en: str, target_text: str, target_lang: str) -> dict:
    src_nums = set(re.findall(r"\b\d+(?:\.\d+)?\b", source_en))
    tgt_nums = set(re.findall(r"\b\d+(?:\.\d+)?\b", target_text))
    numbers_preserved = src_nums.issubset(tgt_nums)

    if target_lang.lower() == "hindi":
        has_script = bool(re.search(r"[\u0900-\u097F]", target_text))
    elif target_lang.lower() == "urdu":
        has_script = bool(re.search(r"[\u0600-\u06FF]", target_text))
    else:
        raise ValueError(f"Unsupported target_lang: {target_lang}")

    len_ratio = round(len(target_text.split()) / max(1, len(source_en.split())), 3)
    passed = numbers_preserved and has_script and (0.4 <= len_ratio <= 2.5)
    return {
        "numbers_preserved": numbers_preserved,
        "has_target_script": has_script,
        "length_ratio": len_ratio,
        "passed": passed,
    }
