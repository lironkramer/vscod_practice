import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")
print(len(df))
print(df["Fare"].mean())
print(df["Age"].mean())

df["Fare"].plot.hist()
plt.title("Ticket fares")
plt.xlabel("Fare")
plt.savefig("fare_hist_py.png", dpi=300)