import { readFile } from "node:fs/promises";
import { checkAnswer } from "./checker.js";
import { reference, examples } from "./examples.js";

const args = process.argv.slice(2);
try {
  if (args.length === 0 || (args.length === 1 && args[0] === "--demo")) {
    for (const example of examples) {
      console.log(JSON.stringify({
        example: example.name,
        reference,
        answer: example.answer,
        claims: checkAnswer(reference, example.answer),
      }, null, 2));
    }
  } else if (args.length === 2) {
    const [policy, answer] = await Promise.all(args.map(path => readFile(path, "utf8")));
    console.log(JSON.stringify(checkAnswer(policy, answer), null, 2));
  } else {
    console.error("Usage: node cli.js --demo | node cli.js <reference.txt> <answer.txt>");
    process.exitCode = 1;
  }
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
