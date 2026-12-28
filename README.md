# 🛡️ PhishDetect – Detector de Phishing

Ferramenta educacional em Python para análise estática de URLs. O projeto utiliza Streamlit, Pandas, Plotly e Pytest para apresentar sinais heurísticos, pontuação de risco, histórico e dashboard.

> Esta ferramenta não confirma que uma URL é segura ou maliciosa. A ausência de sinais suspeitos não significa segurança. O PhishDetect não substitui soluções profissionais de segurança.

## Avisos importantes

- Nenhum link é acessado automaticamente.
- Downloads, scripts e conteúdos das URLs não são executados.
- Nenhuma URL é armazenada em arquivo por padrão; o histórico fica apenas na sessão do Streamlit.
- O projeto não coleta dados pessoais desnecessários.
- Os testes usam URLs fictícias reservadas para documentação.

## Estrutura

```text
PhishDetect/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── config.py
├── modules/
│   ├── __init__.py
│   ├── url_analyzer.py
│   └── risk_engine.py
├── data/
├── reports/
├── tests/
└── assets/
```

## Compatibilidade com Python

Use Python 3.14.6 quando disponível no ambiente. A compatibilidade das bibliotecas depende da disponibilidade de versões compatíveis.

Valide a instalação:

```powershell
python --version
python -m pip --version
python -m pip install --dry-run -r requirements.txt
```

## Instalação no Windows

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Executar

```powershell
streamlit run app.py
```

Abra o endereço exibido pelo Streamlit, normalmente `http://localhost:8501`.

## Executar testes

```powershell
python -m pytest
```

## Exemplos fictícios

- `https://exemplo.test/ajuda`
- `http://192.0.2.1/login/verify-account`
- `https://um.dois.tres.quatro.cinco.example.test/`
- `https://bit.ly/ficticio`

Os exemplos `.test` e o endereço IPv4 reservado são adequados para testes documentais e não representam destinos autorizados para navegação.

## Funcionalidades

- Validação de esquema e formato básico.
- Detecção de domínio IP.
- Heurística de excesso de subdomínios.
- Identificação de palavras suspeitas.
- Lista estática de encurtadores conhecidos.
- Verificação do uso de HTTPS.
- Pontuação e classificação de risco baixo, médio e alto.
- Histórico da sessão e dashboard.
- Exportação do histórico em CSV.

## Demonstração da aplicação

![PhishDetect - Captura da aplicação](assets/PhishDetect%20assets.png)

## Autor

Fabio Colangelo

GitHub: https://github.com/fabiocolangelo-sec

---

*Projeto educacional desenvolvido para estudos e demonstração de conhecimentos em Python e cibersegurança.*