# 重大市场灾害与异常结算前的临界盘面状态研究

## 执行摘要

这份研究的核心结论很直接：**存在可观测的“临界盘面状态”，但它几乎从来不是由单一指标触发，而是由“杠杆拥挤 + 流动性变薄 + 跨市场错位 + 清算密度靠近现价”同时出现时才具备较高预警价值。**在加密永续与交割合约中，最有前瞻性的不是“成交量放大”或“价格已经开始崩”，而是更早出现的**未平仓合约扩张与方向性偏置**、**资金费率与基差的极端化**、**盘口深度退化与冲击成本上升**、**交易所间价差扩大**，以及**清算热区向现价收敛**。这与传统限价簿文献对“订单流失衡主导短期价格、且其影响斜率与市场深度成反比”的发现一致，也与闪崩研究中“表面点差平稳但深度层流动性迅速恶化”的证据吻合。加密永续合约定价研究也表明，资金费率本质上是用来把永续价格锚定回现货的反馈机制；当这一锚定开始失灵，basis 与 funding 的异常就不再只是“贵/便宜”，而是在暴露市场吸收杠杆的能力正在下降。citeturn27search4turn28view4turn35view0turn34view3turn36search1

按时间窗看，**事件前 7 天**最值得盯的是“慢变量”：OI 累积扩张、累计 funding、持续性正/负 perp basis、跨交易所价差分散度、IV-RV 裂口；**事件前 3 天**最关键的是“结构脆弱化”：0.1%–0.5% 深度下降、冲击成本上升、盘口失衡持续化、清算价密度向现价压缩；**事件前 1 天**最强的往往是“触发前态”：跨交易所/期现短时脱锚、mark/spot 偏离、清算流记录跳升、资金费率在高位继续抬升或快速翻负、以及 realized volatility 与 order-flow imbalance 的共振。公开文献里，能直接给出统一 out-of-sample 分类指标的并不多；目前最接近用户问题的一篇 2026 年文章，用 2023–2024 年 Binance 十大币种的 265 万个 8 小时观测做 panel logit，发现**realized volatility、OI 变化、累计 funding rate**能显著预测未来 8 小时 ≥5% 的极端下跌，首选模型 **AUROC 为 0.76，AUPRC 为 0.27**，且**比特币 OI 变化**是最强跨资产解释变量之一。这个结果不能直接当成行业定论，但足够说明：杠杆变量与波动变量在组合状态下确实有预警价值。citeturn37view0

反过来，**最容易“事后看起来有用，实时却误报很多”的指标**也很明确：单独的成交量异常、单独的 realized volatility、单独的 liquidation prints、单独的 funding rate 绝对值。原因并不神秘。第一，公开 liquidation feed 往往是**下界而非全量**；Binance 的公开 liquidation stream 只会在每个 1000ms 窗口里推送每个 symbol 的最新一笔 snapshot，OKX 官方更明确写了 liquidation-orders 频道**不代表 OKX 全部清算数量**。第二，funding 的定义和频率**跨交易所并不一致**，Binance 和 OKX 都存在 clamp/cap/interval 变化，Hyperliquid 更是按小时支付 funding；因此 funding 绝对值如果不做 8h 等价化与分位数标准化，会产生大量伪比较。第三，成交量与 RV 往往是危机爆发时一起被“点亮”的确认变量，不是更早的先导变量。citeturn24view2turn25view0turn22view5turn24view0turn25view1turn22view13turn27search4

对预测市场，结论更尖锐：**“高流动性”未必意味着“高效率”，尾盘尤其如此。**Tetlock 在短期二元市场中发现，流动性并不必然降低价格相对结果的偏差，甚至有时会增加偏差；Flepp、Nüesch、Franck 在 Betfair 的准自然实验也发现，更多流动性在噪声交易占优时会降低效率。到了 Polymarket 的最新微观结构研究，证据更具体：**越接近 resolution，订单簿深度越衰减**；而且仅靠公开订单簿推断成交方向会严重失真，公开 feed 与链上真实 trade direction 的平均一致率只有约 **61.5%**，足以让 effective spread 与 Kyle’s λ 在大量市场上**符号翻转**。因此，预测市场脆弱状态的实务定义应该是：**接近收盘时，深度下降、推动价格到 0.95/0.05 的资本成本很小、YES/NO 双边不平衡扩大、且 resolution rule 或 oracle 路径带来额外不确定性。**citeturn32view0turn32view1turn39view0turn21view4turn21view3

一句话概括：**真正值得做的是“状态识别”，不是“单指标猜顶/猜底”。**如果 Kestrel 只做一个最小可用系统，那么第一优先级应是把原始逐笔、逐层订单簿、mark/index、funding、OI、清算流和跨所价差统一到一个 1 分钟主时钟上，然后用严格的 walk-forward historical replay 去验证“复合脆弱状态”在 1/3/7 天窗口的预警能力，而不是继续堆更多花哨但不稳健的因子。citeturn22view0turn22view2turn24view3turn25view2turn25view3turn22view7turn22view8

## 研究范围与事件定义

本文默认研究对象为**加密衍生品市场**，重点是 BTC、ETH、SOL 等主流永续合约与交割合约，外加预测市场中的 Polymarket 与 Kalshi 二元合约。之所以优先选加密，是因为公开 API 能直接拿到 funding、mark price、OI、深度、公开 liquidation 流、期现价差与链上结算信息，而这些在传统期货市场通常被拆散在多个清算、成交与付费数据源里。加密永续现在本身就是主战场：在 2023 年上半年，比特币上市期货的日均成交里，约 75% 的成交额和 94% 的 open interest 来自 perpetual futures。citeturn34view1turn35view0

“重大市场灾害/清算瀑布/多空双爆”在回放里不应模糊定义。建议主标签采用两个并列标准：**强制平仓事件标签**和**价格灾变标签**。  
第一，强制平仓事件：在未来窗口 \(h\) 内，若公开 liquidation 流、交易所强平记录或 OI 突降达到资产自身历史高分位，并伴随单边或双边价格快变，则记为事件。第二，价格灾变事件：在未来窗口 \(h\) 内，若从当前时点到窗口末的极值路径中，最大回撤超过资产/交易所的历史分位阈值，例如未来 24h 回撤进入该资产历史的 99 分位，同时出现期现脱锚或 funding 反向扭曲，也记为事件。Terra-Luna 的 NBER 研究就是把链上、中心化交易所盘口、Funding、桥流与 DeFi 状态联合起来看，证明真正的系统灾变是多层市场同时失灵，而不是单一价格下跌。citeturn18view6turn20view3

这类标签设计必须承认一个现实：**公开 liquidation 数据不完整。**Binance 的全市场强平流是快照式的，每个 1000ms 窗口只保留每个 symbol 的最新 liquidation；OKX 官方文档明确写到 recent liquidation orders **doesn’t represent the total number of liquidations on OKX**；Bybit 的 all-liquidation 流则以 500ms 推送所有 liquidations，更接近全量。再加上最近关于永续 swap 数据质量的预印本指出，一些大所的 OI 或 liquidation 消息存在不一致、延迟或不可置信的问题，因此**公开 liquidation notional 应被视为“下界”或“告警触发器”，而不是精确标签真值**。citeturn24view2turn25view0turn22view5turn36academia6

预测市场的“异常结算前脆弱状态”则要单独定义。Polymarket 的 resolution 取决于预先写明的 resolution rules 与 UMA Optimistic Oracle；Kalshi 作为受监管交易所，规则簿要求公开 settlement prices、volume、open interest 等信息，且其二元订单簿只显示 yes bids/no bids，因为 yes bid at \(x\) 本质等于 no ask at \(100-x\)。因此，预测市场的主事件标签不应简单等同于“临近收盘大波动”，而应定义为：**收盘前若以很小资金即可把中价推入接近 0/1 的带状区间、且之后 resolution 与此前市场概率出现显著偏差，或出现异常大的尾盘价差/奇异跳变，则记为脆弱或异常尾盘事件。**citeturn21view4turn21view3turn26view1

如果要把框架推广到传统期货，唯一需要替换的不是微观结构方法，而是“杠杆/资金”代理变量：把 perpetual funding 换成**近月-现货 basis、近远月 roll、回购/融资成本、保证金变化、COT 或 clearinghouse OI 结构**即可。闪崩与主权债期货文献已经说明，真正的脆弱性并不依赖资产类别，而是依赖**订单簿深度、订单流失衡、流动性恢复速度和跨场所传播**。citeturn18view2turn18view3turn28view4

## 指标定义与可观测临界状态

下面给出实际可落地的指标定义。原则只有三条：**统一时钟、统一价格基准、统一标准化方式。**其中最容易被忽略的，是不同交易所的 funding、OI、清算与订单簿推送节奏不同；因此所有阈值都应尽量用**分位数、z-score、MAD-z**或**按 8 小时等价化**来比较，而不要迷信绝对数值。Binance、OKX、Hyperliquid 在 funding 公式和频率上都不一致；Coin Metrics 也明确提示，不同市场的 OI snapshot 频率不同，Binance 常是 15 分钟、CME 是日频。citeturn24view0turn25view1turn22view13turn21view7

| 指标 | 计算公式或伪代码 | 建议采样 | 缺失值与噪声处理 | 研究含义 |
|---|---|---|---|---|
| OI 水平与 OI 异动 | \(OI_t\) 为未平仓合约数或美元价值；\(\Delta OI_{t,k}=OI_t/OI_{t-k}-1\)；再算 robust z-score | 5m / 15m / 1h | OI 只在交易所更新时间点更新；非更新时间不前填超过 1 个官方间隔；对异常跳点做 MAD 过滤 | 杠杆积累与去杠杆速度 |
| Funding 极端化 | \(FR^{eq8h}_t = FR_t \times 8/\text{intervalHours}\)；\(CFR_{t,k}=\sum_{j=1}^{k} FR^{eq8h}_{t-j}\) | 1h / funding 结算频率 / 8h | 必须换算到统一区间；按交易所/资产做分位数标准化 | 方向性杠杆成本与锚定压力 |
| Perp basis | \(\text{Basis}^{perp}_t=(P^{mark}_{perp,t}-P^{spot/index}_t)/P^{spot/index}_t\) | 1s / 1m / 5m | 统一用 mark 或理论公平价，不混 last trade；用 EWMA 平滑 1m–5m | 永续脱锚程度 |
| 交割合约 basis | \(\text{Basis}^{ann}_{t,T}=\frac{F_{t,T}-S_t}{S_t}\cdot\frac{365}{\tau_{t,T}}\) | 1m / 1h | 统一到年化；用最邻近两张合约插值到固定期限 | 正常套保/融资与异常错价的区分 |
| 盘口深度 | \(D^{bid/ask}_{x,t}=\sum_i q_i \mathbf 1(|p_i-m_t|/m_t\le x)\)，\(x\) 取 10bp/25bp/50bp/100bp | tick / 100ms / 1s / 1m | 订单簿必须用 snapshot+delta 重建；stale book 单独打标 | “薄不薄”比点差更重要 |
| 即时流动性 | 对名义规模 \(Q\) 的 buy/sell，按 L2 逐层吃单求 VWAP，再算 slippage: \((VWAP_Q-m_t)/m_t\) | tick / 1s / 1m | 订单簿重建失败时直接缺失；不要用上一时刻替代 | 危机时真实可成交成本 |
| 时间加权流动性 | \(TW\_Slip_{t,k}=\text{mean}_{j\in[t-k,t]} Slip_{Q,j}\) | 1m / 5m / 1h | 用时间加权而不是成交量加权；因尾部更重要 | 捕捉“持续性变薄” |
| Bid-ask imbalance | \(I_{k,t}=\frac{\sum_{i=1}^k q^{bid}_{i,t}-\sum_{i=1}^k q^{ask}_{i,t}}{\sum_{i=1}^k q^{bid}_{i,t}+\sum_{i=1}^k q^{ask}_{i,t}}\)；或按 x bps 深度算 | tick / 1s / 1m | 须与深度联合解释；极端值用 winsorization | 单边脆弱与抢跑 |
| Order-flow imbalance | 统计窗口内新增/撤单/成交导致的净买卖盘变化；MLOFI 可扩展到多层 | tick / 1s / 10s | 同步所有簿事件，避免乱序；按会话季节性去均值 | 比成交量更稳健的冲击代理 |
| 成交量异常 | \(VolAnom_t = Vol_t / \text{median}(Vol_{same\ hour,\ last\ 30d})\)；或 robust z-score | 1m / 5m / 1h | 去时段季节性；区分买方主动/卖方主动 | 主要是确认信号，不宜单独前瞻 |
| Realized volatility | \(RV_t=\sqrt{\sum_{j=1}^{n} r_{t,j}^2}\cdot \sqrt{A}\)；可另算 jump proxy | 1m / 5m / 1h | 不用中心化窗口；对极端 micro-bounces 做中值滤波 | 风险状态变化 |
| Implied volatility | ATM IV、25Δ risk reversal、DVOL；可看 \(IV-RV\) 或 skew | 1h / 4h / 1d | 只用流动 strike/expiry；对 stale option quotes 过滤 | 前瞻风险溢价 |
| 清算价密度 | 直接用 heatmap/API；或估计 \(LD_t(\Delta p)\) = 现价附近各价带可能触发的仓位密度 | 1m / 5m | 公开热图视为模型输出，不是真实仓位；只取相对变化 | 最接近“瀑布火药桶”的指标 |
| 跨交易所价差 | \(\text{Disp}_t = \max_i mid_{i,t} - \min_j mid_{j,t}\)；也可算 perp-spot, venue-venue z-score | 1s / 1m | 全部改为 UTC；剔除 stale venue；区分币本位/U 本位 | 市场分裂与吸收失败 |
| 预测市场推动成本 | \(Cost\_to\_p^\*=\sum_{asks\le p^\*} q_i p_i\)；Kalshi 要从 yes/no bid 互推 ask | tick / 1s / 1m / close 前专项 | 必须重建完整双边簿；尾盘单独建模 | “是否容易被小资金推动” 的直接量化 |
| 预测市场尾盘脆弱性 | \(Fragility = z(-Depth)+z(Spread)+z(Cost^{-1}_{to\,0.95/0.05})+z(ParityDev)+z(TimeToClose^{-1})\) | 1m / 5m / close 前 60m | close 前单独做时变基准；必须用权威 trade direction 源 | 尾盘异常结算风险雷达 |

表中定义的主要依据来自：交易所与数据商对 OI、funding、basis、盘口深度、历史波动率、IV 指数和 liquidation heatmap 的官方文档；Cont 等关于 OFI 与深度的价格冲击结论；多层 OFI 对价格解释力的改进；以及预测市场在接近 resolution 时深度衰减、公开 feed 无法可靠恢复 trade direction 的新证据。citeturn21view7turn22view0turn24view3turn21view6turn22view8turn22view11turn22view12turn21view5turn16search3turn27search4turn28view1turn39view0

缺失值与噪声处理上，实务里最容易犯的错误是“把慢变量和快变量用同一种插值方式对待”。标准做法应是：**价格与订单簿不做跨缺口补值；OI 与 funding 最多按官方节奏前填一个间隔；跨所对齐一律按 exchange timestamp；所有簿类因子都要保留一个 stale flag。**对于 liquidity 类特征，要优先保留“空值 + stale 标记”，不要在真正没有流动性的时刻用数学平滑把风险抹掉。citeturn21view7turn24view4turn24view1

在此基础上，本文把“临界盘面状态”定义为一组可观测的联立条件，而不是神秘玄学：  
\[
\mathcal{C}_t = \mathbf 1\Big[z(\Delta OI)>u_1,\ z(CFR)>u_2,\ z(|Basis|)>u_3,\ z(-Depth_x)>u_4,\ z(Slippage_Q)>u_5,\ z(Disp)>u_6,\ z(LD_{\pm y\%})>u_7\Big]
\]
再叠加 \(IV-RV\) 或 \(RV\) 跳变、以及 book imbalance/OFI 的方向确认。这个定义的关键不在于公式“漂亮”，而在于它把**杠杆、流动性、碎片化、触发位置**放进了同一个状态向量里。citeturn27search4turn28view4turn35view0turn37view0turn39view0

## 预警价值与伪相关识别

先说结论，再说原因。**如果只能看一组指标，优先级应该是：OI 异动 + funding/basis 扭曲 + 深度/冲击成本 + 清算密度 + 跨所价差。**这是最接近“风险正在积累，而不是已经爆发”的组合。单看 OI、单看 funding 或单看 volume 都不够，因为这些量要么无法区分方向，要么混入太多噪声交易，要么本身就是后验确认。公开 leverage 文献已经给出一个很有用的方向：未来极端下跌的预测里，**realized volatility、OI 变化、累计 funding**最有统计显著性，而**BTC OI 变化**甚至会成为整个市场的跨资产预警因子。与此同时，传统微观结构文献也表明，相比于成交量，**订单流失衡和深度**与价格变化的关系更稳定；加密订单流研究则指出，crypto 市场的低深度与低更新率让脆弱性更容易放大。citeturn37view0turn27search4turn28view2

```mermaid
flowchart LR
A[杠杆积累<br>OI上升] --> B[锚定失灵<br>Funding与Basis极端化]
B --> C[订单簿变薄<br>Slippage上升]
C --> D[跨所/期现脱锚]
D --> E[现价逼近清算热区]
E --> F[被动去杠杆与瀑布]
```

上图表达的是本文最重要的机制判断：**清算瀑布不是“某个指标突然跳了一下”，而是从杠杆积累到流动性退化再到触发热区被击穿的因果链。**这一逻辑同时得到 perpetual pricing/funding 研究、闪崩流动性研究、以及公开 crypto 案例的支持。citeturn34view3turn36search1turn28view4turn40view3

下面这张表不是伪装成“精确答案”的神棍表，而是**给 Kestrel 做回放时的先验排序**。其中“高/中/低”是相对预警价值，不是假装已经发表过统一行业 Sens/Spec 的绝对结论；目前公开文献里，真正能给统一 out-of-sample AUC 的，主要还是少数复合模型，如前面提到的 AUROC 0.76 / AUPRC 0.27。citeturn37view0

| 指标或组合 | 事件前 7 天 | 事件前 3 天 | 事件前 1 天 | 特异度先验 | PPV 先验 | NPV 先验 | 备注 |
|---|---|---|---|---|---|---|---|
| ΔOI + 累计 funding + perp basis | 中 | 高 | 高 | 中 | 低到中 | 高 | 最像“杠杆拥挤” |
| 深度下降 + 冲击成本上升 | 低到中 | 高 | 很高 | 高 | 中 | 很高 | 1 天窗口最强 |
| 清算密度靠近现价 | 低 | 中到高 | 很高 | 中 | 中 | 高 | 对触发前态极敏感 |
| 跨所价差 / 期现脱锚 | 低到中 | 中 | 很高 | 高 | 中 | 高 | 更适合作为确认与加权器 |
| IV-RV 裂口 / 短端 IV 抬升 | 中 | 中到高 | 中到高 | 中 | 低到中 | 高 | 比 RV 单独使用更前瞻 |
| Bid-ask imbalance / OFI / MLOFI | 低 | 中 | 高 | 中 | 低到中 | 中到高 | 高频更有用，慢频会衰减 |
| 成交量异常（单独） | 低 | 低到中 | 中 | 低 | 低 | 中 | 典型确认量，不是好前导 |
| Realized volatility（单独） | 低 | 低 | 中到高 | 低 | 低 | 中 | 很容易“已经晚了” |
| 公开 liquidation prints（单独） | 很低 | 很低 | 高但偏事后 | 低 | 低 | 中 | 数据还是下界 |
| 预测市场：推动成本 + 尾盘深度衰减 + parity deviation | 中 | 高 | 很高 | 中到高 | 中 | 高 | 对 close 周期要单独建模 |

这张表背后的判断依据是：  
一，杠杆变量在公开 crypto crash 预测研究中有直接统计支持；  
二，Cont 与多层 OFI 文献支持“深度 + 订单流”优于单独 volume；  
三，ESMA 对闪崩流动性的结论说明，**深层簿成本恶化往往比 quoted spread 更早、更有信息量**；  
四，Polymarket 的 cross-sectional 证据显示，接近 resolution 时深度会系统性衰减。citeturn37view0turn27search4turn28view1turn28view4turn39view0

如果必须给出可操作的研究阈值，我建议全部采用**资产内、交易所内、时段内相对阈值**，不要用绝对阈值。标准模板如下：

| 指标 | 建议阈值模板 | 方向解释 |
|---|---|---|
| OI 异动 | \(z(\Delta OI_{24h})>2\) 且 OI/30d 中位数 > 80 分位 | 杠杆快速堆积 |
| 累计 funding | \(|z(CFR_{3d})|>1.5\) 或等价 8h funding 落在 95 分位以上 | 拥挤方向成本极端 |
| Perp basis | \(|z(Basis_{24h})|>2\) 且方向与 funding 一致 | 永续脱锚不是噪声 |
| 盘口深度 | \(Depth_{25bp}\) 或 \(Depth_{50bp}\) 跌到 20 分位以下 | 薄簿 |
| 冲击成本 | \(Slip_{Q}\) 升到 95 分位以上，连续 3–6 个 5m bar 未回落 | 流动性枯竭 |
| 跨所价差 | \(Disp\) 升到 95 分位以上并持续 > 5–15 分钟 | 碎片化/同步失效 |
| 清算热区 | 未来 ±2% 或 ±3% 内 liquidation density 升到 95 分位 | 触发距离变短 |
| 盘口失衡 | \(|Imb_{25bp}|>0.6\) 连续 15–30 分钟 | 单边簿脆弱 |
| 预测市场推动成本 | \(Cost\_{to\,0.95}/ADV < 1\%\) 或低于 30d 同类市场 10 分位 | 尾盘容易被小资金推动 |
| 预测市场尾盘深度 | close 前 60m 内 depth slope 明显恶化，且 spread 同时放大 | 尾盘脆弱状态 |

这些阈值不是交易所官方阈值，而是**为了 walk-forward 回放而设计的稳健分位数触发规则**；之所以强调分位数，是因为 funding 频率、公式、OI 更新节奏、清算流完备度在各交易所之间都不一样。citeturn24view0turn25view1turn21view7turn24view2turn25view0

最容易产生伪相关和回溯偏差的地方，我建议直接点名，不要自欺欺人：

| 容易误用的指标 | 为什么实时误报高 |
|---|---|
| 单独 funding rate | 跨所公式/interval/cap/clamp 不一致；极端 funding 也可能只是套利资本到位前的暂态 |
| 单独 OI 水平 | 高 OI 可能是健康对冲，也可能是高杠杆赌博；关键在变化率与方向代理 |
| 单独成交量异常 | 危机中一定会亮，但它经常是在 move 已经开始以后才亮 |
| 单独 RV | 最典型的“后视镜” |
| 公共 liquidation notional | 很多 feed 是快照/下界，不是全量；拿它做精确标签会污染训练集 |
| 只看 top-of-book spread | 大部分危机先坏在 deeper levels，不坏在 quoted spread |
| 预测市场只看公开 feed 推导主动买卖方向 | Polymarket 上会直接把方向依赖指标做歪 |

这些误区几乎都能在公开文献或官方文档里找到佐证：volume 比 OFI noisier；深层价格冲击比 top-of-book spread 更能刻画危机式流动性恶化；而 Polymarket 上如果不接链上 OrderFilled，就连 effective spread 与 Kyle’s λ 都可能被算反。citeturn27search4turn28view4turn39view0

## 历史案例与公开证据

下表列出几类最有代表性的公开案例。它们的共同点不是“跌得很惨”，而是都能看到**杠杆、订单簿、跨市场、结算/基础设施**之间的反馈环。citeturn18view2turn18view3turn18view6turn18view7turn40view0turn40view3turn39view0

```mermaid
timeline
    title 代表性公开案例时间线
    2020-03 : 黑色星期四与链上/清算联动
    2021-05 : Binance 5月19日闪崩与API中断
    2022-05 : Terra-Luna 崩盘
    2022-11 : FTX/Alameda 崩盘与流动性缺口
    2023-08 : 比特币闪崩与期货去杠杆
    2024-10 : Polymarket 大额账户 episode
```

**黑色星期四与链上级联。**2020 年 3 月 12 日不仅是 CeFi 的暴跌，也是 DeFi 预言机、清算拍卖与链上拥堵共同失灵的样本。日本金融厅的联合研究报告回顾了当日 ETH 从 194 美元跌到 111 美元，链上拥堵和 gas 激增导致 Maker Oracle 延迟；综述性 DeFi 文献还记录了当日 MakerDAO 发生了 **3994 笔清算**、超过 **1000 万美元** 的 ETH 抵押品被清算。它说明：当价格波动、链上基础设施和清算机制耦合后，“流动性”不能只理解为中心化订单簿深度，还要把**结算路径**算进去。citeturn41search9turn41search12

**Binance 2021 年 5 月 19 日闪崩。**Baumgartner、Guettler、Kim 对这次事件的研究是最接近“交易所内部市场结构异常”的公开案例之一：BTC 当日一度下跌约 30%，研究者使用约 7300 万笔比特币期货成交数据，发现 Binance 在崩盘中段停止了约 40 分钟的 transaction-level reporting，而且 Binance 与其他交易所之间的 BTC futures price difference 在 crash period 约为参考期的 **7 倍**。不论你是否认同他们对动机的解释，这个案例至少明确说明：**跨所价差扩张 + 交易所数据/接入异常 + 杠杆产品的保险基金约束**是必须被纳入预警系统的。citeturn18view7turn20view4

**Terra-Luna 2022。**这不是单纯的 stablecoin 崩盘，而是一个把**链上赎回机制、CEX 订单簿深度、perp funding、跨链桥流动和 BTC 参考角色**同时拉进来的系统性样本。NBER 的《Anatomy of a Run》明确说明其数据中包含 **19 家交易所、131 个 trading pairs 的分钟级 order book depth、tick trades 和分钟 funding**，从而把“市场灾害前的临界状态”从猜想变成了可观测对象。该研究和后续 Terra-Luna 论文都表明，类似事件里的关键不是单一 token，而是**多市场之间的脆弱依赖**。citeturn18view6turn20view3turn12search8

**FTX/Alameda 崩盘与 Alameda gap。**Kaiko 的 Q4 2022 研究给出了最简洁、也最残酷的一条经验：FTT 在 FTX 资产负债表里被给了“数十亿美元级”的估值，但全市场买盘深度却只有“几百万美元量级”；换言之，**资产估值与真实可卖流动性严重错配**。更重要的是，FTX/Alameda 倒下后，整个行业都出现明显的“Alameda gap”：Kaiko 后续研究显示，到 2023 年底，中心化市场 BTC、ETH 与山寨币的 2% market depth 仍约 **比 FTX 崩盘前低 55%**。这类事件最值得监测的并不是“跌了多少”，而是**账面规模与真实盘口承接能力之间的裂缝**。citeturn40view0turn40view2

**比特币 2023 年 8 月闪崩。**Glassnode 的周报给出了一组对“多空双爆/单边 flush-out”很有代表性的指标：单日有约 **25 亿美元** 的 perpetual positions 被关闭，对应 **24.5%** 的去杠杆；数小时内约 **2.3 亿美元** 的多头被强平；期货价格被 forced selling 压到现货指数下方，funding rate 转负以吸引套利盘接回。这个案例说明，**OI 的急跌、futures-spot 反向错位、funding 突然翻负**，比单看跌幅更接近“瀑布正在形成/刚刚触发”的结构证据。citeturn40view3

**预测市场的“大额账户 episode”与 close fragility。**Polymarket 2024 美国大选的研究有一个值得仔细读的发现：整个竞选季里，随着参与者增多，**Kyle’s λ 从 0.53 降到 0.01，套利偏离半衰期从数小时降到不足 1 分钟**，说明市场质量可以随着深度与参与度提升而改善；但另一篇 2026 年的 cross-sectional 微观结构论文又显示，**越接近 resolution，深度越薄**，而且如果只靠公开 feed 推断成交方向，方向依赖指标会严重失真。两者合起来告诉我们：预测市场完全可能在“平时看上去更成熟”的同时，在**尾盘**重新变得脆弱。citeturn21view0turn39view0

## Walk-forward historical replay 验证框架

真正严谨的验证方式，不是做一次全样本回归然后宣布自己“发现了规律”，而是做**walk-forward historical replay**。金融时间序列最怕的不是模型不够复杂，而是**信息泄露、幸存者偏差、事件重叠污染、以及把实时不可见数据偷偷放进特征**。这在用户的问题里尤其致命，因为很多指标——如 funding、OI、liquidation、链上成交确认、预测市场 resolution 相关数据——都存在**公布延迟、撮合延迟或定义差异**。citeturn21view7turn24view3turn25view0turn39view0

建议的最小可行验证流程如下。

```mermaid
flowchart TD
A[采集原始逐笔与L2/L3] --> B[统一时间戳与时区]
B --> C[重建订单簿与mark/index序列]
C --> D[生成1m主时钟特征]
D --> E[定义未来1/3/7天事件标签]
E --> F[滚动训练窗口]
F --> G[滚动验证与阈值选择]
G --> H[真正的前向测试窗口]
H --> I[输出AUROC AUPRC Sens Spec PPV NPV]
I --> J[做费用/滑点/延迟敏感性]
J --> K[区块Bootstrap置信区间]
```

**数据准备。**  
主时钟建议使用 **1 分钟**；订单簿相关因子在底层保留 **tick/100ms/1s** 原始级别，再在 1 分钟上聚合出 depth、slippage、imbalance、OFI、MLOFI、stale flag 等特征。原因很简单：深度和失衡在高频有效，但标签是 1/3/7 天 horizon，就没有必要把整个模型都建在毫秒级；真正需要毫秒级的是**正确地量化“薄簿”和“冲击成本”**。对于 OI 和 funding，要按交易所真实更新时间入库；Coin Metrics 的文档已经表明，Binance 的 OI 自身就是 15 分钟、CME 是日频。citeturn22view2turn25view3turn21view7

**事件定义。**  
对每个时点 \(t\) 和 horizon \(h \in \{1d,3d,7d\}\)，定义：
\[
y_{t,h}=1
\]
当且仅当未来窗口 \((t,t+h]\) 中满足以下之一：  
其一，价格灾变：未来窗口最大回撤 \(DD_{t,h}\) 进入该资产历史分布的上尾，例如超过 99 分位；  
其二，强平灾变：公开 liquidation notional/count 进入高分位，且伴随 OI 快速收缩或期货/现货脱锚；  
其三，交易所流动性枯竭：深度降到极低分位并出现跨所显著 price dispersion。  
对预测市场，则可把 close 前 “低成本推至 0.95/0.05 + parity deviation 持续 + close 后 resolution/price stark divergence” 定义为尾盘脆弱或异常结算事件。citeturn24view2turn25view0turn40view3turn39view0

**样本选择。**  
第一阶段不要贪心。Kestrel 最小实验只做 BTC、ETH、SOL 三个资产，覆盖 Binance、OKX、Deribit，再加一个链上 venue 如 Hyperliquid 或 dYdX；预测市场只做 Polymarket 一个类别（如高流动政治市场）和 Kalshi 一个类别（如宏观/金融事件）。这是因为跨 venue 的定义差异已经足够大，再把长尾山寨全拉进来，只会先把数据质量问题放大。citeturn22view13turn24view6turn24view7turn21view2turn21view3

**特征工程。**  
不要只做水平值，应优先做以下四类特征：  
一类是**变化率**：\(\Delta OI\)、\(\Delta Basis\)、\(\Delta Depth\)、\(\Delta Dispersion\)；  
二类是**累积量**：3 天累计 funding、24 小时/72 小时净主动买卖量；  
三类是**条件交互项**：\(\Delta OI \times Basis\)、\(\Delta OI \times Funding\)、\(-Depth \times Imbalance\)、\(Dispersion \times Slippage\)；  
四类是**距离触发项**：现价到 major liquidation clusters 的距离、预测市场 mid price 到 0/1 边界所需资本成本。  
Cont 的结论是 OFI 比 volume 更稳；Xu 等对多层 OFI 的研究显示 deeper levels 会提高 out-of-sample 解释力，这正好说明危机条件下应把 top-of-book 之外的深度纳入。citeturn27search4turn28view1

**模型与统计检验。**  
建议从简单模型开始，再逐步加复杂模型。第一层用 **penalized logistic / complementary log-log hazard** 做事件概率；第二层用 **gradient boosting / XGBoost** 捕捉非线性；第三层只在样本足够大时上 sequence model。评价时不要只看 AUROC，因为极端事件是 rare event，**AUPRC、PPV@top-k、Brier score、校准曲线、平均提前量**都更关键。公开 leverage 论文之所以有参考意义，正是因为它同时报告了 AUROC 与 AUPRC，而不是只拿一个高 AUROC 装神。citeturn37view0

**避免信息泄露。**  
这是最容易把研究做废的地方。至少要守住九条底线：  
其一，funding 只能在真正结算/公布后进入样本；  
其二，OI 只能在交易所时间戳对应的 bar 使用；  
其三，订单簿只能用 t 时点之前的 snapshot+delta 重建；  
其四，不得使用未来路径计算的 realized vol 作为当前特征；  
其五，liquidation heatmap 若来自第三方模型，要确认其输入在 t 时点可见；  
其六，cross-exchange spread 只能使用当时已知的 venue，stale venue 要剔除；  
其七，预测市场的成交方向不能用未来链上确认时间倒灌到过去 quote；  
其八，完整事件区间的所有样本不要在 train/test 中重叠；  
其九，阈值选择必须只在验证集，不得看测试集。citeturn21view7turn25view0turn39view0

**性能度量、成本与置信区间。**  
每个 horizon 都至少报告：AUROC、AUPRC、Sensitivity、Specificity、PPV、NPV、Lead time median、Brier score。因为 base rate 很低，**PPV 天生不会漂亮**，所以高 NPV 往往更现实。若把模型输出转成“减仓/提高保证金/切换 execution mode”的风险控制动作，则需要加入**真实 taker fee + 订单簿滑点 + market impact**。ESMA 的闪崩研究提醒我们，quoted spread 经常低估真实成本，深层簿的 round-trip 价格冲击更有代表性。置信区间建议使用**按天或按事件簇的 stationary block bootstrap**，因为这些过程显著自相关。citeturn28view4turn37view0

下面给一个最小可用的 Python 框架，只演示结构，不假装已经跑出结果：

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, confusion_matrix, brier_score_loss

def robust_z(x: pd.Series, window: int = 2880) -> pd.Series:
    # 2880 = 2 days of 1m bars; adjust by use-case
    med = x.rolling(window, min_periods=window // 4).median()
    mad = (x - med).abs().rolling(window, min_periods=window // 4).median()
    return 0.6745 * (x - med) / mad.replace(0, np.nan)

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["ret_1m"] = np.log(out["mark"]).diff()
    out["rv_1d"] = out["ret_1m"].pow(2).rolling(1440).sum().pow(0.5)

    out["d_oi_24h"] = out["oi_usd"].pct_change(1440)
    out["cfr_3d"] = out["funding_eq8h"].rolling(3).sum()

    out["basis_perp"] = (out["mark"] - out["spot_index"]) / out["spot_index"]
    out["depth_fragile"] = -robust_z(out["depth_25bp"])
    out["slip_fragile"] = robust_z(out["slippage_1m_usd1m"])
    out["disp_fragile"] = robust_z(out["cross_exchange_dispersion_bps"])
    out["liq_cluster_near"] = robust_z(out["liq_density_pm3pct"])
    out["imbalance_extreme"] = out["book_imbalance_25bp"].rolling(15).mean()

    # interaction terms
    out["oi_x_basis"] = robust_z(out["d_oi_24h"]) * robust_z(out["basis_perp"])
    out["oi_x_funding"] = robust_z(out["d_oi_24h"]) * robust_z(out["cfr_3d"])
    out["depth_x_imb"] = out["depth_fragile"] * out["imbalance_extreme"]

    cols = [
        "rv_1d", "d_oi_24h", "cfr_3d", "basis_perp", "depth_fragile",
        "slip_fragile", "disp_fragile", "liq_cluster_near",
        "imbalance_extreme", "oi_x_basis", "oi_x_funding", "depth_x_imb"
    ]
    return out[cols]

def build_label(df: pd.DataFrame, horizon_min: int, dd_threshold: float = -0.08) -> pd.Series:
    # example: future max drawdown over horizon
    mark = df["mark"]
    future_min = mark[::-1].rolling(horizon_min, min_periods=horizon_min//2).min()[::-1]
    dd = future_min / mark - 1.0
    return (dd <= dd_threshold).astype(int)

def walk_forward(train_days=180, valid_days=30, test_days=30, freq="1min"):
    # Placeholder index logic
    pass

def evaluate(y_true, y_prob, threshold=0.5):
    y_pred = (y_prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    sens = tp / (tp + fn) if (tp + fn) else np.nan
    spec = tn / (tn + fp) if (tn + fp) else np.nan
    ppv = tp / (tp + fp) if (tp + fp) else np.nan
    npv = tn / (tn + fn) if (tn + fn) else np.nan
    return {
        "AUROC": roc_auc_score(y_true, y_prob),
        "AUPRC": average_precision_score(y_true, y_prob),
        "Brier": brier_score_loss(y_true, y_prob),
        "Sensitivity": sens,
        "Specificity": spec,
        "PPV": ppv,
        "NPV": npv,
    }

# In production:
# 1) build_features() only from data timestamped <= t
# 2) tune threshold on validation windows
# 3) report metrics only on forward test windows
# 4) add fee/slippage-adjusted policy evaluation separately
```

这段代码的作用不是教人交易，而是给 Kestrel 一个**不会一上来就泄露未来信息**的骨架。它应该先作为 risk classifier，而不是 alpha strategy。citeturn37view0turn27search4turn28view4

## Kestrel 数据采集清单与最小实验设计

对 Kestrel 来说，最重要的不是“多”，而是“原始、同步、可回放”。优先级上，**公开交易所原始数据 > 第三方标准化数据 > 聚合仪表盘截图**。理由很简单：你要做的是 historical replay，不是做周报。官方 API/文件能告诉你时间戳、更新频率、快照限制和定义边界；第三方数据在建模阶段很有价值，但应该放在补充层，而不是唯一真源。citeturn22view0turn22view2turn24view3turn22view10turn22view8

下面是建议的落地清单。

| 优先级 | 数据源 | 直接要抓的字段 | 频率/粒度 | 用途 |
|---|---|---|---|---|
| 最高 | Binance Futures 官方 API + data.binance.vision | diff depth、mark price、index price、premium index klines、funding history、openInterestHist、taker buy/sell、forceOrder | 100ms/1s/1m/5m/15m | 主研究底座 |
| 最高 | OKX 官方历史数据 + WS | tick trade、历史 funding、open-interest、books-l2-tbt/books50/books、liquidation-orders | 10ms/tick/1m | 跨所深度与碎片化 |
| 最高 | Deribit 官方 API | full order book、book summary、funding rate history、historical volatility、volatility index data | tick/1h/1d | IV/RV 与期权前瞻风险 |
| 高 | Bybit 官方 WS | all liquidation | 500ms | 强平辅助标签 |
| 高 | BitMEX 官方 API | liquidation orders | event-level | 公开强平对照源 |
| 高 | Hyperliquid 官方文档/API | funding、open interest、info endpoint、L4/market context | 1h/实时 | 链上 perp 对照 |
| 高 | dYdX Indexer / WS | orderbook、fills、Indexer onchain/offchain data | 实时/tick | DEX perp 对照 |
| 中 | Coin Metrics | market-openinterest、basis、交易所/资产级标准化指标 | 1m/1h/1d | 标准化交叉校验 |
| 中 | Glassnode | derivatives, liquidations/open-interest ratio, liquidation heatmap | 10min/1h/d | 热区与去杠杆强度 |
| 中 | CoinGlass | order flow、liquidation heatmap、聚合 derivatives 指标 | 1m/5m | 热图与聚合校验 |
| 中 | CryptoQuant | funding、OI、exchange flows | 1h/d | 链上/交易所联动 |
| 最高 | Polymarket 官方文档 + WS + 链上 OrderFilled | L2 snapshots/deltas、market rules、resolution rules、on-chain fills | tick/1m | 预测市场脆弱性 |
| 高 | Kalshi 官方 API + Rulebook | current orderbook、trade data、market data、规则簿 | tick/1m | 受监管预测市场对照 |

上表的依据分别来自 Binance 的 OI、深度、mark price、funding 和 liquidation 文档；OKX 的历史 trade/funding/order book 下载与 WS open-interest / liquidation-orders / books-l2-tbt 文档；Deribit 的 order book、funding history、historical volatility、volatility index 文档；Bybit 的 all-liquidation；BitMEX 的 liquidation endpoint；Hyperliquid 的 funding 与 info endpoint；dYdX 的 WS 和 Indexer 文档；以及 Coin Metrics、Glassnode、CoinGlass、Polymarket、Kalshi 的官方资料。citeturn22view0turn22view2turn24view1turn24view3turn24view2turn22view10turn25view0turn25view2turn25view3turn22view8turn22view7turn22view11turn22view12turn22view5turn22view6turn22view13turn24view5turn24view6turn24view7turn21view7turn21view6turn21view5turn16search3turn22view1turn21view2turn21view4turn21view3turn26view1

给 Kestrel 的**最小 historical replay 实验设计**，我建议就按下面做，不要一步到位把系统做成怪物：

一，**资产与场所**：BTC、ETH、SOL；Binance 为主，OKX/Deribit 为 cross-venue，外加 Polymarket 一个高流动政治/宏观市场。  
二，**时间区间**：先从 2022-01 到 2026-03 或你能稳定拿到的最长完整期，至少覆盖 Terra、FTX、2023-08 闪崩和 2024 预测市场高活跃期。  
三，**主时钟**：1 分钟。底层保留 tick/100ms 订单簿，聚合到 1 分钟。  
四，**标签**：未来 1d/3d/7d 内，若 price crash + OI drop/liquidation spike + depth collapse 满足至少两项，则为 1；预测市场则做独立 close-risk 标签。  
五，**模型**：先用 logistic / cloglog + 若干交互项；第二版再上 tree model。  
六，**拆分**：180 天 train、30 天 validation、30 天 test，按月向前滚动；事件簇之间设 embargo。  
七，**输出**：按 horizon 分别输出 AUROC、AUPRC、Sens、Spec、PPV、NPV、平均提前量；另做一个“去杠杆 policy simulator”，用真实簿滑点测试信号的可执行性。  
八，**验收标准**：AUROC 不是唯一标准；如果 1d 窗口的 NPV 很高、且 top decile warning 能覆盖大部分极端事件，就已经有显著风险控制价值。citeturn37view0turn28view4turn39view0

最值得强调的最后一点是：**Kestrel 不要把这件事当成“预测价格方向”的交易系统，而应该把它当成“预测簿面脆弱性”的预警系统。**前者几乎一定会过拟合，后者才是真正和用户问题对齐的目标函数。citeturn27search4turn28view4turn39view0

## 参考文献

下表列出本文最值得优先读、也最能直接拿来搭数据与方法的资料。为避免堆砌，这里只放“原始论文 / 官方文档 / 一手研究”为主。每条引用都可直接点开。  

| 类型 | 代表来源 | 说明 |
|---|---|---|
| 永续定价与资金费率 | Ackerer, Hugonnier, Jermann, **Perpetual Futures Pricing** citeturn18view0turn34view0 | 解释永续如何通过 funding 锚定现货，basis 与 funding 的理论基石 |
| 永续基本面与无套利界 | He, Manela, Ross, von Wachter, **Fundamentals of Perpetual Futures** citeturn35view0turn35view1 | 解释 perp-spot 偏离、套利界与交易成本 |
| Funding 机制工作论文 | Zhang, **Funding Rate Mechanism in Perpetual Futures** citeturn36search0turn36search1 | 研究 funding 作为反馈规则、basis 稳定性与危机尾部 |
| 闪崩与微观结构 | Kirilenko et al., **The Flash Crash: HFT in an Electronic Market** citeturn18view2turn20view1 | 经典闪崩机制参照系 |
| 监管部门闪崩报告 | CFTC/SEC, **Findings Regarding the Market Events of May 6, 2010** citeturn18view3turn20view2 | 做 event replay 与 market stress 研究的制度化参照 |
| OFI 与簿冲击 | Cont, Kukanov, Stoikov, **The Price Impact of Order Book Events** citeturn27search4 | 证明 OFI 比 volume 更稳、冲击斜率与深度相关 |
| 多层 OFI | Xu, Gould, Howison, **Multi-Level Order-Flow Imbalance in a Limit Order Book** citeturn28view1 | 说明 deeper levels 在价格解释中的价值 |
| 加密订单流研究 | Silantyev, **Order flow analysis of cryptocurrency markets** citeturn28view2 | BitMEX perp 上的 OFI/TFI 与 crypto 特征 |
| 加密流动性测度 | Brauneis et al., **How to measure the liquidity of cryptocurrency markets?** citeturn28view3 | 哪些低频 liquidity proxy 还能用，哪些不能 |
| Sovereign flash crash 流动性研究 | ESMA, **Flash crashes on sovereign bond markets** citeturn28view4 | 说明深层订单簿成本比 quoted spread 更关键 |
| 跨所分裂与价差 | Makarov & Schoar, **Trading and Arbitrage in Cryptocurrency Markets** citeturn18view8turn20view5 | 交易所间 recurrent arbitrage 与 fragmentation |
| Terra-Luna | Liu et al., **Anatomy of a Run: The Terra Luna Crash** citeturn18view6turn20view3 | 多市场、多数据层联合研究的典型样板 |
| Binance 2021 闪崩 | Baumgartner, Guettler, Kim, **Bitcoin Flash Crash on May 19, 2021** citeturn18view7turn20view4 | 交易所异常、跨所价差与 futures market stress 案例 |
| FTX/Alameda 后流动性缺口 | Kaiko, **Q4 2022 Market Report** 与 **Alameda gap** 研究 citeturn40view0turn40view2 | 真实深度与账面估值错配 |
| 2023-08 去杠杆 | Glassnode, **Bitcoin Flash Crash** 周报 citeturn40view3 | OI flush-out、liquidation、负 basis/funding |
| 预测市场效率与流动性 | Tetlock, **Liquidity and Prediction Market Efficiency** citeturn32view0 | 流动性未必提升效率 |
| 预测市场噪声流动性 | Flepp, Nüesch, Franck, **Liquidity, Market Efficiency and the Influence of Noise Traders** citeturn32view1 | 噪声流动性可能降低效率 |
| Polymarket 大选市场质量 | **The Anatomy of a Blockchain Prediction Market** citeturn21view0 | Kyle’s λ 与套利偏离半衰期的实证 |
| Polymarket 微观结构 | Dubach, **Microstructure Evidence from the Polymarket Order Book** citeturn39view0 | 深度衰减、trade-direction inference 失真、尾盘脆弱性 |
| Kalshi 官方规则与订单簿 | Kalshi Rulebook / Orderbook API citeturn26view1turn21view3 | 二元簿结构与监管披露边界 |
| Polymarket 官方规则与订单簿 | Polymarket docs: orderbook, resolution citeturn21view2turn21view4 | 预测市场 replay 的必要元数据 |
| 官方市场数据文档 | Binance / OKX / Deribit / Bybit / BitMEX / Hyperliquid / dYdX citeturn22view0turn22view2turn24view1turn24view3turn24view2turn22view10turn25view0turn25view2turn25view3turn22view8turn22view7turn22view11turn22view12turn22view5turn22view6turn22view13turn24view5turn24view6turn24view7 | Kestrel 真正的数据入口 |
| 标准化数据商 | Coin Metrics / Glassnode / CoinGlass / CryptoQuant citeturn21view7turn21view6turn21view5turn16search3turn22view1turn13search1turn13search9 | 二次校验、聚合热图、跨市场标准化 |

公开研究的一个现实限制必须说明白：**单指标层面的、跨市场统一可比的 Sens/Spec/PPV/NPV/AUC 发表结果仍然不够多**；更常见的是单篇论文在单一数据域上给出一个 composite model 的 AUC，或者给出机制性、方向性证据。因此，本文对“哪些指标有前瞻价值”的回答，最可靠的部分是**方向、交互关系、时间窗优先级和验证方法**；真正精确到某个资产某个 venue 的数值，仍然必须通过 Kestrel 的 walk-forward replay 由你们自己算出来。citeturn37view0turn39view0turn21view7