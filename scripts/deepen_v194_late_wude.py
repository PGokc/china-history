#!/usr/bin/env python3
"""Distinguish the late Wude campaigns, administrative measures and succession."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (193, 194)

gao, tai, jian, wei = "t_gaozu", "t_taizong", "t_lijiancheng", "t_weizheng"
jing, du, liu, princess = "t_lijing", "t_dufuwei", "t_liuheitai", "t_pingyang"
new_sources = {
    "t190": ("《资治通鉴》卷一百九十·唐纪六", "https://zh.wikisource.org/wiki/資治通鑑/卷190", "622至624年的河北战事、释俘、平阳昭公主葬礼和丹阳变局。"),
    "t191": ("《资治通鉴》卷一百九十一·唐纪七", "https://zh.wikisource.org/wiki/資治通鑑/卷191", "武德后期边政、玄武门事变、立储与传位的编年次序。"),
    "liu": ("《旧唐书》卷五十五·刘黑闥传", "https://zh.wikisource.org/wiki/舊唐書/卷55", "刘黑闥的窦建德旧部经历、两次在河北起兵及败亡。"),
    "princess": ("《新唐书》卷八十三·平阳昭公主传", "https://zh.wikisource.org/wiki/新唐書/卷83", "公主借家产募众、与地方力量合作及获用军乐葬礼。"),
    "epitaph": ("吕博《〈李建成墓志〉与唐代玄武门政变》", "https://lhpqk.sdu.edu.cn/CN/Y2026/V0/I1/121", "《文史哲》发表的原石与文献研究，讨论纪日、称号与碑文改刻。"),
    "catalog": ("国家文物局《第一批古代名碑名刻文物名录》", "https://zh.wikisource.org/zh/第一批古代名碑名刻文物名录", "名录第802件为西安博物院藏唐李建成墓志铭，第803件为唐郑观音墓志。此处为通知转录。"),
}
sources = {key: "v220_" + key for key in new_sources}
source_ids = set(sources.values())
data["sources"] = [s for s in data["sources"] if s["id"] not in source_ids]
data["sources"].extend(dict(id=sources[key], title=t, url=u, note=n)
                       for key, (t, u, n) in new_sources.items())
sources.update(annals="v43t_jts1", tai="v43t_jts2", jian="v43t_jts64", money="v43t_jts48",
               law="v43t_jts50", jing="v219_jing", south="v219_south", t189="v219_t189")

def refs(keys):
    return [sources[key] for key in keys.split()]

people = {p["id"]: p for p in data["people"]}
for pid, name, call, era, summary, note, evidence, parent in [
    (liu, "刘黑闥", "汉东王", "隋末与武德",
     "窦建德旧将，621年起兵，次年败而复起，623年在饶阳被擒。",
     "本纪和编年史对其最后败亡系年有出入，按《通鉴》分列622年底转战与623年初被擒。", "liu t190", None),
    (princess, "平阳昭公主", "唐高祖之女", "隋末与武德",
     "太穆皇后所生，隋末在关中募众，遣马三宝联合地方队伍。623年去世，葬礼获用鼓吹。",
     "史书所载为封号与谥号，未载可靠的个人姓名；兵众数字亦出自后修列传。", "princess t190", gao),
]:
    if pid not in people:
        people[pid] = dict(id=pid)
        data["people"].append(people[pid])
    people[pid].update(name=name, call=call, era=era, temple="", reign="", kind="人物",
                       summary=summary, note=note, parent=parent, dynasty="tang", sources=refs(evidence))

rows = [
    ("ming", 622, "武德五年（622）", "军事", "刘黑闥洺水战败后北走突厥",
     "刘黑闥在河北自称汉东王。三月唐军与其交战，李世民一方获胜，刘黑闥北走突厥。",
     "洺水战解释了第一次起兵的转折。刘黑闥后来又回河北，不能把这次败退当成他的最终败亡。",
     {gao: "在位皇帝", tai: "率军讨伐", liu: "战败北走"}, "annals t190 liu"),
    ("second_hebei", 622, "武德五年（622）", "军事", "刘黑闥回河北，李建成受命出征",
     "六月刘黑闥借突厥之力返回河北，多地再度响应。十一月李渊命李建成出征，相关行台与部分州县受太子节度。",
     "河北地方势力在前一轮胜负后仍可重组。太子的调度范围能由诏命核对，史书对他请战动机的描写仍须审读。",
     {gao: "下令出征", jian: "受命主持河北军务", wei: "参与劝议", liu: "返回河北再起"}, "annals jian t190 liu"),
    ("release", 622, "武德五年末（622年系年）", "社会", "东宫采纳魏徵建议，开释河北俘囚",
     "《通鉴》记魏徵认为此前处置将领、系押妻子，使人难信招降诏令，建议李建成释放俘囚并慰遣，李建成采纳。",
     "是否愿意归降也取决于家属会怎样被对待。史料同时写到对方缺粮、减员，释俘只是局势变化的因素之一。",
     {gao: "在位皇帝", jian: "采纳并施行", wei: "提出开释俘囚", liu: "所部有人归降"}, "t190 jian"),
    ("v43t_jiancheng_hebei", 623, "武德六年正月（623年系年）", "军事", "诸葛德威擒刘黑闥送交太子",
     "李建成所部追击刘黑闥。到饶阳后，原属刘黑闥一方的诸葛德威将他俘获，送交李建成，后在洺州处死。",
     "出师与败亡跨过年末。《旧唐书·高祖本纪》在武德五年末合记战果，《通鉴》将实际擒获记在次年正月。",
     {gao: "在位皇帝", jian: "指挥唐军并接受交俘", wei: "曾参议河北招抚", liu: "在饶阳被擒"}, "annals jian t190 liu"),
    ("return", 622, "武德五年（622）", "社会", "唐与高句丽交涉遣返滞留者",
     "隋军多次出征后，仍有人留在高句丽。武德五年李渊致书高句丽王高建武求遣还，也令唐境州县查访高句丽人并送其回国。",
     "战争结束多年，人员回返仍要靠双方使者和地方官署办事。《通鉴》的累计归还数字缺少逐人名册可核。",
     {gao: "发书并命州县办理"}, "t190"),
    ("fu", 622, "武德五年（622）", "政治", "杜伏威入长安，江南仍有留守",
     "杜伏威在武德五年入朝，江南的事务仍由辅公祏等处理，王雄诞掌当地部分军队。",
     "受封和入朝可以改变人与朝廷的关系，地方军队、官吏和粮道却仍需接管。这里的分工也解释了次年丹阳为何还能另起。",
     {gao: "在长安受朝", du: "入朝的吴王"}, "annals south t190"),
    ("pingyang", 623, "武德六年（623）", "文化", "平阳昭公主葬礼使用军乐",
     "平阳昭公主去世后，太常认为妇人依礼不使用鼓吹。李渊以她曾参与起兵为由，命葬礼加用鼓吹等军礼。",
     "葬礼争论记录了朝廷如何承认女子所立的军功。礼遇可核，不能据此推断公主所部皆为女子或接受传说中的个人姓名。",
     {gao: "决定葬礼仪仗", princess: "获用军礼的公主"}, "t190 princess"),
    ("danyang", 624, "623—624年", "军事", "辅公祏据丹阳，李孝恭等平定",
     "623年辅公祏在丹阳起兵，李渊遣李孝恭、李靖等率军。624年辅公祏败亡，唐接收丹阳。",
     "丹阳与三年前的江陵分别是不同政权的中心。杜伏威被追夺官爵、后来复爵，也反映朝廷对其责任的判断有过改变。",
     {gao: "命将接管丹阳", jing: "参与对辅公祏的军务", du: "事后受追究的原东南行台长官"}, "annals south jing t190"),
    ("v43t_wude_law", 624, "武德七年（624）", "经济", "颁武德律令，确立户籍赋役规则",
     "武德七年四月，唐廷颁行新律令。此前已有618年的新格与五十三条格。有关田制、赋役的条文把户口登记与授田、征纳相连。",
     "条文提供核对赋役资格和行政责任的准绳。实际授田还取决于地方人口与耕地，文献额度不能直接当作每户实得。",
     {gao: "在位并颁布新律令"}, "annals law money"),
    ("school", 624, "武德七年（624）", "文化", "高祖到国子学参加释奠",
     "武德二年，高祖下令国子学设周公、孔子庙。武德七年，他到国子学亲临释奠，即学校祭先圣先师的礼仪。",
     "设置庙与亲自参加礼仪是两件事。朝廷由学校仪礼表明治学取向，地方学校的具体人数和课程仍须另证。",
     {gao: "在国子学释奠"}, "annals"),
    ("wengang", 624, "武德七年（624）", "政治", "杨文干在庆州起兵，东宫受查",
     "李渊驻仁智宫时，获报东宫与庆州总管杨文干有往来，召李建成问讯。杨文干随后起兵，李建成最后回京居守，部分属官被流放。",
     "起兵和流放有编年记载。关于谁事先指使、李渊是否明确承诺另立太子，现存叙述来自后来留存的纪传。",
     {gao: "召问太子并部署平乱", jian: "受查后返回京师", tai: "奉命调兵应对"}, "t191 jian"),
    ("v43t_xuanwumen", 626, "武德九年六月（626）", "政治", "玄武门之变，李建成和李元吉遇害",
     "武德九年六月四日，李世民在长安玄武门发动政变，太子李建成和齐王李元吉被杀。当天朝廷命国家事务听秦王处置。",
     "可以确证的有政变日期、死者与随后诏令。传记对东宫私德与先谋的指控有叙事立场，不能只用一方奏词作定论。",
     {gao: "仍在位的皇帝", tai: "发动政变", jian: "遇害的皇太子"}, "annals tai jian t191 epitaph"),
    ("crown", 626, "武德九年六月（626）", "政治", "秦王改立为太子，军国事务交东宫",
     "玄武门事变数日后，李渊立李世民为皇太子，并命军国政务由太子处理后再奏。李世民既任用旧府人员，也重新任用魏徵等前东宫官。",
     "新太子在正式即皇帝位以前已掌政。旧东宫官的去向各异，不能由魏徵获用推及所有与李建成有关的人。",
     {gao: "立储并下诏授政", tai: "受立并处理军国政务", wei: "被重新任用的原东宫官"}, "annals tai t191"),
    ("abdication", 626, "武德九年八月（626）", "政治", "李渊传位，李世民在东宫即位",
     "八月李渊下诏传位，次日李世民在东宫显德殿即位。诏书又订关内及部分州免租调两年，其他地方给复一年。",
     "六月事变、立储与八月登基是三个时间点。唐太宗626年已即位，次年才进入贞观元年。",
     {gao: "传位而为太上皇", tai: "在显德殿即位"}, "annals tai t191"),
]
event_ids = {key: key if key.startswith("v43t_") else "v220_" + key for key, *_ in rows}
events = {e["id"]: e for e in data["events"]}
for key, year, label, category, title, body, impact, roles, evidence in rows:
    eid = event_ids[key]
    if eid not in events:
        events[eid] = dict(id=eid, kind="历史事件")
        data["events"].append(events[eid])
    events[eid].update(title=title, year=label, sortYear=year, category=category,
                       body=body, impact=impact, people=list(roles), peopleRoles=roles,
                       sources=refs(evidence))

readings = {
    gao: [
        ("河北两轮战事，中间还有一次回归", "622年春，李世民在洺水击败刘黑闥，后者北走突厥。同年夏刘黑闥回河北，重新得到一些州县支持。李渊后来让李建成出征，给他调度相关行台和州县的权限。东宫采取释放俘囚等办法，次年诸葛德威擒刘黑闥。前后两次进兵所对付的局势不同，不能只看胜者的功劳名单。", "annals t190 jian liu", "ming second_hebei release v43t_jiancheng_hebei", [tai, jian, wei, liu]),
        ("兵乱结束以后，还得接回滞留者", "隋攻高句丽的战争结束后，仍有人留在异地。622年李渊致书高句丽王高建武，请送回留在其境内的人员，也命唐境州县查访高句丽人并遣归。早在611年，隋廷就从黎阳等仓调粮北上。把两处记载并读，可以看到同一场战争的后果延续到了改朝换代以后。", "t190", "return @v50s_koguryo_mobilization", ["sui_yangdi", jing]),
        ("丹阳接收和颁行律令同在624年", "杜伏威受封后仍领江淮事务，后来入朝。辅公祏在丹阳起兵，李渊命李孝恭、李靖等出兵，624年接收丹阳。同年四月，新律令颁行。丹阳的归附是一地的军政结果，律令则为户籍、授田与征纳提供规则；文书送达之后，地方仍须有可供授给的土地和执行的官员。", "annals south jing law", "fu danyang v43t_wude_law", [jing, du]),
        ("六月授政，八月正式传位", "玄武门事变后，李建成、李元吉遇害。李渊先诏军国事务听秦王处置，随后立李世民为皇太子，八月才下诏传位。史书在李世民即位时还记免租调和给复。三道不同性质的安排说明，六月已经出现实权转移，李渊仍在名义上是皇帝，直到八月退出皇位。", "annals tai t191 epitaph", "v43t_xuanwumen crown abdication", [tai, jian, wei]),
    ],
    jian: [
        ("洺水败后，河北战事为什么重起", "622年李世民在洺水获胜后，刘黑闥逃走，同年又回河北。十一月，李渊让李建成主持出征，辖及相关行台和州县。王珪、魏徵劝太子请行的传记，还把此事与东宫争取军功相连。命令的范围可以具体核对，留存的谈话却经过后人记录，不能据此排除其他决策理由。", "annals jian t190 liu", "ming second_hebei", [gao, tai, wei, liu]),
        ("从释放俘囚到诸葛德威交俘", "魏徵指出，其他人曾看到被俘者及其家属受罚，未必信任新的赦令；李建成采纳开释建议。与此同时，刘黑闥军中粮食不足，部众流散。次年正月，原属其部的诸葛德威在饶阳擒获刘黑闥，将他交给太子。李建成指挥战事、地方官实际擒人、洺州处死，分别属于不同的环节。", "t190 jian liu", "release v43t_jiancheng_hebei", [wei, liu, gao]),
        ("庆州起兵与仁智宫问讯", "624年杨文干事件牵涉东宫，李渊在仁智宫召见李建成。杨文干随后起兵而败，李建成仍回长安留守，王珪、韦挺等受到流放。传记还记李渊曾提出更换太子，这些宫中谈话无法独立复核。将问讯、起兵、处罚与储位最后安排分开，可以看清当时席位并未随案件立刻更改。", "t191 jian", "wengang", [gao, tai]),
        ("墓志留下卒日与改葬", "墓志记李建成卒于武德九年六月四日，贞观二年正月葬于高阳原，题名使用息隐王。研究者观察到谥字所在处的改刻痕迹，但关于原刻和改刻缘由，证据仍有边界。石刻上的日期可以与编年史互校；只有这些字，无法得出谁先谋划政变，更不能逐条证实传记对东宫的指控。", "epitaph catalog jian t191", "v43t_xuanwumen crown", [gao, tai]),
    ],
    tai: [
        ("秦王、皇太子、皇帝各有日期", "626年六月四日，李世民发动玄武门政变，李建成和李元吉遇害。当日政务听秦王处置，数日后李世民受立为太子，诏令进一步赋予他处理军国事务的权力。八月李渊传位，李世民才在东宫显德殿即位。贞观元年是627年，不能用改元时点代替即位时点。", "annals tai t191", "v43t_xuanwumen crown abdication", [gao, jian, wei]),
    ],
    wei: [
        ("先任东宫洗马，后来为新太子所用", "李建成在河北主持战事时，魏徵建议先释放俘囚，以减轻对方因家属受系而产生的猜疑。626年李建成死后，李世民重新任用魏徵。把两个时期放在一起，可看见政策建议能够受益于对地方处境的了解，官员也会跨越不同政治班底。魏徵进退不能代表所有旧东宫官的去向。", "jian t190 t191", "release v43t_jiancheng_hebei crown", [jian, tai, liu]),
    ],
    du: [
        ("丹阳事变之后，唐廷重查杜伏威", "杜伏威在622年入朝，次年丹阳的辅公祏起兵。唐军在624年接收丹阳，事后关于杜伏威的文书与口供受到重新解释。《旧唐书》记辅公祏曾借杜伏威名义号召旧部，杜伏威家属因判定有变而受牵连。到贞观初又恢复其官爵，前后两次处置对杜伏威应承担的责任作出了不同判断。", "south annals t190", "fu danyang", [gao, tai, jing]),
    ],
    liu: [
        ("早年在数支队伍间转移", "刘黑闥是贝州漳南人。隋末曾从郝孝德，后来归李密，再转入王世充所部，最后追随窦建德，在其军中领兵。列传开头的性格评语带有成败之后的眼光，而这些任职和转移能帮助辨认后来同他一起起兵的人从哪里来。失去窦建德之后，他们中的一些人仍留在原有的河北州县。", "liu t189", "@v43t_hulao @v219_hebei", [tai, "sui_limi"]),
        ("旧部担心被问罪，河北再集兵", "窦建德被俘后遭处死，部分旧部担心赴长安会被追究，重新在漳南聚集。刘黑闥成为首领，逐步恢复一部分原有官职和组织。列传说诸将曾有密议，发言未必能逐字还原；但河北州县重新归向刘黑闥，说明虎牢之后，地方社会和军队的旧联系继续发挥作用。", "liu t189 t190", "@v219_hebei ming", [gao, tai]),
        ("从洺水败退到再次回河北", "622年初刘黑闥自称汉东王，用天造年号。三月在洺水败后北走突厥，同年夏又返回河北。两次起兵之间，他可以接触外援，也可以召集原有州县的人员。唐高祖本纪在两轮战事之间分别记撤退与回归，因此同一位首领的失败不能概括其后各县的去向。", "annals liu t190", "ming second_hebei", [tai, jian]),
        ("俘囚与家属影响部众的选择", "李建成出兵后，魏徵建议释放此前被押人员，使人能相信归降后的处置。史书还记刘黑闥一方缺粮，部众相继离去。人们为何离开一支队伍，可能与粮食、家属和所在县的局势同时有关；文献能写出若干情况，无法逐人说明这些人怎样作决定。", "t190 liu", "second_hebei release", [jian, wei]),
        ("饶阳被擒，后来在洺州遇害", "刘黑闥走到饶阳后，被自己任命的刺史诸葛德威俘获，交给李建成，其后在洺州被处死。《资治通鉴》将擒获列在武德六年正月，本纪把结果合写在前一年年末。如果把出师、败退、被擒和处死分开，可分辨是史书如何编年，而不会把它们当成一个发生在同一天的事件。", "annals liu t190", "v43t_jiancheng_hebei", [gao, jian]),
    ],
    princess: [
        ("史书留下封号与家世", "平阳昭公主是李渊与太穆皇后所生，嫁给柴绍。她和李建成、李世民、李元吉同出太穆皇后。《新唐书》以封号与谥号记她，没有留下可靠的个人姓名。将这层家属关系放回617年，可以理解她的活动何以和李渊在晋阳的行动在同一年发生，也能避免把后来的传说当成传世材料。", "princess jian", "@v43t_founding pingyang", [gao, jian, tai]),
        ("从家产筹款到联合地方队伍", "晋阳起兵时，柴绍赴李渊处，公主在关中活动。列传记她以家产募众，并遣马三宝联系何潘仁。随后李仲文等也带原有队伍加入。这里同时有家属的财力、能联络地方势力的人和各支已有兵马，公主之功并不只由最后与唐军会合一事构成。", "princess", "@v43t_founding pingyang", [gao, tai]),
        ("娘子军是史书记的军号", "《新唐书》记公主与李世民在渭北会合，和柴绍各置幕府，所部号娘子军。列传同时列出多支地方队伍的首领，却没有给出士卒的性别构成。这个名称可以追溯到史书记载，无法据此证明所部都是女子。书中提到的兵员总数也缺少现存逐人名册可复核。", "princess", "@v43t_founding pingyang", [tai, gao]),
        ("太常为何对鼓吹提出异议", "623年平阳昭公主去世，太常以礼例提出女子葬礼不用鼓吹。李渊以她曾参与起兵为由，坚持使用军乐并加其他仪仗。文献记录了官员提出的礼例，也留下李渊怎样给公主的功劳定名。军礼属于这次葬礼的安排，不能用它倒推唐初所有宗室女子都获得了类似待遇。", "t190 princess", "pingyang", [gao]),
        ("从葬礼回看建唐前的关中", "617年的会合与623年的葬礼相隔数年。前者记她如何召集和联络队伍，后者记国家怎样认可这些行动。二者之外，史书保留的日常生活细节很少，尤其缺少她个人留下的文字。可靠的叙述可以先从关中诸队、柴绍和李氏家族写起，保留关于她个人经历的空白。", "princess t190", "@v43t_founding pingyang", [gao, tai]),
    ],
}

def unique(items):
    return list(dict.fromkeys(items))

articles = {article["person"]: article for article in data["articles"]}
for pid in (liu, princess):
    if pid not in articles:
        articles[pid] = dict(person=pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
        data["articles"].append(articles[pid])
for pid, entries in readings.items():
    article = articles[pid]
    chapters = [
        dict(id=f"{pid}_v220_{index}", title=title, text=body, kind="史实与解读",
             sources=refs(evidence), events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()],
             people=related)
        for index, (title, body, evidence, linked, related) in enumerate(entries, 1)
    ]
    previous = [s for s in article["sections"] if "_v220_" not in s["id"]]
    article["sections"] = previous + chapters
    article["sources"] = unique(s for section in article["sections"] for s in section["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

period = "武德后期"
relationships = {
    princess: ("参与建唐的女儿", "隋末在关中募众，武德六年葬礼获准加用鼓吹。", "princess t190"),
    liu: ("两次在河北起兵的对手", "虎牢战后起兵，622年败而复起，次年被擒。", "annals liu t190"),
}
data["associations"] = [a for a in data["associations"] if not (a["from"] == gao and a["to"] in relationships and a["period"] == period)]
data["associations"].extend(
    dict(role=role, inverse="父亲" if pid == princess else "交战的唐朝皇帝", period=period,
         note=note, sources=refs(evidence), **{"from": gao, "to": pid})
    for pid, (role, note, evidence) in relationships.items()
)
data["familyLinks"] = [item for item in data["familyLinks"] if not (item["from"] == princess and item["kind"] == "father")]
data["familyLinks"].append(dict(kind="father", sources=refs("princess"), note="太穆皇后所生。", **{"from": princess, "to": gao}))
for context in data["reignContexts"]:
    if context["person"] == gao:
        context["events"] = unique(context["events"] + list(event_ids.values()))
        context["people"] = unique(context["people"] + [princess, liu])
        context["sources"] = unique(context["sources"] + refs("t190 t191 princess"))
    elif context["person"] == tai:
        context["events"] = unique(context["events"] + [event_ids["abdication"]])
        context["sources"] = unique(context["sources"] + refs("t191"))

profile = next(item for item in data["dynastyProfiles"] if item["id"] == "tang")
section = next(item for item in profile["sections"] if item["id"] == "tang-foundation")
addition = "河北在洺水战后仍有刘黑闥再起，李建成主持第二轮作战，接受魏徵关于开释俘囚的建议。长江下游也经历杜伏威入朝、辅公祏在丹阳起兵与624年接管。到626年，六月玄武门事变和立储先后改变政务归属，八月李渊才传位。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section.get("sources", []) + refs("t190 t191 epitaph"))
profile["sources"] = unique(profile["sources"] + section["sources"])

epitaph = dict(
    id="v220_obj_jiancheng", title="李建成墓志", subtitle="西安博物院藏唐代墓志",
    symbol="doc.text", dynasties=["tang"], people=[jian, tai],
    body="墓志题名使用息隐王，记李建成卒于武德九年六月四日，贞观二年正月葬于高阳原。原石现藏西安博物院，列入国家文物局第一批古代名碑名刻文物名录。研究者观察到谥字所在位置的改刻痕迹。",
    note="志文可用来核对卒日、葬地和身后称号。关于刻字原状及改刻过程，研究仍有推论；这方墓志也没有记录玄武门事变的策划经过。",
    sources=refs("catalog epitaph jian t191"),
)
data["objects"] = [item for item in data["objects"] if item["id"] != epitaph["id"]] + [epitaph]
data["version"] = 194
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
