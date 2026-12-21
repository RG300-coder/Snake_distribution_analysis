######  Summarise changes in recorded British snake distribution using synthetic data based on real NBN Atlas data formats


### Why this project?:


This project was developed in order to streamline and automate many aspects of data processing that were undertaken during a MSc dissertation involing analysis of snake distributions in Great Britain. The filtering was done manually within `QGIS` and `ArcGIS` which was very time consuming and repitive and the records categorisations were done in `RStudio`, which was more reproducable but time consuming to move data files between programmes. The reasoning was to create reusable/reproducable pipelines and scripts that could speed up and automate data processing in future projects. With a likely workflow being `Python` for raw data filtering and categorisation → `QGIS` or `ArcGIS` for spatial analysis and visualisation → `RStudio` for statistical data analysis.


### Project description:

British Snake Distribution Analysis is a command-line `Python` program that summarises changes in recorded snake distributions across Great Britain. It is based on the type of occurrence data available through the `NBN Atlas`. The included `snake_records.csv` is a synthetic example dataset, not a set of genuine wildlife observations, due to `NBN` licensing considerations. Its purpose is to demonstrate how the program processes and summarises species records and is based on the format on real `NBN atlas` records. The program actaully works with real `NBN atlas` records too.

Each input record contains three fields: `Scientific name`, `Year` and `OSGR 10km`. The final field identifies a 10km British National Grid square in which the observation was recorded. The program processes records dated from 1990 through 2025 and assigns them to four periods (1990s, 2000s, 2010s and 2020s).

The program creates two CSV outputs. `occupancy_summary.csv` reports the number of records and the number of distinct grid squares with records for each species and decade, including periods with zero records. `endpoint_changes.csv` compares records from the 1990s and 2020s for each species grid-square combination found in the input. Finally, it assigns recorded squares to one of four labels repeated endpoint presence, apparent loss, apparent gain or no endpoint record. The last category applies when a species was recorded in a square only during the intermediate decades.



### Project files

- `project.py` contains the main program, data preparation, decade assignment, occupancy summaries and endpoint classifications. Its `main()` function reads the input filename from the command line and saves the two output files.
- `test_project.py` contains pytest tests for the supporting functions, including decade assignment, CSV loading, occupancy summaries and endpoint classifications.
- `snake_records.csv` is a small fictional input dataset featuring grass snake (*Natrix helvetica*), adder (*Vipera berus*) and smooth snake (*Coronella austriaca*) based on the format of real NBN atlas records.
- `requirements.txt` lists the `Python` packages needed to install and test the project.
- `README.md` explains the purpose, operation and limitations of the project.


### Installation and use

Get requirement:

pip install -r requirements.txt


Run the program using the included example:


python (or python3) project.py snake_records.csv


The program prints the number of records analysed and saves `occupancy_summary.csv` and `endpoint_changes.csv` in the current working directory. 

To run the  test script:

pytest test_project.py




## Design choices



I used `pandas` in my final project because the input and outputs are tables, and its DataFrame operations make it much simpler to filter records and count unique grid squares. Furthermore, i wanted to develop my skills using this library as is it widely used in biological data analyses. I was therefore able to transfer Python concepts directly and use panda library alternatives to simplify working with CSV data in some cases. Instead of using `csv.DictReader()` to read records, I used `pd.read_csv()`, which loads the data into a DataFrame. `Pandas` methods such as `dropna()` and `drop_duplicates()` replaced the need to manually check and remove incomplete or duplicate records using loops and conditional statements. I also used `nunique()` instead of `len(set())` to count unique grid squares, and `to_csv()` instead of `csv.DictWriter()` to save the results.


I separated the analysis into functions so that decade assignment, data loading and the two summaries can be tested independently. I chose CSV outputs rather than a graphical interface because the aim is to automate a reproducible data-processing workflow, and the results would be intended to be further analysed in a program such as `RStudio` or visualised in a GIS spatial analysis program such as `QGIS` or `ArcGIS`.

The program removes records without a grid-square reference, because those records cannot contribute to the spatial summaries. It checks for the required columns and rejects empty inputs or missing species names in retained records. It also removes duplicate rows and excludes records outside the study period. The program assumes the remaining species names and grid references are correctly formatted, as formatting is very consistent in real `NBN` records, and also that years can be converted to integers.
