import os
from dotenv import load_dotenv

from discord import Interaction, Intents, app_commands
from discord.ext.commands import Bot

from .enums import ClipType

load_dotenv()
TOKEN: str = os.getenv("DISCORD_TOKEN") # Update to your Bot token name in Railway

# Setup, no need to touch
# ==========================================
bot: Bot = Bot(command_prefix="/", intents=Intents.default())

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")

# ==========================================

# Add your own Command functions here
# ==========================================
@bot.tree.command(name="greet")
@app_commands.describe(
    name="Whats Your Name?"
)
async def greet(interaction: Interaction, name: str):
    """
    Simple Greet handler

    ## Parameters:
        - interaction   | `<type=discord.Interaction>`  | required=`True`
        - name          | `<type=str>`                  | required=`True`

    ### Returns
        - `None`

    ### Raises
        - `None`
    """

    await interaction.response.send_message(f"Hi {name}")

@bot.tree.command(name="helloworld")
async def hello_world(interaction: Interaction):
    """
    Simple 'Hello World!' handler

    ## Parameters:
        - interaction   | `<type=discord.Interaction>`  | required=`True`

    ### Returns
        - `None`

    ### Raises
        - `None`
    """

    await interaction.response.send_message(f"Hello World")


@bot.tree.command(name="clip")
@app_commands.describe(
    url="The URL of the clip"
    , clip_type="The Type of Clip"
    , description="Descrpiption of the clip <optional>"
)
async def clip(interaction: Interaction, url: str, clip_type: ClipType, description: str | None = None):
    """
    Saves a clip and echoes its details back to the user.

    ## Parameters:
        - interaction   | `<type=discord.Interaction>`  | required=`True`
        - url           | `<type=str>`                  | required=`True`  | The URL of the clip
        - clip_type     | `<type=ClipType>`             | required=`True`  | The category/type of the clip
        - description   | `<type=str | None>`           | required=`False` | Optional description of the clip; defaults to `"None Provided"`

    ### Returns
        - `None`

    ### Raises
        - `None`
    """
    description = description or "None Provided"
    await interaction.response.send_message(
        "Clip Saved!\n"
        f"**Type:** {clip_type.value}\n"
        f"**URL:** {url}\n"
        f"**Description:** {description}"
    )

# ==========================================

# Leave this block, this will run the bot
if __name__ == "__main__":
    bot.run(TOKEN)
