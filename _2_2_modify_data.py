#TODO:Modify tha data? Combine the data sets as one, calculate new values etc..
#Could be fused with cleaning_data.py module
#Winner column for decision df?

import pandas as pd

#combining the penaltykick data to decicion dataframe
def fuse_penalties(penalties : pd.DataFrame, decision : pd.DataFrame):


    df = decision.merge(
        penalties[["date", "home_team", "away_team", "winner"]],
        on=["date", "home_team", "away_team"],
        how="left"
    )
    
    #adds a boolean column 
    df["decided_by_penalties"] = df["winner"].notna()
    
    def compute_final_winner(row):
        # winner from penalties file
        if pd.notna(row["winner"]):
            return row["winner"]

        # normal time winner
        if row["home_score"] > row["away_score"]:
            return row["home_team"]
        elif row["away_score"] > row["home_score"]:
            return row["away_team"]
        else:
            return None  # tie without penalties to decide winner

    df["winner"] = df.apply(compute_final_winner, axis=1)

    return df


def calculate_winning_percent(df : pd.DataFrame):
    return None