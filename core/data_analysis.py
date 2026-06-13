"""
这个文件用来进行数据的分析
需要的库：
    - pandas
    - numpy
    - matplotlib
"""
import pandas as pd
import numpy as np
import os

input_csv = r"..\csv_data"
country_output_csv = r"..\factor_data\country_list.csv"

def having_nan():
    """检查 csv_data 目录下所有 CSV 是否存在缺失值。"""
    has_nan = False

    for file_name in os.listdir(input_csv):
        if not file_name.endswith(".csv"):
            continue

        file_path = os.path.join(input_csv, file_name)
        df = pd.read_csv(file_path, encoding="utf-8-sig")
        nan_count = df.isna().sum().sum()

        print(f"{file_name} 的缺失值总数: {nan_count}")

        if nan_count > 0:
            has_nan = True

    if has_nan:
        print("csv_data 中存在缺失值。")
    else:
        print("csv_data 中不存在缺失值。")


def rename_csv():
    """重命名硅料相关 CSV 文件。"""
    for file_name in os.listdir(input_csv):
        if "硅料上游进口数据" in file_name:
            new_name = f"polysilicon_import_20{file_name.split('数据库')[-1].split(')')[0]}.csv"
        elif "硅料上游出口数据" in file_name:
            new_name = f"polysilicon_export_20{file_name.split('数据库')[-1].split(')')[0]}.csv"
        elif file_name == "19到25年硅料产量.csv":
            new_name = "polysilicon_prod.csv"
        elif file_name == "2019-2025多晶硅价格数据.csv":
            new_name = "polysilicon_price.csv"
        elif file_name == "光伏产业专利申请量.csv":
            new_name = "solar_patent.csv"
        elif file_name == "光伏组件转换效率全球占比（19，25）.csv":
            new_name = "solar_efficiency.csv"
        elif file_name == "2019-2025跨境物流成本波动率.csv":
            new_name = "logistics_cost.csv"
        elif file_name == "2019年至2021年中国出口到世界的光伏组件（联合国贸易数据中心，太阳能电池）.csv":
            new_name = "solar_export_a.csv"
        elif file_name == "2022年至2025年中国出口到世界的光伏组件数量（联合国贸易数据中心，太阳能电池）.csv":
            new_name = "solar_export_b.csv"
        elif file_name == "发电机中国出口数据（联合国贸易数据库）.csv":
            new_name = "generator_export.csv"
        else:
            continue
        os.rename(os.path.join(input_csv, file_name), os.path.join(input_csv, new_name))
        print(f"{file_name} -> {new_name}")


def export_country_list():
    """导出出口表里的国家名单。"""
    a = pd.read_csv(os.path.join(input_csv, "solar_export_a.csv"), encoding="utf-8-sig")
    b = pd.read_csv(os.path.join(input_csv, "solar_export_b.csv"), encoding="utf-8-sig")
    c = pd.read_csv(os.path.join(input_csv, "generator_export.csv"), encoding="utf-8-sig")
    country = pd.concat([a[["partnerISO", "partnerDesc"]], b[["partnerISO", "partnerDesc"]], c[["partnerISO", "partnerDesc"]]])
    country = country[country["partnerISO"] != "W00"].drop_duplicates().sort_values("partnerISO")
    os.makedirs(os.path.dirname(country_output_csv), exist_ok=True)
    country.to_csv(country_output_csv, index=False, encoding="utf-8-sig")
    print(country)




def polysilicon_analysis():
    """分析 polysilicon 数据。"""

    pass





def main():
    having_nan()


if __name__ == "__main__":
    main()









