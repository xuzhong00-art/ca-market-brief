# -*- coding: utf-8 -*-
"""Build data/2026-12-04.json from data/_merged.json. Catch-up run after close (18:05 PT), FRAC=1.0 (full-day)."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-04.json"
FRAC = 1.0

def fmtcap(c, cdr=False):
    if not c: return "?"
    s = f"{c/1e9:.1f}B" if c >= 1e9 else f"{c/1e6:.0f}M"
    return s + ("*" if cdr else "")

SEC = dict(META["SEC"]); NAME = dict(META["NAME"])
# harvest from recent briefs
for f in sorted(glob.glob("data/2026-1[12]-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for r in d["gainers"] + d["losers"]:
        SEC.setdefault(r[1], r[6]); NAME.setdefault(r[1], r[2])
SEC.update({
 "DHT-UN.TO": "药品权利金信托", "DTOL.TO": "教育软件", "MTL.TO": "货运物流", "FTNT.TO": "网络安全 CDR", "SNOW.TO": "数据云 CDR",
 "MSTR.TO": "比特币财库 CDR", "COIN.TO": "加密交易所 CDR", "MACK.V": "金银勘探",
})
NAME.update({
 "DHT-UN.TO": "DRI Healthcare Trust", "DTOL.TO": "D2L", "MTL.TO": "Mullen Group", "MACK.V": "Mackay Gold & Silver",
 "F.TO": "Ford CDR", "ANTH.TO": "Anthropic CDR", "CBRS.TO": "Cerebras CDR", "CRWV.TO": "CoreWeave CDR", "NBIS.TO": "Nebius CDR",
 "ORAC.TO": "Oracle CDR", "COHR.TO": "Coherent CDR", "AMD.TO": "AMD CDR", "NVDA.TO": "NVIDIA CDR", "AVGO.TO": "Broadcom CDR",
 "INTC.TO": "Intel CDR", "VRT.TO": "Vertiv CDR", "LRCX.TO": "Lam Research CDR", "GEV.TO": "GE Vernova CDR", "AMAT.TO": "Applied Materials CDR",
 "RKLB.TO": "Rocket Lab CDR", "MRV.TO": "Marvell CDR", "CEGS.TO": "Constellation Energy CDR", "KLAC.TO": "KLA CDR", "DELL.TO": "Dell CDR",
 "HOOD.TO": "Robinhood CDR", "HPS-A.TO": "Hammond Power", "RCI-B.TO": "Rogers Communications", "T.TO": "TELUS", "EFN.TO": "Element Fleet",
 "GMIN.TO": "G Mining Ventures", "PDI.TO": "PDI Gold", "GORO.V": "Goldgroup Mining", "UCU.V": "Ucore Rare Metals", "SOIL.TO": "Saturn Oil & Gas",
 "ANRG.TO": "Anaergia", "KITS.TO": "Kits Eyecare", "AUXX.V": "Gold X2 Mining", "MTA.V": "Metalla Royalty", "HSTR.TO": "Heliostar Metals",
 "MAI.TO": "Mining Americas", "BHC.TO": "Bausch Health", "GAU.TO": "Galiano Gold", "ITR.V": "Integra Resources", "CADY.TO": "Cadillac Mines",
 "WGX.TO": "Westgold Resources", "FDR.V": "Founders Metals", "MAU.TO": "Montage Gold", "DRM.TO": "Dream Unlimited", "FAR.TO": "Foraco International",
 "EDV.TO": "Endeavour Mining", "TXR.TO": "Torex Resources", "QNC.V": "Quantum eMotion", "BTQ.NE": "BTQ Technologies", "CLS.TO": "Celestica",
 "XNDU.TO": "Xanadu Quantum", "ABXX.TO": "Abaxx Technologies", "LAR.TO": "Lithium Argentina", "HUT.TO": "Hut 8", "EFR.TO": "Energy Fuels",
 "ELVA.TO": "Electrovaya", "IE.TO": "Ivanhoe Electric", "FDY.TO": "Faraday Copper", "FTT.TO": "Finning International",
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

# ZNVD.NE: unsponsored NVIDIA CDR duplicate of NVDA.TO.
DROP = {"ZNVD.NE"}
g = [v for v in M["g"] if v["sym"] not in DROP][:30]
l = [v for v in M["l"] if v["sym"] not in DROP][:30]
G = [row(i, v) for i, v in enumerate(g, 1)]
L = [row(i, v) for i, v in enumerate(l, 1)]
for r in G + L:
    if r[6] == "?": print("NO SECTOR", r)

D = {
 "date": "2026-12-04", "weekday": "周五",
 "snapshot": "2026-12-04 16:00 ET 收盘（补跑：早盘未执行，取全日收盘数据）",
 "market_state": "CLOSED",
 "note": "本期为补跑：电脑早上未在线，18:05 PT 补抓，榜单为 12/04 全日收盘口径（非早盘 10:00 快照），量比按全天 1.0 计。S&P/TSX 综合指数收跌 0.04% 至 35,458.83，终结七连涨，但本周累涨 1.8%；电信、医疗领涨，科技板块 -2.8% 拖累。",
 "vr_note": "量比 = 当日成交量 ÷ 3个月日均量（收盘数据，开盘时长占比 1.0）。全天口径下 ≥2 已偏活跃，⚠️≥3，🔥≥8。CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值（CDR 为加元对冲存托凭证，按加股计入榜单）。",
  "Yahoo 筛选器剔除 2 行僵尸数据：NG.TO（NovaGold，时间戳 12/03）、BNT.TO（Brookfield Wealth Solutions，时间戳 12/02），均非当日成交。另剔除 ZNVD.NE（NVIDIA 无保荐 CDR，与 NVDA.TO 重复）。",
  "TradingView 交叉验证：Yahoo 与 TV 收盘涨跌幅逐只一致（差异 <0.3pt）。跌幅榜 15 席为美股 CDR，Yahoo 筛选器只抓到 .NE 挂牌（ORAC/AVGO/INTC/SMCI/MU/NKE），已按规则 6 用 TV type=dr 查询补全并切换到 .TO 主挂牌取价/量。",
  "量比口径：全天收盘数据，无开盘时段放大效应，故 ≥3 即真实放量。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 收 35,458.83（-0.04%），七连涨终结，周线 +1.8%、两周累涨 6.8% 为 2022 年 7 月以来最大。加元 70.32 美分（+0.26）。宏观：加拿大 11 月新增就业 2.4 万、失业率降至 6.4%，Ivey PMI 55.8；市场定价下周 BoC 降息 25bp 概率 92%。美股重挫：纳指 -2.37%、标普 -1.47%、道指 -0.77%——WSJ 报道 OpenAI 11 月年化收入 $500 亿、落后内部目标 20%，叠加 Nvidia 延迟提交 10-Q 及黄仁勋参议院听证表现不佳，AI 链全线被抛。美国 11 月非农意外 -6,000（预期 +9 万）。</li>"
  "<li><strong>跌幅榜主线：AI 算力链崩塌经 CDR 传导（30 席中 15 席 CDR + CLS/HUT/HPS 本土算力股）。</strong>Cerebras CDR -17.2%（周二 Nvidia 合作消息 +26% 后全部回吐）、CoreWeave CDR -12.1%、Nebius CDR -11.6%（纳指 100 跌幅第一）、Celestica -11.2%（$291.99，创 52 周新低、无公司消息，纯板块拖累）、Oracle CDR -9.5%（美股跌破三年新低，OpenAI 收入停滞直接冲击其云合同预期，债券收益率创发行以来新高）、Coherent CDR -9.2%、AMD CDR -7.9%、NVIDIA CDR -7.7%（美股 -7.8% 至 $138.81，抹去黄仁勋回归以来大部分涨幅）、Broadcom CDR -7.5%、Intel CDR -7.3%、Vertiv/Lam/GE Vernova/Applied Materials/Marvell/KLA/Dell CDR -5.6%~-6.9%。本土：Hut 8 -8.2%、Hammond Power -7.8%（电力设备随 AI 电力交易回落）、Constellation Energy CDR -5.8%。</li>"
  "<li><strong>跌幅榜主线二：量子/加密双杀。</strong>量子概念五日暴涨后集体获利了结：Quantum eMotion -19.4%（四日 +120% 后回吐，无公司消息）、BTQ -15.3%、Xanadu -11.0%（纳斯达克 XNDU -11%）；美股 IONQ/RGTI/QBTS 同步下跌。加密：比特币跌破 $49,000（2024 年 2 月以来首次，全市值跌破 $2 万亿），Strategy CDR -9.2%（美股收 $64.40，周跌近 20%，未实现亏损 $230 亿）、Coinbase CDR -6.2%、Robinhood CDR -5.5%。</li>"
  "<li><strong>跌幅榜主线三：Mullen Group 指引失望 -14.4%（$27.32）</strong>——周四盘后发布 2027 经营计划：营收 $24.85 亿、调整后 OIBDA $4.0 亿，分别低于共识 $26.36 亿/$4.45 亿，尽管同时宣布股息上调 14.3%（$0.84→$0.96）仍遭重挫，Raymond James 目标价 $31→$30。同业 TFI International -5.0%、Finning -5.4%（重型设备经销，随工业/AI 资本开支预期降温）。铀矿随核电/AI 电力交易回落：Energy Fuels -7.2%、Paladin -4.8%、NexGen -3.8%、Denison -3.7%（Cameco 美股 -3%）。锂/铜：Lithium Argentina -8.9%、Faraday Copper -5.5%、Ivanhoe Electric -5.6%。</li>"
  "<li><strong>涨幅榜主线一：黄金/贵金属全面补涨（30 席中 17 席为金银矿/勘探）。</strong>金价 $3,820（+1.3%）创近期新高，美债收益率回落 + 非农转负推升避险：Goldgroup +9.2%（$4.40，12/4 盘后公告延长两份付费 IR 营销合约，US$20.5 万，本周已连涨 3 日）、PDI Gold +8.0%、G Mining +4.7%、Metalla +4.7%、Heliostar +4.5%、Mining Americas +4.3%、Galiano +4.0%、Mackay +3.9%、Integra +3.6%、Cadillac +3.4%、Westgold +3.4%、Founders +3.3%、Montage +3.3%、Endeavour +3.1%、Torex +3.1%。TSX 黄金分类指数 +1.9%。</li>"
  "<li><strong>涨幅榜主线二：网络安全延续 + 防御性轮动。</strong>Fortinet CDR +8.5%（$22.75，量比 3.4 ⚠️）：Scotiabank 升级至 Outperform、目标价 $140→$240，理由为后量子加密迁移需求；美股 FTNT +8.3% 至 $178.25，两日累涨 20%。Snowflake CDR +3.5%、Anthropic CDR +3.9%（逆势——OpenAI 收入停滞报道被解读为利好竞争对手）。电信防御：TELUS +3.9%、Rogers +3.4%（TSX 电信分类 +2.1%，与医疗并列领涨）；医疗：Bausch Health +4.0%、Chartwell +2.9%、DRI Healthcare +3.5%。地产/REIT：Dream Unlimited +3.2%、Boardwalk +2.8%。</li>"
  "<li><strong>涨幅榜其他：</strong>Ucore Rare Metals +13.5%（$2.19，榜首；稀土加工，11/17 获路易斯安那 SMC 全规模空气许可、12/2 参加 B. Riley 会议，无 12/4 新公告，连续两日放量）；Saturn Oil & Gas +7.7%（油价 -1.5% 下逆势，无当日公告）；Anaergia +6.2%（量比 6.1 ⚠️，12/1 公告与 Biorig 签约在意大利建 4 座生物甲烷厂、C$4,800 万收入，本周第三日放量）；Kits Eyecare +6.0%；Element Fleet +3.8%；Ford CDR +5.6%。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li>🔥 <strong>DHT-UN.TO 量比 9.4</strong>（+3.5%，36.0 万股 vs 日均 3.8 万）：DRI Healthcare Trust（药品权利金信托），$20.26 创 52 周新高。未见当日公告；12/31 为 $0.11 季度分派除息日，11/4 Q3 调整后 EBITDA 超指引上限、11 月完成 $3.16 亿 Juvmo 权利金收购。日均量仅 3.8 万的小盘品种单日 36 万股为机构建仓级别，值得盯后续是否有指数纳入/大宗消息。</li>"
  "<li>⚠️ <strong>ANRG.TO 量比 6.1</strong>（+6.2%，80.1 万股 vs 日均 13.2 万）：Anaergia 本周三度放量——12/1 意大利 Biorig 4 座生物甲烷厂合约（C$4,800 万）后持续被追捧，12/3 盘中曾因消息短暂停牌。小盘（$3.6 亿）清洁能源工程股，连续放量属题材资金而非单日事件。</li>"
  "<li>⚠️ <strong>FTNT.TO 量比 3.4</strong>（+8.5%，7.7 万股 vs 日均 2.3 万）：Fortinet CDR，Scotiabank 升级 + 目标价翻倍至 $240，后量子加密主题第二日，母股两日 +20%。</li>"
  "<li>⚠️ <strong>QNC.V 量比 3.2</strong>（-19.4%，173 万股 vs 日均 54 万）：Quantum eMotion 四日 +120% 后获利盘涌出，无公司利空；昨日 10.6 百万股（10 倍均量）的高位换手今日兑现为下跌。</li>"
  "<li>⚠️ <strong>MSTR.TO 量比 3.2</strong>（-9.2%，209 万股 vs 日均 65 万）：Strategy CDR，比特币跌破 $49K、MSTR 美股创三年新低 $64.40，CDR 连续第二日放量抛售（昨 4.9）。</li>"
  "<li>⚠️ <strong>SNOW.TO 量比 3.1</strong>（+3.5%，3.1 万股 vs 日均 1.0 万）：Snowflake CDR 新挂牌基数小，逆 AI 板块上涨（Salesforce 拖累消化完毕后反弹），参考性打折。</li>"
  "<li>接近阈值（2.3–2.7）：<strong>MACK.V</strong> 2.7（+3.9%，金银勘探随金价）、<strong>BEI-UN.TO</strong> 2.7（+2.8%，Boardwalk REIT 无消息）、<strong>BTQ.NE</strong> 2.6（-15.3%，量子概念回吐）、<strong>NVDA.TO</strong> 2.5（-7.7%，667 万股——加拿大 CDR 市场单日最大成交额品种）、<strong>MTL.TO</strong> 2.3（-14.4%，Mullen 指引失望，78 万股 vs 日均 34 万）。</li>"
  "<li>全天口径说明：今日 60 只中量比 ≥3 仅 6 只，放量集中在 DRI Healthcare（无消息、需关注）、Anaergia（合约题材延续）、Fortinet（升级）、量子/加密回吐（QNC/MSTR）。AI 链 CDR 普跌但量比大多 0.5–1.3，属跟随母股的被动下跌而非恐慌抛售。</li>"
  "</ul>"),
 "digest": "AI 链崩塌：Cerebras/CoreWeave/Nebius CDR -12~17%、Celestica -11% 创新低、NVDA/AMD CDR -8%；量子/加密双杀（QNC -19%、MSTR -9%）、Mullen 指引失望 -14%；金价 $3,820 推黄金股全面补涨，Fortinet CDR +8.5% 获 Scotiabank 升级。",
}
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L))
for r in G + L: print(r)
