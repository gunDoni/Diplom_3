import os
from dotenv import load_dotenv


load_dotenv()

BASE_URL = "https://stellarburgers.education-services.ru"

EMAIL = os.getenv("STELLAR_BURGERS_EMAIL")
PASSWORD = os.getenv("STELLAR_BURGERS_PASSWORD")