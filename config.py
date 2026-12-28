"""Configurações centralizadas do PhishDetect."""

APP_TITLE = "PhishDetect – Detector de Phishing"

SUSPICIOUS_WORDS = (
    "login",
    "verify",
    "account",
    "secure",
    "password",
)

# Domínios conhecidos usados apenas como indicadores estáticos; não são acessados.
SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "cutt.ly",
    "goo.gl",
}

