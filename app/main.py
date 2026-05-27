from utils.loader import load_data
from analyzer import analyze_frequency

data = load_data("../data/frequencies.csv")
analyze_frequency(data)