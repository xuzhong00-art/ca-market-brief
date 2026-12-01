# -*- coding: utf-8 -*-
"""Build data/2026-12-01.json from data/_merged.json. Live run 10:00-10:02 ET (open ~31 min), FRAC=0.08."""
import json
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-01.json"
FRAC = 0.08

def fmtcap(c, cdr=False):
    if not c: return "?"
    s = f"{c/1e9:.1f}B" if c >= 1e9 else f"{c/1e6:.0f}M"
    return s + ("*" if cdr else "")

SEC = dict(META["SEC"])
SEC.update({
 "HIVE.TO":"比特币矿机/AI算力","SXGC.TO":"黄金勘探(澳洲维州)","MSTR.TO":"比特币财库 CDR","COIN.TO":"加密交易所 CDR","GSKR.V":"黄金勘探",
 "NEO.TO":"稀土磁材","PLTR.TO":"AI数据分析 CDR","MACK.V":"金银勘探","WGX.TO":"黄金(澳洲)","BTQ.NE":"后量子安全/量子软件",
 "BIP.TO":"全球基建(公用/运输/数据)","ATRL.TO":"工程咨询/核电","NFI.TO":"客车制造","CFP.TO":"木材","GOOS.TO":"奢侈服饰",
 "VHI.TO":"医疗软件","DOO.TO":"动力运动车","OGG.V":"黄金勘探/权利金","SJ.TO":"木制品(电杆/铁路枕木)","PANW.TO":"网络安全 CDR",
 "DNG.TO":"黄金选矿(秘鲁)","WELL.TO":"数字医疗","ITR.V":"黄金开发(爱达荷)","GIL.TO":"服装制造","DSG.TO":"物流软件",
 "QSR.TO":"快餐连锁","DBM.TO":"建材分销","ADBE.TO":"创意软件 CDR","GFL.TO":"环卫服务","CAE.TO":"飞行模拟/培训",
 "CBRS.TO":"AI芯片(晶圆级) CDR","HUT.TO":"比特币矿机/AI数据中心","KEEL.TO":"AI数据中心/电力",
})
NAME = dict(META["NAME"])
NAME.update({"CBRS.TO":"Cerebras CDR","HUT.TO":"Hut 8","KEEL.TO":"Keel Infrastructure","AUXX.V":"Gold X2 Mining","HIVE.TO":"HIVE Digital",
 "SXGC.TO":"Southern Cross Gold","MSTR.TO":"Strategy CDR","COIN.TO":"Coinbase CDR","HOOD.TO":"Robinhood CDR","ABXX.TO":"Abaxx Technologies",
 "GSKR.V":"Goldsky Resources","NEO.TO":"Neo Performance","VRT.TO":"Vertiv CDR","PLTR.TO":"Palantir CDR","MACK.V":"Mackay Gold & Silver",
 "SMCI.TO":"Super Micro CDR","SOIL.TO":"Saturn Oil & Gas","WGX.TO":"Westgold Resources","FDY.TO":"Faraday Copper","TNZ.TO":"Tenaz Energy",
 "HBM.TO":"Hudbay Minerals","EFR.TO":"Energy Fuels","CS.TO":"Capstone Copper","VLE.TO":"Valeura Energy","ARG.TO":"Amerigo Resources",
 "BTQ.NE":"BTQ Technologies","GTII.CN":"Green Thumb","BIP.TO":"Brookfield Infrastructure","ATRL.TO":"AtkinsRéalis","BYD.TO":"Boyd Group",
 "NFI.TO":"NFI Group","CFP.TO":"Canfor","GOOS.TO":"Canada Goose","TRI.TO":"Thomson Reuters","VHI.TO":"Vitalhub","RBA.TO":"RB Global",
 "DOO.TO":"BRP","OGG.V":"Osisko Gold Group","SJ.TO":"Stella-Jones","BHC.TO":"Bausch Health","PANW.TO":"Palo Alto Networks CDR",
 "DNG.TO":"Dynacor Group","WELL.TO":"WELL Health","ITR.V":"Integra Resources","WSP.TO":"WSP Global","GIL.TO":"Gildan Activewear",
 "DSG.TO":"Descartes Systems","QSR.TO":"Restaurant Brands","DBM.TO":"Doman Building Materials","ADBE.TO":"Adobe CDR","GFL.TO":"GFL Environmental",
 "EXE.TO":"Extendicare","CAE.TO":"CAE","SLS.TO":"Solaris Resources","AVGO.TO":"Broadcom CDR"})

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

# NTLX.V: Yahoo market cap uses pre-consolidation share count (14:1 on 2026-09-02); real cap ~C$69M < $200M -> fails filter.
# ZNVD.NE: unsponsored NVIDIA CDR, duplicate of NVDA.TO (483 shares).
DROP = {"NTLX.V", "ZNVD.NE"}
g = [v for v in M["g"] if v["sym"] not in DROP][:30]
l = [v for v in M["l"] if v["sym"] not in DROP][:30]
G = [row(i, v) for i, v in enumerate(g, 1)]
L = [row(i, v) for i, v in enumerate(l, 1)]
for r in G + L:
    if r[6] == "?": print("NO SECTOR", r)

D = {
 "date": "2026-12-01", "weekday": "周二",
 "snapshot": "2026-12-01 10:01 ET 盘中（开盘约 31 分钟）",
 "market_state": "REGULAR",
 "vr_note": "量比 = 当日成交量 ÷ (3个月日均量 × 0.08)，0.08 为截至快照时已开盘 31 分钟/6.5h 的时长占比。开盘首半小时成交结构偏前置，量比普遍偏高，2–3 倍属正常区间，重点看 ≥5 的。⚠️≥3，🔥≥8。",
 "gainers": G, "losers": L,
 "table_notes": [
  "带 * 的 CDR 行市值为美股母公司总市值的加元换算（TradingView 口径），非加拿大挂牌份额；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。",
  "Yahoo 80+80 行时间戳均为 12/01 10:00–10:01 ET，无停牌僵尸行。剔除 2 行：NTLX.V（NeuroThera Labs +11.1%，Yahoo 市值 $424M 用的是 9/2 14:1 并股前股数，真实市值约 $69M 不达 $200M 门槛，且日均量仅 1.6 千股）；ZNVD.NE（NVIDIA 无保荐 CDR，与 NVDA.TO 同一标的，仅 483 股）。",
  "TradingView 交叉验证：涨幅榜 30 只中 TV 前 60 行（stock+dr）覆盖 27 只、方向一致（TV 延迟 15 分钟，幅度差 1–4pt 属正常）；TNZ/SLS 在 TV 60 行外，用 symbol lookup 核对为当日成交。跌幅榜 BTQ.NE（Cboe 主挂牌）TV lookup 显示 -11.9%、Yahoo 筛选器 -8.8%（同为滞后/实时差异，以 Yahoo 为准）；BYD/CFP/RBA/DOO/OGG/SJ/BHC/DSG/DBM 均 lookup 核对为当日成交。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 开盘 +0.3% 至 35,061，12 月首日由商品股带动；昨日收 34,951（+0.3%）但 11 月累跌 1.9%。宏观背景：美股期货盘前标普 +0.65%、纳指 +0.9%，VIX 回落至 20.5；布油/WTI $83.7（+1.6%）、金 $3,693（+0.75%）、比特币 $61.2K（+2.7%，从上周 $57.8K 低点反弹）。本周焦点：加拿大六大行 Q4 财报（周二 Scotiabank 起）、周三 BoC 利率决议。</li>"
  "<li><strong>涨幅榜主线一：AI 算力/电力链经 CDR 传导（30 席中 14 席 CDR）。</strong>Cerebras CDR +26.4% 居榜首（量比 18 🔥）：今晨宣布与 Nvidia 多年合作——Nvidia GB300 NVL72 做 prompt 处理、Cerebras CS-3 做 token 生成，由 Dynamo 框架协调，客户数据中心已开始部署；美股 CBRS 盘前 +20%（自 5 月 IPO 价 $185 跌去 46% 后的空头回补式反弹）。Bloom Energy CDR +15.7%（量比 20 🔥）：昨日母股 +18.7% 后今晨盘前再 +8%，驱动为 SpaceX 数据中心燃料电池供电报道。Vertiv CDR +5.7%、CoreWeave CDR +5.7%（量比 7.8 ⚠️）、Lumentum CDR +5.7%（量比 6.5 ⚠️，光通信续涨）、Palantir CDR +5.5%、Super Micro CDR +4.6%、Marvell CDR +4.5%（量比 4.6）、AMD CDR +4.5%、NVIDIA CDR +4.1%（80 万股、量比 3.9）、Broadcom CDR +3.6%（周四 12/4 财报前）。</li>"
  "<li><strong>涨幅榜主线二：比特币反弹 + Hut 8 资产重组。</strong>Hut 8 +13.1%（量比 4.0 ⚠️）：今晨公告与控股子公司 American Bitcoin（ABTC）达成最高 US$4.6 亿的「场地回购」协议——Hut 8 可通知 ABTC 在 45 天内撤出 4 个矿场（Vega/Medicine Hat/Drumheller/Salt Creek），已对约 200MW 发出撤离通知，释放电力容量转向 AI/HPC；叠加比特币 +2.7% 至 $61.2K，加密链集体反弹：HIVE Digital +8.7%（76 万股、量比 4.1 ⚠️）、Strategy CDR +8.2%、Coinbase CDR +8.0%（量比 4.4 ⚠️）、Robinhood CDR +7.3%、Keel Infrastructure +11.0%（113 万股、量比 4.0 ⚠️；前 Bitfarms，已清仓全部 BTC 转型 AI 数据中心，Moses Lake 2027 产收，随 Hut 8/算力链反弹）、Xanadu Quantum +6.7%（量比 3.4 ⚠️）、Abaxx +7.0%。</li>"
  "<li><strong>涨幅榜主线三：商品——铜/油/金/铀全线走强。</strong>铜：Hudbay +4.1%、Capstone +3.9%、Faraday +4.2%、Amerigo +3.6%；油气：Saturn +4.6%、Tenaz +4.1%、Valeura +3.7%（油价 +1.6%）；铀/稀土：Energy Fuels +4.1%、Neo Performance +5.8%；黄金勘探跟涨金价（$3,693 +0.75%）：Southern Cross Gold +8.5%（今日公告 Sunday Creek 地下钻探启动、14 台钻机运转、2027 年 2 月增至 24 台、H1 2027 出首份资源量估算）、Gold X2 +10.0%（3.1 万股薄量）、Goldsky +6.8%、Mackay Gold & Silver +5.0%（量比 15 🔥，TSXV 小盘 6.8 万股已超全日均量）、Westgold +4.4%。</li>"
  "<li><strong>跌幅榜主线：风险偏好回归下的防御/高股息回吐，无财报级利空。</strong>跌幅榜整体温和（第 10 名起跌幅已 <2.4%），为典型「risk-on 日」结构：Brookfield Infrastructure -5.8%（67 万股、量比 8.1 🔥）——11/19 完成 BIP/BIPC 合并为单一公司 BIP Inc.、11/23 新代码开始交易，昨日随 11 月底指数调仓买盘 +5.7% 创 52 周新高 US$51.03（纽交所成交 949 万股 = 日均 1.8 倍），今日调仓买盘消失后回吐；AtkinsRéalis -5.3%（29 万股、量比 7.0 ⚠️）：未见当日公告，11/5 Q3 下调区域工程业务 2026 增长指引（中东疲软）后股价承压，今日为 11/25 低点 $83 后的反弹夭折；Quebecor -3.8%、Rogers -1.3%（电信防御股被轮出）；Thomson Reuters -2.4%（连续第二日，昨日 -3.0%）；Restaurant Brands -1.2%、GFL -1.1%、WSP -1.3%、CAE -1.1%、Extendicare -1.1%（防御/基建）。</li>"
  "<li><strong>跌幅榜其他：</strong>BTQ Technologies -8.8%（Cboe 线 6.9 万股、量比 9.7 🔥）——11/27 +25.8%、11/30 +9.8% 两日暴涨后获利了结，今晨 CEO 发公开信回应 CIRG 对 Anthropic 格密码研究的评估（并非利空，但两日累涨 38% 后高位换手；Nasdaq 母股盘前 +8.8% 与加拿大线背离，反映 TSX 开盘后的抛压）；Green Thumb -6.0%（昨日 +8.2% 后回吐，美国大麻 MSO 板块波动；量比 3.7 ⚠️）；Boyd Group -3.8%（NYSE 双挂牌首周持续走弱，Q3 利润率仅 4.3%）；NFI Group -3.5%（量比 4.7 ⚠️，客车制造无新公告）；Canfor -2.7%（木材）；Canada Goose -2.6%；Vitalhub -2.1%（量比 4.7 ⚠️）；Integra -1.3%（量比 5.6 ⚠️，金矿开发商逆板块回落）；CDR 跌幅：Palo Alto CDR -1.4%（量比 6.3 ⚠️，网络安全在 AI 硬件日被轮出）、SanDisk CDR -1.3%（72 万股、量比 6.4 ⚠️，昨日 +5.8% 后存储链歇脚）、Adobe CDR -1.2%。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li>🔥 <strong>BE.TO 量比 20</strong>（+15.7%，14.4 万股 vs .TO 日均 9.2 万）：Bloom Energy CDR，母股昨日 +18.7%、今晨盘前再 +8%，SpaceX 数据中心燃料电池供电报道点燃「AI 电力」交易；开盘半小时成交已达全日均量 1.6 倍，为真实资金流入。注意 BE 今年已六次单日 +18%，12 月历史上四年里有四年跌 >10%，波动极高。</li>"
  "<li>🔥 <strong>CBRS.TO 量比 18</strong>（+26.4%，4.9 万股 vs 日均 3.3 万）：Cerebras CDR，Nvidia 多年合作协议（分离式推理架构）是实质性基本面利好，母股盘前 +20%、分析师目标中位 $207。CDR 日均基数小放大量比，但 30 分钟成交超全日均量 1.5 倍是明确的买盘。今日加股涨幅王。</li>"
  "<li>🔥 <strong>MACK.V 量比 15</strong>（+5.0%，6.8 万股 vs 日均 5.6 万）：Mackay Gold & Silver，未见当日公告，TSXV 小盘金银勘探随金价 +0.75% 放量，开盘半小时效应，勿作为信号。</li>"
  "<li>🔥 <strong>BTQ.NE 量比 9.7</strong>（-8.8%，6.9 万股 vs 日均 8.9 万）：BTQ Technologies 两日累涨 38% 后高位换手。今晨 CEO 公开信谈「加密敏捷性」属营销性质；Nasdaq 母股盘前 +8.8% 与 Cboe 线 -8.8% 方向相反——加拿大线开盘抛压更重，关注美股开盘后是否收敛。</li>"
  "<li>🔥 <strong>BIP.TO 量比 8.1</strong>（-5.8%，67 万股 vs 日均 103 万）：Brookfield Infrastructure 新公司（BIP Inc.）昨日指数调仓日 +5.7% 创 52 周新高后今日回吐，属被动资金流造成的「涨一天跌一天」，非基本面变化；Q3 营收 +9.7%、股息 US$0.455/季不变。</li>"
  "<li>⚠️ <strong>CRWV.TO 量比 7.8</strong>（+5.7%，33 万股）：CoreWeave CDR 随 Cerebras/Nvidia 推理合作消息及算力链反弹，连续第二日放量（昨日 +7.8%、量比 4.1）。</li>"
  "<li>⚠️ <strong>ATRL.TO 量比 7.0</strong>（-5.3%，29 万股 vs 日均 52 万）：AtkinsRéalis 未见当日公告，Q3 后下调 2026 区域增长指引的阴影持续，今日跌幅在 TSX 大盘股中最大，值得盯一下盘中是否有分析师评级/项目消息。</li>"
  "<li>⚠️ <strong>LUME.TO 6.5 / SNDK.TO 6.4 / PANW.TO 6.3 / ITR.V 5.6 / NFI.TO 4.7 / VHI.TO 4.7 / MRV.TO 4.6 / COIN.TO 4.4 / HIVE.TO 4.1 / HUT.TO 4.0 / KEEL.TO 4.0 / NVDA.TO 3.9</strong>：Hut 8（US$4.6 亿 ABTC 场地回购、转向 AI/HPC）与 Lumentum/Marvell/NVIDIA/CoreWeave/Coinbase/HIVE/Keel 为算力+加密链随板块放量，方向与母股/比特币一致；SanDisk CDR 昨日 +5.8% 后 -1.3% 高位换手；Palo Alto CDR 被轮出；Integra/NFI/Vitalhub 为中小盘开盘效应，无消息。</li>"
  "<li>开盘 31 分钟量比口径说明：以 0.08 时长占比折算，开盘集中成交使 2–3 倍属正常区间；今日 60 只中量比 ≥3 的有 22 只，但剔除开盘效应后真正「消息+放量」的只有 Cerebras（Nvidia 合作）、Bloom（SpaceX 电力）、Hut 8（ABTC 协议）、Brookfield Infra（指数调仓回吐）、BTQ（两日暴涨后换手）五组。</li>"
  "</ul>"),
 "digest": "开盘 31 分钟：TSX +0.3% 至 35,061，12 月首日商品股领涨，油 +1.6%、金 +0.75%、比特币 +2.7% 至 $61.2K；本周看六大行财报+周三 BoC 决议。涨幅榜由 AI 算力/电力 CDR 主导（30 席 14 席 CDR）：Cerebras CDR +26.4% 居首（Nvidia 多年推理合作，量比 18🔥）、Bloom Energy CDR +15.7%（SpaceX 数据中心供电，量比 20🔥）、Vertiv/CoreWeave/Lumentum/Palantir CDR +5.5~5.7%、AMD/NVIDIA CDR +4%；本土 Hut 8 +13.1%（US$4.6 亿 ABTC 场地回购转 AI/HPC）、Keel +11.0%、HIVE +8.7%、Xanadu +6.7%；铜（Hudbay/Capstone/Faraday +4%）、油气（Saturn/Tenaz +4~5%）、黄金勘探（Southern Cross +8.5% 地下钻探启动）全线走强。跌幅榜温和、无财报级利空：Brookfield Infra -5.8%（昨日指数调仓 +5.7% 后回吐，量比 8.1🔥）、AtkinsRéalis -5.3%（量比 7.0⚠️，无公告）、BTQ -8.8%（两日 +38% 后换手，量比 9.7🔥）、Green Thumb -6.0%、Quebecor -3.8%、Thomson Reuters -2.4%、电信/防御股被轮出。",
}
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L))
for r in G + L: print(r)
