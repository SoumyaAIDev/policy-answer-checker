"""A conservative, offline policy answer checker."""

import re

_CONTRACTIONS = {
    "can't": "can not",
    "cannot": "can not",
    "won't": "will not",
    "isn't": "is not",
    "aren't": "are not",
    "doesn't": "does not",
    "don't": "do not",
    "mustn't": "must not",
    "shouldn't": "should not",
    "wasn't": "was not",
    "weren't": "were not",
    "didn't": "did not",
}


def _claims(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+|[;\n]+", text)
    return [clean for part in parts
            if (clean := re.sub(r"^[-*•]\s+", "", part.strip()))]


def _tokens(text: str) -> list[str]:
    text = text.lower().replace("’", "'").replace("‘", "'")
    for source, replacement in _CONTRACTIONS.items():
        text = text.replace(source, replacement)
    # Retain numbers and decimal values alongside words.
    return re.findall(r"[^\W_]+(?:\.\d+)?", text)


def _overlap(left: list[str], right: list[str]) -> float:
    a, b = set(left), set(right)
    return len(a & b) / max(len(a), len(b), 1)


def _opposite(left: list[str], right: list[str]) -> bool:
    if sorted((left.count("not"), right.count("not"))) != [0, 1]:
        return False
    return [word for word in left if word != "not"] == [
        word for word in right if word != "not"
    ]


def check_answer(reference: str, answer: str) -> list[dict]:
    """Return a verdict and reference evidence for each sentence or clause."""
    if not isinstance(reference, str) or not isinstance(answer, str):
        raise TypeError("reference and answer must be strings")
    sentences = [(sentence, _tokens(sentence)) for sentence in _claims(reference)]
    results = []
    for claim in _claims(answer):
        words = _tokens(claim)
        if not words:
            results.append({"claim": claim, "verdict": "not_supported", "evidence": None})
            continue
        exact = next((text for text, tokens in sentences if words == tokens), None)
        opposite = next((text for text, tokens in sentences if _opposite(words, tokens)), None)
        if exact:
            verdict, evidence = "supported", exact
        elif opposite:
            verdict, evidence = "contradicted", opposite
        else:
            ranked = sorted(
                ((_overlap(words, tokens), text) for text, tokens in sentences),
                key=lambda item: item[0], reverse=True,
            )
            score, text = ranked[0] if ranked else (0, None)
            verdict = "unclear" if score >= 0.6 else "not_supported"
            evidence = text if score > 0 else None
        results.append({"claim": claim, "verdict": verdict, "evidence": evidence})
    return results
