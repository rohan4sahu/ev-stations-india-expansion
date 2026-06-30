import pandas as pd
import unicodedata


def normalize_city_names(df):
    df["city"] = (
        df["city"]
        .astype(str)
        .apply(
            lambda x: unicodedata.normalize("NFKD", x)
            .encode("ascii", "ignore")
            .decode("ascii")
        )
        .str.strip()
        .str.title()
    )

    city_mapping = {
        "New Delhi": "Delhi",
        "Bengaluru": "Bangalore",
        "Banglore": "Bangalore",
        "Gurgaon": "Gurugram",
        "Hyderbad": "Hyderabad",
        "Calicut": "Kozhikode",
        "Trivandrum": "Thiruvananthapuram",
        "Vishakhapatnam": "Visakhapatnam",
    }

    df["city"] = df["city"].replace(city_mapping)

    return df


def load_ev_data(path):
    df = pd.read_csv(path)

    # Keep only required columns
    df = df[
        ["name", "state", "city", "lattitude", "longitude", "type"]
    ]

    df = df.dropna(subset=["city", "lattitude", "longitude"])

    df = normalize_city_names(df)

    df = df.drop_duplicates()

    return df


def load_city_data(path):
    df = pd.read_csv(path)

    # Required columns for analysis
    df = df[
        ["city", "lat", "lng", "population"]
    ]

    df = df.dropna()

    # Focus on major cities
    df = df[df["population"] >= 500000]

    df = normalize_city_names(df)

    df = df.drop_duplicates(subset="city")

    df = df.sort_values("population", ascending=False)

    return df