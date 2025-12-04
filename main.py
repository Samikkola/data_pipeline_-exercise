import _1_reading_data as rd
import _2_1_cleaning_data as cd
import _3_save_data as sd
from _2_2_modify_data import fuse_penalties, calculate_winning_percent

#Get the data
results  = rd.read_data(rd.fifa_results_path)
penalty = rd.read_data(rd.penalty_kick_path)
decision = rd.read_data(rd.decision_path)

#Clean tha data
cleaned_results, cleaned_penalty, cleaned_decision = cd.clean_data(results, penalty, decision)

#print(cleaned_results.head())
#print(cleaned_penalty.head())
#print(cleaned_decision.head())

decision_with_penalties = fuse_penalties(cleaned_penalty, cleaned_decision)


print(decision_with_penalties.info())
sd.save_decision(decision_with_penalties)

winning_percentage = calculate_winning_percent(decision_with_penalties)
sd.save_percentage(winning_percentage)