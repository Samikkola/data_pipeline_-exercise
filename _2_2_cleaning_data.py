#TODO:Check and clean the data. Drop data that is too old (100years?). 
#Drop datapoints where something is null or calculate average?
#Do I need all csv files?
#Make one function or separate cleaning functions?

import pandas as pd

#function to contain all data cleaning 
def clean_data(df1, df2, df3):

    #penalty_kick has different date time, to be sure cover all sets and set invalids to NaT
    df1["date"] = pd.to_datetime(df1["date"], errors='coerce')
    df2["date"] = pd.to_datetime(df2["date"], errors='coerce')
    df3["date"] = pd.to_datetime(df3["date"], errors='coerce')

    #string cleaning with helper function
    string_cleaner(df1)
    string_cleaner(df2)
    string_cleaner(df3)

    



#helper function to clean string columns
def string_cleaner(s):
    if isinstance(s, str):
        s = s.strip()
        s = " ".join(s.split())
        s = s.title()
    return s