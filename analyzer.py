def analyze_clue(text):
    if "lock" in text.lower():
        return {"result": "This clue relates to a lock.", "score": 80}
    return {"result": "No strong match found.", "score": 20}
