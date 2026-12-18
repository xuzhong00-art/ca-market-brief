# -*- coding: utf-8 -*-
"""Build data/2026-12-17.json from data/_merged.json. Post-close make-up run (~21:10 ET), FRAC=1.0.
Preserves holdings/indices/sectors already merged by market_status.py."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-17.json"
FRAC = 1.0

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
 "DLCG.TO": "Dominion Lending Centres", "AUXX.V": "Gold X2 Mining", "HOOD.TO": "Robinhood CDR", "NVDA.TO": "NVIDIA CDR",
 "AMD.TO": "AMD CDR", "USA.TO": "Americas Gold & Silver", "CBRS.TO": "Cerebras CDR", "MRV.TO": "Marvell CDR",
 "COHR.TO": "Coherent CDR", "LUME.TO": "Lumentum CDR", "ZNVD.NE": "NVIDIA（Purpose 非保荐 CDR）", "EPRX.TO": "Eupraxia Pharma",
 "BE.TO": "Bloom Energy CDR", "SMCI.TO": "Super Micro CDR", "ASTL.TO": "Algoma Steel", "IE.TO": "Ivanhoe Electric",
 "CRWV.TO": "CoreWeave CDR", "INTC.TO": "Intel CDR", "WDC.TO": "Western Digital CDR", "LMCU.TO": "Lumina Metals",
 "MSTR.TO": "Strategy CDR", "NBIS.TO": "Nebius CDR", "MKO.V": "Mako Mining", "CDR.TO": "Condor Energies",
 "DELL.TO": "Dell CDR", "FSZ.TO": "Fiera Capital", "AVGO.TO": "Broadcom CDR", "PDI.TO": "PDI Gold", "WSTR.V": "WELLSTAR Tech",
 "LRCX.TO": "Lam Research CDR", "ANET.TO": "Arista CDR", "EFR.TO": "Energy Fuels", "KLAC.TO": "KLA CDR",
 "OGN.V": "Orogen Royalties", "CTC-A.TO": "Canadian Tire A", "GTE.TO": "Gran Tierra Energy", "CMGS.TO": "Chipotle CDR",
 "TVK.TO": "TerraVest", "GRZ.V": "Gold Reserve", "TOY.TO": "Spin Master", "CGX.TO": "Cineplex", "CCL-B.TO": "CCL Industries B",
 "SBI.TO": "Serabi Gold", "SHOP.TO": "Shopify", "WCN.TO": "Waste Connections", "HMM-A.TO": "Hammond Manufacturing A",
 "SAP.TO": "Saputo", "PET.TO": "Pet Valu", "FAR.TO": "Foraco Intl", "ALA.TO": "AltaGas", "GFL.TO": "GFL Environmental",
 "WN.TO": "George Weston", "EMP-A.TO": "Empire A", "BHC.TO": "Bausch Health", "L.TO": "Loblaw", "PRV-UN.TO": "PRO REIT",
 "NPI.TO": "Northland Power", "H.TO": "Hydro One", "DOL.TO": "Dollarama", "WSP.TO": "WSP Global", "LSPD.TO": "Lightspeed",
 "STN.TO": "Stantec", "MRU.TO": "Metro",
})
SEC.update({
 "DLCG.TO": "按揭经纪", "AUXX.V": "黄金开发", "HOOD.TO": "券商/加密 CDR", "USA.TO": "白银/铅锌", "COHR.TO": "光通信/激光 CDR",
 "LUME.TO": "光通信 CDR", "ZNVD.NE": "半导体·CDR", "EPRX.TO": "生物科技", "BE.TO": "燃料电池 CDR", "LMCU.TO": "铜矿勘探",
 "CDR.TO": "油气(中亚)", "FSZ.TO": "资产管理", "PDI.TO": "黄金", "WSTR.V": "软件", "OGN.V": "贵金属权利金", "CTC-A.TO": "综合零售",
 "GTE.TO": "油气", "CMGS.TO": "餐饮 CDR", "TVK.TO": "工业机械", "GRZ.V": "黄金/仲裁资产", "TOY.TO": "玩具/娱乐", "CGX.TO": "影院",
 "CCL-B.TO": "包装/标签", "SBI.TO": "黄金", "HMM-A.TO": "电气元件", "PET.TO": "宠物零售", "FAR.TO": "矿业钻探服务",
 "ALA.TO": "天然气公用/中游", "GFL.TO": "环保服务", "WN.TO": "食品零售控股", "EMP-A.TO": "食品零售", "L.TO": "食品零售",
 "PRV-UN.TO": "工业/商业 REIT", "NPI.TO": "可再生电力", "H.TO": "输配电", "DOL.TO": "折扣零售", "WSP.TO": "工程咨询",
 "LSPD.TO": "零售 POS 软件", "STN.TO": "工程咨询", "MRU.TO": "食品零售",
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
 "date": "2026-12-17", "weekday": "周四",
 "snapshot": "2026-12-17 16:00 ET 收盘（补跑）",
 "market_state": "CLOSED",
 "vr_note": "量比 = 当日成交量 ÷ 3 个月日均量（本期为收盘后补跑，全日口径，时长占比 100%）。⚠️≥3，🔥≥8。CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值的加元换算（CDR 为加元对冲存托凭证，按加股计入榜单）；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。ZNVD.NE 为 Purpose 发行的非保荐 NVIDIA CDR（Cboe 挂牌），与 CIBC 的 NVDA.TO 同一标的，按规则分别保留。",
  "Yahoo 筛选器 160 行中仅 PVF-UN.V（Partners Value Split 优先份额，0.00%、时间戳 12/16）为停牌僵尸数据，已剔除；其余均为 12/17 当日收盘时间戳。CDR 补查（TV type=dr）新增 NVIDIA、AMD、Robinhood、Cerebras、Marvell、Coherent、Lumentum、Bloom Energy、Super Micro、CoreWeave、Intel、Western Digital、Strategy、Nebius、Dell、Broadcom、Lam Research、Arista、KLA、Chipotle 等 .TO 挂牌进入候选池。",
  "TradingView 交叉验证：60 只方向与幅度逐只一致（收盘数据，无延迟差异）。Fiera Capital（FSZ.TO）TV 类型为 stock 但未入 TV 榜单（市值 $198M 略低于 TV 口径 $200M 阈值），TV 单票查询确认 +8.02%、83 万股，保留。",
  "今日为全日收盘数据，涨幅榜门槛 +7.3%、跌幅榜门槛 -0.93%——市场普涨（TSX 近九成成分股上涨），跌幅榜整体幅度很小，多为防御板块资金轮出而非个股利空。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 收盘 +0.84% 至 34,530（+289 点），从三周低点连续第二日反弹，5 日 -0.9%、1 月 -0.1%，距 52 周高点回撤 6.9%；创业板 +2.46%。美股大涨——纳指 +4.14%、标普 +3.19%（年内第二大单日涨幅）、道指 +2.21%（+1,057 点），商务部长 Lutnick 参院听证称 Nvidia 芯片「不太可能直接流向中国」+ Anthropic 拟融资 $170 亿采购 Nvidia 芯片，NVDA +12%、费城半导体指数 +8.6%。商品：WTI +2.8% 至 $80.56，黄金 +2.1% 至 $3,715，白银 +4.8% 至 $43.39，USD/CAD 1.4419（加元 +0.4%）。板块 ETF：基本金属 XBM +3.8% 领涨，材料 XMA +1.9%、能源 XEG +1.6%、黄金股 XGD +1.6%、科技 XIT +1.2%、金融 XFN +0.8%；仅公用事业 XUT -0.15%、必需消费 XST -0.3% 收跌。TSX 12 个子板块仅两个下跌，能源 +1.9%、材料 +1.8%、黄金 +1.6% 领涨。</li>"
  "<li><strong>涨幅榜主线一：AI 半导体 CDR 全线暴涨（榜单 30 只中 18 只为 CDR）。</strong>NVIDIA CDR +11.6%（$30.45，1,044 万股，量比 3.2 ⚠️）——Lutnick 证词缓解出口管制/走私调查压力 + Anthropic $170 亿采购传闻，美股 NVDA +11.9% 为年内第二佳单日；AMD +11.5%（387 万股）、Marvell +10.9%、Cerebras +10.9%、Coherent +10.8%、Lumentum +10.7%、Bloom Energy +10.3%、Super Micro +10.1%、CoreWeave +9.5%、Intel +9.4%、Western Digital +9.4%、Nebius +8.7%、Dell +8.1%、Broadcom +8.0%（266 万股，量比 2.0）、Lam Research +7.8%、Arista +7.7%、KLA +7.5%；Purpose 非保荐 NVIDIA CDR（ZNVD.NE）+10.7% 量比 5.9 ⚠️ 为散户追涨放量。Robinhood CDR +12.2%（加密/券商随风险偏好回升）、Strategy CDR +9.0%（比特币反弹）。</li>"
  "<li><strong>涨幅榜主线二：本土事件股。</strong>Dominion Lending Centres +16.8%（$9.96，3.2 万股）领涨本土股——无当日公告，12/16 刚从 $9.00 跌至 $8.53（-5.2%），今日全额收复并创近月新高，薄量个股（日均 2.9 万股）大幅波动，疑与加拿大 11 月通胀数据后降息预期升温、按揭经纪受益有关；Gold X2 Mining +12.8%（$5.46，18.6 万股）——与 Wheaton 签 US$5,000 万 1.25% NSR 权利金融资（Moss 金矿，1 月交割后现金约 C$1.23 亿，另有 US$5 亿流融资买回条款），SAF 的 Paes-Braga 入董事会；Eupraxia +10.5%（$4.00，24 万股）——12/7 EoE Phase 2b 数据后腰斩至 $3.6 区间的超跌反弹，无新公告；Fiera Capital +8.0%（83 万股，量比 1.6）无公告。</li>"
  "<li><strong>涨幅榜主线三：资源股随金属反弹。</strong>白银 +4.8%：Americas Gold & Silver +11.4%（$2.94，245 万股）；铜/基本金属 XBM +3.8%：Ivanhoe Electric +9.5%（量比 1.9）、Lumina Metals +9.0%；黄金 +2.1%：Mako Mining +8.4%、PDI Gold +7.9%；铀：Energy Fuels +7.5%（165 万股）、IsoEnergy +7.5%（第 34 名）；钢铁：Algoma Steel +9.9%（83 万股，加美钢铁关税谈判预期 + 商品普涨）；油气：Condor Energies +8.3%（WTI +2.8%）。Xanadu +7.4%（量子，第 35 名，连续第三日上涨）。</li>"
  "<li><strong>跌幅榜主线一：防御板块资金轮出。</strong>普涨日里跌幅榜几乎全是防御/必需消费/公用事业：食品零售四连跌——George Weston -1.1%、Empire -1.1%、Loblaw -1.1%、Metro -0.9%、Saputo -1.4%（持仓）、Dollarama -1.1%、Pet Valu -1.3%、Canadian Tire -2.8%（$206.61，跌幅榜第二，零售龙头获利回吐）；公用事业：AltaGas -1.3%、Northland Power -1.1%、Hydro One -1.1%、Emera -0.8%；环保/工程：Waste Connections -1.4%、GFL -1.2%、WSP -1.0%、Stantec -0.9%。幅度均在 1-3% 之间，属风险偏好回升下的轮动，无个股利空。</li>"
  "<li><strong>跌幅榜主线二：个股事件。</strong>Gran Tierra -2.8%（$13.75，37 万股 vs 日均 9.4 万，量比 4.0 ⚠️）——12/16 完成 US$13.3 亿哥伦比亚/厄瓜多尔资产出售给 Maurel & Prom，变身无债务、现金 US$2.6 亿的加拿大+阿塞拜疆小型油气公司，但 2027 指引产量 1.1-1.2 万桶/日、调整后 EBITDA 仅 US$700-1,700 万、自由现金流 -US$4,700-5,700 万，市场对「卖掉现金牛剩下勘探故事」用脚投票，同日 CFO 换人、高管减薪 15%；Orogen Royalties -3.0%（$3.87，2.7 万股）薄量回调居跌幅榜首；Gold Reserve -2.2%（委内瑞拉 Citgo 仲裁资产股，波动大）；TerraVest -2.5%（$132，高位震荡）；Chipotle CDR -2.6%（美股 CMG 逆势走弱）；Spin Master -1.8%、Cineplex -1.8%、CCL -1.5%、Shopify -1.5%（$240，科技普涨中逆势，获利了结）、Bausch Health -1.1%、Lightspeed -1.0%（116 万股，量比 2.0）。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li><strong>口径提示：</strong>本期为收盘后补跑，量比为全日成交量 ÷ 3 个月日均量，口径准确。今日异常量比极少——普涨日成交分散，未出现 🔥 级（≥8）个股。</li>"
  "<li>⚠️ <strong>ZNVD.NE 量比 5.9</strong>（+10.70%，5.6 万股 vs 日均 0.95 万）：Purpose 发行的非保荐 NVIDIA CDR（Cboe 挂牌），流动性远低于 CIBC 版 NVDA.TO，Nvidia 单日 +12% 下散户涌入放量；与 NVDA.TO 同一标的，无独立信息。</li>"
  "<li>⚠️ <strong>GTE.TO 量比 4.0</strong>（-2.83%，37 万股 vs 日均 9.4 万）：Gran Tierra，US$13.3 亿资产出售交割完成 + 2027 指引（EBITDA US$7-17M、自由现金流为负）落地，原持有人「交割即卖出」；公司剩 3,700 万股流通，每股现金约 US$7（≈C$10）、股价 $13.75 隐含阿塞拜疆勘探+Clearwater 资产仅 ~C$3.7/股，后续看 Q2-Q3 两口阿塞拜疆探井。</li>"
  "<li>⚠️ <strong>NVDA.TO 量比 3.2</strong>（+11.58%，1,044 万股 vs 日均 330 万）：NVIDIA CDR，今日成交额最大的 CDR（约 C$3.2 亿），Lutnick 听证 + Anthropic $170 亿采购传闻驱动，美股 NVDA 自 10/6 高点仍跌 40%+，为超跌反弹而非趋势反转，后续看 Micron 盘后财报（已公布）及出口管制立法进展。</li>"
  "<li><strong>CF.TO 量比 3.1</strong>（-0.68%，85 万股 vs 日均 28 万，第 35 名未入榜）：Canaccord Genuity，11 月已公告 Daviau 牵头管理层私有化（C$15.27/股 + 英国财富业务出售），今日 $14.54 放量微跌为并购套利盘调仓，价差约 5%，无新消息。</li>"
  "<li><strong>AVGO.TO 量比 2.0 / GRZ.V 2.1 / DNG.TO 2.1 / LSPD.TO 2.0</strong>：未达 ⚠️ 阈值，Broadcom CDR 266 万股为 AI 链放量跟涨；Gold Reserve、Dynacor、Lightspeed 小幅放量下跌，无公告。</li>"
  "</ul>"),
 "digest": "TSX +0.84% 连续第二日反弹（能源/材料/黄金领涨），美股纳指 +4.1% 大涨带动 AI 半导体 CDR 集体暴涨——NVIDIA CDR +11.6%（量比 3.2 ⚠️）、AMD +11.5%、Marvell/Cerebras/Coherent +10.9%，涨幅榜 30 只中 18 只为 CDR；本土：Dominion Lending +16.8%、Gold X2 +12.8%（Wheaton US$5,000 万权利金融资）、Americas Gold & Silver +11.4%（白银 +4.8%）。跌幅榜以防御板块轮出为主（Canadian Tire -2.8%、食品零售/公用事业 -1% 上下），事件股 Gran Tierra -2.8%（量比 4.0 ⚠️，US$13.3 亿资产出售交割 + 弱 2027 指引）。持仓账户 +2% 左右反弹（MRK/DFN/SBC/LUN 均涨）。",
}
for k in ("holdings", "indices", "sectors"):
    if k in prev: D[k] = prev[k]
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L), "keys", list(D.keys()))
