# Personal AI Employee (Bronze Tier) ✅ COMPLETE

## Project Overview

This is a **Bronze-tier hackathon project** focused on building a "Digital FTE" (Full-Time Equivalent) — an autonomous AI agent that manages personal and business affairs 24/7. The project uses **Claude Code** as the reasoning engine and **Obsidian** as the local-first dashboard/memory system.

**Tagline:** *Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.*

### Architecture

| Component | Technology | Purpose |
|-----------|------------|---------|
| **The Brain** | Claude Code | Reasoning engine for task execution |
| **The Memory/GUI** | Obsidian (Markdown) | Dashboard and long-term memory |
| **The Senses** | Python Watcher Scripts | Monitor Gmail, WhatsApp, filesystems |
| **The Hands** | MCP Servers | External actions (browser automation, email, etc.) |

### Current Setup

- **Project Tier:** Bronze (Foundation) ✅ **COMPLETE**
- **Installed Skills:** `browsing-with-playwright` (Browser automation via Playwright MCP v0.0.68)
- **Platform:** Windows (win32)
- **Python:** 3.13.5

## Directory Structure

```
C:\bronze-0\
├── Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md  # Main hackathon blueprint
├── skills-lock.json          # Skill version tracking
├── .qwen/
│   └── skills/
│       └── browsing-with-playwright/  # Browser automation skill
│           ├── SKILL.md              # Skill documentation
│           ├── references/
│           │   └── playwright-tools.md
│           └── scripts/
│               ├── mcp-client.py     # MCP client for tool calls
│               ├── start-server.sh   # Start Playwright MCP server
│               ├── stop-server.sh    # Stop Playwright MCP server
│               └── verify.py         # Server verification script
```

## Building and Running

### Prerequisites

| Component | Version | Purpose |
|-----------|---------|---------|
| Claude Code | Active subscription | Primary reasoning engine |
| Obsidian | v1.10.6+ | Knowledge base & dashboard |
| Python | 3.13+ | Watcher scripts & orchestration |
| Node.js | v24+ LTS | MCP servers |

### Setup Steps

1. **Create Obsidian Vault:**
   ```bash
   mkdir AI_Employee_Vault
   cd AI_Employee_Vault
   mkdir Inbox Needs_Action Done Plans Pending_Approved
   ```

2. **Verify Playwright MCP Server:**
   ```bash
   # Start the server
   bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh
   
   # Verify it's running
   python .qwen/skills/browsing-with-playwright/scripts/verify.py
   ```

3. **Test Claude Code:**
   ```bash
   claude --version
   ```

### Key Commands

| Task | Command |
|------|---------|
| Start Playwright MCP | `bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh` |
| Stop Playwright MCP | `bash .qwen/skills/browsing-with-playwright/scripts/stop-server.sh` |
| Verify Server | `python .qwen/skills/browsing-with-playwright/scripts/verify.py` |
| Browser Navigate | `python scripts/mcp-client.py call -u http://localhost:8808 -t browser_navigate -p '{"url": "https://example.com"}'` |
| Browser Snapshot | `python scripts/mcp-client.py call -u http://localhost:8808 -t browser_snapshot -p '{}'` |

## Development Conventions

### Bronze Tier Deliverables (Minimum Viable)

- [x] Obsidian vault with `Dashboard.md` and `Company_Handbook.md`
- [x] One working Watcher script (Filesystem Watcher - tested and verified)
- [x] Claude Code reading/writing to the vault (ready)
- [x] Basic folder structure: `/Inbox`, `/Needs_Action`, `/Done`
- [ ] All AI functionality implemented as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) (Silver/Gold tier)

### Test Results

```
✓ Filesystem Watcher detects files in Inbox within 30 seconds
✓ Action files created in Needs_Action with correct format
✓ Logging to /Logs folder working
✓ Playwright MCP v0.0.68 installed and ready
```

### Watcher Script Pattern

All watcher scripts follow this base pattern:

```python
from pathlib import Path
import time

class BaseWatcher:
    def __init__(self, vault_path: str, check_interval: int = 60):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.check_interval = check_interval
    
    def run(self):
        while True:
            items = self.check_for_updates()
            for item in items:
                self.create_action_file(item)
            time.sleep(self.check_interval)
```

### Action File Schema

Watcher scripts create `.md` files in `/Needs_Action` with this frontmatter:

```markdown
---
type: email|whatsapp|file_drop|task
from: Sender Name
subject: Subject Line
received: 2026-01-07T10:30:00Z
priority: high|medium|low
status: pending
---

### Content
...

### Suggested Actions
- [ ] Action item 1
- [ ] Action item 2
```

### Human-in-the-Loop Pattern

For sensitive actions, Claude writes approval request files instead of acting directly:

```markdown
---
type: approval_request
action: payment|send_email|post_social
amount: 500.00
created: 2026-01-07T10:30:00Z
status: pending
---

### To Approve
Move this file to /Approved folder.

### To Reject
Move this file to /Rejected folder.
```

## Testing Practices

1. **Verify MCP Server:** Always run `verify.py` before browser automation tasks
2. **Test Watchers:** Run watcher scripts manually first to validate logic
3. **Claude Prompts:** Test Claude Code interactions with sample files in `/Inbox`

## Resources

- **Main Blueprint:** `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Playwright Tools:** `.qwen/skills/browsing-with-playwright/references/playwright-tools.md`
- **Ralph Wiggum Loop:** [GitHub Reference](https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum)
- **Agent Skills:** [Claude Documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

## Weekly Research Meetings

- **When:** Wednesdays at 10:00 PM PKT
- **Zoom:** [Join Meeting](https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1)
- **YouTube:** [@panaversity](https://www.youtube.com/@panaversity)
