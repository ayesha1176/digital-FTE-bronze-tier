# AI Employee v0.1 - Bronze Tier

> **Tagline:** Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.

A Personal AI Employee built with **Claude Code** and **Obsidian** that autonomously manages your personal and business affairs 24/7.

---

## 📋 Quick Start

### 1. Open Vault in Obsidian

```bash
# Open Obsidian and select this folder as your vault
C:\bronze-0\AI_Employee_Vault
```

### 2. Start the Filesystem Watcher

```bash
cd C:\bronze-0\AI_Employee_Vault\scripts
python filesystem_watcher.py "C:\bronze-0\AI_Employee_Vault"
```

### 3. Test It Works

1. Drop any file into the `/Inbox` folder
2. Within 30 seconds, an action file appears in `/Needs_Action`
3. Claude Code processes the action file
4. Move completed items to `/Done`

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    AI EMPLOYEE (Bronze Tier)                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  EXTERNAL SOURCES                                           │
│  ┌─────────────┐                                            │
│  │   Files     │                                            │
│  └──────┬──────┘                                            │
│         ▼                                                   │
│  PERCEPTION LAYER (Watchers)                                │
│  ┌──────────────────┐                                       │
│  │ FilesystemWatcher│                                       │
│  └────────┬─────────┘                                       │
│           ▼                                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              OBSIDIAN VAULT                         │   │
│  │  /Inbox  /Needs_Action  /Done  /Plans  /Logs       │   │
│  │  Dashboard.md  Company_Handbook.md  Business_Goals │   │
│  └─────────────────────┬───────────────────────────────┘   │
│                        ▼                                    │
│  REASONING LAYER                                            │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              CLAUDE CODE                            │   │
│  │   Read → Think → Plan → Write → Request Approval   │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 Vault Structure

```
AI_Employee_Vault/
├── Dashboard.md              # Real-time status dashboard
├── Company_Handbook.md       # Rules of engagement
├── Business_Goals.md         # Quarterly objectives
├── Inbox/                    # Raw incoming files
├── Needs_Action/             # Items requiring processing
├── Plans/                    # AI-generated action plans
├── Pending_Approval/         # Awaiting human decision
├── Approved/                 # Approved for execution
├── Rejected/                 # Declined actions
├── Done/                     # Completed items
├── Logs/                     # Audit logs
├── Briefings/                # CEO briefings
├── Accounting/               # Financial records
├── Invoices/                 # Generated invoices
└── scripts/                  # Watcher scripts
    ├── base_watcher.py       # Base class for all watchers
    ├── filesystem_watcher.py # File drop watcher (Bronze)
    ├── orchestrator.py       # Master process
    └── test_watcher.py       # Test script
```

---

## 🔧 Setup

### Prerequisites

| Component | Version | Purpose |
|-----------|---------|---------|
| [Python](https://python.org) | 3.13+ | Watcher scripts |
| [Obsidian](https://obsidian.md) | v1.10.6+ | Dashboard/Knowledge base |
| [Claude Code](https://claude.com/claude-code) | Latest | Reasoning engine |

### Installation

1. **Clone or download this repository**

2. **Open in Obsidian:**
   - Launch Obsidian
   - Click "Open folder as vault"
   - Select `AI_Employee_Vault` folder

3. **Verify Python:**
   ```bash
   python --version  # Should be 3.13+
   ```

4. **Test the watcher:**
   ```bash
   cd scripts
   python test_watcher.py
   ```

---

## 🚀 Usage

### Starting the Watcher

```bash
cd scripts
python filesystem_watcher.py "C:\bronze-0\AI_Employee_Vault"
```

The watcher will:
- Monitor `/Inbox` for new files
- Create action files in `/Needs_Action`
- Log all activity to `/Logs`

### Processing Files

1. **Drop a file** into `/Inbox` (e.g., invoice.pdf, client_request.txt)

2. **Watcher detects** the file within 30 seconds

3. **Action file created** in `/Needs_Action`:
   ```markdown
   ---
   type: file_drop
   original_name: invoice.pdf
   priority: high
   ---
   
   ## Suggested Actions
   - [ ] Review file content
   - [ ] Take required action
   ```

4. **Claude Code processes** the action file:
   ```bash
   claude "Process all files in /Needs_Action"
   ```

5. **Move to Done** when complete

### Stopping the Watcher

Press `Ctrl+C` in the terminal.

---

## 📊 Key Files

### Dashboard.md

Real-time summary of:
- Pending actions count
- Financial summary
- Active projects
- Recent activity

### Company_Handbook.md

Rules that guide AI decisions:
- Communication rules (email, WhatsApp)
- Financial thresholds (payment approvals)
- Task prioritization
- Security rules

### Business_Goals.md

Quarterly objectives:
- Revenue targets
- Key metrics
- Active projects
- Growth goals

---

## 🔍 Watcher Behavior

### Priority Detection

The watcher assigns priority based on filename:

| Priority | Keywords |
|----------|----------|
| **High** | `urgent`, `asap`, `invoice`, `payment`, `contract`, `legal` |
| **Medium** | `report`, `proposal`, `quote`, `estimate`, `project` |
| **Low** | Everything else |

### Action File Format

```markdown
---
type: file_drop
original_name: document.pdf
size: 1024
received: 2026-02-25T01:30:00
priority: high
status: pending
---

# 📄 File Drop for Processing

## Suggested Actions
- [ ] Review file content
- [ ] Take required action
- [ ] Move to /Done when complete
```

---

## 🧪 Testing

Run the test script:

```bash
cd scripts
python test_watcher.py
```

Expected output:
```
============================================================
Filesystem Watcher Test
============================================================
...
Found 1 new item(s)
  - TEST_FILE.md
...
Created: FILE_TEST_FILE.md
...
Test Complete!
============================================================
```

---

## 📝 Bronze Tier Deliverables

This implementation completes all Bronze Tier requirements:

- [x] **Obsidian vault** with `Dashboard.md` and `Company_Handbook.md`
- [x] **One working Watcher script** (Filesystem Watcher)
- [x] **Claude Code integration** (ready to read/write vault)
- [x] **Basic folder structure** (`/Inbox`, `/Needs_Action`, `/Done`)
- [ ] **Agent Skills** (implement using Claude Code platform)

---

## 🔮 Next Steps (Silver Tier)

To upgrade to Silver Tier:

1. **Add Gmail Watcher** - Monitor Gmail for important emails
2. **Add WhatsApp Watcher** - Use Playwright for WhatsApp Web
3. **Create MCP Server** - For sending emails automatically
4. **Implement Claude Plans** - Auto-generate `Plan.md` files
5. **Add Human-in-the-Loop** - Approval workflow for sensitive actions
6. **Setup Scheduling** - Cron/Task Scheduler for daily briefings

---

## 🐛 Troubleshooting

### Watcher doesn't detect files

1. Check the watcher is running: Look for log output
2. Verify file is in correct folder: `C:\bronze-0\AI_Employee_Vault\Inbox`
3. Check file isn't hidden or system file

### Action file not created

1. Check `/Logs` folder for error messages
2. Verify write permissions on `/Needs_Action`
3. Run `python test_watcher.py` to diagnose

### Python errors

```bash
# Verify Python version
python --version  # Should be 3.13+

# Check script syntax
python -m py_compile filesystem_watcher.py
```

---

## 📚 Resources

- **Main Hackathon Doc:** `../Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Claude Code Docs:** https://claude.com/claude-code
- **Obsidian Help:** https://help.obsidian.md
- **Agent Skills:** https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

---

## 📄 License

This is a hackathon project for educational purposes.

---

*AI Employee v0.1 (Bronze Tier) - Built for Personal AI Employee Hackathon 0*
