# 新闻发布时间不等于事件发生时间时的金融研究处理框架

## 执行摘要

当新闻发布时间不等于事件真实发生时间时，研究者如果仍把“文章时间戳”直接当作 event study 的事件时点，结论会系统性偏误：一方面会把信息泄漏、选择性披露、谣言交易与市场预期更新误写成“新闻导致反应”；另一方面会把转载、跟进、回顾、旧信息重组误判为“新增信息”，从而高估新闻信号的可交易性。成熟做法不是在单一时间戳上纠缠，而是同时保留并区分 **event time、publish time、ingest time、market reaction time** 四个时钟，并把研究对象从“单篇新闻”提升为“事件簇/事件家族”。在高频场景里，**最稳妥的锚点通常不是后续媒体报道的 publish time，而是该事件簇最早的可验证公开到达时间**；在日频场景里，还必须把盘前、盘中、盘后公告按交易时段重新映射到下一次可交易窗口。Busse 和 Green 发现价格对信息可在数秒内反应，正面报道通常在一分钟内被基本吸收；Neuhierl 发现公司新闻稿几乎即时到达投资者；Moshirian 等则说明隔夜公告会在开盘前集合竞价阶段进入价格发现，这些结果都意味着“文章发布时间”本身并不是充分的识别条件。citeturn21search0turn20search0turn20search16turn38search1turn2view0

本文的核心结论有四条。第一，**事件研究应当 cluster-first、article-second**：先把同一经济事件的多篇文本归并成事件簇，再对簇内第一篇真正新增信息、以及后续更新/转载/澄清分别建模。第二，**旧信息确认** 不能只靠文本相似度判断，还要同时看事实增量、时间差、来源层级和残余市场反应；最实用的是“三重判定”：语义/事实重叠、更新字段与时序、以及净掉市场和先前事件后的残余 AR/CAR。第三，**novelty、surprise、staleness 应当分开测**：novelty 衡量与近期历史的差异，surprise 衡量相对市场先验或共识的偏离，staleness 衡量“消息虽像新来的，但其核心事实早已在更早的信息集里存在”的程度。第四，**price-in 问题不是事后解释，而应进入识别设计**：必须显式检验 leads、估计 pre-price-in ratio、使用高频回归和安慰剂检验，并在可能时利用制度性时间差或披露制度变化做外生识别。英国宏观数据预发布权限取消后，公告前漂移明显减弱，正是处理“官方发布时间早已不是信息到达时间”的直接证据。citeturn20search19turn31search1turn31search0turn31search2turn24search2turn23search0turn22search1

以下建议的可信度可分层理解：关于四类时间定义、cluster-first 处理、非参数事件检验、以及高频 leads 检验，**置信度高**；关于具体阈值如相似度 0.85/0.92、pre-price-in ratio 0.6/0.7，应视数据源和语言而重新标定，**置信度中等**；关于用工具变量清除新闻发布内生性，理论上重要但实现依赖场景，**置信度中等偏低**。这一分层判断与现有市场微观结构、新闻研究和事件检测文献是一致的。citeturn20search7turn20search2turn22search2turn22search6turn12search0turn15search7turn24search0

## 时间定义、错位机制与识别框架

在新闻交易与事件研究中，至少应区分四个时间概念。**event time** 是经济上真正发生影响资产价值之事实的时刻，例如董事会通过回购、并购协议签署、官方统计数据正式解禁发布、事故实际发生、或公司依法披露重大事项的触发时点；**publish time** 是新闻机构、公司公告平台或监管平台对外公开文本的时点；**ingest time** 是数据供应商、终端、交易系统或者研究者本地管道第一次收到并可消费该消息的时点；**market reaction time** 则是价格、成交量、利差、深度或隐含波动率中首次出现统计上可识别响应的时点。传统 event study 往往把事件日期当作既知，但现代新闻数据清晰显示“源头时间—供应商处理时间—系统接收时间—市场反应时间”是可分离的。LSEG/Reuters 的 MRN 数据模型就把 `sourceTimestamp`、`feedTimestamp`、`firstCreated`、`versionCreated`、`transmissionTimestamp` 等字段分开维护，说明源发布、版本创建、推送传输至少在数据层面并不等价；SEC 把 8-K 定义为要求公司对重大事项作“current report”的渠道，而中国市场则以巨潮资讯、上交所、深交所等指定渠道承载正式披露。citeturn2view0turn16search6turn11search0turn11search12turn11search2turn26search0turn26search1

| 时间概念 | 经济含义 | 主要可观测代理 | 最常见错位 | 研究中的推荐用法 |
|---|---|---|---|---|
| event time | 事实真正发生或 legally/materially 触发的时间 | 官方发布时间、监管文件触发时间、最早公开文本、价格变点 | 信息泄漏、谣言、董事会/谈判先行 | 作为最终识别目标；不可观测时应估计为区间或潜变量 |
| publish time | 文本首次面向公众可见的时间 | 新闻社、公告平台、终端的公开时间戳 | 回顾稿、转载稿、盘后稿、错发后更正 | 单篇新闻研究可用，但不应默认等于 event time |
| ingest time | 研究者/系统可实际读取的时间 | vendor feed timestamp、本地 receive timestamp | 供应商延迟、网络/解析延迟、批处理 | 高频交易和毫秒研究必须优先保存并使用 |
| market reaction time | 市场首次检测到显著响应的时间 | 首次显著 midquote return、trade imbalance、spread jump、VWAP 偏移 | 预期提前 price-in、盘前反应、低流动性拖延 | 用于区分“信息到达”与“价格吸收” |

表中的定义是对披露制度、新闻供应商数据模型和高频市场反应文献的综合；其中对于高频研究，**ingest time 与本地 receive timestamp 的原始保留**特别关键，因为即便供应商已经区分 source 与 transmission，本地解析延迟仍可能改变真实可交易时间。citeturn2view0turn21search0turn20search0turn20search16

真正麻烦的不是定义，而是四个时钟之间的**系统性错位**。最常见的第一类是 **event time 早于 publish time**。这可能来自信息泄漏、选择性披露、官方预发布权限、谣言扩散、供应链或行业链上的旁证信号。SEC 的 Regulation FD 本质上就是为遏制对特定分析师或投资者选择性披露重要未公开信息而设；英国取消宏观数据对官员的预发布权限之后，公告前价格漂移显著减弱，也说明“官方发布时间之前已经有人知道”的现象并非理论想象。citeturn28search4turn28search0turn20search19turn28search11turn28search3

第二类错位是 **publish time 早于 ingest time**。这是数据工程问题而不是经济学问题，但如果忽略，就会把供应商延迟、语言翻译延迟、批处理更新、终端轮询或本地解析耗时误写成“市场慢反应”。LSEG 的机器可读新闻设计正是通过多重时间字段和版本字段把这些环节拆开，研究者如果只保存最终文章时间而不保存原始 feed/receive 时间，就无法做可靠的毫秒和秒级 event study。citeturn2view0

第三类错位是 **market reaction time 早于可观测的 publish time**。这通常意味着两种可能：要么新闻不是最早公开信息源，要么市场已经从谣言、相关资产、行业对手、期权流、解禁日程、社交媒体或私下交流中 price-in 了相当部分信息。关于谣言，Jia 等研究并购传闻发现，伴随更多 Twitter 活动的传闻会引起更强即时反应，但这种社交媒体活跃度与并购最终成真概率并不相关；Wu 等利用中国市场非交易时段的传闻澄清，进一步识别到社交媒体会放大澄清后的市场反应并妨碍价格发现。citeturn7search6turn7search14turn7search2

第四类错位是 **publish time 晚于更早的同簇文本，但市场仍对后续文本反应**。这不是“市场无效”这么简单，而更像注意力、验证、过滤、信息重组和叙事放大的综合结果。Fedyk 证明，旧信息的**重组**比简单转述更容易被专业金融从业者错认为新信息，并能引起更大的价格波动和随后反转；Duan 等关于中国市场的研究则发现，转发新闻有时比首发新闻引发更强反应，机制包括过滤、验证与放大；Jiao 等把这种“回音室”效应与投资者把重复信号当作新信号联系起来。也就是说，**旧信息确认不等于零价格效应**，但它通常不应与“首次信息到达”混成一个 event time。citeturn31search1turn31search0turn24search2

因此，一个实用识别框架应当先问四个问题：这篇文本对应的是**新事实**还是**旧事实的确认/转写/重组**；它在事件簇中的位置是**first story、update、clarification、recap 还是 commentary**；研究者手上的时间戳是**source/public/vendor/local** 哪一级；以及可见的市场反应究竟与**最早公开信息**还是与**后续注意力放大**有关。Topic Detection and Tracking 文献从一开始就把“新事件检测”“相同故事链接”“事件跟踪”分开建模，这一思路在金融新闻里并不是可选项，而是必要项。citeturn12search0turn12search5turn19search13turn15search7

## 旧信息确认与新增信息判别

把“旧信息确认”与“新增信息”分开，最稳妥的做法不是单一阈值，而是**规则层 + 表示层 + 市场检验层**三层联合。规则层利用来源、版本、标题模式和时间邻近性做高精度初筛；表示层利用文本相似度、实体链接、数值/日期对齐和事实抽取做语义与事实比较；市场检验层再看在控制市场因子和同簇先前信息后，当前文本是否还带来显著残余反应。这个结构与新事件检测、故事链接和更新摘要中的“新/旧”判定逻辑是一致的，也能吸收金融市场关于旧信息重组、转发新闻和 stale news 的经验证据。citeturn19search0turn19search13turn15search1turn31search1turn31search0turn31search2

一个可操作的判定规则表如下。这里的阈值是**工程起点而非文献共识**，必须在你自己的语料、语言和市场上用标注集重新校准。

| 判定维度 | 关键特征 | 建议起点 | 解释 |
|---|---|---|---|
| 来源层级 | 是否在更早的官方公告/8-K/交易所公告后出现 | 若后续媒体文仅复述官方文件核心事实，则先判为“确认候选” | 官方披露通常比媒体转写更接近 event time |
| 版本与更新 | 是否出现同一 story/version 链、更新/更正/回顾标记 | 同 GUID 或同一 vendor version chain 直接归为更新候选 | 供应商数据支持版本化处理 |
| 语义相似度 | 当前文与历史候选文本的 embedding cosine | >0.92 近重复；0.85–0.92 同事件候选 | 高频去重常需高阈值，跨语言可略降 |
| 词项相似度 | TF-IDF/BM25/标题 token overlap | 标题 BM25 排名前 5 或 TF-IDF cosine >0.8 | 适合快速候选召回 |
| 事实重叠 | 实体、动作、数值、日期、金额的结构化 overlap | 关键事实重叠 >0.8 且新事实数 ≤1 | “看起来像新文，但事实没加料”多在这里暴露 |
| 时间差 | 与该簇第一篇公开文的间隔 | ≤24h 多为更新/转载；24h–3d 多为跟进；>7d 重新出现需做 stale 检验 | 窗口应随事件类型调整 |
| 残余反应 | 控制先前簇信息后的 AR/CAR 是否仍显著 | 若 |CAR| 小且 p 值高，则更像确认 | 文本相似但市场仍反应，可能是验证或放大 |
| 预先 price-in | 公布前预窗口涨跌占总反应比重 | pre-price-in ratio >0.6 视为已大幅提前计价 | 适合识别泄漏/谣言/预期更新 |

上述规则的概念基础来自事件检测、更新摘要和高频新闻市场反应文献；但具体数值是为了给实务系统提供可起跑的默认值，而不是从单篇论文机械抄出的“标准答案”。citeturn15search7turn19search4turn20search2turn31search1turn32search1

在文本/时间特征上，建议至少抽取五组变量。第一组是**文本相似与重合**：标题与导语的 TF-IDF/BM25 相似度、句向量 cosine、段落级最大匹配。第二组是**事实增量**：新出现的实体、新数字、新日期、新事件触发词，尤其是 EPS、营收、指导区间、并购价格、股权比例、罚款金额、审批状态等高信息量字段。第三组是**引用与归因**：是否大量使用“此前报道”“公司在公告中表示”“根据某月某日文件”“更新前文”等指代，更像二次转写。第四组是**来源层级与可信度**：公司公告、监管文件、主流通讯社、二线媒体、自媒体/社交媒体，在法律与经济上不是同等级。第五组是**时段特征**：盘前、盘中、盘后，及与上一次同簇文本间隔，对能否交易和是否已被吸收影响很大。citeturn20search0turn16search6turn11search2turn26search0turn26search1

统计检验层不应只看“这条新闻后面有无价格动”。更关键的是看：**在控制基准收益、先前同簇信息与并发新闻后，这篇文本是否仍生成显著异常收益或异常成交**。若 event-induced volatility 显著，传统 Patell 检验可能失真；Corrado 秩检验和 Kolari–Pynnönen 的 generalized rank test 在这类场景下更稳健。一个简单但很有用的量是
\[
\text{PPI}=\frac{|CAR[-L,-1]|}{|CAR[-L,-1]|+|CAR[0,H]|+\epsilon},
\]
它衡量事件前价格已吸收的比例。若同时满足“文本高度相似”“事实几乎无增量”“PPI 很高”“公告后残余 CAR 不显著”，最合理的标签通常不是新增信息，而是**旧信息确认**。citeturn22search2turn22search6turn22search3turn20search19

一个典型例子是财报日。假设公司在 08:00 通过正式渠道披露财报，08:02 通讯社发 headline 重复 EPS、Revenue 和 Guidance，08:07 门户网站转写并加上“市场此前预期”一句，09:15 券商晨报再总结。对研究者而言，真正应锚定的不是 09:15 的晨报稿，也通常不是 08:07 的门户稿，而是**该事件簇最早的可交易公开到达时间**，若官方披露可被机器或终端即时读取，则官方时间更接近 event time；其后多数报道应当被处理为 update/confirmation/recap。SEC 对 8-K 的 current report 定位、中国市场的指定信息披露平台制度，以及高频市场对新闻“数秒到数分钟”反应的证据，都支持这一处理。citeturn16search6turn11search2turn26search0turn26search1turn21search0turn20search0

相反，若 13:00 先有社交媒体并购传闻，13:05 主流媒体跟进，16:00 公司回应“不予置评”，隔天 08:00 正式签约公告出现，那么这四条文本不能简单当成同一篇新闻的重复。更合理的做法是把它们组织成**同一事件家族**下的不同原子事件：rumor、follow-up、clarification、definitive agreement。这样既能保留传闻交易与澄清交易，也能避免把正式签约错当成只是“旧闻重发”。关于中国市场与欧美市场的谣言—澄清—价格发现关系，现有研究已经给出直接证据。citeturn7search6turn7search14turn7search2

下面给出一个推荐的伪代码框架。它适用于英文与中文新闻，但前提是你有统一的实体链接、句向量和事实抽取工具。

```python
def classify_news_article(article, history_cluster, market_data):
    # 1. 候选召回
    candidates = retrieve_candidates(
        entity=article.main_entity,
        time_window_days=30,
        title_bm25_topk=20,
        embedding_topk=50
    )

    # 2. 规则层
    same_official_doc = match_official_filing(article, candidates)
    same_version_chain = match_vendor_version(article, candidates)

    # 3. 表示层
    sim_max = max(embedding_cosine(article, c) for c in candidates)
    tfidf_max = max(tfidf_cosine(article, c) for c in candidates)
    fact_overlap = max(fact_jaccard(article, c) for c in candidates)
    new_fact_count = count_unseen_facts(article, history_cluster)

    # 4. 市场层
    pre_car = abnormal_return(market_data, window=(-30, -1), anchor=article.ingest_ts)
    post_car = abnormal_return(market_data, window=(0, 30), anchor=article.ingest_ts)
    ppi = abs(pre_car) / (abs(pre_car) + abs(post_car) + 1e-8)
    p_value = robust_event_test(market_data, anchor=article.ingest_ts)

    # 5. 决策
    if same_version_chain:
        return "update_or_duplicate"

    if same_official_doc and new_fact_count == 0:
        return "old_info_confirmation"

    if sim_max > 0.92 and fact_overlap > 0.80:
        return "duplicate"

    if sim_max > 0.85 and fact_overlap > 0.80 and new_fact_count <= 1 and ppi > 0.60 and p_value > 0.10:
        return "old_info_confirmation"

    if sim_max > 0.85 and new_fact_count >= 2:
        return "same_event_incremental_update"

    return "new_event_or_new_atomic_event"
```

这个伪代码本质上把 TDT 的“新/旧故事判定”、金融文本的“旧信息重组”、以及事件研究中的“残余市场反应”结合到了一个统一的工程流程里。citeturn12search0turn19search13turn31search1turn22search2turn22search6

## Novelty、Surprise 与 Staleness 的度量

三者经常被混用，但最好分别定义。**novelty** 回答“这篇文本相对最近可得信息是否新”；**surprise** 回答“这篇文本相对市场事前先验或共识是否意外”；**staleness** 回答“这篇文本虽然当前送达，但其核心事实是否早已存在于更早的信息集中”。Mizuno 等把 novelty 定义为与先前新闻相似度的逆，并把 topicality 定义为同一时点被多家媒体同步报道的程度；Fedyk 则强调“旧信息重组”的误导性；Birz 直接研究 stale macro news 对股市的影响；Duan 发现 forwarded news 在中国市场会通过验证与放大机制影响交易。把这三者拆开，才能避免把“传播强”误当成“信息新”。citeturn32search1turn31search1turn31search2turn31search0

一个实用的定义体系如下。对新到达文本 \(x_t\)，令 \(H^{recent}\) 是过去 \(W_r\) 内同实体/同主题的历史集合，\(H^{long}\) 是更长窗口 \(W_l\) 的历史集合。

\[
N(x_t)=1-\max_{h \in H^{recent}} \text{sim}(x_t,h)
\]

\[
S(x_t)=\max_{h \in H^{long}} \text{sim}(x_t,h)\cdot \left(1-e^{-\Delta t(h,t)/\tau}\right)
\]

\[
\text{Surprise}_{num}=\frac{\text{Actual}-\text{Consensus}}{\sigma(\text{Forecasts})}
\]

\[
\text{Surprise}_{text}=\alpha \cdot \text{LMNLL}(x_t\mid \mathcal{B}_{firm,event})+\beta \cdot \|e(x_t)-\mu_{firm,event}\|+\gamma \cdot \text{NumDev}(x_t)+\delta \cdot (1-\text{KBOverlap}(x_t))
\]

这里的思想是：novelty 面向近期历史，staleness 面向长历史；同一篇文章可以“对最近一天很新”，但“对过去三个月并不新”，这正是许多“旧信息重新包装”的典型形态。对宏观定量公告，surprise 最好用实际值相对市场预期的标准化偏离；日本宏观公告文献就把“surprise”定义为实际值与市场预测均值之差。对非结构化文本，则需要把语言模型 surprisal、语义偏离、数值偏离和知识库差分合成。citeturn35search18turn32search1turn19search0turn14search0turn14search9

基线选择比公式本身更关键。对**高频个股新闻**，建议用“同 ticker × 同事件类型”作为主基线，并设三层窗口：短窗口 \(6\text{h}–24\text{h}\) 用于重复/更新识别，中窗口 \(3\text{d}–7\text{d}\) 用于持续事件跟踪，长窗口 \(30\text{d}–90\text{d}\) 用于 stale/recap 识别。对**日级研究**，可把窗口扩为 \(1\text{d}, 3\text{d}, 30\text{d}, 180\text{d}\)。对**双语或跨语种新闻**，应把中文与英文映射到共享向量空间，例如 multilingual SBERT 或 LaBSE，否则跨语言 duplicate 和同簇归并会严重漏检。citeturn13search1turn14search0turn14search9turn15search0turn32search1

下面的比较表给出几类主流度量方法的权衡。表中“准确性/实时性/可扩展性/实现复杂度”的高低，是面向实际工程部署的粗粒度判断，不是模型榜单上的绝对优劣。

| 方法 | 核心输入与公式 | 适合测什么 | 准确性 | 实时性 | 可扩展性 | 实现复杂度 | 主要优点 | 主要缺点 |
|---|---|---|---|---|---|---|---|---|
| TF-IDF / BM25 | 稀疏词项向量；cosine 或 BM25 | duplicate、标题级近重复、快速召回 | 中 | 高 | 高 | 低 | 快、可解释、适合百万级候选召回 | 对改写、跨语言、隐式同义较弱 |
| SBERT / Finetuned sentence embeddings | 句/文档密向量 cosine | same-event、semantic novelty | 高 | 中高 | 高 | 中 | 对改写和语义等价更稳 | 需要向量索引与领域微调 |
| Multilingual SBERT / LaBSE | 跨语言共享向量空间 | 中英混合新闻的同簇识别 | 高 | 中 | 高 | 中 | 直接支持跨语种归并 | 对财务数字与细粒度实体仍需补充模块 |
| 语言模型 surprisal / entropy | token NLL、cross-entropy、熵差 | textual surprise、异常叙事 | 中高 | 中 | 中 | 高 | 能捕捉“写法罕见”与先验偏离 | 容易把文风差异误判为经济 surprise |
| 知识库/公告差分 | 与 8-K、公告、KB 的事实 overlap | staleness、确认稿、官方复述 | 高 | 中 | 中 | 中高 | 对“旧信息确认”很强 | 依赖事实抽取和实体链接质量 |
| 混合指标 | embedding + facts + market residual | novelty + staleness + tradability | 最高 | 中 | 中 | 高 | 最贴近交易与研究目标 | 标定成本最高 |

这张表综合了信息检索、句向量、跨语言嵌入和金融新闻研究的主流做法：TF-IDF 的信息论解释可追溯到 Aizawa；BERT、SBERT 和其多语扩展为语义判定提供了标准工具；LaBSE 适合跨语种对齐；而“与历史文本相似度的逆”作为 novelty 、“与同时段相似报道数”作为 topicality 的思想，则在新闻金融研究里已有明确应用。citeturn13search2turn13search0turn13search1turn14search0turn14search9turn32search1

如果目标是**交易而不是纯文本分类**，我建议不要单独使用任一指标，而是构造分层度量：

\[
\text{NoveltyScore}=0.5N_{embed}+0.2N_{title}+0.3N_{facts}
\]

\[
\text{StalenessScore}=0.6S_{long}+0.2\text{OfficialPreexists}+0.2\text{PrePriceIn}
\]

\[
\text{TradableSurprise}= \text{Surprise}_{text/num}\times \text{NoveltyScore}\times (1-\text{StalenessScore})
\]

其中 `OfficialPreexists` 是布尔或概率指示变量，表示该事实是否已在更早的正式披露/可信来源中存在；`PrePriceIn` 则可由前述 PPI 或 leads 回归得到。这样的好处是：即便 forwarded news 或 stale news 仍会触发注意力型波动，系统也能把它们与“真正新信息”分离。citeturn31search0turn31search2turn24search2

## 事件簇归并与金融新闻标签体系

把多条新闻归并到同一事件簇，首先要区分 **原子事件** 与 **事件家族**。原子事件是一个可以被唯一事实元组刻画的经济事实，例如“公司发布 Q2 财报”“并购协议签署”“监管处罚决定公布”；事件家族则是一串围绕同一议题的相关文本，例如“并购传闻—媒体跟进—公司回应—正式签约—并购失败”。如果把整个家族压成一个簇，会丢失谣言与澄清的经济含义；如果每篇文章都拆成独立事件，又会把确认稿、转载稿和 recap 重复计数。TDT 的任务分解、event threading、entity-aware online clustering、event-centric knowledge graphs 与 event linking 文献都支持这种“两层结构”。citeturn12search0turn15search3turn15search7turn34search11turn34search15

推荐的归并流程是：**先做候选召回，再做在线分配，最后做周期性层级合并**。候选召回阶段依赖实体链接、时间窗和 ANN 向量搜索；在线分配阶段对“文章—簇”打分；周期性层级合并则用于把因为跨语言、跨来源、长时延而裂开的簇重新整合。对打分函数，我建议使用一个可解释的线性或树模型，而不是完全黑箱：

\[
\text{Score}(d,c)=w_t f_t(\Delta t)+w_e \text{EmbSim}(d,c)+w_f \text{FactOverlap}(d,c)+w_n \text{NumMatch}(d,c)+w_s \text{SourceHierarchy}(d,c)+w_g \text{GraphConsistency}(d,c)
\]

其中 `GraphConsistency` 可以编码“rumor 不应与 definitive agreement 直接当作 duplicate”“澄清与传闻应在同一父簇但不同子簇”等时序与因果关系。时间—地点—实体信息在事件跟踪中的作用、用命名实体改进 story link detection、以及把新闻组织成事件中心知识图谱的做法，都为这个设计提供了直接支持。citeturn32search6turn15search1turn34search1turn34search11

```mermaid
flowchart TD
    A[原始新闻流] --> B[统一时区与交易日历]
    B --> C[语言检测与标题/正文分离]
    C --> D[实体链接]
    C --> E[事件触发词与事实抽取]
    C --> F[向量化与ANN召回]
    D --> G[候选簇生成]
    E --> G
    F --> G
    G --> H[文章-簇打分]
    H --> I{分数是否超过阈值}
    I -- 是 --> J[并入现有原子事件簇]
    I -- 否 --> K[新建原子事件簇]
    J --> L[更新簇中心、事实表与时间线]
    K --> L
    L --> M[构建事件家族DAG]
    M --> N[去重/更新/澄清/传闻标签]
    N --> O[输出研究样本与交易信号]
    L --> P[周期性层级合并]
    P --> M
```

这个流程图对应的实例可以很直观。假设出现以下四条新闻：
A：09:31 “彭博称 X 正在洽购 Y”；
B：09:33 “华尔街日报跟进相同传闻”；
C：16:05 “X 提交 8-K，宣布签署并购协议”；
D：16:18 “路透转写 8-K 并补充股价反应与分析师评论”。
合理组织应是：A 与 B 归入“传闻原子簇”，C 是“正式并购原子簇”，D 多数情况下并入 C 作为 update/secondary report；A/B/C/D 共同挂在“X–Y 并购事件家族”下面。这样既保留 rumor trading，也避免把 D 错判为新的 event time。关于谣言、澄清与最终事件的市场含义区别，现有中外文献都支持这种建模。citeturn7search6turn7search14turn31search1turn31search0

在金融新闻打标签时，我不建议只做单标签“利好/利空/中性”。更稳妥的是**层级化、多标签**。一个可落地的 taxonomy 如下：

| 层级 | 说明 | 建议标签 |
|---|---|---|
| 信息状态层 | 这篇文本在事件簇中的角色 | first story / update / duplicate / recap / correction / rumor / clarification / commentary |
| 事件类型层 | 经济实质 | earnings / guidance / M&A / financing / dividend / buyback / insider / litigation / regulation / product / supply-chain / macro |
| 证据层 | 信息来源强弱 | official filing / company PR / major wire / secondary media / social media / forum |
| 情绪层 | 方向与强度 | positive / negative / neutral / mixed |
| 时态层 | 事件指向过去、现在或未来 | past / present / near-future / distant-future |
| 可交易层 | 对事件研究和交易的最终用途 | tradable-new / tradable-update / already-priced / non-actionable |

这个 taxonomy 不是凭空发明的，而是基于多套官方或行业分类体系的综合：IPTC Media Topics 提供了新闻主题树，Dow Jones/Factiva 提供 subjects 和 taxonomy API，RavenPack 公开说明其事件分类覆盖 7,000 以上 topic/event categories，SEC 8-K 则提供了正式公司重大事项分类框架。我的建议是在这些体系上**再叠加“信息状态层”和“可交易层”**，因为它们恰好是金融研究里最缺的一层。citeturn16search1turn16search9turn16search21turn16search3turn16search7turn16search4turn16search12turn16search6

自动化标注应采用“三源合流”。第一源是**规则/弱监督**：标题词、来源域名、正式披露时间、交易所 category、固定短语、数字模板、版本字段等，使用 Snorkel 之类框架把多种 labeling functions 合成为概率标签。第二源是**远程监督**：把新闻与 8-K、巨潮公告、交易所公告等正式文件在实体和时间上匹配，自动投射事件类型与官方性。第三源是**约束式 LLM 标注**：要求模型只在 schema 允许的类别中输出 JSON，并提供 evidence span。对低置信度、重磅事件和 rare label，再进入人工复核。弱监督和主动学习的组合对多标签文本任务尤其有效。citeturn17search0turn18search0turn18search20turn11search2turn26search0turn26search1

人工校验流程也不该简陋。建议采用双人独立标注 + adjudication，且抽样必须**按标签频率和市场影响分层**，否则稀有但关键的 rumor/clarification/correction 类会被平均指标淹没。对于样本不平衡，首选类别加权或 focal loss，而不是盲目 SMOTE 式过采样文本；评估上应同时报告 micro-F1、macro-F1、per-label PR-AUC、校准误差和层级一致性。Fujino 等早就指出多标签文本分类应同时关注 macro 与 micro F1；focal loss 则是处理极端不平衡 hard examples 的经典方案。citeturn17search3turn17search2turn18search11

## 可复现实验设计与 price-in 识别

可复现实验的第一原则是：**原始时间戳永不覆盖，只新增统一字段**。至少保存 `event_time_est`、`publish_ts_source`、`publish_ts_vendor`、`ingest_ts_local`、`market_anchor_ts` 五列，其中 `event_time_est` 允许为空或区间；所有时间统一到 UTC，再映射到交易所本地时区和交易日历。对美国股票通常还要区分 regular session、pre-market、after-hours；对 A 股则要显式处理午间休市、盘后公告和次日开盘映射。SEC、CNINFO、上交所、深交所和 LSEG 的公开体例都说明：正式披露渠道与供应商时间是可分离对象，研究数据库里不能只留一个 `timestamp` 字段。citeturn11search0turn11search12turn11search2turn26search0turn26search1turn2view0

数据预处理建议按如下顺序展开。先做**时区统一与交易时段映射**，再做**文章去重/版本链整理**，然后做**实体链接与事件类型识别**，接着用**候选召回 + online clustering** 得到事件簇，再在簇级别产生研究样本。对于文本字段，标题与正文必须分开；对供应商版本，要保留 firstCreated 与 last version，不要只用最终版本覆盖早期版本；对中文和英文，尽量在共享 embedding 空间内处理，否则同一事件会被语言切碎。GDELT、FNSPID、FinChina SA 之类数据资源说明，多源、多语、长时间跨度文本完全可做，但前提是你有严格的时间与语料工程。citeturn25search2turn25search9turn36search0turn37search0

在事件研究模型上，**簇级事件研究**比**单文级事件研究**更适合回答“信息首次到达何时发生”。日级场景可用标准 market model 或 Fama-French 框架计算 AR/CAR；Brown 和 Warner 表明日数据上的标准程序通常表现良好。高频场景可用分钟级 midquote return、trade return 或 VWAP 偏移构造异常反应，并用 market-wide benchmark 或 matched-control portfolio 去掉共同冲击。若关心交易执行，可额外定义
\[
I^{VWAP}_{[0,H]}=\frac{VWAP_{[0,H]}-Mid_{0^-}}{Mid_{0^-}}\times \text{sign}(\hat{s})
\]
其中 \(\hat{s}\) 是根据新闻方向或订单方向得到的买卖方向估计；这样能把“价格变了”与“能不能按可接受成本成交”分开。citeturn38search1turn21search0turn20search0turn22search0

统计检验上，建议至少并行报告三类结果：参数 t 检验、Corrado 秩检验，以及 generalized rank test。原因很简单：新闻事件往往伴随波动率突然放大，而 Patell 类标准化检验在 event-induced variance 下可能失真，Marks 甚至指出 Patell 在某些设置下会过度拒绝真空假设。对 multi-day windows 和高波动新闻，GRANK 往往更稳。citeturn22search2turn22search6turn22search3

placebo tests 和 robustness checks 不能省，而且要针对“price-in”问题定制。最低配置应包括四类。其一，**同公司同钟点非新闻日伪事件**，检验时段效应。其二，**同公司未来文本回填的伪对照**，检验是否把任何高波动时段都错配给新闻。其三，**簇内随机重排**，检验文章顺序是否为假象。其四，**更换相似度模型与时间窗口网格**，检验旧信息确认与 same-event clustering 的稳健性。若结论只在单一 embedding 或单一 24 小时窗口下成立，通常不值得信。citeturn15search7turn19search0turn32search1

处理市场提前 price-in，我建议把它分成**诊断、控制、识别**三步。诊断层用 leads/lags 回归：
\[
r_{i,t}=\alpha_i+\sum_{k=-K}^{L}\beta_k \text{NewsShock}_{i,t+k}+\Gamma X_{i,t}+\varepsilon_{i,t}
\]
若 \(k<0\) 的 leads 显著，说明价格在新闻到达前已发生系统性变化；这既可能是泄漏，也可能是预期管理、谣言或其他来源的先行公开。Lin 等对美国国债市场的研究发现，市场在新闻到达前五分钟效率更低，正好说明发布前窗口本身就值得单独建模；Kurov 等关于英国宏观公告的结果更直接表明，预发布访问会制造公告前价格漂移。citeturn35search19turn20search19

控制层应显式加入 **pre-event trend tests**、**pre-price-in ratio**、以及“同簇先前文章”的控制变量。这里要注意，Roth 关于 event-study pre-trend test 的提醒虽然来自 DID 文献，但其逻辑同样适用于金融研究：预趋势检验有用，但不能把“检验不过就删样本”当成万灵药，因为检验本身可能低功效，而且 anticipation 与 confounding 会混在一起。金融研究中更稳的一种做法是：把预窗口本身当成一个要估计的对象，而不是只把它当成应该为零的 nuisance。citeturn23search0turn22search1turn22search20

识别层则要区分**可外生锚定的场景**与**内生发布场景**。前者包括官方定时宏观公告、交易所定点公告、8-K/巨潮等正式披露；在这些场景里，surprise 可用“实际值减共识”构造，并用超短窗直接测 market reaction。后者则包括媒体报道、研究员评论、社交媒体、转发新闻和评论稿；这时 publication 本身带有新闻室选择与注意力内生性。可以探索的识别工具包括：披露制度变化、盘后/盘前的时间窗口制度、非交易时段澄清、外生的媒体覆盖强度变化、新闻室拥挤度或同版面竞争等。英国预发布规则变化、信用评级盘后时点选择、隔夜公告对开盘前价格发现的影响，以及 Financial Times 覆盖对个股波动的因果证据，都说明“发布时间选择”本身可以被制度与媒介结构影响。citeturn20search19turn20search10turn20search16turn24search0

如果研究目标是“新闻交易”，而不是“新闻与价格是否相关”，我建议最终信号用下面的逻辑筛选：只有当 **Novelty 高、Surprise 高、Staleness 低、Leads 不显著、且 post-window 残余反应显著** 时，才把文章/事件簇标成可交易新增信息；只要其中任一条件失败，信号就转为 watchlist、confirmation 或 attention-only。这个规则与高频市场快速吸收新闻、旧信息重组仍会吸引注意但更容易反转、以及 rumor/social amplification 干扰价格发现的文献证据是相容的。citeturn21search0turn31search1turn31search0turn24search2turn7search6

## 代表性论文、方法与数据集

下面先列英文核心文献，再列中文与中国市场相关文献，最后列官方数据源与常用数据集。表中“可复现性”是按公开性、代码/数据可得性和供应商限制综合判定；点击引文即可访问原始页面或官方来源。

### 英文核心文献与方法

| 文献 | 核心贡献 | 与本题的直接关系 | 可复现性 |
|---|---|---|---|
| Brown & Warner, 1985《Using daily stock returns: The case of event studies》 citeturn38search1 | 奠定日频 event study 的基础结论，指出日收益事件研究通常表现良好 | 适合作为日级研究的基准方法与误差认知起点 | 高 |
| Busse & Green, 2002《Market efficiency in real time》 citeturn21search0 | 发现市场对节目中的股票报道数秒内反应，正面报道通常一分钟内被基本吸收 | 直接说明 market reaction time 往往远短于日频粒度 | 中 |
| Neuhierl et al., 2013《Market Reaction to Corporate Press Releases》 citeturn20search0 | 统一考察公司新闻稿的市场反应 | 说明 corporate PR 几乎即时到达投资者，适合研究 publish 与 reaction 的近同步 | 中 |
| Groß-Klußmann & Hautsch, 2011《Using automated text analytics to quantify high frequency market reactions…》 citeturn20search2 | 用高频公司新闻流研究 relevance、novelty、direction 与市场反应 | 把新闻 metadata 与高频反应连接起来，是 novelty 建模的重要金融文献 | 中 |
| Fedyk et al., 2023《When can the market identify old news?》 citeturn31search1 | 证明旧信息重组比简单转述更能误导投资者并引发价格反应 | 是“旧信息确认≠无市场反应”最关键的证据之一 | 中 |
| Birz, 2017《Stale economic news, media and the stock market》 citeturn31search2 | 研究 stale 宏观新闻为何在已公开后仍与未来收益相关 | 直接支持 stale news 不应简单视为零信息量 | 中 |
| Duan et al., 2024《When echoes surpass voices》 citeturn31search0 | 研究中国股市中 forwarded news 与 novel news 的差异 | 支持“转发/验证/放大”机制，适合理解 secondary reports | 中 |
| Jia et al., 2020《Can social media distort price discovery?》 citeturn7search6 | 表明社交媒体对并购传闻的放大会扭曲价格发现 | 是 rumor trading 与注意力放大的核心证据 | 中 |
| Kurov et al., 2022《Drift Begone! Release policies and preannouncement price drift》 citeturn20search19 | 用英国制度变化识别公告前漂移 | 直接告诉研究者如何识别并处理 pre-price-in 与信息泄漏 | 中 |
| Corrado, 1989 与 Kolari-Pynnönen, 2011 citeturn22search2turn22search6 | 提供稳健的非参数事件研究检验 | 在新闻事件引发波动率大幅变化时尤其重要 | 高 |

### 中文与中国市场相关文献

| 文献 | 核心贡献 | 与本题的直接关系 | 可复现性 |
|---|---|---|---|
| 张同明，2021《股票市场投资者情绪指数研究综述》 citeturn30search12 | 综述投资者情绪指标三大类构造方法 | 适合构建 sentiment / attention / surprise 的中国语境基线 | 中 |
| 徐维军，2022《基于超短线文本和价量信息的股票及股指期货预测综述》 citeturn10search4 | 综述超短线文本与价量联合预测 | 对秒级/分钟级中文新闻交易研究尤其有用 | 中 |
| 刘政昊，2022《面向应急管理的金融突发事件事理知识图谱构建与分析研究》 citeturn9search10 | 讨论金融突发事件的事理知识图谱 | 适合把新闻 cluster 升级为 event-family / causal graph | 中 |
| Shen et al., 2022《Measuring news media sentiment using big data for Chinese stock markets》 citeturn31search11 | 用 GDELT 构造中国股市新闻情绪指标 | 说明中国市场也可基于开放多语新闻源做系统研究 | 中 |
| Zhang et al., 2013《Open source information, investor attention, and asset pricing》 citeturn31search17 | 用百度搜索刻画投资者关注 | 对“文章已发但是否被市场真正吸收”提供 attention proxy | 中 |
| Zhang, 2024《Rumors and price efficiency in stock market》 citeturn7search2 | 使用投资者互动平台的 rumor verification 数据 | 对中国市场 rumor trading、mispricing 与 crash risk 的研究很直接 | 中 |
| Wu, 2022《Does social media distort price discovery? Evidence from rumor clarifications》 citeturn7search14 | 利用非交易时段澄清做识别 | 适合 price-in 与 rumor clarification 的因果研究 | 中 |
| Peng et al., 2024《Microstructure of the Chinese stock market》 citeturn31search4 | 回顾中国股市微观结构、价格形成与制度约束 | 为 A 股事件研究的交易时段、制度与微观结构处理提供背景 | 高 |

### 官方数据源与常用数据集

| 数据源/数据集 | 类型 | 主要内容 | 与本题的关系 | 可复现性 |
|---|---|---|---|---|
| SEC EDGAR APIs / Indexes citeturn11search0turn11search8turn11search12 | 官方披露 | 10-K、10-Q、8-K、索引、JSON API | 适合构建官方 event time、远程监督与 KB 对照 | 高 |
| 巨潮资讯 / 深证信数据服务 citeturn11search2turn11search6 | 官方披露 | 沪深北公告、数据接口 | A 股正式披露锚点与标签来源 | 中高 |
| 上交所 / 深交所信息披露页面 citeturn26search0turn26search1turn26search4 | 官方披露 | 公告检索、规则、最新公告 | 中国市场官方 event anchor 与制度信息 | 高 |
| LSEG / Reuters MRN 文档 citeturn2view0 | 供应商文档 | source/feed/transmission/version timestamps | 研究 publish vs ingest 的首选官方说明 | 中 |
| RavenPack News Analytics citeturn16search4turn16search12turn29search9 | 商业新闻元数据 | 实时新闻、实体、事件分类、情绪、相关性等 | 适合研究 novelty/relevance/event categories | 低到中 |
| Dow Jones Factiva / ENF / Taxonomy API citeturn16search3turn16search7turn16search23 | 商业新闻与taxonomy | subjects、companies、industries、elementized feed | 适合标签体系和主题层级构建 | 低到中 |
| GDELT Event + GKG citeturn25search2turn25search9turn11search9turn25search0 | 开放多语新闻数据库 | 事件、主题、实体、语气、15 分钟更新 | 适合开放研究、多语与跨市场样本扩展 | 高 |
| NIST/LDC TDT 语料 citeturn12search0turn12search5turn12search8 | 事件检测基准 | 新事件检测、故事链接、跟踪 | 适合训练/评估 clustering 与 new/old story detection | 中 |
| FNSPID citeturn36search0turn36search3turn36search18 | 开源学术数据集 | 时间对齐的价格与新闻 | 做可复现实验非常方便，适合英文学术复现 | 高 |
| FiQA 2018 citeturn36search5turn36search1 | 金融 NLP benchmark | aspect sentiment 与金融 QA | 可用于 sentiment/surprise 子模块 | 高 |
| Financial PhraseBank citeturn36search2turn36search17 | 金融情感语料 | 4,840 句金融文本人工标注 | 适合轻量金融情绪与方向训练 | 高 |
| FinChina SA citeturn37search0turn37search4 | 中文金融情感数据集 | 中文细粒度金融情感 | 适合中文新闻标注与模型微调 | 高 |
| Weibo21 / MDFEND 相关数据 citeturn37search3turn37search14 | 假新闻/多域语料 | 多域真假新闻，含 finance 域 | 适合 rumor / fake-news / misinformation 子任务 | 中高 |

## 结论与研究路线图

如果只保留一句结论，那就是：**研究者真正要研究的不是“这篇文章何时发布”，而是“这条经济事实何时第一次进入市场可得信息集，以及后续文本是新增、验证还是回音”**。event time、publish time、ingest time、market reaction time 如果不分开，新闻交易会把旧信息确认交易错写成新信息 alpha，event study 会把泄漏、预期更新与媒体放大混成单一公告效应。现有披露制度、供应商数据模型、高频反应文献和 rumor/stale news 研究其实已经足够说明：**单篇新闻时间戳不是识别策略，只是原始输入字段**。citeturn2view0turn21search0turn20search0turn31search1turn31search0turn20search19

短期内，最值得立即实施的不是更复杂的模型，而是更干净的研究设计。第一步，数据库层面保留四类时间戳，并记录本地 receive timestamp。第二步，先做高精度去重和事件簇归并，再谈 article-level alpha。第三步，为每篇文本同时计算 novelty、staleness、surprise 与 pre-price-in ratio，并把“旧信息确认/同簇更新/正式澄清/评论稿”明确区分。第四步，在所有回归和事件研究中并行报告 leads/lags 与非参数检验。只要这四步做到位，多数“新闻可预测收益”的假象会迅速收缩，但真正稳健的结果会更可信。对这些建议，我的置信度是**高**。citeturn22search2turn22search6turn23search0turn20search19turn15search7

中期研究路线应当从“文本相似”升级到“事实相似 + 事件家族结构”。最实际的方向包括：把实体、动作、数值、日期抽成事实表；建立 rumor—clarification—official filing—media recap 的 family DAG；对 cluster 内文章做边际贡献分解，明确哪一篇带来了真正的新事实，哪一篇只是验证和放大。这个阶段可以开始引入 multilingual embedding、事实抽取、知识库比对和弱监督标注。对这些建议，我的置信度是**中高**。citeturn15search7turn34search11turn34search15turn17search0turn14search0turn14search9

长期研究方向则有两条。一条是**因果识别**：围绕披露制度变化、盘后时点选择、非交易时段澄清、媒体覆盖外生波动，识别新闻传播本身对价格与波动的因果影响，而不是只做相关性。另一条是**跨语种、跨来源、跨层级 event graph**：把公司公告、监管文件、主流新闻、社交媒体与市场数据整合到同一事件图结构中，用于同时研究首次信息到达、注意力传导与最终价格发现。这两条路最难，但也最有研究价值。就可行性而言，我的置信度是**中等**：文献与数据基础已经够用，但真正做扎实，需要很强的数据工程与标注治理。citeturn24search0turn20search10turn20search16turn7search14turn34search1turn34search11

最后给出一个简化的决策原则表，供实务直接落地：

| 建议 | 优先级 | 置信度 |
|---|---|---|
| 所有研究保留四类时间戳，不再只留单一 timestamp | 最高 | 高 |
| 以事件簇最早公开可交易时间作为主锚点，而非每篇媒体稿的 publish time | 最高 | 高 |
| 用“三重判定”识别旧信息确认：相似度 + 事实增量 + 残余市场反应 | 最高 | 高 |
| novelty、surprise、staleness 分开测，并显式构造 pre-price-in ratio | 高 | 高 |
| 对 rumor、clarification、official filing 建立事件家族而非简单去重 | 高 | 中高 |
| 高频研究优先使用 ingest/local receive time；日级研究重映射盘前盘后公告 | 高 | 高 |
| 重要结论至少并行报告 Corrado/GRANK 与参数检验 | 中高 | 高 |
| 能做因果识别时，优先利用制度变更、非交易时段和外生媒体冲击 | 中 | 中 |

这份路线图的含义很简单：**先把时间对齐与事件归并做对，再讨论新闻是否能交易；先问市场是不是早就知道了，再问新闻有没有“预测力”**。多数研究失败，不是模型不够深，而是把 publish time 错当成了 information arrival。citeturn21search0turn20search19turn31search1turn31search2turn24search2