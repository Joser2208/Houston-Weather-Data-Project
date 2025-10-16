import requests

# C1:  Class creation for collection weather data from API
class Data:
    def __init__(self, latitude, longitude, month, day, years):
        self.latitude = latitude
        self.longitude = longitude
        self.month = month
        self.day = day
        self.years = years

        self.avg_temp = None
        self.max_temp = None
        self.min_temp = None

        self.avg_WindSpd = None
        self.max_WindSpd = None
        self.min_WindSpd = None

        self.sum_precip = None
        self.max_precip = None
        self.min_precip = None

    #C2: API call to fetch the data

    def get_weather_data(self, variable_name, unit_params):
        data = []
        for year in self.years:
            url = "https://archive-api.open-meteo.com/v1/archive"
            params = {
                "latitude": self.latitude,
                "longitude": self.longitude,
                "start_date": f"{year}-{self.month:02d}-{self.day:02d}",
                "end_date": f"{year}-{self.month:02d}-{self.day:02d}",
                "daily": [variable_name],
                "timezone": "America/Chicago",
                **unit_params,
            }
            response = requests.get(url, params=params)

            if response.status_code == 200:
                values = response.json()
                value = values["daily"][variable_name][0]
                data.append(value)
                #print(f"Data for year {year} successfully retrieved")
            else:
                print(f"Data for year {year} failed with status code {response.status_code}")
        return data

    # C2: API call to get the temperature data

    def get_temp(self):
        temps = self.get_weather_data("temperature_2m_mean", {"temperature_unit": "fahrenheit"})
        if temps:
            self.avg_temp = sum(temps) / len(temps)
            self.max_temp = max(temps)
            self.min_temp = min(temps)

    # C2: API call to get the wind data

    def get_wind_spd(self):
        wind_spd = self.get_weather_data("wind_speed_10m_max", {"wind_speed_unit": "mph"})
        if wind_spd:
            self.avg_WindSpd = sum(wind_spd) / len(wind_spd)
            self.max_WindSpd = max(wind_spd)
            self.min_WindSpd = min(wind_spd)

    # C2: API call to get the precipitation data

    def get_precip(self):
        precip_vals = self.get_weather_data("precipitation_sum", {"precipitation_unit": "inch"})
        if precip_vals:
            self.sum_precip = sum(precip_vals)
            self.max_precip = max(precip_vals)
            self.min_precip = min(precip_vals)




