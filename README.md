
# NexusAI

### Autonomous Multi-Agent Research Intelligence System
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kritikaasharmaa214/NexusAI-Multi-Agent-Research-System/blob/main/NexusAI_Multi_Agent_System.ipynb)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Generative AI](https://img.shields.io/badge/Generative_AI-8B5CF6?style=for-the-badge)
![Agentic AI](https://img.shields.io/badge/Agentic_AI-6366F1?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge)
![FAISS](https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge)
![Gradio](https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

## Overview

NexusAI is an autonomous multi-agent research intelligence
system that combines Agentic AI, Generative AI, Retrieval-Augmented
Generation (RAG), and responsible AI engineering.

Unlike conventional chatbots, NexusAI decomposes complex research
questions into actionable subtasks, retrieves relevant evidence,
performs structured analysis, evaluates its own outputs, and
generates comprehensive research reports.

The system integrates five specialized AI agents through LangGraph,
enabling conditional decision-making, bounded self-correction,
human approval, and evidence-grounded report generation.

## Key Features

- Autonomous multi-agent research orchestration
- Structured LLM outputs using Pydantic
- Intelligent task decomposition and planning
- Semantic search using FAISS vector indexing
- Retrieval-Augmented Generation (RAG)
- Custom PDF document ingestion
- External web research integration
- Iterative self-correction and conditional routing
- Human-in-the-loop approval and rejection
- Automated citation ID validation
- LLM-as-a-Judge grounding assessment
- Rule-based prompt injection screening
- Fault-tolerant API retries with exponential backoff
- SQLite-backed research history
- Interactive Gradio dashboard
- Downloadable research reports
- Execution analytics and agent activity logs

## System Architecture

```mermaid
flowchart TD
    A[User Research Query] --> B[Planner Agent]
    B --> C[Research Agent]

    D[PDF Documents] --> E[FAISS Vector Database]
    E --> C
    F[Web Search Tools] --> C

    C --> G[Security Screening]
    G --> H[Analyst Agent]
    H --> I[Critic Agent]

    I --> J{Quality Review}

    J -->|Revision Required| C
    J -->|Approved or Limit Reached| K{Execution Mode}

    K -->|Autonomous| M[Writer Agent]
    K -->|Human Controlled| L[Human Review]

    L -->|Approved| M
    L -->|Rejected| N[Terminate Workflow]

    M --> O[Final Research Report]
    O --> P[Citation Validation]
    P --> Q[Gradio Dashboard]
    P --> R[SQLite History - Autonomous Mode]
```

## Multi-Agent Architecture

| Agent | Responsibility |
|---|---|
| Planner Agent | Research planning and task decomposition |
| Research Agent | Evidence retrieval using RAG and web search |
| Analyst Agent | Evidence synthesis and structured reasoning |
| Critic Agent | Quality evaluation and improvement feedback |
| Writer Agent | Professional research report generation |

The Critic Agent evaluates generated analysis and determines
whether additional research is required. A bounded iteration
limit prevents uncontrolled execution loops.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Generative AI | Google Gemini |
| Agent Orchestration | LangGraph |
| Structured Generation | Pydantic |
| Embedding Model | Sentence Transformers |
| Vector Database | FAISS |
| Document Processing | PyMuPDF |
| Web Research | DDGS |
| Database | SQLite |
| Frontend | Gradio |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib |
| Development Environment | Google Colab |

## Research Workflow

1. The user submits a complex research question.
2. The Planner Agent creates a structured research strategy.
3. The Research Agent retrieves relevant local and online evidence.
4. Security screening flags suspicious retrieved content.
5. The Analyst Agent synthesizes the collected evidence.
6. The Critic Agent evaluates the analysis.
7. Conditional routing triggers additional research when required.
8. Optional human approval controls final report generation.
9. The Writer Agent generates a structured research report.
10. Citation validation checks referenced evidence IDs.

## AI Evaluation and Benchmarking

NexusAI incorporates multiple evaluation mechanisms:

| Metric | Purpose |
|---|---|
| Hit Rate@K | Measures expected-document retrieval success |
| Mean Reciprocal Rank | Measures relevant-document ranking |
| Critic Quality Score | LLM-based analysis quality assessment |
| Grounding Score | LLM-based evidence support assessment |
| Citation Validity | Checks whether cited evidence IDs exist |
| Execution Time | Measures workflow runtime |
| Security Test Results | Evaluates rule-based injection screening |

The notebook calculates metrics from actual executions.

LLM-generated quality scores are not equivalent to independently
verified model accuracy. The initial retrieval benchmark uses a
small demonstration dataset.

## AI Safety and Responsible AI

NexusAI includes several responsible AI mechanisms:

- Rule-based prompt injection screening
- Evidence-grounded generation instructions
- Citation ID verification
- Bounded autonomous execution loops
- Human approval and rejection controls
- API error handling and retry limits
- Disclosure of unresolved evaluation issues

These mechanisms demonstrate foundational AI safety engineering
but do not guarantee complete protection against hallucinations
or adversarial attacks.

## Getting Started

### Prerequisites

- Google account
- Google Colab
- Google Gemini API key
- Internet connection

### Run in Google Colab

1. Open the notebook:

   `NexusAI_Multi_Agent_System.ipynb

2. Download the notebook and upload it to Google Colab.

3. Generate a Gemini API key at:

   https://aistudio.google.com/apikey

4. Open the Secrets panel in Google Colab.

5. Create a secret named:

   `GEMINI_API_KEY`

6. Paste your API key into the secret value.

7. Enable notebook access for the secret.

8. Execute the notebook cells sequentially.

9. Launch the Gradio application from the final application cell.

Never commit API keys or generated dashboard passwords to GitHub.

## Example Research Questions

- Analyze the impact of Generative AI on enterprise cybersecurity.
- Compare RAG and fine-tuning for enterprise AI applications.
- Evaluate the risks and opportunities of autonomous AI agents.
- Investigate responsible AI adoption in healthcare.
- Analyze prompt injection risks in LLM-powered applications.

## Application Interface
The Gradio dashboard provides five primary workspaces:

- Autonomous Research
- Knowledge Base
- Human-in-the-Loop
- Research History
- About NexusAI

Users can generate research reports, inspect evidence, review
evaluation metrics, upload PDF documents, and monitor agent logs.

### NexusAI Dashboard

![NexusAI Dashboard](assets/dashboard.png.png)

The interactive dashboard provides autonomous research,
document intelligence, human approval, execution analytics,
and research history through a unified interface.

## Limitations

- Gemini API availability and rate limits affect execution.
- External web search may occasionally return incomplete results.
- LLM-based evaluations require independent verification.
- Rule-based security screening cannot detect every attack.
- Scanned PDFs require additional OCR support.
- LangGraph checkpoints are currently session-based.
- Colab local storage is temporary across runtime resets.
- The current application is a portfolio prototype rather than
  a production-grade multi-user service.

## Future Enhancements

- Hybrid semantic and keyword retrieval
- Cross-encoder reranking
- Expanded independent evaluation datasets
- Persistent LangGraph checkpoint storage
- Multi-model fallback and routing
- Token usage and cost monitoring
- FastAPI backend
- Docker-based deployment
- Automated CI/CD pipelines
- Production-grade authentication

## Skills Demonstrated

Agentic AI, Generative AI, LLM Engineering, RAG,
Multi-Agent Systems, LangGraph, Prompt Engineering,
Vector Databases, AI Evaluation, Responsible AI,
Python, NLP, SQL, AI Observability and Application Development.

## Author

**Kritika Sharma**

Developed as an advanced AI engineering portfolio project
focused on autonomous research, intelligent orchestration,
evidence-grounded generation and responsible AI.

## License

This project is licensed under the MIT License.

