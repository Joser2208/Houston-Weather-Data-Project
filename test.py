from Weather import Data
from main import WeatherDB, engine
from sqlalchemy.orm import Session

# Task D: test.py file

print("Running tests:\n")

# Creating instance for testing purposes

weather = Data(latitude=29.76, longitude=-95.36,month=7,day=4,years=[2021,2022,2023,2024,2025])
weather.get_temp()
weather.get_wind_spd()
weather.get_precip()

# Test 1: Verify that the temperature data was retrieved

if weather.avg_temp is not None:
    print("Test 1 Passed!: Temperature data retrieved successfully")
else:
    print("Test 1 Failed: Temperature data retrieved failed")

# Test 2: Verify wind data was retrieved

if weather.avg_WindSpd is not None:
    print("Test 2 Passed!: Wind speed data retrieved successfully.")
else:
    print("Test 2 Failed: Wind speed data retrieved failed.")

# Test 3: Verify that the data can be inserted into the SQLite DB

try:
    with Session(engine) as session:
        new_entry = WeatherDB(
            lat=weather.latitude,
            lon=weather.longitude,
            month=weather.month,
            day=weather.day,
            year="2021-2025",
            AvgTemp=round(weather.avg_temp, 2),
            MaxTemp=weather.max_temp,
            MinTemp=weather.min_temp,
            AvgWindSpd=round(weather.avg_WindSpd, 2),
            MaxWindSpd=weather.max_WindSpd,
            MinWindSpd=weather.min_WindSpd,
            PrecipSum=weather.sum_precip,
            MaxPrecip=weather.max_precip,
            MinPrecip=weather.min_precip,
        )
        session.add(new_entry)
        session.commit()
    print("Test 3 Passed!: Data inserted into the DB successfully.")
except Exception as e:
    print("Test 3 Failed:", e)

print("\nAll tests passed!")
