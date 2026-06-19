import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("bank-full.csv", sep=';')

plt.hist(data['age'], bins=20)

plt.title("Age Distribution of Bank Customers")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.show() 