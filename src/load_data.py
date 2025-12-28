import csv
import pandas as pd
def load_data():
    df = pd.read_csv("data\AQI.csv",low_memory=False)
    return df

