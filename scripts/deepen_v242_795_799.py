#!/usr/bin/env python3
"""Trace military successions, frontier settlement and urban markets in 795–799."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (241, 242)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "people", "events", "objects", "articles", "reignContexts")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        field = "person" if table == "articles" else "id"
        row = {field: identifier}
        data[table].append(row)
        tables[table][identifier] = row
    tables[table][identifier].update(fields)
    return tables[table][identifier]


def extend(row, field, values):
    row[field] = list(dict.fromkeys(row.get(field, []) + values))


def eid(key):
    return key[1:] if key.startswith("@") else "v268_" + key


refs = dict(de="v43t_jts13", chron="v267_t235", prev="v267_t234", early="v266_t233",
            yang="v266_yang", nanzhao="v267_nanzhao", wei="v265_wei")
for key, title, url, note in [
    ("dong", "《旧唐书》卷一百四十五·董晋、陆长源、刘全谅等传",
     "https://zh.wikisource.org/zh-hans/舊唐書/卷145#董晋",
     "记宣武诸任节度使及汴州军变，并载董晋、陆长源与刘全谅的早年经历。"),
    ("zhaosheng", "《旧唐书》卷一百四十四·杨朝晟传",
     "https://zh.wikisource.org/zh-hans/舊唐書/卷144#杨朝晟",
     "记杨朝晟由朔方从军、驻木波、领邠宁及筑城。叙方渠得水时带有祥瑞色彩。"),
    ("wu", "《旧唐书》卷一百八十三·吴溆附吴凑传",
     "https://www.shidianguji.com/book/LS0016/chapter/LS0016_889",
     "记德宗生母之弟吴凑的官历、宫市进言，以及减省京师杂役的意见。"),
    ("xingzhuang", "韩愈《赠太傅董公行状》",
     "https://zh.wikisource.org/zh-hans/贈太傅董公行狀",
     "董晋故吏韩愈为议谥、史馆记录所作，保存多项履历和就镇细节，文中也有褒扬。"),
    ("debate", "韩愈《争臣论》",
     "https://zh.wikisource.org/zh-hans/爭臣論",
     "以阳城为例讨论谏官的职责。宜与史传所载后来伏阁进谏分读。"),
    ("coal", "白居易《卖炭翁》",
     "https://zh.wikisource.org/zh-hans/賣炭翁",
     "诗题下注‘苦宫市也’。诗作在德宗之后写成，以人物和场景呈现宫市的强买。"),
    ("exam", "《资治通鉴考异》卷十九",
     "https://zh.wikisource.org/zh-hans/資治通鑑考異/卷19",
     "记《通鉴》修纂时对盐州和方渠筑城、阳城赴道州等编年的取舍。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


de, yang, han, lu, pei = "t_dezong", "t_yangcheng", "t_hanyu", "t_luzhi", "t_peiyanling"
wei, yi, ma, xuan, zhang = "t_weigao", "t_yimouxun", "t_masui", "t_liuxuanzuo", "t_zhangjianfeng"
dong, chang, zhao, wu, quan = "t_dongjin", "t_luchangyuan", "t_yangzhaosheng", "t_wucou", "t_liuquanliang"
road, grain, treasury = "v265_obj_sanmen_road", "v267_obj_frontier_grain", "v264_obj_treasury"
oath, six = "v267_obj_diancang_oath", "v262_obj_luzhi"
report, well, market, debate = (eid("obj_" + k) for k in ("dong_report", "fangqu_well", "market", "debate"))

profiles = [
    (dong, "董晋", "从朝廷议政到宣武换帅时入汴安军",
     "明经出身，历仕肃宗、代宗、德宗。贞元五年与窦参入相，后来出任东都留守。796年宣武主帅李万荣病重，董晋奉命率少量随员赴汴州接任。",
     "韩愈曾在董晋幕府任职，所撰行状可同两《唐书》及编年史对照。", "dong xingzhuang chron early"),
    (chang, "陆长源", "由转运副使到宣武行军司马，继任时死于军变",
     "曾在韩滉主管江淮转运时任副使，后任汝州刺史。796年辅佐董晋，董晋去世后暂领宣武。军中为整顿军纪与丧服折给等事积怨，起兵杀陆长源。",
     "董晋在任时的幕府分工与董晋去世后的短暂交接是两个阶段。", "dong chron xingzhuang"),
    (zhao, "杨朝晟", "朔方军出身，领邠宁后分兵筑城",
     "早年从朔方军，曾随军参加泾州和徐州方向战事，随后守木波。796年继镇邠宁，次年调本镇兵修方渠、合道、木波，之后又筑马岭。",
     "晟读 shèng。史书对方渠获得水源的过程有不同叙述。", "zhaosheng chron prev"),
    (wu, "吴凑", "德宗的舅父，任京兆尹时奏议宫市与杂役",
     "曾任福建观察使、陕虢观察使。朝廷一度拟派他接掌宣武，未成。贞元十四年任京兆尹，建议在保证宫廷物资供应的同时，把采购交回府县。",
     "这里的宫市指宫中派人到市面购取物品的做法。建言及其执行情况可分读纪传和编年史。", "wu early prev chron"),
    (quan, "刘全谅", "本名刘逸准，从宋州入汴平定799年军乱",
     "随刘玄佐在宣武效力，后来任宋州刺史。董晋死后汴州起兵杀陆长源，监军与诸将从宋州召他入汴。他继领宣武，获赐名全谅。",
     "《旧唐书》本传在卒月上与《通鉴》不同。此处依《通鉴》分列春天接任和秋天去世。", "dong prev chron"),
]
for pid, name, call, summary, note, keys in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None, kind="人物",
        dynasty="tang", era="唐德宗贞元年间", temple="", reign="", sources=evidence(keys))

topics = [
    (report, "韩愈《赠太傅董公行状》", "董晋赴汴州，为什么只带十余名随员", [dong, han, chang],
     "行状写给谁读\n\n董晋死后，曾在其幕中任职的韩愈撰写行状，陈述官历和行事，以供议谥并请史馆编录。记有行程、家世和幕府官员，也包含颂扬及当时人视为祥瑞的内容。\n\n汴州城外的一次接任\n\n朝廷拟任吴凑未成，随后刘士宁被逐、李万荣病重，宣武多次争夺继任。董晋奉诏到任，郑州无人迎接仍继续前行，快到汴州时邓惟恭才出来接候。此前由邓暂掌军政，董晋入城后并未立刻更换他。\n\n行状如何解释董晋任内的安定\n\n韩愈强调董晋撤去过去武装守卫官署的亲兵，让军府恢复日常秩序。正史又记几个月后邓惟恭谋变，董晋治罪；董晋死后，陆长源接办军务又遭军乱。数条材料可对读，以理解缓和接任与改造军镇需要不同时间。",
     "行状由旧属撰写，军中异议须参考《旧唐书》和《资治通鉴》。", "xingzhuang dong chron"),
    (well, "方渠故井与边地筑城", "开挖旧井如何影响三座边城的驻防", [zhao, de],
     "为什么不用外镇兵\n\n盐州工事曾动员多镇。杨朝晟此时主张由邠宁本镇兵先行，缩短准备时间，避免消息传开后吐蕃集结。方渠、合道、木波是路口和驻守要处，三个工地分别开工。\n\n方渠饮水有两种说法\n\n《通鉴》载孟子周认为旧日方渠聚落有人居住，应有旧井，掘浚后得水。《旧唐书》记青蛇引出泉水并上报立祠，带有祥瑞叙事。古籍共同说军队在方渠得到水源，具体经过有分歧。\n\n城成以后仍需物资\n\n《通鉴》还记方案考虑留兵、草料和之后补运刍粮。水源影响能否动工与屯住；长期驻守另需通畅的运输和补给。这是读同一则筑城故事时容易被略过的另一半。",
     "这是古籍中的水源和工事记载。遗井的位置及遗存现状没有据这两篇史料确定。", "chron zhaosheng prev"),
    (market, "《卖炭翁》与长安宫市", "货物被压价以后，送货和费用怎样又落到商贩身上", [wu, zhang, de],
     "市面上的宫廷采购\n\n德宗后期宫中让宦官在京师市面采购。《通鉴》记有人估低货价，给布帛折偿，并向商贩加索入门及搬运费用。一些卖家听说采买使者到了便关门避开。\n\n诗中的卖炭人\n\n白居易把宫市写成一位卖炭老人的遭遇：他烧炭、冒雪运进城，货被宫使拉走，只得少量绢绫。诗写于之后，藉人物、衣食与对价表现制度造成的困境；不宜把它与史书中驾驴负柴者的个案合为一人。\n\n朝廷里有人怎样提议\n\n张建封入朝时奏说宫市，京兆尹吴凑后来建议由府县负责供给，或改选年高谨慎的宫官承办。意见集中在谁核价、谁监督，能否使交易不再依赖采买人员的临时声称。",
     "白居易《卖炭翁》是文学见证；贞元宫市及相关进谏见《资治通鉴》与《旧唐书》。", "coal chron wu"),
    (debate, "韩愈《争臣论》", "知道有弊而迟迟不说，谏官是否尽了职", [han, yang, lu],
     "批评指向什么\n\n韩愈以担任谏议大夫的阳城为例，认为处在谏官之位就有进言责任。一个人在乡里有名望，进入朝廷后的职责另有衡量。文章用问答展开，重心在职位和责任。\n\n后来有过怎样的进谏\n\n陆贽等外贬后，阳城会同其他谏官到延英门前申辩，后改任国子司业。两件事同《争臣论》的批评应分别读，不宜把韩愈的文章解释成对后来伏阁的评论。\n\n如何读立论文字\n\n论说文为说明道理选择事例，史书也会在数年经历中取舍。此篇与阳城传记可以并读，讨论不同场合如何考验官员的判断和担当。",
     "《争臣论》写作不系到某一日。阳城伏阁谏与转国子司业见《资治通鉴》。", "debate yang chron"),
]
for oid, title, subtitle, people, body, note, keys in topics:
    put("objects", oid, title=title, subtitle=subtitle, image=None, symbol="doc.text", people=people,
        dynasties=["tang"], body=body, note=note, sources=evidence(keys))

rows = [
    ("formal_commands", 795, "贞元十一年五月（795）", "政治", "李万荣、王虔休由留后正式授节",
     "朝廷任宣武留后李万荣、昭义留后王虔休为节度使。两人在各自军镇已经权掌事务，至此取得正式任命。",
     "留后可以先维持军府运行。就这两次交接而言，取得军镇实际控制与得到朝命之间均有时间差。", {de:"正式任命两镇节度使"}, "chron dong", [report]),
    ("hedong_seal", 795, "贞元十一年五月（795）", "政治", "李说接掌河东，监军王定远获铸印",
     "李自良去世后，监军王定远请以行军司马李说知留后。李说接任以后请求为王定远铸监军印，朝廷同意。",
     "《通鉴》在这里特记监军有印由此开始。印信使某一职任有了更明确的用印形式，后来两人在军政上发生冲突。", {de:"认可李说暂领河东并许铸监军印"}, "chron de", []),
    ("school", 795, "贞元十一年七月（795）", "文化", "阳城由谏官改任国子司业",
     "阳城曾同诸谏官为陆贽等申辩，后来转任国子司业，参与国子监教学事务。韩愈较早以阳城为例，在《争臣论》中追问谏官何时应进言。",
     "较早的论说、伏阁进谏、转任和后来对学生的处置有各自的背景。", {yang:"由谏议大夫转任学官", han:"此前以阳城为例讨论谏官职责", lu:"此前遭贬，阳城曾申辩", de:"在位时调整阳城职任"}, "chron yang debate", [debate]),
    ("hedong_false", 795, "贞元十一年秋（795）", "军事", "王定远争夺河东军政，军将识破假敕",
     "王定远与李说因更换将领等事冲突。王试图以一箱文书声称朝廷命李说赴京，另令李景略掌事。马良辅查看后发现文书是王自己的敕与告身，招呼诸将勿受。",
     "监军获印与伪称朝命是两件事。军中查认文书是此次争夺失败的直接一环。", {de:"在位时河东节度与监军发生排斥"}, "chron de", []),
    ("mingzhou_move", 796, "贞元十二年正月（796）", "社会", "洺州冲突后，军士与家属奔魏州",
     "昭义内部的争斗持续到新年，元谊、石定蕃带士兵和家眷离开洺州，投奔魏州。朝廷让魏博节度使田绪安抚。",
     "军队移动也带走眷属，需要到另一军镇重新安置。史书所载人数只能作规模参考。", {de:"令田绪安抚来奔的部众"}, "chron de", []),
    ("salt_to_binning", 796, "贞元十二年五月（796）", "军事", "张献甫去世，杨朝晟接领邠宁",
     "邠宁节度使张献甫去世，监军杨明议请都虞候杨朝晟权知留后。朝廷随后正式授杨朝晟节度使。",
     "杨朝晟此前曾在修盐州时分兵守木波。从守一处堡寨到调用全镇兵员，他的职责发生变化。", {zhao:"因张献甫去世主持邠宁，随后获正式任命", de:"任杨朝晟为节度使"}, "chron zhaosheng", [well]),
    ("incoming_gifts", 796, "贞元十二年夏（796）", "经济", "地方进奉增多，常赋、吏禄也可能被挪作供献",
     "宣歙观察使刘赞去世后，掌留务的严绶以府库财物进奉，获召入朝。《通鉴》还列举其他州镇有按月、按日贡献的作法。",
     "进奉号称额外所得，史书称有的取自常赋、加征或扣减吏禄。不同地区的进奉来源不可一概而论。", {de:"在位时地方以进奉供奉宫中", wei:"西川有定期进奉的记载"}, "chron de wei", [treasury]),
    ("li_nai", 796, "贞元十二年夏秋（796）", "军事", "李万荣病重，宣武将领扣押其子李乃",
     "朝廷命刘沐任行军司马。李万荣之子李乃斥逐部分将领，军中有人杀害军府人员。都虞候邓惟恭与监军俱文珍扣押李乃，送往京师。",
     "李乃虽为兵马使，却未继任其父。军中各方的争斗与唐廷任董晋先后相接。", {de:"派使宣慰并另议主帅", dong:"危机后受命接任"}, "chron dong xingzhuang", [report]),
    ("dong_arrives", 796, "贞元十二年七月（796）", "政治", "董晋轻装赴任，宣武暂缓换帅冲突",
     "东都留守董晋获任宣武节度使，仅带十余随员赴汴州。邓惟恭最初不遣人迎接，待董晋近城才率将出迎，入城后董晋仍委他管军。",
     "减少卫兵和继续任用邓惟恭，使交接没有立即变成武力冲突。随后军府仍另有整顿与人事变动。", {dong:"奉诏赴汴，暂留邓惟恭主持军政", de:"由东都调董晋到宣武"}, "chron dong xingzhuang", [report, road]),
    ("lu_joins", 796, "贞元十二年八月（796）", "政治", "陆长源入宣武为行军司马，董晋掌最后裁决",
     "唐廷从汝州调陆长源入宣武辅佐董晋。陆多次拟更张旧事，董晋有时让他先办文案，等手续齐备又暂止。",
     "此前陆长源曾在江淮管理转运。眼下他办理的是军府规制，与全镇主帅的最终决定有区别。", {chang:"由汝州入宣武辅佐", dong:"主镇并裁决更张措施", de:"任陆长源辅佐董晋"}, "chron dong xingzhuang", [report]),
    ("fengzhou_supply", 796, "贞元十二年九月（796）", "经济", "李景略赴丰州，整顿边镇储备",
     "李景略从河东行军司马调赴丰州都防御使。当地寒冷，耕种条件有限。《通鉴》称两年后储备较前充实。",
     "丰州地近北方边路。任命为贞元十二年，整顿成效是编年史所载的后来情况。", {de:"任李景略镇守丰州"}, "chron de", [grain]),
    ("pei_dies", 796, "贞元十二年九月（796）", "经济", "裴延龄去世，贞元度支争论告一段落",
     "仍判度支的户部尚书裴延龄去世。史书特记当时朝中评价与德宗对他的态度截然不同。",
     "裴曾上奏设别库，陆贽与太府官员曾请查账。人事结束无法反证原有的库藏账目，具体争点仍须看奏议和史传。", {pei:"去世前仍掌度支", de:"在位时裴延龄去世", lu:"此前对度支账目进言"}, "chron prev", [six]),
    ("deng_plot", 796, "贞元十二年十一月（796）", "军事", "邓惟恭谋变，董晋拘送京师",
     "先前在宣武权掌军务的邓惟恭私下联合军士，图谋作乱。董晋捕其党、械送邓惟恭。朝廷免邓死罪，令往汀州安置。",
     "董晋先保留邓的军中职务，得知谋变后才处置，一前一后反映接任与稳定军府的不同考虑。", {dong:"查出谋变并送邓赴京", de:"下令免死并安置汀州"}, "chron dong", [report]),
    ("three_forts", 797, "贞元十三年二月至三月（797）", "军事", "杨朝晟分兵筑方渠、合道、木波",
     "杨朝晟提出只调所部，让三处同时施工。按《通鉴》，二月分兵开工，三月城成，后在马岭再筑城。",
     "新城能否驻军，还要考虑水井和草粮补运。《通鉴考异》引用《邠志》贞元十三年载事作为编年依据。", {zhao:"以邠宁本镇兵分修三城", de:"批准本镇用兵修城"}, "chron zhaosheng prev exam", [well, grain]),
    ("fangqu_water", 797, "贞元十三年二月至三月（797）", "社会", "方渠筑城求水，史书留下两种叙述",
     "方渠工地缺水。《通鉴》称孟子周按旧聚落推知应有井，浚井后得水。《旧唐书》称先见青蛇而后发现泉水，上报并获诏立祠。",
     "两书记的水源取得过程不同，呈现筑城中的实际用水问题和唐代传记中的祥瑞叙事。", {zhao:"驻军筑城的主将", de:"在位时组织方渠等边城工程"}, "chron zhaosheng", [well]),
    ("taideng_defense", 797, "贞元十三年六月（797）", "军事", "韦皋奏报巂州守军于台登击退吐蕃",
     "吐蕃军进入剑南方向，巂州刺史曹高仕在台登城下交战。西川节度使韦皋向朝廷奏报战果。",
     "点苍盟誓使唐与南诏恢复往来，巂州等地仍有驻军和交锋。战报可同此前台登谷一战区别阅读。", {wei:"奏报巂州守军战果", de:"收到边地军报"}, "chron wei", [oath]),
    ("marriage_ritual", 797, "贞元十三年八月（797）", "文化", "义章公主下嫁，朝臣争论婚礼与服丧",
     "张茂宗原定与义章公主成婚，母亲去世后，朝廷依其母遗表仍准完婚。左拾遗蒋乂和太常博士等认为服丧期间婚礼不合礼制，德宗仍命举行。",
     "争议在于平日家礼、皇室婚礼和奉诏起复能否使用同一套例外。史书记载的朝议留下了相反立场。", {de:"准张茂宗依遗表成婚，未从群臣进谏"}, "chron de", []),
    ("wushao_canal", 797, "贞元十三年十月（797）", "经济", "淮西开刀沟入汝，受朝廷责问后停工",
     "吴少诚在淮西自行开刀沟通向汝水。中使传命停工无效后，唐廷又派兵部郎中卢群诘问，吴少诚这才罢役。",
     "吴少诚称开水道有益于民，卢群追问地方能否绕过朝命。史书没有足够记载说明新沟预期受益人户。", {de:"两次遣使要求停工"}, "chron de", []),
    ("zhang_market", 797, "贞元十三年十二月（797—798）", "社会", "张建封入朝，奏说长安宫市强买",
     "张建封入朝向德宗说明宫市之弊。《通鉴》记宫中派人购货时压低价格，改以旧衣或布帛抵钱，有时还向卖者索取搬运等费用。",
     "本条日期属于奏议，所叙商贩遭遇发生在不同时间。度支官苏弁为制度辩护，唐廷未因此改行。", {zhang:"以徐州节度使入朝奏陈宫市", de:"令度支官回答，未改采买办法"}, "chron wu coal", [market]),
    ("jingshi_drought", 798, "贞元十四年春夏（798）", "社会", "京兆春夏旱，谷价上涨并出现人口流亡",
     "《旧唐书》记关中一带春夏旱，粮价上涨，有居民出走；京兆行政受到朝廷责问，吴凑获任京兆尹。",
     "这次灾情也构成吴凑奏减杂役、论宫市的背景。史传没有留下足以重建各县灾情的数字。", {wu:"在灾年接掌京兆府", de:"任吴凑为京兆尹"}, "wu chron", [market]),
    ("changwu", 798, "贞元十四年闰五月（798）", "军事", "长武驻军拒迁夏州，高崇文平乱",
     "韩全义获授夏、绥、银、宥节度使，奉诏带兵从长武赴镇。士卒因盛夏迁防及夏州地瘠不愿启行，起乱杀将。高崇文平乱，随后获命领长武部队。",
     "朝廷调兵与基层戍卒的预期并不总相合。调防地点、季节和驻地条件同时进入这次冲突。", {de:"调驻军赴夏州，又命高崇文管长武兵"}, "chron de", [grain]),
    ("shence", 798, "贞元十四年八月（798）", "政治", "新设左右神策统军，部分边军遥隶神策",
     "唐廷设置左、右神策统军。边地将领因禁军部队所受供应较厚，多请所部列为神策行营，由京师的神策中尉统领。",
     "遥隶改变军籍和上级关系，部队可继续驻在原地。军队规模是史籍估计，应同实际驻防分开理解。", {de:"在位时增设神策统军"}, "chron de", []),
    ("wu_market", 798, "贞元十四年八月（798）", "社会", "吴凑请将宫市采购交回京兆府县",
     "京兆尹吴凑屡奏采购压价扰民，请由府县供应宫中所需，也提出改选谨慎宫官承办的办法。宦官把进言与两名金吾官联系起来，二人遭流放。",
     "吴凑同时进言省减杂供手力资课。按不同史籍，不宜把朝廷对若干事项的答复理解成全面废止宫市。", {wu:"提出由府县管理采购等方案", de:"听取吴凑奏议"}, "chron wu", [market]),
    ("yang_daozhou", 798, "贞元十四年九月（798）", "社会", "阳城因送太学生薛约别京，出任道州刺史",
     "薛约因言事迁连州，曾为其师的阳城到郊外送别，德宗以为袒护罪人，将阳城降任道州刺史。",
     "史书接着记阳城在道州因赋税未达额受到督责。学生去处为连州，阳城任官在道州。", {yang:"送学生后转任道州", de:"以送别被贬学生为由调整阳城职务"}, "chron yang", [debate, six]),
    ("dong_dies", 799, "贞元十五年二月（799）", "政治", "董晋卒于宣武任上，陆长源暂领军务",
     "董晋去世，陆长源以行军司马主持留后。韩愈在行状中写董晋病中曾请求朝廷及早议定后任，未获允。",
     "病中请示出自旧属写的行状。陆长源暂领和随后朝廷正式授节应分别看。", {dong:"任上去世", chang:"以行军司马权掌军府", han:"撰行状记临终请求", de:"在位时宣武再次交接"}, "chron dong xingzhuang", [report]),
    ("mourning_cloth", 799, "贞元十五年二月（799）", "经济", "宣武丧服料以盐折给，争议引发军变",
     "董晋死后，旧例给士卒布帛制作丧服。陆长源与判官孟叔度改为折给。布被低估、盐被高估，每人收到的盐所值远低于军士原来预期，军中起兵杀二人。",
     "史书同时提到裁抑军纪、士卒赏赐和幕僚与兵士长期不和。折给是眼前争点，可与地方和籴以他物折价互相参读。", {chang:"负责交接并处理丧服给付，后遇害", dong:"去世后触发军府服丧例", de:"任命抵达前后宣武再乱"}, "chron dong xingzhuang", [report, "v266_obj_he_di"]),
    ("quanliang_command", 799, "贞元十五年春（799）", "政治", "刘逸准从宋州入汴平乱，授节并赐名",
     "汴州军变后，监军俱文珍等召宋州刺史刘逸准入城，军中随后安定。唐廷授他宣武节度使，赐名全谅。",
     "新主帅此前久在宣武任事，又在辖下宋州，得以较快接管汴州。刘逸准和刘全谅是同一人。", {quan:"从宋州赴汴平乱，获任并赐名", chang:"遇害后宣武重新择帅", de:"正式任命并赐名"}, "chron dong", [report]),
    ("nanzhao_delay", 799, "贞元十五年夏（799）", "军事", "南诏约攻吐蕃，韦皋以兵粮未集请缓",
     "异牟寻遣使联络韦皋，商议共同对吐蕃用兵。韦皋认为兵员和粮草尚未到齐，提出以后再行动。",
     "会盟提供协作渠道，是否开战仍取决于补给、驻军和各自判断。", {yi:"遣使约共同出兵", wei:"以军粮及兵力未集请缓"}, "chron nanzhao wei", [oath, grain]),
    ("xuchang_siege", 799, "贞元十五年秋（799）", "军事", "吴少诚围许州，刘昌裔守城并出击",
     "陈许节度使曲环去世后，吴少诚遣军攻陈许，又围许州。陈许营田副使刘昌裔劝主将上官涗守城，择机率兵出击解围。",
     "近年若干军镇在首长更替时发生危机。许州同时受到外军袭击，城内守备和官员更替互相影响。", {de:"在位时任上官涗领陈许，后诏诸道讨淮西"}, "chron de", []),
    ("quanliang_dies", 799, "贞元十五年九月（799）", "政治", "刘全谅去世，宣武军推韩弘领留后",
     "宣武军中推举刘玄佐的外甥韩弘继领军务，朝廷随后授节。韩弘拒绝淮西吴少诚此前向宣武提出的联合攻陈许安排。",
     "此处按《通鉴》系于贞元十五年九月；《旧唐书》刘全谅本传记作二月。春天受命、军镇入秋再易手的编排从《通鉴》。", {quan:"去世后宣武另推主帅", xuan:"旧部所怀念的前任，韩弘为其甥", de:"正式任命韩弘"}, "chron dong", [report]),
]
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", eid(key), year=date, sortYear=year, kind="历史事件", category=category, title=title,
        body=body, impact=impact, people=list(roles), peopleRoles=roles, sources=evidence(keys), objects=objects)

previous_links = [
    ("v266_new_chancellors", dong, "同窦参入中书门下议政", report, "dong xingzhuang"),
    ("v267_xuanwu", wu, "朝廷一度拟命他接掌宣武", report, "dong wu"),
    ("v267_yanzhou", zhao, "分统兵马驻守木波堡", well, "zhaosheng"),
    ("v267_xuanwu_families", quan, "任宋州刺史，收抚逃来的士卒", report, "dong prev"),
    ("v43t_palace_market", wu, "奏请由京兆府县办理宫中采购", market, "wu chron"),
]
for eid_, pid, role, oid, keys in previous_links:
    event = tables["events"][eid_]
    extend(event, "people", [pid])
    event.setdefault("peopleRoles", {})[pid] = role
    extend(event, "objects", [oid])
    extend(event, "sources", evidence(keys))

titles = {
    dong: "董晋如何接掌反复易帅的宣武军",
    chang: "陆长源从江淮转运到宣武军变",
    zhao: "杨朝晟如何让边地三城同时开工",
    wu: "吴凑怎样面对长安宫市与京兆杂役",
    quan: "刘全谅从宋州进入汴州的短任",
}
chapters = {
    dong: [
        ("明经出身，曾随使团去回纥", "董晋从明经入仕，肃宗时由上书入朝，后来也到州郡和幕府任职。代宗时，李涵护送崇徽公主赴回纥，董晋任判官。韩愈的行状记他们还交涉过拖欠的马价。办使团事务要掌握礼节、旧账及对方要求，和后来在京任职分属不同经历。", "dong xingzhuang", "@v266_new_chancellors", [de, "t_libi"]),
        ("与窦参同相时怎样分工", "贞元五年，李泌去世前向德宗荐董晋、窦参，二人同入相。窦参兼财计，能以钱粮转运事务面奏。董晋以礼学见于史传，留下过衣冠与朝仪的议论。两人同列宰相，所处理事务和面见皇帝的机会仍有差别。董晋后来以礼部尚书出政事堂。", "dong xingzhuang early", "@v266_new_chancellors @v267_luzhi_appointment", [de, "t_doucan", "t_libi"]),
        ("汴州为什么难以接管", "刘玄佐死后，本军拥立其子刘士宁，朝廷原拟任吴凑而未成。李万荣随后驱逐士宁，又在病重时面临其子争权。邓惟恭扣押李乃后实际掌军，唐廷却从东都调董晋。接任者须经过郑州进入汴州，既面对朝命，也面对已掌握城内军队的将领。", "chron prev dong", "@v267_xuanwu @v267_xuanwu_ousting li_nai", [de, wu, xuan]),
        ("少带人到城外，再把事情交下去", "董晋只带少量随员，郑州没见迎接者仍继续前行。邓惟恭近城出迎，入城后暂留协理军务。韩愈又称董晋撤去军府近旁长期设立的武装亲兵。记录明确的是接管的顺序，这有助于说明为什么朝廷任命没有在城门处立即变成武力冲突。", "xingzhuang chron dong", "dong_arrives", [de, chang]),
        ("节度使与行军司马谁作决定", "陆长源被派来辅佐董晋，拟变更多项军府旧规。董晋往往同意先拟文案，后来再暂止。原先维持军务的邓惟恭私下结人谋变，则被查办送京。对旧规则暂缓变更和对阴谋作案处置，是同一任期里两种不同的选择。", "chron dong xingzhuang", "lu_joins deng_plot", [chang, de]),
        ("由行状回看未定的交接", "董晋有病时屡请入朝，主张趁自己还在先定接任安排。旧属韩愈把这写进行状。董晋死后，陆长源暂领军务，几天内局势即变。行状称道董晋识见；若要理解宣武军变，还应对看军士待遇、丧服给付、常例和朝廷任命分别怎样改变。", "xingzhuang dong chron", "dong_dies mourning_cloth quanliang_command", [han, chang, quan]),
    ],
    chang: [
        ("由州县与幕府积累履历", "《旧唐书》记陆长源熟习典籍，历任建州、信州刺史，后来也任万年县令和汝州刺史。他前半生的官历主要见于州县、幕府和转运。这样的经历能帮助理解朝廷为何从外郡调他辅佐宣武，以及他办军务时为什么会从更动规程、严格执行着手。", "dong xingzhuang", "lu_joins", [de, dong]),
        ("在韩滉手下办理江淮转运", "韩滉领江淮转运时曾荐陆长源为转运副使。钱谷运输同仓廪、船路和地方供给有关。后来陆长源入宣武，汴州本在东西漕运通道上，但行军司马与转运副使职掌不同。两段官历都涉及行政钱粮，手中可以决定的事却并不相同。", "dong chron", "lu_joins @v267_local_grain", [dong, "t_hanhuang"]),
        ("整顿旧事时为什么先写再搁", "陆长源796年入汴，董晋起初答应几项调整，案牍写成后又令暂止。史书将两人的处事风格作对照，更具体的区别在于提议与批准由不同人负责。长源任司马时并不单独控制全镇，旧规继续维持也让军士的既有待遇没有马上改变。", "dong chron xingzhuang", "lu_joins", [dong, de]),
        ("董晋死后，职任变了吗", "董晋死后陆长源权掌军府，朝廷又下正式任命。其间他表示要用军法整顿，担忧旧例使人靠赏钱取得军府支持，因而不愿增加对军士的赏给。史书用这段争议说明服从、旧例和军府开支之间已有裂缝。正式受命不保证军中立即服从。", "dong chron", "dong_dies mourning_cloth", [dong, de]),
        ("丧服布为什么折成盐", "旧例主帅死后发布制丧服。陆长源和孟叔度改给折价，估价使军士只能得到少量盐。以物折给要先问谁定价、原来可领什么，再算实际所得。史书把怨愤与积久的军纪之争合写，可见一条看似细小的支付规则在交接期也会扩大冲突。", "dong chron", "mourning_cloth @v266_grain_purchase", [dong, de]),
        ("陆长源之后又如何选择主帅", "军变中陆长源和孟叔度遇害，监军召宋州刺史刘逸准赴汴，后者入城后乱事平息。刘逸准此前在本镇军中任职多年。朝廷确认新主帅并赐名全谅，数月后又有下一次更替。连续看三次人事变化，能辨认朝廷命令、军内推举与地方接任各自的分量。", "dong chron", "mourning_cloth quanliang_command quanliang_dies", [quan, de]),
    ],
    zhao: [
        ("从朔方军的前锋做起", "杨朝晟是夏州朔方人，早年在朔方从军。建中初随李怀光赴泾州讨刘文喜，又随军处理徐州一带李纳的进兵。昔日在具体战事中任前锋，后来在邠宁作全镇主帅，关注点增至何处设防、调哪支队伍和粮饷能否随军到达。", "zhaosheng chron", "@v267_yanzhou salt_to_binning", ["t_lihuaiguang", de]),
        ("盐州重筑时守的是木波", "793年唐廷命诸道兵互相牵制，另调军修盐州。杨朝晟在其中分兵守木波，与杜彦光守盐州城是不同任务。796年张献甫死后，朝晟先被请主持邠宁，再正式获授节度使。前次木波守备经验帮助理解他后来为何重视这条通路。", "zhaosheng prev chron", "@v267_yanzhou salt_to_binning", [de, "t_liuchang"]),
        ("本镇兵先到，三处分别开工", "德宗以旧修盐州需数镇出力，问此次三城为何可以少调兵。杨朝晟判断大规模调兵会使对方有时间先来阻截，主张用邠宁本镇兵迅速到达，分别修方渠、合道、木波。其办法依赖路程、工期和吐蕃兵到达时间，并不等于各处筑城都能采用。", "zhaosheng chron prev", "three_forts", [de, "t_liuchang"]),
        ("旧聚落如何帮助找水", "史书记方渠营地缺水。《通鉴》说判官孟子周从旧日曾有人家聚居推想此地有井，掘浚后果然得水；《旧唐书》用青蛇引泉的故事叙述得水。两说可以并读，现有材料支持水源对军队的重要性，不能据祥瑞文字认定水文过程。", "chron zhaosheng", "fangqu_water three_forts", [de, wei]),
        ("筑完城仍要调刍粮", "建筑只解决驻守地点。按照编年史所记的计划，附近草料会用完，不便长期维持大军，待敌退后还要补运粮草。陆贽此前谈边储不足，强调就近收粮和选择仓储地点。两则记载相距数年，合读能看出从施工到持续驻守实际要做哪些事。", "chron zhaosheng prev", "three_forts @v267_local_grain", [lu, de]),
        ("在马岭继续留出守备支点", "三城完成后，杨朝晟率军行至马岭，吐蕃军追来。史书对双方相持时间的叙述不同。《通鉴》又记随后修马岭。盐州、木波、方渠、马岭分别承担道路守备、兵粮到达与驻军等事务；工程不宜被概括成在同一个地点打赢一战。", "chron zhaosheng", "three_forts @v267_yanzhou", [de, wei]),
    ],
    wu: [
        ("德宗舅父如何进入地方政务", "吴凑是德宗生母章敬皇后之弟，以外戚入仕。《旧唐书》同时记录他处理军府、州县和宫廷交涉。亲属身份说明进入高位的一条途径，具体办事仍须看诏令、奏议和地方处置。其官历中福建、陕虢、京兆三地的职责变化尤其明显。", "wu early chron", "@v267_xuanwu wu_market", [de, dong]),
        ("曾被考虑派往汴州", "吴凑从福建召还后出任陕虢观察使。刘玄佐去世，德宗曾拟让吴凑代任宣武。军镇中另有一批人拥立刘士宁，朝廷转而授节，吴凑没有接掌汴州。后来董晋由东都赴宣武，则是又一次由外镇调任的实际结果，不能把两个事件合在一起。", "wu early prev chron", "@v267_xuanwu dong_arrives", [de, xuan, dong]),
        ("长安遇旱时来到京兆府", "《旧唐书》记贞元十四年春夏旱、谷贵，京兆出现流亡。吴凑接任京兆尹后负责京师行政。他面对的是城中交易、人口出走和多部门取用人力等具体事务，与此前任福建或陕虢地方长官不同。宫市在当年又因他的奏议进入朝廷讨论。", "wu chron", "jingshi_drought wu_market", [de, zhang]),
        ("请由府县采购，也给出另一办法", "吴凑向德宗说，宫内所需可以责成京兆府供应。他又说若皇帝不愿府县预闻内廷用度，可以选年长谨慎的内官办理。两项都是试图解决强买时核价与约束经办者的问题；前一案改变管辖，后一案仍保留宫廷自己选人的安排。", "wu chron", "zhang_market wu_market", [de, zhang]),
        ("宫市意见之外还有杂役", "吴凑还建议削减禁军、苑囿等处杂供的手力资课；传中另记他对厚葬征工妨农进言。采购、杂供和丧葬用工分别向居民索取不同资源。读他的几项意见，能看见京兆尹怎样在官署、宫廷和百姓之间处理钱、货与劳力。", "wu chron", "jingshi_drought wu_market", [de, lu]),
        ("读白居易如何写入普通人的成本", "《卖炭翁》以需要卖炭换衣食的人为叙述中心。吴凑传记以官府如何供货、如何约束经办者为重心。两类文字分别呈现强买发生时卖家所失和官员能够提出的办法。白居易写诗在后，不必把诗中老人等同于任何一则史书个案。", "wu chron coal", "zhang_market wu_market", [de, zhang]),
    ],
    quan: [
        ("史书先记的是刘逸准", "刘全谅本名刘逸准。其父早年从军，后赐名刘正臣。刘逸准以父勋得官，后来被刘玄佐召入军中。《旧唐书》称刘玄佐以宗侄相待，逐步升用。由宋州到汴州的经历发生在赐名以前，所以早年的史书通常仍用刘逸准。", "dong prev", "@v267_xuanwu @v267_xuanwu_families", [xuan, de]),
        ("宋州与汴州有什么联系", "刘玄佐死后，刘士宁自行改宋州刺史，以逸准代前任。过后李万荣击败作乱亲兵，有人逃往宋州，逸准予以安抚。作为同一军镇辖下的两州，汴州的变动会影响宋州驻军和接收逃兵；宋州也会在下一次汴州换帅时提供现成的人选。", "dong prev chron", "@v267_xuanwu_families quanliang_command", [xuan, chang]),
        ("董晋死后由谁先入汴", "799年董晋死后，陆长源暂掌大军。他与孟叔度在军变中先后遇害。监军俱文珍等召逸准从宋州驰往汴州，乱众随后平息。朝廷后续任命使事实上的接管获得授权。若把所有步骤都写成一次诏命，便看不出军府为什么接受他。", "dong chron", "dong_dies mourning_cloth quanliang_command", [dong, chang, de]),
        ("接任后固有矛盾没有消失", "汴州、宋州的紧张缓解后，淮西的吴少诚与陈许发生冲突。《通鉴》又记吴少诚曾与刘全谅通使，想合攻陈许。接任宣武使他必须在京师、邻镇和本镇之间再作判断。使节往返见于史料，联军在这一阶段并未按原约出动。", "chron dong", "quanliang_command xuchang_siege quanliang_dies", [de, chang]),
        ("春天任命和去世月份的出入", "《旧唐书》本传记刘全谅贞元十五年二月卒，《通鉴》则在春天记他受命，九月再记去世。古籍在月份上未完全相合，此处按编年史的连续记录叙事，并保留本传异文。这能说明唐史中的年月也需要把事件顺序和不同记载并起来判断。", "chron dong", "quanliang_command quanliang_dies", [de, dong]),
        ("韩弘进城后的一个新决定", "刘全谅死后，宣武军推举刘玄佐外甥韩弘为留后。此前淮西使者尚在馆舍，韩弘拒绝吴少诚的提议，改派兵与朝廷诸军协同攻淮西。继承了军镇职位，未必继承上一任的对外安排。刘全谅的短任正好处在这次选择的前面。", "chron dong", "quanliang_dies xuchang_siege", [de, xuan]),
    ],
    yang: [
        ("谏官转任国子司业之后", "陆贽等被贬时阳城曾在延英门前进言，随后转任国子司业。韩愈先前的《争臣论》用他的名声和谏职来谈职守。数年后，阳城又因送被迁的弟子薛约而出任道州刺史。用一篇文章或一回进谏来概括他全部经历，都容易忽略身份改变后的职责。", "chron debate yang", "school yang_daozhou @v267_zhongzhou", [han, lu, de]),
    ],
    de: [
        ("同是接任，汴州有几种走法", "从刘士宁被逐、李万荣得节，到董晋少从入汴，再到陆长源身亡与刘全谅接管，朝廷遇到不同的军内形势。预先指定行军司马、从外地选帅和事后承认留后都用过。形式上每次都有朝命，真正交接时仍要看原镇出兵、幕府人手和士卒待遇。", "chron dong xingzhuang", "formal_commands dong_arrives mourning_cloth quanliang_command", [dong, chang, quan]),
        ("买货和征力为什么同时上奏", "张建封奏宫市害民，吴凑后来又请府县经办，并建议减去部分增设的人力差费。宫中需要货，军府和苑囿需要工，承担者会在估价、运输和出力时遇到不同负担。对于一项措施获准到何种程度，要比照当时的奏议和编年记载。", "chron wu coal", "zhang_market wu_market jingshi_drought", [wu, zhang]),
    ],
}

for pid, sections in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=titles[pid], dek=person["summary"], sections=[], sources=[])
    article = tables["articles"][pid]
    prefix = f"{pid}_v268_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for number, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{number}", title=title, text=body,
                                        kind="史实与解读", people=people,
                                        events=[eid(link) for link in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for part in article["sections"] for source in part["sources"]])
    extend(person, "sources", article["sources"])

period = "贞元中后期"
relations = [
    (de, dong, "曾任宰相、后奉诏接掌宣武的外任大臣", "任命他入相并出镇汴州的皇帝", "789年入相；796年改镇宣武。", "dong chron xingzhuang"),
    (de, chang, "由汝州调到宣武军府的行军司马", "任其辅佐董晋并授宣武节度使的皇帝", "796年命其辅佐董晋，799年改任节度。", "dong chron"),
    (de, zhao, "接掌邠宁、奉准修筑三城的将领", "准由邠宁本镇出兵修三城的皇帝", "796年任节度；次年修城。", "zhaosheng chron"),
    (de, wu, "任京兆尹、奏陈宫市的舅父", "接受其京兆府奏议的外甥", "吴凑是章敬皇后之弟，任京兆尹时谏宫市。", "wu chron"),
    (de, quan, "由宋州调入宣武并获赐名的节度使", "命其节度并赐名全谅的皇帝", "799年由宋州入汴。", "chron dong"),
    (dong, chang, "奉调辅佐宣武、后暂领军务的行军司马", "在任时掌军府最终决定的上司", "陆长源先辅佐董晋，董晋卒后权领。", "chron dong"),
    (dong, han, "曾在军府任职并为其撰行状的文士", "韩愈曾经入幕任职的宣武主帅", "《赠太傅董公行状》由韩愈撰写。", "xingzhuang dong"),
    (xuan, quan, "入宣武后曾召用的宗侄", "召他进入宣武军并逐步升用的前任主帅", "刘玄佐厚遇刘逸准，后者即获赐名的刘全谅。", "dong prev"),
    (zhang, wu, "后来建议由京兆府县承办宫市的地方官", "此前入朝进言宫市的徐州节度使", "二人先后进言，职任和所提出的办法各有区别。", "chron wu"),
]
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

ctx = tables["reignContexts"][de]
extend(ctx, "events", [eid(key) for key, *_ in rows])
extend(ctx, "people", [pid for pid, *_ in profiles])
extend(ctx, "sources", evidence("chron dong zhaosheng wu xingzhuang debate coal exam"))

data["version"] = 242
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
