# Generative AI Engineering

My learning path and projects for becoming a GenAI engineer: from how LLMs work, to building RAG and agent applications, to evaluating and deploying them.

Understand → Build → Evaluate → Deploy

## Roadmap

```mermaid
flowchart TD
    F["<b>1. Foundations</b><br/>Python · Git · APIs and JSON<br/>Math basics · ML and DL basics<br/>Neural networks · Transformers"]
    L["<b>2. LLM fundamentals</b><br/>Tokens · Context window · Attention<br/>Pretraining · Decoding · Hallucination<br/>Prompting · System prompts · Ollama"]
    A["<b>3. LLM app development</b><br/>Model APIs · Tool calling<br/>Structured output · Streaming<br/>Error handling · FastAPI"]
    R["<b>4. RAG</b><br/>Chunking · Embeddings · Vector DB<br/>Semantic search · Citations<br/>Hybrid search · Reranking · Query rewriting"]
    G["<b>5. AI agents</b><br/>Agent loop · Planning · Memory<br/>Multi-agent · Human-in-the-loop<br/>LangGraph"]
    M["<b>6. Multimodal AI</b><br/>Vision-language models · OCR<br/>Speech-to-text · Text-to-speech<br/>Video understanding"]
    T["<b>7. Fine-tuning</b><br/>Data preparation · SFT<br/>LoRA · QLoRA · PEFT<br/>Quantization"]
    E["<b>8. Evaluation</b><br/>Faithfulness · Relevance<br/>Retrieval precision and recall<br/>Hallucination tests · LLM-as-a-judge"]
    P["<b>9. Production / LLMOps</b><br/>Docker · Cloud · Model serving<br/>Caching · Tracing · Monitoring<br/>Cost and latency · Guardrails"]

    F ==> L ==> A ==> R ==> G ==> M ==> T ==> E ==> P

    R -. "retrieval becomes a tool" .-> G
    M -. "images and audio feed RAG" .-> R
    T -. "adapts model behaviour" .-> L
    E -. "tests" .-> R
    E -. "tests" .-> G

    classDef done fill:#d1fae5,stroke:#047857,color:#064e3b;
    classDef todo fill:#f3f4f6,stroke:#6b7280,color:#1f2937;

    class F,L,A,R done;
    class G,M,T,E,P todo;
```

Green = covered or built so far. Gray = still to learn. Dotted lines show how the branches feed into each other.

## Progress

| # | Stage | Status | Practice project |
| - | ----- | ------ | ---------------- |
| 1 | Foundations | Basics covered | Supporting knowledge |
| 2 | LLM fundamentals | Explored | Prompt and local model experiments |
| 3 | LLM app development | Partially covered | LocalMind improvements |
| 4 | RAG | Built a first version | [LocalMind](#) → research paper assistant |
| 5 | AI agents | To learn | AI research agent |
| 6 | Multimodal AI | To learn | PDF + image understanding |
| 7 | Fine-tuning | To learn | Domain-specific model experiment |
| 8 | Evaluation | To learn | RAG and agent evaluation suite |
| 9 | Production / LLMOps | To learn | Deploy and monitor an AI application |

## Projects

| Project | What it is | Stack | Status |
| ------- | ---------- | ----- | ------ |
| [LocalMind](#) | Chat with your own documents using a local LLM, with sources | Replace with your stack | In progress |

Replace the `#` links with the real repo links.

## Current focus

1. Finish LocalMind's PDF upload and multiple-document support.
2. Move into advanced RAG: hybrid search, reranking and query rewriting.
3. Then AI agents.

## Suggested repo structure

```
genai-engineering/
├── README.md
├── 01-foundations/
├── 02-llm-fundamentals/
├── 03-llm-apps/
├── 04-rag/
├── 05-agents/
├── 06-multimodal/
├── 07-fine-tuning/
├── 08-evaluation/
└── 09-production/
```

Each folder holds notes and small experiments for that stage. Larger projects like LocalMind live in their own repos and are linked above.

## Notes

- ML and deep learning are supporting knowledge. The goal is to build reliable GenAI applications, not to do ML research.
- I build a project at each stage instead of finishing all the theory first.
