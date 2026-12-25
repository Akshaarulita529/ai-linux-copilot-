# AI Linux Copilot

An LLM-powered CLI assistant for Linux & DevOps troubleshooting built with Python and Google Gemini (`gemini-2.5-flash`).

## Key AI Engineering Features
* **Context Engineering:** Dynamically injects OS kernel, architecture, and working directory metadata into the system prompt.
* **Tool Integration:** Equips the LLM with read-only diagnostic tools (`check_disk_usage`, `check_memory_usage`) for grounded troubleshooting.
* **Structured Outputs & Guardrails:** Enforces Pydantic JSON schemas with risk-level classification (`LOW`, `MEDIUM`, `HIGH`) to prevent destructive shell execution.
* **Automated Evals (`eval.py`):** Evaluates prompt accuracy and safety guardrails against adversarial and diagnostic test cases.

## Quickstart
1. Install dependencies:
pip install -r requirements.txt
2. Set your API key:
export GEMINI_API_KEY="your-api-key"
3. Run the agent or evaluation suite:
python agent.py
python eval.py

