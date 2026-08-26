import re

TECHNICAL_KEYWORDS = [
    "python", "java", "c++", "sql", "database", "api", "algorithm",
    "optimize", "architecture", "distributed", "performance", "security",
    "neural", "regression", "contract", "financial", "clause", "nda",
    "deploy", "docker", "kubernetes", "async", "refactor", "bug", "cte", "index"
]

def estimate_complexity(prompt: str) -> str:
    """
    Estimates prompt complexity based on word count and technical keyword heuristics.
    Returns: 'Simple', 'Medium', or 'Complex'
    """
    if not prompt or not prompt.strip():
        return "Simple"
        
    words = prompt.strip().split()
    word_count = len(words)
    prompt_lower = prompt.lower()
    
    # Count technical/difficult keyword occurrences
    keyword_score = 0
    for keyword in TECHNICAL_KEYWORDS:
        if re.search(r"\b" + re.escape(keyword) + r"\b", prompt_lower):
            keyword_score += 1

    if word_count >= 50 or keyword_score >= 3:
        return "Complex"
    elif word_count >= 20 or keyword_score >= 1:
        return "Medium"
    elif word_count < 12 and keyword_score == 0:
        return "Simple"
        
    return "Simple"
