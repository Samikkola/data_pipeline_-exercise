from sqlalchemy import Column, Date, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

#Datatable for decicion_with_penalties -data
class Results(Base):
    __tablename__="decision_with_penalties"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False )
    home_team = Column(String, nullable=False )
    away_team = Column(String, nullable=False )             
    home_score = Column(String, nullable=False )             
    away_score = Column(String, nullable=False )
    tournament = Column(String, nullable=False )            
    city = Column(String, nullable=False )            
    country = Column(String, nullable=False )              
    neutral = Column(Boolean, nullable=False )              
    winner = Column(String, nullable=True ) # winner might be null             
    decided_by_penalties = Column(Boolean, nullable=False ) 