import pandas as pd

def load_data():
    data = pd.read_csv("data/student_data.csv")
    return data

def calculate_average(data):
    data["Average"] = (data["Math"] + data["Science"] + data["English"]) / 3
    return data