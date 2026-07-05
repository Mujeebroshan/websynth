<p align="center">
  <h1 align="center">WebSynth</h1>
  <p align="center">
    <strong>AI-powered website reverse-engineering and code generation pipeline</strong>
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/python-3.13-blue?logo=python&logoColor=white" alt="Python 3.13" />
    <img src="https://img.shields.io/badge/Next.js-16.2-black?logo=next.js&logoColor=white" alt="Next.js 16" />
    <img src="https://img.shields.io/badge/React-19.2-61dafb?logo=react&logoColor=black" alt="React 19" />
    <img src="https://img.shields.io/badge/FastAPI-0.138-009688?logo=fastapi&logoColor=white" alt="FastAPI" />
    <img src="https://img.shields.io/badge/LangGraph-1.2-orange" alt="LangGraph" />
    <img src="https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white" alt="Docker" />
    <img src="https://img.shields.io/badge/Tailwind_CSS-4-38bdf8?logo=tailwindcss&logoColor=white" alt="Tailwind v4" />
    <img src="https://img.shields.io/badge/license-MIT-green" alt="License" />
  </p>
</p>

---

## What is WebSynth?

WebSynth is a production-grade AI agent pipeline that takes a **URL** or **screenshot image** as input and outputs a fully functional, styled, animated website recreation — either as a **Next.js 16 + React 19 + Tailwind v4** project or as plain **HTML / CSS / JS**.

```
Input (URL or Screenshot)
  → Crawl & Screenshot
    → AI Visual Analysis
      → Component Tree Extraction
        → Animation Detection
          → Code Generation
            → Self-Correcting Visual Diff Loop
              → Live Preview & Export
```

---

## Key Features

| Feature | Description |
|---------|-------------|
| **Dual Input Modes** | Paste a URL to crawl, or upload a screenshot image directly |
| **Vision AI Analysis** | Extracts layout grids, component hierarchies, design tokens, color palettes, typography, and animations from any webpage |
| **Autonomous Agent Pipeline** | LangGraph orchestration with a self-correcting loop that compares generated output to the original via visual diffing |
| **Hybrid LLM Support** | Cloud APIs (Gemini, Groq, OpenRouter) or fully local via Ollama (Qwen, Gemma, LLaVA) — routed through a single LiteLLM gateway |
| **Dual Output Formats** | Generate a complete Next.js 16 project or a standalone HTML/CSS/JS bundle |
| **Animation Tiering** | Detects and classifies animations into CSS Keyframes, Framer Motion, or GSAP tiers |
| **Real-Time Streaming** | WebSocket-based live progress updates as the pipeline executes each stage |
| **Modern Dashboard** | Next.js 16 / React 19 / Tailwind v4 frontend with dark mode, glassmorphism, and micro-animations |

---

## System Architecture

WebSynth is built as a set of loosely coupled microservices, each running in its own Docker container and communicating over HTTP and WebSocket.

```
┌─────────────────────────────────────────────────────────────────────┐
│                        User's Browser                               │
│                    http://localhost:3000                             │
└──────────────┬──────────────────────────────────┬───────────────────┘
               │ REST API                         │ WebSocket
               ▼                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      Gateway (FastAPI :8000)                         │
│          REST routing · Job state · Auth · WebSocket hub             │
└──────┬──────────┬────────────┬───────────────┬──────────────────────┘
       │          │            │               │
       ▼          ▼            ▼               ▼
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────────────────────┐
│ Crawler  │ │ Analyzer │ │Generator │ │     Agents (LangGraph :8004) │
│  :8001   │ │  :8002   │ │  :8003   │ │  Orchestration & Self-       │
│          │ │          │ │          │ │  Correction Loop              │
└────┬─────┘ └────┬─────┘ └────┬─────┘ └──────────────────────────────┘
     │            │            │                    │
     │            ▼            │                    │
     │     ┌──────────────┐    │                    │
     │     │  LLM Gateway │    │                    │
     │     │ (LiteLLM     │◄───┘                    │
     │     │  :4000)      │◄────────────────────────┘
     │     └──────────────┘
     │
     ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      Infrastructure                                  │
│  PostgreSQL :5432  ·  Redis :6379  ·  MinIO :9000 (API) :9001 (UI)  │
└──────────────────────────────────────────────────────────────────────┘
```

### Service Breakdown

| Service | Port | Language | Role |
|---------|------|----------|------|
| **Frontend** | 3000 | TypeScript | Next.js 16 dashboard — project management, job submission, live progress, analysis viewer |
| **Gateway** | 8000 | Python 3.13 | FastAPI ingress — REST API, PostgreSQL job state, WebSocket streaming, CORS |
| **Crawler** | 8001 | Python 3.13 | Playwright headless browser — DOM extraction, screenshots, CSS/JS parsing, anti-bot stealth |
| **Analyzer** | 8002 | Python 3.13 | Vision LLM analysis — component tree, design tokens, color palette, typography, animation inventory |
| **Generator** | 8003 | Python 3.13 | Code generation — Jinja2 templates for Next.js and HTML output, Tailwind config, animation code |
| **Agents** | 8004 | Python 3.13 | LangGraph pipeline — orchestrates Crawl→Analyze→Generate with self-correcting visual diff loop |
| **LLM Gateway** | 4000 | Python | LiteLLM proxy — unified API key management, provider fallback chains, rate limiting |
| **PostgreSQL** | 5432 | — | Job state, user data, LangGraph checkpointing |
| **Redis** | 6379 | — | Celery task queue, WebSocket pub/sub |
| **MinIO** | 9000/9001 | — | S3-compatible object storage for crawl results, analysis JSON, generated code bundles |

---

## Tech Stack

### Backend
- **Python 3.13** (pinned `>=3.13, <3.14`)
- **FastAPI** — async REST + WebSocket
- **LangGraph 1.2** + **LangChain** — agent orchestration with PostgreSQL checkpointing
- **LiteLLM** — unified LLM proxy (Gemini, Groq, Ollama, OpenRouter)
- **Playwright** — headless browser crawling with stealth mode
- **SQLAlchemy 2.0** (async) + **Alembic** — ORM and migrations
- **MinIO** — S3-compatible asset storage
- **Celery** + **Redis** — background task queue
- **Pydantic v2** — data validation across all services
- **uv** — fast Python package management

### Frontend
- **Next.js 16.2.9** with App Router
- **React 19.2** with React Compiler
- **Tailwind CSS v4**
- **Framer Motion** — UI animations
- **Zustand** — state management
- **TanStack React Query** — server state
- **Lucide React** — icons
- **shadcn/ui** — component primitives

### Infrastructure
- **Docker Compose** — local development orchestration
- **PostgreSQL 16** (Alpine)
- **Redis 7** (Alpine)
- **MinIO** — object storage
- **Nginx** — reverse proxy (production)

---

## Directory Structure

```
websynth/
│
├── apps/
│   ├── frontend/                 # Next.js 16 dashboard
│   │   ├── src/
│   │   │   ├── app/              # App Router pages
│   │   │   │   ├── (auth)/       # Login, register
│   │   │   │   └── (dashboard)/  # Dashboard, projects, jobs, settings
│   │   │   ├── components/       # React components
│   │   │   ├── hooks/            # Custom hooks (WebSocket, auth)
│   │   │   ├── lib/              # API client, utilities
│   │   │   └── stores/           # Zustand state stores
│   │   └── package.json
│   │
│   └── gateway/                  # FastAPI API Gateway
│       ├── src/
│       │   ├── api/v1/           # REST endpoints (crawl, jobs, projects)
│       │   ├── core/             # Database, config, security
│       │   ├── models/           # SQLAlchemy models
│       │   └── main.py
│       └── pyproject.toml
│
├── services/
│   ├── crawler/                  # Headless browser crawler
│   │   └── src/
│   │       ├── crawlers/         # Playwright, crawl4ai, static
│   │       ├── extractors/       # CSS, color, animation, JS extractors
│   │       ├── processors/       # DOM compression, asset handling
│   │       ├── anti_detection/   # Stealth config, fingerprint rotation
│   │       └── models/           # CrawlResult schema
│   │
│   ├── analyzer/                 # Vision AI analysis
│   │   └── src/
│   │       ├── vision/           # Gemini/Ollama vision clients
│   │       ├── analyzers/        # Layout, component, typography, color, animation
│   │       ├── animation_pipeline/ # CSS/Motion/GSAP tier classification
│   │       ├── prompts/          # LLM prompt templates
│   │       └── models/           # AnalysisResult, ComponentSpec, DesignTokens
│   │
│   ├── generator/                # Code generation engine
│   │   └── src/
│   │       ├── generators/
│   │       │   ├── nextjs/       # Next.js component, page, style generators
│   │       │   └── html/         # HTML/CSS/JS generators
│   │       ├── templates/        # Jinja2 code templates
│   │       ├── validators/       # TSX, HTML, CSS syntax validators
│   │       └── prompts/          # Code generation prompts
│   │
│   ├── llm-gateway/              # LiteLLM proxy configuration
│   └── preview/                  # Live preview sandbox
│
├── agents/                       # LangGraph agent pipeline
│   └── src/
│       ├── graphs/               # Main graph, crawl/analysis/generation subgraphs
│       ├── nodes/                # Pipeline nodes (dispatchers, pollers, diff, correction)
│       ├── state/                # Pipeline state schema
│       ├── memory/               # PostgreSQL checkpointing
│       └── tools/                # HTTP tools, MinIO tools
│
├── infrastructure/
│   ├── docker/                   # Dockerfiles for all services
│   ├── kubernetes/               # K8s manifests (production)
│   ├── monitoring/               # Prometheus, Grafana configs
│   └── nginx/                    # Reverse proxy config
│
├── docker-compose.yml            # Production compose
├── docker-compose.dev.yml        # Development overrides
├── Makefile                      # Convenience commands
├── .env.example                  # Environment variable template
└── WEBSYNTH_BLUEPRINT.md         # Full architecture specification
```

---

## Getting Started

### Prerequisites

| Requirement | Version |
|-------------|---------|
| **Docker Desktop** | Latest (with Compose V2) |
| **Node.js** | v20+ |
| **pnpm** | v9+ (or npm) |
| **Ollama** *(optional)* | Latest — for local LLM inference |

### 1. Clone & Configure

```bash
git clone https://github.com/your-username/websynth.git
cd websynth
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# At least one LLM provider is required
GEMINI_API_KEY=your_gemini_key_here
GROQ_API_KEY=your_groq_key_here

# Or use Ollama locally (no keys needed)
# Just ensure Ollama is running with a vision model pulled
```

### 2. Start the Backend

```bash
# Build and start all containers
docker compose up -d --build

# Verify all services are healthy
docker compose ps

# Run database migrations
docker compose exec gateway alembic upgrade head
```

### 3. Start the Frontend

```bash
cd apps/frontend
npm install
npm run dev
```

### 4. Open the Dashboard

Navigate to **http://localhost:3000** in your browser.

### 5. Using with Ollama (Local LLMs)

If you want to run fully locally without API keys:

```bash
# Pull a vision-capable model
ollama pull gemma3:4b

# WebSynth will auto-detect Ollama on host.docker.internal:11434
```

In the dashboard, select **"Ollama"** as the vision model provider when creating a new project.

---

## Quick Commands

| Command | Description |
|---------|-------------|
| `make up` | Start all services (dev mode) |
| `make down` | Stop all services |
| `make build` | Rebuild all containers |
| `make logs` | Tail all service logs |
| `make migrate` | Run database migrations |
| `make shell` | Open a shell in the gateway container |

Or use Docker Compose directly:

```bash
# Rebuild a single service
docker compose up -d --build gateway

# View logs for a specific service
docker compose logs -f agents

# Check service health
docker compose ps
```

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `POSTGRES_USER` | `websynth` | PostgreSQL username |
| `POSTGRES_PASSWORD` | `websynth_pass` | PostgreSQL password |
| `POSTGRES_DB` | `websynth_db` | PostgreSQL database name |
| `REDIS_URL` | `redis://redis:6379/0` | Redis connection string |
| `MINIO_ROOT_USER` | `admin` | MinIO access key |
| `MINIO_ROOT_PASSWORD` | `admin123` | MinIO secret key |
| `MINIO_ENDPOINT` | `minio:9000` | MinIO API endpoint |
| `GEMINI_API_KEY` | — | Google Gemini API key |
| `GROQ_API_KEY` | — | Groq API key |
| `JWT_SECRET` | `supersecret` | JWT signing secret |
| `ENVIRONMENT` | `development` | Runtime environment |

---

## API Reference

### Gateway REST API (`:8000`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/crawl` | Submit a new crawl + analysis job |
| `GET` | `/api/v1/jobs/{id}` | Get job status |
| `GET` | `/api/v1/jobs/{id}/analysis` | Get analysis results from MinIO |
| `WS` | `/ws/jobs/{id}/progress` | WebSocket — real-time pipeline progress events |

### Internal Service APIs

| Service | Endpoint | Description |
|---------|----------|-------------|
| Crawler `:8001` | `POST /crawl` | Crawl a URL, save CrawlResult to MinIO |
| Crawler `:8001` | `GET /health` | Health check |
| Analyzer `:8002` | `POST /analyze` | Analyze a CrawlResult, save AnalysisResult to MinIO |
| Generator `:8003` | `POST /generate` | Generate code from AnalysisResult |
| Agents `:8004` | `POST /run` | Trigger the full LangGraph pipeline |
| LLM Gateway `:4000` | `POST /chat/completions` | LiteLLM-compatible chat endpoint |

---

## Pipeline Flow

```
1. User submits URL or image via Dashboard
                    │
2. Gateway creates job in PostgreSQL, calls Agents
                    │
3. Agents (LangGraph) orchestrates the pipeline:
                    │
   ┌────────────────▼────────────────┐
   │  Crawl Subgraph                 │
   │  → POST crawler:8001/crawl      │
   │  → Poll MinIO for CrawlResult   │
   └────────────────┬────────────────┘
                    │
   ┌────────────────▼────────────────┐
   │  Analysis Subgraph              │
   │  → POST analyzer:8002/analyze   │
   │  → Vision LLM extracts:         │
   │    • Component tree              │
   │    • Design tokens               │
   │    • Color palette               │
   │    • Animation inventory         │
   │  → Poll MinIO for AnalysisResult │
   └────────────────┬────────────────┘
                    │
   ┌────────────────▼────────────────┐
   │  Generation Subgraph            │
   │  → POST generator:8003/generate │
   │  → Jinja2 templates → code      │
   │  → TSX/HTML/CSS validation       │
   └────────────────┬────────────────┘
                    │
   ┌────────────────▼────────────────┐
   │  Correction Loop (optional)     │
   │  → Visual diff vs. original     │
   │  → Classify errors              │
   │  → Fix & re-generate            │
   │  → Score until threshold met    │
   └────────────────┬────────────────┘
                    │
4. Results saved to MinIO, job status updated
5. WebSocket streams progress to Dashboard in real time
```

---

## LLM Provider Routing

WebSynth routes all LLM calls through a central **LiteLLM gateway** (`llm-gateway:4000`), which provides:

- **Unified API** — all providers accessed via a single OpenAI-compatible endpoint
- **Automatic Fallback** — if the primary provider fails, requests cascade to the next available provider
- **API Key Management** — keys configured once in `.env`, shared across all services

### Supported Providers

| Provider | Models | Use Case |
|----------|--------|----------|
| **Gemini** | gemini-2.5-flash, gemini-2.5-pro | Vision analysis, code generation |
| **Groq** | llama-3.3-70b, mixtral-8x7b | Fast code generation |
| **Ollama** | gemma3, qwen2.5, llava | Fully local / offline mode |
| **OpenRouter** | Any model | Fallback routing |

---

## Development

### Running Tests

```bash
# Gateway tests
docker compose exec gateway uv run pytest

# Crawler tests
docker compose exec crawler uv run pytest

# Analyzer tests
docker compose exec analyzer uv run pytest

# Agents tests
docker compose exec agents uv run pytest

# Frontend lint + type check
cd apps/frontend
npm run lint
npx tsc --noEmit
```

### MinIO Dashboard

Access the MinIO web console at **http://localhost:9001** (login: `admin` / `admin123`) to browse crawl results, analysis JSON, and generated code bundles in the `websynth-assets` bucket.

---

## Known Limitations

- **Local LLM quality**: Small models (4B parameters) may struggle with complex component extraction prompts, resulting in simplified or empty component trees. Use 70B+ models or cloud APIs for best results.
- **GSAP animations**: Generating complex GSAP timeline animations requires advanced LLMs with strong code generation capabilities.
- **Large pages**: Deeply nested DOM structures may exceed context limits. The crawler includes DOM compression to mitigate this.

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
