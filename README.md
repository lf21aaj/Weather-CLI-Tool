# Weather CLI Tool

A simple command line tool that shows the current weather and todays forecast for a given city or town.  
It uses the free Open Meteo API for both geocoding and weather data, so no API key is required.

---

## Features

* Convert a city or town name into latitude and longitude using the Open Meteo geocoding API  
* Fetch current conditions including  
  * Air temperature  
  * Feels like temperature  
  * Weather description  
  * Relative humidity  
  * Wind speed in kilometres per hour  
* Fetch todays forecast including  
  * Maximum and minimum temperature  
  * Chance of precipitation  
  * Overall weather condition  
* Clean command line output that combines location, current conditions and forecast in a single view  

---

## Requirements

* Python 3.8 or later  
* `requests` library

Install `requests` with:

```bash
pip install requests
```

---

## Usage
From the project directory, run:
```bash
python weather.py "London"
```
or:
```bash
python weather.py "Manchester"
```
etc.