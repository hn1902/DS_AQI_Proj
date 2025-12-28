import pandas as pd
from src.load_data import load_data
from src.preprocess import preprocess_data
from src.train_model import train_model
from src.evaluate import evaluate_model
df = load_data()
x,y = preprocess_data(df)
model,X_test,Y_test = train_model(x,y)
evaluate_model(model,X_test,Y_test)


