from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base




DATABASE_URL = "sqlite:///analytics.db"


## CREATING ENGING 
engine = create_engine(
    DATABASE_URL,
    echo= False,            # set TRUE for SQL logs
    future= True
)



SessionLocal = sessionmaker(
    bind = engine,
    autoflush= False,
    autocommit = False
)


Base = declarative_base()