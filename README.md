# Next Gen AI

### One interface. Multiple AI engines. Smarter research.

**Next Gen AI** is an API-powered, multi-provider AI application developed by **Rahan**. It brings together multiple AI models, configurable reasoning, dynamic web research, code execution, and independent AI review in a unified conversational interface.

The project explores a practical question: instead of relying on a single AI model, what can an application achieve by coordinating different models, tools, and verification stages?

\<p align="center">   \<a href="[https://next-generation-ai.streamlit.app/](https://next-generation-ai.streamlit.app/)">     \<strong>🚀 Try Next Gen AI — Live Demo\</strong>   \</a> \</p>

\<p align="center">
&#x20; \<a href="[https://github.com/MdRahan/next-gen-ai](https://github.com/MdRahan/next-gen-ai)">GitHub Repository\</a>
&#x20; ·
&#x20; \<a href="#features">Features\</a>
&#x20; ·
&#x20; \<a href="#architecture">Architecture\</a>
\</p>

---

## Overview

Next Gen AI is an AI application built around multiple model providers rather than a single fixed model.

It combines conversational AI with external research tools, optional code execution, and multi-stage answer evaluation. The application is designed to make model capabilities more useful through orchestration, tool integration, and additional verification.

The underlying language models are accessed through APIs. Next Gen AI does not claim to train or modify their underlying model weights.

## Features

### 1. Multi-Provider AI Engine

- Multiple AI model providers integrated into one application.
- Separate Flash and Flagship model experiences.
- Provider routing and fallback mechanisms where configured.
- Model-specific request handling and reasoning controls.
- Configurable thinking levels, subject to individual provider capabilities.

### 2. Dynamic Web Research

- Search driven by the user's actual question rather than a small fixed collection of search topics.
- Google Search grounding through supported Gemini integrations.
- General web-search fallbacks.
- News-oriented retrieval.
- URL reading and source extraction.
- Retrieved evidence can be supplied to the selected answer model.

### 3. Weather and Environmental Information

- Structured weather retrieval through Open-Meteo.
- Location-based weather queries.
- Temperature, humidity, wind, precipitation, and other available weather information.
- Air-quality information, including AQI and particulate matter where supported.

### 4. Multi-Stage Reasoning and Review

- Configurable reasoning effort.
- Pre-flight task and edge-case checks for eligible requests.
- Independent AI review through separate provider routes.
- Review feedback can trigger an additional correction attempt.
- Targeted deterministic checks for selected mathematical and coding issues.

The review system is designed to catch potential mistakes, not to guarantee that every answer is correct.

### 5. Code Execution

- Supported code-interpreter integration.
- Execution output can be incorporated into the response.
- Distinction between reported execution results and independently verified results.

### 6. File and Conversation Support

- File uploads for supported formats.
- Image and document-aware workflows where supported by the selected model.
- Conversation context and summarization.
- Chat persistence and conversation import/export.

### 7. User Experience

- Dedicated user and assistant message layouts.
- Adjustable reasoning settings.
- Response copying, retrying, and continuation.
- Request and provider diagnostics.
- A unified conversational interface.

---

## Architecture

Next Gen AI uses an orchestration-based architecture.

```text
                   USER
                     |
                     v
             NEXT GEN AI INTERFACE
                     |
                     v
             REQUEST ORCHESTRATOR
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Context    Research    Task Checks
       Manager    Layer       & Routing
          |          |          |
          +----------+----------+
                     |
                     v
              AI MODEL ROUTER
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Gemini    OpenRouter    Groq
          |          |          |
          +----------+----------+
                     |
                     v
              RESPONSE GENERATION
                     |
                     v
              INDEPENDENT REVIEW
                     |
               +-----+-----+
               |           |
              PASS        REVISE
               |           |
               |       CORRECTION
               |           |
               +-----+-----+
                     |
                     v
               FINAL RESPONSE
```

*This is a conceptual representation. Actual routing, available tools, and review stages depend on the selected model, provider configuration, and request.*

## Technology

The project uses an API-based architecture with technologies and services including:

| Technology / Service     | Purpose                                     |
| ------------------------ | ------------------------------------------- |
| Python                   | Application logic                           |
| Streamlit                | Interactive application interface           |
| Google Gemini API        | AI inference and supported search grounding |
| OpenRouter API           | Multi-model access and routing              |
| Groq API                 | AI inference and supported code execution   |
| Open-Meteo               | Weather and environmental data              |
| External search services | Web research and information retrieval      |

Availability and functionality depend on provider APIs, model support, account limits, and configuration.

## Live Application

The hosted application is the easiest way to experience Next Gen AI.

[**Open Next Gen AI**](YOUR_DEPLOYED_APP_URL)

No local installation is required to use the hosted version.

## Running Locally

For developers who want to explore the application source:

1. Clone the repository.

   ```bash
   git clone https://github.com/MdRahan/next-gen-ai.git
   cd next-gen-ai
   ```

2. Install the dependencies specified by the project.

   ```bash
   pip install -r requirements.txt
   ```

3. Configure the required API credentials using Streamlit secrets or environment variables, according to the application's configuration.

4. Start the Streamlit application.

   ```bash
   streamlit run app.py
   ```

*Note: Local execution requires the project's dependency file and valid credentials for the providers and services you intend to use.*

## API Configuration and Security

Next Gen AI connects to external AI providers and services.

- API credentials should be stored securely.
- Never commit API keys, tokens, passwords, or private credentials to GitHub.
- Use Streamlit secrets or an appropriate environment-variable configuration.
- Provider usage limits and pricing are determined by the respective services.
- Optional paid integrations should be enabled deliberately.
- External search results and uploaded content should be treated as untrusted input.

## Important Limitations

Next Gen AI is an actively developed project.

- Different models have different reasoning and tool capabilities.
- Provider availability, API limits, and fallback behavior can affect responses.
- Web research may occasionally return incomplete or outdated information.
- Independent AI review reduces some risks but does not guarantee correctness.
- Deterministic verification currently covers selected cases rather than all mathematical or programming problems.
- AI-generated answers should be independently checked when accuracy is important.

## Project Vision

The long-term goal is to explore how multiple AI systems can work together through structured orchestration, external tools, independent evaluation, and evidence-based correction.

Rather than treating a language model as the entire product, Next Gen AI treats the application around the model as an important part of building a useful AI system.

The project will continue evolving as new models, tools, and evaluation techniques become available.

## Developer

**Rahan**
Creator and Developer of Next Gen AI

- GitHub: [@MdRahan](https://github.com/MdRahan)
- Repository: [next-gen-ai](https://github.com/MdRahan/next-gen-ai)

## Acknowledgements

Next Gen AI builds upon publicly available AI models, APIs, and developer services. Their respective providers retain ownership of their services, models, and trademarks.

---

\<p align="center">
&#x20; \<strong>Next Gen AI\</strong>\<br>
&#x20; Built by Rahan.
\</p>
