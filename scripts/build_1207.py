# -*- coding: utf-8 -*-
"""Build data/2026-12-07.json from data/_merged.json. Catch-up run after close (21:00 PT), FRAC=1.0 (full-day)."""
import json, glob
M = json.load(open("data/_merged.json", encoding="utf-8"))
META = json.load(open("data/_meta.json", encoding="utf-8"))
OUT = "data/2026-12-07.json"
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
 "META.TO": "Meta CDR", "VRT.TO": "Vertiv CDR", "CBRS.TO": "Cerebras CDR", "GEV.TO": "GE Vernova CDR",
 "SMCI.TO": "Super Micro CDR", "FTNT.TO": "Fortinet CDR", "LULU.TO": "Lululemon CDR", "CGO.TO": "Cogeco Inc",
 "EPRX.TO": "Eupraxia Pharmaceuticals",
})
SEC.update({"META.TO": "互联网 CDR", "GEV.TO": "电力设备 CDR", "FTNT.TO": "网络安全 CDR"})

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

# NTLX.V: Yahoo cap 0.4B but TV cap C$31M (<$200M) -> fails universe filter, Yahoo-only name; drop.
# ZNVD.NE: unsponsored NVIDIA CDR duplicate of NVDA.TO.
DROP = {"ZNVD.NE", "NTLX.V"}
g = [v for v in M["g"] if v["sym"] not in DROP][:30]
l = [v for v in M["l"] if v["sym"] not in DROP][:30]
G = [row(i, v) for i, v in enumerate(g, 1)]
L = [row(i, v) for i, v in enumerate(l, 1)]
for r in G + L:
    if r[6] == "?": print("NO SECTOR", r)

D = {
 "date": "2026-12-07", "weekday": "周一",
 "snapshot": "2026-12-07 16:00 ET 收盘（补跑：早盘未执行，取全日收盘数据）",
 "market_state": "CLOSED",
 "note": "本期为补跑：电脑早上未在线，21:00 PT 补抓，榜单为 12/07 全日收盘口径（非早盘 10:00 快照），量比按全天 1.0 计。S&P/TSX 综合指数收跌 160.71 点（-0.45%）至 35,298.12，盘中曾触近三周新高 35,673.90 后回落；12 个分类指数中 9 个下跌，科技、材料各 -1.1%，黄金 -1.0%；电信、公用事业 +0.4%。本周三 BoC、周三/四 Fed 利率决议前观望。",
 "vr_note": "量比 = 当日成交量 ÷ 3个月日均量（收盘数据，开盘时长占比 1.0）。全天口径下 ≥2 已偏活跃，⚠️≥3，🔥≥8。CDR 量比以 TSX 挂牌的 Yahoo 3 个月均量为基数。",
 "gainers": G, "losers": L,
 "table_notes": [
  "*带星号的市值为美股母公司总市值（CDR 为加元对冲存托凭证，按加股计入榜单）。",
  "Yahoo 筛选器剔除 2 行僵尸数据：NG.TO（NovaGold，时间戳 12/03）、BNT.TO（Brookfield Wealth Solutions，时间戳 12/02），均非当日成交。另剔除 ZNVD.NE（NVIDIA 无保荐 CDR，与 NVDA.TO 重复）、NTLX.V（NeuroThera Labs，Yahoo 市值 $4 亿有误，TradingView 市值 C$3,100 万，不满足 ≥$2 亿门槛；单日 2.6 万股 vs 日均 2,400 股、量比 11 的放量属微盘股噪音，不纳入榜单）。",
  "TradingView 交叉验证：Yahoo 与 TV 收盘涨跌幅逐只一致（差异 <0.4pt，仅 QNC.V 4.9% vs 3.6%、MAI.TO -5.1% vs -3.9% 为收盘后撮合差异）。TV 独有：ACQ.TO（AutoCanada +3.2%，成交仅 1.5 万股，低于 Yahoo 1.5 万股门槛边缘）、PAIN.V（Vector Science -4.4%）——均未进 Top30 区间。跌幅榜 15 席为美股 CDR，已按规则 6 用 TV type=dr 查询补全并切换到 .TO 主挂牌取价/量。",
  "量比口径：全天收盘数据，无开盘时段放大效应，故 ≥3 即真实放量。",
 ],
 "sectors_html": (
  "<ul>"
  "<li><strong>大盘：</strong>TSX 收 35,298.12（-0.45%），盘中一度创近三周新高后被科技/矿业拖回；TSXV -1.1% 至 760.14。加元 70.19 美分（-0.17）。美股：纳指 -1.5%、标普 -1.0%、道指 -0.7%——Nvidia 因内控「重大缺陷」延迟 10-Q 再跌 5.7%、Tesla 与 SpaceX 终止合并谈判暴跌 10.4%、Bernstein 下调 Micron 引发存储芯片股集体重挫。WTI $81.29（-$1.86）、黄金 $3,801.9（+$18.6）。本周焦点：周三 BoC、周三/四 Fed 利率决议。</li>"
  "<li><strong>跌幅榜主线一：Eupraxia -59.1% 领跌</strong>（$3.63，量比 16.0 🔥）——盘前公布 EP-104GI 嗜酸性食管炎 Phase 2b RESOLVE 中期数据：120mg 组主要终点 EoEHSS 分级/分期达统计显著（p=0.025/0.041），但 160mg 高剂量组多项指标未优于安慰剂（PEC 嗜酸粒细胞计数 24 周 +3% vs 120mg -46%，内镜恶化率 80%）、安慰剂应答率高达 39%、24 周仅 73 例，市场解读为剂量反应不一致、数据偏弱；纳斯达克母股同步 -59%。</li>"
  "<li><strong>跌幅榜主线二：AI/半导体链经 CDR 传导（30 席中 15 席 CDR + CLS/HPS/VNP/ELVA 本土算力与电力链）。</strong>SanDisk CDR -11.2%（Bernstein 下调 Micron 至 Market Perform、目标价 $1,300→$760，警告 NAND/DRAM 价格 6–12 个月内见顶，中国云厂商需求因出口管制收紧而转弱；SNDK 美股 -11.4%、MU -7.6%、WDC -6.1%）、Micron CDR -6.7%、Western Digital CDR -5.3%；Tesla CDR -10.3%（Tesla-SpaceX 合并谈判因估值分歧终止，Kalshi 合并合约归零，美股 -10.4% 至 $368.12，成交 7,280 万股为均量两倍）；NVIDIA CDR -5.8%（10-Q 延迟至周三、董事会被股东起诉、Mellanox「秘密协议」，美股 -5.7% 收 $130.87；CDR 成交 746 万股、量比 2.7）；Vertiv -8.7%、CrowdStrike -8.2%、Anthropic -8.1%、Nebius -8.1%、Cerebras -6.9%（量比 2.4）、GE Vernova -6.8%、Dell -6.0%、Super Micro -6.0%、CoreWeave -5.7%、Fortinet -5.7%（上周 Scotiabank 升级后两日 +20% 回吐，量比 2.2）、Bloom Energy CDR -9.3%（美股 BE -9.5%，Jefferies 12/1 已指「难以验证结构性需求」，SpaceX Starbase 4.3GW 项目预期随 Tesla-SpaceX 消息降温）。本土：Celestica -7.8%（$269.23，连续第二日重挫、再创阶段新低）、Hammond Power -6.1%、5N Plus -6.0%、Electrovaya -6.2%、ATS -5.8%。</li>"
  "<li><strong>跌幅榜主线三：Methanex -6.8%（$88.25）</strong>——Scotiabank 分析师 Ben Isaacson 下调至 Sector Perform、目标价 $80→$70，称中东战事推动的甲醇涨价已充分反映、中东停产产能一旦恢复将快速压低甲醇价格，「战术性获利了结」；Wellington 三季度减持 24% 加码卖压。其他：Abaxx -10.2%（商品交易所/金融科技，无当日公告，延续 5 月以来跌势）、Sigma Lithium -9.0%（$5.68，锂价疲软，52 周跌 57%）、Vecima -7.2%（量比 2.4，成交仅 1.5 万股的小盘品种）、Tilray -7.1%、Trilogy Metals -6.6%、Zedcor -5.6%、Goldgroup -5.5%（上周五 +9% 回吐）、Orogen -5.4%、Canada Goose -5.3%、Lululemon CDR -5.7%（Spruce Point 看空消费的余波+美股 LULU 下跌）。基本金属拖累 TSX 材料分类 -1.1%。</li>"
  "<li><strong>涨幅榜主线一：防御性板块 + 加密反弹。</strong>Coinbase CDR +7.7%（榜首，比特币从周六 $40,810 低点反弹 19% 重回 $48,000 上方、NSA 后量子加密恐慌缓和，Musk 称「比特币还有很多时间」；美股 COIN +7.75% 为标普涨幅第一）。电信/有线集体走强（TSX 电信分类 +0.4%，少数上涨板块之一）：Cogeco Inc +4.5%、Cogeco Communications +3.9%（National Bank 分析师 Adam Shine 升级至 Outperform、目标价 $53→$60，理由为 Cogeco 持有约 $6 亿频谱资产被低估、具并购标的价值，7.4% 股息率提供等待补偿）、Quebecor +3.0%、Telesat +4.3%。Brookfield Infrastructure +2.9%（公用事业分类 +0.4%）。</li>"
  "<li><strong>涨幅榜主线二：Shopify +4.0%（$209.63）逆科技板块上涨</strong>——Meta 当日在欧盟上线 Muse 个人 AI 代理，Muse 内置 Shop Pay 结账（9 月合作协议），每个新市场即 Shopify 商户新渠道；美股 SHOP 早盘一度 +9.7%，Meta CDR +3.9% 同步受益（美股 META +4.5%）。Groupe Dynamite +7.5%（$59.18，量比 2.5）：明日（12/8）公布 Q3 业绩，Spruce Point 11/17 做空报告后股价跌至 $44 区间、上周四再跌 9%，今日为业绩前空头回补/抢跑，无当日公告。Auxly +4.4%、Disney CDR +2.3%。</li>"
  "<li><strong>涨幅榜主线三：黄金/贵金属补涨但量能平淡。</strong>金价 $3,802（+0.5%）但 TSX 黄金分类 -1.0%，上榜金矿股以中小盘为主：Goldsky +3.9%、PDI Gold +3.6%、Mako +3.3%、Cerrado +3.1%、Liberty Gold +2.9%、Gold X2 +2.9%、DPM Metals +2.3%、Centerra +2.3%、Endeavour Silver +2.2%、Discovery Mining +2.1%、Fortuna +2.0%、Silvercorp +1.9%；LunR Royalties +4.1%。铜：NorthIsle +3.6%、Ivanhoe +2.9%、Fireweed +2.4%。油气逆油价（WTI -2.2%）上涨：InPlay Oil +3.2%（量比 3.1 ⚠️）、Kolibri +3.5%。其他：Quantum eMotion +4.9%（量子概念上周五 -19% 后反弹，量比 2.6）、Doman Building Materials +2.3%（量比 2.9，CEO Amar Doman 12 月起启动以全部税后基本工资买入股票的 ASPP 计划）、Mullen +2.1%（上周五 -14% 后技术反弹）、Cargojet +1.9%、Descartes +2.1%。</li>"
  "</ul>"),
 "anomalies_html": (
  "<ul>"
  "<li>🔥 <strong>EPRX.TO 量比 16.0</strong>（-59.1%，143.4 万股 vs 日均 9.0 万）：Eupraxia Pharmaceuticals，Phase 2b RESOLVE 中期数据「达标但不够好」——仅 120mg 低剂量组主要终点显著（p=0.025/0.041），160mg 组嗜酸粒细胞计数与内镜指标反而不及安慰剂，缺乏剂量反应关系；样本量小（24 周 73 例）、安慰剂应答高（39%）。市值从 $5 亿腰斩至 $2.1 亿，美股母股同步 -59%、成交放大数十倍。11 月刚建 ATM 增发计划，低位融资压力加剧。</li>"
  "<li>⚠️ <strong>IPO.TO 量比 3.1</strong>（+3.2%，30.8 万股 vs 日均 10.0 万）：InPlay Oil（阿省轻油，市值 $4.9 亿），WTI -2.2% 下逆势放量上涨，无当日公告；12/15 为 $0.09 月度股息除息日（年化 6.3%），11 月 Q3 业绩给出 2027 年每股原油产量 +15% 指引，近期持续获资金追捧。</li>"
  "<li>接近阈值（2.2–2.9）：<strong>DBM.TO</strong> 2.9（+2.3%，Doman 建材分销，CEO 12 月起全薪买股 ASPP 启动、买盘预期）、<strong>NVDA.TO</strong> 2.7（-5.8%，746 万股——加拿大 CDR 市场单日最大成交额品种，10-Q 延迟+股东诉讼）、<strong>QNC.V</strong> 2.6（+4.9%，量子概念上周五 -19% 后反弹，144 万股）、<strong>GRGD.TO</strong> 2.5（+7.5%，明日业绩前空头回补）、<strong>VCM.TO</strong> 2.4（-7.2%，1.5 万股 vs 日均 6,500，极低流动性小盘，参考性弱）、<strong>CBRS.TO</strong> 2.4（-6.9%，Cerebras CDR 新挂牌基数小）、<strong>TSLA.TO</strong> 2.2（-10.3%，194 万股，SpaceX 合并告吹）、<strong>FTNT.TO</strong> 2.2（-5.7%，上周两日 +20% 后回吐）。</li>"
  "<li>全天口径说明：今日 60 只中量比 ≥3 仅 2 只，放量高度集中在 Eupraxia 单一事件；AI/半导体 CDR 虽普跌 6–11% 但量比多在 0.9–1.7，属跟随母股的被动下跌。被剔除的 NTLX.V（量比 11，2.6 万股）为微盘股噪音，不计入异常。</li>"
  "</ul>"),
 "digest": "Eupraxia Phase 2b 数据不及预期暴跌 59%（量比 16 🔥）；Tesla CDR -10%（SpaceX 合并告吹）、SanDisk/Micron CDR -11%/-7%（Bernstein 看顶存储价格）、NVDA CDR -6%（10-Q 延迟）、Methanex -7%（Scotiabank 下调）；Coinbase CDR +7.7% 领涨、Shopify +4%（Meta Muse 欧盟上线）、Cogeco 升级 +4%、电信防御抬头。TSX -0.45%。",
}
json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", OUT, len(G), len(L))
for r in G + L: print(r)
