import pandas as pd
from sklearn.preprocessing import LabelEncoder
def preprocess_data(df):
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
    df = df.dropna()
    df = df.drop_duplicates()
    df["date"]=pd.to_datetime(df["date"],dayfirst=True)
    state_le = LabelEncoder()
    area_le = LabelEncoder()
    pp_le = LabelEncoder()
    aqs_le = LabelEncoder()
    df["state"]=state_le.fit_transform(df["state"])
    df["area"]=area_le.fit_transform(df["area"])
    df["prominent_pollutants"]=pp_le.fit_transform(df["prominent_pollutants"])
    df["air_quality_status"]=aqs_le.fit_transform(df["air_quality_status"])
    x = df[["number_of_monitoring_stations","prominent_pollutants"]]
    y = df["air_quality_status"]
    return x,y



