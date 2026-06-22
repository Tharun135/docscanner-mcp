import textstat


def readability_score(document: str) -> dict:
	text = document.strip()
	if not text:
		return {"flesch_score": 0.0, "grade_level": 0}

	flesch_score = round(float(textstat.flesch_reading_ease(text)), 1)
	grade_level = int(round(float(textstat.flesch_kincaid_grade(text))))
	if grade_level < 0:
		grade_level = 0

	return {
		"flesch_score": flesch_score,
		"grade_level": grade_level,
	}
