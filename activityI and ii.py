import pandas as pd
from sqlalchemy import create_engine
import os 

#create the data folder 
os.makedirs("path", exist_ok=True)

#MYSQL connection
username = "root"
password = ""
host = "localhost"
database = "retail_db"

connection = create_engine(f'mysql+pymysql://{username}:{password}@{host}/{database}')

#Extracting
query = "SELECT * FROM sales"

df = pd.read_sql(query, con=connection)

print("EXTRACTED DATA FROM SALES TABLE:")
print(df)

#TRANSFORM DATA

#standardize text columns
df["product_name"] = df["product_name"].str.upper()
df["category"] = df["category"].str.upper()

#add total sales column
df["total_sales"] = df["quantity"] * df["price"]

#add discount category
df["discount_rate"] = df["total_sales"].apply(lambda x:0.10 if x >=100000 else 0.05 if x >=30000 else 0.00)

print('\nTRANSFORMED DAT:')
print(df)

#LOAD DATA
csv_path = os.path.join("data","sales_transformed.csv")
df.to_csv(csv_path, index=False)

#save back to mysql as a new table
df.to_sql("sales_transformed", con=connection,if_exists="replace",index=False)

print("\nData Loaded Successfully:")
print(f"-CSV file :{csv_path}")
print("-MySQL table: sales_transformed")

import pandas as pd
#load CSV file
df_scv=pd.read_csv("sales.csv")

print (df_csv)
import pandas as pd
# load Excel File

df_excel=pd.read_excel9"sales.xlsx")
print(df_excel)
pip install openpyxl
from openpyxl import Workbook

# Create workbook
wb = Workbook()
ws = wb.active
ws.title = "SalesData"

# Add headers
ws.append(["sale_id", "product_name", "category", "quantity", "price"])

# Add data
ws.append([1, "LAPTOP", "ELECTRONICS", 2, 85000])
ws.append([2, "PHONE", "ELECTRONICS", 5, 45000])
ws.append([3, "DESK", "FURNITURE", 3, 12000])
ws.append([4, "CHAIR", "FURNITURE", 10, 4500])

# Save file
wb.save("sales.xlsx")
import pandas as pd

# Load XML file
df_xml = pd.read_xml("sales.xml")

print(df_xml)


