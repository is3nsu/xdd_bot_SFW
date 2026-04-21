'''utils class'''
import json
import random
from urllib.request import urlopen
from discord.ext import commands


class Utils(commands.Cog):
    '''utils class'''

    def __init__(self, bot):
        self.bot = bot

    def fetch_reddit(self, subreddit):
        '''Fetches JSON data from a subreddit'''
        url = f'https://reddit.com/r/{subreddit}.json'
        try:
            response = urlopen(url)
            return json.loads(response.read())
        except Exception as e:
            print(f"Download error: {e}")
            return None

    def find_urls(self, data):
        '''Finds image URLs in subreddit JSON with filters'''
        allowed_domains = ['i.redd.it', 'i.imgur.com']
        allowed_extensions = ['.jpg', '.jpeg', '.png', '.webp']
        urls = []
        if isinstance(data, dict):
            for k, v in data.items():
                if k == 'url' and isinstance(v, str):
                    is_allowed_domain = any(
                        domain in v for domain in allowed_domains)
                    is_allowed_extensions = any(v.lower().endswith(
                        ext) for ext in allowed_extensions)
                    if (is_allowed_domain or is_allowed_extensions) and 'preview' not in v:
                        urls.append(v)
                else:
                    urls.extend(self.find_urls(v))

        elif isinstance(data, list):
            for item in data:
                urls.extend(self.find_urls(item))

        return urls

    async def get_images(self, ctx, subreddit):
        '''Gets random image from filtered JSON'''
        data = self.fetch_reddit(subreddit)
        if data:
            urls = self.find_urls(data)
            if urls:
                await ctx.send(random.choice(urls))
            else:
                await ctx.send('No images found')
        else:
            await ctx.send('Download error :(')

    @commands.command()
    async def dankmemes(self, ctx):
        '''random image from /r/dankmemes'''
        await self.get_images(ctx, 'dankmemes')

    @commands.command()
    async def meme(self, ctx):
        '''random image from /r/meme'''
        await self.get_images(ctx, 'meme')

async def setup(bot):
    '''adding cog to main'''
    await bot.add_cog(Utils(bot))
