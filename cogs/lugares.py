import discord
from discord.ext import commands
import json
import random


class Lugares(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        with open("datos_agua.json", "r", encoding="utf-8") as archivo:
            self.datos_paises = json.load(archivo)

    @commands.command()
    async def lugar(self, ctx, *, texto: str):
        texto_limpio = texto.lower().strip()

        if texto_limpio.endswith(" full"):
            modo_full = True
            clave_pais = texto_limpio[:-5].strip()
        else:
            modo_full = False
            clave_pais = texto_limpio

        if clave_pais in self.datos_paises:
            info = self.datos_paises[clave_pais]

            if modo_full:
                # Diseño exacto al de tu captura + link de Google Maps
                embed = discord.Embed(
                    title=f"💧 Todos los cuerpos de agua contaminados en {info['pais']}",
                    color=discord.Color.blue()
                )
                for sitio in info["lugares"]:
                    texto_lugar = f"{sitio['problema']}\n🗺️ [Ver en Google Maps]({sitio['maps']})"
                    embed.add_field(
                        name=f"📍 {sitio['nombre']}",
                        value=texto_lugar,
                        inline=False
                    )
            else:
                # Diseño exacto al de tu captura + link de Google Maps + imagen
                sitio_random = random.choice(info["lugares"])
                embed = discord.Embed(
                    title=f"💧 Punto contaminado aleatorio en {info['pais']}",
                    description=f"💡 *Usa `?lugar {info['pais'].lower()} full` para ver la lista completa.*",
                    color=discord.Color.teal()
                )
                texto_lugar = f"{sitio_random['problema']}\n🗺️ [Ver en Google Maps]({sitio_random['maps']})"
                embed.add_field(
                    name=f"📍 {sitio_random['nombre']}",
                    value=texto_lugar,
                    inline=False
                )
                # Si el lugar tiene imagen en el JSON, la muestra abajo
                if sitio_random.get("imagen"):
                    embed.set_image(url=sitio_random["imagen"])
 
            await ctx.send(embed=embed)
        else:
            await ctx.send(f"❌ No tengo registros de agua contaminada para **{clave_pais}**.")


async def setup(bot):
    await bot.add_cog(Lugares(bot))
