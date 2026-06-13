"""
这个脚本用来将所有的数据进行提取合并到一个csv里面
需要的库：
    - pandas
    - os
    - sys
"""
import pandas as pd
import os
import sys
input_dir = r"..\csv_data"
parse1_output_csv = r"..\factor_data\parse1.csv"
parse2_output_csv = r"..\factor_data\parse2.csv"
parse3_output_csv = r"..\factor_data\parse3.csv"
parse4_output_csv = r"..\factor_data\parse4.csv"
parse5_output_csv = r"..\factor_data\parse5.csv"
parse7_output_csv = r"..\factor_data\parse7.csv"
parse9_output_csv = r"..\factor_data\parse9.csv"
parse10_output_csv = r"..\factor_data\parse10.csv"
parse11_output_csv = r"..\factor_data\parse11.csv"
parse12_output_csv = r"..\factor_data\parse12.csv"


def factor_csv():
    print("开始提取cr3因子")
    get_cr3_factor()
    print("开始提取对外依存度因子")
    get_dep_factor()
    print("开始提取价格波动率因子")
    get_price_factor()
    print("开始提取出口市场集中度因子")
    get_hhi_factor()
    print("开始提取欧美市场出口占比因子")
    get_west_factor()
    print("开始提取核心专利自主率因子")
    get_patent_factor()
    print("第8个因子暂时留空")
    print("开始提取转换效率全球占比因子")
    get_eff_factor()
    print("开始提取海运运输占比因子")
    get_sea_factor()
    print("开始提取马六甲海峡运输占比因子")
    get_malacca_factor()
    print("开始提取跨境物流成本波动率因子")
    get_logistics_factor()



def get_cr3_factor():
    """获取cr3因子。"""
    result = []
    for year in range(2019, 2026):
        file_name = f"polysilicon_import_{year}.csv"
        file_path = os.path.join(input_dir, file_name)

        df = pd.read_csv(file_path, encoding="utf-8-sig")

        df["人民币"] = df["人民币"].astype(str).str.replace(",", "", regex=False)
        df["人民币"] = pd.to_numeric(df["人民币"], errors="coerce")

        values = df["人民币"].dropna().sort_values(ascending=False)

        top3_sum = values.head(3).sum()

        total_sum = values.sum()

        cr3 = top3_sum / total_sum

        result.append(cr3)

    parse1 = pd.DataFrame(result, columns=["多晶硅进口集中度CR3"])
    parse1.index = range(2019, 2026)
    parse1.index.name = "年份"

    os.makedirs(os.path.dirname(parse1_output_csv), exist_ok=True)
    parse1.to_csv(parse1_output_csv, encoding="utf-8-sig")

    print(f"已提取到{parse1_output_csv}")
    print(parse1)


def get_dep_factor():
    """获取对外依存度因子。"""
    prod = pd.read_csv(os.path.join(input_dir, "polysilicon_prod.csv"), encoding="utf-8-sig")
    result = []
    for year in range(2019, 2026):
        imp = pd.read_csv(os.path.join(input_dir, f"polysilicon_import_{year}.csv"), encoding="utf-8-sig")
        exp = pd.read_csv(os.path.join(input_dir, f"polysilicon_export_{year}.csv"), encoding="utf-8-sig")
        imp["第一数量"] = pd.to_numeric(imp["第一数量"], errors="coerce")
        exp["第一数量"] = pd.to_numeric(exp["第一数量"], errors="coerce")
        import_num = imp["第一数量"].sum() / 10000000
        export_num = exp["第一数量"].sum() / 10000000
        prod_num = prod.loc[prod["年份"] == year, "多晶硅产量（万吨）"].iloc[0]
        dep = (import_num - export_num) / (prod_num + import_num - export_num)
        result.append(dep)
    parse2 = pd.DataFrame(result, columns=["多晶硅对外依存度"])
    parse2.index = range(2019, 2026)
    parse2.index.name = "年份"
    os.makedirs(os.path.dirname(parse2_output_csv), exist_ok=True)
    parse2.to_csv(parse2_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse2_output_csv}")
    print(parse2)


def get_price_factor():
    """获取价格波动率因子。"""
    df = pd.read_csv(os.path.join(input_dir, "polysilicon_price.csv"), encoding="utf-8-sig")
    df["年份"] = df["年份"].str.replace("年", "", regex=False).astype(int)
    parse3 = df.sort_values("年份")[["年份", "波动率"]].set_index("年份")
    parse3.columns = ["多晶硅价格波动率"]
    os.makedirs(os.path.dirname(parse3_output_csv), exist_ok=True)
    parse3.to_csv(parse3_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse3_output_csv}")
    print(parse3)


def get_hhi(df):
    result = []
    for year in range(2019, 2026):
        year_df = df[(df["refYear"] == year) & (df["partnerISO"] != "W00")]
        value = year_df.groupby("partnerISO")["primaryValue"].sum()
        share = value / value.sum()
        result.append((share ** 2).sum())
    return result


def get_hhi_factor():
    """获取出口市场集中度因子。"""
    solar_a = pd.read_csv(os.path.join(input_dir, "solar_export_a.csv"), encoding="utf-8-sig")
    solar_b = pd.read_csv(os.path.join(input_dir, "solar_export_b.csv"), encoding="utf-8-sig")
    generator = pd.read_csv(os.path.join(input_dir, "generator_export.csv"), encoding="utf-8-sig")
    solar = pd.concat([solar_a, solar_b], ignore_index=True)
    parse4 = pd.DataFrame({
        "太阳能板出口市场HHI": get_hhi(solar),
        "发电机出口市场HHI": get_hhi(generator),
    }, index=range(2019, 2026))
    parse4.index.name = "年份"
    os.makedirs(os.path.dirname(parse4_output_csv), exist_ok=True)
    parse4.to_csv(parse4_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse4_output_csv}")
    print(parse4)


def get_west_share(df):
    west_list = ["USA", "AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE", "GBR", "CHE", "NOR"]
    result = []
    for year in range(2019, 2026):
        year_df = df[(df["refYear"] == year) & (df["partnerISO"] != "W00")]
        total = year_df["primaryValue"].sum()
        west = year_df[year_df["partnerISO"].isin(west_list)]["primaryValue"].sum()
        result.append(west / total if total != 0 else 0)
    return result


def get_west_factor():
    """获取欧美市场出口占比因子。"""
    solar_a = pd.read_csv(os.path.join(input_dir, "solar_export_a.csv"), encoding="utf-8-sig")
    solar_b = pd.read_csv(os.path.join(input_dir, "solar_export_b.csv"), encoding="utf-8-sig")
    generator = pd.read_csv(os.path.join(input_dir, "generator_export.csv"), encoding="utf-8-sig")
    solar = pd.concat([solar_a, solar_b], ignore_index=True)
    parse5 = pd.DataFrame({
        "太阳能板欧美市场出口占比": get_west_share(solar),
        "发电机欧美市场出口占比": get_west_share(generator),
    }, index=range(2019, 2026))
    parse5.index.name = "年份"
    os.makedirs(os.path.dirname(parse5_output_csv), exist_ok=True)
    parse5.to_csv(parse5_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse5_output_csv}")
    print(parse5)


def get_eff_factor():
    """获取光伏组件转换效率全球占比因子。"""
    df = pd.read_csv(os.path.join(input_dir, "solar_efficiency.csv"), encoding="utf-8-sig")
    parse9 = df[["年份", "占比"]].set_index("年份")
    parse9.columns = ["光伏组件转换效率全球占比"]
    os.makedirs(os.path.dirname(parse9_output_csv), exist_ok=True)
    parse9.to_csv(parse9_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse9_output_csv}")
    print(parse9)


def get_patent_factor():
    """获取光伏核心专利自主率因子。"""
    df = pd.read_csv(os.path.join(input_dir, "solar_patent.csv"), encoding="utf-8-sig")
    global_data = df[df["地区"] == "全球"].iloc[0, 1:]
    china_data = df[df["地区"] == "中国"].iloc[0, 1:]
    parse7 = pd.DataFrame(china_data.values / global_data.values, index=[int(col.replace("年", "")) for col in df.columns[1:]], columns=["光伏核心专利自主率"])
    parse7.index.name = "年份"
    os.makedirs(os.path.dirname(parse7_output_csv), exist_ok=True)
    parse7.to_csv(parse7_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse7_output_csv}")
    print(parse7)


def get_sea_factor():
    """获取光伏组件海运运输占比因子。"""
    sea_list = ["ABW", "AGO", "ARE", "ARG", "ATG", "AUS", "AUT", "AZE", "BDI", "BEL", "BEN", "BFA", "BGR", "BHR", "BHS", "BIH", "BLR", "BLZ", "BMU", "BOL", "BRA", "BRB", "BRN", "BTN", "BWA", "CAF", "CAN", "CHE", "CHL", "CIV", "CMR", "COD", "COG", "COK", "COL", "COM", "CPV", "CRI", "CUB", "CUW", "CYM", "CYP", "CZE", "DEU", "DJI", "DMA", "DNK", "DOM", "DZA", "ECU", "EGY", "ERI", "ESH", "ESP", "EST", "ETH", "FJI", "FIN", "FRA", "FRO", "FSM", "GAB", "GBR", "GEO", "GHA", "GIB", "GIN", "GMB", "GNB", "GNQ", "GRC", "GRD", "GRL", "GTM", "GUY", "HKG", "HND", "HRV", "HTI", "HUN", "IDN", "IND", "IRL", "IRN", "IRQ", "ISL", "ISR", "ITA", "JAM", "JOR", "JPN", "KEN", "KHM", "KIR", "KNA", "KOR", "KWT", "LBN", "LBR", "LBY", "LCA", "LKA", "LSO", "LTU", "LUX", "LVA", "MAC", "MAR", "MDA", "MDG", "MDV", "MEX", "MHL", "MKD", "MLI", "MLT", "MMR", "MNE", "MNG", "MOZ", "MRT", "MSR", "MUS", "MWI", "MYS", "NAM", "NCL", "NER", "NGA", "NIC", "NLD", "NOR", "NRU", "NZL", "OMN", "PAK", "PAN", "PER", "PHL", "PLW", "PNG", "POL", "PRK", "PRT", "PRY", "PSE", "PYF", "QAT", "ROU", "RUS", "RWA", "SAU", "SDN", "SEN", "SGP", "SLB", "SLE", "SLV", "SMR", "SOM", "SPM", "SRB", "SSD", "STP", "SUR", "SVK", "SVN", "SWE", "SWZ", "SYC", "SYR", "TCA", "TCD", "TGO", "THA", "TLS", "TON", "TTO", "TUN", "TUR", "TUV", "TZA", "UGA", "UKR", "URY", "USA", "VCT", "VEN", "VGB", "VNM", "VUT", "WLF", "WSM", "YEM", "ZAF", "ZMB", "ZWE"]
    solar_a = pd.read_csv(os.path.join(input_dir, "solar_export_a.csv"), encoding="utf-8-sig")
    solar_b = pd.read_csv(os.path.join(input_dir, "solar_export_b.csv"), encoding="utf-8-sig")
    solar = pd.concat([solar_a, solar_b], ignore_index=True)
    generator = pd.read_csv(os.path.join(input_dir, "generator_export.csv"), encoding="utf-8-sig")
    solar_result = []
    generator_result = []
    for year in range(2019, 2026):
        solar_df = solar[(solar["refYear"] == year) & (solar["partnerISO"] != "W00")]
        solar_total = solar_df["primaryValue"].sum()
        solar_sea = solar_df[solar_df["partnerISO"].isin(sea_list)]["primaryValue"].sum()
        solar_result.append(solar_sea / solar_total if solar_total != 0 else 0)
        generator_df = generator[(generator["refYear"] == year) & (generator["partnerISO"] != "W00")]
        generator_total = generator_df["primaryValue"].sum()
        generator_sea = generator_df[generator_df["partnerISO"].isin(sea_list)]["primaryValue"].sum()
        generator_result.append(generator_sea / generator_total if generator_total != 0 else 0)
    parse10 = pd.DataFrame({
        "太阳能板海运运输占比": solar_result,
        "发电机海运运输占比": generator_result,
    }, index=range(2019, 2026))
    parse10.index.name = "年份"
    os.makedirs(os.path.dirname(parse10_output_csv), exist_ok=True)
    parse10.to_csv(parse10_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse10_output_csv}")
    print(parse10)


def get_malacca_factor():
    """获取马六甲海峡运输占比因子。"""
    route_list = ["AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE", "GBR", "CHE", "NOR", "ALB", "AND", "BIH", "BLR", "GEO", "GIB", "ISL", "MDA", "MKD", "MNE", "RUS", "SMR", "SRB", "TUR", "UKR", "AGO", "BDI", "BEN", "BFA", "BWA", "CAF", "CIV", "CMR", "COD", "COG", "COM", "CPV", "DJI", "DZA", "EGY", "ERI", "ESH", "ETH", "GAB", "GHA", "GIN", "GMB", "GNB", "GNQ", "KEN", "LBR", "LBY", "LSO", "MAR", "MDG", "MLI", "MOZ", "MRT", "MUS", "MWI", "NAM", "NER", "NGA", "RWA", "SDN", "SEN", "SLE", "SOM", "SSD", "STP", "SWZ", "SYC", "TCD", "TGO", "TUN", "TZA", "UGA", "ZAF", "ZMB", "ZWE", "ARE", "BHR", "IRN", "IRQ", "ISR", "JOR", "KWT", "LBN", "OMN", "PSE", "QAT", "SAU", "SYR", "YEM"]
    solar_a = pd.read_csv(os.path.join(input_dir, "solar_export_a.csv"), encoding="utf-8-sig")
    solar_b = pd.read_csv(os.path.join(input_dir, "solar_export_b.csv"), encoding="utf-8-sig")
    solar = pd.concat([solar_a, solar_b], ignore_index=True)
    generator = pd.read_csv(os.path.join(input_dir, "generator_export.csv"), encoding="utf-8-sig")
    solar_result = []
    generator_result = []
    for year in range(2019, 2026):
        solar_df = solar[(solar["refYear"] == year) & (solar["partnerISO"] != "W00")]
        solar_total = solar_df["primaryValue"].sum()
        solar_route = solar_df[solar_df["partnerISO"].isin(route_list)]["primaryValue"].sum()
        solar_result.append(solar_route / solar_total if solar_total != 0 else 0)
        generator_df = generator[(generator["refYear"] == year) & (generator["partnerISO"] != "W00")]
        generator_total = generator_df["primaryValue"].sum()
        generator_route = generator_df[generator_df["partnerISO"].isin(route_list)]["primaryValue"].sum()
        generator_result.append(generator_route / generator_total if generator_total != 0 else 0)
    parse11 = pd.DataFrame({
        "太阳能板马六甲海峡运输占比": solar_result,
        "发电机马六甲海峡运输占比": generator_result,
    }, index=range(2019, 2026))
    parse11.index.name = "年份"
    os.makedirs(os.path.dirname(parse11_output_csv), exist_ok=True)
    parse11.to_csv(parse11_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse11_output_csv}")
    print(parse11)


def get_logistics_factor():
    """获取跨境物流成本波动率因子。"""
    df = pd.read_csv(os.path.join(input_dir, "logistics_cost.csv"), encoding="utf-8-sig")
    df["年份"] = df["年份"].str.replace("年", "", regex=False).astype(int)
    parse12 = df.sort_values("年份")[["年份", "波动率"]].set_index("年份")
    parse12.columns = ["跨境物流成本波动率"]
    os.makedirs(os.path.dirname(parse12_output_csv), exist_ok=True)
    parse12.to_csv(parse12_output_csv, encoding="utf-8-sig")
    print(f"已提取到{parse12_output_csv}")
    print(parse12)


if __name__ == "__main__":
    process_list = ['factor_csv', 'get_cr3_factor', 'get_dep_factor', 'get_price_factor', 'get_hhi_factor', 'get_west_factor', 'get_patent_factor', 'get_eff_factor', 'get_sea_factor', 'get_malacca_factor', 'get_logistics_factor']
    process = sys.argv[1] if len(sys.argv) > 1 else process_list[0]
    if process == 'factor_csv':
        factor_csv()
    elif process == 'get_cr3_factor':
        get_cr3_factor()
    elif process == 'get_dep_factor':
        get_dep_factor()
    elif process == 'get_price_factor':
        get_price_factor()
    elif process == 'get_hhi_factor':
        get_hhi_factor()
    elif process == 'get_west_factor':
        get_west_factor()
    elif process == 'get_patent_factor':
        get_patent_factor()
    elif process == 'get_eff_factor':
        get_eff_factor()
    elif process == 'get_sea_factor':
        get_sea_factor()
    elif process == 'get_malacca_factor':
        get_malacca_factor()
    elif process == 'get_logistics_factor':
        get_logistics_factor()
        




