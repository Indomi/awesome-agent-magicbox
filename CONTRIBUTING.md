# Contributing to Awesome Agent Magicbox

Thank you for helping keep AI Agents away from brittle fallbacks!

## Quality Bar for Tool Entries

Unlike link-dump awesome lists, every entry in `registry/tools.json` directly steers an AI Agent's runtime architecture decisions. Before submitting a PR, verify that your entry satisfies all four criteria:

1. **Clear Positive Trigger (`when_to_use`)**: State the concrete workload threshold or requirement where this tool wins.
2. **Explicit Anti-Fallback (`avoid_fallback`)**: Name the exact low-quality shortcut an LLM typically takes without guidance (e.g., frame-by-frame Pillow drawing instead of Remotion, synchronous blocking HTTP handlers instead of Celery).
3. **Actionable Entrypoint (`invoke_hint`)**: Provide a verified, minimal CLI command or package installation line.
4. **Multi-Domain Tagging (`domains`)**: Tag all domains (`web-av`, `3d-game`, `agent-ops`) where an Agent might genuinely need the tool.

## Submitting a New Tool or Updating Guardrails

1. Edit **`registry/tools.json`** (never edit `skills/agent-magicbox/references/registry/` or the generated catalog blocks in `README.md` directly).
2. Run the projection builder to validate schema integrity and regenerate shards, README tables, and the web portal dataset:
   ```bash
   python3 scripts/build_views.py
   ```
3. Commit the updated `registry/tools.json` alongside the regenerated `skills/`, `docs/`, and `README*.md` files, then open a Pull Request.
