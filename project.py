import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read CSV
df = pd.read_csv(r"C:\Users\Rao\Downloads\Waalmart.csv")

print(df)

# Bar chart
plt.bar(df['Date'], df['Weekly_Sales'], color='yellow')
plt.grid(True)
plt.title("Walmart")
plt.xlabel("Date")
plt.ylabel("Weekly Sales")
plt.show()

# Group data
groupby = df.groupby('Area')['Temperature'].sum()

# Pie chart
plt.figure(figsize=(6, 6))
plt.pie(groupby, labels=groupby.index, autopct='%1.1f%%')
plt.title("Statistics")
plt.show()

#Histogram
plt.hist(df['Temperature'],bins=5, color='pink')
plt.title("Histogram")
plt.xlabel("Temperature")
plt.ylabel("Frequency")
plt.show()

#Line Graph
plt.plot(df['CPI'],color='red')
plt.title("Line graph")
plt.xlabel("Index")
plt.ylabel("CPI")
plt.grid(True)
plt.show()