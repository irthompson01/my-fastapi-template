# Python Live-Coding Practice Problems

Nine problems in three difficulty tiers. Each problem includes a prompt, example, and function signature.

For MORSE fullstack solution-design interview prep, see `DISCUSSION.md`.

---

## Level 1–3: Fundamentals

### 1. Drone Battery Mission Planner

You are given a list of mission legs for a drone. Each leg has a direction and a distance in miles. The drone consumes battery according to:

```
battery_used = distance * 2
```

Every time the drone changes direction from one leg to the next, it costs an extra 5 battery units.

Given legs as `(direction, distance)` tuples and a battery capacity, return whether the drone can complete the mission.

A direction change counts when the direction differs from the previous leg.

**Example:**

```python
legs = [
    ("N", 3),
    ("N", 2),
    ("E", 4),
    ("S", 1),
]
battery = 30

# Distance cost: 3*2 + 2*2 + 4*2 + 1*2 = 20
# Direction changes: N->E, E->S = 2 * 5 = 10
# Total = 30 -> True
```

```python
def can_complete_mission(legs: list[tuple[str, float]], battery: float) -> bool:
    pass
```

**Edge cases:** An empty mission should return `True`. Negative distances should raise `ValueError`.

---

### 2. Closest Sensor Reading to Target

Given a list of sensor readings and a target value, return the reading closest to the target. If two readings are equally close, return the smaller reading.

**Example:**

```python
readings = [10, 22, 14, 17, 19]
target = 18

# 17 and 19 are both distance 1 from 18 -> return 17
```

```python
def closest_reading(readings: list[float], target: float) -> float:
    pass
```

**Edge cases:** An empty list should raise `ValueError`.

---

### 3. Grid Coverage / Situational Awareness

You are given a 2D grid representing a surveillance area. `1` means a sensor is placed there; `0` means no sensor.

Each sensor covers itself plus its immediate up, down, left, and right neighbors. Return how many cells are covered by at least one sensor.

**Example:**

```python
grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
]

# Sensor at (1,1): (1,1), (0,1), (2,1), (1,0), (1,2)
# Sensor at (2,2): (2,2), (1,2), (2,1)
# Unique covered cells = 6
```

```python
def count_covered_cells(grid: list[list[int]]) -> int:
    pass
```

**Edge cases:** An empty grid or a grid with zero columns should return `0`.

---

## Level 4–6: Intermediate

### 4. Stale Sensor Report

You maintain a registry of sensors. Each entry maps a sensor ID to the timestamp (seconds) of its last successful reading. Given a current time and a maximum age in seconds, return the sensor IDs that have **not** reported within the allowed window.

Return the result sorted alphabetically by sensor ID.

**Example:**

```python
last_seen = {
    "alpha": 100,
    "bravo": 250,
    "charlie": 180,
}
now = 300
max_age = 120

# alpha: 300 - 100 = 200 > 120 -> stale
# bravo: 300 - 250 = 50  <= 120 -> fresh
# charlie: 300 - 180 = 120 <= 120 -> fresh
# -> ["alpha"]
```

```python
def stale_sensors(
    last_seen: dict[str, int],
    now: int,
    max_age: int,
) -> list[str]:
    pass
```

**Edge cases:** An empty registry returns `[]`. Negative `max_age` should raise `ValueError`.

---

### 5. Max-Sum Telemetry Window

Given a list of numeric sensor readings and a window size `k`, return the maximum sum of any contiguous subarray of length exactly `k`.

**Example:**

```python
readings = [4, -1, 2, 5, -3, 1]
k = 3

# Windows: [4,-1,2]=5, [-1,2,5]=6, [2,5,-3]=4, [5,-3,1]=3 -> 6
```

```python
def max_window_sum(readings: list[float], k: int) -> float:
    pass
```

**Edge cases:** If `k <= 0` or `k > len(readings)`, raise `ValueError`. An empty readings list with valid `k` should raise `ValueError`.

---

### 6. Deduplicate Sensor Events Within a Time Window

You receive unsorted telemetry events as `(sensor_id, timestamp, value)` tuples. If the same `sensor_id` emits multiple events within `window` seconds, keep only the event with the **latest timestamp** (ignore the others). Return the surviving events sorted by `(timestamp, sensor_id)`.

**Example:**

```python
events = [
    ("s1", 10, 42.0),
    ("s2", 12, 7.0),
    ("s1", 14, 43.0),
    ("s1", 25, 44.0),
]
window = 5

# s1@10 and s1@14 are within 5s -> keep s1@14
# s1@14 and s1@25 are 11s apart -> both kept
# -> [("s2", 12, 7.0), ("s1", 14, 43.0), ("s1", 25, 44.0)]
```

```python
def dedupe_events(
    events: list[tuple[str, int, float]],
    window: int,
) -> list[tuple[str, int, float]]:
    pass
```

**Edge cases:** An empty event list returns `[]`. Negative `window` should raise `ValueError`.

---

## Level 7–9: Advanced

### 7. Mission Task Ordering

Mission control defines tasks as `(task_id, depends_on)` pairs, where `depends_on` is a list of task IDs that must finish before this task can start.

Return a valid execution order (list of task IDs) if one exists. If a dependency cycle exists, raise `ValueError`.

**Example:**

```python
tasks = [
    ("calibrate", []),
    ("preflight", ["calibrate"]),
    ("launch", ["preflight"]),
    ("telemetry_check", ["preflight"]),
]

# One valid order: ["calibrate", "preflight", "launch", "telemetry_check"]
# (launch and telemetry_check may appear in either order after preflight)
```

```python
def mission_execution_order(
    tasks: list[tuple[str, list[str]]],
) -> list[str]:
    pass
```

**Edge cases:** Unknown dependency IDs should raise `ValueError`. Duplicate task IDs should raise `ValueError`.

---

### 8. Variable-Range Coverage Gaps

You are given a 2D grid where each cell is either empty (`0`) or a sensor with an integer coverage range (`>= 1`). A sensor at `(r, c)` with range `R` covers all cells whose Manhattan distance from `(r, c)` is at most `R`.

Return the coordinates of every cell **not** covered by any sensor, sorted in row-major order (increasing row, then increasing column within a row).

**Example:**

```python
grid = [
    [0, 0, 0, 0],
    [0, 2, 0, 0],
    [0, 0, 0, 1],
]

# Sensor at (1,1) range 2 covers most of the grid
# Sensor at (2,3) range 1 covers (2,3), (2,2), (1,3), (3,3)
# Uncovered: [(0,0), (0,1), (0,2), (0,3)]
```

```python
def uncovered_cells(grid: list[list[int]]) -> list[tuple[int, int]]:
    pass
```

**Edge cases:** An empty grid returns `[]`. All-zero grid means every cell is uncovered.

---

### 9. Sliding-Window Rate Limiter

Implement a rate limiter for drone telemetry uploads. At most `limit` requests are allowed in any rolling window of `window_seconds`.

```python
class TelemetryRateLimiter:
    def __init__(self, limit: int, window_seconds: int) -> None:
        ...

    def allow(self, timestamp: int) -> bool:
        """
        Return True if a request at `timestamp` is allowed.
        If allowed, record the request. If denied, do not record it.
        Timestamps are non-decreasing across calls.
        """
        ...
```

**Example:**

```python
limiter = TelemetryRateLimiter(limit=2, window_seconds=10)
limiter.allow(1)   # True  -> recorded
limiter.allow(5)   # True  -> recorded
limiter.allow(8)   # False -> would be 3rd in [1, 10)
limiter.allow(12)  # True  -> timestamp 1 ages out; window is [2, 12)
```

**Edge cases:** `limit <= 0` or `window_seconds <= 0` should raise `ValueError` in `__init__`.
