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


def dedupe_events(
    events: list[tuple[str, int, float]],
    window: int,
) -> list[tuple[str, int, float]]:
    if window <= 0:
        raise ValueError(f"Window param cannot be <= 0: {window}")
    if not events:
        return []

    # Step 1: group by sensor id (your idea was correct)
    by_sensor: dict[str, list[tuple[str, int, float]]] = {}
    for event in events:
        sensor_id = event[0]
        by_sensor.setdefault(sensor_id, []).append(event)

    kept: list[tuple[str, int, float]] = []

    # Step 2: process each sensor independently, in timestamp order
    for sensor_events in by_sensor.values():
        sensor_events.sort(key=lambda e: e[1])  # sort by timestamp

        # Step 3: greedy sweep — compare each event to the last survivor
        sensor_kept: list[tuple[str, int, float]] = []
        for event in sensor_events:
            if not sensor_kept:
                sensor_kept.append(event)
                continue

            last_ts = sensor_kept[-1][1]
            current_ts = event[1]

            if current_ts - last_ts <= window:
                # Too close to the last kept event -> replace with later one
                sensor_kept[-1] = event
            else:
                # Gap is larger than window -> start a new cluster
                sensor_kept.append(event)

        kept.extend(sensor_kept)

    # Step 4: merge all sensors and sort for final output
    return sorted(kept, key=lambda e: (e[1], e[0]))


print(dedupe_events(events=events, window=window))
