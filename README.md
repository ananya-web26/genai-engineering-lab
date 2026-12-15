## Generative AI engineering roadmap

Understand → Build → Evaluate → Deploy

```mermaid
flowchart TD
    START(["Start here"])

    F["<b>1. Foundations</b><br/>Python · Git · APIs and JSON<br/>Math basics · ML and DL basics<br/>Neural networks · Transformers"]
    L["<b>2. LLM fundamentals</b><br/>Tokens · Context window · Attention<br/>Pretraining · Decoding · Hallucination<br/>Prompting · System prompts · Ollama"]
    A["<b>3. LLM app development</b><br/>Model APIs · Tool calling<br/>Structured output · Streaming<br/>Error handling · FastAPI"]
    R["<b>4. RAG</b><br/>Chunking · Embeddings · Vector DB<br/>Semantic search · Citations<br/>Hybrid search · Reranking · Query rewriting"]
    G["<b>5. AI agents</b><br/>Agent loop · Planning · Memory<br/>Multi-agent · Human-in-the-loop<br/>LangGraph"]
    M["<b>6. Multimodal AI</b><br/>Vision-language models · OCR<br/>Speech-to-text · Text-to-speech<br/>Video understanding"]
    T["<b>7. Fine-tuning</b><br/>Data preparation · SFT<br/>LoRA · QLoRA · PEFT<br/>Quantization"]
    E["<b>8. Evaluation</b><br/>Faithfulness · Relevance<br/>Retrieval precision and recall<br/>Hallucination tests · LLM-as-a-judge"]
    P["<b>9. Production / LLMOps</b><br/>Docker · Cloud · Model serving<br/>Caching · Tracing · Monitoring<br/>Cost and latency · Guardrails"]
    OUT(["GenAI engineer"])

    START ==> F ==> L ==> A ==> R ==> G ==> M ==> T ==> E ==> P ==> OUT

    R -. "retrieval becomes a tool" .-> G
    M -. "images and audio feed RAG" .-> R
    T -. "adapts model behaviour" .-> L
    E -. "tests" .-> R
    E -. "tests" .-> G

    classDef done fill:#d1fae5,stroke:#047857,color:#064e3b;
    classDef todo fill:#f3f4f6,stroke:#6b7280,color:#1f2937;
    classDef goal fill:#ede9fe,stroke:#6d28d9,color:#2e1065;

    class F,L,A,R done;
    class G,M,T,E,P todo;
    class START,OUT goal;
```

Green = covered or built so far (including LocalMind). Gray = still to learn. Dotted lines show how branches feed into each other.

### Practice project for each stage

| Stage | Project |
| ----- | ------- |
| LLM fundamentals | Small experiments with prompts and a local model |
| LLM app development | LocalMind improvements |
| RAG | Research paper assistant |
| AI agents | AI research agent |
| Multimodal AI | PDF + image understanding |
| Fine-tuning | Domain-specific model experiment |
| Evaluation | RAG and agent evaluation suite |
| Production | Deploy and monitor an AI application |
