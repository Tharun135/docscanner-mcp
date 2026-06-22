import re


def _split_sentences(text: str) -> list[str]:
	return [part.strip() for part in re.split(r"[.!?]+", text) if part.strip()]


def run_review(document: str) -> list[dict[str, str]]:
	issues: list[dict[str, str]] = []
	text = document.strip()

	if not text:
		return [{"severity": "medium", "message": "Document is empty"}]

	passive_pattern = re.compile(
		r"\b(am|is|are|was|were|be|been|being)\b\s+\w+(ed|en)\b", re.IGNORECASE
	)
	if passive_pattern.search(text):
		issues.append({"severity": "high", "message": "Avoid passive voice"})

	sentences = _split_sentences(text)
	if sentences:
		long_sentence_found = any(len(sentence.split()) > 25 for sentence in sentences)
		if long_sentence_found:
			issues.append({"severity": "medium", "message": "Keep sentences under 25 words"})

	return issues
