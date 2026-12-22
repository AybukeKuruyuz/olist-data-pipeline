
import pandas as pd # To import pandas library with an alias pd
from pathlib import Path # To import the Path class from the pathlib module

DATA_DIR = Path("data/raw") #Path("data/raw") is a Path object, data/raw is a relative path of the raw data.
# Path() function turns a relative path into a Path object so that we can work with files and folders instead of dealing with a string (if we do not use Path(), the relative path remains a string)



for file_path in DATA_DIR.glob("*.csv"): # Finds all files ending in .csv in DATA_DIR and assigns their relative paths to file_path one by one
    df = pd.read_csv(file_path) # Reads the data from the CSV file specified by file_path using Pandas and assigns it to the df variable as a DataFrame.

    print(f"\nDataset: {file_path.name}") # Prints the CSV file's name in to the terminal.
    print(f"Rows: {len(df)}") # Prints total number of rows in DataFrame in CSV file.
    print(f"Columns: {len(df.columns)}") # Prints total number of columns in DataFrame in CSV file.
    print(df.dtypes) # Prints every column's data type to the terminal.
    print("----")

    print(df.head()) # Shows first 5 rows of DataFrame
    print(df.isnull().sum())  # Checks every cell for null values and counts them for each column.
    print("----")
    print(df.duplicated().sum()) # Checks duplicate rows and counts them. (It checks whole row.)
    df.info() # Prints general info about DataFrame
    print("----")
    print(df.describe())
    print("_____________")