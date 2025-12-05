import _1_reading_data as rd
import _2_1_cleaning_data as cd
import _3_save_data as sd
import _2_2_modify_data as md 

## 1.GET THE DATA
results  = rd.read_data(rd.fifa_results_path)
penalty = rd.read_data(rd.penalty_kick_path)
decision = rd.read_data(rd.decision_path)

## 2.CLEAN THE DATA
cleaned_results, cleaned_penalty, cleaned_decision = cd.clean_data(results, penalty, decision)

#print(cleaned_results.head())
#print(cleaned_penalty.head())
#print(cleaned_decision.head())


## 3.SAVE THE DATA TO DB
decision_with_penalties = md.add_winner_column(cleaned_penalty, cleaned_decision)
#print(decision_with_penalties.info())
sd.save_decision(decision_with_penalties)
winning_percentage = md.calculate_winning_percent(decision_with_penalties)
sd.save_percentage(winning_percentage)

## 4.VISUALIZE THE DATA
#function to bring dash here?