import os
from dotenv import load_dotenv

load_dotenv()

OFF_API = os.getenv("OFF_API", "https://world.openfoodfacts.org/cgi/search.pl")
TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", 5))
