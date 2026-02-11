import pandas as pd
from sqlalchemy import create_engine
import os

# PostgreSQL connection && config
engine = create_engine(
    "postgresql+psycopg2://root:DataEngineer_2024@localhost:5432/challenge"
)

# Read Excel
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
excel_file = os.path.join(
    BASE_DIR,
    "data",
    "[For candidate] de_challenge_data.xlsx"
)
sheets = pd.read_excel(excel_file, sheet_name=None)

print(f"{len(sheets)} sheets")

all_dfs = []

for sheet_name, df in sheets.items():
    df = df.dropna(how="all")

    # ค้นหา row ID
    header_candidates = df.apply(
        lambda row: row.astype(str).str.strip().eq("ID").any(),
        axis=1
    )

    if not header_candidates.any():
        continue

    header_row = header_candidates.idxmax()

    # ตั้ง header ใหม่
    df.columns = df.loc[header_row]
    df = df.loc[header_row + 1:]

    # ลบ column ว่าง 
    df = df.loc[:, df.columns.notna()]

    # เพิ่มปีเพื่อในกรณีต้องการ sort year
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])
    df["year"] = df["Date"].dt.year


    all_dfs.append(df)

df_all = pd.concat(all_dfs, ignore_index=True)

print(df_all.head())

# Import to PostgreSQL
df_all.to_sql(
    "food_sales",
    engine,
    if_exists="append",
    index=False
)

