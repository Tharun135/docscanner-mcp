import json

from tools.readability import readability_score
from tools.review import run_review
from tools.style import style_check
from tools.summary import summarize_document


def main() -> None:
    sample_document = (
        "This document will be reviewed by DocScanner. "
        "The feature was implemented by the team and it will be improved in the next release. "
        "Because the sentence length can become quite large when additional context is appended without splitting ideas, "
        "readability can drop and reviewers need clearer writing."
    )

    results = {
        "review_document": {"issues": run_review(sample_document)},
        "readability_score": readability_score(sample_document),
        "style_check": style_check(sample_document),
        "summarize_document": summarize_document(sample_document),
    }

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
