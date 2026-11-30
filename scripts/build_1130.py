# -*- coding: utf-8 -*-
"""Build data/2026-11-30.json from data/_merged.json. Live run ~10:00-10:03 ET (open ~0.5h), FRAC=0.077."""
import json
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-11-30.json"
FRAC = 0.077

def fmtcap(c, cdr=False):
    if not c: return "?"
    s = f"{c/1e9:.1f}B" if c >= 1e9 else f"{c/1e6:.0f}M"
    return s + ("*" if cdr else "")

SEC = dict(META["SEC"])
SEC.update({
 "BTQ.NE":"后量子安全/量子软件","HSLV.TO":"银矿(秘鲁)","TSAT.TO":"卫星通信(LEO)","PANW.TO":"网络安全 CDR","HIVE.TO":"比特币矿机/AI算力",
 "EFX.TO":"油气设备/压缩","GEV.TO":"电力设备/燃机 CDR","TI.TO":"锌矿(纽约州)","CGY.TO":"防务科技/IT服务","ITR.V":"黄金开发(爱达荷)",
 "EMP-A.TO":"食品零售","ADBE.TO":"创意软件 CDR","AP-UN.TO":"办公 REIT","ARTG.V":"黄金(BC Blackwater)","NTR.TO":"钾肥/农化",
 "CVO.TO":"企业AI搜索软件","GAU.TO":"黄金(加纳)","K.TO":"黄金(大型)","QSR.TO":"快餐连锁","HME.V":"油气(重油/聚合物驱)",
 "HUT.TO":"比特币矿机/AI数据中心","VRT.TO":"数据中心电力/散热 CDR","LULU.TO":"运动服饰 CDR","WMT.TO":"大型零售 CDR","NOWS.TO":"企业软件 CDR",
})
NAME = dict(META["NAME"])
NAME.update({"BTQ.NE":"BTQ Technologies","HSLV.TO":"Highlander Silver","HUT.TO":"Hut 8","CLS.TO":"Celestica","TSAT.TO":"Telesat",
 "VRT.TO":"Vertiv CDR","PANW.TO":"Palo Alto Networks CDR","HIVE.TO":"HIVE Digital","KEEL.TO":"Keel Infrastructure","MOON.V":"Blue Moon Metals",
 "ZDC.V":"Zedcor","FDY.TO":"Faraday Copper","EFX.TO":"Enerflex","GEV.TO":"GE Vernova CDR","TI.TO":"Titan Mining","TLO.TO":"Talon Metals",
 "CNL.TO":"Collective Mining","CGY.TO":"Calian Group","NG.TO":"NovaGold","ITR.V":"Integra Resources","LULU.TO":"Lululemon CDR",
 "CADY.TO":"Cadillac Mines","EMP-A.TO":"Empire Co","TRI.TO":"Thomson Reuters","ADBE.TO":"Adobe CDR","WMT.TO":"Walmart CDR",
 "AP-UN.TO":"Allied Properties REIT","NOWS.TO":"ServiceNow CDR","VGZ.TO":"Vista Gold","ARTG.V":"Artemis Gold","NTR.TO":"Nutrien",
 "CVO.TO":"Coveo Solutions","AYA.TO":"Aya Gold & Silver","GAU.TO":"Galiano Gold","SICO.V":"Silverco Mining","K.TO":"Kinross Gold",
 "TF.TO":"Timbercreek Financial","GIB-A.TO":"CGI","DSV.TO":"Discovery Mining","QSR.TO":"Restaurant Brands","HME.V":"Hemisphere Energy"})

def row(i, v):
    sym = v["sym"]; cdr = v.get("cdr", False)
    vr = round(v["vol"] / (v["avg"] * FRAC), 1) if v.get("avg") else None
    name = v["name"]
    for cut in (" Shs", " SHS", " Inc.", " Inc", " Corp.", " Corporation", " Limited", " Ltd.", " Ltd", " Company", " N.V", ", ", " SA", " plc"):
        if cut in name: name = name.split(cut)[0]
    name = name.rstrip(", ")
    if cdr and "CDR" not in name: name += " CDR"
    name = NAME.get(sym, name.strip())
    return [i, sym, name, f"{v['price']:.2f}", f"{v['chg']:+.2f}%", fmtcap(v.get("cap"), cdr), SEC.get(sym, v.get("tvsector") or "?"), vr]

DROP = set()
g = [v for v in M["g"] if v["sym"] not in DROP][:30]
l = [v for v in M["l"] if v["sym"] not in DROP][:30]
G = [row(i, v) for i, v in enumerate(g, 1)]
L = [row(i, v) for i, v in enumerate(l, 1)]
for r in G + L:
    if r[6] == "?": print("NO SECTOR", r)

D = {
 "date": "2026-11-30", "weekday": "周一",
 "snapshot": "2026-11-30 10:03 ET 盘中（开盘约 33 分钟）",
 "market_state": "REGULAR",
 "vr_note": "量比 = 当日成交量 ÷ (3个月日均量 × 0.077)，0.077 为截至快照时已开盘 0.5h/6.5h 的时长占比。开盘首半小时成交结构偏前置，量比普遍偏高，2–3 倍属正常区间，重点看 ≥5 的。⚠️≥3，🔥≥8。",
 "gainers": G, "losers": L,
 "table_notes": [
  "带 * 的 CDR 行市值为美股母公司总市值的加元换算（TradingView 口径），非加拿大挂牌份额；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。",
  "Yahoo 80+80 行时间戳均为 11/30 10:00–10:03 ET，无停牌僵尸行。BTQ.NE 为 Cboe 主挂牌（纳斯达克主上市，加拿大仅 Cboe 线），Yahoo v7 + TV symbol lookup 核对为当日真实成交（TV +16.1% / 2.1 万股为滞后 15 分钟报价）。",
  "TradingView 交叉验证：涨幅榜 30 只中 TV 前 60 行覆盖 24 只、涨跌幅方向一致（TV 延迟 15 分钟，开盘半小时内幅度差 1–3pt 属正常）；BTQ/TSAT/MOON/TLO/CNL/NEO 在 TV 60 行外，用 symbol lookup 单独核对为当日成交。跌幅榜 30 只中 HG.CN/CADY/ARTG/MAU/SICO/TCL-A/DOL 同样 lookup 核对一致。NOC（Northrop CDR）TV 有行但 Yahoo 无今日成交，未入榜。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 开盘后持平于 34,834（-0.02%），上周累涨 5% 创三年多最佳单周后、11 月最后一个交易日观望为主。宏观：StatCan 上午 8:30 公布 Q3 GDP 年化 +2.2%，高于 BoC 预测 2.0% 与市场共识 1.5–1.6%（Q2 上修至 4.1%），12 月加息概率上升、加元走强；美股期货开盘前标普 +0.5%、纳指 +1%，存储/光通信板块领涨。贵金属早盘小幅震荡：金 ~$3,650–3,700（盘中触及 $3,704 后回落）、银 ~$43.6–44（盘中近 $45 后回吐），11 月金价累跌 5.4%、料连续第三月下跌。</li>"
  "<li><strong>涨幅榜主线一：AI 存储/算力链经 CDR 传导（30 席中 13 席为美股 CDR）。</strong>周末 SK 海力士/三星在首尔大涨带动全球存储股，美股盘前 Seagate +7%、西部数据 +6%、SK hynix ADR +6%、Micron +4%、SanDisk +5–7%；CDR 对应：Western Digital CDR +9.8% 居榜首（量比 4.5）、Micron CDR +6.2%（68 万股、量比 4.4）、SanDisk CDR +5.8%（86 万股、量比 8.0 🔥）、Dell CDR +5.2%（18 万股、量比 25 🔥——Dell 11/25 Q3 大超预期后连续第四个交易日放量）。神经云：Nebius CDR +8.6%、CoreWeave CDR +7.8%（量比 4.1）；Anthropic CDR +7.2%（母股上市第二周续涨）；Vertiv CDR +5.9%、Palo Alto CDR +5.7%、Coherent CDR +5.3%、Broadcom CDR +4.4%、GE Vernova CDR +4.0%。注意：Nvidia 美股盘前逆势 -0.2~0.5%（华为 HBM 2 月发布新设计 + CXMT 竞争担忧），今日是「存储/光通信涨、GPU 不涨」的结构。</li>"
  "<li><strong>涨幅榜主线二：加拿大本土 AI/算力/量子跟涨。</strong>Hut 8 +9.0%（Compass Point 今晨首评 Buy、目标价 US$90、隐含 72% 上行；12.7 万股、量比 2.5）、Celestica +7.4%（AI 服务器 ODM，Zacks 今日「Bull of the Day」，随 Dell/存储链反弹）、Xanadu Quantum +6.4%（美股 XNDU 开盘 $2.10 近 52 周低点 $1.69 反弹，量比 3.3）、HIVE Digital +5.7%、Keel Infrastructure +5.4%（67 万股）、BTQ Technologies +9.8% 连续第二日（11/27 +25.8%；量子/后量子概念随 IonQ 等反弹，Cboe 线 4.5 万股、量比 4.7）、Kraken Robotics +4.1%、Electrovaya +4.9%。</li>"
  "<li><strong>涨幅榜主线三：个股消息。</strong>Highlander Silver +9.2%（今晨 7:00 公告秘鲁 Corani 银矿 46 孔钻探结果——步出孔在原矿化带外 150 米见 53.45m@114.8 g/t Ag（含 13.66m@356.7 g/t），验证矿体东延；45 万股、量比 7.6 ⚠️，11/12 首季财报后跌 16% 的超跌反弹）；Telesat +6.4%（11/27 Globe 报道与德国联邦国防军就 Lightspeed 临时军用卫星容量「接近达成协议」，叠加 11/20 Quebecor 合作探讨；但 12/6 到期 US$17.1 亿债务仍靠 1/18 standstill 续命，1.6 万股薄量、量比 3.6）；Zedcor +4.8%（无新公告，11/27 -5.1% 后反弹，14 万股、量比 9.4 🔥——TSXV 小盘开盘半小时集中成交所致）；Groupe Dynamite +4.4%、Aritzia +3.3%（黑五/网络星期一零售数据乐观）；Enerflex +4.1%；铜/镍开发商小幅跟涨：Faraday +4.3%、Talon +3.7%、Trilogy +3.6%、Blue Moon +4.8%、Titan Mining +3.7%（锌，量比 5.0）。</li>"
  "<li><strong>跌幅榜主线：财报个股利空 + 黄金股回吐 + 防御/软件 CDR 走弱。</strong>Calian Group -13.3% 一骑绝尘（今晨 Q4 财报双 miss：营收 C$2.01 亿 vs 预期 2.19 亿、调整后 EPS $0.69 vs 预期 $0.82，持续经营利润仅 $110 万；6.7 万股已超全日均量 2.2 倍，量比 28 🔥，为今日唯一真正的基本面驱动放量）；Shopify -4.8%（黑五 GMV $76 亿、同比 +21–22%，但增速低于去年 25%，Deutsche Bank 称黑五占 Q4 GMV 比重由 5.0% 降至 4.8%「略偏负面」；美股 SHOP 盘前 -1.6% 后盘中扩大至 -2~-5%；42 万股、量比 2.9）；Thomson Reuters -3.0%（11/27 +2.1% 后回吐，无新消息；AI 支出侵蚀利润担忧持续，YTD -15%）；Empire -3.4%（消费必需品连续第二日被抛，上周五 -1.6%）；Nutrien -2.4%、Restaurant Brands -1.8%、Dollarama -1.5%、CGI -1.9%（防御/软件 IT 服务被轮出）。黄金股回吐上周五大涨：NovaGold -4.8%（12/1 完成 Donlin 40% 收购 + 转 NYSE 主上市、TSX 摘牌在即，47 万股、量比 7.4 ⚠️ 为摘牌前仓位调整）、Integra -4.3%、Cadillac Mines -3.7%、Vizsla -3.3%、Vista Gold -2.5%、Artemis -2.4%、Aya -2.2%、Galiano -2.1%、Montage -2.0%、Silverco -2.0%、Kinross -1.9%、Discovery -1.8%——金价早盘持平、11 月累跌 5.4%，上周五 +5.4% 的黄金板块今日获利了结。CDR 跌幅：Lululemon CDR -4.1%（量比 3.1）、Adobe CDR -2.8%（量比 5.6，美股 ADBE 盘前仅 -0.3%，CDR 错价）、Walmart CDR -2.6%（量比 3.5，网络星期一促销战开打、美股盘前 -0.4%）、ServiceNow CDR -2.5%、Nike CDR -2.4%。其他：HydroGraph -4.9%（11/27 +8.7% 后回吐）、Allied Properties REIT -2.6%（连续第二日）、Hemisphere Energy -1.8%（11/26 Q3：火灾致产量 -31%、2026 指引暂停；9.4 万股、量比 10.1 🔥，TSXV 小盘开盘放量）、Timbercreek Financial -1.9%（量比 4.7）、Coveo -2.4%。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li>🔥 <strong>CGY.TO 量比 28</strong>（-13.3%，6.7 万股 vs 日均 3.1 万）：Calian Group 今晨 Q4 财报营收/EPS 双 miss（营收 -8%、EPS -16% vs 预期），管理层归因于战略性支出与项目时点；FY26 营收首破 C$9 亿、积压订单创纪录但未能对冲季度失望。开盘半小时成交已是全日均量 2.2 倍，机构抛售明确——今日跌幅榜唯一的基本面驱动放量。</li>"
  "<li>🔥 <strong>DELL.TO 量比 25</strong>（+5.2%，18 万股 vs .TO 日均 9.4 万）：Dell CDR 11/25 Q3 超预期 + 上调指引 + $250 亿回购后，连续第四个交易日量比 >10（11/25 量比 13）。今日随存储链反弹，母股盘前 +2~3%；CDR 日均基数小放大了量比，属财报周持续换手而非新信息。</li>"
  "<li>🔥 <strong>HME.V 量比 10.1</strong>（-1.8%，9.4 万股 vs 日均 12 万）：Hemisphere Energy 11/26 Q3 财报（火灾致产量 -31%、指引暂停、12/14 除息 $0.025）后第二个交易日，TSXV 小盘开盘集中成交；价格仅 -1.8%、量大，属消化财报的换手而非恐慌。TV 显示 -4.0%（滞后报价），以 Yahoo -1.8% 为准。</li>"
  "<li>🔥 <strong>ZDC.V 量比 9.4</strong>（+4.8%，14 万股 vs 日均 20 万）：Zedcor 无新公告，11/27 -5.1% 后反弹；TSXV 小盘开盘半小时成交占全日比重天然偏高，量比虚高，勿作为信号。</li>"
  "<li>🔥 <strong>SNDK.TO 量比 8.0</strong>（+5.8%，86 万股 vs 日均 140 万）：SanDisk CDR 随美股 SNDK 盘前 +5~7% 续涨（11/27 +11.5% 后第二日），存储链是今日全球最强板块（SK 海力士/三星首尔大涨）。TSX 流动性最好的 CDR 之一，开盘半小时 86 万股为实质性资金涌入。</li>"
  "<li>⚠️ <strong>HSLV.TO 量比 7.6</strong>（+9.2%，45 万股 vs 日均 77 万）：Highlander Silver 今晨 Corani 步出钻探高品位银（53.45m@114.8 g/t 含 13.66m@356.7 g/t），矿体东延 150 米；叠加 11/12 首季财报后 -16% 的超跌，为今日涨幅榜最明确的「消息+放量」组合。</li>"
  "<li>⚠️ <strong>NG.TO 量比 7.4</strong>（-4.8%，47 万股 vs 日均 83 万）：NovaGold 明日 12/1 完成 Donlin Gold 40% 收购并转 NYSE 主上市、TSX 摘牌——加拿大线最后交易日前的被动仓位调整（指数/基金须在摘牌前清仓），叠加黄金股整体回吐，非基本面利空。</li>"
  "<li>⚠️ <strong>ADBE.TO 量比 5.6 / PANW.TO 5.5 / COHR.TO 5.2 / TI.TO 5.0 / BTQ.NE 4.7 / TF.TO 4.7 / WDC.TO 4.5 / MU.TO 4.4 / CRWV.TO 4.1</strong>：ADBE CDR -2.8% 而美股盘前仅 -0.3%，为薄量 CDR 错价；其余为存储/AI CDR 随板块放量（方向与母股一致）及小盘开盘效应。Titan Mining（锌）+3.7% 仅 2.3 万股，无消息。</li>"
  "<li>开盘半小时量比口径说明：以 0.077 的时长占比折算，开盘集中成交使 2–3 倍属正常区间；今日 60 只中量比 ≥3 的有 25 只，但剔除开盘效应后真正「消息+放量」的只有 Calian（财报）、Highlander（钻探）、SanDisk/Dell（存储链）、NovaGold（摘牌调仓）五组。</li>"
  "</ul>"),
 "digest": "开盘 33 分钟：TSX 持平 34,834（上周 +5% 后观望），Q3 GDP 年化 +2.2% 超预期、12 月加息概率升。涨幅榜由 AI 存储链 CDR 主导（30 席 13 席 CDR）：Western Digital CDR +9.8% 居首、Micron CDR +6.2%、SanDisk CDR +5.8%（量比 8🔥）、Dell CDR +5.2%（量比 25🔥）、Nebius +8.6%、CoreWeave +7.8%、Anthropic +7.2%；本土 Hut 8 +9.0%（Compass Point 首评 Buy）、Celestica +7.4%、Xanadu +6.4%、BTQ +9.8%；Highlander Silver +9.2%（Corani 步出钻探高品位银，量比 7.6⚠️）、Telesat +6.4%（德军 Lightspeed 协议临近）。跌幅榜：Calian -13.3%（Q4 双 miss，量比 28🔥）、Shopify -4.8%（黑五 GMV +21% 增速放缓）、NovaGold -4.8%（明日 TSX 摘牌调仓，量比 7.4⚠️）、黄金股集体回吐（Integra/Cadillac/Vizsla/Vista/Artemis/Aya -2~-4%）、Thomson Reuters -3.0%、Empire -3.4%、Lululemon/Adobe/Walmart CDR -2.6~-4.1%。",
}
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L))
for r in G + L: print(r)
