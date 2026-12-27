# Policy answer checker

A small, offline checker that compares an AI answer with a reference policy. It returns a verdict and the closest reference sentence for each sentence or semicolon-separated claim.

## Run

Install Node.js 18 or newer. No dependencies or API keys are needed.

```sh
npm start
npm test
```

`npm start` runs three built-in examples. To check your own UTF-8 files:

```sh
node cli.js reference.txt answer.txt
```

The CLI prints JSON. The exported function is also available directly:

```js
import { checkAnswer } from "./checker.js";
console.log(checkAnswer("Fees are not refundable.", "Fees are refundable."));
```

## Verdicts

| Verdict | Meaning |
| --- | --- |
| `supported` | The normalized claim matches a reference sentence. |
| `contradicted` | The sentences match after removing an explicit “not” from one. |
| `unclear` | Word overlap is high, but the wording differs. Review manually. |
| `not_supported` | No close sentence was found. This does not establish that the claim is false. |

Each result includes the original claim and the best matching reference sentence, or `null` if there is no overlap. The examples cover a supported answer, an unsupported promise, and a mixed answer with a contradiction and a changed time limit.

## Approach and limits

The checker splits text at sentence boundaries, newlines and semicolons, expands a small set of contractions, and compares normalized word sequences. For other pairs it uses word-set overlap, with a 0.6 threshold for review. Numbers, modal verbs and prepositions are retained. It does not infer meaning across sentences.

This is a conservative baseline, not a policy adjudicator. It misses paraphrases, exceptions, multi-part claims and contradictions expressed without “not.” Punctuation and capitalization are ignored, so punctuation with meaning can cause false matches. It does not detect missing required facts or resolve conflicting policy sentences. An answer can receive a supported verdict when the matching sentence has context elsewhere that changes its meaning.

If I changed one thing next, I would add a labeled set of real, anonymized policy/answer pairs and use it to evaluate claim splitting and false positives before broadening the matching rules.
