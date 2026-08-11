# Discord Reaction Role Utility

A simple Python script to add or remove a specific Discord role from users who reacted to a message.

## Setup Instructions

1. **Clone/Download** this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
  ## Create a .env file
   DISCORD_TOKEN=your_bot_token_here
 ##  To ADD a role to users who reacted to a specific message
 python main.py --server YOUR_SERVER_ID --message YOUR_MESSAGE_ID --role YOUR_ROLE_ID --action ADD
## To REMOVE a role from users who reacted to a specific message

 python main.py --server YOUR_SERVER_ID --message YOUR_MESSAGE_ID --role YOUR_ROLE_ID --action REMOVE
