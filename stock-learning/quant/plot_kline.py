"""读取 fetch_data.py 生成的 CSV，画出带均线的 K 线图。

依赖：pandas、mplfinance
运行：python plot_kline.py [股票代码]
示例：python plot_kline.py 600519     # 读取 600519.csv 并画图

会生成图片文件 <代码>_kline.png。
"""

import sys

import pandas as pd
import mplfinance as mpf


def load(symbol: str) -> pd.DataFrame:
    df = pd.read_csv(f"{symbol}.csv")
    df["date"] = pd.to_datetime(df["date"])
    df = df.set_index("date")
    # mplfinance 需要首字母大写的列名
    return df.rename(
        columns={
            "open": "Open",
            "high": "High",
            "low": "Low",
            "close": "Close",
            "volume": "Volume",
        }
    )


def main() -> None:
    symbol = sys.argv[1] if len(sys.argv) > 1 else "600519"
    df = load(symbol)

    out = f"{symbol}_kline.png"
    mpf.plot(
        df,
        type="candle",
        mav=(5, 10, 20),  # 叠加 5/10/20 日均线
        volume=True,
        title=f"{symbol} K-Line",
        style="yahoo",
        savefig=out,
    )
    print(f"已保存 K 线图到 {out}")


if __name__ == "__main__":
    main()
