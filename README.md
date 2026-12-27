# Policy answer checker

A small, offline Python checker that compares an AI answer with a reference policy. It returns a verdict and the closest reference sentence for each sentence or semicolon-separated claim.

## Run

Requires Python 3.10 or newer. No packages or API keys are needed.

```sh
python cli.py --demo
python -m unittest -v
```

The first command runs three original examples. To check your own UTF-8 files, run

```sh
python cli.py reference.txt answer.txt
```

The CLI prints JSON. You can also call the function directly.

```python
from checker import check_answer

print(check_answer("Fees are not refundable.", "Fees are refundable."))
```

## Verdicts

| Verdict | Meaning |
| --- | --- |
| `supported` | The normalized claim matches a reference sentence. |
| `contradicted` | The sentences match after removing one explicit “not” from one of them. |
| `unclear` | Word overlap is high, but the wording differs. Review manually. |
| `not_supported` | No close sentence was found. This does not establish that the claim is false. |

Each result includes the original claim and the closest reference sentence, or `null` if there is no word overlap. The examples cover a supported answer, an unsupported promise, and a mixed answer with a contradiction and a changed time limit.

## Approach and limits

The checker splits text at sentence boundaries, newlines and semicolons, expands a small set of contractions, and compares normalized word sequences. For other pairs it uses word-set overlap, with a 0.6 threshold for review. Numbers, modal verbs and prepositions are retained. It does not infer meaning across sentences.

This is a conservative baseline. It misses paraphrases, exceptions, multi-part claims and contradictions expressed without “not.” Punctuation and capitalization are ignored, so meaningful punctuation can cause false matches. It does not detect missing required facts or resolve conflicting policy sentences. A matching sentence may have context elsewhere that changes its meaning.

Next, I would add a labeled set of anonymized policy/answer pairs and evaluate claim splitting and false positives before broadening the matching rules.
