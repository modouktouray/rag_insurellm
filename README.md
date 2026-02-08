# Insurellm RAG Assistant

A Retrieval-Augmented Generation (RAG) system that answers questions about **Insurellm**, a fictional insurance technology company. The system ingests a knowledge base of markdown documents, creates semantic embeddings, and uses an LLM to provide accurate, context-grounded answers through a chat interface.

## Architecture

```
data/                   Knowledge base (markdown files)
  ├── company/          Company info (overview, culture, careers)
  ├── contracts/        Client contracts (32 documents)
  ├── employees/        Employee profiles (32 documents)
  └── products/         Product descriptions (8 products)

app/
  ├── ingest.py         Ingestion pipeline: chunking + embedding + vector storage
  ├── answer.py         RAG engine: query rewriting, retrieval, reranking, generation
  └── chat.py           Gradio chat interface

evaluation/
  ├── test.py           Test data model and loader
  ├── tests.jsonl       151 test questions with reference answers
  ├── eval.py           Evaluation logic (retrieval metrics + LLM-as-a-judge)
  └── evaluator.py      Gradio evaluation dashboard

preprocessed_db/        Pre-built ChromaDB vector store
```

### How the RAG Pipeline Works

1. **Query Rewriting** -- The user's question is rewritten by an LLM into a more targeted search query.
2. **Dual Retrieval** -- Both the original and rewritten queries are embedded and used to retrieve the top-k chunks from ChromaDB.
3. **Merge & Rerank** -- Results from both queries are merged and reranked by an LLM for relevance.
4. **Answer Generation** -- The top 10 chunks are injected as context into a system prompt, and the LLM generates a grounded answer.

## Prerequisites

- **Python 3.12+**
- **OpenAI API key** (used for embeddings via `text-embedding-3-large` and LLM calls via `gpt-4.1-nano` through LiteLLM)

## Setup

1. **Clone the repository:**

   ```bash
   git clone <repo-url>
   cd RAG_implementation_for_Insurellm
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv

   # Windows
   .venv\Scripts\activate

   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r app/requirements.txt
   ```

4. **Configure environment variables:**

   Create a `.env` file in the project root:

   ```
   OPENAI_API_KEY=your-openai-api-key-here
   ```

## Running the Application

### 1. Ingest the Knowledge Base (optional)

A pre-built vector store is included in `preprocessed_db/`. If you want to rebuild it from scratch (e.g., after modifying documents in `data/`):

```bash
python app/ingest.py
```

This will:
- Read all markdown files from `data/`
- Use an LLM to split documents into overlapping, semantically meaningful chunks
- Generate embeddings with OpenAI's `text-embedding-3-large` model
- Store everything in a local ChromaDB database at `preprocessed_db/`

### 2. Launch the Chat Interface

```bash
python app/chat.py
```

This starts a Gradio web app (default: `http://127.0.0.1:7860`) where you can ask questions about Insurellm, such as:

- *"What insurance products does Insurellm offer?"*
- *"Tell me about the HomeGuard policy"*
- *"Who is the CEO of Insurellm?"*
- *"What is the monthly cost of Carllm's Basic Tier?"*

## Testing & Evaluation

The project includes a comprehensive evaluation framework with **151 test questions** spanning multiple categories:

| Category | Description |
|---|---|
| `direct_fact` | Simple factual lookups (e.g., salaries, job titles, pricing) |
| `temporal` | Time-related questions (e.g., join dates, launch schedules) |
| `comparative` | Questions involving comparisons or percentages |
| `numerical` | Numeric reasoning (e.g., counts, totals) |
| `relationship` | Questions about connections between entities |
| `spanning` | Multi-hop questions requiring information from multiple documents |
| `holistic` | Aggregation questions across the entire knowledge base |

### Run a Single Test (CLI)

Evaluate a specific test question by its index (0-based):

```bash
python evaluation/eval.py <test_index>
```

For example:

```bash
python evaluation/eval.py 0
```

This prints retrieval metrics and answer quality scores for that test case.

### Launch the Evaluation Dashboard

```bash
python evaluation/evaluator.py
```

This opens a Gradio dashboard where you can run two types of evaluations:

- **Retrieval Evaluation** -- Measures how well the system retrieves relevant documents using:
  - **MRR** (Mean Reciprocal Rank)
  - **nDCG** (Normalized Discounted Cumulative Gain)
  - **Keyword Coverage** (percentage of expected keywords found in retrieved chunks)

- **Answer Evaluation** -- Uses an LLM-as-a-judge to score generated answers against reference answers on:
  - **Accuracy** (1-5)
  - **Completeness** (1-5)
  - **Relevance** (1-5)

Results are displayed with color-coded metrics and bar charts broken down by question category.

## Key Technologies

| Technology | Purpose |
|---|---|
| [OpenAI API](https://platform.openai.com/) | Embeddings (`text-embedding-3-large`) |
| [LiteLLM](https://github.com/BerriAI/litellm) | Unified LLM interface (`gpt-4.1-nano`) |
| [ChromaDB](https://www.trychroma.com/) | Local vector database |
| [Gradio](https://www.gradio.app/) | Chat UI and evaluation dashboard |
| [Pydantic](https://docs.pydantic.dev/) | Structured LLM outputs and data models |
| [Tenacity](https://tenacity.readthedocs.io/) | Retry logic with exponential backoff |

## Project Structure

```
RAG_implementation_for_Insurellm/
├── .env                    # API keys (not committed)
├── .gitignore
├── README.md
├── app/
│   ├── requirements.txt    # Python dependencies
│   ├── ingest.py           # Document ingestion pipeline
│   ├── answer.py           # RAG retrieval and answer engine
│   └── chat.py             # Gradio chat interface
├── data/                   # Knowledge base (markdown files)
│   ├── company/            # 4 documents
│   ├── contracts/          # 32 documents
│   ├── employees/          # 32 documents
│   └── products/           # 8 documents
├── evaluation/
│   ├── test.py             # Test question model and loader
│   ├── tests.jsonl         # 151 test questions with reference answers
│   ├── eval.py             # Evaluation metrics and CLI
│   └── evaluator.py        # Gradio evaluation dashboard
└── preprocessed_db/        # Pre-built ChromaDB vector store
```
