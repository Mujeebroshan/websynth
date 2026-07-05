# WebSynth — Production Blueprint
> AI agent that recreates any website from a URL or image.
> Last audited: June 2026 · Build target: Late 2026 → 2027

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Tech Stack — Updated Post-Audit](#2-tech-stack--updated-post-audit)
3. [LLM Provider Routing Strategy](#3-llm-provider-routing-strategy)
4. [Animation Output Strategy](#4-animation-output-strategy)
5. [System Architecture](#5-system-architecture)
6. [Complete Directory Structure](#6-complete-directory-structure)
7. [File Count Summary](#7-file-count-summary)
8. [Build Phases (Multi-Chat Strategy)](#8-build-phases-multi-chat-strategy)
9. [Key Architectural Decisions](#9-key-architectural-decisions)
10. [Environment Variables Reference](#10-environment-variables-reference)
11. [Docker Services Map](#11-docker-services-map)

---

## 1. Project Overview

**WebSynth** is a production-grade AI agent pipeline that takes a URL or screenshot image as
input and outputs a fully functional, styled, animated website recreation — either as a
Next.js 16 + React + Tailwind project or as plain HTML/CSS/JS, user-selectable at generation time.

**Core pipeline:**
```
Input (URL / Image)
  → Crawl & Screenshot
    → AI Visual Analysis
      → Component Mapping
        → Animation Detection
          → Code Generation
            → Live Preview
              → Export (zip / Vercel deploy)
```

**Key constraints:**
- Hybrid: runs fully local (Ollama fallback), deploys to cloud optionally
- Free-tier first: Gemini 3.5 Flash → Groq GPT-OSS 120B → OpenRouter → Ollama
- Multi-chat buildable: every phase is independently testable
- ~1,030 files at full production scale

---

## 2. Tech Stack — Updated Post-Audit

> ⚠️ Audit performed June 2026. Two hard deprecations applied. See change column.

### 2.1 AI / LLM Layer

| Role | Model / Tool | Notes | 2026 Change |
|------|-------------|-------|-------------|
| Vision analysis (primary) | `gemini/gemini-3.5-flash` | 1M context, multimodal | ⬆ was `gemini-2.0-flash` — DEAD Jun 1 2026 |
| Vision analysis (bulk/fallback) | `gemini/gemini-3.5-flash-lite` | Same cost as old 2.0 Flash | ⬆ new addition |
| Code generation (primary) | `gemini/gemini-3.5-flash` | Best free-tier quality | ⬆ was `gemini-2.0-flash` |
| Code generation (fallback 1) | `groq/openai/gpt-oss-120b` | Groq LPU speed | ⬆ was `llama-3.3-70b-versatile` — DEAD Jun 17 2026 |
| Code generation (fallback 2) | `groq/qwen/qwen3.6-27b` | Cheap Groq alt | New addition |
| Code generation (fallback 3) | `openrouter/meta-llama/llama-4-scout-17b-16e-instruct` | Catches Groq outages | Stable |
| Code generation (local) | `ollama/qwen2.5-coder:7b` | Zero cost, RTX 3050 | Stable |
| LLM Gateway | LiteLLM (self-hosted) | OpenAI-compatible proxy | Stable — model strings updated |
| Agent Orchestration | LangGraph 1.2.6 | Stateful graphs, checkpointing | ✅ Production-grade 2026 |
| LLM Observability | Langfuse (self-hosted) | Trace every LLM call | Stable |

### 2.2 Backend

| Component | Technology | Version | Notes |
|-----------|-----------|---------|-------|
| Language | Python | **3.13** | ⬆ was 3.12. FastAPI + LangGraph both verified |
| API Framework | FastAPI | **0.138.0** | ⬆ Pydantic v1 deprecated inside FastAPI |
| Data Validation | Pydantic | v2.13.x | v1 support removed — v2 only |
| DB ORM | SQLAlchemy (async) | 2.x | Async sessions throughout |
| DB Migrations | Alembic | latest | 10 migration files |
| Task Queue | Celery | 5.x | Long-running crawl/gen jobs |
| Message Broker | Redis | 7.x | Celery broker + short-term agent memory |
| Web Server | Uvicorn | latest | ASGI, production-grade |
| Linting | Ruff | 0.14+ | Replaces flake8 + isort + black |
| Type checking | mypy | latest | Strict mode |
| Dependency mgmt | uv | latest | Replaces poetry for new projects |

### 2.3 Frontend

| Component | Technology | Version | Notes |
|-----------|-----------|---------|-------|
| Framework | **Next.js** | **16.2.9 (LTS)** | ⬆ was 15.x (EOL Oct 2026). Turbopack default |
| Language | TypeScript | 5.x | Strict mode |
| Runtime | React | 19.2 | Bundled with Next.js 16 |
| Styling | Tailwind CSS | 4.x | |
| Components | shadcn/ui | latest | Radix UI primitives |
| State | Zustand | 5.x | Lightweight, no boilerplate |
| API client | TanStack Query | 5.x | Caching + real-time sync |
| Monorepo | Turborepo | latest | pnpm workspaces |
| Bundler | Turbopack | (Next.js 16 built-in) | Webpack deprecated in Next 16 |

> **Next.js 16 breaking change:** `middleware.ts` renamed to `proxy.ts`.
> Run `npx @next/codemod@canary upgrade latest` to migrate automatically.
> React Compiler (auto-memoization) is now stable — enable in `next.config.ts`.

### 2.4 Output Frameworks (Generated Code)

| Output Mode | Frameworks Used |
|-------------|----------------|
| Next.js output | React 19 + Next.js 16 + Tailwind 4 + shadcn/ui |
| HTML output | Vanilla HTML5 + CSS3 + ES2024 JS (no build step) |

### 2.5 Animation Stack (Output Code)

| Tier | Library | Trigger Condition | License |
|------|---------|-------------------|---------|
| Tier 1 | Pure CSS | Simple transitions, hover, fade, basic keyframes | Browser native |
| Tier 2 | Motion (Framer Motion) | React mount/unmount, gestures, layout animations | MIT ✅ |
| Tier 3 | GSAP + ScrollTrigger | Complex scroll timelines, SVG morph, parallax | ⚠️ Webflow-owned — license warning emitted to user |
| Fallback | Motion approximation | When GSAP is declined by user | MIT ✅ |

> **GSAP Warning:** GSAP's license prohibits use in tools that compete with Webflow.
> WebSynth outputs a `GSAP_LICENSE_WARNING.md` file alongside any GSAP-using output,
> informing users to verify their own license eligibility.

### 2.6 Crawling & Scraping

| Component | Technology | Notes |
|-----------|-----------|-------|
| JS-heavy crawling | Playwright 1.48+ | Full browser, CDP access |
| LLM-ready crawling | Crawl4AI (latest) | Markdown output, Playwright-backed, async |
| Static crawling | httpx + BeautifulSoup4 | Fast fallback for non-JS sites |
| CSS parsing | tinycss2 | Extracts keyframes, variables, media queries |
| Animation detection | Custom pipeline | See section 4 |
| Screenshot management | Playwright screenshotter | Full-page, viewport, element-level |

### 2.7 Infrastructure

| Component | Technology | Local | Cloud |
|-----------|-----------|-------|-------|
| Container | Docker + Docker Compose | ✅ Full local stack | ✅ |
| Orchestration | Kubernetes | — | ✅ Optional |
| Object Storage | MinIO | ✅ Self-hosted S3 | S3-compatible cloud |
| Database | PostgreSQL 16 | ✅ | ✅ Managed PG |
| Cache / Queue | Redis 7 | ✅ | ✅ Managed Redis |
| Reverse Proxy | Nginx | ✅ | ✅ |
| Monitoring | Prometheus + Grafana | ✅ | ✅ |
| CI/CD | GitHub Actions | — | ✅ |
| Preview Service | Node.js + Vite | ✅ | ✅ |

---

## 3. LLM Provider Routing Strategy

```
Task Type → LiteLLM Gateway → Provider Chain (circuit breaker on fail)

VISION tasks:
  gemini-3.5-flash  →  gemini-3.5-flash-lite  →  groq/openai/gpt-oss-120b

CODE GEN tasks:
  gemini-3.5-flash  →  groq/openai/gpt-oss-120b  →  groq/qwen/qwen3.6-27b
    →  openrouter/llama-4-scout  →  ollama/qwen2.5-coder:7b

BULK/CLASSIFICATION tasks:
  gemini-3.5-flash-lite  →  groq/qwen/qwen3.6-27b  →  ollama/qwen2.5-coder:7b

RATE LIMIT HIT:  circuit breaker opens → cooldown 30s → next provider
FREE TIER EXHAUSTED:  rate_tracker.py switches provider for remainder of day
```

**File:** `services/llm-gateway/src/litellm_config.yaml` — the single file
to update when providers deprecate (as proven by the June 2026 audit).

---

## 4. Animation Output Strategy

```
Detected animation
  ↓
CLASSIFIER (animation_tier_classifier.py)
  ↓
SIMPLE — hover, fade, basic transition
  → Tier 1: Pure CSS (zero runtime cost)

MEDIUM — React mount/unmount, gesture, layout shift
  → Tier 2: Motion (MIT, 2.5× faster than GSAP on unknown values)

COMPLEX — scroll-driven timeline, SVG morph, parallax, canvas
  → Tier 3: GSAP + ScrollTrigger
    → ⚠️ GSAPLicenseWarning.tsx shown in dashboard
    → GSAP_LICENSE_WARNING.md written into output zip
    → User can override → falls back to Motion approximation
```

---

## 5. System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        WEBSYNTH (Monorepo)                          │
├──────────────┬─────────────────┬──────────────┬────────────────────┤
│  Dashboard   │   API Gateway   │  LLM Gateway │   Preview Service  │
│ (Next.js 16) │   (FastAPI)     │  (LiteLLM)   │  (Node.js + Vite)  │
├──────────────┴─────────────────┴──────────────┴────────────────────┤
│                    AGENT PIPELINE (LangGraph 1.2)                   │
│                                                                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐  ┌───────────────┐  │
│  │ Crawler  │→ │ Analyzer │→ │  Component   │→ │    Code       │  │
│  │ Service  │  │ Service  │  │  Mapper Node │  │  Generator    │  │
│  └──────────┘  └──────────┘  └──────────────┘  └───────────────┘  │
│       ↓              ↓                                 ↓            │
│  Playwright     Gemini Vision           Next.js output / HTML output│
│  Crawl4AI       Component ID           CSS / Motion / GSAP anims   │
│  CSS Parser     Design Tokens                                       │
│  Anim Detector  Interaction Map                                     │
├─────────────────────────────────────────────────────────────────────┤
│                         INFRASTRUCTURE                              │
│  PostgreSQL 16  │  Redis 7  │  MinIO  │  Celery  │  Langfuse       │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 6. Complete Directory Structure

> Total: ~1,030 files across all services, packages, apps, agents, and tests.
> File types: .py, .ts, .tsx, .yaml, .yml, .toml, .json, .j2, .md, .css, .html, .sh

```
websynth/
│
├── AGENTS.md                          # AI steering doc for Claude Code / Cursor
├── ARCHITECTURE.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── .env.example
├── .env.test
├── .gitignore
├── .gitattributes
├── .editorconfig
├── .prettierrc
├── .prettierignore
├── turbo.json
├── pnpm-workspace.yaml
├── package.json
├── tsconfig.base.json
├── docker-compose.yml
├── docker-compose.dev.yml
├── docker-compose.test.yml
├── docker-compose.prod.yml
├── Makefile
│
├── ─────────────────────────────────────────────
├── .github/                           [14 files]
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── dependabot.yml
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── performance_issue.md
│   └── workflows/
│       ├── ci.yml
│       ├── cd-staging.yml
│       ├── cd-production.yml
│       ├── security-scan.yml
│       ├── dependency-update.yml
│       └── release.yml
│
├── ─────────────────────────────────────────────
├── docs/                              [24 files]
│   ├── architecture/
│   │   ├── overview.md
│   │   ├── agent-pipeline.md
│   │   ├── data-flow.md
│   │   ├── llm-provider-routing.md
│   │   ├── crawler-design.md
│   │   ├── animation-detection.md
│   │   └── code-generation-strategy.md
│   ├── api/
│   │   ├── REST-api.md
│   │   ├── WebSocket-events.md
│   │   └── openapi.json
│   ├── guides/
│   │   ├── getting-started.md
│   │   ├── local-development.md
│   │   ├── cloud-deployment.md
│   │   ├── adding-llm-providers.md
│   │   ├── output-format-guide.md
│   │   └── troubleshooting.md
│   └── adr/                           # Architecture Decision Records
│       ├── 001-monorepo-structure.md
│       ├── 002-litellm-gateway.md
│       ├── 003-langgraph-orchestration.md
│       ├── 004-animation-strategy.md
│       └── 005-output-framework-choice.md
│
├── ─────────────────────────────────────────────
├── scripts/                           [10 files]
│   ├── setup.sh
│   ├── setup.ps1
│   ├── dev.sh
│   ├── test-all.sh
│   ├── build-all.sh
│   ├── db-migrate.sh
│   ├── db-seed.sh
│   ├── generate-env.sh
│   ├── lint-all.sh
│   └── clean.sh
│
├── ─────────────────────────────────────────────
├── infrastructure/                    [38 files]
│   ├── docker/
│   │   ├── gateway.Dockerfile
│   │   ├── crawler.Dockerfile
│   │   ├── analyzer.Dockerfile
│   │   ├── generator.Dockerfile
│   │   ├── agents.Dockerfile
│   │   ├── llm-gateway.Dockerfile
│   │   ├── preview.Dockerfile
│   │   ├── frontend.Dockerfile
│   │   └── .dockerignore
│   ├── nginx/
│   │   ├── nginx.conf
│   │   ├── ssl.conf
│   │   ├── rate-limit.conf
│   │   └── upstream.conf
│   ├── kubernetes/
│   │   ├── namespace.yaml
│   │   ├── ingress.yaml
│   │   ├── secrets.yaml
│   │   ├── gateway/
│   │   │   ├── deployment.yaml
│   │   │   ├── service.yaml
│   │   │   ├── hpa.yaml
│   │   │   └── configmap.yaml
│   │   ├── analyzer/
│   │   │   ├── deployment.yaml
│   │   │   ├── service.yaml
│   │   │   └── hpa.yaml
│   │   ├── generator/
│   │   │   ├── deployment.yaml
│   │   │   ├── service.yaml
│   │   │   └── hpa.yaml
│   │   ├── crawler/
│   │   │   ├── deployment.yaml
│   │   │   └── service.yaml
│   │   ├── frontend/
│   │   │   ├── deployment.yaml
│   │   │   └── service.yaml
│   │   ├── redis/
│   │   │   ├── statefulset.yaml
│   │   │   ├── service.yaml
│   │   │   └── pvc.yaml
│   │   ├── postgres/
│   │   │   ├── statefulset.yaml
│   │   │   ├── service.yaml
│   │   │   └── pvc.yaml
│   │   └── minio/
│   │       ├── statefulset.yaml
│   │       ├── service.yaml
│   │       └── pvc.yaml
│   └── monitoring/
│       ├── prometheus.yml
│       ├── grafana-dashboard.json
│       ├── grafana-llm-dashboard.json
│       └── alerts.yml
│
│
│  ═══════════════════════════════════════════════
│  PACKAGES (Shared Code)
│  ═══════════════════════════════════════════════
│
├── packages/                          [~55 files]
│   │
│   ├── shared-types/                  # TypeScript types — FE ↔ BE contract
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   └── src/
│   │       ├── index.ts
│   │       ├── job.types.ts
│   │       ├── project.types.ts
│   │       ├── crawl.types.ts
│   │       ├── analysis.types.ts
│   │       ├── component.types.ts
│   │       ├── animation.types.ts
│   │       ├── generation.types.ts    # includes output_format: 'nextjs' | 'html'
│   │       ├── provider.types.ts
│   │       ├── user.types.ts
│   │       └── websocket.types.ts
│   │
│   ├── shared-utils/
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   └── src/
│   │       ├── index.ts
│   │       ├── url-utils.ts
│   │       ├── color-utils.ts
│   │       ├── css-utils.ts
│   │       ├── formatting.ts
│   │       └── validation.ts
│   │
│   └── ui-kit/                        # Shared React components
│       ├── package.json
│       ├── tsconfig.json
│       ├── tailwind.config.js
│       └── src/
│           ├── index.ts
│           ├── components/
│           │   ├── JobStatusBadge.tsx
│           │   ├── ProviderBadge.tsx
│           │   ├── AnimationTypeTag.tsx
│           │   └── CodeBlock.tsx
│           └── tokens/
│               ├── colors.ts
│               ├── typography.ts
│               └── spacing.ts
│
│
│  ═══════════════════════════════════════════════
│  APPS
│  ═══════════════════════════════════════════════
│
├── apps/
│   │
│   ├── ─────────────────────────────────────────
│   ├── frontend/                      [~148 files]  Next.js 16.2.9 Dashboard
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   ├── next.config.ts             # reactCompiler: true, Turbopack default
│   │   ├── tailwind.config.ts
│   │   ├── postcss.config.mjs
│   │   ├── components.json            # shadcn/ui config
│   │   ├── .env.local.example
│   │   │
│   │   ├── public/
│   │   │   ├── favicon.ico
│   │   │   ├── logo.svg
│   │   │   └── logo-dark.svg
│   │   │
│   │   └── src/
│   │       ├── app/                   # Next.js 16 App Router
│   │       │   ├── layout.tsx
│   │       │   ├── page.tsx           # Landing page
│   │       │   ├── globals.css
│   │       │   ├── not-found.tsx
│   │       │   ├── error.tsx
│   │       │   ├── loading.tsx
│   │       │   │
│   │       │   ├── (auth)/
│   │       │   │   ├── layout.tsx
│   │       │   │   ├── login/
│   │       │   │   │   └── page.tsx
│   │       │   │   └── register/
│   │       │   │       └── page.tsx
│   │       │   │
│   │       │   ├── (dashboard)/
│   │       │   │   ├── layout.tsx
│   │       │   │   ├── dashboard/
│   │       │   │   │   └── page.tsx
│   │       │   │   ├── projects/
│   │       │   │   │   ├── page.tsx
│   │       │   │   │   ├── new/
│   │       │   │   │   │   └── page.tsx
│   │       │   │   │   └── [id]/
│   │       │   │   │       ├── page.tsx
│   │       │   │   │       ├── loading.tsx
│   │       │   │   │       ├── pages/
│   │       │   │   │       │   └── page.tsx
│   │       │   │   │       ├── analyze/
│   │       │   │   │       │   └── page.tsx
│   │       │   │   │       ├── generate/
│   │       │   │   │       │   └── page.tsx
│   │       │   │   │       ├── preview/
│   │       │   │   │       │   └── page.tsx
│   │       │   │   │       └── export/
│   │       │   │   │           └── page.tsx
│   │       │   │   ├── jobs/
│   │       │   │   │   ├── page.tsx
│   │       │   │   │   └── [id]/
│   │       │   │   │       └── page.tsx
│   │       │   │   └── settings/
│   │       │   │       ├── page.tsx
│   │       │   │       ├── providers/
│   │       │   │       │   └── page.tsx
│   │       │   │       └── api-keys/
│   │       │   │           └── page.tsx
│   │       │   │
│   │       │   └── api/               # Next.js API proxy routes
│   │       │       └── [...path]/
│   │       │           └── route.ts
│   │       │
│   │       ├── components/
│   │       │   ├── ui/                # shadcn/ui primitives [22 files]
│   │       │   │   ├── button.tsx
│   │       │   │   ├── card.tsx
│   │       │   │   ├── badge.tsx
│   │       │   │   ├── input.tsx
│   │       │   │   ├── select.tsx
│   │       │   │   ├── dialog.tsx
│   │       │   │   ├── progress.tsx
│   │       │   │   ├── tabs.tsx
│   │       │   │   ├── toast.tsx
│   │       │   │   ├── tooltip.tsx
│   │       │   │   ├── skeleton.tsx
│   │       │   │   ├── separator.tsx
│   │       │   │   ├── dropdown-menu.tsx
│   │       │   │   ├── scroll-area.tsx
│   │       │   │   ├── switch.tsx
│   │       │   │   ├── label.tsx
│   │       │   │   ├── textarea.tsx
│   │       │   │   ├── alert.tsx
│   │       │   │   ├── collapsible.tsx
│   │       │   │   ├── table.tsx
│   │       │   │   ├── sheet.tsx
│   │       │   │   └── popover.tsx
│   │       │   │
│   │       │   ├── layout/
│   │       │   │   ├── Sidebar.tsx
│   │       │   │   ├── SidebarNav.tsx
│   │       │   │   ├── Header.tsx
│   │       │   │   ├── Footer.tsx
│   │       │   │   ├── Breadcrumbs.tsx
│   │       │   │   └── ThemeToggle.tsx
│   │       │   │
│   │       │   ├── dashboard/
│   │       │   │   ├── StatsCards.tsx
│   │       │   │   ├── RecentJobsList.tsx
│   │       │   │   ├── ProviderStatusWidget.tsx
│   │       │   │   └── QuickStartForm.tsx
│   │       │   │
│   │       │   ├── project/
│   │       │   │   ├── ProjectCard.tsx
│   │       │   │   ├── ProjectGrid.tsx
│   │       │   │   ├── NewProjectForm.tsx
│   │       │   │   ├── URLInputSection.tsx
│   │       │   │   ├── ImageDropzone.tsx
│   │       │   │   ├── OutputFormatSelector.tsx  # nextjs | html toggle
│   │       │   │   └── CrawlDepthControl.tsx
│   │       │   │
│   │       │   ├── analysis/
│   │       │   │   ├── AnalysisSummary.tsx
│   │       │   │   ├── ComponentTree.tsx
│   │       │   │   ├── ComponentNode.tsx
│   │       │   │   ├── ColorPaletteDisplay.tsx
│   │       │   │   ├── TypographyMap.tsx
│   │       │   │   ├── AnimationInventory.tsx
│   │       │   │   ├── AnimationCard.tsx         # shows tier: CSS / Motion / GSAP
│   │       │   │   ├── BreakpointVisualizer.tsx
│   │       │   │   └── PageStructureMap.tsx
│   │       │   │
│   │       │   ├── generator/
│   │       │   │   ├── GeneratorPanel.tsx
│   │       │   │   ├── ModelSelector.tsx         # Gemini 3.5 / Groq GPT-OSS / etc
│   │       │   │   ├── AnimationLibraryPicker.tsx
│   │       │   │   ├── GSAPLicenseWarning.tsx    # shown when GSAP tier detected
│   │       │   │   ├── GenerationProgress.tsx
│   │       │   │   └── TokenUsageBar.tsx
│   │       │   │
│   │       │   ├── preview/
│   │       │   │   ├── PreviewFrame.tsx
│   │       │   │   ├── SideBySideView.tsx
│   │       │   │   ├── ViewportControls.tsx      # desktop / tablet / mobile
│   │       │   │   ├── OriginalScreenshot.tsx
│   │       │   │   └── DiffOverlay.tsx
│   │       │   │
│   │       │   ├── job/
│   │       │   │   ├── JobCard.tsx
│   │       │   │   ├── JobStatusBadge.tsx
│   │       │   │   ├── JobProgressStepper.tsx
│   │       │   │   ├── JobLogs.tsx
│   │       │   │   ├── JobErrorDisplay.tsx
│   │       │   │   └── JobActions.tsx
│   │       │   │
│   │       │   └── export/
│   │       │       ├── ExportDialog.tsx
│   │       │       ├── FormatSelector.tsx        # zip / github / vercel
│   │       │       └── DownloadButton.tsx
│   │       │
│   │       ├── hooks/
│   │       │   ├── useWebSocket.ts
│   │       │   ├── useJobStream.ts
│   │       │   ├── useProjects.ts
│   │       │   ├── useJobs.ts
│   │       │   ├── useAnalysis.ts
│   │       │   ├── useGeneration.ts
│   │       │   ├── useProviderStatus.ts
│   │       │   └── useAuth.ts
│   │       │
│   │       ├── lib/
│   │       │   ├── api-client.ts
│   │       │   ├── ws-client.ts
│   │       │   ├── auth.ts
│   │       │   ├── utils.ts
│   │       │   └── constants.ts
│   │       │
│   │       ├── store/
│   │       │   ├── index.ts
│   │       │   ├── auth.store.ts
│   │       │   ├── project.store.ts
│   │       │   ├── job.store.ts
│   │       │   └── ui.store.ts
│   │       │
│   │       └── types/
│   │           ├── index.ts
│   │           └── next-auth.d.ts
│   │
│   │
│   └── ─────────────────────────────────────────
│   └── gateway/                       [~168 files]  FastAPI 0.138.0 Main Backend
│       ├── pyproject.toml
│       ├── uv.lock
│       ├── .python-version            # 3.13
│       ├── alembic.ini
│       ├── pytest.ini
│       ├── mypy.ini
│       ├── ruff.toml
│       │
│       ├── alembic/
│       │   ├── env.py
│       │   ├── script.py.mako
│       │   └── versions/
│       │       ├── 001_users_table.py
│       │       ├── 002_projects_table.py
│       │       ├── 003_jobs_table.py
│       │       ├── 004_pages_table.py
│       │       ├── 005_components_table.py
│       │       ├── 006_design_tokens_table.py
│       │       ├── 007_animations_table.py
│       │       ├── 008_generation_results.py
│       │       ├── 009_api_usage_logs.py
│       │       └── 010_provider_health.py
│       │
│       └── src/
│           ├── __init__.py
│           ├── main.py
│           ├── app.py
│           ├── config.py              # Settings from env, Pydantic v2 BaseSettings
│           │
│           ├── api/
│           │   ├── __init__.py
│           │   ├── deps.py            # Dependency injection (DB session, auth, etc.)
│           │   ├── router.py
│           │   │
│           │   ├── v1/
│           │   │   ├── __init__.py
│           │   │   ├── auth/
│           │   │   │   ├── __init__.py
│           │   │   │   ├── router.py
│           │   │   │   ├── schemas.py
│           │   │   │   └── service.py
│           │   │   ├── projects/
│           │   │   │   ├── __init__.py
│           │   │   │   ├── router.py
│           │   │   │   ├── schemas.py
│           │   │   │   └── service.py
│           │   │   ├── jobs/
│           │   │   │   ├── __init__.py
│           │   │   │   ├── router.py
│           │   │   │   ├── schemas.py
│           │   │   │   └── service.py
│           │   │   ├── crawl/
│           │   │   │   ├── __init__.py
│           │   │   │   ├── router.py
│           │   │   │   ├── schemas.py
│           │   │   │   └── service.py
│           │   │   ├── analyze/
│           │   │   │   ├── __init__.py
│           │   │   │   ├── router.py
│           │   │   │   ├── schemas.py
│           │   │   │   └── service.py
│           │   │   ├── generate/
│           │   │   │   ├── __init__.py
│           │   │   │   ├── router.py
│           │   │   │   ├── schemas.py  # output_format: Literal['nextjs', 'html']
│           │   │   │   └── service.py
│           │   │   ├── export/
│           │   │   │   ├── __init__.py
│           │   │   │   ├── router.py
│           │   │   │   ├── schemas.py
│           │   │   │   └── service.py
│           │   │   └── providers/
│           │   │       ├── __init__.py
│           │   │       ├── router.py   # health, status, manual switch
│           │   │       └── schemas.py
│           │   │
│           │   └── websocket/
│           │       ├── __init__.py
│           │       ├── router.py
│           │       ├── handlers.py
│           │       └── events.py
│           │
│           ├── core/
│           │   ├── __init__.py
│           │   ├── database.py        # Async SQLAlchemy engine
│           │   ├── redis_client.py
│           │   ├── celery_app.py
│           │   ├── storage.py         # MinIO S3-compatible wrapper
│           │   ├── security.py        # JWT, bcrypt
│           │   ├── exceptions.py
│           │   ├── middleware/
│           │   │   ├── __init__.py
│           │   │   ├── auth.py
│           │   │   ├── rate_limit.py
│           │   │   ├── cors.py
│           │   │   ├── request_logging.py
│           │   │   └── error_handler.py
│           │   └── events/
│           │       ├── __init__.py
│           │       ├── startup.py
│           │       └── shutdown.py
│           │
│           ├── models/                # SQLAlchemy 2.x ORM (async)
│           │   ├── __init__.py
│           │   ├── base.py
│           │   ├── user.py
│           │   ├── project.py
│           │   ├── job.py
│           │   ├── page.py
│           │   ├── component.py
│           │   ├── design_token.py
│           │   ├── animation.py
│           │   ├── generation_result.py
│           │   ├── api_usage_log.py
│           │   └── provider_health.py
│           │
│           ├── repositories/          # Repository pattern — all DB access here
│           │   ├── __init__.py
│           │   ├── base.py
│           │   ├── user_repo.py
│           │   ├── project_repo.py
│           │   ├── job_repo.py
│           │   ├── page_repo.py
│           │   ├── component_repo.py
│           │   ├── animation_repo.py
│           │   ├── token_repo.py
│           │   └── generation_repo.py
│           │
│           ├── services/              # Business logic (no DB access directly)
│           │   ├── __init__.py
│           │   ├── auth_service.py
│           │   ├── project_service.py
│           │   ├── job_service.py
│           │   ├── crawl_service.py
│           │   ├── analyze_service.py
│           │   ├── generate_service.py
│           │   ├── export_service.py
│           │   ├── zip_builder.py     # Assembles output into downloadable zip
│           │   └── notification_service.py
│           │
│           ├── tasks/                 # Celery async tasks
│           │   ├── __init__.py
│           │   ├── crawl_tasks.py
│           │   ├── analyze_tasks.py
│           │   ├── generate_tasks.py
│           │   ├── export_tasks.py
│           │   └── cleanup_tasks.py
│           │
│           └── schemas/               # Pydantic v2 request/response models
│               ├── __init__.py
│               ├── common.py
│               ├── user.py
│               ├── project.py
│               ├── job.py
│               ├── page.py
│               ├── component.py
│               ├── animation.py
│               └── generation.py
│
│
│  ═══════════════════════════════════════════════
│  SERVICES (Python Microservices)
│  ═══════════════════════════════════════════════
│
├── services/
│   │
│   ├── ─────────────────────────────────────────
│   ├── llm-gateway/                   [~28 files]  LiteLLM self-hosted proxy
│   │   ├── pyproject.toml
│   │   ├── .python-version            # 3.13
│   │   ├── Dockerfile
│   │   ├── litellm_config.yaml        # THE file to update on provider deprecations
│   │   └── src/
│   │       ├── __init__.py
│   │       ├── main.py
│   │       ├── config.py
│   │       ├── routing/
│   │       │   ├── __init__.py
│   │       │   ├── task_router.py     # Route by task type: vision / codegen / bulk
│   │       │   ├── circuit_breaker.py # Opens on N fails, cooldown 30s
│   │       │   ├── fallback_chain.py  # Gemini→Groq→OpenRouter→Ollama
│   │       │   └── rate_tracker.py    # Monitors free tier daily limits
│   │       ├── providers/
│   │       │   ├── __init__.py
│   │       │   ├── gemini_config.py   # gemini-3.5-flash, gemini-3.5-flash-lite
│   │       │   ├── groq_config.py     # openai/gpt-oss-120b, qwen/qwen3.6-27b
│   │       │   ├── openrouter_config.py
│   │       │   └── ollama_config.py   # qwen2.5-coder:7b (local RTX 3050)
│   │       └── monitoring/
│   │           ├── __init__.py
│   │           ├── health_checker.py
│   │           └── usage_tracker.py
│   │
│   ├── ─────────────────────────────────────────
│   ├── crawler/                       [~88 files]  Web Crawl Service
│   │   ├── pyproject.toml
│   │   ├── .python-version            # 3.13
│   │   ├── Dockerfile
│   │   └── src/
│   │       ├── __init__.py
│   │       ├── main.py
│   │       │
│   │       ├── crawlers/
│   │       │   ├── __init__.py
│   │       │   ├── base_crawler.py
│   │       │   ├── playwright_crawler.py    # JS-heavy sites, animations, CDP
│   │       │   ├── crawl4ai_crawler.py      # LLM-ready markdown output
│   │       │   ├── static_crawler.py        # Fast httpx + BeautifulSoup4
│   │       │   └── image_input_processor.py # Image input mode (no URL needed)
│   │       │
│   │       ├── extractors/
│   │       │   ├── __init__.py
│   │       │   ├── html_extractor.py
│   │       │   ├── css_extractor.py
│   │       │   ├── javascript_extractor.py
│   │       │   ├── asset_extractor.py       # Images, fonts, SVGs, icons
│   │       │   ├── meta_extractor.py        # OG tags, meta, title, description
│   │       │   └── sitemap_extractor.py
│   │       │
│   │       ├── processors/
│   │       │   ├── __init__.py
│   │       │   ├── dom_compressor.py        # AX tree compression (CDP pattern)
│   │       │   ├── css_parser.py            # tinycss2 based
│   │       │   ├── css_variable_extractor.py # CSS custom properties / design tokens
│   │       │   ├── animation_detector.py    # CSS @keyframes, transitions, will-change
│   │       │   ├── js_library_detector.py   # Detects GSAP / Motion / AOS in page JS
│   │       │   ├── color_extractor.py       # Palette from CSS + computed styles
│   │       │   ├── font_analyzer.py         # Font families, weights, sizes
│   │       │   ├── layout_mode_detector.py  # Grid vs Flex vs absolute positioning
│   │       │   ├── breakpoint_extractor.py  # @media queries → responsive map
│   │       │   ├── scroll_behavior_detector.py
│   │       │   └── screenshot_manager.py    # Full-page, viewport, element screenshots
│   │       │
│   │       ├── anti_detection/
│   │       │   ├── __init__.py
│   │       │   ├── stealth_config.py
│   │       │   ├── user_agent_rotator.py
│   │       │   └── crawl_rate_limiter.py
│   │       │
│   │       └── models/
│   │           ├── __init__.py
│   │           ├── crawl_result.py
│   │           ├── page_data.py
│   │           └── asset_manifest.py
│   │
│   ├── ─────────────────────────────────────────
│   ├── analyzer/                      [~98 files]  AI Analysis Service
│   │   ├── pyproject.toml
│   │   ├── .python-version            # 3.13
│   │   ├── Dockerfile
│   │   └── src/
│   │       ├── __init__.py
│   │       ├── main.py
│   │       │
│   │       ├── vision/
│   │       │   ├── __init__.py
│   │       │   ├── base_vision_client.py
│   │       │   ├── gemini_vision.py         # gemini-3.5-flash (updated)
│   │       │   ├── groq_vision.py           # gpt-oss-120b fallback (updated)
│   │       │   └── vision_router.py         # Circuit breaker included
│   │       │
│   │       ├── analyzers/
│   │       │   ├── __init__.py
│   │       │   ├── layout_analyzer.py
│   │       │   ├── component_identifier.py  # Navbar/Hero/Card/Form/Footer etc.
│   │       │   ├── design_token_extractor.py
│   │       │   ├── animation_classifier.py  # Type → tier mapping
│   │       │   ├── interaction_detector.py  # Hover / scroll / click effects
│   │       │   ├── nav_structure_analyzer.py
│   │       │   ├── grid_system_analyzer.py
│   │       │   └── content_classifier.py
│   │       │
│   │       ├── animation_pipeline/    # Animation detection engine
│   │       │   ├── __init__.py
│   │       │   ├── animation_detector.py        # Master detector
│   │       │   ├── css_animation_parser.py      # Tier 1: CSS keyframes/transitions
│   │       │   ├── motion_animation_mapper.py   # Tier 2: Motion/Framer Motion
│   │       │   ├── gsap_animation_mapper.py     # Tier 3: GSAP + license warning flag
│   │       │   ├── animation_tier_classifier.py # simple → medium → complex
│   │       │   ├── scroll_trigger_analyzer.py
│   │       │   ├── timing_extractor.py          # duration, delay, iteration
│   │       │   └── easing_mapper.py             # CSS easing → GSAP ease names
│   │       │
│   │       ├── models/
│   │       │   ├── __init__.py
│   │       │   ├── analysis_result.py
│   │       │   ├── component_spec.py
│   │       │   ├── design_tokens.py
│   │       │   ├── animation_spec.py
│   │       │   └── interaction_map.py
│   │       │
│   │       └── prompts/
│   │           ├── __init__.py
│   │           ├── layout_analysis_prompt.py
│   │           ├── component_detection_prompt.py
│   │           ├── animation_classification_prompt.py
│   │           ├── design_token_prompt.py
│   │           └── interaction_detection_prompt.py
│   │
│   ├── ─────────────────────────────────────────
│   ├── generator/                     [~118 files]  Code Generation Service
│   │   ├── pyproject.toml
│   │   ├── .python-version            # 3.13
│   │   ├── Dockerfile
│   │   └── src/
│   │       ├── __init__.py
│   │       ├── main.py
│   │       │
│   │       ├── generators/
│   │       │   ├── __init__.py
│   │       │   ├── base_generator.py
│   │       │   │
│   │       │   ├── nextjs/            # Next.js 16 output mode
│   │       │   │   ├── __init__.py
│   │       │   │   ├── component_generator.py
│   │       │   │   ├── page_generator.py
│   │       │   │   ├── layout_generator.py
│   │       │   │   ├── hook_generator.py
│   │       │   │   ├── route_generator.py
│   │       │   │   ├── tailwind_generator.py
│   │       │   │   ├── shadcn_mapper.py     # Map components to shadcn/ui
│   │       │   │   └── project_scaffolder.py
│   │       │   │
│   │       │   ├── html/              # Plain HTML/CSS/JS output mode
│   │       │   │   ├── __init__.py
│   │       │   │   ├── html_generator.py
│   │       │   │   ├── css_generator.py
│   │       │   │   ├── vanilla_js_generator.py
│   │       │   │   └── file_structurer.py
│   │       │   │
│   │       │   └── animations/        # Animation code generators
│   │       │       ├── __init__.py
│   │       │       ├── css_animation_generator.py    # Tier 1
│   │       │       ├── motion_generator.py           # Tier 2 (MIT)
│   │       │       ├── gsap_generator.py             # Tier 3 + GSAP warning file
│   │       │       ├── animation_fallback_chain.py   # CSS→Motion→GSAP logic
│   │       │       └── scroll_trigger_generator.py
│   │       │
│   │       ├── templates/             # Jinja2 code templates
│   │       │   ├── nextjs/
│   │       │   │   ├── component.tsx.j2
│   │       │   │   ├── page.tsx.j2
│   │       │   │   ├── layout.tsx.j2
│   │       │   │   ├── hook.ts.j2
│   │       │   │   ├── context.tsx.j2
│   │       │   │   ├── next.config.ts.j2  # reactCompiler: true
│   │       │   │   ├── tailwind.config.ts.j2
│   │       │   │   ├── package.json.j2
│   │       │   │   └── tsconfig.json.j2
│   │       │   ├── html/
│   │       │   │   ├── index.html.j2
│   │       │   │   ├── styles.css.j2
│   │       │   │   └── main.js.j2
│   │       │   └── animations/
│   │       │       ├── css_keyframes.css.j2
│   │       │       ├── motion_component.tsx.j2
│   │       │       ├── gsap_timeline.js.j2
│   │       │       └── GSAP_LICENSE_WARNING.md.j2   # injected into output zip
│   │       │
│   │       ├── prompts/
│   │       │   ├── __init__.py
│   │       │   ├── system_prompt.py
│   │       │   ├── component_prompt.py
│   │       │   ├── page_prompt.py
│   │       │   ├── animation_prompt.py
│   │       │   ├── style_prompt.py
│   │       │   └── html_prompt.py
│   │       │
│   │       └── validators/
│   │           ├── __init__.py
│   │           ├── tsx_syntax_validator.py
│   │           ├── html_validator.py
│   │           ├── css_validator.py
│   │           ├── json_repair.py       # Retry + repair for malformed LLM JSON
│   │           └── import_resolver.py
│   │
│   └── ─────────────────────────────────────────
│   └── preview/                       [~38 files]  Live Preview Service
│       ├── package.json
│       ├── tsconfig.json
│       ├── vite.config.ts
│       ├── Dockerfile
│       └── src/
│           ├── index.ts
│           ├── server.ts
│           ├── builder.ts             # Vite build wrapper for generated projects
│           ├── sandbox.ts             # Isolated file system per job
│           ├── hot-reload.ts
│           └── diff-engine.ts         # Screenshot diff: original vs generated
│
│
│  ═══════════════════════════════════════════════
│  AGENTS (LangGraph 1.2.6 Orchestration)
│  ═══════════════════════════════════════════════
│
├── agents/                            [~92 files]
│   ├── pyproject.toml
│   ├── .python-version                # 3.13
│   ├── Dockerfile
│   └── src/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── graphs/                    # LangGraph state machines
│       │   ├── __init__.py
│       │   ├── main_orchestrator.py   # Master pipeline graph
│       │   ├── crawl_graph.py
│       │   ├── analyze_graph.py
│       │   ├── generate_nextjs_graph.py
│       │   ├── generate_html_graph.py
│       │   └── export_graph.py
│       │
│       ├── nodes/                     # Individual graph nodes (agent steps)
│       │   ├── __init__.py
│       │   ├── input_validator_node.py
│       │   ├── url_resolver_node.py
│       │   ├── screenshot_capture_node.py
│       │   ├── dom_parser_node.py
│       │   ├── css_analysis_node.py
│       │   ├── js_library_detect_node.py
│       │   ├── vision_analysis_node.py
│       │   ├── component_map_node.py
│       │   ├── animation_extract_node.py
│       │   ├── design_token_node.py
│       │   ├── code_gen_node.py
│       │   ├── animation_gen_node.py
│       │   ├── validation_node.py
│       │   ├── retry_node.py          # Handles malformed LLM output
│       │   ├── assembler_node.py
│       │   └── exporter_node.py
│       │
│       ├── state/
│       │   ├── __init__.py
│       │   ├── pipeline_state.py      # Full TypedDict LangGraph state schema
│       │   ├── checkpointer.py        # PostgresSaver (production checkpoint)
│       │   └── state_reducers.py
│       │
│       ├── tools/
│       │   ├── __init__.py
│       │   ├── browser_tool.py
│       │   ├── css_parse_tool.py
│       │   ├── storage_read_tool.py
│       │   ├── storage_write_tool.py
│       │   ├── llm_call_tool.py       # Calls LiteLLM gateway
│       │   └── code_validate_tool.py
│       │
│       └── memory/
│           ├── __init__.py
│           ├── short_term.py          # Redis (within a single job run)
│           └── project_memory.py      # PostgreSQL (persists across jobs)
│
│
│  ═══════════════════════════════════════════════
│  TESTS
│  ═══════════════════════════════════════════════
│
└── tests/                             [~158 files]
    ├── conftest.py
    ├── pytest.ini
    │
    ├── fixtures/
    │   ├── html_samples/
    │   │   ├── landing_page.html
    │   │   ├── ecommerce.html
    │   │   ├── saas_pricing.html
    │   │   ├── portfolio.html
    │   │   └── blog_layout.html
    │   ├── css_samples/
    │   │   ├── animations.css
    │   │   ├── transitions.css
    │   │   └── design_tokens.css
    │   ├── screenshots/
    │   │   ├── landing_full.png
    │   │   ├── ecommerce_full.png
    │   │   └── portfolio_full.png
    │   └── mock_responses/
    │       ├── gemini_vision_mock.json
    │       ├── groq_gptoss_mock.json
    │       └── crawl4ai_mock.json
    │
    ├── unit/
    │   ├── gateway/
    │   │   ├── test_auth_service.py
    │   │   ├── test_job_service.py
    │   │   ├── test_project_service.py
    │   │   ├── test_export_service.py
    │   │   └── test_schemas.py
    │   ├── crawler/
    │   │   ├── test_css_extractor.py
    │   │   ├── test_animation_detector.py
    │   │   ├── test_js_library_detector.py
    │   │   ├── test_dom_compressor.py
    │   │   └── test_color_extractor.py
    │   ├── analyzer/
    │   │   ├── test_component_identifier.py
    │   │   ├── test_animation_classifier.py
    │   │   ├── test_animation_tier_classifier.py
    │   │   ├── test_design_token_extractor.py
    │   │   └── test_vision_router.py
    │   ├── generator/
    │   │   ├── test_nextjs_component_gen.py
    │   │   ├── test_html_generator.py
    │   │   ├── test_css_animation_gen.py
    │   │   ├── test_motion_generator.py
    │   │   ├── test_gsap_generator.py
    │   │   ├── test_animation_fallback_chain.py
    │   │   └── test_validators.py
    │   └── llm-gateway/
    │       ├── test_circuit_breaker.py
    │       ├── test_fallback_chain.py
    │       ├── test_task_router.py
    │       └── test_rate_tracker.py
    │
    ├── integration/
    │   ├── test_crawl_pipeline.py
    │   ├── test_analyze_pipeline.py
    │   ├── test_generate_nextjs_pipeline.py
    │   ├── test_generate_html_pipeline.py
    │   ├── test_animation_end_to_end.py
    │   ├── test_api_endpoints.py
    │   └── test_websocket_stream.py
    │
    └── e2e/
        ├── test_url_to_nextjs.py
        ├── test_url_to_html.py
        ├── test_image_to_nextjs.py
        └── test_full_workflow.py
```

---

## 7. File Count Summary

| Section | Files |
|---------|-------|
| Root + config files | 25 |
| `.github/` CI/CD | 14 |
| `docs/` + ADRs | 24 |
| `scripts/` | 10 |
| `infrastructure/` (Docker/K8s/monitoring) | 38 |
| `packages/` (shared-types, utils, ui-kit) | 55 |
| `apps/frontend/` (Next.js 16 dashboard) | 148 |
| `apps/gateway/` (FastAPI 0.138.0) | 168 |
| `services/llm-gateway/` (LiteLLM) | 28 |
| `services/crawler/` | 88 |
| `services/analyzer/` | 98 |
| `services/generator/` | 118 |
| `services/preview/` | 38 |
| `agents/` (LangGraph 1.2.6) | 92 |
| `tests/` (unit + integration + e2e) | 158 |
| **TOTAL** | **~1,102** |

---

## 8. Build Phases (Multi-Chat Strategy)

Each phase produces independently runnable, testable output.
Build one phase per 1–3 chat sessions.

### Phase 1 — Foundation (Chats 1–3)
Files to build:
- Root: `docker-compose.yml`, `docker-compose.dev.yml`, `.env.example`, `Makefile`
- `apps/gateway/`: `pyproject.toml`, `config.py`, `main.py`, `app.py`, `core/database.py`,
  `core/redis_client.py`, `core/celery_app.py`
- `apps/gateway/alembic/` + all 10 migration files
- `apps/gateway/src/models/` (all 11 model files)
- `services/llm-gateway/litellm_config.yaml`
- `infrastructure/docker/` (all Dockerfiles)

**Milestone:** `docker compose up` → PostgreSQL running, migrations applied, FastAPI `/health` responds.

---

### Phase 2 — Crawler Service (Chats 4–6)
Files to build:
- `services/crawler/src/crawlers/` (all 5 crawler files)
- `services/crawler/src/extractors/` (all 6 extractor files)
- `services/crawler/src/processors/` (all 11 processor files)
- `services/crawler/src/anti_detection/` (3 files)
- `services/crawler/src/models/` (3 files)
- `tests/unit/crawler/` (5 test files)

**Milestone:** Given a URL → returns structured `CrawlResult` JSON saved to MinIO.
CSS extracted. Animations detected. Screenshots captured.

---

### Phase 3 — Analyzer Service (Chats 7–9)
Files to build:
- `services/analyzer/src/vision/` (4 files — using `gemini-3.5-flash`)
- `services/analyzer/src/analyzers/` (8 files)
- `services/analyzer/src/animation_pipeline/` (8 files)
- `services/analyzer/src/models/` (5 files)
- `services/analyzer/src/prompts/` (5 files)
- `tests/unit/analyzer/` (5 test files)

**Milestone:** Given a `CrawlResult` → returns `AnalysisResult` with component tree,
design tokens, animation inventory (each tagged CSS/Motion/GSAP), and interaction map.

---

### Phase 4 — LangGraph Agent Pipeline (Chats 10–12)
Files to build:
- `agents/src/graphs/` (6 graph files)
- `agents/src/nodes/` (16 node files)
- `agents/src/state/` (3 files)
- `agents/src/tools/` (6 files)
- `agents/src/memory/` (2 files)
- `apps/gateway/src/api/v1/` (all route groups wired up)
- `apps/gateway/src/api/websocket/` (3 files — real-time job progress)

**Milestone:** POST `/api/v1/crawl` → LangGraph graph runs → job streams progress
via WebSocket → final state checkpointed in PostgreSQL.

---

### Phase 5 — Generator Service (Chats 13–16)
Files to build:
- `services/generator/src/generators/nextjs/` (8 files)
- `services/generator/src/generators/html/` (4 files)
- `services/generator/src/generators/animations/` (5 files)
- `services/generator/src/templates/` (all 16 Jinja2 template files)
- `services/generator/src/prompts/` (6 files)
- `services/generator/src/validators/` (5 files)
- `tests/unit/generator/` (7 test files)

**Milestone:** Given an `AnalysisResult` → generates complete Next.js 16 project
OR plain HTML/CSS/JS project, with correct animation tier applied throughout.

---

### Phase 6 — Frontend Dashboard (Chats 17–19)
Files to build:
- `apps/frontend/src/app/` (all pages and routes)
- `apps/frontend/src/components/` (all 50+ component files)
- `apps/frontend/src/hooks/` (8 hook files)
- `apps/frontend/src/store/` (5 store files)
- `apps/frontend/src/lib/` (5 lib files)

**Milestone:** Full UI — create project (URL or image input), choose output format,
watch live job progress, view analysis results (component tree, color palette, animation
inventory with tier badges), side-by-side preview comparison.

---

### Phase 7 — Preview Service + Export (Chat 20)
Files to build:
- `services/preview/src/` (6 files)
- `apps/gateway/src/services/zip_builder.py`
- `apps/gateway/src/api/v1/export/` (4 files)
- `apps/frontend/src/components/export/` (3 files)

**Milestone:** Generated code runs in a sandboxed Vite preview iframe.
Export downloads a ready-to-deploy zip containing the full project.

---

### Phase 8 — Production Hardening (Chats 21–22)
Files to build:
- `tests/integration/` (7 files)
- `tests/e2e/` (4 files)
- `infrastructure/kubernetes/` (all K8s manifests)
- `infrastructure/monitoring/` (4 files)
- `infrastructure/nginx/` (4 files)
- `.github/workflows/` (6 CI/CD files)
- `docs/` (all documentation)

**Milestone:** Full test suite passing. CI/CD pipeline green.
Kubernetes manifests ready for cloud deploy. Monitoring dashboards live.

---

## 9. Key Architectural Decisions

### Model String Abstraction (Critical)
Never hardcode model strings in application code. All model references live
exclusively in `services/llm-gateway/litellm_config.yaml`. When Google or Groq
deprecate models (as happened twice in Q2 2026), zero application code changes.

```yaml
# The only file that references model names:
# services/llm-gateway/src/litellm_config.yaml
model_list:
  - model_name: vision-primary
    litellm_params:
      model: gemini/gemini-3.5-flash       # Update here only
  - model_name: codegen-primary
    litellm_params:
      model: groq/openai/gpt-oss-120b      # Update here only
```

### Dual Output Mode
The `output_format` field (`'nextjs' | 'html'`) is set once at project creation.
LangGraph's `main_orchestrator.py` branches to either `generate_nextjs_graph` or
`generate_html_graph` at dispatch time. Both share the same analysis pipeline.

### Animation Fallback Chain
```python
# services/generator/src/generators/animations/animation_fallback_chain.py
def select_tier(animation_spec: AnimationSpec, user_allow_gsap: bool) -> AnimationTier:
    if animation_spec.complexity == "simple":
        return AnimationTier.CSS
    elif animation_spec.complexity == "medium":
        return AnimationTier.MOTION
    elif animation_spec.complexity == "complex":
        if user_allow_gsap:
            return AnimationTier.GSAP   # + writes GSAP_LICENSE_WARNING.md to output
        return AnimationTier.MOTION     # Motion approximation fallback
```

### LangGraph Checkpointing
All agent state is persisted via `PostgresSaver` (LangGraph 1.2 built-in).
Jobs survive server restarts. Failed jobs can resume from last checkpoint.
Human-in-the-loop interrupts are supported at any node boundary.

---

## 10. Environment Variables Reference

```bash
# .env.example

# ── Database ──────────────────────────────────────
DATABASE_URL=postgresql+asyncpg://websynth:password@localhost:5432/websynth
REDIS_URL=redis://localhost:6379/0

# ── Storage ───────────────────────────────────────
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=websynth
MINIO_SECRET_KEY=websynth_secret
MINIO_BUCKET=websynth-assets

# ── LLM Providers (free tier first) ───────────────
GEMINI_API_KEY=                     # gemini-3.5-flash (primary)
GROQ_API_KEY=                       # openai/gpt-oss-120b (fallback 1)
OPENROUTER_API_KEY=                 # llama-4-scout (fallback 2)
OLLAMA_BASE_URL=http://ollama:11434 # qwen2.5-coder:7b (local fallback)

# ── LiteLLM Gateway ───────────────────────────────
LITELLM_MASTER_KEY=sk-websynth-local
LITELLM_PORT=4000

# ── Langfuse Observability ────────────────────────
LANGFUSE_SECRET_KEY=
LANGFUSE_PUBLIC_KEY=
LANGFUSE_HOST=http://localhost:3001

# ── App Security ──────────────────────────────────
SECRET_KEY=your-jwt-secret-32-chars-minimum
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ── Frontend ──────────────────────────────────────
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

---

## 11. Docker Services Map

```yaml
# docker-compose.yml — service list

services:
  # ── Core Infrastructure ──────────────────────────
  postgres:        # PostgreSQL 16 — primary database
  redis:           # Redis 7 — Celery broker + agent short-term memory
  minio:           # MinIO — S3-compatible storage for screenshots + outputs

  # ── AI Gateway ───────────────────────────────────
  litellm:         # LiteLLM proxy — port 4000
  langfuse:        # Observability — port 3001
  langfuse-db:     # PostgreSQL for Langfuse (separate from app DB)

  # ── Backend Services ─────────────────────────────
  gateway:         # FastAPI 0.138.0 — port 8000
  celery-worker:   # Celery worker (same image as gateway)
  celery-beat:     # Celery periodic tasks (cleanup, health checks)

  # ── Microservices ────────────────────────────────
  crawler:         # Playwright + Crawl4AI — port 8001
  analyzer:        # Vision AI + component analysis — port 8002
  generator:       # Code generation — port 8003
  agents:          # LangGraph orchestration — port 8004
  preview:         # Vite sandbox preview — port 8005

  # ── Frontend ─────────────────────────────────────
  frontend:        # Next.js 16.2.9 — port 3000

  # ── Reverse Proxy ────────────────────────────────
  nginx:           # Routes all services — port 80/443

  # ── Local LLM (optional) ─────────────────────────
  ollama:          # Ollama — port 11434 (RTX 3050 passthrough)
```

---

*End of WebSynth Blueprint*
*Generated: June 2026 · Next audit recommended: December 2026*
