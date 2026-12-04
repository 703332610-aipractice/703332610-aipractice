<a href="https://github.com/703332610-aipractice">
  <img src="assets/header.svg" alt="Hrushikesh Das — AI Engineer · LLM Systems · Agentic AI" width="100%"/>
</a>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=703332610-aipractice&label=PROFILE%20VIEWS&color=7C3AED&style=for-the-badge" alt="Profile views"/>
  <a href="https://github.com/703332610-aipractice?tab=followers"><img src="https://img.shields.io/github/followers/703332610-aipractice?label=FOLLOWERS&style=for-the-badge&logo=github&color=0B1124&logoColor=white" alt="Followers"/></a>
  <a href="https://www.linkedin.com/in/hrushikesh-das-468101171"><img src="https://img.shields.io/badge/LINKEDIN-CONNECT-0A66C2?style=for-the-badge&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:703332610@genpact.com"><img src="https://img.shields.io/badge/EMAIL-ME-F472B6?style=for-the-badge&logo=maildotru&logoColor=white" alt="Email"/></a>
  <img src="https://img.shields.io/badge/OPEN%20TO-GenAI%20COLLABS-22D3EE?style=for-the-badge&logo=sparkfun&logoColor=white" alt="Open to GenAI collaborations"/>
</p>

<h2 align="center">⚡ <code>whoami</code></h2>

```python
class HrushikeshDas(AIEngineer):
    """Turning foundation models into production systems."""

    role       = "AI Engineer @ Genpact"
    based_in   = "Bengaluru, India 🇮🇳"
    focus      = ["LLM Systems", "Agentic AI", "RAG", "LLMOps", "Evaluation"]
    shipping   = "multi-agent workflows that survive contact with real users"
    in_the_lab = ["a GPT-style LLM from scratch in PyTorch",
                  "end-to-end LLMOps: feature pipelines → fine-tuning → RAG inference"]
    ask_me     = ["RAG that cites its sources", "agents + MCP", "evals", "prompt design"]
    motto      = "Trust me, I'm a programmer."

    def philosophy(self) -> str:
        return "Evals over vibes. Latency is a feature. Ship → measure → iterate."
```

<h2 align="center">🧠 Live Agent Trace</h2>

<p align="center"><sub>What happens when a recruiting agent goes looking for a GenAI engineer 👇</sub></p>

<img src="assets/agent-terminal.svg" alt="Animated terminal showing an AI agent planning, retrieving, calling tools and finding this profile" width="100%"/>

<h2 align="center">🏗️ How I Architect GenAI Systems</h2>

```mermaid
flowchart TD
    U(["👤 User / App"]) --> GW["🛡️ AI Gateway<br/>auth · rate limits · PII guard"]
    GW --> OR{"🧠 Orchestrator<br/>LangGraph agent"}
    OR <-->|plan| PL["📋 Planner<br/>task decomposition"]
    OR -->|retrieve| RAG[("🔎 Hybrid RAG<br/>dense + BM25 + rerank")]
    OR -->|act| TL["🔧 Tools via MCP<br/>APIs · SQL · code exec"]
    RAG --> LLM[["⚡ LLM Router<br/>GPT · Claude · Llama · Mistral"]]
    TL --> LLM
    LLM --> EV{"✅ Guardrails & Evals<br/>groundedness · safety"}
    LLM -.->|traces| OBS[("📈 Observability<br/>cost · latency · drift")]
    EV -.->|"fail → reflect"| OR
    EV ==>|"pass → grounded answer"| ANS(["💬 Response"])

    classDef core fill:#1E1B4B,stroke:#A78BFA,stroke-width:2px,color:#F8FAFC
    classDef data fill:#083344,stroke:#22D3EE,stroke-width:2px,color:#F8FAFC
    classDef safe fill:#3B0764,stroke:#F472B6,stroke-width:2px,color:#F8FAFC
    classDef io fill:#052E16,stroke:#34D399,stroke-width:2px,color:#F8FAFC
    class OR,PL,LLM core
    class RAG,TL,OBS data
    class GW,EV safe
    class U,ANS io
```

<h2 align="center">🎯 What I Bring to the Table</h2>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🔎 Retrieval-Augmented Generation</h3>
      Hybrid search, semantic chunking, query rewriting, cross-encoder re-ranking and GraphRAG — so answers are <b>grounded, cited and auditable</b>.
    </td>
    <td width="50%" valign="top">
      <h3>🤖 Agentic Systems</h3>
      Multi-agent orchestration with LangGraph, AutoGen &amp; Semantic Kernel. Tool use over <b>MCP</b>, memory, reflection loops and human-in-the-loop checkpoints.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🎛️ Model Customization</h3>
      Prompt engineering, LoRA / QLoRA fine-tuning, preference alignment (DPO), distillation and quantization for <b>fast, cheap inference</b>.
    </td>
    <td width="50%" valign="top">
      <h3>🚢 LLMOps &amp; Evaluation</h3>
      Eval harnesses (RAGAS, DeepEval, LLM-as-judge), tracing, guardrails, prompt CI/CD and <b>cost &amp; latency budgets</b> on Azure and AWS.
    </td>
  </tr>
</table>

<h2 align="center">🧰 Toolbox</h2>

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,pytorch,tensorflow,sklearn,fastapi,docker,kubernetes,azure,aws,gcp,githubactions,terraform,postgres,redis,mongodb,linux,git,vscode&perline=9&theme=dark" alt="Core tech stack"/>
</p>

<table align="center">
  <tr>
    <td align="right"><b>🧠&nbsp;Foundation&nbsp;Models</b></td>
    <td>
      <img src="https://img.shields.io/badge/Azure_OpenAI-0078D4?style=flat-square" alt="Azure OpenAI"/>
      <img src="https://img.shields.io/badge/Claude-D97757?style=flat-square&logo=claude&logoColor=white" alt="Claude"/>
      <img src="https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini"/>
      <img src="https://img.shields.io/badge/Llama-0467DF?style=flat-square&logo=meta&logoColor=white" alt="Llama"/>
      <img src="https://img.shields.io/badge/Mistral-FA520F?style=flat-square&logo=mistralai&logoColor=white" alt="Mistral"/>
      <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face"/>
      <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama"/>
    </td>
  </tr>
  <tr>
    <td align="right"><b>🤖&nbsp;Agents&nbsp;&amp;&nbsp;Orchestration</b></td>
    <td>
      <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain"/>
      <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white" alt="LangGraph"/>
      <img src="https://img.shields.io/badge/LlamaIndex-6E3FF3?style=flat-square" alt="LlamaIndex"/>
      <img src="https://img.shields.io/badge/Semantic_Kernel-512BD4?style=flat-square" alt="Semantic Kernel"/>
      <img src="https://img.shields.io/badge/AutoGen-0F6CBD?style=flat-square" alt="AutoGen"/>
      <img src="https://img.shields.io/badge/CrewAI-FF5A50?style=flat-square&logo=crewai&logoColor=white" alt="CrewAI"/>
      <img src="https://img.shields.io/badge/MCP-000000?style=flat-square&logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol"/>
    </td>
  </tr>
  <tr>
    <td align="right"><b>🔎&nbsp;Retrieval&nbsp;&amp;&nbsp;Vector&nbsp;DBs</b></td>
    <td>
      <img src="https://img.shields.io/badge/Azure_AI_Search-0078D4?style=flat-square" alt="Azure AI Search"/>
      <img src="https://img.shields.io/badge/Qdrant-DC244C?style=flat-square&logo=qdrant&logoColor=white" alt="Qdrant"/>
      <img src="https://img.shields.io/badge/pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="pgvector"/>
      <img src="https://img.shields.io/badge/FAISS-0467DF?style=flat-square&logo=meta&logoColor=white" alt="FAISS"/>
      <img src="https://img.shields.io/badge/Elasticsearch-005571?style=flat-square&logo=elasticsearch&logoColor=white" alt="Elasticsearch"/>
      <img src="https://img.shields.io/badge/Neo4j-4581C3?style=flat-square&logo=neo4j&logoColor=white" alt="Neo4j"/>
    </td>
  </tr>
  <tr>
    <td align="right"><b>🔬&nbsp;ML&nbsp;&amp;&nbsp;Deep&nbsp;Learning</b></td>
    <td>
      <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch"/>
      <img src="https://img.shields.io/badge/Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Transformers"/>
      <img src="https://img.shields.io/badge/PEFT_·_LoRA-FF9D00?style=flat-square&logo=huggingface&logoColor=white" alt="PEFT LoRA"/>
      <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
      <img src="https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white" alt="ONNX"/>
      <img src="https://img.shields.io/badge/CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="CUDA"/>
      <img src="https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter"/>
    </td>
  </tr>
  <tr>
    <td align="right"><b>🚢&nbsp;LLMOps&nbsp;&amp;&nbsp;Serving</b></td>
    <td>
      <img src="https://img.shields.io/badge/MLflow-0194E2?style=flat-square&logo=mlflow&logoColor=white" alt="MLflow"/>
      <img src="https://img.shields.io/badge/Weights_&_Biases-FFBE00?style=flat-square&logo=weightsandbiases&logoColor=black" alt="Weights and Biases"/>
      <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"/>
      <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"/>
      <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes"/>
      <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"/>
      <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"/>
      <img src="https://img.shields.io/badge/Gradio-F97316?style=flat-square&logo=gradio&logoColor=white" alt="Gradio"/>
    </td>
  </tr>
</table>

<h2 align="center">🧭 Engineering Principles</h2>

<div align="center">

| | Principle | In practice |
|:-:|:--|:--|
| `01` | **Evals before vibes** | If it isn't measured, it isn't shipped — golden sets, LLM-as-judge, regression gates. |
| `02` | **Retrieval over parameters** | Ground the model in fresh, owned data before reaching for fine-tuning. |
| `03` | **Route, don't overpay** | The cheapest token is the one you never send — small models first, escalate on need. |
| `04` | **Latency is a feature** | Users feel p95, not averages — stream, cache, batch, quantize. |
| `05` | **Autonomy is earned** | Agents get more freedom only as guardrails and evals prove they deserve it. |

</div>

<h2 align="center">📊 Neural Telemetry</h2>

<img src="assets/stats.svg" alt="Contribution telemetry: totals, streaks, weekly rhythm and 52-week signal" width="100%"/>

<p align="center"><sub>⚙️ Self-hosted &amp; refreshed daily by a GitHub Action — no third-party stats servers, no downtime.</sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/703332610-aipractice/703332610-aipractice/output/github-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/703332610-aipractice/703332610-aipractice/output/github-snake.svg"/>
  <img alt="Snake eating my contribution graph" src="https://raw.githubusercontent.com/703332610-aipractice/703332610-aipractice/output/github-snake-dark.svg" width="100%"/>
</picture>

<details>
<summary><b>🤫 Honest stats — click at your own risk</b></summary>
<br/>

```text
Coffee intake           ████████████░░  89%
Confidence              ████░░░░░░░░░░  27%
"I'll fix it later"     ██████████████  100%
Tests written           ██░░░░░░░░░░░░  11%
It works on my PC       ██████████████  100%
Using AI to code        █████████████░  95%
Understanding AI output ███░░░░░░░░░░░  18%
Prompts written today   ██████████████  100%
Replaced by LLM         ░░░░░░░░░░░░░░  0%   (for now)
Vibe coding             ██████████████  100%
Asking Claude to fix    ██████████████  100%
Actually reading docs   █░░░░░░░░░░░░░  6%
```

</details>

<img src="assets/footer.svg" alt="Models are commodities. Systems are the product." width="100%"/>
