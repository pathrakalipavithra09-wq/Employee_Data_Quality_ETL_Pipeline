# Employee Data Quality & ETL Validation Pipeline

## Project Overview
This project demonstrates an end-to-end ETL pipeline using Python, Pandas, and MySQL.

The pipeline extracts employee data from a CSV file, performs data cleaning and transformations, and loads the processed data into a MySQL database.

## ETL Workflow

### Extract
- Read employee data from CSV file using Pandas

### Transform
- Handle missing/null values
- Convert date formats
- Convert login time format
- Prepare data for MySQL loading

### Load
- Create MySQL target table
- Insert transformed records into MySQL
- Retrieve and validate loaded data
- Perform SQL update operations

## Challenges Fixed

### NULL Handling Issue
Problem:
Pandas NaN values caused errors during MySQL insertion.

Solution:
Converted NaN values into Python None values before loading.

### Date Format Issue
Problem:
Different date formats existed in source data.

Solution:
Standardized dates using Pandas datetime conversion.

### Time Conversion Issue
Problem:
AM/PM time format was incompatible with MySQL TIME datatype.

Solution:
Converted values into 24-hour format.

## Technologies Used
- Python
- Pandas
- NumPy
- MySQL
- SQL
- ETL Testing

## Skills Demonstrated
- Data Extraction
- Data Transformation
- Data Loading
- Source to Target Validation
- Data Quality Testing