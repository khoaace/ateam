"""Vá asyncio ≤ 3.11 (ateam/aiofix.py): huỷ mọi task lúc tiến trình con đang nối pipe không được treo."""

from __future__ import annotations

import asyncio

import ateam  # noqa: F401  cài bản vá khi import


def test_cancel_while_connecting_pipes_does_not_hang():
    async def main():
        me = asyncio.current_task()
        spawn = asyncio.ensure_future(asyncio.create_subprocess_exec(
            "sleep", "5", stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE))
        await asyncio.sleep(0)  # spawn chạy tới chỗ chờ nối pipe; task _connect_pipes đã tạo nhưng chưa chạy
        others = [t for t in asyncio.all_tasks() if t is not me]
        assert spawn in others and len(others) >= 2
        for t in others:  # như asyncio.run / aiohttp khi đóng vòng lặp: huỷ cả _connect_pipes
            t.cancel()
        _done, pending = await asyncio.wait(others, timeout=5)
        assert not pending  # Python 3.11 chưa vá: create_subprocess_exec chờ mãi transp._wait()
        assert spawn.cancelled()

    loop = asyncio.new_event_loop()
    try:
        loop.run_until_complete(main())  # không bọc wait_for: task bọc ngoài cũng sẽ bị huỷ theo
    finally:
        loop.close()


def test_install_is_idempotent():
    from asyncio import base_subprocess

    from ateam import aiofix
    before = base_subprocess.BaseSubprocessTransport._process_exited
    aiofix.install()
    assert base_subprocess.BaseSubprocessTransport._process_exited is before
