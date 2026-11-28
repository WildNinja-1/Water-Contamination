from discord.ext import commands


class Ducha(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ducha(self, ctx, minutos: int):
        """Calcula cuánta agua gastas en la ducha. Uso: ?ducha 10"""
        if not 1 <= minutos <= 120:
            await ctx.send("❌ Pon un número de minutos entre 1 y 120.")
            return

        litros = minutos * 9  # ~9 litros por minuto con una regadera común
        ahorro = (minutos - 5) * 9 if minutos > 5 else 0
        mensaje = f"🚿 Una ducha de **{minutos} min** gasta unos **{litros} litros**."
        if ahorro:
            mensaje += f"\n💡 Si la bajas a 5 minutos, ahorras unos **{ahorro} litros** cada vez."
        else:
            mensaje += "\n👏 ¡Buen ritmo, ya estás en un tiempo eficiente!"
        await ctx.send(mensaje)

    @ducha.error
    async def ducha_error(self, ctx, error):
        if isinstance(error, (commands.BadArgument, commands.MissingRequiredArgument)):
            await ctx.send("❌ Debes escribir un número. Ejemplo: `?ducha 10`")
        else:
            raise error


async def setup(bot):
    await bot.add_cog(Ducha(bot))