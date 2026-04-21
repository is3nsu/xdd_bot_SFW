'''fun.py is main file for various functions'''
import random
from pathlib import Path
import discord
from discord.ext import commands


class Fun(commands.Cog):
    '''functions class'''

    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def roll(self, ctx, arg: int = 6):
        '''Simple roll command'''
        try:
            rolls = random.randint(1, arg)
            await ctx.send(f'{ctx.author.mention} rolled {rolls}')
        except Exception:
            await ctx.send(f'{ctx.author.mention} use format: !roll <range>')

async def setup(bot):
    '''adding cog to main'''
    await bot.add_cog(Fun(bot))
