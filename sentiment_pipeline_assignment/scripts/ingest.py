# Reads the data from the file in chunks and returns a list of Dictionaries which are converted to a dataframe in the main.py
# The chunks simulate the streaming of data.
# Contains error handling if the file does not exist.

import json
import os
import pandas as pd

def ingestData(file_path): #This function is no longer used in main.py as the chunks function is used instead. This is the more efficient way to read the small sample data.
    data = []
    if os.path.exists(file_path): #Uses exists function to check if the file exists, if it does it is loaded into a dataframe
        with open(file_path, 'r') as f:
    
            for line in f:
                data.append(json.loads(line.strip())) #loads the data into a list of dictionaries.

            df = pd.DataFrame(data) #Data frame allows for better formatting of the data. Without this the data would be a list of dictionaries.
            return df
    else:
        print('File does not exist')
        return None

def readChunks(file_path, chunk_size=10): #This function is used to read the data from the file in chunks. It is more efficient than the ingestData function for large files as it does not load the entire file into memory. It is used in the main.py
    if os.path.exists(file_path): #uses exists function to check if the file exists, if it does it is loaded and split into chunks
        with open(file_path, 'r') as f:
            lines = f.readlines()

            total_chunks = (len(lines) + chunk_size - 1) // chunk_size
            print(f"Processing {len(lines)} lines in {total_chunks} chunks of {chunk_size}")

            for i in range(0, len(lines), chunk_size):
                chunk = lines[i:i+chunk_size]
                yield [json.loads(line.strip()) for line in chunk]
    else:
        print('File does not exist')
        return None 
