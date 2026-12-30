import os
from dotenv import load_dotenv
from pydantic.v1 import BaseSettings

load_dotenv()   #env file eka load krnw

db_name = os.getenv('DB_NAME')                        # env file eke secrects tika variables tikata dgnnw
db_connection = os.getenv('DB_CONNECTION')
db_host = os.getenv('DB_HOST')
db_port = os.getenv('DB_PORT')
db_username = os.getenv('DB_USERNAME')
db_password = os.getenv('DB_PASSWORD')





class Settings(BaseSettings):
    database_url = f"{db_connection}://{db_username}:{db_password}@{db_host}:{db_port}/{db_name}"
    print('db_url ---> ',database_url)

setting = Settings()





