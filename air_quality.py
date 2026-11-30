def classify_aqi(aqi):
    if aqi <= 50:
        return "Good"
    if aqi <= 100:
        return "Moderate"
    if aqi <= 150:
        return "Unhealthy for sensitive groups"
    if aqi <= 200:
        return "Unhealthy"
    return "Very unhealthy"

if __name__ == "__main__":
    for value in [35, 80, 130, 180, 250]:
        print(f"AQI {value}: {classify_aqi(value)}")
