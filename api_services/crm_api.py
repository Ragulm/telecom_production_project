from fastapi import FastAPI
import sqlite3

app = FastAPI()
conn = sqlite3.connect("telecom.db", check_same_thread=False)

@app.post("/validate_customer")
def validate_customer(mobile: str):
    customer_id = "CUST-" + mobile[-4:]
    conn.execute("INSERT INTO customers VALUES (?,?)", (customer_id, mobile))
    conn.commit()
    return {"customer_id": customer_id}
