# Incident-triage-bot

# 🚨 AI Incident Triage Bot

An AI-powered support ticket analyzer built with LangChain, Groq (LLaMA 3.1), and Streamlit.

## What it does
- 🏷️ Classifies incidents (Storage, Network, Compute, Cloud, Auth)
- 🔴 Assigns priority (P1 Critical → P4 Low)
- 🔍 Suggests likely root cause
- 🛠️ Recommends resolution steps
- ⚠️ Flags tickets that need escalation

## Tech Stack
- **LangChain** — LLM orchestration
- **Groq + LLaMA 3.1** — Fast inference
- **Streamlit** — Web UI
- **Python** — Core language

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Inspiration
Built from 2+ years of resolving 6,000+ enterprise incidents at HPE.