# Clara AI Automation Pipeline

This project implements an automation workflow that converts demo call transcripts and onboarding transcripts into structured AI voice agent configurations.

The system simulates the real Clara onboarding workflow where human conversations are transformed into deployable AI agents.

---

## Architecture

Demo Transcript
→ Extraction Engine
→ Account Memo JSON
→ Agent Spec Generator
→ Store Version v1

Onboarding Transcript
→ Update Engine
→ Generate Version v2
→ Changelog

---

## Features

- Structured extraction of operational rules from transcripts
- Versioned agent configuration (v1 → v2)
- Idempotent batch pipeline
- Logging and pipeline metrics
- Validation for missing information
- Dashboard viewer for account configurations
- Change comparison between agent versions

---

## Folder Structure

dataset/ – demo and onboarding transcripts
scripts/ – automation pipeline
dashboard/ – Streamlit dashboard
outputs/ – generated configurations

## Running the Pipeline

python scripts/pipeline.py

## Running the Dashboard

streamlit run dashboard/viewer.py


---

## Example Output

Each account generates:

outputs/accounts/acc_1/

v1/
memo.json
agent_spec.json

v2/
memo.json
agent_spec.json

changes.json

---

## Design Choices

- Rule-based extraction avoids hallucination.
- Versioned configuration preserves demo vs onboarding assumptions.
- Idempotent pipeline ensures repeated runs do not corrupt outputs.

---

## Future Improvements

- LLM-based extraction
- n8n workflow orchestration
- Database storage for accounts
- Production monitoring