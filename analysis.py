import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine, text
from pathlib import Path
import warnings
warnings.filterwarnings("ignore")
plt.style.use("seaborn-v0_8-whitegrid")
OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)
eng = create_engine("mysql+pymysql://analytics:analytics123@localhost/bank_analytics")
def q(s): return pd.read_sql(text(s), eng)
def save(n): plt.tight_layout(); plt.savefig(OUT/f"{n}.png",dpi=140,bbox_inches="tight"); plt.close(); print(f"  📊 {n}.png")

def main():
    print("🚀 Bank Transaction Analytics")
    print("\n=== KPIs ===")
    k = q("""SELECT COUNT(*) total_txns, COUNT(DISTINCT account_id) active_accounts,
             ROUND(SUM(CASE WHEN txn_type IN ('Deposit','Transfer_In','Interest') THEN amount ELSE 0 END),2) total_inflow,
             ROUND(SUM(CASE WHEN txn_type IN ('Withdrawal','Transfer_Out','Payment') THEN amount ELSE 0 END),2) total_outflow,
             ROUND(AVG(amount),2) avg_txn_value FROM transactions""")
    print(k.T); k.to_csv(OUT/"kpis.csv",index=False)
    
    print("\n=== Category Spending ===")
    cat = q("""SELECT category, COUNT(*) cnt, ROUND(SUM(amount),2) total
               FROM transactions WHERE txn_type IN ('Payment','Withdrawal') GROUP BY category ORDER BY total DESC""")
    print(cat.to_string(index=False))
    plt.figure(figsize=(10,6)); sns.barplot(data=cat,y="category",x="total",palette="rocket")
    plt.title("Spending by Category"); plt.xlabel("Total Amount (₹)"); save("01_category_spending")
    
    print("\n=== Monthly Trend ===")
    mon = q("""SELECT DATE_FORMAT(txn_date,'%Y-%m') m, COUNT(*) txns,
               ROUND(SUM(CASE WHEN txn_type IN ('Deposit','Transfer_In') THEN amount ELSE 0 END),2) inflow,
               ROUND(SUM(CASE WHEN txn_type IN ('Withdrawal','Payment','Transfer_Out') THEN amount ELSE 0 END),2) outflow
               FROM transactions GROUP BY DATE_FORMAT(txn_date,'%Y-%m') ORDER BY m""")
    fig,ax=plt.subplots(figsize=(13,5)); ax.plot(mon["m"],mon["inflow"],label="Inflow",marker="o")
    ax.plot(mon["m"],mon["outflow"],label="Outflow",marker="s"); ax.tick_params(axis='x',rotation=45)
    ax.set_title("Monthly Inflow vs Outflow"); ax.legend(); save("02_monthly_flow")
    
    print("\n=== Channel Analysis ===")
    ch = q("""SELECT channel, COUNT(*) cnt, ROUND(SUM(amount),2) vol FROM transactions GROUP BY channel ORDER BY cnt DESC""")
    print(ch.to_string(index=False))
    plt.figure(figsize=(9,5)); sns.barplot(data=ch,x="channel",y="cnt",palette="mako"); plt.title("Transactions by Channel"); save("03_channels")
    
    print("\n=== Txn Type Distribution ===")
    tt = q("""SELECT txn_type, COUNT(*) cnt FROM transactions GROUP BY txn_type""")
    plt.figure(figsize=(8,5)); plt.pie(tt["cnt"],labels=tt["txn_type"],autopct="%1.1f%%",startangle=90); plt.title("Transaction Types"); save("04_txn_types")
    
    print("\n=== Top Customers by Activity ===")
    top = q("""SELECT c.customer_id, CONCAT(c.first_name,' ',c.last_name) name, c.city, COUNT(t.txn_id) txns,
               ROUND(SUM(t.amount),2) volume FROM customers c
               JOIN accounts a ON c.customer_id=a.customer_id JOIN transactions t ON a.account_id=t.account_id
               GROUP BY c.customer_id,c.first_name,c.last_name,c.city ORDER BY volume DESC LIMIT 12""")
    print(top.to_string(index=False)); top.to_csv(OUT/"top_customers.csv",index=False)
    
    print("\n=== Hourly Pattern ===")
    hr = q("""SELECT HOUR(txn_date) h, COUNT(*) cnt FROM transactions GROUP BY HOUR(txn_date) ORDER BY h""")
    plt.figure(figsize=(11,4)); sns.lineplot(data=hr,x="h",y="cnt",marker="o",color="#2980B9"); plt.title("Transactions by Hour"); plt.xticks(range(24)); save("05_hourly")
    
    print(f"\n✅ Complete → {OUT}/")

if __name__=="__main__": main()
