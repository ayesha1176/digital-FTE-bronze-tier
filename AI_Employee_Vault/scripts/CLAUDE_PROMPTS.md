---
version: 0.1
created: 2026-02-25
---

# 🤖 Claude Code Prompt Guide

> **Purpose:** Ready-to-use prompts for processing vault items with Claude Code.

---

## Quick Start Prompts

### Process All Pending Items

```bash
claude "Check the /Needs_Action folder in my Obsidian vault. For each file:
1. Read the content and frontmatter
2. Review Company_Handbook.md for rules
3. Create a plan in /Plans if multi-step action needed
4. Execute simple actions directly
5. Create approval requests in /Pending_Approval for actions requiring my input
6. Move completed items to /Done
7. Update Dashboard.md with results"
```

### Generate Weekly Briefing

```bash
claude "Review this week's activity in my AI Employee vault:
1. Check /Done folder for completed tasks
2. Review /Logs for this week
3. Check /Accounting for transactions
4. Read Business_Goals.md for targets
5. Generate a CEO Briefing in /Briefings with:
   - Revenue summary
   - Completed tasks
   - Bottlenecks identified
   - Proactive suggestions
Name the file: YYYY-MM-DD_Weekly_Briefing.md"
```

### Process Email/File Drop

```bash
claude "Process the file drop action in /Needs_Action:
1. Read the action file and original content
2. Determine priority from frontmatter
3. Review Company_Handbook.md for handling rules
4. Draft a response or action plan
5. If action requires approval, create file in /Pending_Approval
6. Otherwise, execute and move to /Done
7. Log the action in /Logs/TODAY.md"
```

---

## Specialized Prompts

### Invoice Processing

```bash
claude "Process invoice request in /Needs_Action:
1. Identify client and amount from the request
2. Check /Accounting/Rates.md for standard rates
3. Generate invoice PDF in /Invoices
4. Create approval request in /Pending_Approval
5. Once approved, send via email MCP
6. Log transaction and move to /Done"
```

### Client Communication

```bash
claude "Handle client communication from /Needs_Action:
1. Read the message and identify intent
2. Check Company_Handbook.md for tone guidelines
3. Draft a professional response
4. If response is routine, prepare for send
5. If sensitive, create approval request
6. Reference previous communications if available"
```

### Financial Review

```bash
claude "Review today's financial activity:
1. Check /Accounting for new transactions
2. Categorize each transaction per Company_Handbook.md
3. Flag any transactions over $200 for review
4. Identify any subscription payments
5. Update Dashboard.md financial summary
6. Create brief summary of cash flow"
```

---

## Planning Prompts

### Create Action Plan

```bash
claude "Create a detailed plan for the items in /Needs_Action:
1. List all pending items
2. Group by type (email, file, payment, etc.)
3. Identify dependencies between items
4. Estimate effort for each
5. Create Plan.md in /Plans with checkboxes
6. Execute item 1 now"
```

### Daily Review

```bash
claude "Perform end-of-day review:
1. Count items in /Needs_Action
2. Count items in /Done today
3. Review any items in /Pending_Approval
4. Check for any errors in /Logs
5. Update Dashboard.md
6. Summarize today's activity"
```

---

## Troubleshooting Prompts

### Debug Watcher Issue

```bash
claude "Help debug the filesystem watcher:
1. Check /Logs/watcher_FilesystemWatcher.log for errors
2. Verify /Inbox folder exists and has correct permissions
3. Check if action files are being created in /Needs_Action
4. Review the base_watcher.py code for issues
5. Suggest fixes for any problems found"
```

### Audit Trail Review

```bash
claude "Audit the AI Employee activity:
1. Review all files in /Done from this week
2. Check /Logs for any errors or warnings
3. Verify all actions have proper documentation
4. Identify any actions that should have required approval
5. Report any policy violations from Company_Handbook.md"
```

---

## Best Practices

### Before Running Claude

1. **Ensure watcher is running** - Check for recent log entries
2. **Review pending items** - Know what's in /Needs_Action
3. **Set context** - Mention which files to focus on

### After Running Claude

1. **Review changes** - Check what was modified
2. **Approve pending items** - Move files from /Pending_Approval
3. **Update Dashboard** - Ensure stats are current
4. **Check logs** - Verify actions were recorded

---

## Custom Prompts Template

```bash
claude "[TASK DESCRIPTION]

Context:
- Vault location: C:\bronze-0\AI_Employee_Vault
- Relevant files: [LIST FILES]
- Rules to follow: Company_Handbook.md section [X]

Steps:
1. [STEP 1]
2. [STEP 2]
3. [STEP 3]

Output:
- [WHAT TO CREATE/MODIFY]
- [WHERE TO STORE RESULTS]

Constraints:
- [ANY LIMITATIONS]
- [APPROVAL THRESHOLDS]
"
```

---

*AI Employee v0.1 (Bronze Tier) - Claude Code Prompt Guide*
