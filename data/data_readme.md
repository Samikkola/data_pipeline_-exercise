

This is a README file to describe the files in /data folder to help understand the data, its purpose and its dimensions. 
Data was downloaded from Kaggle: https://www.kaggle.com/datasets/zeesolver/fifa-results/data
Data is about football games and their results

## decision.csv
This file contains final results of the game, containing following datacolumns:

Rows and Columns: (44353, 9)
 #   Column      Non-Null Count  Dtype
---  ------      --------------  -----
 0   date        44353 non-null  object
 1   home_team   44353 non-null  object
 2   away_team   44353 non-null  object
 3   home_score  44353 non-null  int64
 4   away_score  44353 non-null  int64
 5   tournament  44353 non-null  object
 6   city        44353 non-null  object
 7   country     44353 non-null  object
 8   neutral     44353 non-null  bool


## fifa_results
This file contains every scoring event in a game with following datacolumns:

Rows and Columns: (41008, 8)
 #   Column     Non-Null Count  Dtype
---  ------     --------------  -----
 0   date       41008 non-null  object
 1   home_team  41008 non-null  object
 2   away_team  41008 non-null  object
 3   team       41008 non-null  object
 4   scorer     40959 non-null  object
 5   minute     40750 non-null  float64
 6   own_goal   41008 non-null  bool
 7   penalty    41008 non-null  bool


## penalty_kick.csv
This file contains every penalty kick competition event (after game ended in a tie) with following datacolumns:

 Rows and columns: (547, 4)
 #   Column         Non-Null Count  Dtype
---  ------         --------------  -----
 0   date           547 non-null    object
 1   home_team      547 non-null    object
 2   apponent_team  547 non-null    object
 3   winner         547 non-null    object



