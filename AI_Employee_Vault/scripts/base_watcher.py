"""
Base Watcher Module for AI Employee

This module provides the abstract base class for all watcher scripts.
Watchers monitor various inputs (Gmail, WhatsApp, filesystems) and create
actionable files in the Needs_Action folder for Claude Code to process.

Usage:
    Create a subclass implementing check_for_updates() and create_action_file()
"""

import time
import logging
from pathlib import Path
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Any, Optional
import hashlib


class BaseWatcher(ABC):
    """
    Abstract base class for all AI Employee watchers.
    
    Watchers run continuously, monitoring for new items and creating
    action files when something requires processing.
    """
    
    def __init__(
        self, 
        vault_path: str, 
        check_interval: int = 60,
        log_level: str = "INFO"
    ):
        """
        Initialize the watcher.
        
        Args:
            vault_path: Path to the Obsidian vault root
            check_interval: Seconds between checks (default: 60)
            log_level: Logging level (default: INFO)
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.check_interval = check_interval
        
        # Ensure directories exist
        self.vault_path.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self.logger = self._setup_logging(log_level)
        
        # Track processed items to avoid duplicates
        self.processed_ids: set = set()
        
        self.logger.info(f"{self.__class__.__name__} initialized")
        self.logger.info(f"Vault path: {self.vault_path}")
        self.logger.info(f"Check interval: {check_interval}s")
    
    def _setup_logging(self, log_level: str) -> logging.Logger:
        """Setup logging to file and console."""
        logger = logging.getLogger(self.__class__.__name__)
        logger.setLevel(getattr(logging, log_level.upper()))
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_format = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(console_format)
        
        # File handler (in vault logs)
        log_file = self.vault_path / 'Logs' / f'watcher_{self.__class__.__name__}.log'
        log_file.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(console_format)
        
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        
        return logger
    
    def _generate_id(self, content: str) -> str:
        """Generate a unique ID from content to track processed items."""
        return hashlib.md5(content.encode()).hexdigest()[:12]
    
    def _sanitize_filename(self, name: str) -> str:
        """Sanitize a string for use as a filename."""
        # Remove or replace invalid characters
        invalid_chars = '<>:"/\\|？*'
        for char in invalid_chars:
            name = name.replace(char, '_')
        # Limit length
        return name[:100]
    
    def _get_timestamp(self) -> str:
        """Get current ISO format timestamp."""
        return datetime.now().isoformat()
    
    @abstractmethod
    def check_for_updates(self) -> List[Any]:
        """
        Check for new items that need processing.
        
        Returns:
            List of new items (format depends on watcher type)
        """
        pass
    
    @abstractmethod
    def create_action_file(self, item: Any) -> Optional[Path]:
        """
        Create an action file in Needs_Action folder.
        
        Args:
            item: Item to create action file for
            
        Returns:
            Path to created file, or None if failed
        """
        pass
    
    def run(self):
        """
        Main run loop. Continuously checks for updates and creates action files.
        
        This method runs indefinitely until interrupted (Ctrl+C).
        """
        self.logger.info(f"Starting {self.__class__.__name__}")
        self.logger.info("Press Ctrl+C to stop")
        
        try:
            while True:
                try:
                    # Check for new items
                    items = self.check_for_updates()
                    
                    if items:
                        self.logger.info(f"Found {len(items)} new item(s)")
                    
                    # Create action files
                    for item in items:
                        filepath = self.create_action_file(item)
                        if filepath:
                            self.logger.info(f"Created action file: {filepath.name}")
                    
                except Exception as e:
                    self.logger.error(f"Error processing items: {e}", exc_info=True)
                
                # Wait before next check
                time.sleep(self.check_interval)
                
        except KeyboardInterrupt:
            self.logger.info(f"{self.__class__.__name__} stopped by user")
        except Exception as e:
            self.logger.error(f"Fatal error: {e}", exc_info=True)
            raise
    
    def run_once(self) -> int:
        """
        Run a single check cycle (useful for testing).
        
        Returns:
            Number of action files created
        """
        items = self.check_for_updates()
        count = 0
        
        for item in items:
            filepath = self.create_action_file(item)
            if filepath:
                count += 1
        
        return count


class FileDropWatcher(BaseWatcher):
    """
    Watcher that monitors a drop folder for new files.
    
    When files are added to the Inbox folder, this watcher
    copies them to Needs_Action with metadata.
    """
    
    def __init__(self, vault_path: str, check_interval: int = 30):
        super().__init__(vault_path, check_interval)
        self.inbox = self.vault_path / 'Inbox'
        self.inbox.mkdir(parents=True, exist_ok=True)
        self._processed_files: set = set()
    
    def check_for_updates(self) -> List[Path]:
        """Check Inbox for new files."""
        new_files = []
        
        try:
            for file_path in self.inbox.iterdir():
                if file_path.is_file():
                    file_hash = self._generate_id(
                        f"{file_path.name}:{file_path.stat().st_mtime}"
                    )
                    
                    if file_hash not in self._processed_files:
                        new_files.append(file_path)
                        self._processed_files.add(file_hash)
                        
        except Exception as e:
            self.logger.error(f"Error checking inbox: {e}")
        
        return new_files
    
    def create_action_file(self, file_path: Path) -> Path:
        """Create action file for dropped file."""
        try:
            stat = file_path.stat()
            timestamp = self._get_timestamp()
            
            # Create metadata file
            content = f"""---
type: file_drop
original_name: {self._sanitize_filename(file_path.name)}
size: {stat.st_size}
received: {timestamp}
priority: medium
status: pending
---

# File Drop for Processing

**Original File:** `{file_path.name}`
**Size:** {stat.st_size} bytes
**Received:** {timestamp}

## Suggested Actions

- [ ] Review file content
- [ ] Categorize and file appropriately
- [ ] Take any required action
- [ ] Move to /Done when complete

## Notes

Add your notes below:

---

"""
            
            # Create action file
            action_name = f"FILE_{self._sanitize_filename(file_path.name)}.md"
            action_path = self.needs_action / action_name
            action_path.write_text(content)
            
            self.logger.info(f"Created action file for: {file_path.name}")
            return action_path
            
        except Exception as e:
            self.logger.error(f"Error creating action file: {e}")
            return None


if __name__ == "__main__":
    import sys
    
    # Default vault path
    vault_path = sys.argv[1] if len(sys.argv) > 1 else "./AI_Employee_Vault"
    
    # Run the file drop watcher
    watcher = FileDropWatcher(vault_path)
    watcher.run()
