"""Cálculo e classificação de pontuação de risco."""


WEIGHTS = {
    "invalid_format": 25,
    "ip_domain": 25,
    "excess_subdomains": 15,
    "suspicious_word": 8,
    "shortened": 15,
    "no_https": 10,
}


def risk_score(analysis: dict) -> int:
    """Acumula os sinais e limita o resultado a 100 pontos."""
    score = 0
    if not analysis["valid_format"]:
        score += WEIGHTS["invalid_format"]
    if analysis["ip_domain"]:
        score += WEIGHTS["ip_domain"]
    if analysis["excess_subdomains"]:
        score += WEIGHTS["excess_subdomains"]
    score += min(len(analysis["suspicious_words"]) * WEIGHTS["suspicious_word"], 24)
    if analysis["shortened"]:
        score += WEIGHTS["shortened"]
    if analysis["valid_format"] and not analysis["uses_https"]:
        score += WEIGHTS["no_https"]
    return min(score, 100)


def classify_risk(score: int) -> str:
    """Converte pontuação em uma das três faixas indicativas."""
    if score >= 60:
        return "alto"
    if score >= 30:
        return "médio"
    return "baixo"

