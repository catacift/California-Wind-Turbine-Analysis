
import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# CALIFORNIA WIND TURBINE ANALYSIS
# Official source: USGS USWTDB
# ==========================================

BASE_URL = "https://energy.usgs.gov/api/uswtdb/v1/turbines"

OUTPUT_DIR = Path("data")
CHART_DIR = Path("visualizations")

OUTPUT_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


def download_wind_data():
        print("Downloading official USGS data...")

        params = {
            "t_state": "eq.CA",
            "select": (
                "case_id,t_state,t_county,p_name,p_year,"
                "p_cap,t_manu,t_model,t_cap,t_hh,"
                "t_rd,t_ttlh,xlong,ylat"
            )
        }

        response = requests.get(
            BASE_URL,
            params=params,
            timeout=120
        )

        response.raise_for_status()

        records = response.json()

        if not records:
            raise ValueError("No California turbine records found.")

        df = pd.DataFrame(records)

        print("Records downloaded:", len(df))

        return df

def clean_data(df):
    print("Columnas recibidas:")
    print(df.columns.tolist())

    print("Primeros registros:")
    print(df.head())
    numeric_columns = [
        "p_year", "p_cap", "t_cap",
        "t_hh", "t_rd", "t_ttlh",
        "xlong", "ylat"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    df = df.drop_duplicates(subset="case_id").copy()

    # Convert rated capacity from kW to MW
    df["rated_capacity_mw"] = df["t_cap"] / 1000

    df.to_csv(
        OUTPUT_DIR / "california_wind_turbines.csv",
        index=False
    )

    return df


def create_visualizations(df):

    # 1. Turbine installations by year
    yearly = (
        df.dropna(subset=["p_year"])
        .groupby("p_year")
        .size()
    )

    plt.figure(figsize=(12, 6))
    yearly.plot(kind="bar")
    plt.title("Wind Turbine Installations by Year - California")
    plt.xlabel("Installation Year")
    plt.ylabel("Number of Turbines")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "turbines_by_year.png", dpi=300)
    plt.close()

    # 2. Installed capacity by county
    county = (
        df.dropna(subset=["t_county", "rated_capacity_mw"])
        .groupby("t_county")["rated_capacity_mw"]
        .sum()
        .sort_values(ascending=False)
        .head(15)
    )

    plt.figure(figsize=(12, 7))
    county.sort_values().plot(kind="barh")
    plt.title("Installed Turbine Capacity by County")
    plt.xlabel("Summed Turbine Rated Capacity (MW)")
    plt.ylabel("County")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "capacity_by_county.png", dpi=300)
    plt.close()

    # 3. Turbine capacity distribution
    capacity = df.dropna(subset=["rated_capacity_mw"])

    plt.figure(figsize=(10, 6))
    sns.histplot(
        data=capacity,
        x="rated_capacity_mw",
        bins=30,
        kde=True
    )
    plt.title("Wind Turbine Capacity Distribution")
    plt.xlabel("Rated Capacity (MW)")
    plt.ylabel("Number of Turbines")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "capacity_distribution.png", dpi=300)
    plt.close()

    # 4. Rotor diameter vs rated capacity
    relation = df.dropna(
        subset=["t_rd", "rated_capacity_mw"]
    )

    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        data=relation,
        x="t_rd",
        y="rated_capacity_mw",
        alpha=0.6
    )
    plt.title("Rotor Diameter vs Turbine Capacity")
    plt.xlabel("Rotor Diameter (m)")
    plt.ylabel("Rated Capacity (MW)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "rotor_vs_capacity.png", dpi=300)
    plt.close()

    # 5. Geographic distribution
    locations = df.dropna(subset=["xlong", "ylat"])

    plt.figure(figsize=(10, 9))
    plt.scatter(
        locations["xlong"],
        locations["ylat"],
        s=5,
        alpha=0.5
    )
    plt.title("Geographic Distribution of California Wind Turbines")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "turbine_locations.png", dpi=300)
    plt.close()

    # 6. Average hub height by installation year
    height = df.dropna(subset=["p_year", "t_hh"])

    height_by_year = (
        height.groupby("p_year")["t_hh"]
        .mean()
    )

    plt.figure(figsize=(12, 6))
    height_by_year.plot(marker="o")
    plt.title("Average Hub Height by Installation Year")
    plt.xlabel("Installation Year")
    plt.ylabel("Average Hub Height (m)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "hub_height_by_year.png", dpi=300)
    plt.close()


def main():

    df = download_wind_data()
    print("Download result:", type(df))
    df = clean_data(df)

    print("\nDATASET OVERVIEW")
    print("=" * 50)
    print("Total turbine records:", len(df))
    print(df.head())
    print("Number of counties:", df["t_county"].nunique())
    print(
        "Total rated capacity (MW):",
        round(df["rated_capacity_mw"].sum(), 2)
    )

    print("\nTop 10 manufacturers:")
    print(df["t_manu"].value_counts().head(10))

    print("\nMissing values:")
    print(df.isnull().sum())

    create_visualizations(df)

    print("\nAnalysis completed successfully!")
    print("Data folder:", OUTPUT_DIR.resolve())
    print("Charts folder:", CHART_DIR.resolve())


if __name__ == "__main__":
    main()
