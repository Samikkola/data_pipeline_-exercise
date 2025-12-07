from sqlalchemy import Column, Date, Integer, String, Boolean, Float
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

class WinPercentage(Base):
    __tablename__ = "country_win_percentage"

    id = Column(Integer, primary_key=True, index=True)
    country = Column(String, nullable=False)
    wins = Column(Integer, nullable=True)
    matches = Column(Integer, nullable=True)
    win_percentage = Column(Float, nullable=True) 

class Scorers(Base):
    __tablename__ = "scorers"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    home_team = Column(String, nullable=False)
    away_team = Column(String, nullable=False)   
    team = Column(String, nullable=False)
    scorer = Column(String, nullable=False)
    minute = Column(Integer, nullable=True) #minute might be null
    own_goal = Column(Boolean, nullable=False)
    penalty = Column(Boolean, nullable=False)