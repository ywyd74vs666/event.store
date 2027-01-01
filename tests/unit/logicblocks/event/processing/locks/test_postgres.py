from datetime import timedelta
from unittest.mock import AsyncMock

import pytest

from logicblocks.event.processing.locks.postgres import _try_wait_lock


class TestPostgresLockManagerWaitTimeout:
    @pytest.mark.parametrize(
        "timeout, expected_fragment",
        [
            (timedelta(milliseconds=20), "20.0ms"),
            (timedelta(seconds=1), "1000.0ms"),
            (timedelta(seconds=1, milliseconds=20), "1020.0ms"),
            (timedelta(seconds=30), "30000.0ms"),
        ],
    )
    async def test_wait_for_lock_sets_lock_timeout_from_full_duration(
        self, timeout: timedelta, expected_fragment: str
    ):
        cursor = AsyncMock()
        await _try_wait_lock(cursor, "test-lock", timeout)

        executed = cursor.execute.await_args.args[0].as_string(None)
        assert f"SET lock_timeout TO '{expected_fragment}'" in executed
