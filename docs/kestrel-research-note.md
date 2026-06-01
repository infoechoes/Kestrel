# Kestrel 研究笔记

Kestrel 先按 build in public 的研究项目来做。它不急着证明“AI 可以预测市场”，而是把新闻、事件、市场反应、盘面脆弱性、数据标记和回测这些纠缠在一起的问题，慢慢拆成可以观察、可以训练、可以验证的部分。

现在最核心的问题是：新闻切片能不能被转化成可标记、可训练、可回测的市场弱信号；以及在新闻到达之前，市场是否已经处于一碰就碎的临界状态。

---

新闻不是事件本身。新闻只是事件的一个切片。一个真实事件可能先以传闻出现，再被媒体首发，然后有官方确认、后续更新、分析解读和重复转载。市场反应也不一定发生在新闻发布之后，可能早在传闻阶段就开始 price in。

所以 Kestrel 不能天真地学习“新闻导致涨跌”。更值得追问的是：当系统看到某个新闻切片时，市场还有多少没有消化的信息。

```text
真实事件层     E ──────────────── 演化、发酵、确认、扩散
                │
新闻切片层     rumor ─ first report ─ update ─ analysis ─ repost
                │          │             │          │
市场反应层     price-in ── t0 ─────── residual move ── fade
                           │
Kestrel 关心的点            这条切片还有多少新增信息？
                           市场还能不能承受这根针？
```

这张图把问题从“新闻之后涨跌”推回到三个更细的变量：事件已经走到哪里，新闻切片是否新，市场在切片到达时是否还有剩余反应。

---

标签也不能被当成真相。单条新闻没有绝对正确的 LONG 或 SHORT，只有在某个时间窗口里、相对某个市场基线的异常收益。更合理的标记对象是“新闻切片 + 事件簇 + 标的 + 时间窗口”。同一条新闻对 BTC 的 5 分钟影响可能是 SHORT，1 小时后可能已经变成 NEUTRAL，1 天后甚至可能反转。标签必须带 horizon，否则它就是含糊的。

price in 是这个项目里非常关键的噪声来源。如果新闻发布前价格已经明显移动，那么这条新闻可能只是旧信息的确认、滞后的报道，或者重复转载。这样的样本不能被简单标成 NEUTRAL，否则会污染模型。更好的处理是记录 pre-move、staleness、duplicate、concurrent event 这些状态，再决定丢掉、降权，或者单独作为“已消化信息”的样本。

---

另一个重要转向来自临界盘面。很多交易灾害在新闻层面看起来突然，但盘面结构可能早就变脆了。新闻只是针，真正的问题是气球有没有胀到一碰就破。Kestrel 需要在 news-to-price 之外加一层 market-fragility state。新闻切片回答“有什么新信息进入市场”，临界盘面回答“市场现在能不能承受这根针”。

```text
                ┌────────────────────┐
新闻切片         │ novelty / staleness │
rumor/report ──▶│ pre-move / duplicate│
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
盘面结构         │ fragility state     │
OI/funding ───▶ │ leverage / depth    │
basis/depth     │ liquidation shelves │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
评估层           │ walk-forward replay │
                │ lead time / false alarm
                │ abnormal return / PnL
                └────────────────────┘
```

这张图比“新闻进来，模型输出涨跌”更接近真实交易。它把新增信息和市场脆弱性拆开看，再交给历史回放验证。

---

Gemini 的《市场风险预警指标研究》提供了一个有用的研究线索：市场灾害未必由新闻“造成”。市场微观结构先进入临界盘面状态，新闻或宏观冲击只是最后的触发针。这个材料先作为线索保存，里面的具体事件、数字和引用还需要二次核验。

这篇调研给出的指标可以按时间尺度理解。事件前 1 到 7 天，重点是燃料是否已经堆满，比如持续极端资金费率、perp basis 偏离、OI 高企但价格不再推进、清算价密度在现价附近形成“流动性货架”、IV skew 突然陡峭化。事件前 1 到 24 小时，重点变成市场结构是否开始断裂，比如跨交易所价差拉宽、定价碎片化、成交量和价格位移背离、taker/maker 构成异常。事件前几分钟到几十分钟，重点则是 L2/L3 盘口层面的深度蒸发、多层 order flow imbalance 和做市商撤单。

也要小心事后漂亮指标。简单历史波动率可能在灾害前很低，因为低波动会诱导加杠杆；社交情绪往往太慢，只能解释灾害发生后大家如何反应；未过滤的 top-of-book imbalance 在高频噪声和闪崩过程中会失真。Kestrel 需要靠时间外历史回放，而不是靠一次 post-mortem 采纳指标。

GPT Pro 的 deep research 把这条线推进到更可执行的一层。它最重要的补充是：临界盘面几乎不能靠单指标判断，真正有价值的是复合状态。OI 扩张、累计 funding、perp basis 偏离、盘口深度下降、冲击成本上升、跨交易所价差扩大、清算热区向现价靠近，这些变量同时出现时，预警价值才明显上升。单独的成交量、单独的 realized volatility、单独的 funding 绝对值，都很容易在实时里产生高误报。

这份报告还补了几个工程上很容易踩坑的点。公开 liquidation 数据不能当全量真值，有些交易所只推快照或部分强平记录，所以它更像下界和告警触发器。funding rate 也不能跨交易所直接比较，因为结算频率、cap、clamp 和计算方式都不一样，必须先换算成统一周期，再做资产内和交易所内的分位数标准化。OI、funding、depth、liquidation、basis 的采样频率也不同，所有东西都要落到一个主时钟上，最好先用 1 分钟主时钟，底层保留 tick、100ms 或 1s 的订单簿细节。

预测市场也需要单独处理。高流动性不必然意味着高效率，尾盘尤其脆弱。真正值得采集的不是“最后价格有没有跳”，而是接近 resolution 时，推动价格到 0.95 或 0.05 所需资本是否急剧变小，YES/NO 双边深度是否失衡，spread 是否变宽，resolution rule 或 oracle 路径是否让结算变得更容易产生争议。这个角度让预测市场从“概率市场”变成了另一种 order book fragility 问题。

这份 GPT Pro 报告里的来源标记是 deep research 内部格式，不能直接当正式引用。它的用法和 Gemini 报告一样：先保存为研究材料，后面逐条核验论文、交易所文档和数据定义。它给 Kestrel 的真正价值，不在于某个阈值，而在于把最小实验压成一个明确方向：先做 BTC/ETH/SOL，统一 1 分钟主时钟，采集 OI、funding、basis、mark/index、L2 depth、slippage、cross-exchange dispersion、liquidation proxy，然后用 walk-forward replay 检验复合脆弱状态。

---

黑天鹅预测本身有原理边界。用过去预测未来，依赖一个前提：未来和过去共享某种稳定结构。时间序列模型、机器学习模型、回归模型，本质上都在利用这个前提。黑天鹅最麻烦的地方，正好在于它经常来自分布外的新组合、制度变化、反馈回路、隐藏杠杆、未知依赖关系或人类行为突然协调。历史数据里没有足够相似的样本，模型就没有可学习的稳定映射。它可能给出一个漂亮的外推，但那只是把旧世界延长了一点。

所以具体事件、精确日期、完整路径，原则上很难靠历史样本稳定推出。这个困难来自信息缺失和分布断裂，靠更大的模型也不能自动消除。系统能做的，是估计脆弱性、暴露面和异常状态：哪些地方杠杆堆得太高，哪些信道开始共振，哪些风险簇进入高分位，哪些结构已经接近临界点。

这个边界很重要。Kestrel 做的是异常雷达，不是神谕。

---

当前最好的研究问题可以这样写：

> 在 BTC 或另一个单一高流动性标的上，使用新闻切片特征 + 盘面脆弱性特征，能否在严格无未来函数的 walk-forward 测试里，比“永远不动”和简单关键词/阈值规则更早识别高风险窗口？

这个问题足够窄，也足够硬。它允许失败，而且失败也有信息量：如果简单 baseline 没有信号，Kestrel 的下一步应该回到标签、数据源和事件定义，先别急着上 BERT。

第一阶段的目标也因此很清楚：先选一个标的，把新闻切片、事件簇、标签、异常收益、pre-move、盘面脆弱性、样本权重和滚动回测跑通。只有当简单 baseline 出现可重复信号时，再考虑微调 BERT、MiniLM 或 FinBERT。模型先靠后，标签和评估先站稳。

如果要把第一版实验再压缩一点，可以先只做“风险窗口识别”。输入是过去一段时间的市场结构状态，输出是未来 1 天、3 天、7 天是否进入极端风险窗口。新闻切片先作为辅助解释层，不急着进入模型主体。这样 Kestrel 的第一块地基会更稳：先确认盘面脆弱性有没有可回放信号，再把新闻 novelty 和事件簇接进去。

---

相关研究线索先留在这里，后面逐条核验：

- Ansoff, 1975: [Managing Strategic Surprise by Response to Weak Signals](https://cmr.berkeley.edu/1975/02/18-2-managing-strategic-surprise-by-response-to-weak-signals/)
- Scheffer et al., 2009: [Early-warning signals for critical transitions](https://www.nature.com/articles/nature08227)
- Kaminsky, Lizondo, Reinhart, 1998: [Leading Indicators of Currency Crises](https://www.imf.org/external/pubs/ft/staffp/1998/03-98/kaminsky.htm)
- Betts, 1978: [Analysis, War, and Decision: Why Intelligence Failures Are Inevitable](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FB02E0C3A2E0EC5567C678044B3EB828/S0043887100010182a.pdf/analysis_war_and_decision_why_intelligence_failures_are_inevitable.pdf)
- Lazer et al., 2014: [The Parable of Google Flu](https://dash.harvard.edu/entities/publication/73120378-c3eb-6bd4-e053-0100007fdf3b)
- King & Zeng, 2001: [Logistic Regression in Rare Events Data](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1083726)
- OECD: [Strategic Foresight / Horizon Scanning](https://www.oecd.org/en/about/programmes/strategic-foresight.html)
