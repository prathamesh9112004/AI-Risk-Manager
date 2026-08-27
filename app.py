import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from risk_engine.engine import assess_risk


st.set_page_config(
    page_title="AI Risk Manager",
    page_icon="🛡️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .risk-card {
        padding: 18px;
        border-radius: 14px;
        border: 1px solid #e5e7eb;
        background: #ffffff;
        margin-bottom: 10px;
    }
    .small-muted { color: #6b7280; font-size: 0.9rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🛡️ AI Risk Manager")
st.caption("Explainable AI risk assessment • evidence • mitigation • audit-ready output")

with st.sidebar:
    st.header("Assessment Settings")
    system_name = st.text_input("AI System Name", "Customer Support AI")
    deployment = st.selectbox(
        "Deployment Context",
        ["General", "Internal productivity", "High-impact decision"],
    )
    data_sensitivity = st.selectbox(
        "Data Sensitivity",
        ["Unknown", "Low", "Medium", "High"],
    )
    human_oversight = st.checkbox("Human oversight available", value=True)

    st.divider()
    st.markdown("**Scoring**")
    st.markdown("Likelihood × Impact → 1–25")
    st.markdown("🟢 Low  • 🟡 Moderate  • 🟠 High  • 🔴 Critical")

example = (
    "A customer-support chatbot uses customer names, email addresses and "
    "conversation history. It generates responses using an external LLM API. "
    "We have not completed bias testing or red-team testing. The bot may "
    "answer questions about account information and is used by customers "
    "from different regions."
)

description = st.text_area(
    "Describe the AI system, data, users, decisions, integrations and known limitations",
    value=example,
    height=220,
)

assess_button = st.button("🔎 Assess AI Risk", type="primary", use_container_width=True)

if assess_button:
    if len(description.strip()) < 20:
        st.error("Please provide at least 20 characters describing the AI system.")
        st.stop()

    result = assess_risk(
        description=description,
        system_name=system_name,
        deployment=deployment,
        data_sensitivity=data_sensitivity,
        human_oversight=human_oversight,
    )
    st.session_state["assessment"] = result

result = st.session_state.get("assessment")

if not result:
    st.info("Enter a system description and click **Assess AI Risk** to generate the risk profile.")
    st.markdown("### What the prototype checks")
    cols = st.columns(3)
    cards = [
        ("⚖️", "Fairness", "Bias, demographic impact and unequal outcomes"),
        ("🔐", "Privacy & Security", "Sensitive data, APIs, credentials and abuse risks"),
        ("🎯", "Reliability", "Hallucination, testing and human oversight"),
        ("🔎", "Transparency", "Explainability, documentation and model limitations"),
        ("📋", "Governance", "Ownership, auditability and high-impact use"),
        ("🛠️", "Mitigation", "Prioritized controls matched to findings"),
    ]
    for col, (icon, title, body) in zip(cols * 2, cards):
        with col:
            st.markdown(f"### {icon} {title}")
            st.write(body)
    st.stop()

overall = result["overall"]
st.subheader("Risk Overview")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Overall Score", f'{overall["score"]}/25')
c2.metric("Overall Level", overall["level"])
c3.metric("Risk Areas", len(result["categories"]))
c4.metric("Priority Actions", len(result["priority_actions"]))

st.success(overall["summary"])

df = pd.DataFrame([
    {
        "Category": x["category"],
        "Likelihood": x["likelihood"],
        "Impact": x["impact"],
        "Score": x["score"],
        "Level": x["level"],
    }
    for x in result["categories"]
])

left, right = st.columns(2)
with left:
    fig = px.bar(
        df.sort_values("Score"),
        x="Score",
        y="Category",
        orientation="h",
        range_x=[0, 25],
        text="Score",
        title="Risk Score by Category",
    )
    fig.update_layout(height=430, margin=dict(l=10, r=10, t=55, b=10))
    st.plotly_chart(fig, use_container_width=True)

with right:
    matrix = px.scatter(
        df,
        x="Likelihood",
        y="Impact",
        size="Score",
        text="Category",
        range_x=[0.5, 5.5],
        range_y=[0.5, 5.5],
        title="Likelihood × Impact Matrix",
    )
    matrix.update_traces(textposition="top center")
    matrix.update_layout(height=430, margin=dict(l=10, r=10, t=55, b=10))
    st.plotly_chart(matrix, use_container_width=True)

st.subheader("Detailed Findings")

for item in result["categories"]:
    icon = {"Critical": "🔴", "High": "🟠", "Moderate": "🟡", "Low": "🟢"}[item["level"]]
    with st.expander(f'{icon} {item["category"]} — {item["level"]} ({item["score"]}/25)'):
        a, b, c = st.columns(3)
        a.metric("Likelihood", item["likelihood"])
        b.metric("Impact", item["impact"])
        c.metric("Score", item["score"])

        if item["evidence"]:
            st.markdown("**Detected risk signals**")
            st.write(", ".join(e["signal"] for e in item["evidence"]))
        else:
            st.write("No strong signal detected from the provided description.")

        st.markdown("**Recommended controls**")
        for rec in item["recommendations"]:
            st.markdown(f"- {rec}")

st.subheader("🚨 Priority Mitigation Plan")
for idx, action in enumerate(result["priority_actions"], start=1):
    st.markdown(f"**{idx}. [{action['category']}]** {action['action']}")

st.subheader("Audit Record")
audit_json = json.dumps(result, indent=2)
st.download_button(
    "⬇️ Download JSON Risk Report",
    data=audit_json,
    file_name="ai_risk_assessment.json",
    mime="application/json",
)

st.caption(
    f'Methodology: {result["methodology"]} • Generated: {result["generated_at"]}'
)
