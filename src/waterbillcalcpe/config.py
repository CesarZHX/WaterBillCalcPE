from os import environ

from dotenv import load_dotenv

load_dotenv()

SEDAPAL_SUPPLY_NUMBER: int = int(environ["SEDAPAL_SUPPLY_NUMBER"])
