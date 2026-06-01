# Kestrel Roadmap

Kestrel 先按学习型公开研究项目推进。目标不是尽快宣布“AI 能预测市场”，而是把一个高噪声问题拆成可以观察、可以打标、可以回放、可以失败的实验链路。

## 当前主线

第一版不从“新闻直接预测涨跌”开始，而从更硬的问题开始：

> 在 BTC 这样的高流动性 24/7 标的上，市场结构是否会在极端波动前进入可观测的脆弱状态；新闻切片到达时，它是新增信息、旧信息确认，还是最后那根触发针？

这个定义刻意保守。Kestrel 做的是异常雷达和弱信号研究，不是神谕。

## v0：Benchmark First

先做 `Kestrel-Bench v0`，不急着训练神经网络。

- 标的：先用 BTC，之后扩 ETH / SOL。
- 主时钟：目标设计为 1 分钟；如果某些数据源暂时拿不到，实验报告必须标记数据降级。
- 标签：未来 1h / 4h / 24h 是否出现异常收益、极端波动或触发 triple-barrier 事件。
- 切分：walk-forward；严禁随机切分导致未来函数。
- 基线：永远不动、简单波动率阈值、简单 funding / OI 阈值、关键词规则。
- 成功标准：不是单次漂亮图，而是在时间外回放中稳定超过简单基线。

输出物：

- `docs/benchmark-design.md`
- 数据字段说明
- baseline evaluator
- 每次实验的 ledger

## v1：Market Fragility Baseline

先验证盘面脆弱性有没有信号。

候选特征：

- OHLCV / realized volatility
- open interest
- funding rate
- perp basis
- mark / index deviation
- L2 depth / slippage proxy
- liquidation proxy
- cross-exchange dispersion

第一批模型保持简单：

- logistic regression
- gradient boosted trees
- small temporal model only after baseline survives

输出物：

- baseline report
- false positive / false negative cases
- public notebook or script

## v2：News Slice Layer

在 fragility baseline 站住后，再接新闻层。

新闻层先解决四个时钟：

- event time
- publish time
- ingest time
- market reaction time

核心对象从“单篇新闻”改成“事件簇中的新闻切片”。每条切片要标记：

- novelty
- staleness
- duplicate / repost
- pre-move
- concurrent event
- residual market reaction

输出物：

- news timing source notes
- cluster-first labeling spec
- GDELT / crawler-on-match pipeline notes

## v3：Small Model Training

只有当 benchmark 和 baseline 可重复时，才训练模型。

训练顺序：

1. TF-IDF + linear model
2. small encoder classifier
3. MLX LoRA small LLM only after classification target is stable

原则：

- full fine-tune 暂不做。
- 模型不能替代 evaluator。
- 失败样本要公开，因为它们比成功截图更有研究价值。

## v4：Open Release

当 v0-v2 有稳定 artifact 后，公开：

- dataset card
- benchmark card
- model card
- limitations
- reproducible commands
- failed attempts log

Kestrel 的吸引力不来自“我有一个神秘 alpha 模型”，而来自一个公开、可批评、可复验的学习过程。
