import discord
from discord.ext import commands
import os
import asyncio

# ----------------CONFIGURACIÓN----------------------
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='?', intents=intents)

# ----------------CARGAR COMANDOS------------------------


async def cargar_extensiones():
    # Busca todos los archivos .py dentro de la carpeta "cogs"
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            await bot.load_extension(f'cogs.{filename[:-3]}')
            print(f'Módulo cargado: {filename}')


# ----------------EVENTOS----------------------------
@bot.event
async def on_ready():
    print(f'We are ready as: {bot.user.name}')


# ----------------ARRANQUE---------------------------
async def main():
    async with bot:
        await cargar_extensiones()
        discord_token = "DISCORD_TOKEN"
        await bot.start(discord_token)

asyncio.run(main())
