# How tools load these files (verified 2026-12-18)

Check a tool's current docs when behaviour surprises you. These details change between releases.

## AGENTS.md convention (agents.md)
- Plain Markdown with no required fields. It's a "README for agents", stewarded by the Agentic AI Foundation under the Linux Foundation.
- Many tools support it, including Codex, Cursor, Gemini CLI, Jules, Aider, opencode, Zed, Warp, VS Code, Devin, Junie, Amp, Windsurf and GitHub Copilot's coding agent.
- In monorepos, put an AGENTS.md in each package. The nearest file to the edited code wins. An explicit user prompt overrides every file.

## Claude Code
- **Instruction files:**
  - user: `~/.claude/CLAUDE.md`
  - project: `./CLAUDE.md` or `./.claude/CLAUDE.md`
  - local, private: `./CLAUDE.local.md` (gitignore it)
- **Load order:** files from the launch directory and every parent load at launch, from the highest directory down. They're concatenated, not overridden. Subdirectory files load on demand when Claude touches files there.
- **Imports:** `@path/to/file`. Relative paths resolve from the importing file. Imports nest up to **4 hops**. An import inside backticks or a code block is not expanded. Imports from outside the project need a one-time approval, except in user-scope files.
- **Size:** aim for under 200 lines per CLAUDE.md. Imports don't reduce context cost.
- **AGENTS.md:** Claude Code (v2.1.277+) can read AGENTS.md natively, but by default only when no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` exists in the working directory or above. Setting `instructionFiles: claude-md-and-agents-md` reads both. A `CLAUDE.md` that imports `@AGENTS.md` works in every version and mode, and an imported AGENTS.md is not loaded twice.
- **Auto memory** is separate. Claude writes it itself, per repository, shared across worktrees, and it loads the first 200 lines or 25 KB of *its own* MEMORY.md. It is not the repo's MEMORY.md.
- **Rules:** `.claude/rules/*.md` support path scoping and symlinks. `~/.claude/rules/` applies to every project.
- **Worktrees:** a gitignored `CLAUDE.local.md` exists only in the worktree where you created it. For personal notes shared across worktrees, import a file from your home folder instead.

## Codex
- **Global:** `AGENTS.override.md`, else `AGENTS.md`, in `~/.codex` (or `CODEX_HOME`). The first non-empty file wins.
- **Project:** Codex walks from the project root (the git root) down to the working directory. In each directory it takes at most one of `AGENTS.override.md`, `AGENTS.md`, or a name from `project_doc_fallback_filenames`. Files are concatenated root to leaf, and later files override earlier ones.
- **Limit:** `project_doc_max_bytes` defaults to **32 KiB** combined. Past that, later files are cut off.

## Practical consequences
1. Use `CLAUDE.md` = `@AGENTS.md` in every repo, plus AGENTS.md as the real content: one source, every tool.
2. Keep AGENTS.md lean (under 150 lines) and move depth into linked docs. That keeps you under Codex's 32 KiB and Claude's 200-line guidance.
3. No tool auto-loads the repo's `MEMORY.md`. AGENTS.md must say "Read MEMORY.md first". You can add `@MEMORY.md` to AGENTS.md for Claude, but it costs context every session and Codex won't expand it.
4. Instructions are context, not enforcement. To *block* an action, use the tool's hooks or permissions (for example, a Claude Code PreToolUse hook).
