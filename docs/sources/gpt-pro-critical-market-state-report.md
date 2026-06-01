# GPT Pro 调研：临界盘面状态

原始文件：`docs/sources/originals/deep-research-report.md`

这份材料来自 GPT Pro deep research，主题是重大市场灾害、清算瀑布、多空双爆、预测市场异常结算前是否存在可观测的临界盘面状态。它比 Gemini 调研更接近可落地的数据工程，重点放在指标定义、数据源差异、walk-forward replay 和最小实验设计上。

它对 Kestrel 最重要的贡献，是把“临界盘面”从一个直觉变成复合状态。报告反复强调，单独的 OI、funding、成交量、realized volatility 或 liquidation prints 都容易误报；更值得测试的是 OI 扩张、累计 funding、perp basis 偏离、盘口深度下降、冲击成本上升、跨交易所价差扩大、清算热区靠近现价这些变量的联立状态。

这份报告也提醒了几个数据层面的硬约束。公开 liquidation 数据经常不是全量，只能当下界或告警触发器。Funding rate 跨交易所不能直接比较，需要按结算频率统一换算，再做资产内和交易所内标准化。OI、funding、depth、basis、liquidation 的更新频率不同，Kestrel 需要一个主时钟来对齐，第一版可以用 1 分钟主时钟，底层保留更高频的订单簿和逐笔数据。

预测市场部分也值得单独保留。尾盘脆弱性不只看价格是否跳变，更要看推动价格到 0.95 或 0.05 所需资本、YES/NO 双边深度、spread、parity deviation、resolution rule 和 oracle 路径。这让预测市场的异常结算问题也落到了 order book fragility 上，而不是停留在“有人操纵/没人操纵”的叙事里。

需要注意的是，报告里的 `cite...` 引用标记是 GPT deep research 的内部格式，在 GitHub 上看起来像乱码，不适合作为正式引用直接进入论文或公开稿。后续要逐条核验原始论文、交易所文档和数据定义。当前它的定位是研究线索和实验设计素材。
