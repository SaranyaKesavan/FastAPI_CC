
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine



db_url = "postgresql://postgres:saranya@localhost:5432/test001"

# db_url = "postgresql://<username>:<password>@<hostname>:<port>/<databasename>"

engine = create_engine(db_url)
session = sessionmaker(autocommit=False, 
                            autoflush=False, 
                            bind=engine)