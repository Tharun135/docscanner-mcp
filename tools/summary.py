import re


def summarize_document(document: str) -> dict:
	text = document.strip()
	if not text:
		return {"summary": "No content provided."}

	sentences = [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if part.strip()]
	if not sentences:
		return {"summary": text[:200]}

	summary = " ".join(sentences[:2]).strip()
	if len(summary) > 300:
		summary = summary[:297].rstrip() + "..."

	return {"summary": summary}
