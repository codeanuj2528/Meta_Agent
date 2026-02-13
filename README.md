## Meta-Agent with LangGraph and Groq

This is a production-grade agent designed to triage GitHub issues for the Aden Hive repository. It handles messy real-world data and complex edge cases.

## Core Features
1. **Stateful Orchestration**: Uses **LangGraph** to manage the triage-to-research flow.
2. **AI Engine**: Powered by **ChatGroq (Llama-3-70b)** for high-speed, expert-level analysis.
3. **Edge Case Engine**: Specifically programmed to handle:
   - Empty or vague issue descriptions.
   - Promotional spam or bot-generated noise.
   - Massive log files (extracting only the relevant error).
   - Ambiguous requests (asking the right clarifying questions).
   - Duplicate symptom detection.
   - Toxic or inappropriate content filtering.
   - Multi-language support.

## Setup
1. **API Key**: Place your Groq API key in a `.env` file:
   ```env
   GROQ_API_KEY=your_key_here
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run
1. Run the agent locally:
   ```bash
   python agent.py
   ```
2. Push to GitHub to show your work:
   ```bash
   git add .
   git commit -m "Upgrade to production-grade LangGraph Meta-Agent"
   git push
   ```
