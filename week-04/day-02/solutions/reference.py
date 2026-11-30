import pandas as pd
from io import StringIO
def load_tickets(text):
    return pd.read_csv(StringIO(text), dtype={'id':'string'})
