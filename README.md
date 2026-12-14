# Task-5-Data-Cleaning
HarvestIQ Task 5 - Data Cleaning
# Task-5-Data-Cleaning
HarvestIQ Task 5 - Data Cleaning

## Project: Girna Valley Farmer Producer Company Ltd.
Client: Swati Pawar, CEO

## What This Does
Cleans onion purchase data as per Swati Madam rules.

## Files
- dirty_data.csv - Original dirty data (7 rows with errors)
- cleaning.py - Python cleaning script
- clean_data.csv - Will be created after running script

## Cleaning Rules (Swati Madam Approved)
1. Missing Date = Set aside, do NOT guess
2. Missing APMC Price = Set aside, do NOT guess
3. Missing Farmer Code = Match by Mobile Number only, NEVER by Name
4. Duplicate Rows = Remove
5. Price Difference = Show in Amount + Percentage
6. Payment Delay = Payment Date - Purchase Date
7. Payment within 7 days

## How To Run
pip install pandas
python cleaning.py

## Output
- clean_data.csv - Cleaned data
- set_aside_missing_date.csv - Rows with missing date
- set_aside_missing_apmc.csv - Rows with missing APMC price

## Author
Ramalaxmi - SPOC, Team 2
