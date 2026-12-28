"""Análise estática de URLs sem realizar qualquer acesso à rede."""

from __future__ import annotations

import ipaddress
import re
from urllib.parse import urlsplit

from config import SHORTENER_DOMAINS, SUSPICIOUS_WORDS


def _registrable_host(host: str) -> str:
    """Remove a porta e normaliza o host para comparação."""
    return host.rstrip(".").lower()


def analyze_url(url: str) -> dict:
    """Analisa estrutura e sinais heurísticos de uma URL, sem consultá-la."""
    text = url.strip()
    errors: list[str] = []
    parsed = None

    if not text:
        return {
            "valid_format": False,
            "uses_https": False,
            "ip_domain": False,
            "excess_subdomains": False,
            "suspicious_words": [],
            "shortened": False,
            "errors": ["URL vazia."],
        }

    try:
        parsed = urlsplit(text)
    except ValueError as exc:
        errors.append(f"Não foi possível interpretar a URL: {exc}")

    valid_format = (
        parsed is not None
        and parsed.scheme.lower() in {"http", "https"}
        and bool(parsed.netloc)
        and bool(parsed.hostname)
    )
    if parsed is None or not valid_format:
        errors.append("Use uma URL com esquema http ou https e um domínio válido.")

    if parsed is None:
        host = ""
        uses_https = False
    else:
        uses_https = parsed.scheme.lower() == "https"
        try:
            host = _registrable_host(parsed.hostname or "")
        except ValueError:
            host = ""
            errors.append("O hostname informado não pôde ser interpretado.")

    ip_domain = False
    if host:
        try:
            ipaddress.ip_address(host)
            ip_domain = True
        except ValueError:
            pass

    # Heurística simples: mais de três rótulos antes do provável domínio público.
    labels = [label for label in host.split(".") if label]
    excess_subdomains = not ip_domain and len(labels) > 4

    normalized = text.lower()
    suspicious_words = sorted(
        {word for word in SUSPICIOUS_WORDS if re.search(rf"(?<![a-z0-9]){re.escape(word)}(?![a-z0-9])", normalized)}
    )

    shortened = host in SHORTENER_DOMAINS
    if not valid_format:
        suspicious_words = []

    return {
        "valid_format": valid_format,
        "uses_https": uses_https,
        "ip_domain": ip_domain,
        "excess_subdomains": excess_subdomains,
        "suspicious_words": suspicious_words,
        "shortened": shortened,
        "errors": errors,
    }

