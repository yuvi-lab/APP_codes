import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("weather.csv")

# Display data
print("WEATHER DATA:")
print(df)

# Calculate temperature statistics
avg_temp = df["Temperature"].mean()
max_temp = df["Temperature"].max()
min_temp = df["Temperature"].min()

print("\nAverage Temperature:", avg_temp)
print("Maximum Temperature:", max_temp)
print("Minimum Temperature:", min_temp)

# Find day with highest temperature
hottest_day = df.loc[df["Temperature"].idxmax()]

print("\nDay with Highest Temperature:")
print("Date:", hottest_day["Date"])
print("Temperature:", hottest_day["Temperature"])

# 1. Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Date"], df["Temperature"], marker="o")
plt.title("Daily Temperature Changes")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Temperature"], bins=5, edgecolor="black")
plt.title("Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 3. Scatter Plot
plt.figure(figsize=(8, 5))
plt.scatter(df["Humidity"], df["Temperature"])
plt.title("Humidity vs Temperature")
plt.xlabel("Humidity (%)")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()
