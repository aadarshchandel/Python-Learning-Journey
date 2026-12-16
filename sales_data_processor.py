import csv
import json 
from collections import defaultdict

class SalesRecord:
    def __init__(self,product,quantity,price):
        self.product= product
        self.quantity=quantity
        self.price=price

    @property
    def total(self):
        return self.quantity*self.price
    def __rep__(self):
        return f"salesRecord({self.product},qty={self.quantity},price={self.price})"
def load_sales(filepath):
    records=[]
    with open(filepath,"r",newline="") as f:
        reader=csv.DictReader(f)
        for row_num, row in enumerate(reader, start=1):
            try:
                product = row["product"].strip()
                quantity= int(row["quantity"])
                price=float(row["price"])
                if quantity < 0 or price < 0:
                    raise ValueError("quantity/price cannot be negative")
                records.append(SalesRecord(product,quantity,price))
            except (KeyError, ValueError) as e:
                print(f"Skipping row {row_num}: {e}")
    return records
def summarize(records):
    per_product = defaultdict(lambda: {"quantity": 0, "revenue": 0.0})
    for r in records:
        per_product[r.product]["quantity"] += r.quantity 
        per_product[r.product]["revenue"] +=r.total
    total_revenue = sum(r.total for r in records)
    total_items= sum( r.quantity for r in records)
    best_seller = max(per_product.items(),key=lambda kv: kv[1]["revenue"], default=None)
    return {
        "per_product": dict(per_product),
        "total_revenue": round(total_revenue,2),
        "best_seller": best_seller[0] if best_seller else None,
    }       
def write_report(summary,filepath):
    with open(filepath,"w") as f:
        json.dump(summary,f,indent=4)
        print(f"Report written to {filepath}")
def create_sample_csv(filepath):
    sample_rows = [
        {"product": "Laptop","quantity":"2","price":"55000"},
        {"product": "Mouse","quantity":"5","price":"500"},
        {"product": "Laptop","quantity":"1","price":"55000"},
        {"product": "Keyboard","quantity":"-1","price":"1200"},
        {"product": "Mouse","quantity":"3","price":"500"},
        {"product": "Monitor","quantity":"abc","price":"9000"}
    ]
    with open(filepath,"w",newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["product","quantity","price"])
        writer.writeheader()
        writer.writerows(sample_rows)

if __name__ =="__main__":
    create_sample_csv("sales.csv")
    sales=load_sales("sales.csv")
    print(f"Loaded {len(sales)} valid records")

    summary = summarize(sales)
    print(json.dumps(summary,indent=2))
    write_report(summary,"report.json")