
from dotenv import load_dotenv
import os 

load_dotenv()

class Config:
    sql_uri = os.getenv("sql_url")
    SQLALCHEMY_DATABASE_URI = sql_uri
    SQLALCHEMY_TRACK_MODIFICATIONS = False