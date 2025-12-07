#TODO: Save data into a database (sqlalchemy, ORM, alembic?)

from sqlalchemy import create_engine
from config import DATABASE_URL
import pandas as pd

def save_to_db(df : pd.DataFrame, table_name : str ):
    engine = create_engine(DATABASE_URL)
    df.to_sql(table_name, engine, if_exists="replace", index=False)