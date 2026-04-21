'''Main XD_BOT file'''
import os
import asyncio
import discord
from discord.ext import commands
from dotenv import load_dotenv


load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    '''
    Login and activity status
    '''
    print(f'Logged as {bot.user}')
    await bot.change_presence(
        status=discord.Status.online,
        activity=discord.CustomActivity(
            name="i'm back (demo)"
        )
    )


async def load_cogs():
    '''loads cogs'''
    await bot.load_extension('cogs.fun')  # loads cogs/fun.py
    await bot.load_extension('cogs.utils')
    await bot.load_extension('cogs.stocks')
    await bot.load_extension('cogs.help')
    await bot.load_extension('cogs.ai')


async def main():
    '''main bot'''
    async with bot:
        await load_cogs()
        await bot.start(os.getenv('TOKEN'))


asyncio.run(main())
