# discord-bot-example
Simple Discord bot example

# Pre-requisites

## Development
- Python
    - _version_: [3.13](https://www.python.org/ftp/python/3.13.13/python-3.13.13-amd64.exe)

## Deployment
- [Github Repo](https://github.com)
- [Railroad account (linked to selected repo branch)](https://railway.app)
- Target Discord Server

# Deployment Architecture

![Deployment Diagram](docs/deployment-diagram.png)

| Step | What happens |
|------|-------------|
| `git push` | Your code is pushed to the GitHub repository |
| Auto-deploy | Railway detects the push and redeploys the bot service automatically |
| Env Vars | `DISCORD_TOKEN` is injected into the Railway service at runtime (never committed to git) |
| `bot.run()` | The bot process connects to the Discord Gateway via WebSocket |
| Commands | Users run slash commands on your server; the bot responds |

## Useful Docs

- **Discord** — [Creating a Bot & getting a token](https://discord.com/developers/docs/quick-start/getting-started)
- **Discord** — [Inviting your bot to a server](https://discord.com/developers/docs/topics/oauth2#bot-authorization-flow)
- **GitHub** — [Creating a new repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories)
- **Railway** — [Deploying from a GitHub repo](https://docs.railway.com/guides/github-autodeploy)
- **Railway** — [Setting environment variables](https://docs.railway.com/guides/variables)

# Setup
To setup the dev environment, navigate to the repos root folder in the terminal i.e., `cd c:\users\<name>\git\discord-bot-example` then in the terminal run:
```powershell
.\setup.ps1
```

**This will:**
- validate the correct version of python is installed (prompt if not)
- crete and/or activate a virtual environment
- install all required python dependencies


In `./bot/main.py`

The value in os.getenv needs to the name you set up in Railway for the discord bot PAT token
```python
load_dotenv()
TOKEN: str = os.getenv("DISCORD_TOKEN") # Update to your Bot token name in Railwayload_dotenv()
```

# Creating a new command

All commands live in `bot/main.py` between the two `# ==========================================` comment markers.

## 1. Basic command (no parameters)

Use `@bot.tree.command` to register a slash command. The function must be `async` and always take `interaction: Interaction` as its first argument.

```python
@bot.tree.command(name="ping")
async def ping(interaction: Interaction):
    await interaction.response.send_message("Pong!")
```

> The `name` you pass to `@bot.tree.command` is what users will type in Discord, e.g. `/ping`.

---

## 2. Command with parameters

Add parameters after `interaction`. Discord will show them as required inputs in the slash-command UI.

Use `@app_commands.describe` (imported at the top of the file) to add a helpful description for each parameter — this text appears in the Discord UI as a hint.

```python
@bot.tree.command(name="greet")
@app_commands.describe(
    name="What's your name?"
)
async def greet(interaction: Interaction, name: str):
    await interaction.response.send_message(f"Hi {name}")
```

---

## 3. Optional parameters

Make a parameter optional by giving it a default value of `None` and typing it as `str | None`.

```python
@bot.tree.command(name="greet")
@app_commands.describe(
    name="What's your name?"
    , greeting="Custom greeting message <optional>"
)
async def greet(interaction: Interaction, name: str, greeting: str | None = None):
    greeting = greeting or "Hi"
    await interaction.response.send_message(f"{greeting} {name}")
```

---

## 4. Enum / dropdown parameters

To give users a fixed list of choices, define an `Enum` in `bot/enums.py` and use it as the parameter type. Discord will render it as a dropdown automatically.

**`bot/enums.py`**
```python
from enum import Enum

class Mood(Enum):
    happy  = "Happy"
    sad    = "Sad"
    angry  = "Angry"
```

**`bot/main.py`** — import the enum at the top, then use it as a type:
```python
from .enums import Mood   # add to existing import line

@bot.tree.command(name="setmood")
@app_commands.describe(mood="How are you feeling?")
async def set_mood(interaction: Interaction, mood: Mood):
    await interaction.response.send_message(f"Mood set to: {mood.value}")
```

> Access the display label via `.value` (e.g. `mood.value` → `"Happy"`).

---

## 5. Sending a response

Always respond using `interaction.response.send_message(...)`. Discord requires every command to send a response.

```python
# Plain text
await interaction.response.send_message("Hello!")

# Multi-line with formatting
await interaction.response.send_message(
    "**Name:** Alice\n"
    "**Score:** 100"
)
```
