#TODO: Save data into a database (sqlalchemy, ORM, alembic?)

from sqlalchemy import create_engine
from config import DATABASE_URL

#TODO make these into one abstract function
def save_decision(data):    #TODO: Fix date in database
    
    engine = create_engine(DATABASE_URL)
    data.to_sql("decision_with_penalties", engine, if_exists="replace", index=False)

def save_percentage(data):

    engine = create_engine(DATABASE_URL)
    data.to_sql("country_win_percentage", engine, if_exists="replace", index=False)