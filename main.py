import _1_reading_data as rd
import _2_2_cleaning_data as cd


results = rd.read_data(rd.fifa_results_path)
penalty = rd.read_data(rd.penalty_kick_path)
decision = rd.read_data(rd.decision_path)

print(results.head())
print(penalty.head())
print(decision.head())

cd.clean_data(results, penalty, decision)

print(results.head())
print(penalty.head())
print(decision.head())

print(results.isna().sum())
print(penalty.isna().sum())
print(decision.isna().sum())  



