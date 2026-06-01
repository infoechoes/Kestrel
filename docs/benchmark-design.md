# Kestrel-Bench v0 Design

本文件定义第一版 benchmark。它不是最终产品规格，而是防止研究过程漂移的评估契约。

## 目标问题

在单一高流动性标的上，给定某个时间点之前可观测的信息，系统能否比简单基线更早识别未来风险窗口？

第一标的暂定为 BTC。理由：

- 24/7 交易，少了期货收盘和跳空对齐问题。
- 数据源更容易取得。
- OI、funding、basis、liquidation、order book 等脆弱性特征更直接。

原油和 WTI 小时线实验保留在本地 lab，不作为公开 v0 主线。

## 样本单位

每个样本是：

```text
(asset, anchor_time, lookback_window, horizon)
```

含义：

- `asset`：第一版为 BTC。
- `anchor_time`：系统做出判断的时刻。
- `lookback_window`：只能使用 `anchor_time` 之前的数据。
- `horizon`：未来 1h / 4h / 24h。

后续接新闻层时，样本单位会扩展为：

```text
(event_cluster, news_slice, asset, anchor_time, horizon)
```

## 标签

v0 先定义两类标签。

### 1. Extreme Move Label

未来窗口内是否出现超过阈值的异常收益或极端波动。

候选定义：

```text
future_return = log(price[t+h] / price[t])
label = 1 if abs(future_return) > rolling_volatility[t] * k
label = 0 otherwise
```

`k` 不能在测试集上调。初始值可从训练集分位数设定。

### 2. Triple Barrier Label

以 `anchor_time` 为入场点，设置：

- 上屏障：止盈
- 下屏障：止损
- 垂直屏障：最大持有时间

最先触碰哪个屏障决定标签：

- `UP`
- `DOWN`
- `NONE`

这比固定窗口涨跌更接近真实交易，因为它保留路径信息。

## 特征层

v0 先做 market fragility，不让新闻层过早污染问题。

候选特征：

- realized volatility
- return momentum
- volume shock
- open interest change
- funding rate percentile
- perp basis
- mark/index deviation
- depth / slippage proxy
- liquidation proxy
- cross-exchange dispersion

所有特征必须能声明：

```text
feature_timestamp <= anchor_time
```

任何无法证明时间边界的特征，不进 benchmark。

## 切分

只允许 walk-forward。

禁止：

- 随机 train/test split
- 用全量数据算标准化参数
- 在测试期之后回头调标签阈值
- 用未来价格定义当前特征

推荐第一版：

```text
train: earliest 60%
validation: next 20%
test: latest 20%
```

之后改成滚动窗口。

## Baselines

至少包括：

1. Always inactive：永远不报警 / 不交易。
2. Volatility threshold：仅用历史波动率。
3. Momentum threshold：仅用过去收益。
4. Funding/OI threshold：仅用单个脆弱性指标。
5. Simple logistic regression：最小可学习基线。

如果复杂模型不能稳定超过这些基线，就不要继续加模型复杂度。

## Metrics

分类层：

- precision
- recall
- F1
- PR-AUC

交易/风险层：

- lead time
- false alarm rate
- missed event rate
- cost-adjusted PnL if used as trading signal
- max drawdown

公开报告必须同时给出失败案例。只报平均分会掩盖这个任务最危险的部分。

## Artifact 要求

每次 benchmark run 至少保存：

- config
- git commit
- data time range
- feature list
- label definition
- split definition
- metrics
- top false positives
- top false negatives

这些写入 ledger，不能只存在聊天记录里。
