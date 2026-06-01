# Gemini 调研：新闻时间错位与金融市场研究

原始文件：`docs/sources/originals/新闻时间错位与金融市场研究.docx`

这份材料来自 Gemini，主题是异步金融新闻、事件消解、市场预期、算法交易和标签构建。它补强了 Kestrel 的新闻层：新闻发布时间不等于事件发生时间，文本到达也不等于市场第一次接收信息。

它对 Kestrel 最有价值的地方，是把新闻交易拆成四个时间：

- event time：真实事件发生或经济事实触发的时间。
- publish time：新闻、公告或媒体文本公开的时间。
- ingest time：系统或数据供应商实际收到并可消费文本的时间。
- market reaction time：价格、成交、深度或波动率出现可检测反应的时间。

这直接支持 Kestrel 后续采用 cluster-first 而不是 article-first。单篇新闻不应该天然被当成一个独立冲击。更合理的对象是事件簇中的新闻切片：rumor、first report、update、clarification、analysis、repost。

材料中还提到几个与 Kestrel 标签设计相关的方向：

- novelty / staleness / surprise 应分开测量。
- 旧信息确认不能简单标为无影响，因为注意力放大和验证效应本身也可能触发交易。
- 固定窗口标签容易扭曲真实交易路径。
- triple barrier labeling 更接近真实交易里的止盈、止损和最大持有时间。
- purging / embargoing 对时间序列评估很重要，否则回测容易泄漏。

当前状态：研究线索。里面的论文、阈值、商业数据集描述和方法结论需要逐条核验后，才能进入正式 benchmark 规则。
