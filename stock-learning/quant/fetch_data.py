"""抓取 A 股历史行情数据并保存为 CSV。

依赖：akshare（数据源，免费）、pandas
运行：python fetch_data.py [股票代码] [起始日期] [结束日期]
示例：python fetch_data.py 600519 20240101 20241231   # 贵州茅台

注意：akshare 数据来源于公开网站，仅供学习研究，不保证实时与准确。
"""

import sys

import akshare as ak
import pandas as pd


def fetch_stock(symbol: str, start: str, end: str) -> pd.DataFrame:
    """抓取单只股票的日线后复权行情。

    symbol: 6 位股票代码，如 "600519"
    start/end: 形如 "20240101" 的日期字符串
    返回：包含 日期/开/高/低/收/成交量 等列的 DataFrame
    """
    df = ak.stock_zh_a_hist(
        symbol=symbol,
        period="daily",
        start_date=start,
        end_date=end,
        adjust="qfq",  # 前复权，便于看真实涨跌
    )
    # akshare 返回中文列名，重命名为英文方便后续处理
    rename = {
        "日期": "date",
        "开盘": "open",
        "收盘": "close",
        "最高": "high",
        "最低": "low",
        "成交量": "volume",
    }
    df = df.rename(columns=rename)
    df["date"] = pd.to_datetime(df["date"])
    return df


def main() -> None:
    symbol = sys.argv[1] if len(sys.argv) > 1 else "600519"
    start = sys.argv[2] if len(sys.argv) > 2 else "20240101"
    end = sys.argv[3] if len(sys.argv) > 3 else "20241231"

    print(f"正在抓取 {symbol} 从 {start} 到 {end} 的数据 ...")
    df = fetch_stock(symbol, start, end)

    out = f"{symbol}.csv"
    df.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"已保存 {len(df)} 条记录到 {out}")
    print(df.tail())


if __name__ == "__main__":
    main()
