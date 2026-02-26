# Test Document for AI Employee

This is a test file to verify the Filesystem Watcher is working correctly.

## Purpose

Drop this file into the `/Inbox` folder to test if the watcher:
1. Detects the new file
2. Creates an action file in `/Needs_Action`
3. Logs the action appropriately

## Expected Behavior

When this file is placed in `/Inbox`:

1. **Filesystem Watcher** should detect it within 30 seconds
2. **Action File** should be created: `FILE_Test_Document.md` in `/Needs_Action`
3. **Log Entry** should appear in `/Logs/watcher_FilesystemWatcher.log`

## Testing Steps

1. Start the watcher:
   ```bash
   cd AI_Employee_Vault/scripts
   python filesystem_watcher.py ..
   ```

2. Copy this file to `/Inbox`

3. Wait up to 30 seconds

4. Check `/Needs_Action` for the created action file

5. Verify the action file contains:
   - Correct frontmatter (type, size, timestamp)
   - File information
   - Suggested action items

6. Press Ctrl+C to stop the watcher

## Cleanup

After testing:
- Delete the action file from `/Needs_Action`
- Delete this file from `/Inbox`
- Check logs for any errors

---

*This is a test file - safe to delete after testing*
