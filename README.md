# Parallel Query Optimization using Multiprocessing

## Description
This project demonstrates how database query execution can be optimized using parallel processing techniques.

## Features
- Sequential query execution
- Parallel query execution using multiprocessing
- Performance comparison
- Result validation

## Query Used
SELECT * FROM orders WHERE amount > 500 AND city = 'Mumbai'

## Technologies
- Python
- Pandas
- Multiprocessing

## How to Run

1. Generate dataset:
   python generate_data.py

2. Run project:
   python main.py