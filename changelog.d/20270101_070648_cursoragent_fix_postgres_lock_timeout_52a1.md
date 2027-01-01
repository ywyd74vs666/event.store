### Fixed

- `PostgresLockManager.wait_for_lock` now converts the full timeout duration
  to milliseconds. Whole-second timeouts such as `timedelta(seconds=1)` were
  previously sent as `lock_timeout = 0`, which waits forever.
