"""
Orchestrator for AI Employee

This is the master process that:
1. Manages watcher scripts (start/stop/monitor)
2. Triggers Claude Code to process Needs_Action folder
3. Handles the Ralph Wiggum loop for persistent tasks
4. Maintains the Dashboard.md

Usage:
    python orchestrator.py [vault_path]
    
Example:
    python orchestrator.py ./AI_Employee_Vault
"""

import sys
import subprocess
import time
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import threading


class Orchestrator:
    """
    Main orchestrator for the AI Employee system.
    
    Coordinates between watchers, Claude Code, and the vault.
    """
    
    def __init__(self, vault_path: str):
        """
        Initialize the orchestrator.
        
        Args:
            vault_path: Path to the Obsidian vault root
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.logs = self.vault_path / 'Logs'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        # Ensure directories exist
        for directory in [self.vault_path, self.needs_action, self.done, self.logs]:
            directory.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self.logger = self._setup_logging()
        
        # Watcher processes
        self.watcher_processes: Dict[str, subprocess.Popen] = {}
        
        self.logger.info(f"Orchestrator initialized for vault: {self.vault_path}")
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging configuration."""
        logger = logging.getLogger("Orchestrator")
        logger.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_format = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_format)
        
        # File handler
        log_file = self.logs / f'orchestrator_{datetime.now().strftime("%Y-%m-%d")}.log'
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(console_format)
        
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        
        return logger
    
    def start_watcher(self, watcher_name: str, script: str) -> bool:
        """
        Start a watcher process.
        
        Args:
            watcher_name: Name identifier for the watcher
            script: Script filename to run
            
        Returns:
            True if started successfully
        """
        try:
            script_path = self.vault_path / 'scripts' / script
            
            if not script_path.exists():
                self.logger.error(f"Watcher script not found: {script_path}")
                return False
            
            # Start the watcher
            process = subprocess.Popen(
                [sys.executable, str(script_path), str(self.vault_path)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=str(self.vault_path / 'scripts')
            )
            
            self.watcher_processes[watcher_name] = process
            self.logger.info(f"Started watcher: {watcher_name} (PID: {process.pid})")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to start watcher {watcher_name}: {e}")
            return False
    
    def stop_watcher(self, watcher_name: str) -> bool:
        """
        Stop a watcher process.
        
        Args:
            watcher_name: Name identifier for the watcher
            
        Returns:
            True if stopped successfully
        """
        if watcher_name not in self.watcher_processes:
            self.logger.warning(f"Watcher not found: {watcher_name}")
            return False
        
        try:
            process = self.watcher_processes[watcher_name]
            process.terminate()
            process.wait(timeout=5)
            
            del self.watcher_processes[watcher_name]
            self.logger.info(f"Stopped watcher: {watcher_name}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to stop watcher {watcher_name}: {e}")
            return False
    
    def stop_all_watchers(self):
        """Stop all running watcher processes."""
        for watcher_name in list(self.watcher_processes.keys()):
            self.stop_watcher(watcher_name)
    
    def check_needs_action(self) -> List[Path]:
        """
        Check for files in Needs_Action folder.
        
        Returns:
            List of files needing action
        """
        try:
            return [f for f in self.needs_action.iterdir() if f.is_file() and f.suffix == '.md']
        except Exception as e:
            self.logger.error(f"Error checking Needs_Action: {e}")
            return []
    
    def trigger_claude(self, prompt: str) -> bool:
        """
        Trigger Claude Code to process items.
        
        In a real implementation, this would call Claude Code API
        or spawn a Claude Code process.
        
        Args:
            prompt: Instructions for Claude Code
            
        Returns:
            True if triggered successfully
        """
        self.logger.info(f"Would trigger Claude with prompt: {prompt[:100]}...")
        
        # For Bronze tier, we just log what would happen
        # In Silver/Gold tier, this would actually call Claude Code
        
        return True
    
    def update_dashboard(self):
        """
        Update the Dashboard.md with current status.
        
        This is a simplified version - full implementation would
        parse actual files and update statistics.
        """
        try:
            needs_action_count = len(self.check_needs_action())
            timestamp = datetime.now().isoformat()
            
            if self.dashboard.exists():
                content = self.dashboard.read_text(encoding='utf-8')
                
                # Update the last_updated field
                import re
                content = re.sub(
                    r'last_updated: .*',
                    f'last_updated: {timestamp}',
                    content
                )
                
                # Update pending actions count
                content = re.sub(
                    r'\*\*Pending Actions\*\* \| \d+',
                    f'**Pending Actions** | {needs_action_count}',
                    content
                )
                
                self.dashboard.write_text(content, encoding='utf-8')
                self.logger.info(f"Dashboard updated: {needs_action_count} pending actions")
            
        except Exception as e:
            self.logger.error(f"Error updating dashboard: {e}")
    
    def run_cycle(self):
        """
        Run one complete orchestration cycle.
        
        1. Check for new items in Needs_Action
        2. Trigger Claude if items exist
        3. Update dashboard
        """
        self.logger.debug("Running orchestration cycle")
        
        # Check for items needing action
        items = self.check_needs_action()
        
        if items:
            self.logger.info(f"Found {len(items)} item(s) in Needs_Action")
            
            # Trigger Claude to process
            prompt = f"Process {len(items)} file(s) in /Needs_Action folder. " \
                     f"Review Company_Handbook.md for rules. " \
                     f"Create plans in /Plans, move completed items to /Done."
            
            self.trigger_claude(prompt)
        
        # Update dashboard
        self.update_dashboard()
    
    def run(self, cycle_interval: int = 60):
        """
        Run the orchestrator main loop.
        
        Args:
            cycle_interval: Seconds between orchestration cycles
        """
        self.logger.info("Starting Orchestrator")
        self.logger.info(f"Cycle interval: {cycle_interval}s")
        
        try:
            while True:
                self.run_cycle()
                time.sleep(cycle_interval)
                
        except KeyboardInterrupt:
            self.logger.info("Orchestrator stopped by user")
            self.stop_all_watchers()
        except Exception as e:
            self.logger.error(f"Orchestrator error: {e}", exc_info=True)
            self.stop_all_watchers()
            raise


def main():
    """Main entry point."""
    # Get vault path from command line or use default
    if len(sys.argv) > 1:
        vault_path = sys.argv[1]
    else:
        vault_path = "./AI_Employee_Vault"
    
    print(f"🤖 AI Employee Orchestrator v0.1 (Bronze Tier)")
    print(f"📁 Vault: {Path(vault_path).absolute()}")
    print(f"\n💡 This orchestrator monitors the Needs_Action folder")
    print(f"💡 When files appear, it triggers Claude Code to process them")
    print(f"🛑 Press Ctrl+C to stop\n")
    
    orchestrator = Orchestrator(vault_path)
    orchestrator.run(cycle_interval=60)


if __name__ == "__main__":
    main()
