# -*- coding: utf-8 -*-
"""Build data/2026-12-14.json from data/_merged.json. Early session (10:00 ET, ~30 min open), FRAC=0.077."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-14.json"
FRAC = 0.077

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
 "CAPT.V": "Capitan Silver", "STC.TO": "Sangoma Technologies", "BMY.TO": "Bristol-Myers Squibb CDR", "FTN.TO": "Financial 15 Split A",
 "BTQ.NE": "BTQ Technologies", "QNC.V": "Quantum eMotion", "SNDK.TO": "SanDisk CDR", "CRWV.TO": "CoreWeave CDR",
 "MRV.TO": "Marvell CDR", "GEV.TO": "GE Vernova CDR", "ORAC.TO": "Oracle CDR", "ANET.TO": "Arista Networks CDR",
 "NBIS.TO": "Nebius CDR", "CEGS.TO": "Constellation Energy CDR", "BA.TO": "Boeing CDR", "TSLA.TO": "Tesla CDR",
 "MU.TO": "Micron CDR", "AVGO.TO": "Broadcom CDR", "NFLX.TO": "Netflix CDR", "RFA.TO": "RFA Financial",
})
SEC.update({
 "CAPT.V": "白银勘探", "STC.TO": "通信软件(并购中)", "BMY.TO": "制药 CDR", "FTN.TO": "分级基金(金融)",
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
 "date": "2026-12-14", "weekday": "周一",
 "snapshot": "2026-12-14 10:00 ET · 开盘约30分钟",
 "market_state": "REGULAR",
 "vr_note": "量比 = 当日成交量 ÷（3 个月日均量 × 已开盘时长占比≈7.7%）。⚠️≥3，🔥≥8。早盘窗口短，低流动性股票的量比易被少数几笔交易放大，解读需结合绝对成交额；CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值的加元换算（CDR 为加元对冲存托凭证，按加股计入榜单）；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。",
  "Yahoo 筛选器 160 行 regularMarketTime 全部为 12/14 当日时间戳，本期无停牌僵尸数据需剔除。CDR 补查（TV type=dr）新增 SanDisk、CoreWeave、Marvell、GE Vernova、Arista、Nebius、Constellation Energy、Bristol-Myers、Boeing、Netflix 等 .TO 挂牌进入候选池。",
  "TradingView 交叉验证：60 只方向逐只一致（TV 延迟 15 分钟，幅度略有差异）。TV 榜单未收录的 RFA/AFN/ESI/PDN/JOY/DRX/MOON/APM/ECOR/CERT/FTN/CS/NUAG/OGG 经 TV 单票查询确认均有 12/14 当日成交、方向一致，保留；其中 DRX.TO（Yahoo $22.58/-4.77% vs TV $23.79/+0.34%）为低流动性股早盘报价跳动，以 Yahoo 实时为准，待收盘确认。",
  "BTQ.NE 为 NEO 挂牌（美股主挂牌 Nasdaq: BTQ），NEO 成交稀疏、前收盘价滞后，-23% 中含对美股上周连跌（12/11 -13%）的补跌成分，非单日真实跌幅；TV 市值字段（$7.9M）为错误口径，表中市值取 Yahoo。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 早盘 -0.13% 至 34,666，上周五收 34,712（-0.38%）后继续在 34,700 附近盘整；纳指 +0.96%，AI/半导体反弹带动。商品：WTI +1.3% 至 $78.2（上周五因伊朗谈判预期跌 6% 后反弹），黄金 -0.9% 至 $3,712、白银 -1.9% 至 $42.9、铜 -1.5% 至 $5.38——贵金属与基本金属同跌，是今日跌幅榜的主旋律。</li>"
  "<li><strong>涨幅榜主线一：量子/AI 硬件 + 美股芯片 CDR 反弹。</strong>Quantum eMotion +15.7%（$2.43，量比 10.8 🔥）、Xanadu +13.1%（$3.98，量比 4.4 ⚠️）领涨——量子板块 12/4 以来连跌一周后超跌反弹，QNC 上周连发 PQC 迁移服务 + eShield-Q 上架 AWS/Google Cloud 两条公告，叠加 Plurilock 并购完成。美股 AI 链 CDR 集体跟涨：SanDisk CDR +8.5%（美股 SNDK +8%，存储股 Musk 质疑内存价格见顶后的反弹）、CoreWeave +6.3%、Micron +5.8%（量比 7.4 ⚠️）、Marvell +5.8%、Oracle +5.5%（量比 7.3 ⚠️）、GE Vernova +5.5%、Arista +4.4%、Tesla +4.2%（量比 7.5 ⚠️）、Nebius +4.1%、Broadcom +3.0%；本土 AI/科技同步：Celestica +3.4%、Shopify +3.8%、BlackBerry +3.6%、Hut 8 +4.3%（比特币随风险资产回暖）。</li>"
  "<li><strong>涨幅榜主线二：铀矿 + 公用事业/电力。</strong>IsoEnergy +7.7%、Energy Fuels +5.0%、Paladin +3.0%、Denison +3.0%（TV 榜 NexGen +3.0%、Cameco +2.9%）——铀板块随 AI 电力需求叙事反弹；TransAlta +5.1%（$21.37，TSX 60 涨幅前列，未见当日公告，随电力/铀板块走强）、Brookfield Renewable BEPC/BEP.UN +2.9%、Constellation Energy CDR +3.3%、Enerflex +4.5%（天然气压缩/发电设备）。</li>"
  "<li><strong>涨幅榜主线三：事件驱动/个股。</strong>Sangoma +5.4%（$7.085，量比 34 🔥）——BRC/B. Riley 私有化（US$4.925 现金 + 0.04767 股 RILY）12/11 获法院终审及全部监管批准、1 月初交割，股价向对价靠拢，为并购套利补涨；Capitan Silver +6.2%（量比 17 🔥，白银 -1.9% 下逆势，小盘勘探低流动性）；RFA Financial +4.6%（量比 8.4 🔥，低流动性）；Groupe Dynamite +4.4%、Aritzia +3.2%、Pet Valu +3.1% 零售延续上周财报后强势；能源 Spartan Delta +4.4%（量比 6.2 ⚠️）、Suncor/Whitecap/Ovintiv/Kelt +2% 随油价反弹。</li>"
  "<li><strong>跌幅榜主线一：贵金属 + 基本金属全线回落，占跌幅榜 30 只中的 22 只。</strong>金 -0.9%/银 -1.9%/铜 -1.5%，上周四暴跌后周五反弹的矿业股再度走弱：Westgold -6.0%（澳洲金矿，ASX 同步回落）、Hemlo -5.3%、Galiano -4.6%、Mineros -4.1%、Americas Gold & Silver -4.0%、SSR Mining -3.8%、AbraSilver -3.5%、Centerra -3.5%、Highlander Silver -3.4%、Agnico -3.3%、Cadillac -3.2%、OceanaGold -3.1%、IAMGOLD -2.8%、Eldorado -2.7%；基本金属：Teck -3.9%、Ivanhoe -3.4%、Lundin -3.3%、First Quantum -3.3%、Capstone -3.2%、Faraday -3.1%、Hudbay -3.1%、Blue Moon -4.5%、Ecora Royalties -3.7%（量比 25 🔥，TSX 低流动性）。</li>"
  "<li><strong>跌幅榜主线二：个股事件。</strong>BTQ Technologies -23.4%（NEO 挂牌，量比 31 🔥）——后量子安全概念股，美股主挂牌上周连跌（12/11 -13% 跌破 50 日线），NEO 稀疏成交补跌；Bristol-Myers CDR -8.8%（量比 31 🔥）——盘前公布与 J&J 合作的新型抗凝药 milvexian 三期 LIBREXIA-STROKE 试验未达主要终点（未能降低复发性卒中），美股 BMY 早盘 -8~-10%，叠加上周 Sotyktu 狼疮二期数据参半；Boeing CDR -5.5%（量比 11.5 🔥，美股 BA 跟跌）；HydroGraph -6.6%（CSE 石墨烯高贝塔，上周四 -9.8% 后续跌）；ADF Group -4.8%（上周财报 +7.8% 后获利回吐，报价跳动大）；Magna -3.1%（汽车零部件）；Netflix CDR -3.0%。</li>"
  "<li><strong>跌幅榜主线三：分级基金放量。</strong>Financial 15 Split A -3.2%（$9.27，量比 17 🔥，15.4 万股 vs 日均 12.3 万）、Canadian Banc A -2.7%（第 34 名，量比 12 🔥）——金融股分级基金 A 类份额在银行股平盘下放量下跌，留意 12 月配息/NAV 公告；Dundee Corp -2.9%。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li><strong>口径提示：</strong>开盘仅 30 分钟，量比按 7.7% 时长占比放大，低流动性股票几笔成交即可触发 🔥；以下按绝对成交额与事件相关度排序。</li>"
  "<li>🔥 <strong>STC.TO 量比 34</strong>（+5.43%，27 万股 vs 日均 10.3 万）：Sangoma，BRC Group 私有化 12/11 获安省高院终审 + 全部监管批准，预计 2027 年 1 月初交割并从 TSX/Nasdaq 退市；对价 US$4.925 现金 + 0.04767 股 RILY，今日为并购套利资金收窄价差的放量买入，上行空间已基本锁定。</li>"
  "<li>🔥 <strong>BMY.TO 量比 31</strong>（-8.79%，2.0 万股 vs 日均 0.85 万）：Bristol-Myers CDR，milvexian（与 J&J 合作的 XIa 因子抗凝药）三期卒中二级预防试验失败，美股 BMY 早盘 -8~-10%，CDR 同步。该 CDR 日均成交极低，量比数值失真但方向为真实事件驱动。</li>"
  "<li>🔥 <strong>BTQ.NE 量比 31</strong>（-23.36%，27 万股 vs 日均 11.3 万）：BTQ Technologies，NEO 挂牌成交稀疏、前收滞后，-23% 为对美股主挂牌上周连跌（12/4 -14%、12/11 -13%）的集中补跌；后量子/比特币量子概念股自 12/3 高点已腰斩，无当日公告。</li>"
  "<li>🔥 <strong>ECOR.TO 量比 25</strong>（-3.69%，3.6 万股 vs 日均 1.9 万）：Ecora Royalties（伦敦主挂牌，基本金属权利金），TSX 挂牌流动性极低，几笔成交即触发；跟随铜/金属回落，无公告。</li>"
  "<li>🔥 <strong>CAPT.V 量比 17</strong>（+6.19%，6.9 万股 vs 日均 5.3 万）：Capitan Silver，白银 -1.9% 下逆势上涨的小盘银矿勘探股，未见当日公告，低流动性放大。</li>"
  "<li>🔥 <strong>FTN.TO 量比 17</strong>（-3.24%，15.4 万股）/ <strong>BK.TO 量比 12</strong>（-2.71%，21.7 万股）：Financial 15 Split A / Canadian Banc A，金融股分级基金 A 类份额同步放量下跌；上周四大跌后银行股今日基本持平，分级 A 类下跌更像是杠杆份额的持有人减仓/配息前调仓，关注 Quadravest 12 月配息公告与 NAV。</li>"
  "<li>🔥 <strong>BA.TO 量比 11.5</strong>（-5.49%，7.0 万股 vs 日均 7.9 万）：Boeing CDR，跟随美股 BA 早盘下跌，未见单一公告。</li>"
  "<li>🔥 <strong>QNC.V 量比 10.8</strong>（+15.71%，50 万股 vs 日均 60 万）：Quantum eMotion，量子/PQC 板块一周回调后反弹，上周 PQC 迁移服务 + eShield-Q 上架 AWS/Google Cloud 两条公告，Plurilock 并购完成后首个商业化动作；绝对成交为榜单前列，为今日最具含金量的放量上涨。</li>"
  "<li>🔥 <strong>RFA.TO 量比 8.4</strong>（+4.62%，2.0 万股）：RFA Financial，低流动性金融股，无公告，不宜解读。</li>"
  "<li>⚠️ <strong>DRX.TO 量比 7.8</strong>（-4.77%，3.4 万股）：ADF Group，上周四财报日 +7.8% 后获利回吐，TV 同时显示 +0.3%，早盘报价跳动大，待收盘确认。</li>"
  "<li>⚠️ <strong>MU.TO 7.4 / ORAC.TO 7.3 / TSLA.TO 7.5 / SNDK.TO 7.1 / NBIS.TO 7.0 / AVGO.TO 6.2</strong>：美股 AI/芯片 CDR 集体放量上涨（+3~8.5%），加拿大投资者借 CDR 追美股科技反弹，Micron 124 万股、AMD 63 万股、Broadcom 61 万股为 CDR 成交最大。</li>"
  "<li>⚠️ <strong>SDE.TO 量比 6.2</strong>（+4.37%，43.7 万股）：Spartan Delta，油价 +1.3% 下能源股放量领涨，无公告。</li>"
  "<li>⚠️ <strong>XNDU.TO 量比 4.4</strong>（+13.07%，36 万股）：Xanadu 随量子板块反弹，与 QNC 同步。</li>"
  "<li>⚠️ <strong>HG.CN 量比 1.0（全日口径 0.07）/ WGX.TO 3.2 / HMMC.TO 0.6</strong>：跌幅榜前列的 HydroGraph、Westgold、Hemlo 中仅 Westgold 略有放量（-6.0%，ASX 金矿同步），其余为缩量下跌。</li>"
  "</ul>"),
 "digest": "量子/AI 芯片 CDR 反弹领涨（Quantum eMotion +15.7% 🔥、Xanadu +13%、SanDisk CDR +8.5%、Micron/Oracle/Tesla CDR 放量）+ 铀矿/电力（IsoEnergy +7.7%、TransAlta +5.1%）；Sangoma 并购套利量比 34 🔥。贵金属+基本金属占跌幅榜 22 席（Westgold -6%、Teck -3.9%、Agnico -3.3%），BTQ -23%（NEO 补跌）、Bristol-Myers CDR -8.8%（milvexian 试验失败）、金融分级基金 FTN/BK 放量齐跌。",
}
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L))
for r in G + L: print(r)
