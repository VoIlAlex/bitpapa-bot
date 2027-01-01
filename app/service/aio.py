import asyncio
from collections.abc import Coroutine
from typing import Any

_loop: asyncio.AbstractEventLoop | None = None


def run(coroutine: Coroutine) -> Any:
    """Run a coroutine from synchronous code, always on the same loop.

    The connection pool in db.base belongs to the loop that opened its connections,
    so asyncio.run(), which makes a new loop for every call, does not fit here.
    """
    global _loop
    if _loop is None:
        _loop = asyncio.new_event_loop()
    return _loop.run_until_complete(coroutine)
