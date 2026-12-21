##################################################################################################################
#######  Simple checks for the snake distribution analysis  ###############
#############################################################################################################


#### Requirements:

### ubuntu:
### python3 -m venv ~/.venv (only needed once to create directory)               ### Had to create a virtual environment
###  (source ~/.venv/bin/activate) for ubuntu                                       to get pip packages to install normally
#                                                                                    when using WSL (ubuntu) on VSC
#### pip install pytest


import pytest
from project import (assign_period, load_records, summarise_occupancy, classify_endpoint_status, classify_endpoint_change)


##### Check the decade labels

def test_assign_period():
    assert assign_period(1990) == "1990s"
    assert assign_period(2008) == "2000s"
    assert assign_period(2025) == "2020s"




######### Check CSV loading, cleaning, and error handling
def test_load_records():
    records = load_records("snake_records.csv")
    assert len(records) == 18
    assert list(records["period"].unique()) == ["1990s", "2000s", "2010s", "2020s"]
    assert len(records["period"].unique()) == 4


    with pytest.raises(FileNotFoundError):
        load_records("missing.csv")


###### Check the occupancy counts, including empty decades
def test_summarise_occupancy():
    records = load_records("snake_records.csv")
  
    
    occupancy = summarise_occupancy(records)
    assert len(occupancy) == 12
    adder_1990s = occupancy[(occupancy["Scientific name"] == "Vipera berus") &
                            (occupancy["period"] == "1990s")].iloc[0]
    assert adder_1990s["record_count"] == 2
    assert adder_1990s["occupied_grid_squares"] == 1


    
###### Check the endpoint categories
def test_classify_endpoint_status():
    assert classify_endpoint_status(1, 1) == "Repeated endpoint presence"
    assert classify_endpoint_status(1, 0) == "Apparent loss"
    assert classify_endpoint_status(0, 1) == "Apparent gain"
    assert classify_endpoint_status(0, 0) == "No endpoint record"



##### Check endpoint changes across grid squares
def test_classify_endpoint_change():
    records = load_records("snake_records.csv")
    endpoints = classify_endpoint_change(records)
    assert len(endpoints) == 6
    assert set(endpoints["endpoint_category"]) == {"Repeated endpoint presence", "Apparent gain"}



