import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("bank-full.csv", sep=';')

job_counts = data['job'].value_counts()

job_counts.plot(kind='bar')

plt.title("Job Distribution")
plt.xlabel("Job")
plt.ylabel("Count")

plt.show()