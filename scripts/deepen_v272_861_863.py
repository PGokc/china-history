#!/usr/bin/env python3
"""Connect early Xiantong military reports with shipping, refugees and local records."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (271, 272)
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
    return key[1:] if key.startswith("@") else "v298_" + key


refs = dict(new="v297_new", late="v51t_jts182", kang="v43t_xts148", previous="v297_next",
            yi="v297_after", annam="v267_nanzhao")
for key, title, url, note in [
    ("chron", "《资治通鉴》卷二百五十·咸通二至四年", "https://zh.wikisource.org/wiki/資治通鑑/卷250", "载安南、岭南、徐州和凉州事务，保留海路运粮建议和执行弊端。"),
    ("old", "《旧唐书》卷十九上·咸通二至四年", "https://zh.wikisource.org/wiki/舊唐書/卷19上#咸通二年", "载颍州蠲租、岭南分道诏、安南流人救恤与茶药、珠池规定。"),
    ("later_decree", "《旧唐书》卷十九上·咸通五年五月诏", "https://zh.wikisource.org/wiki/舊唐書/卷19上#咸通五年", "次年的诏书明确写到馆驿供承、淮南两浙商舟受阻与货物散失。"),
    ("liang", "《兰州大学学报》·归义军时代的吐谷浑人", "https://ygx.sxu.edu.cn/db/%E6%9C%9F%E5%88%8A/lzdxxb-shkxb/lzdx2004/0401pdf/040104.pdf#page=4", "冯培红引敦煌写本S.6342中张议潮自述861年克凉州，也考察当地吐谷浑人的活动。"),
    ("road", "中国人民大学清史研究所转载·唐末五代丝路灵州道", "https://iqh.ruc.edu.cn/old/zglsdlyj/lsdl_lzjj/xqzmddlyj/f9a2b85a24b94c7d8019f578a39ee55e.htm", "李并成辨河西与灵州间的东西通道，征引凉州奏表及驻兵后人文书。"),
    ("garrisons", "杨宝玉、吴丽娱·唐懿宗析置三节度问题考辨", "https://www.aisixiang.com/data/121840.html", "以敦煌奏表及传世史书对读凉州驻军和节度建置，区分收取、守边与后来的建制。"),
    ("fan_road", "名古屋大学云南地方史研究室·《蛮书》卷一至五", "https://toyoshi.lit.nagoya-u.ac.jp/maruha/siryo/manshu1-5.html", "按向达、木芹整理本录云南界内途程、山川江源、六诏及部族等卷。"),
    ("fan_market", "名古屋大学云南地方史研究室·《蛮书》卷六至十", "https://toyoshi.lit.nagoya-u.ac.jp/maruha/siryo/manshu6-10.html", "存城镇、土俗物产、法制和相接诸国等卷，可看竹索、牛象、采金和货物记述。"),
    ("fan_editions", "《四库全书总目》·《蛮书》提要及本文", "https://zh.wikisource.org/wiki/蠻書", "提要辨《蛮书》《云南志》题名，交代后世辑佚与脱误。"),
    ("fanchuo", "中国全民阅读网·《蛮书》与向达校注", "https://www.nationalreading.gov.cn/tshzx/202404/t20240417_843326.html", "介绍樊绰调查和向达校注，文中采用交趾在咸通四年二月初七失守的说法。"),
    ("xiao", "《旧唐书》卷一百七十二·萧俛附萧倣", "https://zh.wikisource.org/wiki/舊唐書/卷172#蕭俛", "载萧倣历官、对宫中受戒与讲经进谏，以及僖宗朝入相。"),
    ("wen", "《旧唐书》卷一百六十五·温造附温璋", "https://zh.wikisource.org/zh-hans/舊唐書/卷165#温造", "列温璋早历、徐州被逐及后来出任京兆尹。"),
    ("south", "名古屋大学云南地方史研究室·《新唐书》南诏传下篇",
     "https://toyoshi.lit.nagoya-u.ac.jp/maruha/siryo/xintangshu222b.html",
     "载丰祐、酋龙、新朝册礼争端、交趾守军和桂邕调度，也保存军数与人名异记。"),
    ("sons", "《新唐书》卷八十二·懿宗诸子",
     "https://zh.wikisource.org/wiki/新唐書/卷082#懿宗子",
     "明记魏王佾、凉王侹、蜀王佶为懿宗子，同封可与本纪对读。"),
    ("court", "《资治通鉴》卷二百四十九·大中十二年",
     "https://zh.wikisource.org/wiki/資治通鑑/卷249",
     "载给事中萧倣封还任命制书和温璋在宣歙任职。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


yi, zhang, wang, kang, jiang, du, bi, gao, ling = (
    "t_yizong", "t_zhangyichao", "t_wangshi_late", "t_kangchengxun", "t_jiangshen_tang",
    "t_dushenquan", "t_bixian_tang", "t_gaopian", "t_linghutao_tang",
)
cai, cai_jing, fan, chen, song, xiao, wen, wei, liu, zheng = (
    "t_caixi_annam", "t_caijing_tang", "t_fanchuo_tang", "t_chenpanshi", "t_songrong_tang",
    "t_xiaofang_tang", "t_wenzhang_tang", "t_weizhou_tang", "t_liutui_tang", "t_zhengyu_tang",
)
profiles = [
    (cai, "蔡袭", "由湖南观察使出任安南经略使", "咸通三年接替王宽。他主张保留部分戍兵，次年交趾城陷时身亡。", "chron new old", "蔡袭为什么坚持在安南留兵"),
    (cai_jing, "蔡京", "唐懿宗时参与划分岭南东西道", "由宣慰安抚差遣转任岭南西道节度使，主张撤回安南戍军，同年为邕州军所逐。", "chron new old", "唐代蔡京怎样从奉使走到邕州"),
    (fan, "樊绰", "安南幕僚，《蛮书》作者", "蔡袭幕中官员。现存十卷《蛮书》保存云南和邻近地区的道路、物产与制度记载，书名也作《云南志》。", "chron fan_road fan_market fan_editions fanchuo", "樊绰怎样把战地见闻写成《蛮书》"),
    (chen, "陈磻石", "提出从福建海路运粮的润州人", "《资治通鉴》在咸通四年军粮告急的叙述中记其建议。现存这段材料对其早年和后续仕履着墨很少。", "chron later_decree", "陈磻石的海运建议与商舟"),
    (song, "宋戎", "咸通四年出任行交州刺史", "交趾失守后到海门镇任职，又任经略使。七月诏书要求他与李良瑍查访抵达海门的将吏、士兵等人。", "chron old", "宋戎怎样在海门接办交州事务"),
    (xiao, "萧倣", "晚唐谏臣，僖宗初年入相", "名字亦写作萧仿。咸通三年反对把大量政务时间用于宫中佛事，早年曾封还岭南任命制书。", "xiao chron new", "萧倣如何就宫中佛事进谏"),
    (wen, "温璋", "曾任宣歙观察使、武宁军节度使", "在宣歙受命处理军镇变动，咸通三年被徐州军逐出，朝廷随后改派他往邠宁。", "wen chron new", "温璋如何在宣歙和徐州面对军变"),
    (wei, "韦宙", "岭南分道后的东道节度使", "曾任江西观察使。咸通三至四年就邕州防守、增屯和粮饷通路多次奏议。", "chron old previous", "韦宙怎样判断邕州的补给风险"),
    (liu, "刘蜕", "咸通年间的左拾遗", "在安南、河西军务紧迫时劝懿宗节制游宴，后来又就馆驿差遣与令狐滈任谏官发言。", "chron old", "左拾遗刘蜕在咸通四年说了什么"),
    (zheng, "郑愚", "任岭南西道节度使的文臣", "蔡京离镇后，编年载郑愚由桂管接任西道。邕州边事又急时，他请朝廷用武臣接办。", "chron old", "郑愚为何请朝廷另派武臣"),
]
for pid, name, call, summary, keys, _ in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=None, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=sources(keys))

liang, circuit, jiaozhi, routes, trade, registry, xuzhou, temple, farm = (
    eid("obj_" + name) for name in
    ("liang", "circuit", "jiaozhi", "routes", "trade", "manshu", "xuzhou", "ordination", "flood")
)
guides = [
    (liang, "凉州何时克复，奏报为何跨年", "敦煌写本、两部史书与河西驻防", [zhang, yi, liu],
     "liang new chron road garrisons", [
        ("861年出自哪里", "敦煌写本S.6342保存张议潮后来谈到凉州的奏文，其中回记咸通二年收凉州。这里的年份来自当事一方追述；文书写成的时点和它所回顾的战事之间有距离。"),
        ("两部史书为什么给出862和863", "《新唐书》记咸通三年三月张义潮克凉州，《资治通鉴》记咸通四年三月张义潮奏报。可以分辨其中的克复与上奏措辞，现存材料不足以证明三条是同一战役逐段传报的精确时差。"),
        ("得城之后还要回答谁来守", "奏文在谈凉州时着眼兵力、城防与东连灵州的道路。当地另有族群、军队与商旅活动。得城之后的长久驻防与往来安全，仍要借不同年代的奏文、驻兵后人文书和官书查证。"),
    ]),
    (circuit, "岭南从五管到东西道", "862年的分治、调兵和改隶", [yi, cai_jing, cai, wei, zheng],
     "old chron new", [
        ("旧有五管如何分布", "旧制有以广、桂、邕、容和安南为中心的五管。广与邕各有旧管辖范围，咸通三年五月朝廷决意以广州为东道、以邕州为西道，并调整四州归属。"),
        ("画出界线后还要配人配粮", "诏书列龚、象、藤、岩四州归西道。此后容管一度撤并，龚、象又归桂管，编年将调整联系到军食。主持东西道的官员也有更易，初任、到任和接任可按不同史料辨读。"),
        ("何时增援，何时留在邕州", "蔡袭主张留部分边戍，蔡京主张撤回，韦宙又忧虑邕州受攻切断粮道。三个方案各有朝廷决策和地方条件；从安南直至广、邕，各处需要守卫的交通节点不同。"),
    ]),
    (jiaozhi, "交趾城陷之后，安南都护府迁到哪里", "蔡袭之死、海门和行交州", [yi, cai, fan, song, kang, gao],
     "chron new old fanchuo late", [
        ("失守的月份有几种写法", "《资治通鉴》和《新唐书》把蔡袭死在安南城陷的战事系于咸通四年正月，旧纪回叙作三年冬；有关《蛮书》的整理介绍又采用四年二月初七。可确定前后有围城与失守，具体日次依材料保留。"),
        ("城陷后援军走向哪里", "编年记唐廷召还赴安南诸军，分保岭南东西道。六月废原都护府，在海门镇置行交州，令宋戎为刺史，康承训兼领相关行营。"),
        ("七月的复置是恢复哪个机构", "七月在行交州再置安南都护府，宋戎为经略使。它延续了官署和差遣，地点仍是海门一带。交州城的得失要接读高骈后来的军事行动，并保留本纪与列传的纪年区别。"),
    ]),
    (routes, "从湘江到海路，战时粮食怎样运", "陈磻石的建议、商船和舟工", [yi, chen, wei, song],
     "chron later_decree", [
        ("原来怎样送粮到岭南", "江西和湖南的运粮队要溯湘江，经澪渠及漓水一线。一连数段水路需要逆水与转运。编年在安南援军屯聚岭南一段中把这条路线与劳费、军粮不足并列。"),
        ("陈磻石提出的替代路线", "润州人陈磻石请造千斛大舟，从福建装米沿海运到广州。他估计用时不到一月，这是奏议中的预期。编年称建议获准后军食改善，通行船数和每趟时间仍需看别的记录。"),
        ("谁承担航海风险", "记事称有司以和雇之名征取商舟、把货物卸在岸边；沉舟后有押运官和舟人被拘、遭索赔粮米。次年诏书又列出商人失业、货物散失等弊端，并要求申报所运粮数、限制额外扣船。"),
    ]),
    (trade, "从溪洞到珠池，战时诏书关心哪些生计", "逃难者、茶药交易与两年税免", [yi, song, cai],
     "old new chron", [
        ("躲到哪里的人由谁查访", "七月朔诏提及部分流人寄居溪洞，部分安南将吏和士兵抵海门。诏令宋戎、李良瑍查访后量事救恤。它提供了两类去向和承办人，没有逐户去向和实领册。"),
        ("免的是什么，贸易为何要放宽", "安南遭驱劫处本户的两税、丁钱暂免两年。诏书另称当地需用岭北茶药，允许商人往来经营；前者针对受害户，后者针对跨地流通。"),
        ("廉州珠池也在这份诏里", "廉州采珠曾遭本地禁断，诏令允许百姓采取，不得阻止。同一文件把财政、救济与恢复市贸写在一起。采珠规模、捕捞者的收入以及地方奉行程度仍需另查。"),
    ]),
    (registry, "从《蛮书》读唐人眼里的南诏", "樊绰笔下的道路、桥梁、物产和成书局限", [fan, cai, yi],
     "fan_road fan_market fan_editions fanchuo chron", [
        ("书名为什么有两种", "传世书十卷，唐代目录称《蛮书》，宋代目录另载《云南志》。今人使用两名，整理本还说明传本经辑佚并留有脱误。读到疑字时可查看向达、木芹的校勘。"),
        ("为什么桥梁入了书", "卷一按行程记道路和关隘。卷二记澜沧江上有以竹索承梁、再铺竹箦与木板的桥。桥的构造可从该段读出，关于当地诸葛亮遗迹的说法应当作书中转述。"),
        ("从牲畜、货物读到什么", "卷七分记物产，有永昌及南诏诸山的麝香交易，也有水牛、驯象和采金法。这些描述让军政史之外的生产、交通可见。不同地区的材料分布不匀，书中习俗不宜外推到所有地方。"),
    ]),
    (xuzhou, "武宁军为何在862年被拆分", "温璋被逐、王式接管与州郡分合", [wen, wang, yi, kang],
     "chron new old wen", [
        ("王智兴旧部怎样影响主帅", "编年回叙武宁军有银刀等七军，长期近身轮值，其成员对主帅任免有实际影响。咸通三年七月，接田牟任职的温璋被军人驱逐。"),
        ("王式借了哪里的兵", "朝廷让在浙东作战的忠武、义成兵随王式赴徐州。编年记其到镇后处置银刀等军，又安排官健分隶各地；史书记下的死者数量仍需按来源理解。"),
        ("为什么第二年又见徐州为府", "当年敕文将徐、宿、泗、濠改作数处隶属，次年又出现撤并。后来徐泗士兵赴嶺南、庞勋起事各有后续征调和换戍问题，不能把咸通三年的处置直接等同于庞勋兵变。"),
    ]),
    (temple, "从寺院戒坛到宫中讲席", "懿宗礼佛与萧倣进谏", [yi, xiao, liu],
     "chron xiao new", [
        ("戒坛开在哪里", "咸通三年四月，编年载在长安两街四寺置戒坛，有一定的度人期限。寺院设坛有公开政令；宫中为内寺尼受戒的记述另见同一段史文。"),
        ("宫里有哪些可分的佛事", "史书还记懿宗设讲席、亲诵经文和抄录佛经，数往诸寺施与。宫内诵读、寺院度人和朝廷颁诏各有主持者，不能由一条记事推算僧尼总数。"),
        ("萧倣从哪些政务问题进言", "他建议皇帝多开延英殿听政、接见辅臣、忧民并克制赏罚。编年称皇帝嘉奖其言而未遵行。后来迎佛骨是另一次礼仪，可按年分读。"),
    ]),
    (farm, "颍州水灾怎样从县报到朝廷", "受灾、次年蠲租与七月诏的区别", [yi, song],
     "old new", [
        ("灾情落在哪些县", "旧纪记李福上奏，称颍州沈丘、汝阴、颍上等县前一年夏天大雨，田稼和屋宇被淹。他报告的水深是当时文书的尺度，不能直接作逐村水位。"),
        ("次年为何还能办蠲租", "奏报见在861年二月；旧纪称懿宗允蠲。报灾、请免和获准可以相隔数月，实际受减免的人数和金额还需县籍佐证。"),
        ("另一次免税服务于哪群人", "863年安南遭驱劫处也有诏免两税、丁钱，其原因是战事与人口流动。两项诏令可以比较对象和范围，颍州旧灾、同年多州水灾和安南军务要各按地点阅读。"),
    ]),
]
for oid, title, subtitle, people, keys, sections in guides:
    put("objects", oid, title=title, subtitle=subtitle, people=people, symbol="doc.text", image=None,
        dynasties=["tang"], body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note="", hasReadingSections=True, sources=sources(keys))


def event(key, year, month, category, title, body, impact, keys, roles, *objects):
    identifier = eid(key)
    era = {861: "咸通二年", 862: "咸通三年", 863: "咸通四年"}[year]
    roles = {yi: "在位皇帝", **roles}
    put("events", identifier, year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=list(objects), sources=sources(keys))
    extend(tables["reignContexts"][yi], "events", [identifier])


event("ying_relief", 861, "二月", "经济", "李福为颍州水灾请蠲租赋",
      "郑滑节度使李福据去年夏季灾情奏请减免，涉及沈丘、汝阴、颍上等县。懿宗允准。",
      "申请时间与受灾时间相隔数月。可从上奏追见作物、房屋被淹后，地方以何方式请求缓解税负。", "old", {}, farm)
event("wangkuan", 861, "六月", "军事", "王宽出任安南经略使",
      "编年记李鄠曾自武州收兵夺回安南，朝廷仍因他先前失守而贬责，六月改用盐州防御使王宽；新纪亦载此月。",
      "860年底先有失守，继有恢复控制与新任；这些阶段不能压成一次持续占领。", "chron new previous", {}, jiaozhi, circuit)
event("yong_falls", 861, "七至八月", "军事", "南诏军攻入邕州",
      "编年列七月，新纪列八月。编年回溯邕管裁减外道轮戍、改募当地兵的背景，又记经略使李弘源一度出奔。",
      "邕州驻兵额度与衣粮足额拨付都关系到防守。史书关于城中住户锐减的说法没有完整户籍可互核。", "chron new", {wei: "稍后节制岭南东道并关注邕州防务"}, circuit)
event("yong_residents", 861, "下半年", "社会", "邕州重设防守时，居民已经大量散去",
      "编年载南诏军离开后，李弘源返回，段文楚随后受命接任。传文说他回到城邑时所见住户少于往日。",
      "此条保存战后居民散离的记忆；贫困、逃散和死伤需具体查证，不能从一句比例换算人数。", "chron", {}, circuit, trade)
event("du_south", 861, "下半年", "政治", "杜悰建议先派吊祭使，再议南诏册命",
      "杜悰顾虑西川兵粮不足，奏请先派孟穆吊祭并说明新王名与唐庙讳的争端。编年记使者未发，南诏攻入嶲州，遣使停罢。",
      "提议派使、选定使者和实际通使应分别读。边战加剧影响了尚未实施的外交安排。", "chron annam new", {}, circuit)
event("bi_office", 861, "九月", "政治", "旧纪再载毕諴入相，蒋伸罢知政事",
      "旧纪把毕諴以判度支旧衔进同平章事与蒋伸罢知政事系于咸通二年九月。较早本纪条文与两人出镇的月年仍须各查。",
      "知政事、带相衔出镇与财计差遣是不同职务，编年又记蒋伸次年正月往河中。", "old chron previous", {bi: "旧纪此月载同平章事", jiang: "旧纪此月载罢知政事"}, "v297_obj_appointments")
event("liang_action", 861, "", "军事", "敦煌奏文回记张议潮克凉州",
      "敦煌写本S.6342保存奏文，回记咸通二年收凉州。新纪和编年分别在862年和863年另有条文。",
      "保留写本中的克复年，并将各载体的措辞列出。没有材料可直接确定为三次不同战斗。", "liang new chron road", {zhang: "奏文追述收取凉州"}, liang, "v293_obj_cave156")
event("honorific", 862, "正月", "文化", "群臣奉上睿文明圣孝德皇帝尊号",
      "旧纪、新纪和编年都把群臣上尊号系于咸通三年正月，记载的干支并不完全一致。编年及新纪记大赦。",
      "尊号礼与860年的改元分属不同年份；尊号并不另起年号。", "old new chron", {}, "v297_obj_reign_title")
event("cai_takes", 862, "二月", "军事", "蔡袭接替王宽守安南",
      "王宽告急后，前湖南观察使蔡袭接任。朝廷给他调发多道兵力，编年记南诏军一度引退。",
      "援兵来自多处。《新唐书》南诏传记两万人，与所见编年传本的数目有异。征调、到达和留戍人数各有口径。", "chron new south", {cai: "出任安南经略招讨使"}, jiaozhi, circuit)
event("cai_jing_mission", 862, "三月", "政治", "蔡京奉命宣慰荆襄以南",
      "编年记蔡京先受命制置岭南，从南方回朝奏事后，以权知太仆卿出任荆襄以南宣慰安抚使。",
      "宣慰差遣给了他观察和上奏岭南事务的机会，正式以邕州为治所的任命还在后面。", "chron", {cai_jing: "制置、宣慰"}, circuit)
event("ordinations", 862, "四月", "文化", "长安两街四寺设戒坛",
      "编年记懿宗令在长安两街四寺置戒坛，度人三七日，又介绍宫中为内寺尼设坛、开讲席的记事。",
      "三七日是所列期限。不能以坛数或天数推算全国僧尼数量。", "chron xiao", {xiao: "同一叙事中的进谏者"}, temple)
event("xiao_counsel", 862, "四月前后", "政治", "萧倣请懿宗罢宫中讲筵、勤于听政",
      "编年承着戒坛条目写吏部侍郎萧倣进谏，劝皇帝接见辅臣、关注民情并审慎赏罚。旧传亦载其疏。",
      "编年称懿宗嘉其言而未从。奏疏内容能见臣下的施政主张和困境，并不等于政策实施。", "chron xiao", {xiao: "以吏部侍郎上疏"}, temple)
event("lingnan_division", 862, "五月", "政治", "岭南分东西两道，广州和邕州各置节度",
      "旧纪保存五月分道诏，设广为东道、邕为西道，转隶龚、象、藤、岩四州；编年同记分道与其后用人。",
      "岭南旧五管此前同隶岭南节度。分道是军事行政调整，并非一切旧州县同时撤置。", "old chron", {cai_jing: "奏请分道", wei: "编年载任东道节度使"}, circuit)
event("garrison_dispute", 862, "五月后", "军事", "蔡京请撤戍兵，蔡袭请在安南留兵",
      "编年记蔡京称不必继续负担饷运，朝廷采纳退兵意见；蔡袭上奏请求留五千戍兵，未被允许。",
      "五千是留戍请求。可以把边情研判、调兵决定和因粮乏而起的后果按奏议分读。", "chron", {cai: "求留边戍", cai_jing: "主张撤回诸道戍军"}, circuit, jiaozhi)
event("wen_expelled", 862, "七月", "军事", "徐州武宁军逐节度使温璋",
      "新纪和编年均系于七月。编年称温璋初试安抚未稳，军士逐帅；朝廷改命他往邠宁，并遣王式接任。",
      "与859年前各地军变分开理解。徐州带兵主帅、银刀等军与附近援军关系各有历史。", "chron new wen", {wen: "遭军人驱逐并改镇", wang: "奉命接武宁"}, xuzhou, "v297_obj_handoff")
event("silver_sword", 862, "八月", "军事", "王式用忠武、义成兵接办徐州",
      "编年记两道兵曾从王式赴浙东，后随他到徐州。到任后王式处置银刀等军，朝廷又分配留守和转隶。",
      "史书有大规模杀戮的记述，实际人数仍待查。同一敕文还分别写了留守、分隶和逃亡者自首。", "chron old", {wang: "接管徐州并处置军队", wen: "先前被逐的节度使"}, xuzhou)
event("xuzhou_reassigned", 862, "八月", "政治", "改徐州为团练，濠州与宿泗另行分隶",
      "编年记朝廷先改徐州团练并隶兖海，令濠州归淮南，在宿州置宿泗都团练观察使，王式暂任制置。",
      "这一道行政敕与王式整军同月，但目的和执行人各有分工。863年又有徐州隶属调整。", "chron old", {wang: "受命制置徐泗濠宿"}, xuzhou)
event("cai_jing_expelled", 862, "八至九月", "军事", "邕州军逐岭南西道节度使蔡京",
      "新纪系于九月，编年在八月段叙其遭逐、逃藤州与寻求入桂不成，后来获罪；同时又见郑愚接任。",
      "编年以酷刑与地方怨愤解说被逐，不宜把史家对个人动机的断语当作独立证据。", "chron new", {cai_jing: "遭邕州军驱逐", zheng: "随后接掌西道"}, circuit)
event("three_princes", 862, "十月", "政治", "皇子李佾、李侹、李佶分封魏、凉、蜀王",
      "编年和新纪记咸通三年十月封三位皇子。魏王、凉王、蜀王可与宗室列传互查。",
      "这份记载提供父子与封号的时间点；不从封号推定实际治理相应地方。", "chron new", {}, "v297_obj_succession")
event("annam_siege", 862, "十二月", "军事", "交趾被围，蔡袭再求援军",
      "韦宙先前主张防止邕州受攻而粮道中断。编年记十二月蔡袭再求援，朝廷调山南东道弩手，此时交趾已被围，救兵无法赶到城下。",
      "军令指向不同目的地，援兵是否赶到另有记载。交趾围守与海门接纳军政机构先后可查。", "chron new", {cai: "告急并守城", wei: "奏请防护粮道", zheng: "受命调配邕州援守"}, jiaozhi, circuit, routes)
event("jiaozhi_falls", 863, "岁首", "军事", "交趾再度失守，蔡袭身亡",
      "编年、新纪系于咸通四年正月，旧纪概叙作三年冬；有关《蛮书》的介绍有四年二月初七之说。编年又载樊绰持蔡袭印渡江。",
      "城陷、都护身亡和援军撤回可相互对读。官书记下的俘杀总数不是可直接核算的人口清册。", "chron old new fanchuo", {cai: "城陷时身亡", fan: "幕僚，持印渡江"}, jiaozhi, registry)
event("liu_counsel", 863, "正月前后", "政治", "刘蜕以河西和安南军务请节游宴",
      "编年在安南城陷后记左拾遗刘蜕进谏，列西凉筑城与南方战事，请皇帝在边事安定前节制宴游。",
      "其奏把一西一南两处防务放到同一政治语境，不能据此将两处驻兵规模类推。", "chron", {liu: "任左拾遗时进谏"}, liang, temple, jiaozhi)
event("ancestral_visit", 863, "二月", "文化", "懿宗历拜十六陵",
      "新纪和编年均把拜十六陵系于二月。编年记在月朔。这项礼仪与860年葬宣宗及后来迎佛骨各有记事。",
      "皇帝出拜陵墓的礼文不能替代逐座陵寝的考古测绘，也不自动说明路线细节。", "chron new", {}, "v297_obj_tomb", temple)
event("liang_report", 863, "三月", "政治", "《资治通鉴》载张议潮奏报克凉州",
      "编年三月条载归义军节度使奏克凉州，记所率有蕃、汉兵。敦煌奏文自记861年，新纪记862年三月。",
      "此条以编年所载奏报入年序，兵数与辖境仍要分别核对；它没有消除克复时点的歧异。", "chron new liang road", {zhang: "编年中的奏报者"}, liang)
event("kang_to_yong", 863, "三至四月", "军事", "郑愚请用武臣，康承训受命赴岭南西道",
      "编年先记邕州再警、郑愚请用武臣，继记赴阙的康承训受西道节度使之命，朝廷又调荆、襄、洪、鄂兵。",
      "请代、授职与调兵在地方落实不是同一时点。此役与康承训后来受命讨庞勋可分别查。", "chron kang", {zheng: "请以武臣接任", kang: "受命往岭南西道"}, circuit, jiaozhi)
event("xu_incursion", 863, "四月", "军事", "徐州再遭武装攻入，刺史曹庆应对",
      "编年四月载一批武装人员入徐州伤杀官吏，刺史曹庆平之。旧纪同月另写徐州罢防御使、隶兖州。",
      "862年整军之后仍有地方失序及再次听命于别镇。两书所记战争和建制可分别对照。", "chron old", {wang: "上年接办武宁军政"}, xuzhou)
event("rong_grain", 863, "五月", "经济", "容管并入岭南西道供军食",
      "编年记废容管并隶西道以供军食，同时将龚、象二州重新交桂管。",
      "军粮压力会改变官府辖区。州政隶属变化本身不能证明其下种粮、纳粮数量。", "chron", {kang: "时授岭南西道节度使", wei: "负责东道防务"}, circuit, routes)
event("du_zhenhai", 863, "五月", "政治", "编年载杜审权出任镇海军节度使",
      "《资治通鉴》五月记杜审权以同平章事出镇海，新纪同月记免相。旧纪把出镇任命列于次年二月。",
      "同时带有平章事头衔和不再在京视事并不冲突；具体出镇月份依史书各记。", "chron new old", {du: "由中枢出镇浙西"}, "v297_obj_appointments")
event("haimen_setup", 863, "六月", "政治", "海门镇暂设行交州",
      "编年记废安南都护府，并在海门镇置行交州，授宋戎行交州刺史，康承训兼领安南及诸军行营。",
      "行交州是战时寄治的行政机构。可以把官署迁设与旧城何时夺回分别查。", "chron", {song: "任行交州刺史", kang: "兼领诸军行营"}, jiaozhi, trade)
event("haimen_restore", 863, "七月", "政治", "安南都护府在行交州复置",
      "编年在七月复置都护府于行交州，改用宋戎为经略使，并调山东方向的戍兵。",
      "复置的是官署，驻地仍在海门。旧城此时尚未收回。", "chron late", {song: "行交州经略使", gao: "后来参与夺回交州城"}, jiaozhi)
event("haimen_refugees", 863, "七月", "社会", "海门查访流离的安南军民",
      "旧纪载七月朔诏：流人多寄溪洞，安南将吏、官健也有不少抵海门；诏宋戎、李良瑍查访人数、量事救恤。",
      "史料明确安排差遣和救济，没有给出逐人名录和执行结果。", "old chron", {song: "受诏查访救恤"}, trade, jiaozhi)
event("sea_grain", 863, "七月前后", "经济", "陈磻石请从福建经海路运粮到广州",
      "编年在七月军食紧张处记润州人陈磻石提议造千斛大舟，从福建海运米至广州，朝廷采纳。",
      "这是从湘江、澪渠入岭南之外的方案。不到一月是奏议估计，不能作所有船次航期。", "chron later_decree", {chen: "提出改用海路的润州人"}, routes)
event("merchant_ships", 863, "七月后", "社会", "运粮官借和雇之名扣留商船",
      "编年在海运方案后载有司取商舟，货物被放岸上；遇船失事还拘押纲吏、舟工，要他们赔粮。",
      "次年的诏还提到商人失业与货物散失，并设限制。公文限制与地方执行须继续区分。", "chron later_decree", {chen: "前段海运方案建议者"}, routes, trade)
event("other_flood", 863, "七月", "社会", "东都与许汝徐泗等州水灾伤稼",
      "《旧唐书》在安南救恤诏之后另载东都及许、汝、徐、泗等州大水、损害田稼。",
      "本条未同时写下具体蠲免数量，也不能并入861年的颍州免租诏。", "old", {}, farm)
event("courier_review", 863, "八月", "政治", "刘蜕反对以宫中使臣取代御史巡驿",
      "编年记朝廷用阁门使吴德应等为馆驿使，台谏认为违旧例；刘蜕争称皇帝已有的敕命仍可改。",
      "这是馆驿监督权的争议。驿站同时负担传书、使者及部分不断加重的供承，次年另有诏令议财。", "chron later_decree", {liu: "就馆驿差遣进谏"}, routes, temple)
event("xuzhou_return", 863, "冬", "政治", "撤宿泗观察使，再以徐州领濠泗",
      "编年于咸通四年冬记撤宿泗观察使，复以徐州为观察府，令濠、泗隶属。",
      "可与上年分置相对照。徐州建制、兵士去留和随后的南方戍役在文书中分别出现。", "chron later_decree", {wang: "上年曾任徐泗濠宿制置使"}, xuzhou)
event("fanchuo_book", 863, "前后", "文化", "樊绰撰《蛮书》，留下云南道里与物产记录",
      "樊绰曾在蔡袭幕府，咸通年间汇集关于云南和邻区的见闻、材料，今传十卷。另名《云南志》。",
      "863年前后是书中经历适用的时代线索；全书编定与传本形成的精确日期难定。", "fan_road fan_market fan_editions chron fanchuo", {fan: "撰云南地理著述", cai: "樊绰早年幕主"}, registry, jiaozhi)

shilong = "t_shilong_nanzhao"
put("people", shilong, name="世隆", call="继丰祐而立的南诏君主，唐书见称酋龙",
    summary="大中末继位。《新唐书》记其称帝、建元建极、自号大礼国。与唐的册礼交涉未成，咸通初交趾、邕州与西川边事接连发生。",
    note="世隆、酋龙是同一人的不同写法。传世唐籍关于称号与战争多从唐廷立场记录。",
    parent=None, dynasty="tang", era="唐代南诏", kind="人物", temple="", reign="", sources=sources("south chron fanchuo"))
extend(tables["objects"][circuit], "people", [shilong])
extend(tables["objects"][jiaozhi], "people", [shilong])
extend(tables["objects"][circuit], "sources", sources("south"))
extend(tables["objects"][jiaozhi], "sources", sources("south"))
for event_id in ("v297_nanzhao_court", eid("du_south"), eid("yong_falls"), eid("jiaozhi_falls")):
    row = tables["events"][event_id]
    extend(row, "people", [shilong])
    row["peopleRoles"][shilong] = "当时的南诏君主，唐书称酋龙"
    extend(row, "sources", sources("south"))

sons = [
    ("t_liyi_wei", "李佾", "魏王", "咸通三年与凉王、蜀王同封。"),
    ("t_liting_liang", "李侹", "凉王", "咸通三年同封，乾符六年去世。"),
    ("t_liji_shu", "李佶", "蜀王", "咸通三年与魏王、凉王同封。"),
]
for pid, name, call, summary in sons:
    put("people", pid, name=name, call=call, summary=summary, note="《新唐书·懿宗子》未载其生母。",
        parent=yi, dynasty="tang", era="晚唐", kind="皇子", temple="", reign="", sources=sources("sons new chron"))
    if not any(row["from"] == pid and row["to"] == yi and row["kind"] == "father" for row in data["familyLinks"]):
        data["familyLinks"].append({"from": pid, "to": yi, "kind": "father",
                                   "note": "据《新唐书·懿宗子》及本纪所载同封。", "sources": sources("sons new")})
    row = tables["events"][eid("three_princes")]
    extend(row, "people", [pid])
    row["peopleRoles"][pid] = f"本次受封的{call}"
    extend(row, "sources", sources("sons"))

princes = eid("obj_princes")
put("objects", princes, title="魏、凉、蜀三王为何见于同一日", subtitle="862年分封与懿宗诸子的谱系",
    people=[yi, *(row[0] for row in sons), "t_xizong", "t_zhaozong"], symbol="doc.text", image=None,
    dynasties=["tang"], hasReadingSections=True, note="", sources=sources("sons new chron"),
    body="本纪分别写下三个封号\n\n咸通三年十月，《新唐书》懿宗纪载李佾封魏、李侹封凉、李佶封蜀。编年也在同月列三项。姓与名、王号和封命时间可以分别查到，同日受封不等于同日出生或同时离京。\n\n宗室列传能证实哪些亲缘\n\n《新唐书·懿宗子》把三人列为懿宗子，另明记僖宗、昭宗为惠安王皇后、恭宪王皇后所生。《唐会要》还按魏、凉、蜀三王的封号标了长子、第二子和第三子的排行。宗室传未载三人的生母。\n\n列传篇幅为什么不相等\n\n宗室传留下凉王乾符六年去世的记录，写蜀王则仅有姓名、封号。这一差距反映传世所见材料有多有少。王号可帮助查找分封诏与后继记载，不能据此写出相应州镇的执政生涯。")
extend(tables["events"][eid("three_princes")], "objects", [princes])

for key, title, url, note in [
    ("prince_order", "《唐会要》卷四十六·诸王封爵",
     "https://www.shidianguji.com/zh/book/NGJ892411999008960112303/chapter/1luwk4j396zvq",
     "咸通三年条依次写长子封魏、第二子封凉、第三子封蜀；人名用字可与本纪和册文互校。"),
    ("sons_old", "《旧唐书》卷一百七十五·懿宗诸子",
     "https://zh.wikisource.org/zh-hans/舊唐書/卷175#懿宗子",
     "记魏、凉、蜀三王同年受封，凉王作健，和新纪、列传所写侹可对读。"),
    ("prince_edicts", "国家图书馆藏嘉庆刻本《全唐文》·三王册文",
     "https://upload.wikimedia.org/wikipedia/commons/5/5e/NLC892-GBZX0301013113-259747_%E6%AC%BD%E5%AE%9A%E5%85%A8%E5%94%90%E6%96%87_%E4%B8%80%E5%8D%83%E5%8D%B7%E9%A6%96%E5%86%8A_%E7%AC%AC24%E5%86%8A.pdf#page=11",
     "卷八十五相连收三王册文。由称谓、使臣与地域用语可看同日分封的细目。"),
    ("wei_edict", "《全唐文》卷八十五·册魏王佾文",
     "https://zh.wikisource.org/zh-hant/冊魏王佾文",
     "称佾为长男，记录杜悰、赵格持节册封，册文仅留咸通三年而无具体月日。"),
    ("shu_edict", "《全唐文》卷八十三·授蜀王佶西川节度使制",
     "https://zh.wikisource.org/wiki/全唐文/卷0083#授蜀王佶西川節度使制",
     "列表蜀王所获成都尹及西川军职，明言遥领，可与旧纪所记不出阁、卢耽知事核对。"),
    ("shu_command", "《旧唐书》卷十九上·咸通十年",
     "https://zh.wikisource.org/wiki/舊唐書/卷19上#咸通十年",
     "十二月段载蜀王佶兼成都尹、领西川节度衔，不出阁，以卢耽知节度事。"),
    ("xizong_ann", "《新唐书》卷九·僖宗乾符六年",
     "https://zh.wikisource.org/zh-hant/新唐書/卷009#僖宗",
     "乾符六年下，正月见魏王佾去世，四月见凉王侹去世。"),
]:
    refs[key] = eid(key)
    put("sources", eid(key), title=title, url=url, note=note)

wei_prince, liang_prince, shu_prince = [pid for pid, *_ in sons]
prince_readings = {
    wei_prince: ("李佾的魏王册文留下了什么", "唐懿宗长子。咸通三年十月与凉、蜀二王同封，乾符六年正月见于僖宗本纪。", "wei_edict sons sons_old new xizong_ann", [
        ("谁明确称他是懿宗长子", "两部唐书都列李佾为懿宗子，但宗室传着眼于封号。存于《全唐文》的《册魏王佾文》，以懿宗的口吻称他为长男，使排行有可以单独核查的依据。新唐书能指明僖宗、昭宗的生母，却没有魏王生母的姓名。身份、排行和母系应各按来源记。", "wei_edict sons sons_old", [yi, liang_prince]),
        ("为何册文与本纪对日期写法不同", "册文保留咸通三年，文本的月日位置未填具体数值。《新唐书》懿宗纪另列十月丙申，与凉王侹、蜀王佶同日命封。由此可按本纪定位分封日期，再用册文核对使臣和授号。传世册文文字能说明程序，不能据其礼辞推定魏王已出京受封。", "wei_edict new chron", [liang_prince, shu_prince]),
        ("杜悰、赵格在册封中承担什么", "册文写懿宗遣时任宰相的杜悰持节，左散骑常侍赵格为副。王号由皇帝授予，经派遣使臣传达。文中借周汉诸侯讲宗室屏藩、任用贤才，又用漳滏等地理称语说明魏的意象。这是册封礼的语言，不能拿它替代地方治事年月或驻军档案。", "wei_edict prince_edicts", [yi, shu_prince]),
        ("后来的僖宗为什么不是魏王", "《新唐书》僖宗纪称李儇原封普王，其母为惠安王皇后。懿宗病重时，神策军中尉刘行深、韩文约立普王为皇太子，随后即位。魏王是兄长，却没有在这几道命令中被列为太子。长子之称、本来的亲王名号和后来的皇位继承应当分开。", "wei_edict sons new xizong_ann", [yi, "t_xizong"]),
        ("为什么亲王秩序还要和太子名号对照", "懿宗本人在做皇子时先封郓王，859年宣宗病重时才出现立太子、监国、改名的公开记录。李佾的册文将他列为长子，却只授魏王名号；他没有留下类似太子监国的文字。父子两代的文书放在一起，容易看清王爵所能证明的是哪一层身份。", "wei_edict yi new xizong_ann", [yi, "t_xuanzong_late"]),
        ("生涯的另一端能核到哪里", "僖宗本纪在乾符六年正月载魏王佾去世，同卷四月又记凉王去世。记录确认他在懿宗之后仍在世，也给出可以定位的卒月。年龄、丧礼地点和魏王是否曾直接处置地方政务，在上述材料中没有同等详细的证据。", "xizong_ann sons_old", ["t_xizong", liang_prince]),
    ]),
    liang_prince: ("凉王李侹的名字与同日分封", "懿宗的儿子。新唐书名侹，旧唐书宗室传作健。咸通三年封凉王，乾符六年见其去世的记载。", "sons sons_old prince_edicts chron new xizong_ann", [
        ("新旧唐书记作哪两个字", "《新唐书》懿宗纪、宗室传都作侹，编年也用此字。《旧唐书》懿宗诸子一节作健，但所列王号和前后的魏王、蜀王对应，受封年与卒年也相合。网页检索可按李侹与凉王健两种写法查找；这些不同写法在这里指向同一位宗室成员。", "sons sons_old new chron", [yi, wei_prince]),
        ("和魏王、蜀王同日能证实哪些事", "新纪把三道命封系于咸通三年同一个干支日。国家图书馆藏《全唐文》刻本连续录入三王册文，凉王条与另两条共有持节册封的文书程序。比对可以确认他与李佾、李佶同属懿宗子；《唐会要》按王号记凉王为第二子，三人的排行须与本纪的分封姓名互校。", "new prince_edicts sons prince_order", [wei_prince, shu_prince]),
        ("王号相似的两条河西记录", "分封发生时，凉州又恰见于张议潮的归义军战事。《新唐书》在同年三月写克凉州，十月写封李侹为凉王。两条分别关乎疆防和宗室礼制。册文的西部地理称语不能代替兵事报告，现有写本和本纪也不能证实李侹曾领张议潮所部。", "new liang chron prince_edicts", [zhang, yi]),
        ("父系明确，母系为什么仍空着", "宗室传以懿宗八子立目，列明后来的僖宗和昭宗，也明说其余六王的生母资料阙载。凉王的父亲不难确定，生母则不能从另两位皇子的后妃身份猜测。三王同年封爵表示命令一并发出，仍不能确定他们是否同母。", "sons sons_old", [yi, "t_xizong", "t_zhaozong"]),
        ("乾符六年条目如何交叉确认", "新唐书僖宗纪在四月编列李侹去世；两唐书的宗室传也将凉王的卒年记为乾符六年。可确定的是他活到僖宗朝以及这个传世卒年。四月同条还列日食和行营任命，那些事只共享纪年次序，没有提供关于凉王死因的说明。", "xizong_ann sons sons_old", ["t_xizong", wei_prince]),
        ("从简短材料如何找到人物全名", "按王号直接检索时，凉王可以指不同时代的多位宗亲。先在懿宗诸子的条目中用父系定位，再核862年分封同列的两位兄弟，并按僖宗纪对照卒年，才能从各种王号中认出这一支的凉王。", "new sons xizong_ann", [yi, shu_prince]),
    ]),
    shu_prince: ("李佶的蜀王封号与西川遥领", "唐懿宗之子。咸通三年封蜀王，后来兼成都尹及西川节度职衔。旧纪明确记不出阁，由卢耽知节度事。", "sons sons_old prince_edicts shu_edict shu_command new", [
        ("封蜀王时还有哪两项册命", "咸通三年十月，新纪把李佶封蜀王、李佾封魏王和李侹封凉王并列，两唐书的宗室传把他们都列为懿宗子。李佶受封的这一日可以从新纪查出，册文保存使臣、称谓和授号。宗室传本身很短，须靠本纪与诏令补足。", "new sons sons_old prince_edicts", [wei_prince, liang_prince]),
        ("从册号到授职，中间有几年", "新纪的蜀王册号属于咸通三年。旧纪到咸通十年十二月一段才另写蜀王佶兼成都尹、领西川节度职衔。《全唐文》也保存授职制书，增列观察处置等名目。后一文是战争背景下的官职任命，不能用来更改他首次受封的年份。", "new shu_command shu_edict", [yi, shilong]),
        ("不出阁对了解地方治理有何用", "旧纪在列李佶的军政职衔时明写不出阁，另以卢耽知节度事。《全唐文》制书也有遥领筹画的语意。这种文书能区分由宗室领衔与实际在当地经办。只看成都尹和节度衔，容易把李佶写成率兵入蜀，旧纪这一短句正可纠正。", "shu_command shu_edict", [yi, kang]),
        ("为什么制书反复提边事", "西川在制书中被描述为接近多个边境方向的地方，制书将南诏战争和县道受损作为授衔的现实背景。诏文所列范围可以说明官爵设计，并不等于每个州县都接受李佶的直接政令。具体战场与执行官仍需回到西川、南诏的编年记事判断。", "shu_edict shu_command south", [shilong, yi]),
        ("蜀王与普王的两道命令分别是什么", "李佶获授的是西川相关职衔，李儇封普王后另有东宫、军国的任命。传世本纪记普王在懿宗病重时被立为太子，然后即位为僖宗。两人的王爵和职衔各有对应文件。现有宗室列传并没有写明李佶具体去世的年月，保留这种空缺更合适。", "sons new xizong_ann shu_command", ["t_xizong", yi]),
        ("为什么要把两种原始文书并读", "册文使用朝廷关于宗室的礼仪语言，制书则列举地方职任和对军事形势的判断。相隔多年的两类文书显示，从名号到差遣需要再次授命。它们都可以帮助确定人物，但对他日常生活或生母身份提供的材料仍然有限。", "prince_edicts shu_edict sons", [wei_prince, yi]),
    ]),
}
for order, (pid, (title, summary, keys, sections)) in enumerate(prince_readings.items(), 1):
    person = tables["people"][pid]
    person.update(summary=summary, birthOrder=order)
    extend(person, "sources", sources(keys + " prince_order"))
    family_link = next(row for row in data["familyLinks"]
                       if row["from"] == pid and row["to"] == yi and row["kind"] == "father")
    extend(family_link, "sources", sources("prince_order"))
    if pid == liang_prince:
        person["note"] = "旧唐书作凉王健。新唐书未载其生母。"
    put("articles", pid, title=title, dek=summary, sections=[
        dict(id=f"{pid}_v298_{index}", title=heading, text=body, kind="史实与解读",
             people=people, events=[eid("three_princes")], sources=sources(refs_for_section))
        for index, (heading, body, refs_for_section, people) in enumerate(sections, 1)
    ], sources=sources(keys + " prince_order"))
extend(tables["events"][eid("three_princes")], "sources", sources("sons_old prince_edicts wei_edict prince_order"))
extend(tables["objects"][princes], "sources", sources("sons_old prince_edicts wei_edict prince_order"))

chapters = {
    cai: [
        ("原任湖南，何以赴安南", "咸通二年六月王宽受安南经略使之命。次年边事再急，朝廷把此前任湖南观察使的蔡袭调去接替王宽。任职时间可由新纪与编年相互核对。安南的兵力由多道派遣，蔡袭的经略差遣和各军来自何地要分开辨。", "chron new south", "wangkuan cai_takes", [yi, cai_jing]),
        ("外道戍兵为何成为争执核心", "蔡京认为敌军退远，当把各地戍卒遣回，省下馈运。蔡袭担心南诏乘隙再来，请留下五千人。编年称朝廷采用蔡京意见，蔡袭未获准。五千是请求数，两人奏议所估敌情也不能当成后来战场实数。", "chron south", "garrison_dispute", [yi, cai_jing]),
        ("守交趾和护邕州如何两难", "冬天蔡袭告急，朝廷征调荆南、湖南、桂管与山南东道军。韦宙担心救兵远行时邕州遇袭，军粮运输会中断。编年将调兵、海门屯驻和交趾围守分写。现有记载能说明调兵决策，却不宜用纸面调额补全实际抵达人数。", "chron south", "annam_siege", [wei, zheng]),
        ("城陷的月日为什么保留异记", "蔡袭在交趾再次失守时身亡。《资治通鉴》叙其受伤后欲就监军船而溺亡；《新唐书》南诏传又记其亲属伤亡。编年与新纪列咸通四年正月，旧纪回叙列三年冬。部分现代整理介绍据另一记法写四年二月初七，日期宜随来源并列。", "chron old new south fanchuo", "jiaozhi_falls", [yi, fan, shilong]),
        ("印信由谁带出城", "编年与南诏传写幕僚樊绰携蔡袭印渡江。印信说明官署即使在战乱中仍有需要转移的公务凭证。这之后，相关事务在海门重新设置官署，宋戎掌行交州，七月再受经略之命。蔡袭身亡和安南都护府的寄治属于两个连续阶段。", "chron south old", "jiaozhi_falls haimen_setup haimen_restore", [fan, song]),
    ],
    cai_jing: [
        ("从左庶子到南方宣慰", "编年称朝臣以蔡京有吏才奏遣制置岭南。咸通三年三月回朝后改授宣慰安抚差遣，其范围及于荆襄以南。这是唐代人物，与北宋同名宰相相隔数百年。读这一段应据官职、年号和岭南分道事辨人。", "chron south", "cai_jing_mission", [yi, cai]),
        ("分治岭南的方案落到哪些州", "咸通三年五月诏定广州为东道、邕州为西道，龚、象、藤、岩改隶西道。编年把建议归于蔡京，并记他担任西道节度使。他此前的宣慰使与此后的实际治所不同。旧纪所写初任人选尚有出入，宜先认清诏书确定的分道方式。", "chron old south", "lingnan_division", [yi, wei, zheng]),
        ("主张撤兵争的是什么", "蔡京称诸道戍军徒耗饷运，提议各返本道。蔡袭则称敌情难测，坚持留兵。史书认为蔡京另有个人动机，这是史家解释；奏议明确写出的分歧，是是否长留外兵以及如何估计南下军队所需给养。", "chron south", "garrison_dispute", [cai, wei]),
        ("到了邕州又为何被逐", "新纪把蔡京被逐放在咸通三年九月，编年在八月段详叙地方反抗、出走和贬责。编年和南诏传对其政治评语都很严厉。按实际行动核对，可确认西道主帅由他转向郑愚，邕州防御问题仍未因更换官员结束。", "chron new south", "cai_jing_expelled kang_to_yong", [zheng, kang]),
    ],
    fan: [
        ("史书最清楚记下的是哪段经历", "樊绰在安南经略使蔡袭幕府任职。交趾失守后，《资治通鉴》与《新唐书》南诏传都记他带蔡袭的印渡江。两書對城陷和戰后處置的材料多寡不同；樊绰的出生年月和早年任职，目前据这些篇章难以写定。", "chron south fanchuo", "jiaozhi_falls", [cai, shilong]),
        ("为何有《蛮书》和《云南志》两名", "《新唐书》艺文志有《蛮书》，《宋史》艺文志著录樊绰《云南志》。《四库全书总目》比较引文，认为可归到同一著作，亦说明辑本有脱误。名古屋大学研究室采用向达、木芹的校订本转录全书，便于按卷对照。", "fan_editions fan_road fan_market", "fanchuo_book", [cai, yi]),
        ("用行程怎样理解山川与桥梁", "卷一由不同方向开列道路，谈到黎州南下、清溪关和嶲州；卷二记澜沧江桥，有大竹索承重、竹箦和板铺于其上。对照可读出过江办法及唐人记程形式。沿途传说和具体距离的可靠程度，仍须分别核对。", "fan_road fanchuo", "fanchuo_book", [cai, shilong]),
        ("物产篇有哪些生产与交换的细节", "卷七写养牲、物产与交易，例如永昌及南诏诸山的麝香也用于交换。矿产条详记采金与纳官，但所记地域和做法各有限定，不能直接等同于南诏国库的总额。不同行程所见也不宜拼成全境统一习俗。", "fan_market", "fanchuo_book", [yi, shilong]),
        ("按成书环境能读出哪些偏向", "作者从有安南任事经历的唐人视角观察邻境，书中同时容纳地理行程、制度与旧闻。战事提供采集信息的背景，不能因此把每条风物都写成亲眼所见。现传十卷应与其他史籍、地方地理和版本校勘交叉阅读。", "chron fan_editions fan_road fan_market fanchuo", "jiaozhi_falls fanchuo_book", [cai, shilong]),
    ],
    chen: [
        ("他出现时，陆路军粮卡在哪里", "编年以润州人称陈磻石，所记重点是屯在岭南的军队缺粮。江西、湖南馈运者溯湘江，转入澪渠、漓水；上溯和多段转运都费力。现有这段材料没有说明他当时任什么官，也不可从润州籍贯推断海运资历。", "chron", "sea_grain", [yi, wei]),
        ("建议中的卸粮点和航期", "陈磻石请用千斛大舟从福建运米至广州，预计不到一个月。千斛是建议所列容量，不便直接换成现代实际载重；运行船型、出海天气和抵港航期仍需要船籍或航行账簿来验证。编年记准其请求并改善供给。", "chron", "sea_grain", [yi, song]),
        ("从海运见到商人与舟人的损失", "官府执行中出现以和雇为名扣船、将货物放岸及翻船后拘人责偿的问题。次年诏书又说有商人失业、货财散失，限额和雇。建议者、执行机关和受影响的人是三个层面，不能把地方侵夺直接写作陈磻石的设计。", "chron later_decree", "merchant_ships", [yi, wei]),
    ],
    song: [
        ("为什么官署设在海门", "交趾城陷后，朝廷令征调诸军分保岭南，另寻地点保留安南行政。咸通四年六月编年记废安南都护府，把行交州设在海门，右监门将军宋戎受行交州刺史之命。这个寄治地点与交趾原有治所并非一处。", "chron south", "jiaozhi_falls haimen_setup", [yi, kang]),
        ("刺史之后又获得什么差遣", "编年七月记在行交州复设安南都护府，以宋戎为经略使，调兵戍守。它与六月置行交州前后相承。旧纪分道诏附近的宋戎官衔还应与编年相对照，不能把所有任命名目直接写作同一个地方职务。", "chron old", "haimen_setup haimen_restore", [yi, gao]),
        ("他受诏查访了谁", "旧纪七月朔诏说安南将吏、官健有不少抵海门，要求宋戎与李良瑍查人数、量情救恤。诏同段还要求减税、放开茶药来往。文书清楚列救济承办人和对象，现存材料未说明他实际给付多少与后续去向。", "old new", "haimen_refugees @v51t_annam_relief", [yi, cai]),
    ],
    xiao: [
        ("从科举到给事中", "旧传记萧倣于太和元年登进士第，大中朝历谏议大夫、给事中。编年在大中十二年载他把拟授李燧的制书封还，岭南改遣李承勋。可以从此事看到给事中审理制敕的职责和岭南任命的实际更改。", "xiao court", "@v297_li_sui_review", [yi, "t_xuanzong_late"]),
        ("戒坛和讲席各在何处", "编年在咸通三年记长安两街四寺设戒坛。同时记宫中为内寺尼受戒，懿宗在禁中讲经、抄经。戒坛、受戒和讲读可分开看，能了解寺院仪式与宫中礼佛的不同空间。旧传把详载的谏疏放在这段官历中。", "chron xiao", "ordinations xiao_counsel", [yi, liu]),
        ("谏疏为何还谈赏罚", "萧倣主张皇帝多听政、接见辅臣，忧念百姓；节制宫中讲筵之外，还劝懿宗审慎施赏及用刑。奏议旨在将政务重新置于优先位置。史书说皇帝嘉其言，并没有在当时停止这些奉佛活动。", "chron xiao", "xiao_counsel liu_counsel", [yi, liu]),
        ("他还经手贡举与河防", "旧传记咸通四年萧倣权知贡举，以后出为滑州刺史、义成军节度使。地方遇黄河泛滥，传文说他请求改移河道并进呈图样。奏请、修治和地方水患是不同类型的材料，传中的竣工时间应依本传表述。", "xiao", "other_flood xiao_counsel", [yi, wen]),
        ("哪位皇帝任他为宰相", "旧传从在义成、兵部与度支任事叙至入相。新纪明确列在僖宗即位后的十月。仕历跨越数朝，按皇帝与差遣分别读，可认出哪次是进谏，哪次是转地方或参与政事。", "xiao new", "xiao_counsel", [yi, "t_xizong"]),
    ],
    wen: [
        ("宣歙军变时先接什么差遣", "大中十二年宣州军逐观察使郑薰。编年记淮南节度使崔铉出兵、兼管宣歙，温璋先任团练使，局势处理后改观察使。危机中的团练差遣与后来主掌一道，是两个可查的任命。", "court wen", "@v297_cui_dual @v297_wen_takes", ["t_cuixuan_tang", yi]),
        ("徐州的银刀军在军府中扮演什么角色", "温璋继田牟到任，面临王智兴以来的宿卫等旧军。编年说军士原就参与主帅的废换和奖赐谈判，新主事人与部众的信任没有建立，七月终于被逐。也应注意，史家所记军士性情属于对事件的解释。", "chron new wen", "wen_expelled", [yi, wang]),
        ("朝廷如何改派两位节度使", "编年说朝廷认为温璋无辜，改命他往邠宁，派王式任武宁节度使。王式可调来原在浙东的忠武、义成军。此后对银刀等旧军的处分与撤并武宁使额，发生在温璋已经离开之后。", "chron new old", "wen_expelled silver_sword xuzhou_reassigned", [yi, wang]),
        ("后续又见于什么职位", "旧传把徐州被逐、赴邠宁和出任京兆尹相继记下。由此可见被地方军士逐出不等于被朝廷褫去一切职任。传记有关京兆司法和后期获罪另有时段，不能把遭逐解释成后来离世的直接原因。", "wen chron", "wen_expelled xuzhou_return", [yi, wang]),
    ],
    wei: [
        ("江西与岭南是先后两个任所", "大中末江西军变后，编年记韦宙受江西观察使之命、后奏洪州告平。到咸通三年分道，编年又称他为岭南东道节度使。旧纪五月诏附近另列人选，东道主帅的历任要照月次和各书对读。", "court chron old", "@v297_jiangxi_end lingnan_division", [yi, cai_jing]),
        ("为什么他不赞成立即远援", "蔡袭求救时，韦宙担心南诏若乘虚攻邕州，赴援军的粮路会断，请先保护沿途要处。编年接着记朝廷调整屯驻并命郑愚分兵。奏议的关键是支援终点之外还有必须维持的运输节点。", "chron south", "annam_siege", [cai, zheng]),
        ("容州、藤州与粮食供给", "咸通四年邕州再警，容管一度并入西道以供军食。韦宙又请分兵屯容、藤，防邕州方向。军队和粮食所经州县并非永久如此隶属；把每次调兵、转隶放在具体月份，才能看出各项措置的目的。", "chron south", "rong_grain kang_to_yong", [kang, zheng]),
    ],
    liu: [
        ("边事紧张时怎样谈皇帝游宴", "交趾失守前后，左拾遗刘蜕的奏疏把西凉筑城和安南战事放在一起，请懿宗节制宴游。他的用意包括朝廷要显示忧边之意，并非在奏疏中直接决定兵员和粮米数。西凉和安南各项军事与地方文书可循专题读。", "chron", "liu_counsel liang_report jiaozhi_falls", [yi, zhang]),
        ("馆驿为何又引出一次谏议", "咸通四年八月，编年记朝廷改以吴德应等掌馆驿。台谏以向来御史巡驿为由表示反对，刘蜕强调诏已出仍可以收回。巡察差遣关系监督权，和驿站平日用人、供食的费用不同。", "chron later_decree", "courier_review", [yi, xiao]),
        ("任用令狐滈为什么受到议论", "同年秋冬令狐滈拟任左拾遗，刘蜕、张云先后上疏，旧纪和编年均保存争执。史书记录对令狐父子的指控和随后职位更动。奏议能说明当时争议，其中关于受贿、操控任官的说法仍属指控。", "chron old", "courier_review", [yi, ling]),
    ],
    zheng: [
        ("由桂管接掌西道", "编年叙蔡京在邕州被逐后，以桂管观察使郑愚任西道节度使。旧纪分道诏附近又不同地列其除授。这些字句交代分道之后数次更换人选，不能只看最终哪位官员治邕州就跳过交接。", "chron old south", "lingnan_division cai_jing_expelled", [cai_jing, wei]),
        ("何以要分军保邕州和安南", "交趾告急时，编年记朝廷遣兵至邕州归郑愚节制。韦宙强调邕州若空虚会危及粮运，皇帝令郑愚分兵。中央命令所列兵数与确实抵达人数不同；交趾被围后，援兵未能按期到城。", "chron south", "annam_siege jiaozhi_falls", [cai, wei]),
        ("何时向朝廷请由武臣接任", "咸通四年三月编年写南诏兵逼邕州，郑愚称自己长于文职，愿朝廷换有将略者。朝廷于是召康承训入京，再派往西道。此后又置行交州、向岭南调发更多兵粮；换主官只是这段应急的一环。", "chron south kang", "kang_to_yong haimen_setup", [kang, song]),
    ],
    shilong: [
        ("唐朝与南诏各发生一次君位承接", "大中十三年前后唐宣宗和南诏丰祐相继去世。传世唐籍把丰祐之后的君主写成酋龙，今也称世隆。唐使赴南方告哀同南诏一方请求承认继位相遇，双方在吊祭与册命礼节上产生分歧。", "south chron fanchuo", "@v297_nanzhao_court du_south", [yi, "t_xuanzong_late"]),
        ("大礼国和建极是什么", "《新唐书》南诏传记其自号大礼国并使用建极年号。书中以唐朝立场记其称帝，也把姓名避讳与册命搁置相联。杜悰后来请求先派吊祭使再议册封；使者未能成行，可见外交接触与边境事变交错。", "south chron", "du_south yong_falls", [yi, cai_jing]),
        ("南诏军为何要分开看交趾与西川", "咸通初，安南与邕州先后报边事，交趾在咸通四年前后再度失守。新唐书南诏传还叙到西川与嶲州方面反复交兵。不同地方驻军、粮运与族群关系各异，不能用交趾城的得失判断全线战局。", "south chron new", "annam_siege jiaozhi_falls kang_to_yong", [cai, kang, fan]),
        ("怎样读来自对方的记述", "现存官书大多从唐朝军政立场行文，既保留南诏自定称号的信息，也留下史家褒贬。樊绰《蛮书》可补交通、生产和制度；它仍由唐人撰成。读这些资料宜先记具体地名、来往使节及年月，再讨论动机。", "south fan_road fan_market", "fanchuo_book jiaozhi_falls", [yi, fan]),
    ],
    zhang: [
        ("克凉州的年序为何有三条", "敦煌写本S.6342中张议潮后来回记咸通二年收凉州。新纪把克凉州放于咸通三年三月，编年在四年三月记奏克。三条的动作措辞并不相同，不能直接解释成三次军事行动，也还不能确定为同一份奏报的完整转递轨迹。", "liang chron new road", "liang_action liang_report", [yi, liu]),
        ("得城和守城要读哪些文书", "从凉州向东接灵州，关系河西往来。张议潮后来的奏文关心关防和驻军，有些材料又留下当地吐谷浑与嗢末等群体活动的痕迹。敦煌题记留下节度使的出行画，驻兵与州镇归属仍应另读文书。", "liang road garrisons", "liang_action liang_report", [yi, liu]),
    ],
    wang: [
        ("从浙东到徐州带去哪些旧部", "咸通三年温璋被逐，朝廷任王式接武宁。编年记忠武、义成两军先前从他平浙东，这次又调到徐州。依靠的是能够调度的外镇部队，处置后又要安排各归本道，不能把他们一并算作新武宁军。", "chron new", "wen_expelled silver_sword", [yi, wen]),
        ("武宁改制持续到下一年", "王式接任后又兼徐泗濠宿制置使，与监军分置人马。旧镇名有罢置，徐州一度隶兖海；次年又复为观察府。行政架构与军队的去留各有命令，此后徐州军士出戍岭南另见诏令。", "chron old later_decree", "xuzhou_reassigned xuzhou_return", [yi, wen]),
    ],
    kang: [
        ("先赴援安南，后接岭南西道", "旧纪在咸通二年有康承训率禁军和江西、湖南兵往援的记载。咸通四年编年叙邕州告急，郑愚请换武臣，朝廷从外镇召康承训至京，再派往邕州。两次相关军务各有时间和差遣。", "old chron kang south", "kang_to_yong jiaozhi_falls", [yi, zheng]),
        ("与海门寄治官署如何分工", "编年在设海门行交州时令宋戎任刺史，康承训兼领安南及诸军行营。一个着眼当地寄治、救恤等政事，一个承担军事调度。四年旧城并未收复，此后高骈在安南作战，不能归为康承训这次任命的直接成果。", "chron old kang south", "haimen_setup haimen_restore @v51t_annam_recovery", [song, gao, yi]),
    ],
    yi: [
        ("先分治岭南，再在海门寄置官署", "咸通三年广州和邕州分领岭南东西道。蔡袭、蔡京与韦宙围绕留兵、粮路和邕州防守各有奏议。交趾失守后，海门先置行交州、后复办安南都护府。失守月日有异记，官署寄治和后来夺回州城是前后两件事。", "chron old new south fanchuo", "lingnan_division garrison_dispute jiaozhi_falls haimen_setup", [cai, cai_jing, song, wei]),
        ("战时用粮如何变成民间负担", "江西、湖南一路馈运艰辛，陈磻石另请从福建经海上运米到广州。编年写军粮改善，也写有司扣商舟、卸货、拘押索赔；次年诏文对商舟另设限制。与同年安南受灾户税免、茶药来往和廉州采珠条文并读，可看到地方生计怎样进入咸通政令。", "chron old later_decree", "sea_grain merchant_ships haimen_refugees @v51t_annam_relief", [chen, song, wei]),
        ("宫中讲习与朝臣对政治时间的争议", "咸通三年编年记寺院戒坛与宫中讲席，萧倣请皇帝停讲筵、勤听政。后来左拾遗刘蜕又把凉州、安南和节制游宴放在一份奏章中。几个进言既有礼仪背景，也反映边事紧迫时谁来决定朝廷应优先处理什么。", "chron xiao new", "ordinations xiao_counsel liu_counsel", [xiao, liu, zhang]),
    ],
}

event("wei_guard", 863, "八月", "军事", "韦宙请分兵驻守容州与藤州",
      "交趾失守后，韦宙再次向朝廷报告邕州面临的威胁，请分兵屯容、藤。",
      "这项建议和上年的护饷道奏议有关，但针对的是下一阶段驻地。所录奏请不等于两处都已驻兵。", "chron south",
      {wei: "出自岭南东道的奏议", kang: "当时已获西道任命"}, circuit, routes)
event("linghu_request", 863, "十至十一月", "政治", "刘蜕、张云反对令狐滈出任左拾遗",
      "编年记令狐滈十月获任，刘蜕、张云先后上言，十一月仍有争议；旧纪把制命系于十一月。",
      "奏章中的受贿指控不能当作已核实案情。令狐滈奏请避位后改任詹事司直可由史书记载核对。", "chron old",
      {liu: "上言反对任命", ling: "因儿子任命之争被指涉"}, "v297_obj_appointments", temple)
event("zheng_support", 862, "十一月", "军事", "桂管与荆湖来兵赴邕州归郑愚节制",
      "编年载发荆南、湖南兵和桂管义征子弟赴邕州，由西道主帅郑愚节制，以应安南告急。",
      "义征子弟与外道发来的兵并非同一来源。接收援军与派兵走向交趾是不同任务。", "chron south",
      {zheng: "节制援兵", wei: "议先守邕州", cai: "在安南告急"}, circuit, jiaozhi)
event("kang_first", 861, "九月", "军事", "旧纪载康承训率兵驰援安南",
      "旧纪说安南遭攻，令神策将军康承训率禁军，与江西、湖南之兵赴援。",
      "这是咸通二年的任事记录，须与四年任岭南西道节度使、兼行营事务分别读。", "old kang",
      {kang: "率禁军赴援"}, jiaozhi, circuit)

more_chapters = {
    cai: [
        ("史书中的援军数量怎样互校", "《新唐书》南诏传记蔡袭获得诸道兵两万，编年传本中另有不同数目；攻城时的军数又属另一方的报道。蔡袭请求留下五千戍卒的数字在两种材料中都出现，可用来核实军议的关键，不宜按征发数字去填后来交趾城内的名册。", "chron south", "cai_takes garrison_dispute", [cai_jing, yi]),
    ],
    cai_jing: [
        ("粮运负担何以会是奏议中的理由", "编年连续记南方战时兵食紧迫，跨道援军所需粮米要由湖南等处经水道运输。蔡京把省饷运作为撤兵的理由，数月后诸军重新调动，朝廷又为给养改辖容管并采用海运建议，可见运费问题确实反复出现。后续举措各有主事者，不能倒推他的撤兵奏议已解决粮食问题。", "chron old later_decree", "garrison_dispute rong_grain sea_grain", [chen, cai]),
        ("地方军队与朝廷任命怎样交错", "邕州军逐蔡京后，他意图召集附近人马返回，未能重返邕州。编年又记桂州拒其前往，及朝廷处理他的贬命。同一件事涉及屯军态度、邻州是否接纳和朝廷处分。广州、邕州分治的制度后来仍延续，不能把蔡京本人离任当作撤销分道。", "chron new south", "cai_jing_expelled lingnan_division", [wei, zheng]),
    ],
    fan: [
        ("物产条如何区分各地做法", "同在物产篇，书中一方面记云南旧地有沙牛，另一方面写通海以南的野水牛和开南以南所养的象，还列部分地方采矿的办法。各条有不同地点，并未列统一统计。今人可从物种、技艺与地名的对应关系读出环境差异，也要留意书里记的数量和药效可能来自转述。", "fan_market", "fanchuo_book", [shilong, cai]),
        ("迁署记录怎样补足幕僚经历", "樊绰在城陷时保全印信的故事说明他的幕府身份。至于海门后来安置官署和逐查流离者，是纪事和诏书留给其他官员的任事。用这些材料可以复原他写书时期的局势，不能据此断言樊绰本人主持了海门救济。", "chron old south", "jiaozhi_falls haimen_refugees", [song, cai]),
    ],
    chen: [
        ("海路与内河并不是前后完全替代", "军食紧张时，内河从江西、湖南等地向岭南运粮，海路建议则从福建装载并在广州接收。两个起点可以各自供应同一岭南军需网络。编年明确写出新建议可解军食紧张，未说内河船运立即停止。广州接到粮之后如何分给各屯，也需要另外查州镇文书。", "chron", "sea_grain rong_grain", [wei, kang]),
        ("次年诏书怎样给征舟设限", "咸通五年五月诏令把应搬米数报盐铁巡院，运力满足后不能再以备船为名额外扣夺；小船到江口而官署自有舟时，不必再取商舟。它把给运米配船同侵害民间航运分开，所定手续说明追责意向，不能代替实际雇价和付酬账。", "later_decree", "merchant_ships sea_grain", [yi, wei]),
        ("从漕纲看哪些人陷在亏损中", "编年并列商人的货物、舟人的劳动和纲吏的押运责任。海上遇风沉船后，官府将粮米亏损压给后两类人；旧纪次年诏书另记岸边失货的商人。以各自所失何物区分，就不会把船工和货主受的损失当作同一项。", "chron later_decree", "merchant_ships", [yi, song]),
    ],
    song: [
        ("编年与列传给出的官署记法", "《资治通鉴》把置行交州、复设都护府分在六月和七月，新唐书南诏传则相连叙述寄治及后续经略安排。对照不同文体，可先核定官署设在海门，然后逐项查各人何时领职。官书中的安南二字同时可用于原驻地与寄治机构。", "chron south", "haimen_setup haimen_restore", [yi, kang]),
        ("查访的目的与依据并不相同", "七月诏分别提及流人暂住溪洞、军政人员抵海门，也说一部分当地首领守住自己的所在。宋戎同另一官员奉命查访人数。暂避之处、原来隶属与后来接受救济的地方可能各不相同，不能据一纸命令写出一致的迁徙路线。", "old", "haimen_refugees", [yi, cai]),
        ("在军镇转运中海门能做什么", "海门寄治的作用可从几道命令看出：保存官署组织，接办陆续到达的人，配合安南及诸军行营。粮运方案另由陈磻石提出，广州才是奏议所列接粮地。海门与广州都参与咸通初年的军政网络，却各有职分和地点。", "chron old", "haimen_restore haimen_refugees sea_grain", [chen, kang, wei]),
    ],
    xiao: [
        ("从滑州治河看奏疏之外的政务", "旧传把萧倣在滑州任期与黄河冲坏城西北堤相联，记他奏请改河、图上朝廷，后获加衔。此处的治水来自其传记所载地方履历，不是861年李福代颍州受灾县请免租的同一事件。两类文书分别说明调河工与灾后减租的职责和对象。", "xiao old", "ying_relief other_flood", [yi, wen]),
        ("大中封驳与咸通进谏各管什么", "给事中封还制书，针对的是具体任命能否照发；吏部侍郎就宫中讲席上疏，争的是皇帝如何安排政务时间。大中时改遣他人，咸通时皇帝只表示嘉许，两件事保留不同结果，使人能看到官员发言不必然导致同样的施政后果。", "xiao court chron", "@v297_li_sui_review xiao_counsel", [yi, "t_xuanzong_late"]),
    ],
    wen: [
        ("族传记一人，官书按年记一个镇", "旧传温璋附于父温造传，着重写仕历和后来的中枢任事。武宁军中的人事冲突，编年写得更细，还交代在徐州之前田牟的处理方式。两类材料的叙事重点不同。辨履历时可先用本纪和编年的七月定位被逐，再以列传补其他任职。", "wen chron new old", "wen_expelled", [yi, wang]),
        ("徐州改隶发生在谁任上", "朝廷在王式接替后重新分配徐、泗、濠、宿，把部分士兵分隶不同的军政单位。次年有徐州改为支郡等文书，后又复设观察府。温璋离任在此前，因此不应把徐州后续建置都作为他治理期间的结果。", "chron old", "silver_sword xuzhou_reassigned xu_incursion xuzhou_return", [yi, wang]),
        ("从地方被逐到京兆任事", "列传记温璋后来任京兆尹，事迹重心转为都城治理。被军逐、外镇更换和回朝任职是不同层面的权力关系。徐州材料可见军人曾实际影响节帅的去留；官职如何改授又取决于仍掌任命权的朝廷。", "wen chron", "wen_expelled silver_sword", [yi, wang]),
    ],
    wei: [
        ("他曾如何报告洪州恢复秩序", "宣宗末江西观察使遭逐，韦宙受命接办。编年写他奏洪州恢复控制，可见军变结束是由主事者上报朝廷确认。后来他在岭南观察邻境的邕州和粮道时也是呈奏地方情况。这不是说两次乱事相同，而是官员在不同任地都有报告职责。", "court chron", "@v297_jiangxi_end annam_siege", [yi, zheng]),
        ("为什么第二年八月仍强调驻地", "韦宙请把兵屯在容、藤两州，理由是邕州可能受到进攻。在此之前容管又经历并入西道和部分旧州回归桂管。奏议列出的屯地能反映预判与保卫重点，并未确认实际调去多少人，也不能仅用后来的政区图来读。", "chron south", "wei_guard rong_grain", [yi, kang]),
        ("岭南军供牵涉哪些相邻路段", "韦宙在东道议西道及安南事务，因为援军走向和饷道关系到相邻辖境。由福建来的海粮以广州为目的地；西道又要顾邕州、容藤及靠近海门的军政调度。海运以支援军食为目标，韦宙并非提出海运方案的人。这张军粮网络跨越他本人所辖地区，各令须分别看承办者。", "chron old later_decree", "sea_grain rong_grain haimen_setup", [chen, song]),
    ],
    liu: [
        ("馆驿任命怎样触到台谏的职分", "吴德应等改掌馆驿后，台谏援引御史巡驿的旧例，说明异议着眼于谁检查各地驿传。刘蜕反驳敕命既行不可改的说法，把争议从某人任职引向皇帝是否可以撤回自己的命令。编年记其建议未被听从。", "chron", "courier_review", [xiao, yi]),
        ("他与张云的奏议各有论点", "刘蜕批评令狐滈过去以无官身份干预宰相权务。张云另将安南任命与受赂指控联系。两人所提出的指控不能相互当作独立证明。此后令狐滈改职，次年令狐绹申诉，谏官受贬，说明任用争议还有后续。编年记刘蜕转任华阴令；这和此前反对馆驿改制是不同事件。", "chron old", "linghu_request", [yi, ling]),
        ("三次奏议分别在争什么", "刘蜕就宴游、馆驿以及左拾遗任用接连发言。前一件发生于边战频繁时，其余指向监察与人事。萧倣则在上一年谈宫中佛事与听政。这些奏议都以劝谏为目的，受命的职官、可考日期和朝廷答复仍各有分别。", "chron xiao old", "liu_counsel courier_review linghu_request", [xiao, yi]),
    ],
    zheng: [
        ("邕州为什么成为援兵会合处", "编年在蔡袭告急后明写荆南、湖南与桂管兵赴邕州，受郑愚节制。邕州是西道治所，兼有防邕与应援安南的任务。会合处、应援目的地和军报发出处是三个地点关系，不宜把敕发兵力写成都已进入交趾。", "chron old south", "zheng_support annam_siege", [cai, wei]),
        ("他接任的是怎样的地区", "前一年南诏军曾进入邕州，编年追述裁减外道换戍以及地方招兵不足。蔡京出任西道节度使又遭军逐。郑愚的任命发生在这些变动之后，可见换帅需要接手原有的防务缺口；旧纪和编年另有不同人事记法要辨。", "chron old new", "yong_falls cai_jing_expelled", [cai_jing, yi]),
        ("康承训接办后又有哪些调整", "咸通四年朝廷任康承训领西道，后来又把容管并入，以供军食。海门镇置行交州时，宋戎掌寄治，康承训兼军府差遣。郑愚请代解决的是主帅人选，军粮和寄治还需随其后军情继续调整。接任者所调兵员来自荆、襄、洪、鄂等地。从临近桂、邕各州的驻防，到几道兵士跨区驰援，朝廷同时在处理不同尺度的军需。", "chron south kang", "kang_to_yong rong_grain haimen_setup", [kang, song]),
    ],
    shilong: [
        ("离开朝贡与恢复遣使之间并非空白", "官书在人物继位后记录国号、年号和唐廷庙讳争议，还保存杜悰请派吊祭使的议程。到了交趾易手之后，南诏与唐之间也继续以书信、奏报和使者相接触。关系虽经历战争和礼仪失和，不能把整个阶段只写成一条连续断绝的叙述。", "south chron", "@v297_nanzhao_court du_south annam_siege", [yi, cai]),
        ("安南战事之外的道路与供给", "樊绰的书按路线记入境关隘、跨江桥梁和各地物产，可与南诏传写到的官吏、军队、使节并读。战争条目中的军数不能解释每个地方的农业、贸易和运输。读世隆一朝既要追踪政权关系，也有必要保留各地条件和见闻的局限。譬如书里记录不同山川的物产，对应的地名和记程仍需校勘。", "south fan_road fan_market", "fanchuo_book jiaozhi_falls", [fan, yi]),
    ],
}
for pid, details in more_chapters.items():
    chapters[pid].extend(details)

article_metadata = {pid: (title, summary, keys) for pid, _, _, summary, keys, title in profiles}
article_metadata[shilong] = ("世隆继位后，南诏为何与唐交战", tables["people"][shilong]["summary"], "south chron fanchuo")
for pid, sections in chapters.items():
    if pid in article_metadata:
        title, summary, keys = article_metadata[pid]
        article = put("articles", pid, title=title, dek=summary, sections=[], sources=sources(keys))
    else:
        article = tables["articles"][pid]
    prefix = f"{pid}_v298_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    entries = [
        dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读", people=people,
             events=[eid(key) for key in events.split()], sources=sources(keys))
        for index, (title, body, keys, events, people) in enumerate(sections, 1)
    ]
    if pid == yi:
        article["sections"][4:4] = entries
    else:
        article["sections"].extend(entries)
    extend(article, "sources", sources(" ".join(section[2] for section in sections)))
    extend(tables["people"][pid], "sources", article["sources"])

existing_relief = tables["events"]["v51t_annam_relief"]
existing_relief.update(
    year="咸通四年七月（863）", title="唐廷减安南受害户税并放宽茶药交易",
    body="咸通四年七月诏免安南遭劫地本户两税及丁钱二年，准商人往来溪洞经营茶药；廉州珠池允许百姓采珠。",
    impact="诏针对安南特定受害户和商贸通路。茶药与珠池各有适用范围；逐户减免与实际贸易量没有随诏保存。",
    people=[yi, song], peopleRoles={yi: "颁诏时期皇帝", song: "同诏中受命查访海门流离者"},
    objects=[trade, jiaozhi], sources=sources("old new"),
)
extend(tables["events"]["v51t_annam_recovery"], "objects", [jiaozhi, routes])
extend(tables["events"]["v43t_pangxun"], "objects", [xuzhou])
extend(tables["events"]["v43t_yizong_bone"], "objects", [temple])
extend(tables["events"]["v297_jiaozhi_lost"], "objects", [jiaozhi])
extend(tables["events"]["v297_li_sui_review"], "people", [xiao])
tables["events"]["v297_li_sui_review"]["peopleRoles"][xiao] = "封还岭南任命制书的给事中"

relations = [
    (yi, zhang, "在咸通年间奏报凉州的归义军节度使", "张议潮奏报凉州时在位的皇帝", "敦煌奏文和两部史书对事件的系年有别。", "chron new liang"),
    (yi, cai, "在位时受命守安南的经略使", "任安南经略使时在位的皇帝", "咸通三年接任，次年城陷时死。", "chron new"),
    (yi, cai_jing, "提出岭南东西分道的节度使", "分岭南东西道时在位的皇帝", "在邕州被军人所逐，编年与新纪系月不同。", "chron new old"),
    (yi, fan, "从安南幕府撰南诏、云南著述的官员", "樊绰任事和撰书时在位的皇帝", "当时见闻与文献材料保存在《蛮书》。", "chron fan_editions"),
    (yi, chen, "建议由福建取海路运米的润州人", "陈磻石提出海运办法时在位的皇帝", "建议见编年，执行问题另见编年及次年诏文。", "chron later_decree"),
    (yi, song, "海门行交州刺史与经略使", "安南官署寄治时期在位的皇帝", "受诏查访抵达海门的将吏与士兵。", "chron old"),
    (yi, xiao, "进谏请罢宫中讲筵的吏部侍郎", "萧倣就宫中礼佛进谏的皇帝", "四寺设坛和宫中讲席各有记载。", "xiao chron"),
    (yi, wen, "徐州被逐后改任邠宁的温璋", "徐州军逐帅时在位的皇帝", "《新唐书》和编年均载咸通三年七月被逐。", "chron new wen"),
    (yi, wei, "建议防邕与护饷道的岭南东道主帅", "岭南分道和安南调兵时在位的皇帝", "韦宙的奏议讨论救交趾是否会使邕管防守空虚。", "chron south"),
    (yi, liu, "就边务与馆驿进谏的左拾遗", "刘蜕进谏所面向的皇帝", "用兵、游宴及馆驿巡察分别有记。", "chron old"),
    (yi, shilong, "咸通初多次与唐交兵的南诏君主", "当时与南诏交战的唐朝君主", "登位、册礼与边境冲突可按时段查。", "south chron"),
    (yi, zheng, "邕州再急时请改用武臣的西道节度使", "向邕州改派武臣时在位的皇帝", "郑愚后由康承训接办西道防务。", "chron south"),
    (cai, fan, "交趾陷落时携其印渡江的幕僚", "樊绰任安南幕僚时的主官", "编年及《新唐书》南诏传均见携印事。", "chron south"),
    (cai, cai_jing, "在撤兵和节省饷运上与其意见相反的蔡京", "要求驻兵留守的安南经略使", "一人请撤兵，一人请留五千。", "chron south"),
    (wen, wang, "在徐州接替其职务的王式", "在徐州遭逐、由王式接替的前任", "温璋改赴邠宁后王式带两镇兵赴徐州。", "chron new"),
]
period = "咸通二至四年"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [
    row for row in data["associations"]
    if row["period"] != period or (row["from"], row["to"]) not in pairs
]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append(dict(**{"from": a, "to": b}, role=role, inverse=inverse,
                                     note=note, period=period, sources=sources(keys)))

context = tables["reignContexts"][yi]
extend(context, "people", [*(row[0] for row in profiles), shilong, zhang])
extend(context, "sources", sources("chron old south sons new"))
tang = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section_id = "tang-xiantong-networks"
tang["sections"] = [section for section in tang["sections"] if section["id"] != section_id]
tang["sections"].append(dict(id=section_id, title="咸通初年，河西守城与岭南转运",
    text="河西的张议潮奏文回顾861年克凉州，《新唐书》记862年克复，《资治通鉴》记863年三月奏报。河西城防还要面对谁来驻守、如何通往灵州。南方则在862年分岭南为东西道，交趾失守后，把安南都护府寄置海门。\n\n军粮从湘江经澪渠转运耗力，陈磻石另请由福建海运至广州。编年同时记商船被征、货物弃岸及舟工遭索赔。同一年的救恤诏要求查访流离者，并规定减免受害户税和放宽茶药交易。樊绰《蛮书》另记道里、桥梁与物产，保存了战局之外的南方生活。\n\n同一时期，徐州武宁军逐帅。朝廷让王式用曾赴浙东的忠武、义成兵接办，又把徐、宿、泗、濠分置。军队在不同驻地之间往来，州县则随整军重新划归。后来的南方戍役仍要从兵员征调、供给与轮换分别看。",
    sources=sources("old chron new liang fan_road fan_market later_decree")))
extend(tang, "sources", sources("old chron new liang fan_road fan_market later_decree"))

data["version"] = 272
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
