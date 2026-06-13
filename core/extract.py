"""
这个文件用来提取原始的xlsx数据变为csv格式
需要的库：
    - pandas
    - os
"""
input_dir = r"..\row_data"
out_dir = r"..\csv_data"
import pandas as pd
import os
def extract_excel_to_csv():
    os.makedirs(out_dir, exist_ok=True)
    for file_name in os.listdir(input_dir):
        if not file_name.endswith(".xlsx"):
            continue
        excel_path = os.path.join(input_dir, file_name)
        df = pd.read_excel(excel_path, sheet_name=0)

        csv_name = f"{os.path.splitext(file_name)[0]}.csv"
        csv_path = os.path.join(out_dir, csv_name)
        df.to_csv(csv_path, index=False, encoding="utf-8-sig")
        print(f"已提取{csv_name}")



if __name__ == "__main__":
    extract_excel_to_csv()
