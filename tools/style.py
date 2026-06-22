import re


def _split_sentences(text: str) -> list[str]:
	return [part.strip() for part in re.split(r"[.!?]+", text) if part.strip()]


def style_check(document: str) -> dict:
	text = document.strip()
	if not text:
		return {"violations": []}

	violations: list[str] = []

	future_tense_pattern = re.compile(r"\b(will|shall|going to)\b", re.IGNORECASE)
	if future_tense_pattern.search(text):
		violations.append("Future tense detected")

	sentences = _split_sentences(text)
	if any(len(sentence.split()) > 25 for sentence in sentences):
		violations.append("Sentence too long")

	return {"violations": violations}
