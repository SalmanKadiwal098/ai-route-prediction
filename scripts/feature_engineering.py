import pandas as pd

df = pd.read_csv("data/raw/trips.csv")

df["date"] = pd.to_datetime(df["date"])

df["day_of_week"] = df["date"].dt.day_name()

df["month"] = df["date"].dt.month

df["weekend"] = (
    df["date"]
    .dt
    .weekday >= 5
).astype(int)

df["hour"] = (
    pd.to_datetime(
        df["visit_time"]
    )
    .dt
    .hour
)

df["route_score"] = (
    100
    -
    (
        df["visit_duration"]
        * 0.5
    )
)

df.to_csv(
    "data/processed/features.csv",
    index=False
)

print(
    "Features created successfully"
)