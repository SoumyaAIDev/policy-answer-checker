# Policy answer checker

A small, offline Python checker that compares an AI answer with a reference policy. It returns a verdict and the closest reference sentence for each sentence or semicolon-separated claim.

## Run

Requires Python 3.10 or newer. No packages or API keys are needed.

```sh
python cli.py --demo                     # run the three built-in examples
python cli.py reference.txt answer.txt   # check your own UTF-8 files
python -m unittest -v                    # run the tests
```

The CLI prints JSON. You can also call the function directly:

```python
from checker import check_answer

print(check_answer("Fees are not refundable.", "Fees are refundable."))
```

This prints one result per claim (formatted here for readability):

```python
[{"claim": "Fees are refundable.",
  "verdict": "contradicted",
  "evidence": "Fees are not refundable."}]
```

## Verdicts

| Verdict | Meaning |
| --- | --- |
| `supported` | The normalized claim matches a reference sentence. |
| `contradicted` | The sentences match after removing one explicit “not” from one of them. |
| `unclear` | Word overlap is high, but the wording differs. Review manually. |
| `not_supported` | No close sentence was found. This does not establish that the claim is false. |

Each result includes the original claim and the closest reference sentence, or `null` if there is no word overlap. The examples cover a supported answer, an unsupported promise, and a mixed answer with a contradiction and a changed time limit.

## Approach

1. Split both texts into claims at sentence boundaries, newlines and semicolons.
2. Normalize each claim: ignore case and punctuation, and expand a small set of contractions. Numbers, modal verbs and prepositions are kept.
3. Compare word sequences to find exact matches and single-“not” contradictions.
4. For everything else, measure word-set overlap. A score of 0.6 or higher is marked `unclear` for review.

## Limits

This is a conservative baseline that compares wording, not meaning.

- It misses paraphrases, exceptions, multi-part claims and contradictions expressed without “not.”
- It does not infer meaning across sentences, so context elsewhere may change what a matching sentence means.
- It ignores punctuation, so meaningful punctuation can cause false matches.
- It does not detect missing required facts or resolve conflicting policy sentences.

## Files

| File | Purpose |
| --- | --- |
| `checker.py` | Matching logic and `check_answer` |
| `cli.py` | Command-line interface |
| `examples.py` | Example policy, answers and expected verdicts |
| `test_checker.py` | Unit tests |

## Next steps

Next, I would add a labeled set of anonymized policy/answer pairs and evaluate claim splitting and false positives before broadening the matching rules.
