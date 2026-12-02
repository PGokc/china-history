#!/usr/bin/env python3
"""Connect the three Daye campaigns to household burdens, people and granary archaeology."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (190, 191)

yang, xuan, zhang, mi = "sui_yangdi", "sui_yangxuangan", "sui_zhangxutuo", "sui_limi"
so, kai, tong, you = "sui_yangsu", "sui_yuwenkai", "sui_gongdi_tong", "sui_gongdi_you"
new_sources = {
    "t182": ("《资治通鉴》卷一百八十二·隋纪六", "https://zh.wikisource.org/wiki/資治通鑑/卷182", "612至614年战事、黎阳督运、东都留守、追究杨玄感党与，以及地方起兵。"),
    "goguryeo": ("《隋书》卷八十一·高丽传", "https://zh.wikisource.org/wiki/隋書/卷81", "高句丽守城、第二次撤兵及第三次请和。《高丽传》首次战事起年与本纪的备战、出兵口径有别。"),
    "arch": ("北京大学中国考古学研究中心·黎阳仓与回洛仓发掘成果", "https://csca.pku.edu.cn/info/1008/1393.htm", "大伾山北麓的仓城、仓窖、沟壕与漕运渠道，以及不同阶段的勘探范围。"),
    "field": ("新华社·黎阳仓考古现场报道", "https://www.xinhuanet.com/politics/2012-12/20/c_114092593.htm", "2012年发掘进展及发掘负责人刘海旺对漕运和仓城地层的说明。"),
}
sources = {key: "v217_" + key for key in new_sources}
source_ids = set(sources.values())
data["sources"] = [item for item in data["sources"] if item["id"] not in source_ids]
data["sources"].extend(dict(id=sources[key], title=t, url=u, note=n)
                       for key, (t, u, n) in new_sources.items())
sources.update(t181="v216_t181", annals="v50s_suishu3", later="v50s_suishu4",
               food="v50s_suishu24", xuan="v50s_suishu70", zhang="v50s_suishu71",
               heirs="v50s_suishu59", so="v215_yangsu", kai="v214_kai")

def refs(keys):
    return [sources[key] for key in keys.split()]

rows = [
    ("v50s_koguryo_mobilization", 611, "大业七年（611）", "社会", "从江淮征船夫，把仓粮送到涿郡",
     "朝廷调江淮以南的民夫与船只，把黎阳、洛口等仓的粮食运往涿郡。与此同时，东莱造船，其他州郡还承担车具和军中物资。",
     "611年的征发主要为随后正式出师作准备。粮到何处和沿途有多少人服役，是两个不同问题。编年记载有死亡、脱逃和失农时的例子，各地不必照同一比例推算。",
     {yang: "下令征发人力船只"}, "annals t181 food"),
    ("flood", 611, "大业七年（611）", "社会", "山东、河南水灾与秋收受损",
     "《隋书》本纪记当年山东、河南多郡受水灾，有百姓卖身求活。征船、运粮等命令与水灾发生在同一年。",
     "当时地名不能直接套用今天的省界。不同史料所记受灾郡数有出入，失收、粮贵与家庭离散也难按同一数字统计。",
     {yang: "在位皇帝"}, "annals t181 food"),
    ("wangbo", 611, "大业七年（611）", "文化", "王薄作《无向辽东浪死歌》",
     "《通鉴》记邹平人王薄聚众于长白山，并以《无向辽东浪死歌》号召避征役者。这里的长白山在今山东邹平一带。",
     "史料留下歌名和它的传播处境，缺少可确认的完整歌词。读到的主要是官史对地方反抗的描述。",
     {yang: "在位皇帝"}, "t181 t182 zhang"),
    ("v50s_koguryo", 612, "大业八年（612）", "军事", "杨广首次出师，萨水败后撤军",
     "大业八年正月隋军集于涿郡，随后围攻辽东。七月宇文述等所率军队在萨水败退，杨广下令班师。",
     "本纪所记的总集结兵数和萨水败后部分军队归队人数范围不同，不能相减得到整场战争的死亡数。古书记作高丽，此处指高句丽。",
     {yang: "下令出兵与班师"}, "later t182 goguryeo"),
    ("families", 612, "大业八年（612）", "社会", "出征家庭获准赈粮与助耕",
     "二月诏令郡县探访一部分从征者的家属，有缺粮者赈给，有田但难以自耕者，可劝多丁富室助耕。",
     "诏令反映出军役会让家庭同时缺粮、缺劳力。各县落实到多少户、能否赶上农时，现存记载不足以统一回答。",
     {yang: "颁诏的皇帝"}, "later food"),
    ("relief", 612, "约612年（第一次远征前后）", "社会", "齐郡张须陀先开仓后上报",
     "张须陀任齐郡丞时，遇辽东征役、岁饥和谷价上涨。属官主张等候诏命，他先发粮再奏报，朝廷事后未追究。",
     "从这个事例可见，仓有无粮与地方官敢不敢开仓各有条件。张须陀传没有交代此次发粮的确月及逐户数量。",
     {yang: "在位并知悉开仓", zhang: "主持开仓的齐郡丞"}, "zhang food"),
    ("merit", 612, "大业八年（612）", "政治", "下诏限制勋官转任职事官",
     "杨广回到东都后下诏，限制已有勋官名位者凭勋转任文武职事，并要求御史纠察吏部违规任用。",
     "勋官用来酬功，职事官承担具体政务。诏令说明朝廷试图区分酬功和实际行政能力，不能据此推定各地任官马上改变。",
     {yang: "在东都颁诏"}, "later t182"),
    ("hold", 613, "大业九年（613）", "政治", "杨侑镇大兴，杨侗与樊子盖守东都",
     "正月以代王杨侑、刑部尚书卫玄镇京师。三月杨广赴辽东，以越王杨侗和民部尚书樊子盖留守东都。",
     "两位皇孙同出杨昭一系，各有大臣参与政务。洛阳留守后来遇到杨玄感进兵，与617、618年的分别拥立属于不同阶段。",
     {yang: "安排两京留守", tong: "留守东都的越王", you: "镇守大兴的代王"}, "later heirs t182"),
    ("second", 613, "大业九年（613）", "军事", "再攻辽东，黎阳起兵后班师",
     "春夏隋军再度围攻辽东诸城。六月闻杨玄感已在黎阳起兵并迫近东都，杨广下令撤军。隋兵部侍郎斛斯政在这一阶段逃入高句丽。",
     "第二次撤军的紧迫原因来自隋朝后方。守城局势、撤军与斛斯政出走有先后，不能套用首次萨水败后的经过。",
     {yang: "再征并下令回师", xuan: "黎阳起兵者"}, "later t182 goguryeo"),
    ("v50s_xuangan", 613, "大业九年（613）", "军事", "杨玄感在黎阳督运时起兵",
     "杨玄感本奉命在黎阳督运，六月举兵，部分运夫和船工被卷入。他与李密等谋议，进攻东都，越王杨侗与樊子盖组织守城。八月杨玄感败死。",
     "督运职位使人力、仓粮与官府文书集中在黎阳。列传生动记述随从和父老，但不能把主动响应、胁从和领粮求生视为同一种选择。",
     {xuan: "督运官、起兵者", mi: "参与谋议", tong: "留守东都", yang: "召回军队处置"}, "later xuan t182 arch"),
    ("aftermath", 613, "大业九年（613）", "社会", "东都领过粮的百姓遭追究",
     "杨玄感败后，朝廷令有司追查党与。《通鉴》记处置波及东都围城时受过赈粮者，亦有家属被没入或流徙。",
     "从官府文书看，领粮往往被认作与起兵者相通。受粮本身并不能说明一个家庭是否参与作战，惩办的确数亦难从单书核定。",
     {yang: "下令追究党与"}, "later t182 food"),
    ("v50s_fiscal_overload", 613, "大业九年（613）", "经济", "关中按家产征用驴只",
     "《食货志》记朝廷按家产要求关中富户出驴，向伊吾、河源、且末等地运粮。同年另征诸州丁夫轮番赴辽西柳城营屯。",
     "役畜和丁夫都可由征发取得，朝廷账面支出并不能反映全部成本。这两项征运通向不同地方，不能把关中驴役一概写成输送高句丽战场。",
     {yang: "在位并颁征调命令"}, "food"),
    ("jiangnan", 613, "大业九年（613）", "军事", "刘元进、朱燮、管崇在江南各起兵",
     "余杭刘元进起兵，随后与朱燮、管崇会合，在吴郡建立政权。朝廷遣吐万绪、鱼俱罗率军讨伐。",
     "江南行动与杨玄感起兵在时间上交叠，参与者在获知黎阳事变前后作出各自选择，不能把他们都归成一个稳定的组织。",
     {yang: "命将讨伐"}, "later xuan t182"),
    ("eastern_counties", 614, "大业十年（614）", "军事", "张须陀在齐郡一带处置地方兵事",
     "《隋书》记张须陀受命应对左孝友等部，后升齐郡通守，又参与多郡事务。",
     "张须陀逐步承担跨郡军务。列传所见多为战斗与奖任，不能由胜负断定地方生活已经恢复。",
     {yang: "在位皇帝", zhang: "负责齐郡及周边军务"}, "zhang food"),
    ("third", 614, "大业十年（614）", "军事", "第三次出师，高句丽请和",
     "征调途中不断有人脱逃，多地兵员误期。高句丽遣使请和，送还斛斯政，杨广随后班师。隋再要求高句丽王高元入朝，高元没有前来。",
     "这一轮以交涉和撤军结束。请和与随后入朝、接管国土是不同层面的事情，双方皆受此前反复战争的消耗。",
     {yang: "受使并下令班师"}, "later t182 goguryeo"),
]
event_ids = {key: key if key.startswith("v50s_") else "v217_" + key for key, *_ in rows}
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
    yang: [
        ("涿郡集结以前，粮先从官仓运出", "611年杨广从江都北上，经永济渠至涿郡。同年秋，朝廷发江淮以南民夫和船只，运黎阳、洛口等仓粮。黎阳仓早在开皇年间便有设置，永济渠开通后又承担北运任务。郡县既要供给人和船，还有东莱造船、诸地制车等别项征发。同年河南、山东出现水灾，缺粮的家庭仍可能面对差役。", "annals food t181 arch", "v50s_koguryo_mobilization flood", [zhang]),
        ("第一次出师，哪些数字可以比", "612年正月大军集于涿郡，春夏围攻辽东诸城，七月萨水败后班师。本纪先报全国征集军数，后记特定军队败退后的归队情形。两段各在说不同范围的人，无法相减得到所有战死者的数量。另一道诏令要求郡县问候部分出征家庭，缺粮可赈、缺劳力可请邻里富户助耕，说明军籍之外还有家属的农事。", "later t182 goguryeo", "v50s_koguryo families", [zhang]),
        ("第二次撤兵的原因，在黎阳和东都", "613年杨广再出兵前，命杨侑与卫玄镇守大兴，并让杨侗与樊子盖留守东都。杨玄感在黎阳督办粮运，六月举兵迫近东都。边境军队收到消息后撤回，暂缓围城；与此同时斛斯政逃入高句丽。新都能否守住、仓粮能否按期发出，都牵动了远在辽东的军队。", "later t182 xuan heirs", "hold second v50s_xuangan", [xuan, tong, you]),
        ("领粮如何成了追查的依据", "围绕东都的争夺中，杨玄感一方曾开仓发粮。平定后，朝廷追查党与，竟把领过粮的百姓也列入处罚范围。战争的另一端，关中富户被按家产征用驴只，向西运粮，其他地方又有丁夫轮番到辽西营屯。政局的代价通过领粮、役畜和劳力落到各户，单看军费账目很难估计。", "t182 food xuan", "aftermath v50s_fiscal_overload", [xuan, mi]),
        ("第三次出师以请和、撤军结束", "614年仍有征兵令，途中逃亡、误期相继出现。高句丽受战事消耗，派使者请和并送回斛斯政，杨广随后撤军。后来隋要求高元入朝，高元未至，也没有第四次出师。读者可据当时的诏令与使者往来核对结果。隋朝称对方来降，高元仍留在本国，朝廷也没有接管高句丽。", "later t182 goguryeo", "second third", [xuan]),
    ],
    xuan: [
        ("杨素之子也做过地方官", "杨玄感是杨素之子，因父功早有品秩，后来任郢州、宋州刺史。列传记他在郢州调查属吏，按其表现处置。杨素去世后，杨玄感袭楚国公，后来任礼部尚书。他在613年能调动人手，与此前所处的礼部、勋贵和地方行政网络都有关系。家世能说明官位和交往，却不能单独解释一场起兵。", "xuan so", "@v50s_accession_604 v50s_xuangan", [so, yang]),
        ("黎阳是一处督运地点", "攻高句丽时，杨玄感奉命在黎阳督运。这个职位面对的既有仓粮，也有役夫、船工和沿线官署。史书记他与属官有意耽搁发粮，并在之后动员部分役夫。仓城、仓窖和漕运渠道可在遗址辨认，具体由谁在某日发出一船粮，仍须依赖文献，仓址本身不能回答。据编年史，仓区还有其他官员在办运粮，督运权也没有让所有在场者都听他号令。", "xuan t182 arch", "v50s_koguryo_mobilization v50s_xuangan", [yang, mi]),
        ("李密参与谋议，杨玄感攻东都", "杨玄感与李密早有交往，起兵后请他参与决策。列传保存两人意见不同的叙述，杨玄感最后将主要力量用在东都。洛阳此时由杨侗、樊子盖等留守，受到攻击却未陷落。不同传记保存的商议以成败来组织，文中完整对话不能视作当日逐字记录。", "xuan t182 later", "hold v50s_xuangan", [mi, tong]),
        ("从东都撤出，起兵两月即败", "朝廷回师后，东都各方援兵陆续到来。杨玄感离开洛阳西行，八月在閿乡一带败死。六月起兵、八月事平可以用本纪定位；列传与本纪对败死经过的写法并不相同。李密一度被俘，后来脱逃，继续其后的人生。由此可以把短期起兵和数年后瓦岗的兴起分开。", "xuan later t182", "second v50s_xuangan", [yang, mi]),
        ("领过赈粮，为什么也遭惩罚", "编年史记杨玄感一方围东都时开仓，有居民得到粮食；事后朝廷却把受粮与从乱相连。行动中还出现被征调的运夫、先来后离的官员，以及主动应募的人。官史所写响应人数无法划分这些群体，尤其不能从领取赈粮推定一家人的立场。", "t182 food xuan", "v50s_xuangan aftermath", [mi, yang]),
    ],
    zhang: [
        ("从随杨素出兵到任齐郡丞", "张须陀是弘农閿乡人，年轻时从史万岁出征。杨广继位后，杨谅在并州起兵，他随杨素处置并州战事。大业年间，张须陀出任齐郡丞。进入地方日常政务以后，他需要同时面对州县兵事、粮价和赈济。郡丞是郡中佐官，职责也不限于奉命出兵。", "zhang so later", "@v216_bingzhou relief", [so, yang]),
        ("齐郡粮贵，张须陀先开仓", "辽东征役之际，齐郡遇谷价上涨。属官担心未经诏命发粮会获罪，张须陀先开仓，随后才上报。《隋书》说杨广知道后未加追究；这只说明这次行动的后果。缺粮者能否等得起公文往返、仓粮由谁批准动用，是这个个案提供的具体问题。", "zhang food later", "relief families", [yang]),
        ("征役、谷价与王薄聚众", "编年史记王薄以《无向辽东浪死歌》招引避役者，聚众于邹平一带。张须陀传则接着记下齐郡与王薄等群体的对抗。粮荒时的开仓和地方官奉命维持秩序，可以发生在同一个郡。官史把几支队伍都用相似名目书写，加入各方的人所受处境并不相同。", "zhang t181 t182", "wangbo flood relief", [yang]),
        ("地方军务越出齐郡", "到大业十年，张须陀仍在山东一带领军，应对左孝友等多支力量，后来升任齐郡通守，又受命督办更大范围的地方讨捕。他有时出援邻郡，有时守本郡，由此可看到地方官需要跨过一郡的边界作出安排。左孝友投降后，张须陀又处理其他几支地方武装。列传记了战功和张须陀所受奖任，却没有说战事平息后农田何时复耕；这还须与食货志所记的征发和弃业并读。", "zhang t182 food", "relief wangbo eastern_counties", [yang]),
        ("后来与瓦岗军交战", "张须陀转任荥阳通守后，与翟让、李密所部交战，616年战死。李密曾在613年参与杨玄感起兵，数年后又出现在瓦岗争夺洛阳周边的战事中。张须陀死后，洛阳留守方面另派裴仁基接应其部。把这段经历放在齐郡开仓之后，可以分别看到地方军职和救荒职责。", "zhang xuan t182", "@v50s_wagang v50s_xuangan", [mi, tong]),
    ],
    mi: [
        ("从黎阳谋议到流亡", "李密出身曾有军功的家族，早年袭蒲山公，与杨玄感相交。613年他参与黎阳起兵的谋议，反对在东都未下、援军已至时急于称尊。杨玄感失败后，李密曾被俘又出逃。本传还记他逃亡间遭饥、曾改名授徒，身份和生活与从前很不相同。到瓦岗聚众并争夺洛口仓，已是后来的经历。", "xuan later t182", "v50s_xuangan aftermath @v50s_wagang", [xuan, yang, zhang]),
    ],
}

def unique(items):
    return list(dict.fromkeys(items))

people = {item["id"]: item for item in data["people"]}
for article in data["articles"]:
    pid = article["person"]
    if pid not in readings:
        continue
    chapters = [
        dict(id=f"{pid}_v217_{index}", title=title, text=body, kind="史实与解读",
             sources=refs(evidence),
             events=[key[1:] if key.startswith("@") else event_ids[key] for key in links.split()],
             people=related)
        for index, (title, body, evidence, links, related) in enumerate(readings[pid], 1)
    ]
    previous = [section for section in article["sections"] if "_v217_" not in section["id"]]
    if pid == yang:
        insert_at = next(i for i, section in enumerate(previous) if section["title"] == "人物关系与实物证据")
        article["sections"] = previous[:insert_at] + chapters + previous[insert_at:]
    elif pid == mi:
        article["sections"] = chapters + [section for section in previous if section["title"] != "生平坐标"]
    else:
        article["sections"] = chapters
    article["sources"] = unique(s for section in article["sections"] for s in section["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

context = next(item for item in data["reignContexts"] if item["person"] == yang)
context["events"] = unique(context["events"] + list(event_ids.values()))
context["sources"] = unique(context["sources"] + refs("t181 t182 goguryeo"))

profile = next(item for item in data["dynastyProfiles"] if item["id"] == "sui")
chapter = next(item for item in profile["sections"] if item["id"] == "sui-frontier")
overview = "611年，朝廷把黎阳等仓粮北运到涿郡，同时河南、山东多郡受水灾。612年萨水败后撤军，613年因后方杨玄感起兵再次撤军，614年则在高句丽遣使请和后班师。三次撤军经过各异；州县承办的征粮、征夫和赈济出征者家属也有各自的记录。"
if overview not in chapter["text"]:
    chapter["text"] += "\n\n" + overview
chapter["sources"] = unique(chapter.get("sources", []) + refs("annals later t181 t182"))
profile["sources"] = unique(profile["sources"] + chapter["sources"])

site = dict(
    id="v217_obj_liyang", title="黎阳仓遗址", subtitle="浚县大伾山北麓的漕运官仓",
    symbol="building.columns", dynasties=["sui", "tang"],
    people=["sui_wendi", yang, xuan],
    body="黎阳仓位于河南浚县大伾山北麓，东临黄河故道，西近永济渠水系。《隋书》记开皇三年置黎阳仓，原用于分段接运漕粮。611年这里的仓粮被调往涿郡，613年杨玄感受命在黎阳督运。考古辨认出仓窖、仓城、城壕和漕运水系，进仓、暂存和再运的过程都需要设施与人力。",
    note="黎阳仓有多期遗存，发掘所见大型建筑基址叠压在隋代窖址上，其年代可能在五代至北宋。发掘所见可说明布局和年代，无法直接还原613年某次调拨的粮数。",
    sources=refs("arch field food t181 xuan"),
)
data["objects"] = [item for item in data["objects"] if item["id"] != site["id"]] + [site]
data["version"] = 191
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
