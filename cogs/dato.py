import random

import discord
from discord.ext import commands

DATOS = [
    "Cerca de 2,200 millones de personas en el mundo no tienen acceso a agua potable gestionada de forma segura.",
    "Un solo litro de aceite usado puede contaminar cientos de litros de agua.",
    "Las colillas de cigarro están entre los residuos más comunes que llegan a ríos y mares.",
    "Muchos ríos arrastran plástico hacia el océano, y se rompe en microplásticos que terminan en la cadena alimenticia.",
    "El exceso de fertilizantes en los campos puede acabar en lagos y provocar floraciones de algas.",
    "Las aguas residuales sin tratar son una de las principales fuentes de contaminación del agua en muchos países.",
    "Un grifo que gotea puede desperdiciar miles de litros de agua al año.",
]


class Dato(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def dato(self, ctx):
        """Un dato curioso sobre la contaminación del agua."""
        embed = discord.Embed(
            title="🔎 ¿Sabías que...?",
            description=random.choice(DATOS),
            color=discord.Color.teal(),
        )
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Dato(bot))