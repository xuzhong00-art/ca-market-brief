# -*- coding: utf-8 -*-
"""Build data/2026-12-08.json from data/_merged.json. Live 10:00 ET snapshot, FRAC=0.08 (~31 min open)."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-08.json"
FRAC = 0.08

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
 "META.TO": "Meta CDR", "VRT.TO": "Vertiv CDR", "CBRS.TO": "Cerebras CDR", "GEV.TO": "GE Vernova CDR",
 "SMCI.TO": "Super Micro CDR", "FTNT.TO": "Fortinet CDR", "LULU.TO": "Lululemon CDR", "CGO.TO": "Cogeco Inc",
 "EPRX.TO": "Eupraxia Pharmaceuticals", "PLTR.TO": "Palantir CDR", "ANET.TO": "Arista Networks CDR",
 "NBIS.TO": "Nebius CDR", "APTX.TO": "Apotex Health", "ALDE.V": "Aldebaran Resources", "BZ.V": "Benz Mining",
 "SPCX.TO": "SpaceX CDR", "INTU.TO": "Intuit CDR", "PANW.TO": "Palo Alto Networks CDR", "ADBE.TO": "Adobe CDR",
 "MSTR.TO": "Strategy CDR", "CRWD.TO": "CrowdStrike CDR", "MSFT.TO": "Microsoft CDR", "NFLX.TO": "Netflix CDR",
 "DELL.TO": "Dell CDR", "ORAC.TO": "Oracle CDR", "BE.TO": "Bloom Energy CDR", "ANTH.TO": "Anthropic CDR",
 "TSLA.TO": "Tesla CDR", "SNDK.TO": "SanDisk CDR", "UBER.TO": "Uber CDR", "AMD.TO": "AMD CDR", "INTC.TO": "Intel CDR",
 "PMET.TO": "PMET Resources", "XNDU.TO": "Xanadu Quantum", "CP.TO": "CPKC", "CNR.TO": "CN Rail",
 "ABX.TO": "Barrick Mining", "EQB.TO": "EQB Inc", "BEP-UN.TO": "Brookfield Renewable LP", "BEPC.TO": "Brookfield Renewable Corp",
})
SEC.update({"META.TO": "互联网 CDR", "GEV.TO": "电力设备 CDR", "FTNT.TO": "网络安全 CDR",
 "CP.TO": "铁路", "CNR.TO": "铁路", "BEP-UN.TO": "可再生电力", "ABX.TO": "黄金生产", "EQB.TO": "另类银行",
 "APTX.TO": "仿制药", "PLTR.TO": "AI软件 CDR", "SPCX.TO": "航天 CDR", "MSTR.TO": "比特币资产 CDR", "UBER.TO": "网约车 CDR",
 "ADBE.TO": "创意软件 CDR", "PANW.TO": "网络安全 CDR", "MSFT.TO": "软件 CDR", "CBRS.TO": "AI芯片 CDR",
})
# Yahoo-sourced CDR rows (outside TV dr scan top-60) -> mark CDR so cap gets *
for v in M["g"] + M["l"]:
    if v["sym"] in {"PLTR.TO", "ANET.TO", "NBIS.TO", "CBRS.TO"}: v["cdr"] = True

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

DROP = set()
g = [v for v in M["g"] if v["sym"] not in DROP][:30]
l = [v for v in M["l"] if v["sym"] not in DROP][:30]
G = [row(i, v) for i, v in enumerate(g, 1)]
L = [row(i, v) for i, v in enumerate(l, 1)]
for r in G + L:
    if r[6] == "?": print("NO SECTOR", r)

D = {
 "date": "2026-12-08", "weekday": "周二",
 "snapshot": "2026-12-08 10:01 ET 盘中（开盘约 31 分钟）",
 "market_state": "REGULAR",
 "vr_note": "量比 = 当日成交量 ÷ (3个月日均量 × 0.08)，0.08 为截至快照时已开盘 31 分钟/6.5h 的时长占比。开盘首半小时成交结构偏前置，量比普遍偏高，2–3 倍属正常区间，重点看 ≥5 的。⚠️≥3，🔥≥8。CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值的加元换算（CDR 为加元对冲存托凭证，按加股计入榜单）；CDR 现价/涨跌/成交量取 .TO 主挂牌（Yahoo v7 quote）。",
  "Yahoo 筛选器剔除僵尸行：NG.TO（NovaGold，时间戳 12/03）、BNT.TO（Brookfield Wealth Solutions，12/02）、SYK.TO / FISV.TO / HON.TO（Stryker/Fiserv/Honeywell CDR，时间戳停在 12/07、涨跌 0%，今日尚无成交）。TV type=dr 扫描中 SBUX/CMGS/BLK CDR 同样无当日 Yahoo 成交，未纳入。",
  "TradingView 交叉验证：涨幅榜 30 只方向逐只一致（TV 延迟 15 分钟，幅度差 1–3pt 属正常；唯 CMG.TO 油藏模拟软件 Yahoo +2.8% vs TV -3.1%，为低流动性小盘开盘撮合差异，以 Yahoo 实时为准）。跌幅榜 ANTH/TSLA/MSTR/SNDK/AMD/INTC 等 CDR Yahoo 跌幅普遍比 TV 深 1–2pt，系 CDR 开盘后 15 分钟内继续走弱所致。",
  "今日全市场普遍低量：首半小时非 CDR 个股量比多在 0.5–2，Fed/BoC 双央行决议前（均在明日）观望情绪浓，榜单两端多为 1–3% 的小幅波动，无 ±10% 以上个股（Eupraxia +14%、Benz +10% 除外）。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 期货盘前 +0.1%，油气、金属价格回稳带动开盘小幅走高；美股开盘反弹（标普 +0.3%、纳指 +0.4%、道指 +0.2%），Nvidia/Micron/Microsoft 领涨科技止跌。WTI ~$81、布伦特 ~$90；黄金 $3,764（-0.4%）、白银 $44.95（-0.5%）央行决议前回落。明日（12/9）BoC 与 Fed 同日公布利率决议，市场 95% 定价 Fed 加息 25bp；周四美国 CPI。</li>"
  "<li><strong>涨幅榜主线一：昨日暴跌股反弹 + 矿业勘探利好。</strong>Eupraxia +14.3%（$4.15，量比 18.9 🔥）——昨日 Phase 2b 数据不及预期暴跌 59% 后技术性反弹/空头回补，无新公告；美股母股 EPRX 盘前 +15%。Benz Mining +10.0%（$4.07，量比 4.6 ⚠️）：ASX 今晨公布 Glenburgh 金矿 Icon East 新发现——1km 长新矿化中心、208 孔 72,873m 钻探，最佳孔 113m@1.4g/t，Icon 矿区沿倾伏延伸近翻倍，首份资源量 2027Q1。Aldebaran +5.9%（$3.03，量比 4.5 ⚠️）：阿根廷 Altar 铜金项目资源量更新，M&I 铜 +48% 至 327 亿磅、金 +87% 至 950 万盎司、78% 以上为 M&I 类别，首次纳入 Radio 斑岩。</li>"
  "<li><strong>涨幅榜主线二：美股科技 CDR 反弹，网络安全领头。</strong>CrowdStrike CDR +5.9%（量比 5.5 ⚠️）、Palo Alto CDR +3.5%（量比 7.2 ⚠️）——昨日网络安全板块集体回吐上周涨幅（CRWD -8.2%、PANW -2.5%）后反弹，PANW 另受后量子加密迁移需求支撑；Intuit CDR +5.0%（量比 7.0 ⚠️，美股 INTU 昨 -1% 至 $273.77 近 52 周低位后盘前反弹）。Palantir CDR +4.1%、Arista CDR +3.1%、Adobe CDR +2.8%、Microsoft CDR +2.7%（量比 3.3 ⚠️，美股 MSFT 早盘 +3% 至 $472——Brad Smith 发布 AI 监管五点框架、Moore Capital 增持 711%、与 Nvidia/OpenAI 组建 AI 代理互操作联盟）、Netflix CDR +2.3%、SpaceX CDR +2.7%（量比 3.0 ⚠️，Tesla 合并告吹后 SpaceX 美股 +1.5%，但 IPO 180 天锁定期今晚到期、约 7.98 亿股解禁）、Meta CDR +1.5%（量比 3.8 ⚠️）、Dell CDR +1.8%（量比 5.0 ⚠️）、Oracle CDR +1.5%。</li>"
  "<li><strong>涨幅榜主线三：本土科技/软件跟涨。</strong>BlackBerry +5.0%（$15.33，65 万股）——网络安全板块反弹外溢，无当日公告；Coveo +4.0%、OpenText +2.8%、Computer Modelling +2.8%、Descartes +2.7%、Shopify +2.8%（$215.50，延续昨日 Meta Muse/Shop Pay 利好）、CGI +2.1%、Lightspeed +1.5%。能源：Spartan Delta +4.1%（油价回稳）、Kelt +1.3%、International Petroleum +1.3%。矿业：First Quantum +3.2%、Lundin Gold +2.8%、Mining Americas +2.4%、Discovery Mining +2.0%、Capstone +1.4%、NorthIsle +1.4%——铜价反弹带动基本金属，贵金属则因金银回落涨幅温和。</li>"
  "<li><strong>跌幅榜主线一：AI 硬件/电动车 CDR 延续弱势但幅度收窄。</strong>Tesla CDR -3.3%（$30.69，量比 9.1 🔥，65.8 万股）——SpaceX 合并谈判终止次日继续承压，美股 TSLA 开盘再 -3.3%（昨 -10.4%），Dan Ives 仍称「最终会合并」但市场短线缺乏新增长故事。Anthropic CDR -3.7%（量比 5.0 ⚠️，34.5 万股；昨日美股 -8.1% 后继续走低）、Bloom Energy CDR -3.7%（量比 3.9 ⚠️，昨 -9.4% 后延续）、Strategy CDR -2.5%（量比 3.2 ⚠️，比特币 $48K 附近震荡）、SanDisk CDR -2.4%（量比 4.8 ⚠️，Bernstein 看顶存储价格余波，但美股 SNDK/MU 盘前已反弹）、Uber CDR -2.3%（量比 5.7 ⚠️）、AMD CDR -2.2%、Intel CDR -2.1%、Super Micro CDR -1.9%、Nebius CDR -1.7%、Cerebras CDR -1.4%——注意多数 CDR 跌幅比 TV 延迟报价深 1–2pt，而美股开盘后芯片股实际在反弹，这批 CDR 午后或收敛。</li>"
  "<li><strong>跌幅榜主线二：量子/新能源小盘延续回调。</strong>Xanadu -5.7%（$3.50，量比 3.0 ⚠️）——12/1–12/3 三日 +38% 后连续第三日回落（12/4 -11%、12/7 -1%），美股 XNDU 今早 -7.4% 至 $2.45，无公司公告；Quantum eMotion -2.5%（量比 5.4 ⚠️，昨 +4.9% 回吐，24.6 万股）。PMET Resources -4.6%（锂）、Electrovaya -3.6%、Energy Fuels -2.9%、Denison -1.8%（铀）、Abaxx -4.5%（连续第二日，昨 -10%）。</li>"
  "<li><strong>跌幅榜主线三：利率敏感/防御板块获利了结 + Apotex 二次发售。</strong>加息预期下铁路/公用事业走弱：CPKC -2.3%、CN Rail -1.8%、TFI -1.7%、Brookfield Renewable Corp -2.3% / LP -2.1%、EQB -1.6%、GFL -1.3%、Dollarama -1.1%、Restaurant Brands -1.3%、Aecon -2.0%。Apotex -2.2%（$37.13，量比 21.4 🔥，97.6 万股）——昨晚公布 C$6.53 亿二次发售：SK Capital 等现有股东以 C$36.25/股出售 1,800 万股（bought deal + 大宗），折价 4.5%，股价向发行价靠拢，无稀释但压制短线。贵金属：Barrick -1.7%、Liberty Gold -2.3%（量比 3.7 ⚠️）、Americas Gold & Silver -1.6%（量比 10.3 🔥，137 万股）、New Found Gold -1.4%、Talamore -1.6%——金银决议前回落 0.4–0.5%。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li>🔥 <strong>APTX.TO 量比 21.4</strong>（-2.2%，97.6 万股 vs 日均 56.9 万）：Apotex Health，12/7 收盘后公布约 C$6.53 亿二次发售——RBC/TD/Scotia 牵头 bought deal 1,430 万股 + 大宗 370 万股，价格 C$36.25（较昨收 $37.96 折 4.5%），全部为 SK Capital 等现有股东出售、公司不增发不稀释；9 月刚以 $34.00 售出 2,500 万股，此次为第二批退出。股价向发行价 $36.25 靠拢，开盘承销商配售换手放量属正常。同时公司加拿大首个仿制 Wegovy（Sevmia）本周铺货，基本面无负面。12/14 除息 $0.05。</li>"
  "<li>🔥 <strong>EPRX.TO 量比 18.9</strong>（+14.3%，16.8 万股 vs 日均 11.1 万）：Eupraxia，昨日 Phase 2b 数据失望暴跌 59%（量比 16）后的超跌反弹/空头回补，无新公告；美股母股盘前 +15%。今日 16.8 万股仅为昨日 143 万股的 12%，反弹力度与量能均弱于下跌日——典型「死猫跳」特征，低位 ATM 增发压力仍在。</li>"
  "<li>🔥 <strong>USA.TO 量比 10.3</strong>（-1.6%，136.6 万股 vs 日均 165.6 万）：Americas Gold & Silver（银矿，市值 $10.5 亿），开盘 30 分钟成交已达日均 82%，但跌幅仅 1.6%、与白银 -0.5% 同步——无当日公告（最近为 11/13 Q3 业绩、创纪录银产量），大概率为大宗/机构换手（Eric Sprott 持股 ~20%，近期纳入 TSX 综合指数后被动盘活跃），非基本面事件，留意午后是否有大股东申报。</li>"
  "<li>🔥 <strong>TSLA.TO 量比 9.1</strong>（-3.3%，65.8 万股 vs 日均 90 万）：Tesla CDR，SpaceX 合并谈判终止后第二日，美股昨 -10.4% 今开盘再 -3.3%，CDR 成交已达日均 73%，为今日 CDR 最大成交额品种；加拿大投资者借 CDR 减仓。Dan Ives（Yorkville Ives）称合并「终会发生」，Deutsche 称相对股价变化后谈判可重启；SpaceX IPO 锁定期今晚到期（7.98 亿股解禁）为新变量。</li>"
  "<li>⚠️ <strong>PANW.TO 7.2 / INTU.TO 7.0 / UBER.TO 5.7 / CRWD.TO 5.5 / DELL.TO 5.0 / ANTH.TO 5.0 / SNDK.TO 4.8 / ADBE.TO 4.2 / BE.TO 3.9 / META.TO 3.8 / MSFT.TO 3.3 / MSTR.TO 3.2 / SPCX.TO 3.0</strong>：美股 CDR 群体性量比偏高——Palo Alto（+3.5%）/CrowdStrike（+5.9%）/Intuit（+5.0%）/Adobe/Dell/Microsoft/Meta 为昨日科技抛售后的反弹买盘，Uber（-2.3%）/Anthropic（-3.7%）/SanDisk（-2.4%）/Bloom（-3.7%）/Strategy（-2.5%）为延续抛压。CDR 日均量基数普遍只有几万到几十万股，开盘首半小时几万股成交即可推高量比，单只参考意义有限，但整体显示加拿大散户今日通过 CDR 积极交易美股科技——方向上多头略占优。</li>"
  "<li>⚠️ <strong>QNC.V 量比 5.4</strong>（-2.5%，24.6 万股 vs 日均 57.4 万）：Quantum eMotion，昨 +4.9% 后回吐，与 Xanadu（-5.7%，量比 3.0）同步，量子概念 12/1–12/3 急涨后第三日降温，无公告。</li>"
  "<li>⚠️ <strong>BZ.V 量比 4.6</strong>（+10.0%，3.67 万股 vs 日均 10 万）：Benz Mining，ASX/TSXV 双挂牌，今晨 ASX 公告 Glenburgh Icon East 新发现（1km 长新矿化中心、113m@1.4g/t），澳洲时段已先涨，TSXV 开盘跟涨。市值 $15 亿，首份资源量预计 2027Q1（可能延至 Q2，CEO 称「延期即意味着变大」）。</li>"
  "<li>⚠️ <strong>ALDE.V 量比 4.5</strong>（+5.9%，5.24 万股 vs 日均 14.6 万）：Aldebaran Resources，盘前 Altar 铜金项目 2026 资源量更新——M&I 38.3 亿吨 @0.39% Cu，铜 +48%、金 +87%、银 +63%，M&I 占比 78%，为全球最大未开发铜金项目之一（持股 80%），PFS 2027 年完成；Andes 大雪推迟野外作业至 2027 初。</li>"
  "<li>⚠️ <strong>LGD.TO 量比 3.7</strong>（-2.3%，71.2 万股 vs 日均 244 万）：Liberty Gold（金矿开发），金价回落 0.4% 下跟跌，无公告，低价股（$2.09）波动偏大。</li>"
  "<li>本期 60 只中量比 ≥3 共 21 只、≥8 共 4 只，但其中 13 只为 CDR（基数小）；本土真正事件驱动放量仅 Apotex（二次发售）、Benz/Aldebaran（资源量/发现公告）与 Eupraxia（反弹），Americas Gold & Silver 待查。</li>"
  "</ul>"),
 "digest": "Fed/BoC 双决议前夜低量观望：Eupraxia 暴跌后反弹 +14%（量比 19 🔥）、Benz Mining +10%（Icon East 新发现）、Aldebaran +6%（Altar 资源量铜+48%）；网络安全 CDR 反弹（CrowdStrike +5.9%、Palo Alto +3.5%）、Microsoft CDR +2.7%。跌幅榜：Xanadu -5.7%、Tesla CDR -3.3%（量比 9 🔥）、Anthropic CDR -3.7%、Apotex -2.2%（C$6.53 亿二次发售，量比 21 🔥）、铁路/公用事业获利了结。",
}
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L))
for r in G + L: print(r)
