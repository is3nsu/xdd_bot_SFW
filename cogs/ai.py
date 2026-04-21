'''AI MODULE POWERED BY GROQ'''
import os
from discord.ext import commands
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class Ai(commands.Cog):
    '''AI assisstant powered by Groq'''

    def __init__(self, bot):
        self.bot = bot
        self.groq_client = Groq(api_key=os.getenv('AI_TOKEN'))

    def _generate_response(self, prompt, args, tokens):
        '''universal generating response function'''
        return self.groq_client.chat.completions.create(
            messages=[
                {
                    'role': 'system',
                    'content': prompt

                },
                {
                    'role': 'user',
                    'content': args
                }
            ],
            model='llama-3.3-70b-versatile',
            temperature=0.8,
            max_tokens=tokens,
            top_p=0.95,
            frequency_penalty=0.3
        ).choices[0].message.content

    @commands.command()
    async def ai(self, ctx, *args):
        '''quick questions'''
        if not args:
            await ctx.send('Ask something: !ai <question>')
        async with ctx.typing():
            arguments = ' '.join(args)
            prompt = 'If youre a Discord user on the DiscoPlex server, respond naturally—keep it to 4-5 sentences max. Feel free to be sarcastic. Act like a human, not a machine. You can swear.'
            await ctx.send(self._generate_response(prompt, arguments, 300))

    def ai_comment(self, data):
        '''generating comment for given stocks data (portfolio)'''
        prompt = 'Youre a stock market expert. Give a brief summary of the trading session for these figures. Describe it in 3-4 sentences. Avoid corporate jargon; keep it casual. Avoid using long names.'
        return self._generate_response(prompt, data, 150)


async def setup(bot):
    '''adding cog to main'''
    await bot.add_cog(Ai(bot))
