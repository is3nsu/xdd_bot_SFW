'''
HELP COMMAND
'''
from discord.ext import commands
import discord


class Help(commands.Cog):
    '''help class'''

    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def pomoc(self, ctx):
        '''embed with available commands'''
        try:
            embed = discord.Embed(
                title='XD.BOT ver 2 SFW',
                description='xd.bot is back.',
                url='https://github.com/is3nsu/xdd_bot'
            )
            embed.add_field(name='🔤 Text', value='!roll')

            embed.add_field(
                name='🖼 Images', value='!meme\n!dankmemes')

            embed.add_field(name='🧪 Experimental',
                            value='!stock\n!t <ticker>\n!ai <text>')

            embed.set_footer(
                text='Type !help for more')

            await ctx.send(embed=embed)
        except Exception as e:
            await ctx.send(e)


async def setup(bot):
    '''adding cog to main'''
    await bot.add_cog(Help(bot))
