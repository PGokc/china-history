#!/usr/bin/env python3
"""Separate the phases of the Sui eastern capital, its waterways and granaries."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (189, 190)

emperor, kai, so = "sui_yangdi", "sui_yuwenkai", "sui_yangsu"
zhao, xiao, niu = "sui_yangzhao", "sui_xiaohou", "sui_niuhong"
you, tong = "sui_gongdi_you", "sui_gongdi_tong"
new_sources = {
    "t180": ("《资治通鉴》卷一百八十·隋纪四", "https://zh.wikisource.org/wiki/資治通鑑/卷180", "604至607年的并州、东京、通济渠与邗沟、官仓和大业律。役丁及仓窖数字属于文献记载。"),
    "t181": ("《资治通鉴》卷一百八十一·隋纪五", "https://zh.wikisource.org/wiki/資治通鑑/卷181", "永济渠、江南河与后来向涿郡输粮的编年记载。工程与实际使用分年。"),
    "gate": ("洛阳市考古研究院·应天门遗址保护复原工程", "https://lykgyjy.cn/wenwubaohu/711.html", "宫城南门的多次发掘及现代两期保护复原。展示建筑包含现代工程。"),
    "store": ("洛阳市考古研究院·含嘉仓、回洛仓保护", "https://lykgyjy.cn/wenwubaohu/710.html", "两处仓址的位置、出土证据与保护展示，回洛仓位于隋唐洛阳城外东北部。"),
    "warehouse": ("中国世界文化遗产监测预警总平台·帝国仓窖", "https://www.wochmoc.org.cn/contents/28/295.html", "回洛仓的隋代漕仓性质及仓城格局，与唐代含嘉仓的实物证据相区别。"),
}
sources = {key: "v216_" + key for key in new_sources}
source_ids = set(sources.values())
data["sources"] = [source for source in data["sources"] if source["id"] not in source_ids]
data["sources"].extend(dict(id=sources[key], title=title, url=url, note=note)
                       for key, (title, url, note) in new_sources.items())
sources.update(annals="v50s_suishu3", food="v50s_suishu24", kai="v214_kai",
               zhao="v50s_suishu59", so="v215_yangsu", canal="v50s_canal",
               later="v50s_suishu4", law="v50s_suishu25", wife="v50s_suishu36")
# The longstanding source ID is referenced from saved content. Correct the volume in place.
old_kai = next(s for s in data["sources"] if s["id"] == "v50s_suishu50")
old_kai.update(title="《隋书》卷六十八·宇文恺等传",
               url="https://zh.wikisource.org/wiki/隋書/卷68",
               note="宇文恺在大兴、广通渠、仁寿宫、东都和明堂议制中的职责，以及阎毗的履历。")

def refs(keys):
    return [sources[key] for key in keys.split()]

rows = [
    ("bingzhou", 604, "仁寿四年（604）", "军事", "汉王杨谅在并州起兵",
     "杨广继位后，掌并州的弟弟杨谅发兵，杨素奉命讨平。杨谅降后被削为庶人，幽禁至死。",
     "杨谅本已有州镇与属官。即位诏令与诸王接受新君是两件事，并州动乱发生在改元大业之前。",
     {emperor: "命杨素平定", so: "奉命统兵"}, "annals so t180"),
    ("ding", 604, "仁寿四年（604）", "经济", "改变课役对象和成丁年龄",
     "杨广即位后，免除妇人及奴婢、部曲的常课，定男子二十二成丁。课是按身份和户籍等征收的常规负担。",
     "常课免除仍可与临时征发并存。605年通济渠与608年永济渠的征役记载均涉及女性。",
     {emperor: "颁行课役规定"}, "food t180 t181"),
    ("heir", 605, "大业元年（605）", "政治", "留守大兴的杨昭被立为太子",
     "杨广赴洛阳时，晋王杨昭留守西面的京师大兴。大业元年改元后，杨广立萧皇后所生杨昭为皇太子。",
     "杨昭的职责包含守京与储位两面。东面营建新城时，西京的政务和防务仍然运转。",
     {emperor: "立太子的皇帝", zhao: "留守京师、受册为太子", xiao: "杨昭生母，受册为皇后"}, "zhao annals t180"),
    ("v50s_luoyang", 605, "605—606年", "政治", "东京从开工到入城",
     "604年先有建东京的诏令。605年杨素、杨达和宇文恺奉命营建，606年正月本纪记东京成，四月杨广由伊阙入城。",
     "大业初史书称新都为东京，609年改称东都。正月记城成，不等于所有坊、市、仓和宫殿在这一刻一并定型。",
     {emperor: "下诏并入新都", so: "营作大监", kai: "营东都副监"}, "annals food kai t180 gate"),
    ("move", 605, "大业元年（605）", "社会", "迁居民和商人到东京",
     "营建东京时，朝廷迁一批原有城郭居民及各州富商大贾入城。关于其中一批居民的原属地，《隋书》与《通鉴》记载有别。",
     "新都还需要住户和买卖。文献能确认迁人诏命，概称的户数、不同家庭得到的居地及迁后生计难以逐户还原。",
     {emperor: "在位皇帝"}, "annals food t180"),
    ("v50s_canal", 605, "大业元年（605）", "经济", "通济渠由洛水接黄河、淮河",
     "605年，通济渠从洛阳西苑导谷水、洛水入黄河，又由板渚引黄河水东南通淮。《通鉴》记皇甫议奉命发河南、淮北民开渠。",
     "开凿利用河流和旧水道，线路分段接续。宇文恺负责过开皇广通渠与东京营建，此条史料所记通济渠发役人是皇甫议。",
     {emperor: "下诏发役"}, "annals t180 food canal"),
    ("hangou", 605, "大业元年（605）", "经济", "邗沟由山阳接入长江",
     "朝廷另征淮南民整治邗沟，从山阳到扬子入江。邗沟把淮河与长江之间的航路接起来。",
     "通济渠与邗沟同年兴修，经过不同河段、征发不同地区的人。这一段也有早于隋代的水运基础。",
     {emperor: "在位皇帝"}, "t180 canal"),
    ("v50s_canal_labor", 605, "605—608年", "社会", "修城、开河和供顿摊到沿线州县",
     "605年东京营造和通济渠发役同时展开。另有州县接力运木、江都巡幸沿途供膳。608年开永济渠，编年史记征发延及女性。",
     "出夫、运材、供食是不同负担。文献所举人次与死伤比例难以全面复核，也不能把运河劳役和东京施工的数字相加。",
     {emperor: "组织营建与巡幸", so: "总监东京营造", kai: "参与东京营造"}, "annals food t180 t181"),
    ("jiangdu", 605, "605—606年", "社会", "首次乘龙舟赴江都及江淮给复",
     "605年八月杨广乘舟赴江都，同年十月诏扬州给复五年、旧总管所领区域给复三年，606年三月离江都。",
     "给复是一定时期的优免，巡幸沿线州县又承办饮食物资。诏书可以说明优免对象，不能单独据此计算居民承担的净负担。",
     {emperor: "巡幸并颁给复诏"}, "annals food t180"),
    ("clothing", 606, "大业二年（606）", "文化", "杨素、牛弘与宇文恺制定舆服",
     "杨广命杨素、牛弘、宇文恺、虞世基和许善心等制定舆服。条文区分文武官所用衣冠、车驾及佩饰。",
     "东都建成与朝廷礼仪的调整相互交错。舆服规定涉及朝廷等级，也需要作坊制作与地方供料。",
     {emperor: "下诏制定", so: "奉诏官员", niu: "奉诏官员", kai: "奉诏官员"}, "annals t180"),
    ("v50s_luoyang_granary", 606, "大业二年（606）", "经济", "洛口仓和回洛仓分设两地",
     "《通鉴》记洛口仓设在巩县东南高地，回洛仓在洛阳城外北面。回洛仓遗址在今洛阳市瀍河区，仍见仓城与仓窖。",
     "洛口仓与兴洛仓是同一仓的两种叫法，回洛仓是另一处。郊外仓城承担漕粮储存，考古所见仓窖不能直接折算为某年库存。",
     {emperor: "在位皇帝"}, "t180 food store warehouse"),
    ("v50s_yangzhao_death", 606, "大业二年（606）", "政治", "杨昭去世，三子分封",
     "杨昭从大兴到东京觐见，七月病逝于行宫。八月，杨广封杨倓为燕王、杨侗为越王、杨侑为代王。",
     "三人受封为王，杨昭的太子之位此后未再有人继任。隋末在大兴、东都分别拥立杨侑和杨侗，是十余年后新的政局。",
     {emperor: "命封三个孙子", zhao: "去世的太子", you: "受封代王", tong: "受封越王"}, "annals zhao t180"),
    ("law", 607, "大业三年（607）", "政治", "颁大业律，改州为郡",
     "牛弘等所修大业律在607年颁行。同月，朝廷又改州为郡，更定度量衡与部分官制。",
     "改律与改地方名称有不同依据。《通鉴》称时人一度欢迎法条转宽，又记后来急徭之下部分官吏不复依法办事。",
     {emperor: "颁布律令", niu: "主持修律的官员"}, "annals t180 law"),
    ("yongji", 608, "大业四年（608）", "经济", "永济渠引沁水，北接涿郡",
     "608年开永济渠，引沁水南接黄河，北通涿郡。与605年通淮入江的线路合看，可以分辨新工程服务的方向。",
     "611年已有经此赴涿郡和征船运粮的编年记载。开渠、通航和大规模军粮运输分属不同年份。",
     {emperor: "下令开渠"}, "t181 annals"),
    ("east", 609, "大业五年（609）", "政治", "东京改称东都",
     "大业五年正月，杨广下令改东京为东都，当月又自东都返京师大兴。",
     "洛阳获得新称时，大兴仍在运作。杨广、太子与官署在两地之间的移动，比用单一迁都年份更能说明两京怎样并存。",
     {emperor: "改称东都"}, "annals"),
    ("jiangnan", 610, "大业六年（610）", "经济", "由京口向余杭整治江南河",
     "大业六年冬，朝廷命从京口至余杭整治江南河，并安排驿宫与沿途供顿，《通鉴》把此举与拟东巡会稽相连。",
     "这条航路在长江以南。诏令可以确定兴修意图，不能证明各河段同日施工或同日通航。",
     {emperor: "下令整治水道"}, "t181 canal"),
]
event_ids = {key: key if key.startswith("v50s_") else "v216_" + key for key, *_ in rows}
events = {event["id"]: event for event in data["events"]}
for key, year, date, category, title, body, impact, roles, evidence in rows:
    eid = event_ids[key]
    if eid not in events:
        events[eid] = dict(id=eid, kind="历史事件")
        data["events"].append(events[eid])
    events[eid].update(title=title, year=date, sortYear=year, category=category,
                       body=body, impact=impact, people=list(roles), peopleRoles=roles,
                       sources=refs(evidence))

readings = {
    emperor: [
        ("从晋王到新君，并州还未服从", "杨广原以晋王身份统率灭陈诸军，600年杨勇被废后才入东宫。604年文帝卒于仁寿宫，杨广即位，弟弟汉王杨谅却在并州起兵。杨素奉命出兵，并州事平后，杨谅被幽禁。废立、即位和地方接受新君各有年月。至于文帝病榻上的谈话，几部传记立场不同，单凭这些文字无法还原死因。", "annals so t180 wife", "@v50s_depose_yong @v50s_accession_604 bingzhou", [so, "sui_wendi", "sui_yangyong"]),
        ("两京并行，杨昭留守大兴", "604年杨广先往洛阳，留晋王杨昭守大兴，605年立他为太子。洛阳方面，杨素总领工程，杨达和宇文恺同奉诏营建，朝廷还迁居民和富商来填充城郭。史书606年正月记东京成，四月才记皇帝仪仗入城。建都诏、施工、入城与609年改称东都相隔数年，大兴仍有朝廷事务。", "annals t180 zhao kai", "heir v50s_luoyang move east", [kai, zhao, so]),
        ("通济渠和邗沟怎样接上", "605年先从洛阳一侧沟通谷、洛水与黄河，又由板渚借黄河水东通淮河。到淮河还不能直接进长江，朝廷另征淮南民整治山阳到扬子的邗沟。两项兴修用到不同河流、旧道和役夫。旧记载把通济渠河南、淮北发役交给皇甫议；宇文恺的同期任务是营东京，不能把他主持广通渠的履历挪到通济渠。", "annals t180 kai canal", "v50s_canal hangou v50s_luoyang", [kai, "sui_wendi"]),
        ("粮船卸粮以后，仓设在哪里", "运河接通水系以后，还须把粮从船上转到仓内。大业二年，河道沿线设洛口仓，东京城外设回洛仓，两处各有仓城。回洛仓考古确认了窖与仓城，能看见储粮需要成组的设施和管理。文献所记窖数是当时的叙述口径；探明的遗迹数与某年实存粮食也不能相互换算。", "t180 food store warehouse", "v50s_luoyang_granary v50s_canal", [kai, so]),
        ("常课免除以后，临时征役仍在", "新君即位后定男子二十二成丁，并除去妇人等人的常课。605年通济渠记有男女赴工，608年永济渠又记男丁不足而役及妇人。两类文字分别记日常课征与临时动员。修城时，州县还要接力送木；巡幸时，沿途又须供膳。江淮部分地方获给复，与这些临时负担可以同时发生。", "annals food t180 t181", "ding v50s_canal_labor jiangdu yongji", [so, kai]),
        ("北到涿郡，南向余杭", "608年开永济渠，由沁水一带南接黄河、北达涿郡；610年朝廷命整治京口至余杭的江南河。前者增加北向运输能力，后者延伸长江以南的航路。611年才有杨广从江都乘船赴涿郡及征船运仓粮北上的记载。依次分清施工、使用与军事征运，可以理解一条渠怎样从工程变成运输线路。", "annals t181 canal", "yongji jiangnan @v50s_koguryo_mobilization", [kai]),
        ("新律颁行遇上更多临时差役", "大业三年，牛弘等修定的新律颁行，同月又改州为郡，调整度量衡。中央出台更宽的条文，并不保证临时征发依条文运转。《通鉴》把颁新律时的欢迎与后来官吏逼民应役并列记载。读新政时既要看成文规则，也要看哪一级官署可以实际征发人力、要求交付物资。", "annals t180 law", "law v50s_canal_labor", [niu]),
    ],
    kai: [
        ("大兴与东京，各有营作分工", "宇文恺在开皇年间是大兴营建副监、广通渠督办官。到了大业初年，他和杨素、杨达同受营东京之命，再任营建副监。《隋书》对他所长着墨较多，诏命则能辨认工程组织。能确认宇文恺参与新都规划和营造，具体到一座坊门或一段水渠，仍需各自的史料支持。", "kai annals t180", "@v50s_daxing v50s_luoyang", [emperor, so]),
        ("从宫城南门看城市，也看年代", "应天门遗址是隋唐东都宫城正南门遗存，洛阳市考古研究院在城门位置多次发掘。门址所见的门楼、朵楼、阙楼及相接廊庑，有助于认识宫城入口怎样组织礼仪空间。门址历经唐宋，今天所见展示还有现代保护复原，不能把眼前的全部形制当成605年刚开工时的原物。", "kai gate annals", "v50s_luoyang east", [emperor, so]),
        ("衣冠、车辆也需要设计和供料", "606年朝廷命宇文恺与牛弘、杨素等制定舆服。文武官出行所需并不相同，服章、佩饰和车驾体现官阶。史书还记朝廷为了仪仗向州县征取羽毛等物。由一条舆服规定到作坊制成实物，其间有料源和人工，更能看出大型礼仪背后的日常负担。", "annals food kai", "clothing v50s_canal_labor", [emperor, niu, so]),
    ],
    zhao: [
        ("杨坚为何把孙子带在宫中", "杨昭是杨广和萧氏的长子，《隋书》记他幼时由祖父杨坚命养于宫中。史家借幼年避开祖父扶靠或不愿婚后出居的故事来称许他。这样的故事能说明传记作者期待储君具备的德行。若梳理生平，封河南王、改晋王与出任雍州牧是更容易互核的职务线索。", "zhao", "heir", [emperor, xiao, "sui_wendi"]),
        ("新都在东，太子留守大兴", "杨广即位后赴洛阳，杨昭以晋王身份留守京师。605年杨昭受册为太子，仍有西面政务需要照应。彼时东京工程加紧，宫室和仓城逐项营造，皇帝又在江都一度停留。杨昭的留守说明即使新都建起，朝廷还须在旧都安排人员接应政务。", "zhao annals t180", "heir v50s_luoyang jiangdu", [emperor, kai]),
        ("大业二年，短暂的东宫告终", "606年杨昭自大兴往东京觐见，希望获准多留一段时间，传记记杨广没有同意。七月太子卒于行宫，次年葬庄陵。哀册留下葬礼的纪年，也使用了追悼文体的赞语。至于本传中让巫者判断病因的片段，只能说明当时被记录的做法，无法据此确定死因。", "zhao annals t180", "v50s_yangzhao_death", [emperor, xiao]),
        ("三位皇孙封王，太子仍空缺", "杨昭死后，杨倓为燕王、杨侗为越王、杨侑为代王。三人的母亲不同，封王也没有使任何一人成为皇太子。隋末局势分裂后，杨侑在大兴被李渊拥立，杨侗在杨广死后由洛阳官员拥立。兄弟名分帮助理解他们的资格，拥立发生的原因还要看各地掌握朝廷和军队的人。", "zhao annals later", "v50s_yangzhao_death", [emperor, you, tong]),
        ("从哀册读官职，也读礼仪", "虞世基撰的哀册把死亡和迁葬分别纪年，又用典故概括杨昭在藩地、雍州与东宫的经历。这类文书有仪式用途，对月份和称谓可以与本纪对照，对人物性格则应留意称颂的格式。把它同留守大兴的记载并读，能还原他承担过的职责：杨广外出期间，西面的京师仍需有人坐镇；太子递补朝廷运转的安排，也随着杨昭的死亡而中断。", "zhao annals", "heir v50s_yangzhao_death", [emperor, xiao]),
    ],
}

def unique(items):
    return list(dict.fromkeys(items))

people = {person["id"]: person for person in data["people"]}
for article in data["articles"]:
    pid = article["person"]
    if pid not in readings:
        continue
    chapters = [
        dict(id=f"{pid}_v216_{index}", title=title, text=body, kind="史实与解读",
             sources=refs(evidence),
             events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()],
             people=related)
        for index, (title, body, evidence, linked, related) in enumerate(readings[pid], 1)
    ]
    previous = [section for section in article["sections"] if "_v216_" not in section["id"]]
    if pid == emperor:
        # Keep the article's later-reign chapters until that period is revised.
        previous = [section for section in previous if section["title"] in ("人物关系与实物证据", "史料边界")]
        article["sections"] = chapters + previous
    elif pid == kai:
        insert_at = next((i for i, section in enumerate(previous) if section["title"] == "行动与转折"), len(previous))
        article["sections"] = previous[:insert_at] + chapters + previous[insert_at:]
    else:
        article["sections"] = chapters
    article["sources"] = unique(s for section in article["sections"] for s in section["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

for context in data["reignContexts"]:
    if context["person"] == emperor:
        context["events"] = unique(context["events"] + list(event_ids.values()))
        context["people"] = unique(context["people"] + [so, zhao, niu])
        context["sources"] = unique(context["sources"] + refs("t180 t181"))

relationships = {
    so: ("并州讨平与东京营作", "杨素受命领军平并州，次年成为东京营作大监。", "annals so t180"),
    zhao: ("留守大兴的皇太子", "杨昭曾留守京师，605年受册；606年在东京病逝。", "annals zhao"),
    niu: ("参与制定舆服与修律", "牛弘参与大业二年舆服制定和次年颁行的修律工作。", "annals t180 law"),
}
period = "604—607年"
data["associations"] = [
    a for a in data["associations"]
    if not (a["from"] == emperor and a["to"] in relationships and a["period"] == period)
] + [
    dict(role=role, inverse="在位皇帝", period=period, note=note, sources=refs(evidence),
         **{"from": emperor, "to": actor})
    for actor, (role, note, evidence) in relationships.items()
]

profile = next(profile for profile in data["dynastyProfiles"] if profile["id"] == "sui")
section = next(section for section in profile["sections"] if section["id"] == "sui-network")
addition = "606年，洛口仓设在巩县一带，回洛仓设在洛阳城外。水路只是粮食到达的一段路程，卸粮、入窖和再发放各需设施与人手。同年杨广从伊阙进入东京，杨昭此前仍在大兴留守。两京与郊外漕仓一起看，才能看清这里的政务和粮运怎样接续。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section.get("sources", []) + refs("annals t180 t181 store"))
profile["sources"] = unique(profile["sources"] + section["sources"])

sites = [
    dict(id="v216_obj_gate", title="隋唐洛阳城应天门遗址", subtitle="宫城南门的遗址与保护复原",
         symbol="building.columns", dynasties=["sui", "tang"], people=[emperor, kai],
         body="大业元年开始营建东京，后来称为东都。洛阳城宫城正南门的遗址，今天位于周公庙附近。洛阳市考古研究院多次发掘门址，辨认出门楼、朵楼、阙楼及其间的廊庑。把相连的遗存放在一起，可以理解进入宫城的人怎样经过有等级差别的空间。",
         note="应天门一带历经隋唐宋使用。今日可见的道路铺装、城墙和门道部分经过现代保护复原，发掘遗址与保护展示部分需分别辨认。",
         sources=refs("gate annals kai")),
    dict(id="v216_obj_huiluo", title="回洛仓遗址", subtitle="隋代洛阳城外的漕粮仓城",
         symbol="building.columns", dynasties=["sui"], people=[emperor],
         body="回洛仓位于隋唐洛阳城东北部，今洛阳市瀍河区。《资治通鉴》记载大业二年在洛阳城北设回洛仓。遗址保存仓城格局和成组的仓窖，粮食入城之前可以在城外储存、调拨。它与巩县一带的洛口仓同属东都周边的漕仓体系，各有位置和职掌。",
         note="已发现的仓窖可以和文献中的仓址核对，窖数、容量、某一年的实储粮数各有不同证据。回洛仓也应和保存大量唐代漕运物证的含嘉仓分开辨认。",
         sources=refs("store warehouse t180 food")),
]
site_ids = {site["id"] for site in sites}
data["objects"] = [obj for obj in data["objects"] if obj["id"] not in site_ids] + sites
canal = next(obj for obj in data["objects"] if obj["id"] == "v50s_obj_canal")
canal["body"] = "隋代沿不同河流和旧道分年整治水路。605年通济渠由洛水经黄河接淮，邗沟由淮至江。608年永济渠北接涿郡，610年朝廷又命整治京口至余杭的江南河。水道连通后，途中还要靠港口装卸、漕仓储粮。隋唐两代继续使用、整治这些水路。"
canal["note"] = "今天的大运河世界遗产包含多个时代兴修的河段。隋代诏令记录了兴修时间，遗址和后代文献可以继续帮助辨认哪些线路后来沿用或改道。"
canal["people"] = [emperor, "sui_wendi"]
canal["sources"] = refs("canal annals t180 t181")

data["version"] = 190
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
