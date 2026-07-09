# Bale Group Message Logger Bot

A simple bot for the Bale messaging platform that logs all group messages to a file.

## Features

- ✅ Only processes messages from **groups** (ignores private chats and channels)
- ✅ Logs each message with:
  - Timestamp
  - User name
  - User ID
  - Consistent UUID for each user
  - Group name and ID
  - Message content

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the bot:
   ```bash
   python bale_group_logger_bot.py
   ```

## Output

Messages are logged to `group_messages.log` in the following format:

```
[2024-01-15 14:30:45] Group: My Group (ID: -1001234567890) | User: John Doe (ID: 123456789, UUID: 550e8400-e29b-41d4-a716-446655440000)
Message: Hello everyone!
--------------------------------------------------------------------------------
```

## Notes

- The bot token is already configured in the script
- Each user gets a consistent UUID based on their user ID (using UUID5)
- The log file is appended to, so previous messages are preserved
- Works with both basic groups and supergroups

## Documentation

- [Bale Docs](https://docs.bale.ai/)
- [Balethon GitHub](https://github.com/Balethon/Balethon)
