"""Test script to verify the Filesystem Watcher works correctly."""

from pathlib import Path
import sys

# Add scripts directory to path
scripts_dir = Path(__file__).parent
sys.path.insert(0, str(scripts_dir))

from filesystem_watcher import FilesystemWatcher

def main():
    vault_path = Path(r"C:\bronze-0\AI_Employee_Vault")
    
    print("=" * 60)
    print("Filesystem Watcher Test")
    print("=" * 60)
    print(f"Vault path: {vault_path}")
    print(f"Inbox path: {vault_path / 'Inbox'}")
    print(f"Needs_Action path: {vault_path / 'Needs_Action'}")
    print()
    
    # Check inbox contents
    inbox_files = list((vault_path / 'Inbox').iterdir())
    print(f"Files in Inbox: {len(inbox_files)}")
    for f in inbox_files:
        print(f"  - {f.name}")
    print()
    
    # Create watcher
    print("Creating FilesystemWatcher...")
    watcher = FilesystemWatcher(str(vault_path), check_interval=5)
    print()
    
    # Check for updates
    print("Checking for updates...")
    items = watcher.check_for_updates()
    print(f"Found {len(items)} new item(s)")
    for item in items:
        print(f"  - {item.name}")
    print()
    
    # Create action files
    print("Creating action files...")
    for item in items:
        result = watcher.create_action_file(item)
        if result:
            print(f"  Created: {result.name}")
        else:
            print(f"  Failed to create action file for: {item.name}")
    print()
    
    # Check Needs_Action folder
    na_files = list((vault_path / 'Needs_Action').iterdir())
    print(f"Files in Needs_Action: {len(na_files)}")
    for f in na_files:
        print(f"  - {f.name}")
    print()
    
    print("=" * 60)
    print("Test Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
