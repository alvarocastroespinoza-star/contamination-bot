import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True
bottle_car = ["bottle car: put sticks in a bottle, paste a bottle cap in every single stick"]
bottle_mini_garden = ["cut a part of a plastic bottle, put soil in it, and plant seeds or flowers"]
random1 = [bottle_car, bottle_mini_garden]
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def plastic(ctx):
    await ctx.send('use plastic to make crafts!')

@bot.command()
async def tetrabrick(ctx):
    await ctx.send('use tetrabrick to let your imagination build with cardboard')

@bot.command()
async def plastic_idea(ctx):
    await ctx.send(random.choice(random1))


bot.run("")
 