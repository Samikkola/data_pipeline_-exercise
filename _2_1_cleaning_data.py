#TODO:Check and clean the data. 
#Drop data that is too old (100years?). 
#Drop datapoints where something is null or calculate average?
#Do I need all csv files?
#Make one function or separate cleaning functions?

import pandas as pd


#function to contain all data cleaning 
def clean_data(df1 : pd.DataFrame, df2 : pd.DataFrame, df3 : pd.DataFrame):

    #penalty_kick has different date time,also converts to datetime type YYYY-MM-DD
    df1["date"] = pd.to_datetime(df1["date"], errors='coerce')
    df2["date"] = pd.to_datetime(df2["date"], errors='coerce')
    df3["date"] = pd.to_datetime(df3["date"], errors='coerce')

    #convert object to string type for easier handling
    object_to_string(df1)
    object_to_string(df2)
    object_to_string(df3)

    #fixing the spelling in one of the columns (making it match with the others)
    df2 = df2.rename(columns={"apponent_team": "away_team"})

    #print(df1.info())
    #print(df2.info())
    #print(df3.info())

    #string cleaning with helper function
    columns_to_clean_df1 =["home_team","away_team","team","scorer"] #fifa_results
    columns_to_clean_df2 =["home_team","away_team","winner"] #penalty_kick
    columns_to_clean_df3 =["home_team","away_team","home_score","away_score","tournament","city","country"] #decision
    string_cleaner(df1, columns_to_clean_df1)
    string_cleaner(df2, columns_to_clean_df2)
    string_cleaner(df3, columns_to_clean_df3)

    
    #check for missing values

    print("Missing values detected:")
    print(df1.isna().sum())
    print(df2.isna().sum())
    print(df3.isna().sum())
    df1["scorer"] = df1["scorer"].fillna("Unknown")
    print("Missing values in 'scorer' filled with 'Unknown', missing values in 'minute' left as is.")

    print("Duplicate values detected:")
    print(df1.duplicated().sum())
    print(df2.duplicated().sum())
    print(df3.duplicated().sum()) #TODO: How to check this? Compare fifa_results and decisions?
    print("Duplicates found are not really duplicates, just goal scored by same player on the same minute (or the minute is NaN)")

    return df1, df2, df3

    
#helper functions
def object_to_string(df: pd.DataFrame):
    target_cols = df.select_dtypes(include="object").columns
    df[target_cols] = df[target_cols].astype("string")
    return df

def string_cleaner(df : pd.DataFrame, columns : list[str]):

    def clean_string(s):
        if pd.isna(s):
            return s
        s = str(s)
        s = s.strip()
        s = " ".join(s.split())
        s = s.title()
        return s

    for col in columns:     #mapping to apply the cleaning
        if col in df.columns:
            df[col] = df[col].map(clean_string)

    return df