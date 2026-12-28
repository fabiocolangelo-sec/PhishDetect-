import io
from datetime import datetime

import pandas as pd
import plotly.express as px
import streamlit as st

from config import APP_TITLE
from modules.risk_engine import classify_risk, risk_score
from modules.url_analyzer import analyze_url


st.set_page_config(page_title=APP_TITLE, page_icon="🛡️", layout="wide")


def csv_bytes(rows: list[dict]) -> bytes:
    return pd.DataFrame(rows).to_csv(index=False).encode("utf-8")


def metric_card(label: str, value: str, help_text: str) -> None:
    st.metric(label, value, help=help_text)


st.title(f"🛡️ {APP_TITLE}")
st.caption(
    "Ferramenta educacional de análise estática de URLs. Não substitui soluções "
    "profissionais de segurança."
)

with st.sidebar:
    st.header("Sobre")
    st.write(
        "O PhishDetect aplica heurísticas locais a URLs informadas. "
        "Nenhum link é acessado e nenhum conteúdo remoto é executado."
    )
    st.warning(
        "Ausência de sinais suspeitos não confirma que uma URL é segura. "
        "Consulte fornecedores especializados antes de tomar decisões de segurança."
    )

if "history" not in st.session_state:
    st.session_state.history = []

url = st.text_input(
    "URL para analisar",
    placeholder="https://exemplo-ficticio.test/login",
    help="Use preferencialmente URLs fictícias para testes.",
)

analyze = st.button("Analisar URL", type="primary", use_container_width=True)

if analyze:
    if not url.strip():
        st.error("Informe uma URL.")
    else:
        result = analyze_url(url)
        score = risk_score(result)
        level = classify_risk(score)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        record = {
            "timestamp": timestamp,
            "url": url,
            "score": score,
            "risk": level,
            "https": result["uses_https"],
        }
        st.session_state.history.append(record)

        st.subheader("Resultado")
        left, middle, right = st.columns(3)
        with left:
            metric_card("Pontuação", f"{score}/100", "Pontuação acumulada das heurísticas.")
        with middle:
            metric_card("Classificação", level.upper(), "Faixa: baixo, médio ou alto.")
        with right:
            metric_card("HTTPS", "Sim" if result["uses_https"] else "Não", "Indica o esquema informado.")

        if level == "alto":
            st.error("Risco alto segundo as heurísticas locais.")
        elif level == "médio":
            st.warning("Risco médio segundo as heurísticas locais.")
        else:
            st.success("Risco baixo segundo as heurísticas locais.")

        st.caption(
            "Esta classificação é indicativa e não prova maliciosidade ou segurança."
        )

        indicators = [
            ("Formato válido", result["valid_format"]),
            ("Domínio é IP", result["ip_domain"]),
            ("Excesso de subdomínios", result["excess_subdomains"]),
            ("Palavras suspeitas", bool(result["suspicious_words"])),
            ("URL encurtada", result["shortened"]),
            ("HTTPS", result["uses_https"]),
        ]
        indicator_df = pd.DataFrame(indicators, columns=["Indicador", "Ativado"])
        st.dataframe(indicator_df, use_container_width=True, hide_index=True)

        if result["suspicious_words"]:
            st.write("Palavras suspeitas encontradas: " + ", ".join(result["suspicious_words"]))
        if result["errors"]:
            st.write("Observações:")
            for error in result["errors"]:
                st.write(f"- {error}")

st.divider()
st.subheader("Histórico desta sessão")

history = st.session_state.history
if history:
    history_df = pd.DataFrame(history)
    st.dataframe(history_df, use_container_width=True, hide_index=True)

    dashboard_left, dashboard_right = st.columns(2)
    with dashboard_left:
        counts = history_df["risk"].value_counts().reset_index()
        counts.columns = ["risco", "quantidade"]
        fig = px.pie(counts, names="risco", values="quantidade", title="Distribuição de risco")
        st.plotly_chart(fig, use_container_width=True)
    with dashboard_right:
        fig = px.bar(
            history_df,
            x="timestamp",
            y="score",
            color="risk",
            title="Pontuação por análise",
            labels={"timestamp": "Data/hora", "score": "Pontuação"},
        )
        st.plotly_chart(fig, use_container_width=True)

    st.download_button(
        "Exportar histórico como CSV",
        data=csv_bytes(history),
        file_name="phishdetect_relatorio.csv",
        mime="text/csv",
    )
else:
    st.info("Nenhuma análise realizada nesta sessão.")

