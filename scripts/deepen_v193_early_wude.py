#!/usr/bin/env python3
"""Connect the foundation of Tang to its early provincial governments and material evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (192, 193)

gao, tai, jian, wei = "t_gaozu", "t_taizong", "t_lijiancheng", "t_weizheng"
jing, du, tong = "t_lijing", "t_dufuwei", "sui_gongdi_tong"
new_sources = {
    "t189": ("《资治通鉴》卷一百八十九·唐纪五", "https://zh.wikisource.org/wiki/資治通鑑/卷189", "武德四年洛阳、河北的接收，刘黑闥起兵与江陵战事。"),
    "south": ("《旧唐书》卷五十六·萧铣、杜伏威等传", "https://zh.wikisource.org/wiki/舊唐書/卷56", "江陵萧铣、历阳及丹阳杜伏威、江都李子通等政权的地域与交接。"),
    "jing": ("《旧唐书》卷六十七·李靖传", "https://zh.wikisource.org/wiki/舊唐書/卷67", "李靖任隋官、入唐、随李孝恭至江陵并出使岭南，及贞观时期军政经历。"),
    "coin": ("中国国家博物馆·开元通宝青铜钱", "https://www.chnmuseum.cn/zp/zpml/hb/202208/t20220810_256911.shtml", "馆藏实物的钱文、方孔与轮廓，并说明621年始铸和钱文读法。"),
}
sources = {key: "v219_" + key for key in new_sources}
source_ids = set(sources.values())
data["sources"] = [s for s in data["sources"] if s["id"] not in source_ids]
data["sources"].extend(dict(id=sources[key], title=t, url=u, note=n)
                       for key, (t, u, n) in new_sources.items())
sources.update(annals="v43t_jts1", taizong="v43t_jts2", money="v43t_jts48", jian="v43t_jts64",
               t185="v218_t185", t186="v218_t186", t187="v218_t187", t184="v218_t184")

def refs(keys):
    return [sources[key] for key in keys.split()]

people = {p["id"]: p for p in data["people"]}
for pid, name, call, era, summary, note, evidence in [
    (jing, "李靖", "本名药师", "隋末、武德与贞观",
     "曾任隋马邑郡丞，入唐后与李孝恭取江陵，后奉命招抚岭南。贞观年间又参与北方边事。",
     "李孝恭统领讨萧铣诸军，李靖参与军务及战后接收。", "jing annals"),
    (du, "杜伏威", "吴王", "隋末与武德",
     "隋末在江淮聚众，曾据历阳。受唐封授后仍领东南政务，武德五年入朝。",
     "其部属后来在丹阳另起，杜伏威是否参与，唐初两次处置反映不同判断。", "south annals"),
]:
    if pid not in people:
        people[pid] = dict(id=pid)
        data["people"].append(people[pid])
    people[pid].update(name=name, call=call, temple="", era=era, reign="", kind="人物",
                       summary=summary, note=note, parent=None, dynasty="tang", sources=refs(evidence))

rows = [
    ("v43t_founding", 618, "武德元年（618）", "政治", "李渊在大兴即位，建立唐朝",
     "杨侑逊位后，李渊在太极殿即位，改元武德。唐廷罢郡置州、以刺史替代太守，又命裴寂等修定律令。",
     "建国诏令能说明关中的政权交接和新官制。洛阳随后另立杨侗，陇右等地也有自己的政权。",
     {gao: "建立唐朝", tai: "在新朝受封秦王", jian: "在新朝受立为太子", tong: "随后在东都即位的隋宗室"}, "annals t185"),
    ("heir", 618, "武德元年（618）", "政治", "李建成由唐国世子立为皇太子",
     "李建成在义宁朝任唐国世子，并曾经领兵前往洛阳。唐建立后，李渊立他为太子，又封李世民为秦王、李元吉为齐王。",
     "唐国世子是李渊在义宁朝所建唐国的继承人。皇太子则是唐朝建立后的储位，两种名分分属前后政治阶段。",
     {gao: "册立皇太子", jian: "由唐国世子转为皇太子", tai: "同月封秦王"}, "annals jian t185"),
    ("first_law", 618, "武德元年（618）", "政治", "废大业律令，先行新格",
     "唐廷命裴寂等修律令，六月废隋大业律令而颁新格。同年冬，又颁五十三条格以约法缓刑。",
     "临时格令处理交接之初的司法与行政事务。正式颁行武德律令另在624年，不能把两次颁行合成一项。",
     {gao: "命修并颁行新格"}, "annals t185"),
    ("calendar", 618, "武德元年（618）", "文化", "颁用傅仁均的戊寅历",
     "武德元年十月，李渊诏行傅仁均所造《戊寅历》。新朝用历来安排月序、节气和官府所用的日期。",
     "颁历使不同官署共同使用一套规则。实际历日需要历算与观测，武德以前的其他政权也有各自纪年。",
     {gao: "下诏颁历"}, "annals t186"),
    ("grain", 618, "武德元年（618）", "经济", "京师谷贵，入关车畜另立课米令",
     "《旧唐书》记长安谷贵，朝廷按入关车辆及牲畜另定课米办法，本纪将这项措施与入关者自食相连。",
     "本纪可核定粮价上涨和朝廷的应对，缺少持续账簿，无法估算京师粮价从何时回落。",
     {gao: "在位并颁下入关课米令"}, "annals"),
    ("shallow", 618, "武德元年（618）", "军事", "薛仁杲在浅水原战败后归降",
     "唐军在武德初先败于薛举。薛举死后，其子薛仁杲继立，李世民再领军，十一月薛仁杲兵败投降。",
     "浅水原战事影响关中西面的局势。凉州李轨仍另有政权，河西的接收在次年。",
     {gao: "派秦王主持西线军务", tai: "受命领军"}, "annals taizong t186"),
    ("hexi", 619, "武德二年（619）", "政治", "安兴贵擒李轨，河西归唐",
     "凉州李轨曾立大凉政权。619年安兴贵入凉州后擒李轨，以其地归唐。李建成本传记太子奉命赴原州接应。",
     "河西交接涉及当地官员与宗族势力，并非浅水原战后立即完成。原州接应与凉州事变发生在不同地点。",
     {gao: "接收河西", jian: "奉命赴原州接应"}, "annals jian t187"),
    ("hedong", 620, "619—620年", "军事", "并州失守后，唐军重新接管",
     "619年刘武周、宋金刚进取河东，李元吉离开并州。次年李世民击败宋金刚，刘武周退入突厥，唐重新控制并州。",
     "晋阳是李渊起兵地，也一度失守。河东的转折说明建唐以后，原有据点仍可能脱离长安控制。",
     {gao: "调兵应对", tai: "受命收复并州"}, "annals taizong t187"),
    ("pu", 620, "武德三年（620）", "政治", "李建成镇蒲州，秦王进讨洛阳",
     "武德三年七月，李渊命李世民率军讨王世充，另命李建成镇蒲州防备突厥。",
     "东宫与秦王同时承担不同差遣。蒲州在黄河渡口一带，其作用须在河东与关中的往来中理解。",
     {gao: "分派两路事务", jian: "镇蒲州的太子", tai: "主持对王世充的军事行动"}, "annals jian"),
    ("du", 620, "619—620年", "政治", "杜伏威由楚王改封吴王",
     "杜伏威先在江淮建立势力，遣使归唐后获封楚王。620年改封吴王，获赐李姓，继续统领东南行台事务。",
     "封号改变建立了名义上的隶属关系。地方部将、钱粮与百姓仍多经在地组织处理，杜伏威后来才入长安。",
     {gao: "接受归附并封授", du: "仍领东南政务的吴王"}, "annals south"),
    ("v43t_hulao", 621, "武德四年（621）", "军事", "虎牢战后，王世充在洛阳降唐",
     "窦建德自河北来援王世充，五月在虎牢被李世民击败并被俘。数日后王世充在洛阳投降，唐接收郑政权的中心。",
     "河南、河北州县的归附随后分批出现。刘黑闥很快在河北起兵，洛阳受降与河北稳定有不同时间表。",
     {gao: "在位并处理战后政务", tai: "统军并受降"}, "annals taizong t189"),
    ("luoyang_relief", 621, "武德四年（621）", "社会", "战后释放洛阳被囚居民",
     "唐军进入洛阳后，《通鉴》记王世充所囚的无罪士民获释，也记部分官员被处置或送往长安。",
     "受降后的接收涉及囚狱、原官员和居民。编年史留下部分被释者的身份类别，无法据此计算全部囚犯或还乡人数。",
     {tai: "主持洛阳接收", gao: "在位皇帝"}, "t189 annals"),
    ("coin", 621, "武德四年（621）", "经济", "武德四年铸行开元通宝",
     "七月朝廷下令废五铢钱，行开元通宝，并在洛、并、幽、益等州置钱监。国博藏钱可见圆形方孔和四字钱文。",
     "开元通宝始铸于唐高祖武德年间。铸钱诏书能说明官方标准，旧钱什么时候退出各地交易仍需实物与地方记载。",
     {gao: "下令铸行新钱"}, "annals money coin"),
    ("jiangling", 621, "武德四年（621）", "军事", "李孝恭与李靖接收江陵",
     "李孝恭领军，李靖参与军务。萧铣在江陵请降后，唐军接收城池，并开始办理江汉地区归附。",
     "萧铣以江陵为中心，与洛阳王世充、历阳杜伏威各有控制范围。战地接管、地方承认与随后招抚岭南是分步进行的。",
     {gao: "派军接收江陵", jing: "参与军务与受降"}, "annals jing south"),
    ("jianghan", 621, "武德四年（621）", "社会", "江陵降后，暂不没入部分将士家属",
     "《旧唐书·李靖传》记江陵被接收后，有将领主张没入抵抗者家属，李靖劝止，唐军没有采此建议。",
     "是否没入家属会直接改变战后居民的处境，也关系其他城镇是否愿意归附。正史以列传记此事，具体牵涉哪些家庭仍不详。",
     {gao: "在位皇帝", jing: "劝止没籍家属"}, "jing south"),
    ("hebei", 621, "武德四年（621）", "军事", "刘黑闥在河北重新起兵",
     "窦建德败死后，刘黑闥在河北聚集旧部。唐在洺州设置行台，又令各地官军应对，战事延续到武德后期。",
     "虎牢战后部分州县归附，地方军队和旧有关系并未随即消失。刘黑闥的起兵与622年退而复起是不同阶段。",
     {gao: "在位并组织应对", tai: "年底奉命出讨"}, "annals t189"),
]
event_ids = {key: key if key.startswith("v43t_") else "v219_" + key for key, *_ in rows}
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
        ("建唐诏书之后，先把政务接起来", "618年杨侑逊位，李渊在太极殿即位。诏令改郡为州、以刺史代太守，又命裴寂等修律令。当年六月先颁新格，十一月又颁五十三条格。官署改称、暂行规范和后来正式颁行的律令各有时间。与此同时，东都拥立杨侗，唐廷命令所及仍须结合地方的实际归附看。", "annals t185", "v43t_founding first_law @v43t_wude_law", [jian, tai, tong]),
        ("京师粮价和三年的给复", "建唐诏书给曾经出兵途经的地方优免三年。入冬后，本纪又记京师谷贵，朝廷按入关车畜另定课米办法，并写明用于自食。优免与粮运各有适用场合。从两道命令可以看出战后既要减轻部分地方负担，又得解决流动人口和长安的粮食供应。", "annals", "grain v43t_founding", [jian]),
        ("关中以西与河东各有进退", "618年李世民先败于薛举一方，薛举死后又击败继位的薛仁杲。河西的李轨到619年才被安兴贵擒获，李建成奉命赴原州接应。晋阳则在同一年因刘武周一方的进兵而失守，唐次年才重新接管。早期的归附和退出经常同时发生，每一带都有自己的官吏与军队。", "annals taizong jian t187", "shallow hexi hedong", [tai, jian]),
        ("太子和秦王在不同地点承担事务", "武德三年，李渊让李建成镇蒲州防备突厥，又让李世民进讨王世充。武德四年虎牢战后，洛阳降唐，河北许多州县陆续归附；刘黑闥却很快起兵。用这些分别发生的命令和事件读李渊朝的用人，可以看见东宫、秦王府和各地行台在不同地点发挥作用。", "annals taizong t189", "pu v43t_hulao hebei", [tai, jian]),
        ("江陵与江淮采用不同办法", "武德四年，李孝恭与李靖在江陵受萧铣之降，对是否没入抵抗者的家属也要作出决定。江淮则由已受唐封号的杜伏威继续统领许多地方军政，待他入朝后仍有部将在丹阳掌兵。唐廷接收地方，可以先给原有势力官号，也可以在军事受降后换官，各地做法不能由洛阳一例概括。", "annals south jing", "du jiangling jianghan", [du, jing]),
        ("开元通宝何时开始使用", "621年，朝廷命以开元通宝替代五铢，洛、并、幽、益等州设钱监。国博藏钱可看见圆形方孔和四字钱文，《食货志》又保存重量规格、铸钱地点和欧阳询书钱文的说法。铸钱对不同地区的影响有先后，旧钱、布帛和粮食仍可见于相关记载。钱名的开元也早于唐玄宗的开元年号。", "annals money coin", "coin grain", [jian]),
    ],
    tai: [
        ("并州和东都先后纳入唐的统治", "619年刘武周一方占据并州，李世民次年率军重新接管。随后秦王受命进讨王世充，621年虎牢战后才在洛阳受降。并州是晋阳起兵的根基，洛阳则曾有杨侗、王世充的朝廷，两处的行政交接不同。对洛阳居民而言，谁被释放、原官员如何处置，也是受降之后才发生的事。", "annals taizong t189", "hedong v43t_hulao luoyang_relief", [gao, jian, tong]),
    ],
    jian: [
        ("从唐国世子到新朝太子", "李渊起兵时，李建成从河东赴太原，参与进取大兴。义宁元年已受唐国世子之封，次年领兵前往东都。618年唐建国后，李渊立李建成为太子，李世民、李元吉分别受封。史书留下这些任命，可以看出李建成在玄武门之变以前已有实际的军政差遣。", "annals jian t185", "v43t_founding heir", [gao, tai]),
        ("河西归附时，李建成往原州", "安兴贵擒李轨之后，河西从凉州政权转入唐的控制。本传说李建成奉命向原州应接。这项任务涉及承认地方归附和调度人马，和秦王在陇右打仗的经历有先后。传记也记随行士卒不堪劳累逃散，具体人数属于传记叙述，宜和本纪可核的任命分开。", "annals jian t187", "hexi shallow", [gao, tai]),
        ("蒲州和洛阳，兄弟各领一处", "620年李建成镇蒲州以备突厥，李世民统军攻王世充。蒲州接近河东与关中的渡口，东面的洛阳仍由王世充掌握。分别核对两项军令，可以辨认东宫所操办的军务。后来河北战事中，李建成又同魏徵等东宫官员议事，不能把他的经历只从最终输赢回看。", "annals jian t189", "pu hebei @v43t_jiancheng_hebei", [gao, tai, wei]),
    ],
    jing: [
        ("唐初以前，李靖是隋朝官员", "李靖本名药师，雍州三原人，曾在隋任长安功曹、马邑郡丞。列传记韩擒虎是他的舅父。他早年也得到杨素和牛弘赏识。大业末李渊在山西活动时，李靖原拟向隋廷报告，途中受阻；李渊入大兴后，李靖最终被秦王召入幕府。这段转变可以看到同一批官员在易代中的选择并不固定。", "jing annals", "v43t_founding hedong", ["sui_hanqinhu", tai, gao]),
        ("江陵仍有萧铣的朝廷", "武德三年后，李靖被遣往长江中游，萧铣在江陵掌握地方兵马。武德四年，唐命李孝恭主持征讨，李靖担任行军总管，兼摄行军长史。其他地区同年正在处理洛阳与河北事务。江陵有自己的朝廷及周围官员，不能从唐已建立或洛阳已降推定长江中游也已归唐。", "jing south annals", "jiangling v43t_hulao", [gao, tai]),
        ("接收江陵后如何对待家属", "萧铣请降后，入城诸将讨论是否把战死抵抗者的家属没入官中。列传记李靖反对这样做，李孝恭最终没有采用。该建议影响留在城中的家庭，也会影响其他城镇是否愿意归附。资料具体写了朝廷将领的议论，对受影响家庭的姓名、人数和后续去向则没有连续记录。", "jing south", "jiangling jianghan", [gao, du]),
        ("岭南招抚需要和地方首领交涉", "江陵归唐后，李靖又被派往岭南。传记记他到桂州，分遣人员招抚当地首领，并奉命授官。授官有时要经地方首领遣子弟来见，战地归附与随后州县管理的关系不能只靠授官总数判断。后来李靖再参与丹阳一带战争，江南不同地方的接收时间相差数年。", "jing south annals", "jiangling du", [gao, du]),
        ("从长江军务到贞观边事", "太宗即位后，李靖任刑部尚书，随后又任兵部尚书。630年对东突厥作战，他参与攻取定襄等地，萧后和杨政道在这一时期回到唐境。李靖早年的江陵军务和后来的边事发生在不同的任命之下。对照原来的隋官经历和这些取用人才的办法，能看到从隋末到唐初政治网络如何延续。", "jing", "jiangling @v218_liaocheng", [tai, "sui_xiaohou"]),
    ],
    du: [
        ("从隋末江淮聚众到据历阳", "杜伏威是齐州章丘人，隋末与辅公祏相从，在江淮聚众。隋将陈稜出兵时，杜伏威一方得以扩展至历阳，并派人治理一些属县。《通鉴》把这段经历和瓦岗夺洛口仓记在相近时间，两支力量在不同地域。江淮另有李子通、沈法兴，杜伏威并非一起兵就能指挥整个下游地区。", "south annals", "@v218_regional du", [gao, "sui_limi"]),
        ("受封楚王与吴王，地方仍由他统领", "杜伏威曾与洛阳的杨侗往来，也遣使与唐联系。《旧唐书》本纪记619年唐封他为楚王，次年改吴王，授东南道行台尚书令。传记有时合写封授，按本纪可分辨两步。封王意味着唐廷愿意借原有力量接收地方，但并不等于长安立刻掌握了江淮每一处郡县和钱粮。", "annals south", "du @v50s_parallel_courts", [gao, tong]),
        ("江都和余杭先后失守", "李子通占江都后，又向江南扩展。隶属杜伏威的王雄诞等人继续用兵，李子通最终在余杭请降，随后被送往长安。江都、丹阳、余杭各有地方官与兵马，史书把它们作为连续几年变化来写。唐的封授和杜伏威所部的作战相互交错，江淮与江南的控制范围仍在变化。", "south annals", "du jiangling", [gao, jing]),
        ("人在长安，部下仍在江南", "622年杜伏威入朝，留辅公祏等在江南处理事务，王雄诞仍掌部分军队。辅公祏随后在丹阳另起，李孝恭、李靖等奉命讨伐。杜伏威身处长安，江南的部属却可以调动原来的军队与粮道。仅看吴王的头衔，无法判断其本人当时能向哪些地方发号施令。", "south annals jing", "du jiangling", [gao, jing]),
        ("辅公祏之乱后，杜伏威名籍两度改变", "杜伏威死于长安。辅公祏事平后，唐廷一度把他视为同谋，削籍并处罚其家；到贞观初又恢复官爵。《旧唐书》叙辅公祏曾借杜伏威名义号召旧众，不能把这一转述当成杜伏威实际发过命令的凭据。在地方势力归附的过程中，个人名籍和家属待遇也会随着政治判断改变。", "south annals", "du jianghan", [gao, tai]),
    ],
}

def unique(items):
    return list(dict.fromkeys(items))

articles = {article["person"]: article for article in data["articles"]}
for pid in (jing, du):
    if pid not in articles:
        articles[pid] = dict(person=pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
        data["articles"].append(articles[pid])
for pid, entries in readings.items():
    article = articles[pid]
    chapters = [
        dict(id=f"{pid}_v219_{index}", title=title, text=body, kind="史实与解读",
             sources=refs(evidence), events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()],
             people=related)
        for index, (title, body, evidence, linked, related) in enumerate(entries, 1)
    ]
    previous = [s for s in article["sections"] if "_v219_" not in s["id"]]
    if pid == gao:
        split = 2
    elif pid == jian:
        split = 1
    else:
        split = len(previous)
    article["sections"] = previous[:split] + chapters + previous[split:]
    article["sources"] = unique(s for section in article["sections"] for s in section["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

period = "武德初年"
relationships = {
    jing: ("入唐后接收江陵、招抚岭南", "李靖曾任隋官，武德时参与李孝恭接收江陵，后受命安抚岭南。", "annals jing"),
    du: ("受封吴王的江淮地方首领", "杜伏威受唐封授后继续领东南行台，武德五年入朝。", "annals south"),
}
data["associations"] = [a for a in data["associations"] if not (a["from"] == gao and a["to"] in relationships and a["period"] == period)]
data["associations"].extend(
    dict(role=role, inverse="予以任命的君主", period=period, note=note, sources=refs(evidence),
         **{"from": gao, "to": pid})
    for pid, (role, note, evidence) in relationships.items()
)
context = next(item for item in data["reignContexts"] if item["person"] == gao)
context["events"] = unique(context["events"] + list(event_ids.values()))
context["people"] = unique(context["people"] + [jing, du])
context["sources"] = unique(context["sources"] + refs("t185 t189 jing south money"))

profile = next(item for item in data["dynastyProfiles"] if item["id"] == "tang")
section = next(item for item in profile["sections"] if item["id"] == "tang-foundation")
addition = "618年建唐后，京师曾经谷贵，武德四年才铸行开元通宝。宗室和军队在不同地点承担差遣：李建成镇蒲州，李世民进讨东都，李孝恭与李靖在江陵接收萧铣一方。江淮的杜伏威则在受封后继续领东南行台。这些交接的对象有州县、郡城、仓粮和原来的地方首领。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section.get("sources", []) + refs("annals money jing south"))
profile["sources"] = unique(profile["sources"] + section["sources"])

coin = dict(
    id="v219_obj_kaiyuan", title="开元通宝青铜钱", subtitle="武德四年开始铸行的唐钱",
    symbol="circle.grid.cross", dynasties=["tang"], people=[gao],
    body="中国国家博物馆所藏开元通宝青铜钱呈圆形方孔，外缘轮廓清楚，正面四字为钱名。《旧唐书》记唐高祖于武德四年铸行新钱，并记欧阳询参与钱文拟定与书写。钱文曾有直读和旋读的说法，可与馆藏实物对照。",
    note="621年是这一钱种的始铸年代。唐朝沿用时间很长，单枚馆藏钱币的具体铸造年代需由其类型和出土材料进一步判断。",
    sources=refs("coin money annals"),
)
data["objects"] = [obj for obj in data["objects"] if obj["id"] != coin["id"]] + [coin]
data["version"] = 193
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
