from modules.risk_engine import classify_risk, risk_score
from modules.url_analyzer import analyze_url


def test_https_normal_fictitious_url():
    result = analyze_url("https://exemplo.test/ajuda")
    assert result["valid_format"] is True
    assert result["uses_https"] is True
    assert result["ip_domain"] is False


def test_ip_domain_and_suspicious_words():
    result = analyze_url("http://192.0.2.1/login/verify-account")
    assert result["valid_format"] is True
    assert result["ip_domain"] is True
    assert "login" in result["suspicious_words"]
    assert "verify" in result["suspicious_words"]


def test_excess_subdomains():
    result = analyze_url("https://um.dois.tres.quatro.cinco.example.test/")
    assert result["excess_subdomains"] is True


def test_shortened_url():
    result = analyze_url("https://bit.ly/ficticio")
    assert result["shortened"] is True


def test_invalid_format():
    result = analyze_url("exemplo.test/login")
    assert result["valid_format"] is False
    assert risk_score(result) >= 25


def test_risk_classification():
    assert classify_risk(10) == "baixo"
    assert classify_risk(30) == "médio"
    assert classify_risk(60) == "alto"

