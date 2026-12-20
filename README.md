# Bike-Share Trip Analysis

Analysis of Divvy bike-share trip data (July 2020) using Python and Pandas.

## What it does
- Cleans the data: removes duplicates, nulls, and invalid ride durations
- Compares member vs casual riders by ride length
- Finds the busiest days, hours, and start stations
- Plots rides by hour of day

## Key findings
- Rides peak at 5-6 PM
- Top start stations are lakefront and tourist spots

## Tech
Python, Pandas, Matplotlib

## How to run
1. Download the data from https://divvybikes.com/system-data and save it as trips.csv
2. Run: py -m pip install pandas matplotlib
3. Run: py analysis.py

## Chart
![Rides by hour](rides_by_hour.png)