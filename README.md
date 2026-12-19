# Weather CLI (Python)

A small command-line tool that shows the current weather for several Algerian cities.
It uses the free [Open-Meteo](https://open-meteo.com/) API, so no account and no API key are needed.

## Features

- Current temperature and wind speed
- Cities included: Alger, Oran, Constantine, Annaba, Tamanrasset, Bechar
- Friendly message for unknown cities
- Error handling when the internet connection is down

## Requirements

Python 3 (standard library only) and an internet connection.

## How to run

Run `python meteo.py`, then type a city name (for example `alger`). Type `q` to quit.

## Example

- Input: `alger`
- Output: `alger : 18.1 °C, vent 2.6 km/h`

## Add a city

Add a new line to the `villes` dictionary in `meteo.py`, with the city name and its latitude and longitude.

## What I practiced

Dictionaries, functions, loops, HTTP requests with `urllib`, JSON parsing, and error handling with `try/except`.
