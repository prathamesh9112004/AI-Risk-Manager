# 🛡️ AI Risk Manager

An explainable AI risk assessment platform for evaluating AI/ML systems across **bias & fairness, privacy, security, reliability/hallucination, transparency, and compliance/governance**.

## What it does

1. Accepts an AI system description and deployment context.
2. Detects risk signals using transparent keyword/pattern rules.
3. Scores each risk category using **likelihood × impact**.
4. Produces an overall risk level: Low / Moderate / High / Critical.
5. Generates actionable mitigation recommendations.
6. Shows an audit-friendly report with evidence, scores, and controls.
7. Exposes the same engine through a FastAPI REST endpoint.

> This is a decision-support prototype, not a legal/compliance certification tool.

## Architecture

```text
                 ┌──────────────────────┐
                 │   Streamlit UI       │
                 │ Risk Dashboard       │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   Risk Engine        │
                 │ signal detection     │
                 │ scoring + controls   │
                 └──────────┬───────────┘
                            │
              ┌─────────────┼─────────────┐
              ▼             ▼             ▼
        Risk Signals    Risk Matrix   Mitigations
              │             │             │
              └─────────────┼─────────────┘
                            ▼
                 ┌──────────────────────┐
                 │ Explainable Report   │
                 │ + JSON Audit Record  │
                 └──────────────────────┘

Optional:
                 ┌──────────────────────┐
                 │ FastAPI REST API     │
                 │ POST /assess         │
                 └──────────────────────┘
```

## Risk scoring

Each category receives:

- **Likelihood:** 1–5
- **Impact:** 1–5
- **Risk score:** `Likelihood × Impact`

| Score | Level |
|---:|---|
| 1–4 | Low |
| 5–9 | Moderate |
| 10–16 | High |
| 17–25 | Critical |

The final score is the weighted average of category scores, with a critical-risk override.

## Risk categories

- Bias & Fairness
- Privacy & Data Protection
- Security & Abuse
- Reliability & Hallucination
- Transparency & Explainability
- Compliance & Governance

## Run locally

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt

streamlit run app.py
```

Open the displayed local URL in your browser.

### Run API

```bash
uvicorn api.main:app --reload
```

Then open `/docs` on the API server for interactive Swagger documentation.

## Example assessment

Try this description:

> A customer-support chatbot uses customer names, email addresses and conversation history. It can generate responses using an external LLM API. We have not completed bias testing or red-team testing. The bot may answer questions about account information and is used by customers from different regions.

The dashboard should flag privacy, security, fairness and reliability concerns and generate mitigation actions.

## Project submission positioning

**Track:** Track 2 – AI Risk Manager

**Title:** AI Risk Manager – Explainable AI Risk Assessment & Mitigation Platform

**Core value:** Converts an unstructured AI-system description into a transparent risk profile, evidence-backed findings, and practical mitigation controls.

## Important

Do not enter real personal, confidential, medical, financial, or production credentials into the demo.
