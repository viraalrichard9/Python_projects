import os

print("current working directory :", os.getcwd())

data_path= "data/sales.csv"
if os.path.exists(data_path):
    print(f"path exists : {data_path}")
    
else:
    print(f"Cannot find {data_path}")
    print("Make sure you're running from the sales-analysis folder!")

