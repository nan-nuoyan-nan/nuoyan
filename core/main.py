"""
数学建模核心文件
需要的库
    - pandas
    - numpy
    - sys
"""
import pandas as pd
import numpy as np
import sys
import extract

def main():
    extract_csv()



def extract_csv():
    extract.extract_excel_to_csv()


if __name__ == "__main__":
    process_list = ['main','extract_csv']
    process = sys.argv[1] if len(sys.argv) > 1 else process_list[0] 
    if process == 'main':
        main()
    elif process == 'extract_csv':
        extract_csv()






























