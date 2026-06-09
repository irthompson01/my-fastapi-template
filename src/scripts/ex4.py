last_seen = {
    "alpha": 100,
    "bravo": 250,
    "charlie": 180,
    "abva": 90
}
now = 300
max_age = 120

# alpha: 300 - 100 = 200 > 120 -> stale
# bravo: 300 - 250 = 50  <= 120 -> fresh
# charlie: 300 - 180 = 120 <= 120 -> fresh
# -> ["alpha"]

def stale_sensors(last_seen: dict, now: int, max_age: int):
    if now < 0 or max_age < 0:
        raise ValueError

    results = []

    for key, value in last_seen.items():
        # print(key, value)
        if now - value > max_age:
            results.append(key)

    return sorted(results)

print(stale_sensors(last_seen=last_seen, now=now, max_age=max_age))