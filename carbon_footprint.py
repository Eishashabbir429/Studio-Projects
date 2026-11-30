# Approximate emission factors (kg CO2 per unit)
FACTORS = {"car_km": 0.21, "electricity_kwh": 0.45, "meat_meal": 3.3}

def footprint(car_km, electricity_kwh, meat_meals):
    return (car_km * FACTORS["car_km"]
            + electricity_kwh * FACTORS["electricity_kwh"]
            + meat_meals * FACTORS["meat_meal"])

if __name__ == "__main__":
    print(f"Weekly footprint: {footprint(100, 40, 5):.1f} kg CO2")
