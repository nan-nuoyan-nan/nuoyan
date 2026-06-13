"""
这个脚本用来将所有因子表拼接成一个总表
需要的库：
    - pandas
    - os
    - sys
"""
import pandas as pd
import os
import sys

input_dir = r"..\factor_data"
output_csv = r"..\factor_data\factor_all.csv"


def concat_factor():
    result = pd.DataFrame(index=range(2019, 2026))
    result.index.name = "年份"
    for file_name in ["parse1.csv", "parse2.csv", "parse3.csv", "parse4.csv", "parse5.csv", "parse7.csv", "parse9.csv", "parse10.csv", "parse11.csv", "parse12.csv"]:
        df = pd.read_csv(os.path.join(input_dir, file_name), encoding="utf-8-sig", index_col=0)
        result = pd.concat([result, df], axis=1)
    result.insert(8, "高端生产设备进口依赖度", None)
    result.to_csv(output_csv, encoding="utf-8-sig")
    print(f"已拼接到{output_csv}")
    print(result)


if __name__ == "__main__":
    process_list = ['concat_factor']
    process = sys.argv[1] if len(sys.argv) > 1 else process_list[0]
    if process == 'concat_factor':
        concat_factor()
