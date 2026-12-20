import pandas as pd
import matplotlib.pyplot as plt

# 1. Load data
df = pd.read_csv("trips.csv")
print("Rows before cleaning:", len(df))

# 2. Clean data
df["started_at"] = pd.to_datetime(df["started_at"])
df["ended_at"] = pd.to_datetime(df["ended_at"])
df = df.drop_duplicates().dropna(subset=["started_at", "ended_at"])
df["duration_min"] = (df["ended_at"] - df["started_at"]).dt.total_seconds() / 60
df = df[(df["duration_min"] > 1) & (df["duration_min"] < 1440)]
df["hour"] = df["started_at"].dt.hour
df["day"] = df["started_at"].dt.day_name()
print("Rows after cleaning:", len(df))

# 3. Analysis
print("\nAverage ride length (minutes) by rider type:")
print(df.groupby("member_casual")["duration_min"].mean().round(1))

print("\nNumber of rides by rider type:")
print(df["member_casual"].value_counts())

print("\nRides by day of week:")
print(df["day"].value_counts())

print("\nTop 5 start stations:")
print(df["start_station_name"].value_counts().head(5))

print("\nBusiest hour of the day:", df["hour"].value_counts().idxmax())

# 4. Chart
df.groupby("hour").size().plot(kind="bar", title="Rides by hour of day")
plt.xlabel("Hour")
plt.ylabel("Number of rides")
plt.tight_layout()
plt.savefig("rides_by_hour.png")
plt.show()