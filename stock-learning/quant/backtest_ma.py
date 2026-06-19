"""双均线策略的极简回测，用于教学演示。

策略：短期均线（MA_short）上穿长期均线（MA_long）→ 金叉买入；
      下穿 → 死叉卖出。满仓 / 空仓两种状态，不考虑手续费滑点。

⚠️ 仅为教学示例，回测收益不代表未来表现，切勿据此实盘。

依赖：pandas
运行：python backtest_ma.py [股票代码] [短均线] [长均线]
示例：python backtest_ma.py 600519 5 20
"""

import sys

import pandas as pd


def backtest(df: pd.DataFrame, short: int = 5, long: int = 20) -> pd.DataFrame:
    df = df.copy()
    df["ma_short"] = df["close"].rolling(short).mean()
    df["ma_long"] = df["close"].rolling(long).mean()

    # 信号：短均线在长均线之上 → 持仓(1)，否则空仓(0)
    df["signal"] = (df["ma_short"] > df["ma_long"]).astype(int)
    # 当天产生信号，次日才能交易，故 shift(1) 避免「未来函数」
    df["position"] = df["signal"].shift(1).fillna(0)

    # 每日收益率
    df["ret"] = df["close"].pct_change().fillna(0)
    # 策略收益 = 仓位 × 当日收益
    df["strategy_ret"] = df["position"] * df["ret"]

    # 累计净值（从 1 开始）
    df["buy_hold_nav"] = (1 + df["ret"]).cumprod()
    df["strategy_nav"] = (1 + df["strategy_ret"]).cumprod()
    return df


def summary(df: pd.DataFrame) -> None:
    bh = df["buy_hold_nav"].iloc[-1] - 1
    st = df["strategy_nav"].iloc[-1] - 1
    print("=" * 40)
    print(f"买入持有收益率 : {bh:+.2%}")
    print(f"双均线策略收益 : {st:+.2%}")
    print("=" * 40)
    if st > bh:
        print("本段历史中，策略跑赢了买入持有（注意：过拟合风险）。")
    else:
        print("本段历史中，策略跑输了买入持有 —— 这很常见，别迷信指标。")


def main() -> None:
    symbol = sys.argv[1] if len(sys.argv) > 1 else "600519"
    short = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    long = int(sys.argv[3]) if len(sys.argv) > 3 else 20

    df = pd.read_csv(f"{symbol}.csv")
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    result = backtest(df, short, long)
    print(f"股票 {symbol}  MA{short} / MA{long} 双均线策略回测")
    summary(result)


if __name__ == "__main__":
    main()
