import discord
from discord.ext import commands


class Guia(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def guia(self, ctx):
        """Muestra la lista de comandos del bot."""
        embed = discord.Embed(
            title="📖 Guía de comandos",
            description="Estos son todos los comandos del bot de contaminación hídrica 💧",
            color=discord.Color.blue(),
        )
        embed.add_field(
            name="📍 `?lugar <país>`",
            value="Muestra un punto contaminado aleatorio del país.\nAñade `full` al final para ver la lista completa.",
            inline=False,
        )
        embed.add_field(
            name="🧠 `?quiz [cantidad]`",
            value="Quiz con botones sobre contaminación del agua (5 preguntas por defecto, máx. 10).",
            inline=False,
        )
        embed.add_field(
            name="🔎 `?dato`",
            value="Un dato curioso sobre la contaminación del agua.",
            inline=False,
        )
        embed.add_field(
            name="🌱 `?consejo`",
            value="Un consejo para cuidar el agua.",
            inline=False,
        )
        embed.add_field(
            name="👣 `?huella <producto>`",
            value="Cuánta agua se necesita para producir algo. Ej: `?huella carne`",
            inline=False,
        )
        embed.add_field(
            name="🧪 `?ph <valor>`",
            value="Interpreta un valor de pH. Ej: `?ph 7.2`",
            inline=False,
        )
        embed.add_field(
            name="🚿 `?ducha <minutos>`",
            value="Calcula cuánta agua gastas en la ducha. Ej: `?ducha 10`",
            inline=False,
        )
        embed.set_footer(text="El prefijo de todos los comandos es ?")
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Guia(bot))