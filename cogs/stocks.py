from datetime import datetime
import yfinance as yf
from discord.ext import commands
import discord
from .ai import Ai


class Stocks(commands.Cog):
    '''stock data fetcher'''

    DEFAULT_TICKERS = ['TSM', 'ASML', 'NVDA', 'IUIT.L', 'PKN.WA', 'XTB.WA']

    def __init__(self, bot):
        self.bot = bot
        self.ai = Ai(self.bot)

    def get_ticker(self, ticker: str):
        '''get ticker info'''
        try:
            dat = yf.Ticker(ticker)
            hist = dat.history(period='2d')

            last = hist.iloc[-1]
            laster = hist.iloc[-2]

            diff = last['Close'] - laster['Close']  # difference
            diff_p = (diff / laster['Close']) * 100  # percentage

            return {
                'ticker': ticker,
                'price': round(float(last['Close']), 2),
                'diff': round(float(diff), 2),
                'diff_p': round(float(diff_p), 2),
                'volume': int(float(last['Volume'])),
                'min': round(float(last['Low']), 2),
                'max': round(float(last['High']), 2),
                'longname': dat.info['longName'],
                'date': dat.info['regularMarketTime'],
                'open': dat.info['regularMarketOpen'],
                'currency': dat.info['currency']

            }
        except Exception as e:
            return print(e)

    def get_multi_tickers(self, tickers: list[str]):
        '''gets info from multiple tickers in a list'''
        results = []
        for ticker in tickers:
            data = self.get_ticker(ticker)
            if data:
                results.append(data)
        return results

    def diff(self):
        '''biggest winner/loser method'''
        data = self.get_multi_tickers(self.DEFAULT_TICKERS)
        diffs = {}
        for stock in data:
            diffs[stock['ticker']] = stock['diff_p']
        high_diffs = max(diffs, key=diffs.get)
        low_diffs = min(diffs, key=diffs.get)
        return high_diffs, low_diffs

    @commands.command()
    async def stock(self, ctx):
        '''embed output for default tickers'''
        embed = discord.Embed(
            title='📊 Pioter stocks 📊',
            description='Current:',
        )
        data = self.get_multi_tickers(self.DEFAULT_TICKERS)
        sum_diff_p = []
        async with ctx.typing():
            try:
                for stock in data:
                    sum_diff_p.append(stock['diff_p'])

                    if stock['diff_p'] < 0:
                        emoji = '🔴'
                    else:
                        emoji = '🟢'

                    embed.add_field(
                        inline=False, name=f'{emoji} {stock['ticker']}\t{stock['diff_p']}%', value='')

                embed.add_field(inline=False, name='', value='')  # space
                embed.add_field(inline=False, name='',
                                value=f'Biggest gainer: {self.diff()[0]}')
                embed.add_field(inline=False, name='',
                                value=f'Biggest loser: {self.diff()[1]}')
                embed.add_field(inline=False, name='', value='')  # space

                sum_diff = sum(sum_diff_p) / len(sum_diff_p)

                if sum_diff < 0:
                    embed.add_field(inline=False, name='Summary 👀',
                                    value=f'No money, you are broke! 🤣\nResults: {round(sum_diff, 2)}%')
                else:
                    embed.add_field(inline=False, name='Podsumowanie 👀',
                                    value=f'Here comes the money! 💸\nResults: {round(sum_diff, 2)}%')

                embed.add_field(
                    inline=False, name='Expert comment 🤖', value=self.ai.ai_comment(str(data)))

                await ctx.send(embed=embed)

            except Exception as e:
                print(f'error in !stock: {e}')
                await ctx.send('Somethings wrong with stock data.')

    @commands.command()
    async def t(self, ctx, arg):
        '''get detailed data for given ticker'''
        data = self.get_ticker(arg)
        diff = round(data['price'] - data['open'], 2)
        try:
            embed = discord.Embed(
                title=data['longname'],
                url=f'http://finance.yahoo.com/quote/{data['ticker']}'
            )
            embed.add_field(inline=False, name='', value='─' * 30)  # space
            embed.add_field(inline=False, name='',
                            value=f'📊 Ticker: {data['ticker'].upper()}')
            embed.add_field(inline=False, name='',
                            value=f'📅 Date: {datetime.fromtimestamp(data['date']).strftime('%Y-%m-%d %H:%M')}')
            embed.add_field(inline=False, name='', value='─' * 30)  # space
            embed.add_field(inline=False, name='', value='')  # space
            embed.add_field(inline=False, name='',
                            value=f'💵 Close: {data['price']} {data['currency']}')
            embed.add_field(inline=False, name='', value='')  # space
            embed.add_field(inline=False, name='',
                            value=f'💹 Change: {diff} {data['currency']} ({data["diff_p"]}%)')
            embed.add_field(inline=False, name='', value='')  # space
            embed.add_field(inline=False, name='',
                            value=f'🤓 Stats:\n• Open: {data['open']} {data['currency']}\n• High: {data['max']} {data['currency']}\n• Low: {data['min']} {data['currency']}\n• Volume: {round(data['volume'] / 1000000, 1)}M')

            await ctx.send(embed=embed)
        except Exception as e:
            await ctx.send(f'error: {e}')


async def setup(bot):
    '''adding cog to main'''
    await bot.add_cog(Stocks(bot))
