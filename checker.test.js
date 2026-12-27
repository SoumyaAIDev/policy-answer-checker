import test from "node:test";
import assert from "node:assert/strict";
import { checkAnswer } from "./checker.js";
import { reference, examples } from "./examples.js";

for (const example of examples) {
  test(example.name, () => {
    const results = checkAnswer(reference, example.answer);
    assert.deepEqual(results.map(result => result.verdict), example.expected);
    assert.ok(results.every(result => result.claim));
    for (const result of results.filter(r => r.verdict === "supported" || r.verdict === "contradicted")) {
      assert.ok(reference.includes(result.evidence));
    }
  });
}

test("normalizes contractions and detects explicit negation", () => {
  assert.equal(checkAnswer("Fees are not refundable.", "Fees aren't refundable.")[0].verdict, "supported");
  assert.equal(checkAnswer("Fees are not refundable.", "Fees are refundable.")[0].verdict, "contradicted");
});

test("handles empty input and rejects non-text", () => {
  assert.deepEqual(checkAnswer("Policy.", ""), []);
  assert.equal(checkAnswer("", "Free shipping.")[0].verdict, "not_supported");
  assert.throws(() => checkAnswer(null, "Answer"), TypeError);
});
