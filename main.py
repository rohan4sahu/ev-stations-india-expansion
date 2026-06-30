from src.clean_data import load_ev_data, load_city_data
from src.analysis import analyze_data, save_results
from src.visualization import create_map


def main():
    ev_df = load_ev_data("data/ev_charging_stations.csv")
    city_df = load_city_data("data/indian_cities.csv")

    result = analyze_data(ev_df, city_df)

    print(result.head(10))

    save_results(result)
    create_map(result)

    print("\nAnalysis completed successfully!")
    print("Files generated in the output folder.")


if __name__ == "__main__":
    main()