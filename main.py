import os
import argparse
import asyncio
import discord
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    print("Error: DISCORD_TOKEN is missing in .env file.")
    exit(1)


parser = argparse.ArgumentParser(description="Add or remove roles based on reaction/poll.")
parser.add_argument("--server", type=int, required=True, help="Discord Server ID")
parser.add_argument("--message", type=int, required=True, help="Discord Message ID")
parser.add_argument("--role", type=int, required=True, help="Discord Role ID")
parser.add_argument("--action", choices=["ADD", "REMOVE"], required=True, help="Action: ADD or REMOVE")

args = parser.parse_args()


intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.reactions = True
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}!")
    
    try:
        guild = client.get_guild(args.server) or await client.fetch_guild(args.server)
        if not guild:
            print(f"Error: Guild/Server with ID {args.server} not found.")
            await client.close()
            return

        role = guild.get_role(args.role)
        if not role:
            print(f"Error: Role with ID {args.role} not found in server.")
            await client.close()
            return

        target_message = None
        for channel in guild.text_channels:
            try:
                target_message = await channel.fetch_message(args.message)
                if target_message:
                    break
            except Exception:
                continue

        if not target_message:
            print(f"Error: Message with ID {args.message} not found.")
            await client.close()
            return

        users_to_process = set()
        for reaction in target_message.reactions:
            async for user in reaction.users():
                if not user.bot:
                    users_to_process.add(user)

        print(f"Found {len(users_to_process)} unique user(s) with reactions.")

        for user in users_to_process:
            member = guild.get_member(user.id) or await guild.fetch_member(user.id)
            if not member:
                continue

            if args.action == "ADD":
                if role in member.roles:
                    print(f"SKIPPED: {member.name} already has the role '{role.name}'.")
                else:
                    await member.add_roles(role)
                    print(f"ADDED: Role '{role.name}' added to {member.name}.")

            elif args.action == "REMOVE":
                if role not in member.roles:
                    print(f"SKIPPED: {member.name} does not have the role '{role.name}'.")
                else:
                    await member.remove_roles(role)
                    print(f"REMOVED: Role '{role.name}' removed from {member.name}.")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        print("Task finished. Shutting down script...")
        await client.close()

client.run(TOKEN)