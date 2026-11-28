import discord
from discord.ext import commands


class PH(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ph(self, ctx, valor: float):
        """Interpreta un valor de pH. Uso: ?ph 7.2"""
        if not 0 <= valor <= 14:
            await ctx.send("❌ El pH va de 0 a 14.")
            return

        if valor < 6.5:
            estado, color = "🔴 Ácida: fuera del rango recomendado para agua potable (6.5–8.5)", discord.Color.red()
        elif valor <= 8.5:
            estado, color = "🟢 Dentro del rango recomendado para agua potable (6.5–8.5)", discord.Color.green()
        else:
            estado, color = "🟠 Alcalina: fuera del rango recomendado para agua potable (6.5–8.5)", discord.Color.orange()

        embed = discord.Embed(title=f"🧪 pH {valor}", description=estado, color=color)
        embed.set_footer(text="El pH es solo un indicador; no basta para decir que el agua es segura")
        await ctx.send(embed=embed)

    @ph.error
    async def ph_error(self, ctx, error):
        if isinstance(error, (commands.BadArgument, commands.MissingRequiredArgument)):
            await ctx.send("❌ Debes escribir un número. Ejemplo: `?ph 7.2`")
        else:
            raise error


async def setup(bot):
    await bot.add_cog(PH(bot))