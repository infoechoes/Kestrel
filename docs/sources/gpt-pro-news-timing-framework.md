# GPT Pro Deep Research：新闻时间错位处理框架

原始文件：`docs/sources/originals/gpt-pro-news-timing-deep-research-2026-06-01.md`

这份材料来自 GPT Pro deep research，主题是“新闻发布时间不等于事件发生时间”时，金融研究应如何处理事件时间、旧信息确认、新增信息、price-in 和标签泄漏。

它对 Kestrel 最重要的贡献，是把新闻层的识别问题从“这条新闻后面涨没涨”改写成：

> 这篇文本在事件簇里处于什么位置？它相对已有信息还有多少新增事实？市场是否早已在更早的信息集中 price in？

材料提出的高价值方向：

- 事件研究应 cluster-first、article-second。
- 最稳妥锚点通常是事件簇最早的可验证公开到达时间，而不是后续媒体稿的发布时间。
- 旧信息确认要同时看语义重合、事实增量、来源层级、时间差和残余市场反应。
- novelty、surprise、staleness 必须拆开定义。
- price-in 不是事后解释，应进入识别设计。
- 需要显式检验 pre-move、leads、residual abnormal return 和安慰剂反应。

它也给出了一条 Kestrel 可落地的工程方向：

```text
candidate recall -> event clustering -> novelty/staleness scoring -> residual market reaction test -> label / downweight / discard
```

当前状态：研究线索。报告中的 deep research 引用标记不能直接作为正式引用，后续需要逐条核验原始论文和数据定义。
