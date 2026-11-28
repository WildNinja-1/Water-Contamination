import random

import discord
from discord.ext import commands

CONSEJOS = [
    "🚿 Cierra la llave mientras te enjabonas o te cepillas los dientes.",
    "🛢️ Nunca botes aceite de cocina por el desagüe: guárdalo en una botella y llévalo a reciclaje.",
    "🧴 Usa productos de limpieza biodegradables cuando puedas.",
    "🔧 Repara las fugas: un grifo que gotea desperdicia muchísima agua.",
    "🌧️ Si puedes, recolecta agua de lluvia para regar plantas.",
    "🗑️ Nunca tires basura en ríos, quebradas ni playas.",
    "💊 No tires medicinas vencidas al inodoro: llévalas a una farmacia o punto de recolección.",
]


class Consejo(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def consejo(self, ctx):
        """Un consejo para cuidar el agua."""
        embed = discord.Embed(
            title="🌱 Consejo para cuidar el agua",
            description=random.choice(CONSEJOS),
            color=discord.Color.green(),
        )
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Consejo(bot))