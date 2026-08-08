import pandas as pd
from sqlalchemy import create_engine, text
from pathlib import Path

DATA = Path(__file__).parent / "data"
SCHEMA = Path(__file__).parent / "sql" / "schema.sql"
URL = "mysql+pymysql://analytics:analytics123@localhost/"
DB = "bank_analytics"

def main():
    print("Loading Bank data...")
    eng = create_engine(URL)
    with eng.connect() as c:
        c.execute(text(f"CREATE DATABASE IF NOT EXISTS {DB}"))
        c.commit()
    eng = create_engine(URL+DB)
    with eng.connect() as c:
        sql = open(SCHEMA).read()
        for s in sql.split(";"):
            s=s.strip()
            if s and not s.startswith("--") and not s.upper().startswith("CREATE DATABASE") and not s.upper().startswith("USE"):
                try: c.execute(text(s)); c.commit()
                except: pass
    for t,f in [("customers","customers.csv"),("accounts","accounts.csv"),("transactions","transactions.csv")]:
        df=pd.read_csv(DATA/f)
        for col in df.columns:
            if "date" in col.lower(): df[col]=pd.to_datetime(df[col],errors="coerce")
        df.to_sql(t,eng,if_exists="append",index=False,method="multi",chunksize=500)
        print(f"  {t}: {len(df)}")
    print("✅ Loaded")

if __name__=="__main__": main()
