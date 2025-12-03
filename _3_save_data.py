#TODO: Save data into a database (sqlalchemy, ORM, alembic?)

from sqlalchemy import create_engine
from config import DATABASE_URL

def save_data(data):    #TODO: Fix date in database
    
    engine = create_engine(DATABASE_URL)
    data.to_sql("decision_with_penalties", engine, if_exists="append", index=False)
