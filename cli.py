"""Run the built-in examples or compare two UTF-8 files."""

import argparse
import json
from pathlib import Path

from checker import check_answer
from examples import EXAMPLES, REFERENCE


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", metavar="FILE", help="reference and answer files")
    parser.add_argument("--demo", action="store_true", help="run the built-in examples")
    args = parser.parse_args()
    if args.demo and args.files or len(args.files) not in (0, 2):
        parser.error("provide either --demo or two files")
    if not args.files:
        output = [
            {"example": case["name"], "reference": REFERENCE,
             "answer": case["answer"], "claims": check_answer(REFERENCE, case["answer"])}
            for case in EXAMPLES
        ]
    else:
        try:
            reference, answer = (Path(file).read_text(encoding="utf-8") for file in args.files)
        except (OSError, UnicodeError) as error:
            parser.error(str(error))
        output = check_answer(reference, answer)
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
