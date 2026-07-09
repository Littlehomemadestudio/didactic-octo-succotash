#!/usr/bin/env python3
"""
Simple Bale Bot that logs group messages to a file.
Only processes messages from groups (not private chats or channels).
"""

from balethon import Client
from balethon.types import UpdateType
import uuid
from datetime import datetime

# Your bot token
TOKEN = "1412654976:S35lo8YMWFTlhL_iONpqb50N0jQUQXz-pP0"

# Log file path
LOG_FILE = "group_messages.log"

def format_log_entry(message):
    """Format a message entry with timestamp, user name, and UUID."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Get sender info
    if message.from_user:
        user_name = message.from_user.first_name
        if message.from_user.last_name:
            user_name += f" {message.from_user.last_name}"
        user_id = message.from_user.id
    else:
        user_name = "Unknown"
        user_id = 0
    
    # Generate a consistent UUID based on user_id
    user_uuid = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"user_{user_id}"))
    
    # Get message text
    text = message.text or "[No text - possibly media or other content]"
    
    # Get chat info
    chat_title = message.chat.title if message.chat.title else "Unnamed Group"
    chat_id = message.chat.id
    
    return f"[{timestamp}] Group: {chat_title} (ID: {chat_id}) | User: {user_name} (ID: {user_id}, UUID: {user_uuid})\nMessage: {text}\n{'-'*80}\n"

async def main():
    # Create the client
    client = Client(TOKEN)
    
    @client.on_message()
    async def handle_message(client, message):
        # Check if the message is from a group (supergroup or basic group)
        # In Bale/Telegram, groups have negative chat IDs
        if message.chat.id < 0:
            # This is a group message
            log_entry = format_log_entry(message)
            
            # Write to log file
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(log_entry)
            
            print(f"Logged message from {message.chat.title}")
    
    print("Bot started! Listening for group messages...")
    print(f"Messages will be logged to: {LOG_FILE}")
    
    # Start the client
    await client.start()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
