##################################################################################################################
#######  Summarise changes in recorded British snake distribution using synthetic NBN Atlas data  ###############
#############################################################################################################

### Requirements:

###### ubuntu:
### python3 -m venv ~/.venv (only needed once to create directory)                          ### Had to create a virtual environment
###  (source ~/.venv/bin/activate) for ubuntu                                               to get pip packages to install normally
#                                                                                             when using WSL (ubuntu) on VSC
#### pip install pandas



import sys
import pandas as pd



REQUIRED_COLUMNS = ["Scientific name", "Year", "OSGR 10km"]
PERIODS = ["1990s", "2000s", "2010s", "2020s"]


######## Run the analysis and save the two CSV files
def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: project.py input_csv")
    input_csv = sys.argv[1]

    try:
        records = load_records(input_csv)
    except (FileNotFoundError, ValueError) as e:               ##################### print specific error message and exit
        sys.exit(e)


    occupancy = summarise_occupancy(records)
    endpoints = classify_endpoint_change(records)

    occupancy.to_csv("occupancy_summary.csv", index=False)              ### index=False to prevent numbered row column creation from pandas
    endpoints.to_csv("endpoint_changes.csv", index=False)


    print("Analysed", len(records), "records")
    print("Results saved as occupancy_summary.csv and endpoint_changes.csv")



################### Assign a decade to each record
def assign_period(year):
    if year < 1990 or year > 2025:
        raise ValueError("Years must be between 1990 and 2025")

    decade = int(str(year)[:-1] + "0")

    return str(decade) + "s"


############### Load and prepare the NBN records
def load_records(csv_path):
    records = pd.read_csv(csv_path)

    if records.empty:
        raise ValueError("The input file contains no records")

    for column in REQUIRED_COLUMNS:
        if column not in records.columns:
            raise ValueError("Missing required column: " + column)



################# Remove records without grid references
    records = records.dropna(subset=["OSGR 10km"]).copy()

    for column in ["Scientific name", "OSGR 10km"]:
        records[column] = records[column].astype("string").str.strip()

        if records[column].isna().any() or records[column].eq("").any():
            raise ValueError("Missing values in " + column)



 ################# Check the years and retain the study period
    years = pd.to_numeric(records["Year"])


    records["Year"] = years.astype(int)               ########## pandas function that converts entire column to int
    records = records[records["Year"].between(1990, 2025)].drop_duplicates().copy()

    if records.empty:
        raise ValueError("No records between 1990 and 2025")
    records["period"] = records["Year"].apply(assign_period)

    return records.reset_index(drop=True)


################ Count records and occupied 10km squares for each species and decade
def summarise_occupancy(records):
    rows = []
    species_names = sorted(records["Scientific name"].unique())

    for species in species_names:
        species_records = records[records["Scientific name"] == species
                                  ]
        for period in PERIODS:
            period_records = species_records[species_records["period"] == period]
            rows.append({"Scientific name": species, "period": period,
            "record_count": len(period_records), "occupied_grid_squares": period_records["OSGR 10km"].nunique()})

    return pd.DataFrame(rows)



##################### Identify the endpoint category for a grid square
def classify_endpoint_status(recorded_1990s, recorded_2020s):

    if recorded_1990s and recorded_2020s:
        return "Repeated endpoint presence"
    if recorded_1990s:
        return "Apparent loss"
    if recorded_2020s:
        return "Apparent gain"

    return "No endpoint record"



#### Compare the 1990s and 2020s for every recorded species/grid-square pair
def classify_endpoint_change(records):
    rows = []
    species_names = sorted(records["Scientific name"].unique())

    for species in species_names:
        species_records = records[records["Scientific name"] == species]
        grid_squares = sorted(species_records["OSGR 10km"].unique())

        for square in grid_squares:
            square_records = species_records[species_records["OSGR 10km"] == square]
            periods = set(square_records["period"])
            first = int("1990s" in periods)
            last = int("2020s" in periods)
            rows.append({
                "Scientific name": species, "OSGR 10km": square, "recorded_1990s": first,
                "recorded_2020s": last, "endpoint_category": classify_endpoint_status(first, last)})

    return pd.DataFrame(rows)




if __name__ == "__main__":
    main()
