# API Reference

## Gateway APIs (Base: `/api/v1`)

### `POST /crawl`
Trigger the stealth crawler on a target URL or uploaded screenshot image.
- **Payload**: `FormData` containing `url` or `file`.
- **Response**: `{ "job_id": "...", "status": "queued" }`

### `POST /generate/{project_id}`
Triggers the LangGraph pipeline to generate code.
- **Payload**: `{ "model": "gemini-1.5-pro", "framework": "nextjs" }`

### `GET /projects/{project_id}/export/zip`
Downloads the finalized AI-generated code as a fully configured `.zip` file.

## WebSockets

### `ws://gateway/ws/jobs/{job_id}`
Streams real-time generation progress, LangGraph node transitions, and AST compilation updates.
