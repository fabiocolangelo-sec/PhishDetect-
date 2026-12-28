# PhishDetect – Detector de Phishing

Ferramenta educacional em Python para análise estática de URLs. O projeto usa
Streamlit, Pandas, Plotly e Pytest para apresentar sinais heurísticos,
pontuação de risco, histórico e dashboard.

> Esta ferramenta não confirma que uma URL é segura ou maliciosa. Ausência de
> sinais suspeitos não significa segurança. O PhishDetect não substitui soluções
> profissionais de segurança.

## Avisos importantes

- Nenhum link é acessado automaticamente.
- Downloads, scripts e conteúdos das URLs não são executados.
- Nenhuma URL é armazenada em arquivo por padrão; o histórico fica apenas na
  sessão do Streamlit.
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

Use Python 3.14.6 quando disponível no ambiente. A compatibilidade das
bibliotecas depende da publicação de wheels/builds compatíveis com essa versão;
antes da execução, valide:

```powershell
python --version
python -m pip --version
python -m pip install --dry-run -r requirements.txt
```

Se alguma dependência ainda não tiver suporte para a versão instalada, use um
ambiente virtual com uma versão suportada pelas bibliotecas e registre a
limitação em vez de afirmar compatibilidade automática. O código não depende
de recursos exclusivos do Python 3.14.

## Instalação no Windows

Na pasta do projeto:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Se a política do PowerShell bloquear a ativação:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Alternativamente, ative o ambiente com `.\.venv\Scripts\activate.bat` no
Prompt de Comando.

## Executar

```powershell
streamlit run app.py
```

Abra a URL exibida pelo Streamlit, normalmente `http://localhost:8501`.

## Executar testes

```powershell
python -m pytest
```

## Exemplos fictícios

- `https://exemplo.test/ajuda`
- `http://192.0.2.1/login/verify-account`
- `https://um.dois.tres.quatro.cinco.example.test/`
- `https://bit.ly/ficticio`

Os exemplos `.test` e o endereço IPv4 reservados são adequados para testes
documentais e não representam destinos autorizados para navegação.

## Funcionalidades

- validação de esquema e formato básico;
- detecção de domínio IP;
- heurística de excesso de subdomínios;
- palavras suspeitas;
- lista estática de encurtadores conhecidos;
- verificação do uso de HTTPS;
- pontuação e classificação baixo/médio/alto;
- histórico da sessão e dashboard;
- exportação do histórico em CSV.


## Demonstração da aplicação

### Resultado da análise de URL

![Resultado da análise](assets/resultado-analise.png)

### Histórico e dashboard

![Histórico e dashboard](assets/dashboard-historico.png)