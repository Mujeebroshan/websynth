# WebSynth Architecture

WebSynth is designed as a distributed, microservice-based architecture to enable scalable AI code generation.

## Components
1. **Gateway (FastAPI)**: The central orchestrator routing requests and managing the PostgreSQL database and Redis queues.
2. **Crawler (Playwright/FastAPI)**: A stealth browser service that converts target URLs into structured DOM trees, screenshots, and visual snapshots.
3. **Analyzer (FastAPI + Vision Models)**: Ingests the crawler snapshot and runs multi-modal vision LLMs to detect components, interactions, and design tokens.
4. **Generator (FastAPI + LLMs)**: Consumes the analysis graph and iteratively builds React/Next.js/HTML components.
5. **Preview Sandbox (FastAPI + Node.js)**: A secure dynamic container that runs the generated code via Vite or Next.js Turbopack for real-time visualization.
6. **Dashboard (Next.js 16)**: The user-facing application built with React 19, Tailwind CSS, and Zustand.

## Inter-Service Communication
The services communicate synchronously via REST APIs, but asynchronous generation jobs are queued via Celery/Redis. The Gateway streams live progress back to the Next.js frontend via WebSockets.
