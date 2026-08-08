import random
from datetime import datetime, timedelta
from faker import Faker
import pandas as pd
import numpy as np
from pathlib import Path

fake = Faker('en_IN')
Faker.seed(42)
np.random.seed(42)
random.seed(42)
OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)

N_CUST = 2000
N_ACC = 2800
N_TXN = 40000
START = datetime(2023,1,1)
END = datetime(2025,12,31)
CITIES = [("Mumbai","MH"),("Delhi","DL"),("Bengaluru","KA"),("Hyderabad","TS"),("Chennai","TN"),("Pune","MH"),("Kolkata","WB"),("Ahmedabad","GJ")]
CATS = ["Food & Dining","Shopping","Travel","Utilities","Entertainment","Healthcare","Education","Rent","Salary","Investment","Transfer","Others"]

def main():
    print("Generating Bank data...")
    # Customers
    cust = []
    for i in range(1,N_CUST+1):
        city,st = random.choice(CITIES)
        cust.append({"customer_id":i,"first_name":fake.first_name(),"last_name":fake.last_name(),
                     "email":f"cust{i}@bank.com","phone":fake.phone_number(),"city":city,"state":st,
                     "dob":fake.date_of_birth(minimum_age=18,maximum_age=75),
                     "registration_date":fake.date_between(START-timedelta(days=800),END-timedelta(days=60)),
                     "customer_type":np.random.choice(["Savings","Current","Premium"],p=[0.6,0.25,0.15])})
    pd.DataFrame(cust).to_csv(OUT/"customers.csv",index=False)
    print(f"  customers: {N_CUST}")
    
    # Accounts
    acc = []
    for i in range(1,N_ACC+1):
        cid = random.randint(1,N_CUST)
        bal = round(random.uniform(1000,5000000) if random.random()>0.3 else random.uniform(500,50000),2)
        acc.append({"account_id":i,"customer_id":cid,"account_number":f"ACC{100000+i}",
                    "account_type":np.random.choice(["Savings","Current","Fixed Deposit","Salary"],p=[0.5,0.2,0.15,0.15]),
                    "balance":bal,"open_date":fake.date_between(START-timedelta(days=600),END-timedelta(days=30)),
                    "status":np.random.choice(["Active","Dormant","Closed"],p=[0.9,0.07,0.03])})
    pd.DataFrame(acc).to_csv(OUT/"accounts.csv",index=False)
    print(f"  accounts: {N_ACC}")
    
    # Transactions
    txns = []
    for i in range(1,N_TXN+1):
        aid = random.randint(1,N_ACC)
        ttype = np.random.choice(["Deposit","Withdrawal","Transfer_In","Transfer_Out","Payment","Interest"],
                                  p=[0.22,0.20,0.15,0.15,0.25,0.03])
        amt = round(random.uniform(100,50000) if ttype!="Interest" else random.uniform(50,2000),2)
        if ttype in ["Withdrawal","Transfer_Out","Payment"]:
            amt = -amt
        cat = random.choice(CATS) if ttype in ["Payment","Withdrawal"] else ("Salary" if ttype=="Deposit" and random.random()<0.3 else "Transfer")
        day = START + timedelta(days=int(np.random.beta(1.8,1.3)*(END-START).days))
        txns.append({"txn_id":i,"account_id":aid,"txn_date":day.strftime("%Y-%m-%d %H:%M:%S"),
                     "txn_type":ttype,"amount":abs(amt),"balance_after":round(random.uniform(1000,2000000),2),
                     "category":cat,"description":f"{ttype} - {cat}","channel":np.random.choice(
                         ["Branch","ATM","UPI","NetBanking","MobileApp","Card"],p=[0.08,0.12,0.40,0.15,0.18,0.07])})
    pd.DataFrame(txns).to_csv(OUT/"transactions.csv",index=False)
    print(f"  transactions: {N_TXN}")
    print("✅ Done")

if __name__ == "__main__":
    main()
