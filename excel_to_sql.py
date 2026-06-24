import pandas as pd
from sqlalchemy import create_engine
server = r"desktopname\DURR_DEV"
database = "EnergyCons"
username = "sa"
password = "password"
conn_str = (
    f"mssql+pyodbc://{username}:{password}@{server}/{database}"
    "?driver=ODBC+Driver+17+for+SQL+Server")
engine = create_engine(conn_str)
df = pd.read_excel("DS_CounterDataValueBlockMain_TAB.xlsx")
df.to_sql("CounterData",engine,if_exists="replace",index=False)
print("Table Created")