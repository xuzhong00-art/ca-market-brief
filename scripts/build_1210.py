# -*- coding: utf-8 -*-
"""Build data/2026-12-10.json from data/_merged.json. Post-close backfill (run ~17:50 PT), FRAC=1.0 (full day)."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-10.json"
FRAC = 1.0

def fmtcap(c, cdr=False):
    if not c: return "?"
    s = f"{c/1e9:.1f}B" if c >= 1e9 else f"{c/1e6:.0f}M"
    return s + ("*" if cdr else "")

SEC = dict(META["SEC"]); NAME = dict(META["NAME"])
for f in sorted(glob.glob("data/2026-1[012]-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for r in d["gainers"] + d["losers"]:
        SEC.setdefault(r[1], r[6]); NAME.setdefault(r[1], r[2])
NAME.update({
 "LTC.V": "Lotus Creek Exploration", "MTY.TO": "MTY Food Group", "WCP.TO": "Whitecap Resources", "H.TO": "Hydro One",
 "CATR.TO": "Caterpillar CDR", "VRT.TO": "Vertiv CDR", "SPCX.TO": "SpaceX CDR", "MSTR.TO": "Strategy CDR",
 "BIP.TO": "Brookfield Infrastructure LP", "TCL-A.TO": "Transcontinental", "APTX.TO": "Apotex Health",
})
SEC.update({
 "LTC.V": "油气勘探(小型)", "MTY.TO": "餐饮连锁", "WCP.TO": "油气生产", "H.TO": "电力公用事业",
 "CATR.TO": "工程机械 CDR", "VRT.TO": "数据中心电力/散热 CDR", "SPCX.TO": "航天 CDR", "MSTR.TO": "比特币资产 CDR",
})

def row(i, v):
    sym = v["sym"]; cdr = v.get("cdr", False)
    vr = round(v["vol"] / (v["avg"] * FRAC), 1) if v.get("avg") else None
    name = v["name"]
    for cut in (" Shs", " SHS", " Inc.", " Inc", " Corp.", " Corporation", " Limited", " Ltd.", " Ltd", " Company", " N.V", ", ", " SA", " plc", " CAD"):
        if cut in name: name = name.split(cut)[0]
    name = name.rstrip(", ")
    if cdr and "CDR" not in name: name += " CDR"
    name = NAME.get(sym, name.strip())
    return [i, sym, name, f"{v['price']:.2f}", f"{v['chg']:+.2f}%", fmtcap(v.get("cap"), cdr), SEC.get(sym, v.get("tvsector") or "?"), vr]

g = M["g"][:30]; l = M["l"][:30]
G = [row(i, v) for i, v in enumerate(g, 1)]
L = [row(i, v) for i, v in enumerate(l, 1)]
for r in G + L:
    if r[6] == "?": print("NO SECTOR", r)

D = {
 "date": "2026-12-10", "weekday": "周四",
 "snapshot": "2026-12-10 16:00 ET 收盘（补跑：早盘排程未执行，收盘后抓取全日数据）",
 "market_state": "CLOSED",
 "note": "本期为收盘后补跑：榜单为 12/10 全日收盘涨跌，量比按全日成交 ÷ 3 个月日均量计算（占比 1.0），与平日早盘口径不同、数值天然偏低。",
 "vr_note": "量比 = 全日成交量 ÷ 3 个月日均量（收盘后补跑，开盘时长占比 1.0）。⚠️≥3，🔥≥8。CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值的加元换算（CDR 为加元对冲存托凭证，按加股计入榜单）；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。",
  "Yahoo 筛选器剔除僵尸行：NG.TO（NovaGold，时间戳停在 12/03，+3.2% 为旧数据，RTTNews 当日'涨幅榜'亦被其误导）、ATH.TO（Athabasca Oil，时间戳 12/04）。",
  "TradingView 交叉验证：60 只方向逐只一致，收盘价/涨跌幅完全吻合（收盘后两源均为最终值）；AFN.TO、SCRI.NE、LTC.V、BTQ.NE 四只 TV 榜单未收录（TV 市值口径 <$200M 或 NEO 挂牌），经 TV 单票查询确认 12/10 成交与涨跌一致，保留。",
  "全市场 TSX 下跌 2.34%（34,845.65，跌 833.59 点，终结两连涨），跌多涨少 1,951:446；TSXV -2.9%。涨幅榜 30 只中仅 3 只涨幅 >3%，第 10 名起涨幅不足 2%，为近两月最弱的涨幅榜。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX -2.34% 收 34,845.65，创 11 月初以来最大单日跌幅；11 个板块仅公用事业（+0.54%）收红，黄金指数 -5.5%、材料 -5.0%、医疗 -3.3%、科技 -2.6%、金融 -2.2%（保险股重灾：Manulife -4.4%、Great-West -4.0%）。美股更惨：道指 -3.1%（-1,587 点）、标普 -2.9% 收 7,046、纳指 -3.0%，VIX 升破 26。两大驱动：① 昨日 Fed 加息 25bp 至 4.00–4.25% 后点阵图暗示 2027 再加两次（Warsh「委员会将兑现价格稳定」），美元走强、10 年美债 4.92%，今晨 11 月 CPI 同比 3.7%/核心 2.9% 符合预期但未改「higher for longer」；BoC 同日加息至 2.75%，但 Macklem 称已到中性区间，加元跌至 69.4 美分、20 个月新低。② AI 融资恐慌：Nvidia 延迟提交的 10-Q 新增风险披露——neocloud 伙伴融资延迟、拿地拿电困难，$320 亿承诺敞口可能砸手里；随后 Nvidia 系 Nscale 宣布西弗吉尼亚 Monarch 园区（Anthropic $450 亿算力合约核心）因 $300 亿+融资未落地暂停施工至 2027Q1。Nvidia -5.5% 逼近年内新低。黄金 -2.5% 至 $3,708（COMEX 2 月）、现货一度跌至 $3,681；白银 -6.3% 至 $43.9，金银比升至 84。</li>"
  "<li><strong>涨幅榜主线一：财报驱动的个股。</strong>ADF Group +7.75%（$26.00，量比 3.6 ⚠️）——盘前公布 FQ3（10/31 止）：营收 $9,640 万 +35%、九个月 +62%，净利 $930 万（EPS $0.33，去年 $0.36）；毛利率 23.9% 受钢价/关税及 Groupe LAR 新厂摊销拖累，但在手订单创纪录 $7.534 亿（去年 $4.971 亿），且尚未计入 11 月宣布的公司史上最大 $6.02 亿合同（2027Q1 开工）；CFO 交接。市场买订单可见度、忽略单季利润下滑。Broadcom CDR +2.26%（$12.22，量比 2.1，256 万股为 CDR 最大成交）——昨晚 FQ4 营收 $354 亿 +97%、AI 芯片 $223 亿 +245%，Q1 指引 $387 亿 +100%，FY27 AI 收入目标上调至 $1,250 亿，$200 亿回购+股息 +11%，美股 AVGO 早盘 +8% 后随大盘回落至 +2% 左右；Citi 升为明年首选算力半导体，JPM 推测第五大客户为 SpaceX。</li>"
  "<li><strong>涨幅榜主线二：防御/利率不敏感避险——公用事业、必需消费、天然气。</strong>Brookfield Infrastructure LP +2.19%（TSX 综合指数第一）、Hydro One +0.57%（量比 3.0 ⚠️，509 万股 vs 日均 168 万）、Emera +0.56%、AltaGas +0.56%、Canadian Utilities +0.40%、Fortis +0.27%——公用事业是唯一收红板块，加息后市场反而买入监管公用股的确定性现金流。必需消费：Dollarama +1.43%（$226.57，盘中 $232.89 历史新高，上周财报后持续走强）、Loblaw +0.68%、Pet Valu +1.64%、MTY +0.93%。天然气在能源板块 -1.2% 中独涨：Kelt +1.34%（5 年新高）、Tourmaline +1.20%（量比 2.5，572 万股）、Peyto +0.75%、Whitecap +0.59%——Henry Hub 寒潮预期支撑，与油价/金属脱钩。</li>"
  "<li><strong>涨幅榜主线三：小盘特殊情况。</strong>Ag Growth International +6.98%（$11.19，仅 7.8 万股、量比 0.5）——无公告，52 周低 $5.80 后自 11 月中 +15% 单日起持续反弹，低流动性放大；Silver Crown Royalties +3.89%（NEO 挂牌，1.9 万股）为白银暴跌日的逆势异常，疑为流动性撮合而非趋势；AutoCanada +2.47%、Xanadu +2.33%（昨 -5.7% 后反弹，92 万股）、Apotex +2.08%（$40.25，二次发售 $36.25 定价后已连涨回到发售前价位之上）、Transcontinental +1.95%、Medexus +1.95%、Lotus Creek +1.52%。</li>"
  "<li><strong>跌幅榜主线一：贵金属全线崩跌，占跌幅榜 30 只中的 19 只。</strong>金 -2.5%/银 -6.3% 下，开发/勘探类弹性最大：Perpetua -9.63%（$23.93，TSX 综合指数跌幅第一，量比 1.3；Stibnite 金锑项目，无公告）、Seabridge -9.03%（KSM）、Osisko Gold Group -9.12%、Silverco -10.49%、Santacruz Silver -8.71%、Americas Gold & Silver -8.50%（193 万股）、New Pacific -8.29%、AbraSilver -8.25%、Cadillac -8.10%、Metalla -8.04%（量比 1.9）、Galiano -8.00%、McEwen -7.85%、Skeena -7.80%、Avino -7.78%（量比 1.5，113 万股）、Heliostar -7.72%、Mining Americas -8.75%、Dynacor 逆势 +0.71% 为唯一例外。龙头跌幅相对温和：Barrick -4.3%、Agnico -6.1%、Wheaton -6.7%、Kinross -5.4%。这是 12/3 以来贵金属板块第二次 >5% 单日回撤，金银比 84 显示银（工业属性）被 AI 恐慌双重打击。</li>"
  "<li><strong>跌幅榜主线二：AI 基建链 CDR 跟随美股暴跌。</strong>Nebius CDR -9.95%（美股 NBIS -9.9% 收 $90.23，Nvidia 10-Q 点名 neocloud 融资风险 + Nscale 停工，BNP 本周已砍目标价 $399→$198）；SanDisk CDR -8.89%（$16.51，228 万股、量比 1.4，存储价格见顶担忧延续）；Applied Materials CDR -8.81%、Lam Research CDR -7.32%（量比 2.3，24.6 万股）——半导体设备随芯片股抛售，MATCH 法案对华设备出口限制阴影未散；Caterpillar CDR -7.96%（量比 1.6，美股 CAT -7.8% 收 $530.20、年内转负：CAT 是 Monarch 园区 2GW 燃气发电设备供应商，Baird 估敞口最高 $14 亿/积压 $781 亿）；Vertiv CDR -7.89%（数据中心电力/散热，与 GE Vernova -6.2% 同步）；Intel CDR -7.36%（美股 -7.4%）、AMD CDR -6.9%（第 38 名）；Strategy CDR -8.35%（量比 1.5，112 万股，比特币随风险资产下挫）。</li>"
  "<li><strong>跌幅榜主线三：高贝塔小盘/电池与基本金属。</strong>Electrovaya -13.35%（$4.74，28.1 万股，量比 1.5，跌幅榜第一）——美股 ELVA -14.6% 收 $3.27，昨日 +5.9% 后反转，12/14 财报前无公告；11/25 创 52 周低 $3.05 后反弹夭折，YTD -59%。Blue Moon Metals -11.61%（$3.35，仅 14 万股、量比 0.4）——12/2 完成挪威资产出售换 ACG 27.6% 股权（6 个月锁定）、12/3 Apex 锗镓样品结果后无新公告，流动性稀薄的回吐。HydroGraph -9.84%（CSE，石墨烯概念高贝塔）、Lumina Metals -9.08%、Talon Metals -8.91%（镍）、PMET -8.55%（锂）、Faraday Copper -8.26%——铜/镍/锂随 First Quantum -5.5%、Lundin Mining -5.2% 同跌。Verano -9.03%（美国大麻 MSO，NEO 挂牌）。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li><strong>口径提示：</strong>本期为收盘后补跑，量比 = 全日成交 ÷ 3 个月日均（占比 1.0），与早盘 0.08 口径不可比。全日口径下 ≥3 即为明显放量，本期 60 只中仅 2 只达 ⚠️、无 🔥，暴跌日反而缩量——说明是「无人接盘」式下跌而非恐慌性抛售，贵金属股多数量比仅 0.3–1.3。</li>"
  "<li>⚠️ <strong>DRX.TO 量比 3.6</strong>（+7.75%，19.4 万股 vs 日均 5.4 万）：ADF Group，FQ3 财报日。营收 $9,640 万 +35%、积压订单创纪录 $7.534 亿（不含 11 月 $6.02 亿巨单），市场无视单季净利 -10%（钢价/关税/新厂摊销压毛利率至 23.9%）。全市场 -2.3% 下逆势 +7.75% 且成交为日均 3.6 倍，为今日唯一真正事件驱动的放量上涨。CFO Boursier 卸任（留任顾问），新 CFO Jonathan Doré。</li>"
  "<li>⚠️ <strong>H.TO 量比 3.0</strong>（+0.57%，509 万股 vs 日均 168 万）：Hydro One，无公司公告（最近为 11/10 Q3 业绩与 $270 亿投资计划、12/9 股权登记日）。公用事业为今日唯一收红板块，509 万股为该股近期最大单日成交，大概率是机构在加息+AI 恐慌下的防御性大额调仓/大宗换手；同为公用股的 BIP +2.19%、EMA、ALA、CU、FTS 全部上榜，板块轮动信号明确。</li>"
  "<li><strong>相对放量（2–3 倍）：</strong>TOU.TO 2.5（+1.20%，572 万股，天然气龙头在能源 -1.2% 中独涨，寒潮预期）；SCRI.NE 2.4（+3.89%，但仅 1.9 万股，NEO 低流动性，白银 -6% 日逆涨可疑、不宜追）；LRCX.TO 2.3（-7.32%，24.6 万股，半导体设备 CDR 抛售）；AVGO.TO 2.1（+2.26%，256 万股，财报利好下加拿大投资者借 CDR 买入，为今日成交额最大的 CDR）；RAY.TO 2.0（+0.75%）、CF.TO 2.0（Canaccord +0.41%，第 33 名）；MTA.V 1.9（Metalla -8.04%，权利金股罕见放量下跌）；PRU.TO 1.8（Perseus -7.28%，第 36 名）。</li>"
  "<li><strong>缩量异常：</strong>Blue Moon MOON.V -11.61% 仅量比 0.4、Osisko Gold Group OGG.V -9.12% 仅 0.3、AbraSilver ABRA.TO -8.25% 仅 0.4——三只跌近一成却成交远低于日均，典型的小盘贵金属股在金银急跌日买盘消失、少量卖单即砸穿；若次日金银企稳，此类缩量下跌最易反弹。</li>"
  "</ul>"),
 "digest": "补跑（收盘数据）：Fed 鹰派点阵图 + Nvidia 10-Q/Nscale 停工引爆 AI 融资恐慌，TSX -2.34%（11 月初以来最大跌幅），黄金指数 -5.5%、仅公用事业收红。涨幅榜：ADF Group +7.8%（财报，量比 3.6 ⚠️）、Ag Growth +7.0%、Broadcom CDR +2.3%（财报），其余为公用事业/必需消费/天然气避险（BIP +2.2%、Dollarama 新高、Hydro One 量比 3.0 ⚠️）。跌幅榜：Electrovaya -13.4%、Blue Moon -11.6%、贵金属占 19 席（Perpetua -9.6%、Seabridge -9.0%），AI 链 CDR 集体 -7～-10%（Nebius、SanDisk、AMAT、Caterpillar、Vertiv、Intel）。",
}
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L))
for r in G + L: print(r)
