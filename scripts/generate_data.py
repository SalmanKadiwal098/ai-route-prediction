import pandas as pd
import random
from faker import Faker

fake = Faker()

drivers = [f"D{i}" for i in range(1,11)]
stores = [f"Store_{i}" for i in range(1,51)]

records=[]

for i in range(1200):

    records.append({

        "driver_id": random.choice(drivers),

        "date":
        fake.date_between(
            start_date="-90d",
            end_date="today"
        ),

        "location":
        random.choice(stores),

        "latitude":
        round(
            random.uniform(
                18.90,
                19.30
            ),
            6
        ),

        "longitude":
        round(
            random.uniform(
                72.70,
                73.00
            ),
            6
        ),

        "visit_time":
        fake.time(),

        "visit_duration":
        random.randint(
            10,
            60
        )

    })

df=pd.DataFrame(records)

df.to_csv(
    "data/raw/trips.csv",
    index=False
)

print(
    "Dataset created successfully"
)