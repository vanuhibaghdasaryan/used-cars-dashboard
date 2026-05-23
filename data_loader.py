from pathlib import Path

import numpy as np
import pandas as pd

DATA_PATH = Path(__file__).parent / "assets" / "Car_sale_ads.csv"


def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. "
            "Place Car_sale_ads.csv inside the assets folder."
        )

    df = pd.read_csv(DATA_PATH)

    eur_to_pln = 4.27
    df["Price_PLN"] = np.where(
        df["Currency"] == "EUR",
        df["Price"] * eur_to_pln,
        df["Price"],
    )

    df["Offer_publication_date"] = pd.to_datetime(
        df["Offer_publication_date"],
        format="%d/%m/%Y",
        errors="coerce",
    )

    df["First_registration_date"] = pd.to_datetime(
        df["First_registration_date"],
        format="%d/%m/%Y",
        errors="coerce",
    )

    lower = df["Price_PLN"].quantile(0.01)
    upper = df["Price_PLN"].quantile(0.99)

    df = df[
        (df["Price_PLN"] >= lower)
        &
        (df["Price_PLN"] <= upper)
        ]
    df = df[(df["Production_year"] >= 1980) & (df["Production_year"] <= 2022)]

    df["Mileage_km"] = df["Mileage_km"].fillna(
        df["Mileage_km"].median()
    )
    df["Power_HP"] = df["Power_HP"].fillna(df["Power_HP"].median())

    return df


df = load_data()
