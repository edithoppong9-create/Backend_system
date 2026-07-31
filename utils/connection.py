from sqlalchemy import create_engine, Column, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy.engine import URL
from uuid import uuid4
from dotenv import load_dotenv
import os
from models.base_model import Base
from models.students_model import Students
from models.laptops_model import Laptops

load_dotenv() #load all environmental variables


#building connection sring (db_type+driver://username:paawd@localhost:3306/db_name)
connection_str = os.environ.get("DATABASE_URL")
connection_str = URL.create(
drivername=os.environ["DB_TYPE"],
username=os.environ["DB_USER"],
password=os.environ["DB_PASSWORD"],
host=os.environ["DB_HOST"],
port=int(os.environ["DB_PORT"]),
database=os.environ["DB_NAME"],)


connection_string = URL.create(
    "mysql+mysqlconnector",
   username="edith",
  password="Faculty01@",
    host="localhost",
    port=3306,
   database="Tech4Girls"
 )


# creating an instances of the engine from create_engine
engine = create_engine(connection_str, pool_pre_ping=True)
SessionFactory = sessionmaker(bind=engine) # configurations for session
db_session = SessionFactory() #actual session


try:
    with engine.connect() as connection:
        print("Sucessfully connected to database")
        connection.close()
except Exception as e :
    print(f"Failed to connect to the database: {e}")
    raise e   


Base.metadata.create_all(engine)    
