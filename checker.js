// Deliberately conservative lexical checker. No network or model required.
const contractions = new Map([
  ["can't", "can not"], ["cannot", "can not"], ["won't", "will not"],
  ["isn't", "is not"], ["aren't", "are not"], ["doesn't", "does not"],
  ["don't", "do not"], ["mustn't", "must not"], ["shouldn't", "should not"],
  ["wasn't", "was not"], ["weren't", "were not"], ["didn't", "did not"],
]);

function claims(text) {
  return text.split(/(?<=[.!?])\s+|[;\n]+/u)
    .map(part => part.trim().replace(/^[-*•]\s+/u, ""))
    .filter(Boolean);
}

function tokens(text) {
  let normalized = text.toLowerCase().replace(/[’‘]/gu, "'");
  for (const [from, to] of contractions) normalized = normalized.replaceAll(from, to);
  return normalized.match(/[\p{L}\p{N}]+(?:\.[\p{N}]+)?/gu) ?? [];
}

// Keep numbers, modal verbs and prepositions: they often carry policy meaning.
function overlap(a, b) {
  const left = new Set(a);
  const right = new Set(b);
  const common = [...left].filter(word => right.has(word)).length;
  return common / Math.max(left.size, right.size, 1);
}

function equal(a, b) {
  return a.length === b.length && a.every((word, i) => word === b[i]);
}

function withoutNot(words) {
  return words.filter(word => word !== "not");
}

function opposite(a, b) {
  return a.includes("not") !== b.includes("not")
    && equal(withoutNot(a), withoutNot(b));
}

/**
 * Check each sentence or semicolon-separated claim against reference sentences.
 * Verdicts are supported, contradicted, unclear, or not_supported.
 * Evidence is the best matching reference sentence, or null for no word overlap.
 */
export function checkAnswer(reference, answer) {
  if (typeof reference !== "string" || typeof answer !== "string") {
    throw new TypeError("reference and answer must be strings");
  }
  const sentences = claims(reference).map(text => ({ text, words: tokens(text) }));
  return claims(answer).map(claim => {
    const words = tokens(claim);
    if (!words.length) return { claim, verdict: "not_supported", evidence: null };
    const exact = sentences.find(s => equal(words, s.words));
    if (exact) return { claim, verdict: "supported", evidence: exact.text };
    const contradiction = sentences.find(s => opposite(words, s.words));
    if (contradiction) return { claim, verdict: "contradicted", evidence: contradiction.text };
    const ranked = sentences.map(s => ({ ...s, score: overlap(words, s.words) }))
      .sort((a, b) => b.score - a.score);
    const best = ranked[0];
    // A weak match does not establish support. A close match needs human review.
    return {
      claim,
      verdict: best && best.score >= 0.6 ? "unclear" : "not_supported",
      evidence: best && best.score > 0 ? best.text : null,
    };
  });
}
