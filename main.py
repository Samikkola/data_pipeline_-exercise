import data_pipeline._1_reading_data as rd
import data_pipeline._2_1_cleaning_data as cd
import data_pipeline._2_2_modify_data as md 
import data_pipeline._3_save_data as sd
import data_pipeline._4_visualize_data as vd

#Data pipeline can be run with python main.py command in root folder
#This also runs the Dash application in localhost
def main():
    ## 1.GET THE DATA
    results  = rd.read_data(rd.fifa_results_path)
    penalty = rd.read_data(rd.penalty_kick_path)
    decision = rd.read_data(rd.decision_path)

    ## 2.1 CLEAN THE DATA
    cleaned_results, cleaned_penalty, cleaned_decision = cd.clean_data(results, penalty, decision)

    #print(cleaned_results.head())
    #print(cleaned_penalty.head())
    #print(cleaned_decision.head())

    ## 2.2 MODIFY THE DATA
    decision_with_penalties = md.add_winner_column(cleaned_penalty, cleaned_decision)
    winning_percentage = md.calculate_winning_percent(decision_with_penalties)
    #print(decision_with_penalties.info())
    #print(winning_percentage.info())

    ## 3.SAVE THE DATA TO DB
    sd.save_to_db(decision_with_penalties,"decision_with_penalties" )
    sd.save_to_db(winning_percentage, "country_win_percentage")
    sd.save_to_db(cleaned_results, "scorers")

    ## 4.VISUALIZE THE DATA
    app = vd.visualize_with_dash()
    app.run(debug=True ,use_reloader=False) #use_reloader to stop code from runnig multiple times

if __name__ == "__main__":
    main()