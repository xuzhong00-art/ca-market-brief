# -*- coding: utf-8 -*-
"""Build data/2026-12-15.json from data/_merged.json. Late make-up run (~13:50 ET, ~4h20m open), FRAC=0.67.
Preserves holdings/indices/sectors already merged by market_status.py."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-15.json"
FRAC = 0.67

def fmtcap(c, cdr=False):
    if not c: return "?"
    s = f"{c/1e9:.1f}B" if c >= 1e9 else f"{c/1e6:.0f}M"
    return s + ("*" if cdr else "")

SEC = dict(META["SEC"]); NAME = dict(META["NAME"])
for f in sorted(glob.glob("data/2026-1[012]-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for r in d.get("gainers", []) + d.get("losers", []):
        SEC.setdefault(r[1], r[6]); NAME.setdefault(r[1], r[2])
NAME.update({
 "PIF.TO": "Polaris Renewable Energy", "DFN.TO": "Dividend 15 Split A", "TBX.TO": "Tributary Exploration",
 "AXP.TO": "American Express CDR", "APH.TO": "Amphenol CDR", "CBRS.TO": "Cerebras CDR", "PANW.TO": "Palo Alto Networks CDR",
 "PFE.TO": "Pfizer CDR", "HOOD.TO": "Robinhood CDR", "LULU.TO": "Lululemon CDR", "LVMH.TO": "LVMH CDR",
})
SEC.update({
 "PIF.TO": "可再生能源(拉美)", "DFN.TO": "分级基金(高息股)", "TBX.TO": "油气勘探", "AXP.TO": "信用卡/支付 CDR", "APH.TO": "连接器/电子元件 CDR",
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

try:
    prev = json.load(open(OUT, encoding="utf-8"))
except FileNotFoundError:
    prev = {}

D = {
 "date": "2026-12-15", "weekday": "周二",
 "snapshot": "2026-12-15 13:50 ET · 开盘约4小时20分（补跑）",
 "market_state": "REGULAR",
 "vr_note": "量比 = 当日成交量 ÷（3 个月日均量 × 已开盘时长占比≈67%）。⚠️≥3，🔥≥8。本期为补跑快照（13:50 ET），已开盘 2/3 个交易日，量比口径比常规 7 点早盘更接近全日水平、失真更小；CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值的加元换算（CDR 为加元对冲存托凭证，按加股计入榜单）；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。",
  "Yahoo 筛选器 160 行 regularMarketTime 全部为 12/15 当日时间戳，本期无停牌僵尸数据需剔除。CDR 补查（TV type=dr）新增 Cerebras、Anthropic、Palo Alto、CrowdStrike、Palantir、Constellation Energy、Coinbase、Robinhood、American Express、Fiserv、Amphenol、LVMH、Uber、Nike 等 .TO 挂牌进入候选池。",
  "TradingView 交叉验证：60 只方向逐只一致（TV 延迟 15 分钟，幅度略有差异）。TV 榜单未收录的 DFN/FTN/FFN/MLP 经 TV 单票查询确认均有 12/15 当日成交、方向与幅度一致（DFN TV -6.16%、FTN -4.38%、FFN -2.83%），保留。",
  "Tecsys（TCS.TO）+54% 为 Haveli Investments 现金私有化要约（C$60/股）驱动，已非基本面波动；现价 $59.2 与要约价差约 1.3%，后续走势取决于交割进度，不宜再作追涨标的。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 午盘 -0.29% 至 34,295，昨日大跌 318 点（-0.9%）后继续走低，5 日 -3.2%、1 月 -4.0%，距 52 周高点回撤 7.5%；美股分化——道指 -1.37%、标普 -0.73%，纳指 -0.07% 靠 Oracle 财报撑住 AI 板块。商品：WTI -2.0% 至 $75.96（5 日 -7.7%，供应过剩+伊朗预期压制），黄金 +1.1% 至 $3,729、白银 +3.5% 至 $43.18 反弹，USD/CAD 1.4405（加元续弱）。板块 ETF：科技 XIT +2.0% 一枝独秀，黄金股 XGD +0.7%、材料 XMA +0.6%；能源 XEG -1.6% 最弱，必需消费 XST -0.7%、金融 XFN -0.5%（5 日 -5.6%）。</li>"
  "<li><strong>涨幅榜主线一：并购 + 财报事件股。</strong>Tecsys +54.0%（$59.21，量比 28 🔥）——美国 PE Haveli Investments 以 C$60/股现金、约 C$8.97 亿收购，较昨收 $38.44 溢价 56%，董事会一致推荐，2027 上半年交割；Electrovaya +9.2%（$4.89，量比 3.4 ⚠️）——昨晚发布 FY2026 财报（营收 US$70.5M +10%、毛利率 33%、调整后 EBITDA +53%），FY2027 指引 US$75-85M 偏保守，美股盘前曾 -10%，开盘后多空反转大幅拉升，Oppenheimer 维持跑赢（目标价下调至 $12）；Xanadu +20.0%（$4.50，150 万股）量子板块连续第二日大涨，无新公告。</li>"
  "<li><strong>涨幅榜主线二：Oracle 财报点燃 AI 链 CDR。</strong>Oracle CDR +10.2%（$5.31，211 万股，量比 3.8 ⚠️）——FQ2 营收 $22.1B +38%、OCI 云基础设施 +146% 至 $10B 首破百亿，新签 $42B 合同（Google/Meta），美股 ORCL 早盘 +10%；带动 Cerebras CDR +9.8%（美股 CBRS +8%）、Anthropic CDR +5.4%、CoreWeave +5.1%、Micron +3.6%、Palo Alto +3.4%、Marvell +3.4%、CrowdStrike +3.2%、Palantir +3.1%、Constellation Energy +4.2%；本土科技同步：BlackBerry +5.5%（366 万股）、Shopify +3.8%、Telesat +5.1%、MDA Space +3.2%、Celestica +3.0%。</li>"
  "<li><strong>涨幅榜主线三：贵金属反弹 + 个股。</strong>金 +1.1%/银 +3.5% 下，昨日重挫的金矿股温和回升：Serabi +5.2%、Cadillac +3.3%、Collective +3.3%、San Lorenzo +3.3%、Rio2 +3.3%、Westgold +3.2%、Mining Americas +3.0%、Santacruz Silver +3.0%；铜：NorthIsle +3.7%、Ivanhoe Electric +3.7%；Allied Properties REIT +4.3%（154 万股，办公 REIT 低位反弹）；Neo Performance +3.3%（稀土）；Polaris Renewable +3.2%。</li>"
  "<li><strong>跌幅榜主线一：分级基金 A 类份额连续第二日放量下挫。</strong>Dividend 15 Split A -6.0%（$7.47，116 万股 vs 日均 35 万，量比 5.0 ⚠️）、Financial 15 Split A -4.5%（$8.72，量比 3.9 ⚠️）、North American Financial 15 -2.6%（第 35 名，量比 4.4 ⚠️）——Quadravest 系三只齐跌，而成分银行股/XFN 今日仅 -0.5%，跌幅远超标的组合，属杠杆份额持有人集中减仓；未见 Quadravest 当日公告。DFN 5 日已跌 -10.2%，关注 NAV 月报与配息口径。</li>"
  "<li><strong>跌幅榜主线二：能源 + 个股事件。</strong>WTI -2% 拖累：Imperial Oil -3.1%、International Petroleum -3.5%、Ovintiv -3.0%、Rubellite -4.0%、Tributary -4.3%、Birchcliff -2.7%、Strathcona -2.6%、Whitecap -2.5%；G Mining Ventures -6.3%（$44.62，68 万股）——黄金 +1% 下逆势大跌为跌幅榜首，无当日公告，12/7 Desjardins 目标价 $70→$60、大股东 La Mancha（17%）11 月以来持续减持、Sawiris 退出董事会，叠加 Oko 环评许可待决，资金撤离；Pfizer CDR -4.5%（量比 4.0 ⚠️）——2027 指引营收 $58-61B/EPS $2.70-2.90 均低于预期，专利悬崖 $5B 冲击，美股 PFE -4%；Thomson Reuters -3.9%（$144.68，10 月初以来弱势延续）；Mullen -4.2%、Magna -3.4%（汽车零部件）。</li>"
  "<li><strong>跌幅榜主线三：美股消费/金融 CDR 跟跌。</strong>道指 -1.4% 下，Coinbase CDR -5.6%（比特币走弱，Strategy CDR -3.3%）、Robinhood -3.8%、American Express -3.3%、Fiserv -3.3%、Lululemon -3.2%、Uber -3.2%、Amphenol -3.0%、LVMH -3.0%、Nike -2.8%；本土：Eupraxia -4.6%、Blue Moon -4.2%、HydroGraph -3.9%、Curaleaf -3.6%、Sigma Lithium -3.5%、Kits Eyecare -2.8%。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li><strong>口径提示：</strong>本期为 13:50 ET 补跑快照，量比按 67% 时长占比计算，接近全日口径，数值可信度高于常规早盘。</li>"
  "<li>🔥 <strong>TCS.TO 量比 28</strong>（+54.02%，15.1 万股 vs 日均 0.81 万）：Tecsys，Haveli Investments C$60/股现金私有化（溢价 56%、总额 C$8.97 亿、无融资条件、14.3% 股东已签支持协议），股价一步到位至 $59.2，剩余价差约 1.3%，为并购套利盘；分手费 C$3,140 万，2027 H1 交割。</li>"
  "<li>⚠️ <strong>DFN.TO 量比 5.0</strong>（-6.04%，116 万股 vs 日均 35 万）：Dividend 15 Split A，昨日 -3.4% 后今日放量再跌 6%，成分股（六大行+BCE/ENB/MFC 等）今日基本持平，跌幅与 NAV 脱钩，为杠杆份额抛售；<strong>FTN.TO 量比 3.9</strong>（-4.50%，33 万股）/ <strong>FFN.TO 量比 4.4</strong>（-2.56%，78 万股）同属 Quadravest 系同步放量，无公告。</li>"
  "<li>⚠️ <strong>PFE.TO 量比 4.0</strong>（-4.52%，23 万股 vs 日均 8.6 万）：Pfizer CDR，2027 指引全线低于预期（Eliquis 海外专利到期为主、2028 为谷底年），美股 PFE -4%，CDR 放量跟跌。</li>"
  "<li>⚠️ <strong>ORAC.TO 量比 3.8</strong>（+10.17%，211 万股 vs 日均 83 万）：Oracle CDR，FQ2 大超预期 + $42B 新合同，为今日成交额最大的 CDR 异动，美股 ORCL 自 6 月以来腰斩后的首个重磅反弹。</li>"
  "<li>⚠️ <strong>ELVA.TO 量比 3.4</strong>（+9.15%，43 万股 vs 日均 19 万）：Electrovaya，财报日剧烈反转（盘前 -10% → 盘中 +9%），FY2027 指引保守但 Jamestown 产线 2027 Q2 投产、ElvaPulse 数据中心储能进入竞标，多空分歧大，波动延续。</li>"
  "<li>⚠️ <strong>XNDU.TO 量比 2.1</strong>（+20.00%，150 万股）：Xanadu，量比未达 3 但绝对涨幅居第二，量子板块连续两日反弹（昨 +13%），无公告，追高风险高。</li>"
  "<li><strong>GMIN.TO 量比 1.3</strong>（-6.25%，68 万股）：G Mining，缩量但为跌幅榜首，黄金 +1% 下逆势——非事件性，更像大股东减持/机构调仓延续，留意是否有大宗交易披露。</li>"
  "</ul>"),
 "digest": "Tecsys +54% 🔥（Haveli C$60/股私有化）、Oracle CDR +10%（FQ2 云基础设施 +146%）点燃 AI 链 CDR（Cerebras +9.8%、Anthropic +5.4%、CoreWeave +5.1%），Xanadu +20%、Electrovaya +9%（财报反转）；金银反弹带动金矿股温和回升。跌幅榜：Quadravest 分级基金放量齐跌（DFN -6% ⚠️、FTN -4.5% ⚠️），G Mining -6.3% 逆势领跌，Pfizer CDR -4.5%（2027 指引不及预期），WTI -2% 压能源股（IMO -3.1%、OVV -3.0%）。",
}
for k in ("holdings", "indices", "sectors"):
    if k in prev: D[k] = prev[k]
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L), "keys", list(D.keys()))
