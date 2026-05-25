import random


def get_route_data():

    return {

        "distance_km":
        round(
            random.uniform(
                5,
                40
            ),
            2
        ),

        "travel_time":
        random.randint(
            15,
            90
        ),

        "traffic":
        random.choice(
            [
                "low",
                "medium",
                "high"
            ]
        )
    }