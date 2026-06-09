readings = [4, -1, 2, 5, -3, 1, 5, -3, -4, 6, 10, -13.2]
k = 3

# Windows: [4,-1,2]=5, [-1,2,5]=6, [2,5,-3]=4, [5,-3,1]=3 -> 6

def max_window_sum(readings: list[float], k: int) -> float:
    if k <=0:
        raise ValueError(f"value of k cannot be <=0 {k}")
    if k > len(readings):
        raise ValueError(f"K cannot be larger than length of readings list {k} > {len(readings)}")

    window_sums = [sum(readings[i:i+k]) for i in range(0, len(readings)-(k-1))]
    
    max_window = max(window_sums)

    return max_window

print(max_window_sum(readings=readings, k=k))

