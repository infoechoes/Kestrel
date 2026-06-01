# Local Lab Sync

本文件记录公开仓库与本地实验目录之间的边界，避免把草稿、数据和公开结论混在一起。

## 当前本地目录

本地实验目录：

```text
/Volumes/ASMT/Kestrel
```

当前已存在：

- `DEFINITION.md`
- `PROBLEM_BRIEF.md`
- `scripts/fetch_oil_price.py`
- `data/wti_cl_1h.parquet`
- `.venv/`

这些文件来自早期 Kestrel 草稿，主线是：

```text
GDELT 原油相关新闻 -> WTI CL=F 小时线 -> 新闻方向标签
```

## 同步状态

已同步到公开仓库：

- `DEFINITION.md`
- `PROBLEM_BRIEF.md`
- `scripts/fetch_oil_price.py`

不会同步：

- `.venv/`
- `data/wti_cl_1h.parquet`

## 为什么不直接推全部本地内容

不推 `.venv/`：环境目录不应进入公开仓库。

不推 `data/wti_cl_1h.parquet`：这是可再生数据文件，公开仓库应保存抓取脚本、字段说明和来源说明，而不是先上传本地数据快照。

`scripts/fetch_oil_price.py` 需要本地安装 `yfinance`、`pandas` 和 `pyarrow` 才能重跑。

暂不把原油设为公开 v0 主线：原油期货有收盘、周末、跳空和合约连续性问题。对于学习型 benchmark，BTC 的 24/7 数据更适合先跑通闭环。

## 公开仓库当前主线

公开仓库以 BTC / ETH / SOL 方向为主，先做：

```text
market fragility state -> walk-forward replay -> benchmark
```

新闻层后接：

```text
news slice -> event cluster -> novelty/staleness -> residual market reaction
```

## 保留原油实验的用途

原油实验不废弃，它适合作为第二阶段：

- 测试 GDELT 宏观/地缘新闻与商品价格的关系。
- 研究 event time / publish time / market reaction time 的错位。
- 对比 24/7 crypto 与传统期货市场的标签难度。

但它不负责第一版公开 benchmark。

## 同步原则

进入公开仓库的内容必须满足至少一条：

1. 能解释研究路线。
2. 能被别人复验。
3. 能作为来源线索，并明确标注“未核验”。
4. 能减少未来实验的歧义。

不能进入公开仓库的内容：

- API key
- 本地虚拟环境
- 大型可再生数据文件
- 未说明来源和状态的聊天摘要
- 把推断写成事实的结论
