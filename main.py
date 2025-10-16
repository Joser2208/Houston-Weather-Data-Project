from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.orm import declarative_base, Session
from Weather import Data
import sqlalchemy
import pandas as pd
from tabulate import tabulate

#C3: Created main.py file and created an instance of the class in the Weather.py file

houston_weather = Data(latitude=29.76, longitude=-95.36,month=7,day=4,years=[2021,2022,2023,2024,2025])

# Get 5-year aggregated data

houston_weather.get_temp()
houston_weather.get_wind_spd()
houston_weather.get_precip()

#C4: Create the SQLite DB and the table

base = declarative_base()
engine = sqlalchemy.create_engine('sqlite:///weather.db', echo=True)

class WeatherDB(base):
    __tablename__ = 'HoustonWeather'

    id = Column(Integer, primary_key=True)
    lat = Column(Float)
    lon = Column(Float)
    month = Column(Integer)
    day = Column(Integer)
    year = Column(String)
    AvgTemp = Column(Float)
    MaxTemp = Column(Float)
    MinTemp = Column(Float)
    AvgWindSpd = Column(Float)
    MaxWindSpd = Column(Float)
    MinWindSpd = Column(Float)
    PrecipSum = Column(Float)
    MaxPrecip = Column(Float)
    MinPrecip = Column(Float)

base.metadata.create_all(engine)

#C5: Populate table with the data from the API

with Session(engine) as session:

    new_data = WeatherDB(
        lat=houston_weather.latitude,
        lon=houston_weather.longitude,
        month=houston_weather.month,
        day=houston_weather.day,
        year='2021-2025',
        AvgTemp=round(houston_weather.avg_temp, 2),
        MaxTemp=houston_weather.max_temp,
        MinTemp=houston_weather.min_temp,
        AvgWindSpd= round(houston_weather.avg_WindSpd, 2),
        MaxWindSpd=houston_weather.max_WindSpd,
        MinWindSpd=houston_weather.min_WindSpd,
        PrecipSum=houston_weather.sum_precip,
        MaxPrecip=houston_weather.max_precip,
        MinPrecip=houston_weather.min_precip,
    )
    session.add(new_data)
    session.commit()
session.close()

#C6: Query the database and display the results using pandas and tabulate

def query_all():
    with Session(engine) as query_session:
        all_rows = query_session.query(WeatherDB).all()
        data = [{
            "ID": r.id,
            "Lat": r.lat,
            "Lon": r.lon,
            "Date": f"{r.month}/{r.day} ({r.year})",
            "AvgTemp (°F)": r.AvgTemp,
            "MinTemp (°F)": r.MinTemp,
            "MaxTemp (°F)": r.MaxTemp,
            "AvgWind (mph)": r.AvgWindSpd,
            "MinWind (mph)": r.MinWindSpd,
            "MaxWind (mph)": r.MaxWindSpd,
            "PrecipSum (in)": r.PrecipSum,
            "MinPrecip (in)": r.MinPrecip,
            "MaxPrecip (in)": r.MaxPrecip
        } for r in all_rows]

        df = pd.DataFrame(data)
        pd.set_option('display.max_columns', None)
        pd.set_option('display.width', 180)

        print(tabulate(df, headers="keys", tablefmt="fancy_grid", showindex=False, stralign="center"))

if __name__ == '__main__':
    query_all()
