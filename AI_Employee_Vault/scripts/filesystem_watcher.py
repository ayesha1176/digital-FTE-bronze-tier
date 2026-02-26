"""
File System Watcher for AI Employee

This watcher monitors the Inbox folder for new files and creates
action files in Needs_Action for Claude Code to process.

This is the Bronze Tier watcher - simple, reliable, and doesn't
require any external API credentials.

Usage:
    python filesystem_watcher.py [vault_path]
    
Example:
    python filesystem_watcher.py ./AI_Employee_Vault
"""

import sys
import shutil
from pathlib import Path
from datetime import datetime
from typing import List

from base_watcher import BaseWatcher


class FilesystemWatcher(BaseWatcher):
    """
    Watches the Inbox folder for new files.
    
    When a file is detected in /Inbox, it:
    1. Copies the file to /Needs_Action
    2. Creates a metadata .md file with action items
    3. Logs the action
    """
    
    def __init__(self, vault_path: str, check_interval: int = 30):
        """
        Initialize the filesystem watcher.

        Args:
            vault_path: Path to the Obsidian vault root
            check_interval: Seconds between checks (default: 30)
        """
        super().__init__(vault_path, check_interval)
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.inbox.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self._processed_files: set = set()  # Track files that have action files
    
    def check_for_updates(self) -> List[Path]:
        """
        Check Inbox for new files.

        A file is considered new if it hasn't been seen before.
        We only create action files once per file.

        Returns:
            List of new file paths
        """
        new_files = []

        try:
            for file_path in self.inbox.iterdir():
                if file_path.is_file():
                    # Use file name as key
                    file_key = file_path.name
                    
                    # Only process if we haven't seen this file before
                    if file_key not in self._processed_files:
                        new_files.append(file_path)
                        self._processed_files.add(file_key)
                        self.logger.info(f"New file detected: {file_path.name}")

        except FileNotFoundError:
            self.logger.warning(f"Inbox folder not found: {self.inbox}")
            self.inbox.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            self.logger.error(f"Error checking inbox: {e}")

        return new_files
    
    def create_action_file(self, file_path: Path) -> Path:
        """
        Create an action file for a dropped file.
        
        The action file contains:
        - Frontmatter with metadata (type, size, timestamp, priority)
        - File information
        - Suggested action items
        
        Args:
            file_path: Path to the file that was dropped
            
        Returns:
            Path to the created action file
        """
        try:
            stat = file_path.stat()
            timestamp = datetime.now().isoformat()
            
            # Determine priority based on file type
            priority = self._determine_priority(file_path.name)
            
            # Create the action file content
            content = f"""---
type: file_drop
original_name: {self._sanitize_filename(file_path.name)}
size: {stat.st_size}
received: {timestamp}
priority: {priority}
status: pending
source: filesystem_watcher
---

# 📄 File Drop for Processing

**Original File:** `{file_path.name}`
**Size:** {self._format_size(stat.st_size)}
**Received:** {timestamp}
**Priority:** {priority.upper()}

---

## 📋 Suggested Actions

- [ ] Review file content
- [ ] Categorize and file appropriately
- [ ] Take any required action based on content
- [ ] Move original to appropriate archive folder
- [ ] Move this file to /Done when complete

---

## 📝 Processing Notes

Add your notes below:



---

## ✅ Completion Checklist

- [ ] File has been reviewed
- [ ] Required actions have been taken
- [ ] Original file has been archived
- [ ] Dashboard.md has been updated (if applicable)
- [ ] This action file moved to /Done

---

*Created by Filesystem Watcher v0.1 (Bronze Tier)*
"""
            
            # Generate action file name
            base_name = file_path.stem
            action_name = f"FILE_{self._sanitize_filename(base_name)}.md"
            action_path = self.needs_action / action_name
            
            # Write the action file
            action_path.write_text(content, encoding='utf-8')
            
            self.logger.info(f"Created action file: {action_path.name}")
            return action_path
            
        except Exception as e:
            self.logger.error(f"Error creating action file: {e}", exc_info=True)
            return None
    
    def _determine_priority(self, filename: str) -> str:
        """
        Determine priority based on filename keywords.
        
        Args:
            filename: Name of the file
            
        Returns:
            Priority level: 'high', 'medium', or 'low'
        """
        filename_lower = filename.lower()
        
        # High priority keywords
        high_priority = ['urgent', 'asap', 'invoice', 'payment', 'contract', 'legal']
        for keyword in high_priority:
            if keyword in filename_lower:
                return 'high'
        
        # Medium priority - business documents
        medium_priority = ['report', 'proposal', 'quote', 'estimate', 'project']
        for keyword in medium_priority:
            if keyword in filename_lower:
                return 'medium'
        
        return 'low'
    
    def _format_size(self, size_bytes: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"


def main():
    """Main entry point for the filesystem watcher."""
    # Get vault path from command line or use default
    if len(sys.argv) > 1:
        vault_path = sys.argv[1]
    else:
        # Default to sibling directory or current directory
        vault_path = "./AI_Employee_Vault"
    
    print(f"🔍 Filesystem Watcher v0.1 (Bronze Tier)")
    print(f"📁 Watching: {Path(vault_path).absolute() / 'Inbox'}")
    print(f"⏱️  Check interval: 30 seconds")
    print(f"\n💡 Drop files into the Inbox folder to trigger actions")
    print(f"🛑 Press Ctrl+C to stop\n")
    
    # Create and run the watcher
    watcher = FilesystemWatcher(vault_path, check_interval=30)
    watcher.run()


if __name__ == "__main__":
    main()
