---
name: investing-skill
description: >-
  Comprehensive US stock investing knowledge base synthesized from 314 structured
  research notes (P001-P298 + daily market reviews, 2020-2026). Use when the user
  asks about US stock investing frameworks, valuation (PE TTM/PEG/PB+ROE/DCF/ERP),
  position sizing, stop-loss/trailing-stop rules, K-line or chart patterns, technical
  indicators (MA/BOLL/RSI/MACD/KDJ/OBV/CCI/SAR/GMMA/VWAP), options strategies
  (Covered Call, Cash-Secured Put, Protective Put, Collar, VIX), ETF/sector rotation,
  Fed dot-plot/macro recession signals, or requests a full stock/trade diagnosis.
license: MIT
metadata:
  author: "Owen Carter"
  version: "1.0.0"
  coverage: "314 episodes (P001-P298 + daily commentaries, 2020-2026)"
---

# 美股投资实战知识库

> 覆盖 `P001`–`P298` 及公开日更共 **314** 期体系化提炼文档（28 篇专题 + 1 篇全量单期总索引）。所有路径均为相对本 Skill 根目录的相对路径。

---

## 一、检索与回答铁律（必读）

1. **先检索再作答，禁止凭记忆编造参数**：
   - 遇到高频专题可直接按下方「四、全量主题路由表」打开对应 `references/` 文档。
   - 遇到跨章节问题、口语词汇（如“割肉”“收租”“越跌越买”“打新”）、具体美股代码（如 `TSLA`、`NVDA`、`BAC`）或期数编号（如 `P058`、`P283`），**先在 Skill 根目录执行零依赖检索引擎**：
     ```bash
     python3 scripts/search_kb.py "<关键词或代码或期数>" --limit 8
     ```
     可选参数：`--mode sections`（仅查体系章节）、`--mode episodes`（仅查单期索引）、`--json`（结构化输出）。
   - 根据检索返回的 `path#Lstart-Lend` 定点读取 `references/` 原文核验后再作答。
2. **强制溯源与消歧**：
   - 回答规则、公式、阈值或案例时，**必须附上原片出处 `[Pxxx mm:ss]` 及所属参考文档**。
   - 若涉及 2020–2026 年间演进过的规则（见下方「三、跨年份规则口径消歧速查」），必须同时说明适用边界，避免断章取义。
3. **实战诊断与一票否决**：
   - 当用户要求诊断具体标的或交易计划时，严格按下方「二、全链路 6 步实操决策树」逐项核查；若触碰**衰退股、流动性不足、满仓、止盈误用低于市价 Limit 单、单边熊市买备兑 ETF 避险**等红线，必须显式亮出警告。
   - 本知识库仅供投研与体系学习参考，不构成任何具体投资建议。

---

## 二、全链路 6 步实操决策树（下单前闭环）

1. **Step 1 定身份与周期** `[references/docs/01-思路/01-投资定位与交易周期.md]`：区分长线价值/定投（仅 `SPY`/`QQQ` 或高确定性龙头，禁投机套牢转长线）、波段趋势投机（先算盈亏比 `≥1:1` / 重仓 `≥2:1` 与止损位）、前沿 VC（`3%–10%` 可归零闲钱）。
2. **Step 2 查宏观水温与风控闸门** `[references/docs/01-思路/03a-宏观利率衰退与跨资产轮动.md]` `[03b]` `[04a]` `[04b]`：核查标普估值锚、滞胀清仓红线（`GDP<2%` + 通胀粘性 + 不减税）、`MOVE` 破下行趋势线 / `VIX>20–22` 及季节性/三巫日噪音。
3. **Step 3 标的体检与一票否决过滤网** `[references/docs/02-原则/02b-选股避雷同类调仓与9法定位.md]` `[03]`：剔除衰退股（下财年 `EPS < 本财年`）、财务瑕疵/OTC、流动性不足、面值 `<$5`、伪高股息、高杠杆 REITs（`>6.5x`）；10 因素至少懂 5–6 个，同赛道做老大不做老二。
4. **Step 4 基本面估值 × 技术面多工具共振** `[references/docs/03-技巧/01b-五大估值模型与机构比价法.md]` `[02a]` `[02b]` `[03a]` `[03b]` `[03c]`：盈利股 `PE(TTM)±1SD` / `PEG` / `ERP≥3%`，重资产 `PB+ROE`；日线/周线五层支撑压力，6 指标 `≥4` 个同向才出手；开/收盘拍卖价确认有效破位。
5. **Step 5 以损定仓、下单指令与衍生品协同** `[references/docs/02-原则/01a-仓位控险左右侧与DCA定投.md]` `[01b]` `[03-技巧/04a]`：永不满仓留 `5%–10%` 现金；右侧单笔止损 `≤总资金5%`；左侧长持合计 `≤50% (2-3-5)`；移动止盈用 `Stop / Trailing Stop`（严禁低于市价 Limit 单）；善用 `Sell Put` / `Covered Call` / 低 IV 买 `Put`。
6. **Step 6 持仓跟踪、滚动止盈与熔断复盘** `[references/docs/02-原则/01b-止盈止损复盘与新高追涨.md]` `[02a]`：达目标/顶部形态/超下财年上限 `>20%` 分批止盈；总仓浮亏 `-15%/-20%` 压降、死守 `-25%` 红线；连亏强制停手；每日「新闻→大盘→板块→个股」复盘。

---

## 三、2020–2026 跨年份规则口径消歧速查

| 易混淆议题 | 早期 / 特定场景口径 | 后期 / 进阶演进口径 | 实战适用边界 |
| :--- | :--- | :--- | :--- |
| **看盘最小周期** | `P023`：正股看周/日/1h/30m；`P137`：2B 短线可看 10m/15m | `P283`（2026）：日常支撑压力底线收敛至**日线/周线**（1h/4h 受拍卖放量失真） | 常规支撑压力看日/周线；仅到关键计划区做日内/2B 才切分时或 `10m/15m` |
| **个股流动性淘汰线** | `P047`：大结构日成交额 `<$1,000万` 放弃；`P161`：`< $2,000万` 警戒 | `P152`：长线价值投资红线提高至**日成交额长期 `<$3,000万`** | 短波段底线 `$1,000万–$2,000万`；长线底线 `≥$3,000万`；`BBI≥$100亿`、`BIAS/KDJ≥$200亿`、`SAR≥$350亿` |
| **黄金 ETF `GLD` 定位** | `P043`：归为商品/期货类 ETF，提示不可长持 | `P174–P293`：双轨量化防御全冠王，视作现货黄金代表抗通胀长配（`≤15%`） | 早期警示波动；中后期明确按**现货黄金替代品**用于防御轮动与抗通胀 |
| **高估逆风期防御方式** | `P086`：衰退中前期配必需消费 + 医药 + 烟草 | `P268/P277/P296`：机构被迫抱团高估消费，**散户最佳防御是减仓拿现金/短债** | 防御股仅在**自身估值合理/低估**时有效；若已被抱团炒贵，现金优于陪跌 |
| **备兑 ETF (`XYLD/QYLD`) 周期** | `P100`：仅适用于 `≤6个月` 横盘/慢涨 | `P186`：温和降息震荡期放宽至 `≤1年` | **`>1年` 长线直接买 `SPY/QQQ`**；单边下跌市严禁买备兑 ETF 避险 |
| **美股生态与周期规律** | 2019 前：季节性强，股市是经济晴雨表 | `P243/P277`：401k/杠杆ETF/期权普及，波动浓缩且股市反推实体经济 | 参考历史统计同时调高对极值振幅与被动踩踏的风控冗余 |

---

## 四、全量主题路由表（29 篇全覆盖）

### 顶层总纲与单期索引
- [00-实战总览与规则消歧.md](references/00-实战总览与规则消歧.md) — 6 步闭环、消歧表、免费数据源一站式导航（SEC/Yahoo/FRED/M平方/Morningstar/WhaleWisdom/FINRA/TV）
- [01-理财思路.md](references/01-理财思路.md) — 底层认知与战略框架总纲
- [02-核心原则.md](references/02-核心原则.md) — 仓位风控与交易红线总纲
- [03-实战技巧.md](references/03-实战技巧.md) — 分析方法与策略工具箱总纲
- [INDEX.md](references/INDEX.md) — 全部 314 期视频单期干货提要与归属映射总台账

### 01｜理财思路（`references/docs/01-思路/`）
- [01-投资定位与交易周期.md](references/docs/01-思路/01-投资定位与交易周期.md) — 价值投资 vs 趋势/波段/日内投机边界
- [02-概率风控与市场哲学.md](references/docs/01-思路/02-概率风控与市场哲学.md) — 赌场限红、左尾风险、年化 15%–20% 理性预期
- [03a-宏观利率衰退与跨资产轮动.md](references/docs/01-思路/03a-宏观利率衰退与跨资产轮动.md) — 点阵图、US10Y、衰退 4 先行指标、滞胀清仓线、降息周期
- [03b-美股季节性MOVE与长期聪明钱视野.md](references/docs/01-思路/03b-美股季节性MOVE与长期聪明钱视野.md) — MOVE 债市波动率、美股日历季节性、高盛 23 条、UBS 家办配置
- [04a-机构生态对冲量化与日内时段.md](references/docs/01-思路/04a-机构生态对冲量化与日内时段.md) — 8 类机构、对冲/量化、13F/COT、美东 13:30–16:00、SPHB/IVW/SPLV
- [04b-开收盘拍卖期权OI与JPM领口.md](references/docs/01-思路/04b-开收盘拍卖期权OI与JPM领口.md) — 开收盘拍卖、Gamma Squeeze vs Pin Risk、JPM Collar (`JHEQX`)

### 02｜核心原则（`references/docs/02-原则/`）
- [01a-仓位控险左右侧与DCA定投.md](references/docs/02-原则/01a-仓位控险左右侧与DCA定投.md) — 永不满仓、右侧 5% 止损、左侧 2-3-5 建仓、DCA 4 法则、持仓成本表
- [01b-止盈止损复盘与新高追涨.md](references/docs/02-原则/01b-止盈止损复盘与新高追涨.md) — 移动止盈 8 原则与指令防坑、每日四步复盘、新高追涨、连亏熔断
- [02a-心理建设长线铁律与12大事实.md](references/docs/02-原则/02a-心理建设长线铁律与12大事实.md) — 9 步心理建设、长线 15 铁律、股票大群毒药
- [02b-选股避雷同类调仓与9法定位.md](references/docs/02-原则/02b-选股避雷同类调仓与9法定位.md) — 一票否决排雷、流动性红线、做老大不做老二、10 因素能力圈
- [03-衍生品ETF与技术指标禁区.md](references/docs/02-原则/03-衍生品ETF与技术指标禁区.md) — 禁裸卖期权、禁长持杠杆/期货/VIX ETF、指标失效边界

### 03｜实战技巧（`references/docs/03-技巧/`）
- [01a-财报检索SEC信披与华尔街共识.md](references/docs/03-技巧/01a-财报检索SEC信披与华尔街共识.md) — SEC EDGAR (`10-Q/10-K/8-K/S-1/Form 4`)、Yahoo 五步读表、花旗盈利修正指数
- [01b-五大估值模型与机构比价法.md](references/docs/03-技巧/01b-五大估值模型与机构比价法.md) — `PE(TTM)±1SD`、`PEG`、`PB+ROE`、`DCF`、`ERP`
- [02a-抄底与逃顶K线反转形态.md](references/docs/03-技巧/02a-抄底与逃顶K线反转形态.md) — 跳空缺口、锤子/倒锤子/启明星、流星/上吊/黄昏星、抱线、孕线
- [02b-经典大结构形态与波浪精华.md](references/docs/03-技巧/02b-经典大结构形态与波浪精华.md) — W底/M顶、头肩顶底、收敛三角、下跌中继 vs 底部、2B 法则、艾略特波浪
- [03a-量价筹码与支撑压力实战.md](references/docs/03-技巧/03a-量价筹码与支撑压力实战.md) — 五层支撑压力、筹码密集峰、OBV、Rolling VWAP、BIAS 乖离率、分时图
- [03b-均线趋势与通道结构指标.md](references/docs/03-技巧/03b-均线趋势与通道结构指标.md) — MA/EMA/GMMA 顾比均线、趋势线、Fib 回撤、BOLL、KC 肯特纳、BBI、SAR
- [03c-震荡背离与择时择点指标.md](references/docs/03-技巧/03c-震荡背离与择时择点指标.md) — RSI、MACD、KDJ、CCI 顺势指标、6 指标共振择时
- [04a-期权基础保护收租与进阶策略.md](references/docs/03-技巧/04a-期权基础保护收租与进阶策略.md) — Covered Call、Cash-Secured Put、Protective Put、Collar、合成头寸
- [04b-VIX波动率做空风控与空头监测.md](references/docs/03-技巧/04b-VIX波动率做空风控与空头监测.md) — VIX/UVXY 损耗、IV 测算 68% 波幅、FINRA/Short Interest 空头监测
- [05a-指数结构ETF筛选债基与REITs.md](references/docs/03-技巧/05a-指数结构ETF筛选债基与REITs.md) — 四大指数、晨星夏普筛 ETF、债基久期、REITs 杠杆红线、股息 DPR/FFO
- [05b-GARP与QQQ_SPY双轨量化三策略.md](references/docs/03-技巧/05b-GARP与QQQ_SPY双轨量化三策略.md) — GARP 选股、QQQ/SPY 双轨轮动与 GLD 防御量化策略
- [06a-核心科技半导体AI与前沿赛道框架.md](references/docs/03-技巧/06a-核心科技半导体AI与前沿赛道框架.md) — 科技软件、半导体、AI 货币化与泡沫识别、太空概念、物理/人形机器人
- [06b-周期消费金融防御与选股实战复盘.md](references/docs/03-技巧/06b-周期消费金融防御与选股实战复盘.md) — 周期、消费、银行/支付金融、防御板块与跨行业选股复盘案例
