"""AI Team — điều phối nhiều AI agent CLI (Claude Code, Codex, Antigravity, Grok/OpenCode) như một đội."""

__version__ = "0.64.2"

from . import aiofix as _aiofix  # noqa: E402  vá asyncio ≤ 3.11: huỷ lúc đang tạo tiến trình con thì treo

_aiofix.install()
