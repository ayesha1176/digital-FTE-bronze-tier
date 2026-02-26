"""Final verification script for Bronze Tier deliverables."""

import os
from pathlib import Path

VAULT = Path(r"C:\bronze-0\AI_Employee_Vault")

print("=" * 60)
print("  BRONZE TIER DELIVERABLES - FINAL VERIFICATION")
print("=" * 60)
print()

# Check required files
print("1. CORE FILES:")
files = ['Dashboard.md', 'Company_Handbook.md', 'Business_Goals.md', 'README.md']
for f in files:
    path = VAULT / f
    status = "OK" if path.exists() else "MISSING"
    print(f"   [{status}] {f}")

print()
print("2. FOLDER STRUCTURE:")
folders = ['Inbox', 'Needs_Action', 'Done', 'Plans', 'Pending_Approval',
           'Approved', 'Rejected', 'Logs', 'Briefings', 'Accounting', 'Invoices']
for f in folders:
    path = VAULT / f
    status = "OK" if path.exists() else "MISSING"
    print(f"   [{status}] /{f}")

print()
print("3. WATCHER SCRIPTS:")
scripts = ['base_watcher.py', 'filesystem_watcher.py', 'orchestrator.py',
           'test_watcher.py', 'CLAUDE_PROMPTS.md']
for s in scripts:
    path = VAULT / 'scripts' / s
    status = "OK" if path.exists() else "MISSING"
    print(f"   [{status}] scripts/{s}")

print()
print("4. TEMPLATES:")
templates = [
    'Pending_Approval/TEMPLATE_Approval_Request.md',
    'Logs/2026-02-25.md',
    'scripts/requirements.txt'
]
for t in templates:
    path = VAULT / t
    status = "OK" if path.exists() else "MISSING"
    print(f"   [{status}] {t}")

print()
print("5. PYTHON SYNTAX CHECK:")
import py_compile
import sys

script_files = ['base_watcher.py', 'filesystem_watcher.py', 'orchestrator.py']
for s in script_files:
    path = VAULT / 'scripts' / s
    try:
        py_compile.compile(str(path), doraise=True)
        print(f"   [OK] scripts/{s} - syntax valid")
    except py_compile.PyCompileError as e:
        print(f"   [ERROR] scripts/{s} - {e}")

print()
print("=" * 60)
print("  VERIFICATION COMPLETE")
print("=" * 60)

# Summary
all_good = True
for f in files:
    path = VAULT / f
    if not path.exists():
        all_good = False

for s in ['base_watcher.py', 'filesystem_watcher.py', 'orchestrator.py', 'test_watcher.py']:
    path = VAULT / 'scripts' / s
    if not path.exists():
        all_good = False

for f in folders:
    if not (VAULT / f).exists():
        all_good = False

print()
if all_good:
    print("  ALL BRONZE TIER DELIVERABLES COMPLETE!")
else:
    print("  SOME DELIVERABLES ARE MISSING")
