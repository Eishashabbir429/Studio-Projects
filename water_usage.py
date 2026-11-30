daily_liters = [120, 135, 110, 150, 125, 140, 130]

average = sum(daily_liters) / len(daily_liters)
print(f"Weekly total: {sum(daily_liters)} L")
print(f"Daily average: {average:.1f} L")
print(f"Highest day: {max(daily_liters)} L")
