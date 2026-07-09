import pandas as pd
import mysql.connector as sql
import pathlib 
import numpy as np

try:
    connect = sql.connect (
    host = "localhost",
    user ="root",
    password = "*********",
    database = "ETL_flow"
    )
    print("Databse connected succesfully")
    
except Exception as e:
    print("conecction failed", e)

cursor = connect.cursor()
data = pd.read_csv(pathlib.Path(r"C:\ProgramData\MySQL\MySQL Server 8.0\Uploads\employees.csv"))
data = data.replace({np.nan: None})
data["Start Date"] = pd.to_datetime(
    data["Start Date"],
    format="mixed"
)
data["Last Login Time"] = pd.to_datetime(
    data["Last Login Time"],
    format="%I:%M %p"
).dt.strftime("%H:%M:%S")

data["Start Date"] = data["Start Date"].dt.strftime("%Y-%m-%d")

def create_table():
    q1 = """create table if not exists ETL_flow_emp
    (First_Name varchar(200), 
    Gender varchar(50), 
    Start_Date datetime, 
    Last_Login_Time time, 
    Salary int, 
    `Bonus_%` decimal(15, 2), 
    Team varchar(60))"""
    cursor.execute(q1)
    print("table created successfully")
def load_values():
    q2 = """ insert into ETL_flow_emp
    (First_Name, 
    Gender, 
    Start_Date, 
    Last_Login_Time, 
    Salary, 
    `Bonus_%`, 
    Team)
    Values(%s,%s,%s,%s,%s,%s,%s)"""

    for row in data.itertuples(index=False):
        cursor.execute(q2, tuple(row))
    connect.commit()
    print("Data load successfully")
def retrieve_data():
    cursor.execute("select * from ETL_flow_emp")
    row = cursor.fetchall()

    for rows in row:
        print(rows)

def update_values():
    query = """
    UPDATE ETL_flow_emp
    SET `Bonus_%`=%s
    WHERE Salary=%s
    """

    cursor.execute(query, (5, 61933))
    connect.commit()

    print("Data Updated Successfully")


create_table()
load_values()
retrieve_data()
update_values()

cursor.close()
connect.close()
                                