import discord
from discord.ext import commands
from discord.ui import View, Button, Modal, TextInput
import os

TOKEN = "MTQ5NTk0MjY2MDQyMTMyMDg0NA.GXifpw.3WJC6Y-oB5WESxWuolkm3QNSJHOKqkbpAb0p_s"

CANAL_AUSENCIA_ID = 1495089958753538218
LOG_AUSENCIA_ID = 1497790406971359382

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


# ==================================================
# EMBED PADRÃO
# ==================================================
def embed_padrao():
    embed = discord.Embed(
        title="**<:PONTOELETRONICO:1496309390981206066> Sistema de Ausência**",
        description="Abaixo você poderá emitir uma ausência:\n\n"
        "> Observação:\n"
        "・Preencha todos os campos obrigatórios com informações precisas.\n"
        "・Após o envio, um membro da equipe irá analisar sua solicitação.\n",
        color=discord.Color.yellow()
    )

    embed.set_image(
        url="https://cdn.discordapp.com/attachments/1444735189765849320/1495987937299533824/PRF_FAIXA_2.png?ex=69ee2d96&is=69ecdc16&hm=1cd10fef142399fd5357916e21942d981fc785a9a20a6f03a6852abf61332f3d&"
    )

    embed.set_footer(
        text="Batalhão PRF Virtual® Todos direitos reservados.",
        icon_url="https://media.discordapp.net/attachments/1444735189765849320/1495965745400516708/PRF.png"
    )

    return embed


# ==================================================
# MODAL AUSÊNCIA
# ==================================================
class AusenciaModal(Modal, title="Emitir Ausência"):

    guarnicao = TextInput(
        label="Unidade",
        placeholder="Ex: NOE, GPT...",
        required=True,
        max_length=50
    )

    motivo = TextInput(
        label="Motivo da ausência",
        style=discord.TextStyle.paragraph,
        required=True,
        max_length=300
    )

    tempo = TextInput(
        label="Tempo de ausência",
        placeholder="Ex: 3 dias",
        required=True,
        max_length=30
    )

    async def on_submit(self, interaction: discord.Interaction):

        embed = discord.Embed(
            title="<:PONTOELETRONICO:1496309390981206066> Registro de Ausência",
            color=discord.Color.yellow()
        )

        embed.add_field(
            name="Solicitante:",
            value=f" {interaction.user.mention}",
            inline=False
        )

        embed.add_field(
            name="Unidade:",
            value=f" `{self.guarnicao.value}`",
            inline=False
        )

        embed.add_field(
            name="Motivo:",
            value=f" `{self.motivo.value}`",
            inline=False
        )

        embed.add_field(
            name="Tempo:",
            value=f" `{self.tempo.value}`",
            inline=False
        )

        embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1444735189765849320/1495965745400516708/PRF.png?ex=69eec1ab&is=69ed702b&hm=0b8faa6e951e962a92a06fb4d28b528fe8b468dca96cb1ceecd3ea0fbea081cb&")

        embed.set_image(url="https://cdn.discordapp.com/attachments/1444735189765849320/1495987937299533824/PRF_FAIXA_2.png?ex=69ee2d96&is=69ecdc16&hm=1cd10fef142399fd5357916e21942d981fc785a9a20a6f03a6852abf61332f3d&")

        embed.set_footer(text="Batalhão PRF Virtual® Todos direitos reservados.", icon_url="https://cdn.discordapp.com/attachments/1444735189765849320/1495965745400516708/PRF.png?ex=69eec1ab&is=69ed702b&hm=0b8faa6e951e962a92a06fb4d28b528fe8b468dca96cb1ceecd3ea0fbea081cb&")  

        embed.timestamp = discord.utils.utcnow()

        canal_log = interaction.guild.get_channel(LOG_AUSENCIA_ID)

        if canal_log:
            await canal_log.send(embed=embed)

        await interaction.response.send_message(
            "✅ Sua ausência foi enviada com sucesso.",
            ephemeral=True
        )


# ==================================================
# VIEW PRINCIPAL
# ==================================================
class AusenciaView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="Emitir Ausência",
        emoji="<:PONTOELETRONICO:1496309390981206066>",
        style=discord.ButtonStyle.secondary,
        custom_id="emitir_ausencia"
    )
    async def ausencia(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_modal(AusenciaModal())


# ==================================================
# READY
# ==================================================
@bot.event
async def on_ready():
    print(f"✅ Logado como {bot.user}")

    bot.add_view(AusenciaView())

    canal = bot.get_channel(CANAL_AUSENCIA_ID)

    if canal:
        await canal.purge(limit=5)
        await canal.send(embed=embed_padrao(), view=AusenciaView())
        print("✅ Painel enviado.")


# ==================================================
# COMANDO OPCIONAL
# ==================================================
@bot.command()
async def painel_ausencia(ctx):
    canal = bot.get_channel(CANAL_AUSENCIA_ID)

    if canal:
        await canal.purge(limit=5)
        await canal.send(embed=embed_padrao(), view=AusenciaView())
        await ctx.send("✅ Painel repostado.", delete_after=5)


bot.run(TOKEN)