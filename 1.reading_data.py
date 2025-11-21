import pandas as pd

#Datapaths at the moment
#TODO:Move to main?
decision_path = "data/decision.csv"
fifa_results_path= "data/fifa_results.csv"
penalty_kick_path= "data/penalty_kick.csv"

def read_data(csv_path):
    try: 
        df = pd.read_csv(csv_path)     
        print(f"Data readed from {csv_path}") 
        return df
    except Exception as e:
        print("Something went wrong when fetching data!", e)
        return None




