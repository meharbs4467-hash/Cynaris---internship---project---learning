
import pandas as pd
from pathlib import Path

# Get the folder where this Python file is saved
folder = Path(__file__).resolve().parent

# Load the original dataset
df = pd.read_csv(
    r"C:\Users\HP\Desktop\Indian_Stock_Market_5_Year_Data\indian_stocks_all_history.csv",
    nrows=20000
)

# Clean the dataset
df["date"] = pd.to_datetime(df["date"])
df = df.drop_duplicates()
df = df.dropna(subset=["ticker", "date", "close"])

# Save CSV in the same folder as this Python file
output_path = folder / "looker_studio_data.csv"
df.to_csv(output_path, index=False)

print("Dataset prepared successfully!")
print("Saved at:", output_path)
print("Shape:", df.shape)
print(df.head())