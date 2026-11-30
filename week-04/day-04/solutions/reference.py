import pandas as pd
def clean_tickets(frame):
    out=frame.copy()
    out['category']=out['category'].astype('string').str.strip().str.lower()
    out['minutes']=pd.to_numeric(out['minutes'],errors='coerce')
    return out.dropna(subset=['category','minutes']).loc[lambda x:x['minutes']>=0]
