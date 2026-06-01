"""fetch_oil_price.py（原油价格抓取脚本）

负责：从 yfinance 拉 WTI 原油期货（CL=F）的小时线，存成 parquet。
这是 Kestrel 打标链路的价格源（ground truth 价格）。小时线 yfinance 最多给约 730 天。
"""
from pathlib import Path
import sys
import yfinance as yf

OUT_DIR = Path(__file__).resolve().parent.parent / "data"
OUT_DIR.mkdir(exist_ok=True)
OUT_PATH = OUT_DIR / "wti_cl_1h.parquet"


def main():
    df = yf.download("CL=F", period="730d", interval="1h", auto_adjust=False, progress=False)
    if df is None or df.empty:
        print("拉取失败：返回空数据", file=sys.stderr)
        sys.exit(1)
    # 展平可能的多层列名
    if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
        df.columns = [c[0] for c in df.columns]
    df = df.reset_index()
    df.to_parquet(OUT_PATH, index=False)
    print(f"已保存 {len(df)} 行 -> {OUT_PATH}")
    print(f"时间范围：{df.iloc[0, 0]}  ->  {df.iloc[-1, 0]}")
    print(df.tail(3).to_string())


if __name__ == "__main__":
    main()
