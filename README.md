# 🤖 Next Gen AI

### One Interface. Multiple AI Engines. Smarter Research.

**Next Gen AI** is an API-powered, multi-model AI platform created and developed by **Rahan**.

It combines multiple AI engines, configurable reasoning, dynamic web research, code execution, and independent AI evaluation into one unified conversational experience.

The goal is simple: build a smarter AI system by coordinating multiple models, tools, and verification stages rather than relying on a single model.

---

## 🚀 Live Application

### [Launch Next Gen AI](https://next-generation-ai.streamlit.app/)

[GitHub Repository](https://github.com/MdRahan/next-gen-ai)

---

## 🧠 AI Model Lineup

| Model | Description |
|---|---|
| **Next Gen AI Flash** | Fast, everyday AI assistance. |
| **Next Gen AI Flagship** | Advanced reasoning and complex problem-solving. |
| **Next Gen AI Flagship Pro** | Premium multi-model reasoning and independent evaluation. |
| **Next Gen AI Flagship Ultra** | Advanced AI experience with powerful model routing and research capabilities. |

*Capabilities depend on the selected tier, model configuration, and available tools.*

---

## ✨ Features

### 1. Multi-Model Intelligence
- Multiple AI engines coordinated through one platform.
- Dedicated Flash and Flagship experiences.
- Intelligent model routing and fallback mechanisms.
- Model-specific reasoning configurations.
- Adjustable thinking levels.
- Unified interface across different AI engines.

### 2. Dynamic Web Research
- Research based on the user's actual question.
- Multiple web-search and information-retrieval pathways.
- News-oriented information retrieval.
- Direct webpage reading and content extraction.
- Retrieved evidence integrated into AI responses.
- Optional model-controlled web search through supported integrations.

### 3. Multi-Stage Reasoning & Independent Review
- Pre-flight task and edge-case analysis for eligible requests.
- Independent evaluation using separate AI engines.
- Structured review verdicts: PASS, REVISE, or UNCERTAIN.
- Automatic correction attempts using reviewer feedback.
- Targeted deterministic checks for selected mathematical and coding errors.

### 4. Code Execution
- Integrated code-interpreter capabilities through supported AI engines.
- Execution results incorporated into responses.
- Distinction between reported execution results and independently verified results.

### 5. Weather & Environmental Intelligence
- Location-based weather retrieval.
- Current temperature and feels-like temperature.
- Humidity, wind, and precipitation information.
- Air-quality information, including AQI, PM2.5, and PM10 where supported.

### 6. File & Conversation Management
- File uploads for supported formats.
- Image and document-aware workflows where supported.
- Conversation context management and summarization.
- Persistent chat history.
- Conversation import and export.

### 7. User Experience & Diagnostics
- Dedicated user and AI message layouts.
- Adjustable reasoning settings.
- Copy, retry, and continue response controls.
- Model and request diagnostics.
- Performance and timing information.

---

## 🏗️ System Architecture

Next Gen AI uses a multi-stage orchestration architecture.

```text
                         USER
                           |
                           v
                     NEXT GEN AI
                       INTERFACE
                           |
                           v
                    INTELLIGENCE CORE
                           |
              +------------+------------+
              |            |            |
              v            v            v
           CONTEXT      RESEARCH       TASK
           MANAGER       ENGINE      ANALYSIS
              |            |            |
              +------------+------------+
                           |
                           v
                       MODEL ROUTER
                           |
              +------------+------------+
              |            |            |
              v            v            v
            FLASH       FLAGSHIP     FLAGSHIP PRO
                           |
                     FLAGSHIP ULTRA
                           |
                           v
                   RESPONSE GENERATION
                           |
                           v
                    INDEPENDENT REVIEW
                           |
                      +----+----+
                      |         |
                     PASS      REVISE
                      |         |
                      |     CORRECTION
                      |         |
                      +----+----+
                           |
                           v
                     FINAL RESPONSE
```

*Conceptual architecture. Actual routing and processing stages depend on the selected tier and request.*

---

## 🛠️ Technology

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web interface |
| Multi-model AI APIs | Language intelligence and reasoning |
| AI routing infrastructure | Model selection and orchestration |
| External research services | Dynamic web intelligence |
| Open-Meteo | Weather and environmental information |

The underlying AI models are accessed through APIs. Next Gen AI focuses on orchestration and application-level intelligence rather than training the underlying model weights.

---

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/MdRahan/next-gen-ai.git
cd next-gen-ai
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API credentials

Configure the credentials required by your selected AI engines and external services.

For Streamlit deployments, use Streamlit Secrets. Never commit API keys or private credentials to GitHub.

### 4. Start the application

```bash
streamlit run app.py
```

---

## 🔐 Security & Reliability

- Secure API credential handling.
- Input validation and untrusted-content safeguards.
- URL retrieval protections against private and internal network destinations.
- Configurable usage limits.
- Independent AI review for eligible requests.
- Targeted deterministic verification.

AI review and automated checks reduce certain risks but do not guarantee that every response is correct.

---

## ⚠️ Limitations

Next Gen AI is an actively developed project.

- AI capabilities vary between model tiers.
- Reasoning configurations depend on underlying model support.
- External research can return incomplete or outdated information.
- Provider availability and API limits can affect performance.
- Verification covers selected cases rather than every possible mathematical or programming problem.

---

## 🎯 Project Vision

The vision behind Next Gen AI is to build an intelligent platform where multiple AI engines, research tools, and verification systems work together.

The project explores:

- Multi-model collaboration.
- Dynamic access to external information.
- Structured reasoning and task analysis.
- Independent AI evaluation.
- Automated correction.
- Tool-assisted computation.
- Evidence-based response generation.

**The goal is not simply to connect AI models. It is to build a smarter system around them.**

---

## 👨‍💻 Creator & Developer

**Md Rakibul Islam Rahan**

Creator and Developer of Next Gen AI.

- GitHub: [@MdRahan](https://github.com/MdRahan)
- Repository: [Next Gen AI](https://github.com/MdRahan/next-gen-ai)
- Live Application: [next-generation-ai.streamlit.app](https://next-generation-ai.streamlit.app/)

---

## 🙌 Acknowledgements

Next Gen AI builds upon AI models, APIs, open-source technologies, and external developer services. Their respective owners retain ownership of their models, services, and trademarks.

---

### Next Gen AI

**Built with ambition. Designed for intelligence. Developed by Md Rakibul Islam Rahan.**

---

### LICENSE

**This project is licensed under MIT License. Check the LICENSE file for more information.**
