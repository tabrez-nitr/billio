from sqlalchmey import  create_engine 
from sqlaclchemy.orm import sessionmaker 
from app.core.config import settings 

# engine is the connection we make to link with the db 

engine = create_engine(settings.DATABASE_URL)
 
# to communicate with the db we need sessionmaker 

sessionLocal = sessionmaker(autocommit=False , autoflush= False , bind= engine)


# create function to access db 

#  yeild gives the oppurtunity to pause and play the fucntion 


def get_db():
    db = sessionLocal()
    try :
        yield db 
    finally : 
        db.close()
