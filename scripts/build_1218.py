# -*- coding: utf-8 -*-
"""Build data/2026-12-18.json from data/_merged.json. Post-close make-up run (~17:45 PT), FRAC=1.0.
Preserves holdings/indices/sectors already merged by market_status.py (if present)."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-18.json"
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
 "FSZ.TO": "Fiera Capital", "CAPT.V": "Capitan Silver", "DGX.NE": "Digi Power X", "ANTR.NE": "Anthropic（Purpose 非保荐 CDR）",
 "ANTH.TO": "Anthropic CDR", "SALT.V": "Atlas Salt", "XNDU.TO": "Xanadu Quantum", "SCZ.TO": "Santacruz Silver",
 "APPS.TO": "AppLovin CDR", "ELVA.TO": "Electrovaya", "GRID.TO": "Tantalus Systems", "ZDC.V": "Zedcor", "BB.TO": "BlackBerry",
 "HIVE.TO": "HIVE Digital", "CDR.TO": "Condor Energies", "CRWV.TO": "CoreWeave CDR", "TSAT.TO": "Telesat", "RDDT.TO": "Reddit CDR",
 "LCFS.TO": "Tidewater Renewables", "FTG.TO": "Firan Technology", "HUT.TO": "Hut 8", "TWM.TO": "Tidewater Midstream",
 "PNG.V": "Kraken Robotics", "CRWD.TO": "CrowdStrike CDR", "CHR.TO": "Chorus Aviation", "FTNT.TO": "Fortinet CDR",
 "EFR.TO": "Energy Fuels", "RKLB.TO": "Rocket Lab CDR", "KEEL.TO": "Keel Infrastructure", "PLTR.TO": "Palantir CDR",
 "VRNO.NE": "Verano Holdings", "CURA.TO": "Curaleaf", "GTII.CN": "Green Thumb Industries", "VREO.CN": "Vireo Growth",
 "ENGH.TO": "Enghouse Systems", "GSKR.V": "Goldsky Resources", "NKE.TO": "Nike CDR", "SLG.V": "San Lorenzo Gold", "MU.TO": "Micron CDR",
 "CVO.TO": "Coveo Solutions", "SICO.V": "Silverco Mining", "NCX.V": "NorthIsle Copper & Gold", "U-UN.TO": "Sprott 实物铀信托",
 "SNDK.TO": "SanDisk CDR", "QNC.V": "Quantum eMotion", "LNF.TO": "Leon's Furniture", "WDC.TO": "Western Digital CDR",
 "TALA.TO": "Talamore Mining", "PRU.TO": "Perseus Mining", "NVON.NE": "Novo Nordisk（Purpose 非保荐 CDR）", "CGG.TO": "China Gold Intl",
 "ACB.TO": "Aurora Cannabis", "PDI.TO": "PDI Gold", "ARA.TO": "Aclara Resources", "AUXX.V": "Gold X2 Mining", "PPTA.TO": "Perpetua Resources",
 "CADY.TO": "Cadillac Mines", "FISH.V": "Sailfish Royalty", "TXR.TO": "Torex Resources", "DLCG.TO": "Dominion Lending Centres",
})
SEC.update({
 "FSZ.TO": "资产管理", "CAPT.V": "白银勘探", "DGX.NE": "AI 数据中心/电力", "ANTR.NE": "AI 模型·CDR", "ANTH.TO": "AI 模型 CDR",
 "SALT.V": "盐矿开发", "XNDU.TO": "量子计算", "SCZ.TO": "白银", "APPS.TO": "广告科技 CDR", "ELVA.TO": "锂电池", "GRID.TO": "智能电网设备",
 "ZDC.V": "安防租赁", "BB.TO": "车载软件/网安", "HIVE.TO": "比特币矿机/AI", "CDR.TO": "油气(中亚)", "CRWV.TO": "AI 云 CDR", "TSAT.TO": "卫星通信",
 "RDDT.TO": "社交媒体 CDR", "LCFS.TO": "可再生柴油", "FTG.TO": "航空电子", "HUT.TO": "比特币矿机/AI", "TWM.TO": "油气中游", "PNG.V": "海洋机器人/国防",
 "CRWD.TO": "网络安全 CDR", "CHR.TO": "航空租赁", "FTNT.TO": "网络安全 CDR", "EFR.TO": "铀/稀土", "RKLB.TO": "航天 CDR", "KEEL.TO": "数据中心",
 "PLTR.TO": "数据软件 CDR", "VRNO.NE": "美国大麻 MSO", "CURA.TO": "美国大麻 MSO", "GTII.CN": "美国大麻 MSO", "VREO.CN": "美国大麻 MSO",
 "ENGH.TO": "企业软件", "GSKR.V": "黄金勘探", "NKE.TO": "运动服饰 CDR", "SLG.V": "黄金勘探", "MU.TO": "存储芯片 CDR", "CVO.TO": "AI 搜索软件",
 "SICO.V": "白银勘探", "NCX.V": "铜金开发", "U-UN.TO": "实物铀信托", "SNDK.TO": "存储芯片 CDR", "QNC.V": "量子加密", "LNF.TO": "家具零售",
 "WDC.TO": "存储芯片 CDR", "TALA.TO": "铜矿勘探", "PRU.TO": "黄金", "NVON.NE": "制药·CDR", "CGG.TO": "黄金/铜", "ACB.TO": "加拿大大麻",
 "PDI.TO": "黄金", "ARA.TO": "稀土开发", "AUXX.V": "黄金开发", "PPTA.TO": "黄金/锑", "CADY.TO": "黄金", "FISH.V": "贵金属权利金", "TXR.TO": "黄金",
 "DLCG.TO": "按揭经纪",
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

DROP = {"U-U.TO"}  # USD line of the same Sprott uranium trust as U-UN.TO -> duplicate
g = [v for v in M["g"] if v["sym"] not in DROP][:30]
l = [v for v in M["l"] if v["sym"] not in DROP][:30]
G = [row(i, v) for i, v in enumerate(g, 1)]
L = [row(i, v) for i, v in enumerate(l, 1)]
for r in G + L:
    if r[6] == "?": print("NO SECTOR", r)

try:
    prev = json.load(open(OUT, encoding="utf-8"))
except FileNotFoundError:
    prev = {}

D = {
 "date": "2026-12-18", "weekday": "周五",
 "snapshot": "2026-12-18 16:00 ET 收盘（补跑）",
 "market_state": "CLOSED",
 "vr_note": "量比 = 当日成交量 ÷ 3 个月日均量（本期为收盘后补跑，全日口径，时长占比 100%）。⚠️≥3，🔥≥8。CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值的加元换算（CDR 为加元对冲存托凭证，按加股计入榜单）；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。ANTR.NE / NVON.NE 为 Purpose 发行的非保荐 CDR（Cboe 挂牌），分别与 CIBC 的 ANTH.TO / NVO.TO 同一标的，按规则分别保留。",
  "Yahoo 筛选器 160 行全部为 12/18 当日收盘时间戳，无停牌僵尸数据。已剔除 U-U.TO（Sprott 实物铀信托美元挂牌，与 U-UN.TO 同一信托，-4.48%），保留加元主挂牌。CDR 补查（TV type=dr）新增 Anthropic、AppLovin、CoreWeave、Reddit、CrowdStrike、Fortinet、Rocket Lab、Palantir、Nike、Micron、SanDisk、Western Digital、Novo Nordisk 等挂牌进入候选池。",
  "TradingView 交叉验证：60 只方向与幅度逐只一致（收盘数据）。XNDU.TO（Yahoo +12.50% vs TV +11.75%）、SCZ.TO（+9.82% vs +9.55%）、PNG.V（+5.79% vs +4.59%）、NCX.V（-4.68% vs -2.36%）为 TV 取收盘竞价前最后一笔与 Yahoo 取收盘价的差异，不影响入榜。",
  "涨幅榜门槛 +5.1%、跌幅榜门槛 -3.1%。美国大麻 MSO 板块因 DEA 法官建议书崩盘，占据跌幅榜前四名；CSE 综合指数单日 -5.43%。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 收盘 +0.72% 至 34,779（+249 点），连续第三日上涨，5 日 +0.2%、1 月 +2.2%，距 52 周高点回撤 6.2%；创业板 +0.32%，CSE 综合 -5.43%（大麻股崩盘）。美股继续大涨——标普 +1.46%（7,301，连续第三日涨超 1%）、纳指 +1.92%、道指 +1.23%（+601 点），软件/网安/成长股领涨（Palantir、CrowdStrike、Palo Alto、Tesla 均 +5% 以上），费城半导体周涨 11.2% 为 4 月以来最佳周；Micron 财报后 -6.2% 拖累存储芯片。商品：黄金 -1.7% 至 $3,678（美元连续第八周走强 + 联储鹰派），白银 -1.5% 至 $43.06，WTI 持平 $80.7（伊朗袭击 8 艘油轮，周涨 5%），铜 -0.4%，USD/CAD 1.4419。加拿大 10 月零售额 -1.0%。板块 ETF：能源 XEG +2.4% 领涨，科技 XIT +1.4%、必需消费 XST +0.8%、REIT XRE +0.7%、基本金属 XBM +0.6%、公用事业 XUT +0.6%、金融 XFN +0.4%；仅材料 XMA -0.1%、黄金股 XGD -0.1% 收跌（Agnico/Barrick/Wheaton 各 -2%，小型金矿商跌幅更大）。</li>"
  "<li><strong>涨幅榜主线一：本土事件股。</strong>Fiera Capital +33.2%（$2.69，406 万股，量比 7.7 ⚠️）——创始人 Jean-Guy Desjardins 宣布 2027 年 5 月股东会退任执行主席，所控 Fiera Capital L.P. 自愿将 1,940 万股 B 类特别投票股 1:1 无溢价转为 A 类，2027-05-01 前终结双层股权结构，Desjardins 持股降至约 20%，首席独董 François Olivier（前 TC Transcontinental CEO）接任主席；股价年内此前跌 67%，治理折价一次性修复，为 6 年来最大单日涨幅（昨日 +8% 已先行放量）。BlackBerry +8.7%（$18.40，1,359 万股，量比 3.3 ⚠️，5 年新高）——FY27 Q3 营收 US$1.64 亿远超预期 1.49 亿，QNX 创纪录，全年指引上调至 US$6.35-6.43 亿。Atlas Salt +12.9%（$2.02，156 万股，量比 5.6 ⚠️）——13:33 ET 触发单票熔断暂停 5 分钟，Great Atlantic 盐矿项目融资意向书超 $3 亿 + 新出口信贷机构加入的消息发酵，薄量股放量。Capitan Silver +18.5%（$2.50，33 万股，量比 6.0 ⚠️）——12/10 公布 Cruz de Plata 460 米深处多段富矿级银当量（2,747 g/t AgEq/1.1m）+ 三处新区域发现，88 孔结果待出，白银下跌日逆势大涨；Santacruz Silver +9.8%（114 万股，量比 3.8 ⚠️）为收购 Southern Silver（C$2.05 亿全股）后的追涨。Chorus Aviation +5.6%（量比 3.0）、Telesat +7.3%、Zedcor +8.8%、Electrovaya +9.0%、Tantalus +8.9%、Tidewater 两家（+6.5%/+6.0%，可再生柴油政策预期）、Condor Energies +8.0%（量比 3.8 ⚠️，连续两日）无明确公告。</li>"
  "<li><strong>涨幅榜主线二：AI/软件/网安 CDR + 量子 + 比特币矿商。</strong>Anthropic CDR +12.9%（ANTH.TO $55.47，98 万股；Purpose 非保荐版 ANTR.NE +13.1%，量比 3.3 ⚠️）——美股 ANT 随 AI 软件股大涨，11/19 上市以来翻倍；AppLovin +9.2%、CoreWeave +7.5%、Reddit +7.1%、CrowdStrike +5.6%（量比 2.3，美股 CRWD +5%+）、Fortinet +5.6%、Rocket Lab +5.5%、Palantir +5.1%、Tesla +4.8%（第 34 名）、Cisco +4.7%、Palo Alto +4.7%。量子：Xanadu +12.5%（$5.40，359 万股，量比 3.1 ⚠️，周涨 60%+）——欧盟 ENISA/Europol 联合发布 AI 驱动网络威胁警告 + 摩根大通设 7 月 1 日后量子加密目标，量子股随网安板块联动，美股 XNDU 成交 1,614 万股为均量 2.2 倍；Quantum eMotion 反而 -4.2% 居跌幅榜。比特币矿商/AI 算力：Hut 8 +6.1%（$91.98，510 万股，量比 7.1 ⚠️）——12/21 开盘前纳入 S&P/TSX 综合指数，被动基金于今日收盘前建仓放量 + 比特币回升至 $45.6K，MARA/CleanSpark 同涨 4-5%；HIVE +8.1%（420 万股）、Keel +5.3%、Digi Power X +15.1%（NEO 薄量）跟涨。</li>"
  "<li><strong>涨幅榜主线三：能源/铀。</strong>Energy Fuels +5.5%（393 万股，量比 3.0 ⚠️，连续两日）；Hut 8 之外另一只今日指数纳入股 Ovintiv 亦走强；Kraken Robotics +5.8%、Firan +6.3%（航空电子/国防）。Brookfield Renewable（BEP-UN）+5.05% 居第 31 名，726 万股 vs 日均 38 万、量比 18.9 🔥，为全市场最异常放量——12/22 完成公司架构简化、LP 单位 1:1 换成 BEP Inc. 股份、12/24 以新代码 BEP 开始交易，指数/ETF 在最后几个交易日调仓换券，股价创 5 年新高 $52.59。</li>"
  "<li><strong>跌幅榜主线一：美国大麻 MSO 崩盘。</strong>DEA 首席行政法官 Derek Julius 周五发布建议书，认定政府未能举证将「非医用大麻」从一类管制降为三类，建议维持一类（今年 4 月已将 FDA 批准产品和州医用大麻降为三类）；该建议非终局，各方 20 天内可提异议，最终由 DEA 局长 Terrance Cole 裁定，但市场原本预期娱乐用大麻将跟进降级，预期一次性破灭：Verano -38.7%（$3.61，84 万股 vs 日均 4.2 万，量比 20.1 🔥）、Curaleaf -24.5%（$6.86，124 万股，量比 4.7 ⚠️，52 周新低，TSX 综合指数垫底）、Green Thumb -24.2%（$6.70，300 万股，量比 18.0 🔥）、Vireo Growth -15.7%（量比 9.4 🔥），加拿大 LP Aurora -3.4%（Curaleaf 对其收购要约 1/25 到期，Curaleaf 股价崩盘削弱其换股价值）；美股 MSOS ETF -25%、日内六次熔断。</li>"
  "<li><strong>跌幅榜主线二：财报与存储芯片。</strong>Enghouse -9.3%（$14.91，75 万股，量比 2.6）——FY26 Q4 营收 $1.126 亿同比 -9.5%（SaaS/维护收入因客户流失下滑），全年 $4.645 亿 vs 去年 $4.989 亿，EPS $0.34 虽超预期但首次不按惯例上调股息（维持 $0.31/季，改投回购），CEO 拒绝预测营收何时企稳，股价逼近 52 周低点；Coveo -5.3% 同为加拿大软件股承压。Micron CDR -6.0%（$35.16，535 万股，量比 2.3）——FQ1 营收 US$636 亿超预期，但 FQ2 指引 US$680 亿中值仅略高于共识，前五日涨 20% 后获利了结，盘中一度 -10% 后收窄至 -6.2%；SanDisk -4.7%、Western Digital -3.9% 存储链跟跌。Nike CDR -6.8%（67 万股，量比 3.1 ⚠️）——FQ2 营收 -11%（大中华区 -29%）、EPS $0.37 低于预期 $0.38，维持全年指引但市场不买账，美股 -6%。Novo Nordisk 非保荐 CDR -3.6%。</li>"
  "<li><strong>跌幅榜主线三：贵金属与铀。</strong>黄金 -1.7%、白银 -1.5%（美元八周连涨、联储鹰派）：Perseus -3.8%、Torex -3.2%（110 万股，量比 2.6）、Perpetua -3.3%、Cadillac -3.3%、PDI Gold -3.4%、China Gold -3.6%、Westgold -3.0%、Aya -3.0%（第 35 名，量比 3.0）、Gold X2 -3.3%（昨日 +12.8% 后回吐）、Sailfish Royalty -3.3%（量比 3.3 ⚠️，薄量）、Goldsky -6.9%、San Lorenzo -6.4%、Silverco -5.1%（量比 3.0）；Sprott 实物铀信托 -4.7%（$24.87，646 万股 vs 日均 113 万，量比 5.7 ⚠️）——铀现货仅 -0.35% 至 $90.71，信托折价却从 -16.2% 扩至 -20.0%、创 2021 年成立以来最深折价（历史均值 -5.3%），为资金撤离铀金融工具而非铀价下跌，Energy Fuels 等矿商同日反而上涨；NorthIsle -4.7%、Talamore -3.9%、Aclara -3.3% 铜/稀土小幅回调。Leon's Furniture -4.2%（5.8 万股，量比 3.3 ⚠️，10 月零售额 -1.0% 疲软）、Dominion Lending -3.1%（昨日 +16.8% 后回吐）。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li><strong>口径提示：</strong>本期为收盘后补跑，量比为全日成交量 ÷ 3 个月日均量，口径准确。今日 🔥 级 4 只（3 只大麻 + BEP-UN），⚠️ 级 15 只，为近期异常量比最多的一天。</li>"
  "<li>🔥 <strong>VRNO.NE 量比 20.1</strong>（-38.71%，84 万股 vs 日均 4.2 万）：Verano，DEA 法官建议非医用大麻维持一类管制，MSO 板块预期破灭中跌幅最大；Cboe 挂牌流动性薄，年内已跌 50%+。建议书非终局（20 天异议期 → DEA 局长裁定），但三类降级落地时间线再度不确定。</li>"
  "<li>🔥 <strong>BEP-UN.TO 量比 18.9</strong>（+5.05%，726 万股 vs 日均 38 万，第 31 名未入榜）：Brookfield Renewable LP 单位，12/22 架构简化交割、1:1 换为 BEP Inc. 股份并于 12/24 以 BEP 代码交易，指数/ETF 及套利盘最后调仓；价创 5 年新高 $52.59，无基本面新消息。</li>"
  "<li>🔥 <strong>GTII.CN 量比 18.0</strong>（-24.21%，300 万股 vs 日均 16.7 万）：Green Thumb，同上 DEA 事件；CSE 挂牌，美股 GTBIF -25.9%，公司 Q3 现金 US$3.16 亿、经营稳健，纯政策预期杀跌。</li>"
  "<li>🔥 <strong>VREO.CN 量比 9.4</strong>（-15.74%，20 万股 vs 日均 2.1 万）：Vireo Growth，同上 DEA 事件，年内跌幅已超 60%。</li>"
  "<li>⚠️ <strong>FSZ.TO 量比 7.7</strong>（+33.17%，406 万股 vs 日均 53 万）：Fiera Capital，双层股权结构终结 + 创始人退任主席，治理折价修复；市值 $2.3 亿（全类别 $2.85 亿）仍低于 2021 年峰值零头，AUM $1,514 亿、股息率高，后续看新 CEO Ménard 能否止住 AUM 流失。</li>"
  "<li>⚠️ <strong>HUT.TO 量比 7.1</strong>（+6.07%，510 万股 vs 日均 72 万）：Hut 8，12/21 纳入 S&P/TSX 综合指数（首批依新规纳入的美国注册公司之一，另一只为 Ovintiv），被动资金收盘前建仓 + 比特币反弹。</li>"
  "<li>⚠️ <strong>CAPT.V 量比 6.0</strong>（+18.48%，33 万股 vs 日均 5.5 万）：Capitan Silver，Cruz de Plata 深部富矿级钻探结果持续发酵（12/10 公告），88 孔待出；白银当日 -1.5% 仍逆势，属个股勘探故事。</li>"
  "<li>⚠️ <strong>U-UN.TO 量比 5.7</strong>（-4.68%，646 万股 vs 日均 113 万）：Sprott 实物铀信托，折价扩至 -20.0% 创纪录（NAV US$21.59 vs 价 US$17.28），铀现货仅 -0.35%；信托 7/30 以来未再购铀，折价越深 ATM 增发越不可能，纯资金面抛售，与矿商走势背离。</li>"
  "<li>⚠️ <strong>SALT.V 量比 5.6</strong>（+12.85%，156 万股 vs 日均 28 万）：Atlas Salt，13:33 ET 单票熔断，Great Atlantic 盐矿融资意向书超 $3 亿消息发酵，项目仍待最终建设融资。</li>"
  "<li>⚠️ <strong>CURA.TO 量比 4.7</strong>（-24.53%，124 万股 vs 日均 26 万）：Curaleaf，DEA 事件，52 周新低；对 Aurora 的收购要约（1/25 到期）换股价值随之缩水。</li>"
  "<li>⚠️ <strong>SCZ.TO 量比 3.8 / CDR.TO 3.8</strong>：Santacruz Silver +9.8%（C$2.05 亿收购 Southern Silver 后连涨，白银跌仍涨）；Condor Energies +8.0% 连续第二日放量上涨（昨 +8.3%），无公告，中亚油气小盘。</li>"
  "<li>⚠️ <strong>BB.TO 3.3 / ANTR.NE 3.3 / LNF.TO 3.3 / FISH.V 3.3 / XNDU.TO 3.1 / NKE.TO 3.1 / EFR.TO 3.0 / CHR.TO 3.0 / SICO.V 3.0</strong>：BlackBerry 财报超预期 5 年新高；Anthropic 非保荐 CDR 散户追涨；Leon's 薄量下跌（零售数据疲软）；Sailfish 薄量回调；Xanadu 网安/量子联动；Nike 财报；Energy Fuels 连续两日放量；Chorus Aviation、Silverco 无公告。</li>"
  "</ul>"),
 "digest": "TSX +0.72% 三连涨至 34,779（能源/电信/科技领涨，黄金股跌），美股标普 +1.5%、纳指 +1.9%。涨幅榜：Fiera Capital +33.2%（终结双层股权、创始人退任，量比 7.7 ⚠️）、Capitan Silver +18.5%、Anthropic CDR +12.9%、Atlas Salt +12.9%（熔断）、Xanadu +12.5%、BlackBerry +8.7%（财报超预期 5 年新高）、Hut 8 +6.1%（12/21 入指数，量比 7.1）。跌幅榜被美国大麻 MSO 霸榜——DEA 法官建议非医用大麻维持一类管制：Verano -38.7%（量比 20.1 🔥）、Curaleaf -24.5%、Green Thumb -24.2%（🔥）、Vireo -15.7%（🔥）；Enghouse -9.3%（财报营收 -9.5%、不加息股息）、Nike CDR -6.8%、Micron CDR -6.0%、Sprott 铀信托 -4.7%（折价创纪录 -20%，量比 5.7）。BEP-UN 量比 18.9 🔥（架构简化调仓）。",
}
for k in ("holdings", "indices", "sectors"):
    if k in prev: D[k] = prev[k]
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L), "keys", list(D.keys()))
