

# Dataset Description (/data)

This README describes the files located in the `/data` folder to help understand the data, its purpose, and its structure.

- **Source:** https://www.kaggle.com/datasets/zeesolver/fifa-results/data  
- **Description:** The dataset contains information about football (soccer) matches and their results.

---

## 📄 decision.csv

This file contains the **final results of each game**.

- **Shape:** 44,353 rows × 9 columns

### Columns

| # | Column      | Non-Null Count | Data Type |
|--|-------------|---------------|----------|
| 0 | date        | 44,353        | object   |
| 1 | home_team   | 44,353        | object   |
| 2 | away_team   | 44,353        | object   |
| 3 | home_score  | 44,353        | int64    |
| 4 | away_score  | 44,353        | int64    |
| 5 | tournament  | 44,353        | object   |
| 6 | city        | 44,353        | object   |
| 7 | country     | 44,353        | object   |
| 8 | neutral     | 44,353        | bool     |

---

## 📄 fifa_results.csv

This file contains **every scoring event in each game**.

- **Shape:** 41,008 rows × 8 columns

### Columns

| # | Column     | Non-Null Count | Data Type |
|--|------------|---------------|----------|
| 0 | date       | 41,008        | object   |
| 1 | home_team  | 41,008        | object   |
| 2 | away_team  | 41,008        | object   |
| 3 | team       | 41,008        | object   |
| 4 | scorer     | 40,959        | object   |
| 5 | minute     | 40,750        | float64  |
| 6 | own_goal   | 41,008        | bool     |
| 7 | penalty    | 41,008        | bool     |

---

## 📄 penalty_kick.csv

This file contains **penalty shootout results** (after matches that ended in a tie).

- **Shape:** 547 rows × 4 columns

### Columns

| # | Column         | Non-Null Count | Data Type |
|--|----------------|---------------|----------|
| 0 | date           | 547           | object   |
| 1 | home_team      | 547           | object   |
| 2 | opponent_team  | 547           | object   |
| 3 | winner         | 547           | object   |

---

## 📝 Notes

- `date` is stored as a string (object) and may require conversion to datetime format.
- Some values are missing in:
  - `scorer`
  - `minute`
- `neutral` indicates whether the match was played at a neutral venue.
- `own_goal` and `penalty` describe the type of goal event.

---



