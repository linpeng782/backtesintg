import pandas as pd
import numpy as np
import os
import re
import sys
from datetime import datetime

sys.path.insert(0, "/Users/didi/dnn_model")
from factor_utils import *
from backtesting.get_buy_signal import add_exchange_suffix


def extract_stock_codes_from_signal(signal_file_path):
    """
    从信号文件中提取所有唯一的股票代码

    参数:
        signal_file_path: 信号文件路径

    返回:
        包含所有唯一股票代码的列表（已添加交易所后缀）
    """
    print(f"从信号文件提取股票代码: {signal_file_path}")

    stock_codes = set()

    try:
        with open(signal_file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and "_" in line:
                    # 格式：日期_股票代码
                    date_str, stock_code = line.split("_")
                    # 添加交易所后缀
                    stock_code_with_suffix = add_exchange_suffix(stock_code)
                    stock_codes.add(stock_code_with_suffix)

    except Exception as e:
        print(f"读取信号文件时出错: {e}")
        return []

    stock_list = sorted(list(stock_codes))
    print(f"提取到 {len(stock_list)} 只唯一股票")

    return stock_list


def get_vwap_data(stock_list, start_date, end_date):
    """
    批量获取股票的VWAP数据

    参数:
        stock_list: 股票代码列表
        start_date: 开始日期
        end_date: 结束日期

    返回:
        包含所有股票VWAP数据的DataFrame，索引为日期，列为股票代码
    """
    print(f"开始获取VWAP数据，时间范围: {start_date} 到 {end_date}")
    print(f"股票数量: {len(stock_list)}")

    tech_list = ["total_turnover", "volume"]
    daily_tech = get_price(
        stock_list,
        start_date,
        end_date,
        fields=tech_list,
        adjust_type="post_volume",
        skip_suspended=False,
    ).sort_index()

    # 计算后复权VWAP（成交额/成交量）
    post_vwap = daily_tech["total_turnover"] / daily_tech["volume"]

    # 获取原始VWAP数据
    vwap_data = get_vwap(stock_list, start_date, end_date)

    # 转换为DataFrame并添加后复权VWAP
    vwap_df = pd.DataFrame({"vwap": vwap_data, "post_vwap": post_vwap})

    # 统一索引名称
    vwap_df.index.names = ["order_book_id", "datetime"]

    return vwap_df


def save_vwap_data(vwap_df, output_path):
    """
    保存VWAP数据到文件

    参数:
        vwap_df: VWAP数据DataFrame
        output_path: 输出文件路径
    """
    try:
        # 确保输出目录存在
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        # 保存为pickle格式
        vwap_df.to_pickle(output_path)
        
        # 保存为CSV格式
        csv_path = output_path.replace('.pkl', '.csv')
        vwap_df.to_csv(csv_path)
        
        print(f"VWAP数据已保存到: {output_path}")
        print(f"CSV数据已保存到: {csv_path}")
    except Exception as e:
        print(f"保存VWAP数据时出错: {e}")


def main():
    """
    主函数：从信号文件提取股票代码并获取VWAP数据
    """
    # 配置参数
    signal_file = "/Users/didi/DATA/dnn_model/signal/20200102_20250825_signal"
    start_date = "2020-01-02"
    end_date = "2025-08-25"
    vwap_data_name = "20250825_bars_df.pkl"
    output_dir = "/Users/didi/DATA/dnn_model/bars"

    # 1. 从信号文件提取股票代码
    print("=" * 50)
    print("步骤1: 提取股票代码")
    stock_list = extract_stock_codes_from_signal(signal_file)
    # stock_list = stock_list[:3]

    # 2. 获取VWAP数据
    print("=" * 50)
    print("步骤2: 获取VWAP数据")
    vwap_data = get_vwap_data(stock_list, start_date, end_date)

    if vwap_data is None:
        print("未能获取到VWAP数据，程序退出")
        return

    # 3. 保存数据
    print("=" * 50)
    print("步骤3: 保存数据")
    output_file = os.path.join(output_dir, vwap_data_name)
    save_vwap_data(vwap_data, output_file)

    # 4. 显示数据摘要
    print("=" * 50)
    print("数据摘要:")
    print(
        f"股票数量: {len(vwap_data.index.get_level_values('order_book_id').unique())}"
    )
    print(f"交易日数量: {len(vwap_data.index.get_level_values('datetime').unique())}")
    print(
        f"数据完整性: {(1 - vwap_data.isnull().sum().sum() / vwap_data.size) * 100:.2f}%"
    )
    print("\n前5行数据预览:")
    print(vwap_data.head())


if __name__ == "__main__":
    main()
