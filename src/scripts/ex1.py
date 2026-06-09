legs = [
    ("N", 3),
    ("N", 2),
    ("E", 4),
    ("S", 1),
    ("W", 4)
]

# for leg in legs:
#     print(leg)
#     print(leg[0])
#     print(leg[1])

# battery used  = dist * 2
# each time there is a direction change, battery + 5
# return whether the drone can complete the mission given vattery capacity and legs

battery = 30

def complete_mission(legs: list[tuple], battery_amount: int):
    try:
        total_dist_battery = 0
        total_change_battery = 0

        for i in range(len(legs)):
            total_dist_battery += legs[i][1] *2
            if (i+1 < len(legs)) and (legs[i+1][0] != legs[i][0]):
                total_change_battery += 5

        
        total_battery_consumption = total_change_battery + total_dist_battery

        return (total_battery_consumption, total_battery_consumption <= battery_amount)
    except Exception as e:
        print(f"Error calculating battery distance: {e}")
        return (0, False)


print(complete_mission(legs, battery))