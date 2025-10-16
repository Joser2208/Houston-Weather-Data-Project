# ☀️ Houston Weather Data Project

## Overview

This project retrieves 5-year aggregated weather data (temperature, wind speed and precipitation) 
for a given location and date using the Weather API. The data is stored in an SQLite DB using 
SQLAlchemy, queried, and displayed in a formatted table using Pandas and Tabulate.

## Requirements

Install all dependencies using the following command:

`pip install -r requirements.txt`

## Dependencies

* numpy == 2.2.2
* pandas == 2.3.3
* SQLAlchemy == 2.0.43
* tabulate == 0.9.0
* requests == 2.32.5

# How to run the program

## 1: Run the main program

This file retrieves the data from the API, stores it in the SQLite DB (weather.db), and displays the results in a formatted table.

`python main.py`

### Inputs:

* Location coordinates (latitude and longitude)
* Month and day of interest
* List of years (the most 5 recent years)

### Outputs:

### Aggregated 5-year statistics for:

* Average, minimum, and maximum temperature (°F)
* Average, minimum, and maximum wind speed (mph)
* Total, minimum, and maximum precipitation (inches)
* A formatted table displayed in the terminal.


## 2: Run the tests

`python test.py`

### Outputs:

Confirmation messages for each test

`"Test 1 Passed!: Temperature data retrieved successfully."`

## 3: Database

The program automatically creates a local SQLite DB file named weather.db in the project folder. You can explore it with any SQLite viewer to inspect the stored data.

## File Descriptions

* Weather.py -----> Contains the Data class that retrieves weather data from the Weather API.
* main.py -----> Main script that creates the DB, stores data, and displays formatted results.
* test.py -----> Runs functional tests for data retrieval and DB operations.
* requirements.txt -----> List of all required Python packages.
* weather.db -----> SQLite DB generated automatically after running the program.



