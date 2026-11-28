import asyncio
import random

import discord
from discord.ext import commands

# "correcta" es el índice (0, 1, 2, 3) de la opción correcta.
PREGUNTAS = [
    {
        "pregunta": "¿Cómo se llama el fenómeno en que el exceso de nutrientes (nitrógeno y fósforo) llena un cuerpo de agua de algas?",
        "opciones": ["Sedimentación", "Eutrofización", "Salinización", "Evaporación"],
        "correcta": 1,
        "explicacion": "Las algas crecen sin control, consumen el oxígeno al morir y descomponerse, y matan a la fauna acuática.",
    },
    {
        "pregunta": "¿Qué porcentaje aproximado del agua del planeta es dulce?",
        "opciones": ["0.5%", "2.5%", "25%", "50%"],
        "correcta": 1,
        "explicacion": "Alrededor del 2.5% es dulce, y gran parte está en glaciares y acuíferos profundos. Muy poca es de fácil acceso.",
    },
    {
        "pregunta": "¿Cuál es el pH del agua pura (neutra)?",
        "opciones": ["0", "5", "7", "14"],
        "correcta": 2,
        "explicacion": "7 es neutro. Menos de 7 es ácido y más de 7 es alcalino.",
    },
    {
        "pregunta": "¿Cuál de estos es un contaminante común de ríos y mares causado por la degradación del plástico?",
        "opciones": ["Microplásticos", "Oxígeno disuelto", "Calcio", "Sal marina"],
        "correcta": 0,
        "explicacion": "Los microplásticos miden menos de 5 mm y los ingieren peces y otros animales, entrando así a la cadena alimenticia.",
    },
    {
        "pregunta": "¿Qué actividad usa la mayor parte del agua dulce que se extrae en el mundo?",
        "opciones": ["La industria", "El consumo doméstico", "La agricultura", "La minería"],
        "correcta": 2,
        "explicacion": "La agricultura usa cerca del 70% del agua dulce extraída, y sus fertilizantes y pesticidas también contaminan.",
    },
    {
        "pregunta": "¿Qué pasa si botas aceite de cocina por el desagüe?",
        "opciones": [
            "Se disuelve y desaparece",
            "Tapa tuberías y contamina el agua",
            "Purifica el agua",
            "No tiene ningún efecto",
        ],
        "correcta": 1,
        "explicacion": "El aceite no se mezcla con el agua, obstruye las tuberías y forma una capa que impide el paso del oxígeno.",
    },
    {
        "pregunta": "¿Qué son las 'zonas muertas' en el mar?",
        "opciones": [
            "Zonas con muchísimo oxígeno",
            "Zonas sin oxígeno donde casi no sobrevive vida",
            "Zonas congeladas",
            "Zonas sin corrientes",
        ],
        "correcta": 1,
        "explicacion": "Suelen originarse por eutrofización: la descomposición de algas agota el oxígeno del agua.",
    },
    {
        "pregunta": "¿Qué enfermedad se transmite por agua contaminada con bacterias?",
        "opciones": ["Cólera", "Diabetes", "Asma", "Migraña"],
        "correcta": 0,
        "explicacion": "El cólera, la fiebre tifoidea y la disentería se transmiten por agua o alimentos contaminados.",
    },
    {
        "pregunta": "¿Cuál de estas acciones ayuda más a reducir la contaminación del agua?",
        "opciones": [
            "Tirar basura a ríos y quebradas",
            "Usar el inodoro como basurero",
            "Llevar los residuos peligrosos a puntos de recolección",
            "Lavar el carro directamente en el río",
        ],
        "correcta": 2,
        "explicacion": "Pilas, aceites, medicinas y químicos nunca deben ir al desagüe ni al suelo.",
    },
    {
        "pregunta": "¿Qué mide el 'oxígeno disuelto' en un cuerpo de agua?",
        "opciones": [
            "La temperatura",
            "Cuánto oxígeno hay disponible para los seres vivos acuáticos",
            "La cantidad de sal",
            "La profundidad",
        ],
        "correcta": 1,
        "explicacion": "Es uno de los indicadores clave de la salud de un río o lago: si baja demasiado, los peces mueren.",
    },
]


class BotonRespuesta(discord.ui.Button):
    def __init__(self, indice: int, texto: str):
        super().__init__(label=texto[:80], style=discord.ButtonStyle.primary)
        self.indice = indice

    async def callback(self, interaction: discord.Interaction):
        await self.view.responder(interaction, self.indice)


class QuizView(discord.ui.View):
    def __init__(self, autor, preguntas, indice=0, puntaje=0):
        super().__init__(timeout=45)
        self.autor = autor
        self.preguntas = preguntas
        self.indice = indice
        self.puntaje = puntaje
        self.message = None
        self.actual = preguntas[indice]
        for i, opcion in enumerate(self.actual["opciones"]):
            self.add_item(BotonRespuesta(i, opcion))

    def embed_pregunta(self):
        embed = discord.Embed(
            title=f"💧 Quiz del agua — Pregunta {self.indice + 1}/{len(self.preguntas)}",
            description=self.actual["pregunta"],
            color=discord.Color.blue(),
        )
        embed.set_footer(text=f"Puntaje: {self.puntaje}")
        return embed

    async def interaction_check(self, interaction: discord.Interaction):
        if interaction.user.id != self.autor.id:
            await interaction.response.send_message(
                "Este quiz es de otra persona. Usa `?quiz` para empezar el tuyo 💧",
                ephemeral=True,
            )
            return False
        return True

    async def on_timeout(self):
        for item in self.children:
            item.disabled = True
        if self.message:
            await self.message.edit(content="⏰ Se acabó el tiempo, quiz cancelado.", view=self)

    async def responder(self, interaction: discord.Interaction, elegida: int):
        acierto = elegida == self.actual["correcta"]
        if acierto:
            self.puntaje += 1

        for i, item in enumerate(self.children):
            item.disabled = True
            if i == self.actual["correcta"]:
                item.style = discord.ButtonStyle.success
            elif i == elegida:
                item.style = discord.ButtonStyle.danger
            else:
                item.style = discord.ButtonStyle.secondary

        embed = self.embed_pregunta()
        embed.color = discord.Color.green() if acierto else discord.Color.red()
        embed.add_field(
            name="✅ ¡Correcto!" if acierto else "❌ Incorrecto",
            value=self.actual["explicacion"],
            inline=False,
        )
        await interaction.response.edit_message(embed=embed, view=self)
        self.stop()

        await asyncio.sleep(4)

        siguiente = self.indice + 1
        if siguiente < len(self.preguntas):
            nueva_vista = QuizView(self.autor, self.preguntas, siguiente, self.puntaje)
            nueva_vista.message = self.message
            await interaction.edit_original_response(
                embed=nueva_vista.embed_pregunta(), view=nueva_vista
            )
        else:
            await interaction.edit_original_response(embed=self.embed_final(), view=None)

    def embed_final(self):
        total = len(self.preguntas)
        if self.puntaje == total:
            rango = "🏆 Guardián del agua"
        elif self.puntaje >= total * 0.6:
            rango = "🌊 Defensor del agua"
        else:
            rango = "💧 Aprendiz del agua"
        embed = discord.Embed(
            title="🎉 ¡Quiz terminado!",
            description=f"{self.autor.mention} sacó **{self.puntaje}/{total}**\nRango: **{rango}**",
            color=discord.Color.gold(),
        )
        embed.set_footer(text="Usa ?quiz para intentarlo de nuevo")
        return embed


class Quiz(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def quiz(self, ctx, cantidad: int = 5):
        """Inicia un quiz con botones. Uso: ?quiz [cantidad de preguntas]"""
        cantidad = max(1, min(cantidad, len(PREGUNTAS)))
        preguntas = random.sample(PREGUNTAS, cantidad)
        vista = QuizView(ctx.author, preguntas)
        vista.message = await ctx.send(embed=vista.embed_pregunta(), view=vista)

    @quiz.error
    async def quiz_error(self, ctx, error):
        if isinstance(error, commands.BadArgument):
            await ctx.send("❌ Escribe un número. Ejemplo: `?quiz 5`")
        else:
            raise error


async def setup(bot):
    await bot.add_cog(Quiz(bot))