import asyncio
from unittest.mock import AsyncMock, MagicMock

from bot.enums import ClipType
from bot.main import greet, hello_world, clip


def _mock_interaction():
    """Return a minimal mock of discord.Interaction."""
    interaction = MagicMock()
    interaction.response = MagicMock()
    interaction.response.send_message = AsyncMock()
    return interaction


# ── /greet ────────────────────────────────────────────────────────────────────

def test_greet_sends_message():
    interaction = _mock_interaction()
    asyncio.run(greet.callback(interaction, name="Alice"))
    interaction.response.send_message.assert_called_once_with("Hi Alice")


def test_greet_uses_provided_name():
    interaction = _mock_interaction()
    asyncio.run(greet.callback(interaction, name="Bob"))
    args, _ = interaction.response.send_message.call_args
    assert "Bob" in args[0]


# ── /helloworld ───────────────────────────────────────────────────────────────

def test_hello_world_sends_message():
    interaction = _mock_interaction()
    asyncio.run(hello_world.callback(interaction))
    interaction.response.send_message.assert_called_once_with("Hello World")


# ── /clip ─────────────────────────────────────────────────────────────────────

def test_clip_includes_url():
    interaction = _mock_interaction()
    asyncio.run(clip.callback(interaction, url="https://example.com/clip", clip_type=ClipType.HIGHLIGHT))
    args, _ = interaction.response.send_message.call_args
    assert "https://example.com/clip" in args[0]


def test_clip_includes_type():
    interaction = _mock_interaction()
    asyncio.run(clip.callback(interaction, url="https://example.com", clip_type=ClipType.FAIL))
    args, _ = interaction.response.send_message.call_args
    assert ClipType.FAIL.value in args[0]


def test_clip_uses_provided_description():
    interaction = _mock_interaction()
    asyncio.run(clip.callback(
        interaction,
        url="https://example.com",
        clip_type=ClipType.HIGHLIGHT,
        description="sick play"
    ))
    args, _ = interaction.response.send_message.call_args
    assert "sick play" in args[0]


def test_clip_defaults_description_when_none():
    interaction = _mock_interaction()
    asyncio.run(clip.callback(
        interaction,
        url="https://example.com",
        clip_type=ClipType.WOWSERS,
        description=None
    ))
    args, _ = interaction.response.send_message.call_args
    assert "None Provided" in args[0]
