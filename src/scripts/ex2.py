import enum


readings = [10, 22, 14, 17, 19, 25, 28, 30, 5]
target = 21

def closest_reading(readings: list[int], target: int):

    readings_dist = [abs(read - target) for read in readings]

    min_abs = min(readings_dist)
    min_indexes = [i for i, val in enumerate(readings_dist) if val == min_abs]
    min_readings = [readings[idx] for idx in min_indexes]
    min_readings = sorted(min_readings)
    lowest = min_readings[0]
    return lowest


print(closest_reading(readings, target))

