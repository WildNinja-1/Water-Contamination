import discord
from discord.ext import commands

# Litros aproximados de agua necesarios para producir cada cosa
HUELLA = {
    "carne": ("1 kg de carne de res", 15000),
    "arroz": ("1 kg de arroz", 2500),
    "camiseta": ("1 camiseta de algodón", 2700),
    "cafe": ("1 taza de café", 140),
    "café": ("1 taza de café", 140),
    "pan": ("1 kg de pan", 1600),
    "papel": ("1 hoja de papel A4", 10),
    "chocolate": ("1 kg de chocolate", 17000),
}


class Huella(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def huella(self, ctx, *, producto: str = None):
        """Agua necesaria para producir algo. Uso: ?huella carne"""
        if producto is None or producto.lower().strip() not in HUELLA:
            opciones = ", ".join(f"`{k}`" for k in HUELLA)
            await ctx.send(f"Uso: `?huella <producto>`\nProductos disponibles: {opciones}")
            return

        nombre, litros = HUELLA[producto.lower().strip()]
        embed = discord.Embed(
            title="👣 Huella hídrica",
            description=f"Producir **{nombre}** necesita aproximadamente **{litros:,} litros** de agua.",
            color=discord.Color.blue(),
        )
        embed.set_footer(text="Valores aproximados; varían según el país y el método de producción")
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Huella(bot))