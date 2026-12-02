#!/usr/bin/env python3
"""Connect the 655–659 succession, frontier and capital changes."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (201, 202)

zhi, wu, wang = "t_gaozong", "t_wuzetian", "t_wang_empress"
chu, wuji = "t_chusuiliang", "t_zhangsunwuji"
loyal, hong, su, helu, xu = "t_lizhong", "t_lihong", "t_sudingfang", "t_ashinahelu", "t_xujingzong"
gate, enthrone, battle = "v228_obj_dingding", "v43t_wu_empress", "v43t_westturk"
refs_by_key = dict(huiyao="v223_huiyao", reign="v43t_jts4", queen="v60_jts51", wuji="v43t_jts65",
                   chu="v227_chu", annals="v43t_jts3")

def unique(values):
    return list(dict.fromkeys(values))

def index(key, field="id"):
    return {row[field]: row for row in data[key]}

def save(key, indexed, identifier, **fields):
    if identifier not in indexed:
        indexed[identifier] = {"person" if key == "articles" else "id": identifier}
        data[key].append(indexed[identifier])
    indexed[identifier].update(fields)

sources = index("sources")
for key, title, url, note in [
    ("t200", "《资治通鉴》卷二百·唐纪十六", "https://zh.wikisource.org/wiki/資治通鑑/卷200", "载永徽末废立、改元显庆、两路攻贺鲁、安西移治、长孙无忌案与限婚。"),
    ("sons", "《旧唐书》卷八十六·高宗诸子", "https://zh.wikisource.org/wiki/舊唐書/卷86", "可核对李忠、李弘母系、册立、监国与身后称号。"),
    ("su", "《旧唐书》卷八十三·苏定方传", "https://zh.wikisource.org/wiki/舊唐書/卷83", "记早年从李靖、显庆攻贺鲁与后来赴百济。编年和列传记法可对读。"),
    ("helu", "《旧唐书》卷一九四下·西突厥传", "https://zh.wikisource.org/wiki/舊唐書/卷194下", "载贺鲁归唐、袭取部众、被石国方面交付唐军和战后分置。"),
    ("xu", "《旧唐书》卷八十二·许敬宗、李义府传", "https://zh.wikisource.org/wiki/舊唐書/卷82", "记废立中的奏议、朝廷任免及监修国史。列传褒贬须与本纪分读。"),
    ("suishu", "《隋书》卷六至三十五·十志", "https://zh.wikisource.org/wiki/隋書#志", "总目分别列礼仪、音乐、食货、刑法、百官等十类三十卷。"),
    ("dingding", "中国丝绸博物馆｜隋唐洛阳城定鼎门遗址", "https://iidos.cn/SilkRoadHeritage/info.aspx?itemid=8940&lcid=19", "列出外郭城南门与里坊、道路等遗址组成。"),
    ("unesco", "联合国教科文组织｜丝绸之路：长安—天山廊道的路网", "https://whc.unesco.org/en/list/1442/", "定鼎门遗址是这项跨国系列遗产的组成部分，可在遗产点名录与地图查阅。"),
    ("luoyang", "国家发展改革委｜隋唐洛阳城遗址", "https://www.ndrc.gov.cn/xwdt/ztzl/dyhgjwhgy/202209/t20220921_1335875_ext.html", "介绍605年营建、都城格局和不同历史时期的称呼。"),
]:
    refs_by_key[key] = f"v228_{key}"
    save("sources", sources, refs_by_key[key], title=title, url=url, note=note)

def refs(keys):
    return [refs_by_key[key] for key in keys.split()]

people = index("people")
for pid, name, call, summary, note, parent, evidence in [
    (loyal, "李忠", "由陈王立储，后降为梁王", "高宗长子，生母刘氏。652年受立为太子，656年储位转给李弘。", "燕王是身后追封。其生母和支持他受立的王皇后是两个人。", zhi, "sons reign t200"),
    (hong, "李弘", "唐高宗与武皇后之子，显庆太子", "原封代王，656年受立为太子，659年一度留京监国。", "后来获追尊孝敬皇帝。他生前未登基。", zhi, "sons reign t200"),
    (su, "苏定方", "名烈，字定方", "曾随李靖出征，显庆时率唐军北道攻阿史那贺鲁，后来领军渡海赴百济。", "战事中的回纥、石国和西突厥各部有各自的作用。", None, "su helu t200"),
    (helu, "阿史那贺鲁", "西突厥沙钵罗可汗", "曾获唐授瑶池都督，后自号可汗。兵败奔石国，到唐后获免死。", "沙钵罗可汗是史书所载称号。他与车鼻可汗为不同人物。", None, "helu reign t200"),
    (xu, "许敬宗", "参与修史、主张立武氏的宰臣", "参与唐初修史，永徽末支持立武氏，显庆时升任中书令，审理并扩展长孙无忌案。", "任免与参修书目可并证。史书对其品行的评价与其真实任职须分开看。", None, "xu reign t200"),
]:
    save("people", people, pid, name=name, call=call, summary=summary, note=note,
         era="唐高宗时期", temple="", reign="", parent=parent, kind="人物", dynasty="tang", sources=refs(evidence))

rows = [
    ("granaries", 655, "永徽六年八月", "经济", "长安米贵，官仓出粮并设常平仓",
     "连日大雨造成道路不通，京师米价上涨。朝廷出仓粮粜卖，又在长安东市、西市置常平仓。",
     "出粜是在市场出售仓粮。因这次价格上涨而作的处置，与651年给受灾贫户赈贷的用途有别。",
     {zhi: "在位时出仓粮并设仓"}, "reign t200"),
    ("chu_exile", 655, "永徽六年九月", "政治", "褚遂良因反对改立皇后出任潭州",
     "高宗议立武昭仪为皇后，褚遂良反对。九月诏出褚遂良为潭州都督，次月才宣告废王氏、立武氏。",
     "褚遂良离开中枢在废立诏令之前，其他反对者的调任多见于显庆年间。",
     {zhi: "命褚遂良出任潭州", chu: "因进谏离开中枢"}, "reign chu t200"),
    ("depose", 655, "永徽六年十月", "政治", "王皇后被废，诏立武氏",
     "高宗下诏，废王皇后与萧氏为庶人，立原昭仪武氏为皇后。许敬宗等赞成改立。",
     "诏书与本纪能定位废立。宫中谈话和两位被废者的死因在传记中写法不同。十一月仍有正式册礼。",
     {zhi: "下令废立", wang: "被废为庶人", wu: "由昭仪获立", xu: "支持更立皇后"}, "reign queen t200 xu"),
    ("enthrone", 655, "永徽六年十一月", "政治", "李勣、于志宁奉命册武皇后",
     "十月诏立武氏后，十一月朔，高宗临轩，遣司空李勣、左仆射于志宁行册礼。百官等在肃义门行朝见礼，皇后随后见于庙。",
     "应区分作出废立决定与新皇后的公开册礼。次年正月另有储君更替，其诏令与册后分属两件事。",
     {zhi: "命大臣行册礼", wu: "受册为皇后", "t_lishiji": "奉命主持册礼"}, "reign t200"),
    ("heir", 656, "显庆元年正月", "政治", "改封李忠为梁王，立李弘为太子",
     "高宗命原太子李忠降为梁王，立代王李弘为太子，随即改元显庆。此前许敬宗曾上疏讨论储位。",
     "李忠的生母是刘氏，李弘的生母是武皇后。王氏改废与太子更换相隔数月。",
     {zhi: "下令易储并改元", loyal: "由皇太子降为梁王", hong: "由代王入东宫", wu: "新太子生母", xu: "曾上疏主张换储"}, "reign t200 sons xu"),
    ("history", 656, "显庆元年五月", "文化", "史官进呈《五代史志》",
     "长孙无忌进呈史官所修三十卷《五代史志》，记梁、陈、北齐、北周、隋的制度。传行本编入《隋书》的十志。",
     "贞观时五史的本纪、列传与显庆进呈的志书属于不同的编纂阶段。这里的五代指隋及更早四朝。",
     {zhi: "接收史官进呈", wuji: "进呈《五代史志》"}, "reign annals xu"),
    ("march", 657, "显庆二年初", "军事", "苏定方与弥射、步真分道出兵",
     "唐使苏定方率任雅相、萧嗣业等会同回纥兵自北道进军。阿史那弥射、阿史那步真从南道招集旧部。",
     "北路有唐与回纥兵，南路倚重原西突厥首领。高宗本纪与《通鉴》对任命月次所记有异，此处合记年初。",
     {zhi: "遣将分道出兵", su: "统北道军", helu: "西突厥一方的可汗"}, "reign t200 helu su"),
    ("battle", 657, "显庆二年冬", "军事", "唐军击败阿史那贺鲁",
     "苏定方等击败贺鲁所领军队。贺鲁逃往石国方向，在苏咄城被拘执，后来由石国方面交给萧嗣业。",
     "战败、逃亡和被交付先后发生。关于如何出城诱捕，史书记载有细节差异。此后唐另给各部设置名号和官职。",
     {zhi: "在位时对西突厥用兵", su: "率北道军进击", helu: "兵败后被拘执"}, "reign t200 helu su"),
    ("protect", 657, "显庆二年十二月", "政治", "西突厥战后设置昆陵、濛池都护府",
     "唐廷分设昆陵、濛池，以阿史那弥射统五咄陆、阿史那步真统五弩失毕，并分别授可汗名号与都护职。",
     "这次设置是对部分西突厥部众的组织安排。各首领仍有原有部众关系，名义设置与实际控制需要分别核对。",
     {zhi: "任命都护并授可汗名号", helu: "原有部众在战败后被重新安排"}, "reign t200 helu"),
    ("eastern", 657, "显庆二年十二月", "政治", "洛阳宫改号东都",
     "高宗下诏以洛阳宫为东都，洛州官员员额与品秩依雍州，并调整若干州县隶属。",
     "659年高宗自长安往东都，曾留太子在京监国。东都的设立、皇帝驻跸和两地分理政务可以分别查证。",
     {zhi: "下敕改号并更定官制"}, "reign t200 luoyang"),
    ("anxi", 658, "显庆三年五月", "政治", "安西都护府移治龟兹",
     "《通鉴》系安西都护府从高昌故地迁至龟兹于显庆三年五月，旧治仍设西州都督府。",
     "移治涉及官署驻地。高昌设治、龟兹被攻取及之后调整，各有日期，不能将移治日当作唐进入龟兹的日期。",
     {zhi: "在位时改置安西驻地"}, "reign t200"),
    ("pardon", 658, "显庆三年十一月", "政治", "贺鲁至唐，被献于昭陵后免死",
     "贺鲁被送到唐，朝廷将其献于昭陵，下诏免死。《旧唐书》西突厥传另提到太庙。",
     "俘虏到京与上一年战败、石国交付不同。免死诏改变个人的结局，并未撤销此前关于各部的安排。",
     {zhi: "下诏免死", helu: "被送至唐，获免死"}, "t200 helu"),
    ("investigation", 659, "显庆四年四月", "政治", "许敬宗奏案后，长孙无忌被置黔州",
     "朝廷令许敬宗与辛茂将查韦季方等被告结党一事。许敬宗奏称牵涉长孙无忌谋反。高宗下诏削去长孙无忌太尉等，置于黔州。",
     "《通鉴》明确记当时未召长孙无忌当面讯问。奏称、贬逐与后来的复按是不同环节。",
     {zhi: "下诏令赴黔州", xu: "奉命查问并上奏", wuji: "被指涉案并安置黔州"}, "t200 reign wuji xu"),
    ("death", 659, "显庆四年七月", "社会", "长孙无忌在黔州被迫自尽",
     "朝廷命大臣覆按。许敬宗遣袁公瑜等至黔州重问，史书记长孙无忌被迫自尽。柳奭在流所被杀，韩瑗已死，家属另受籍没、流徙等处分。",
     "史书所记执行经过可以比较。案卷未存，无法由后人的叙述逐项复原长孙无忌的证言和各人具体责任。",
     {zhi: "在位期间遣使覆按", xu: "参与覆按并派人至黔州", wuji: "被迫自尽"}, "t200 wuji xu"),
    ("surname", 659, "显庆四年", "社会", "重修姓氏排序，改名《姓氏录》",
     "朝廷命重修贞观《氏族志》，按唐朝官品等重新定等，皇后家族列在首等。以军功获五品官者也可入录。",
     "官修分类改变与地方婚姻声望不同步。十月另颁婚姻与聘财限制，史书仍记有人绕过禁令。",
     {zhi: "命重修旧书", wu: "后族列首等", xu: "参与改修提议"}, "t200 xu"),
    ("marriage", 659, "显庆四年十月", "社会", "诏限部分旧族通婚并规定聘财",
     "朝廷指定若干旧族支系不得相互结婚，并规定嫁女受财的数额与陪门财限制。",
     "诏令试图干预门第联姻与财物往来。《通鉴》仍记私下送女成婚等做法，诏文不能代表所有家庭的实际选择。",
     {zhi: "颁行婚姻与聘财限制"}, "t200 xu"),
    ("regent", 659, "显庆四年闰十月", "政治", "高宗赴东都，李弘留京监国",
     "高宗离开长安赴东都，诏太子李弘监国。《通鉴》还记高宗后来召李弘赴行在。",
     "监国是受命暂理政事。李弘是太子，未即皇帝位。",
     {zhi: "命太子监国", hong: "奉诏留京监国"}, "reign t200 sons"),
]

events = index("events")
ids = dict(enthrone=enthrone, battle=battle)
for key, year, date, category, title, body, impact, roles, evidence in rows:
    eid = ids.setdefault(key, f"v228_{key}")
    save("events", events, eid, title=title, year=f"{date}（{year}）", sortYear=year, category=category,
         kind="历史事件", body=body, impact=impact, people=list(roles), peopleRoles=roles, sources=refs(evidence))
events[ids["eastern"]]["objects"] = [gate]
events[ids["history"]]["objects"] = ["v228_obj_five_treatises", "v223_obj_five_histories"]
for eid, pid, role, evidence in [
    ("v227_heir", loyal, "由陈王立为太子", "sons"),
    ("v227_border", helu, "攻金岭城、蒲类县", "helu"),
]:
    event = events[eid]
    event["people"] = unique(event["people"] + [pid])
    event["peopleRoles"][pid] = role
    event["sources"] = unique(event["sources"] + refs(evidence))

objects = index("objects")
save("objects", objects, gate, title="洛阳定鼎门遗址", subtitle="从外郭南门进入东都", symbol="building.columns",
     people=[zhi, "sui_yangdi"], dynasties=["tang", "sui"],
     body="门、路与坊\n\n定鼎门是隋唐洛阳城外郭城南门。遗址包括门道和城墙等，也能连到天街南段及周边里坊。由南向北，可以从城门进入主街，并辨认城市道路与居住街坊的关系。\n\n城址比东都诏令早\n\n隋大业初开始营建此城。657年高宗以洛阳宫为东都时，新定官署也利用了既有城市空间。城门遗迹可以说明都城格局的延续，官制和置都的日期则要从本纪与编年核对。\n\n遗址和展示建筑\n\n现场可见的保护展示建筑是现代建设。门道、台基等遗址与复原形制要分别观察。定鼎门及周边遗存列入长安—天山廊道路网世界遗产。",
     note="城门遗存、保护展示建筑与657年东都诏令各有证据。", sources=refs("dingding luoyang unesco reign"))

save("objects", objects, "v228_obj_five_treatises", title="显庆《五代史志》", subtitle="今见于《隋书》的十志",
     symbol="book.closed", people=[zhi, wuji, "t_linghudefen"], dynasties=["tang", "sui"],
     body="贞观十年进呈梁、陈、北齐、北周、隋五史纪传。656年，朝廷又收到史官所修《五代史志》三十卷。此书后来并入《隋书》，可按卷六至卷三十五查读。\n\n十类志书包含礼仪、音乐、律历、天文、五行、食货、刑法、百官、地理、经籍。读〈食货〉可以顺次比较各代制度，读〈百官〉可以看到同一官名怎样随时代变化。尽管编入《隋书》，内容仍涉及梁、陈、北齐、北周与隋。\n\n志书的材料选取反映唐代史官的制度关切。读其中的征税、仓粮或官品条文，还需与文书、实物及各代纪传相参。",
     note="三十卷为十类制度志书。五代在此指五部前朝史的对象。",
     sources=refs("reign huiyao suishu"))

chapters = {
    loyal: [
        ("生母刘氏，先封陈王", "李忠是唐高宗长子。史书列高宗诸子及生母，明确李忠出自后宫刘氏。他在高宗仍为太子时出生，贞观二十年封陈王，永徽元年任雍州牧。到652年，陈王才受立为皇太子。封王、任官和入东宫属于三种任命，要按各自的诏令辨认。", "sons reign", "@v227_heir heir", [zhi, wang]),
        ("王皇后支持他立储", "652年王皇后没有亲生子，列传称其舅柳奭劝后支持李忠，再由朝臣奏请。高宗正式下令立陈王为储，另设师保。王后支持李忠，不能改变他的亲生母系。史书记下的动机是后来整理的叙述，立储和师保的任命可以另由本纪核对。", "sons reign t200", "@v227_queen @v227_heir", [zhi, wang, wuji]),
        ("加元服时仍在东宫", "永徽六年二月，太子李忠加元服，朝廷同时颁布赦令并举行宴饮。一年之中他先以太子身份参加礼仪，之后宫中才发生废后、册后。把冠礼与两次册立放在同一时间线上，可以看出当时太子地位并未随某一场礼仪自动得到长期保证。", "sons reign", "@v227_heir depose enthrone", [zhi, wang, hong]),
        ("换储之后改称梁王", "656年正月高宗让李忠离开东宫，改封梁王，另立代王李弘为太子。李忠出就地方，先领梁州，后任房州刺史。诏令中的王爵、地方职务与朝廷给予的实封分别记在本纪和本传。李忠离开东宫与李弘受立记在同一天。两人的生母、先前所封王爵在列传中也有记载。", "sons reign t200", "heir", [zhi, hong, xu]),
        ("离京多年后才被赐死", "本传载李忠在显庆五年被废为庶人，迁往黔州。麟德元年，李忠又在上官仪等案中被指涉案，处死于徙所。这一结局并未与656年换储同时发生。列传对牵连提出异议，存世材料不足以复原全部案情，仍可明确从梁王到庶人再到赐死的次序。", "sons", "heir", [zhi, hong]),
        ("燕王是身后追封", "李忠死后，史书载太子李弘上请收葬。神龙初，朝廷又追封李忠为燕王并赠官。篇名写燕王，是身后名号。若以燕王作为查找入口，仍要把陈王、皇太子、梁王、庶人放回各自的年代，才不会把几道诏令和不同阶段混为一事。", "sons", "@v227_heir heir", [zhi, hong]),
    ],
    hong: [
        ("代王李弘与父母", "李弘是高宗与武氏所生。永徽六年正月封代王，武氏当时尚未受册为皇后。当年秋冬高宗废王氏，后行武氏册礼。读父母身份时须按当时名分辨认。代王的册封与武氏后来成为皇后，各有不同诏令与礼仪。", "sons reign", "depose enthrone heir", [zhi, wu, loyal]),
        ("显庆改元前后进入东宫", "656年正月，朝廷将李忠降为梁王，立李弘为太子，紧接着改元显庆。许敬宗曾上疏，主张按新皇后之子的身份来调整储位。这是有立场的奏议，须与高宗实际发布的命令并读。此时被称为代王的李弘才由王府进入东宫。", "sons reign t200", "heir", [zhi, loyal, xu]),
        ("闰十月受命监国", "659年高宗赴东都，命李弘在长安监国。《通鉴》还记皇帝不久召太子赴行在。史书所见是皇帝离京时的临时政务安排。监国并不把皇位转给太子，且实际由哪些东宫属官参与处理政务，须另见任官及具体事务记录。", "sons reign t200", "eastern regent", [zhi, wu]),
        ("同一帝室里两条不同履历", "李忠与李弘为同父异母兄弟，先后担任皇太子，相隔四年。公元656年对应李忠离开储位和李弘入储。后来的传记又写李弘请求收葬李忠。前一事件是朝廷更换继承安排，后一件是身后请葬，不能由一段关系概括二人全部经历。", "sons t200", "@v227_heir heir", [loyal, zhi]),
        ("身后获追尊，生前未即位", "李弘生前终为太子，身后被追尊为孝敬皇帝。官修史会以追尊号作为篇名，陵寝和祭祀也使用身后称号。皇位继承次序要依据正式即位的记载。读到孝敬皇帝时，可以回查太子监国和生前任事，分清称号为何出现。", "sons", "heir regent", [zhi, wu, loyal]),
        ("两地之间的东宫职责", "显庆二年改洛阳宫为东都。659年高宗再去洛阳时，长安的太子和东都的皇帝曾分处两地。太子受命暂处京师，随后又被召赴行在。把东都设置与监国命令连起来读，可以看到东宫岗位如何随皇帝所在而改变。", "reign t200", "eastern regent", [zhi, wu]),
    ],
    su: [
        ("随李靖出征与后来独领一军", "苏定方名烈，以字行。列传记他在贞观初随李靖袭击颉利，后来在高宗朝任军职。显庆二年再征西突厥时，苏定方已担任北道行军总管。两段经历分别对应东突厥颉利与西突厥贺鲁，边地政权、作战方向和他的职掌都不同。", "su", "@v43t_eastturk march", [zhi, "t_lijing", helu]),
        ("北道与南道各有人马", "苏定方一路有任雅相、萧嗣业等，并有回纥力量参加。南路由阿史那弥射和步真招集旧众。两人本为西突厥首领，各有部众基础。唐军的进路与草原内的关系重组交织，虽有主帅，却不能把各支兵与各处的交涉全归于一人。", "su helu t200", "march battle", [zhi, helu]),
        ("击败敌军之后还要继续追索", "苏定方由北道推进，经过与贺鲁军接战、收降和追赶等阶段。贺鲁逃到石国附近，并在苏咄城被拘执，交给萧嗣业。这些事不同于主战场的胜负。唐朝编年和列传都写石国参与，具体如何拘捕、何人交接则有不同详略。", "su helu t200", "battle pardon", [zhi, helu]),
        ("战后命令涉及各部首领", "贺鲁败后，唐授阿史那弥射昆陵都护、授阿史那步真濛池都护，并分别给可汗名号。北路领兵的苏定方与承接部众的首领地位不同。用兵、授官与安置各部发生在相邻时期，能够查到新任命，但当地各部如何服从仍须继续追踪。", "helu t200", "battle protect anxi", [zhi, helu]),
        ("西陲经历之后转向百济", "苏定方后来领军赴百济。其本传把这些功绩列在同一人履历中，可是对贺鲁的行动主要依托草原兵路，百济战事则涉及渡海与新罗合作。高宗初期任用将领的连续性，要和各地兵粮交通、所面对的政权变化分开理解。", "su reign", "march battle", [zhi, helu]),
        ("战果数字要回到体例中理解", "本传和编年分别记将领、进兵方向、投降与斩获。编年便于核对先后，列传重在勾画一人履历。若要判断事件的影响，可先比对哪些首领归附、何时获授官号。史书所报兵数和人口多有叙述目的，不能直接当作可复算的名册。", "su helu t200", "march battle protect", [zhi, helu]),
    ],
    helu: [
        ("早年受唐置瑶池都督府", "阿史那贺鲁原参与西突厥内部争夺。贞观末有归附并获唐官的过程，649年高宗尚未即位，唐已置瑶池都督府、以贺鲁为都督。官号可以用来定位他与唐的关系，却不能据此认定原有西突厥诸部都已放弃各自首领。", "helu annals", "@v226_death @v227_border", [zhi, "t_taizong"]),
        ("攻金岭与蒲类发生在永徽", "高宗即位后，贺鲁收纳旧部并自号沙钵罗可汗。651年所领军队攻入金岭城、蒲类县。唐遣梁建方、契苾何力等应战。这轮出兵与数年后苏定方领北道军不是同一行动。两条史事之间还有唐与回纥等诸部关系的变化。", "helu reign", "@v227_border march", [zhi, su]),
        ("五咄陆和五弩失毕各有首领", "十姓各部并非在所有时期都听同一个可汗。列传写贺鲁聚集部众，又写阿史那弥射、步真各自有号召力。657年唐发北路军，南道另派弥射、步真招旧部。这也是为何战后任新的都护时，还要分别按原有部众组织分配职任。", "helu t200", "march battle protect", [su, zhi]),
        ("苏咄城与石国的交付", "贺鲁战败渡河，向石国方面奔走，在苏咄城被拘执。史书提及人马疲乏及诱捕经过，细节在两书间不完全一致。西突厥传与编年都记萧嗣业后来接收贺鲁，因而可以理解战败、被当地拘执、被唐军接收的先后。", "helu t200", "battle pardon", [su, zhi]),
        ("到唐后免死", "转送到唐廷之后，贺鲁在昭陵受到献俘礼的处置，史书载高宗特许免死。旧唐书西突厥传也写太庙，并把去世系于显庆四年。败军领袖的个人结局，与唐廷对原有部众的新安排是不同问题，书中都留有线索。", "helu t200", "pardon protect", [zhi, su]),
        ("西突厥战后和安西驻地", "唐战后授弥射、步真新官号，又在若干部落设置府州。龟兹的安西都护府移治见于次年。府州名目和移治文书能说明唐廷怎样规划辖区，但不能据此推定所有道路、城镇和人口均由唐直接编管。不同地方的首领地位仍需另查。", "helu t200", "protect anxi", [zhi, su]),
    ],
    xu: [
        ("早年文臣到监修国史", "许敬宗早年在唐廷任文职，历任著作和礼部等职。永徽三年列传记其以卫尉卿加弘文馆学士，兼修国史。他参与的政务既有典礼，也有撰述。列传列出经手的多部著作，监修官是组织、审议等事务的负责人，不能被当作各书唯一作者。", "xu reign", "history", [zhi, wuji]),
        ("支持改立武氏", "655年高宗打算废王皇后而立武昭仪。许敬宗与李义府等支持，褚遂良等反对。九月褚遂良已出任潭州，十月朝廷宣布废立，十一月才有正式册礼。许敬宗支持改立是一项政治选择，他并非册礼中奉命授册的李勣、于志宁。", "xu reign t200", "chu_exile depose enthrone", [zhi, wu, chu]),
        ("换储时以母位论继承", "高宗诸子列传保留许敬宗关于太子名分的奏疏。其主张以新任皇后的生子李弘入东宫，原太子李忠则出为藩王。这是一种有明确目的的论证。官修史显示高宗后来采纳其建议，但奏章的措辞不能代替对两位太子任命日期的核对。", "sons xu t200", "heir", [zhi, loyal, hong]),
        ("从审问韦季方到奏劾长孙无忌", "659年许敬宗与辛茂将奉命查问韦季方等案，随后奏称牵涉长孙无忌。高宗罢免长孙无忌并置黔州，编年史说未召其当面讯问。复按发生在几个月后，许敬宗又遣人往黔州问案。现存叙述多出自后代编纂，无法重建每一句证词。", "xu wuji t200", "investigation death", [zhi, wuji]),
        ("修国史时也有立场问题", "《旧唐书》批评许敬宗监修国史时受自身好恶影响，也列出其参与组织的史书和制度汇编。批评提示文书可能经过删改，不能仅据人物评价就否认所有材料。核查高宗朝的任免与案件，可以把本纪、列传、编年所写的条目分别比较。", "xu reign t200", "history investigation", [zhi, wuji]),
        ("改修族姓和现实联姻", "659年前后，修订贞观《氏族志》的建议得到采纳。官品成为新录分等的重要依据，后族列首等。同年另有针对部分旧族的通婚限制，史书又记录实际婚姻并未尽按诏书行。官修的等级、新诏令及地方婚姻各自需要不同证据。", "xu t200", "surname marriage", [zhi, wu]),
    ],
}
chapters.update({
    zhi: [
        ("废立诏、册礼和换储", "永徽六年九月褚遂良出任潭州，十月高宗宣布废王氏、立武氏，十一月遣大臣行册礼。次年正月，才令李忠出为梁王，立李弘为太子。各项任免与礼仪有自己的文书，顺次阅读可以看清后位与储位如何分别变动。", "reign t200 sons", "chu_exile depose enthrone heir", [wang, wu, loyal, hong]),
        ("东都与两地政务", "657年高宗改洛阳宫为东都，将洛州官员员品比照雍州。两年后赴洛阳时，命太子留长安监国。诏书记录东都官制，定鼎门遗存可以帮助看城郭、道路与里坊格局。二者分别说明国家任官与当时使用的城市空间。", "reign t200 dingding luoyang", "eastern regent", [hong]),
    ],
    wu: [
        ("由昭仪到册为皇后", "高宗十月发废立诏，十一月临轩遣李勣、于志宁行册礼。武氏还须以皇后身份受朝见、见于太庙。次年才立其子李弘为太子。诏令与礼仪可以按纪年互核，后妃传里宫中谈话和死因细节仍有不同叙述。", "reign queen t200 sons", "depose enthrone heir", [zhi, wang, hong]),
    ],
    wuji: [
        ("从进史志到被置黔州", "656年长孙无忌参与进呈《五代史志》，659年被许敬宗奏称涉反。四月安置黔州，七月复按时被迫自尽。《通鉴》记高宗在第一次处置前没有召他当面受问。把两步分开，既能核对史书所记流程，也能明确有关罪证的限度。", "reign t200 wuji xu", "history investigation death", [zhi, xu]),
    ],
})

articles = index("articles", "person")
for pid, sections in chapters.items():
    if pid not in articles:
        save("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [section for section in article["sections"] if "_v228_" not in section["id"]]
    for number, (title, body, evidence, related, figures) in enumerate(sections, 1):
        event_links = [key[1:] if key.startswith("@") else ids[key] for key in related.split()]
        article["sections"].append(dict(id=f"{pid}_v228_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=event_links, sources=refs(evidence)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "永徽末至显庆"
associations = [
    (zhi, loyal, "永徽年间册立的太子", "先立后废他的父亲", "652年立储，656年改封梁王。", "reign sons"),
    (zhi, hong, "显庆年间册立的太子", "立其为太子的父亲", "656年受立，659年奉命监国。", "reign sons"),
    (zhi, su, "征贺鲁北道主将", "委派其出兵的唐帝", "657年从北路率军推进。", "su reign t200"),
    (zhi, helu, "遭唐军俘获的西突厥可汗", "在其到唐后下令免死的唐帝", "657年战败，658年到唐。", "helu t200"),
    (zhi, xu, "支持易后、易储的宰臣", "任其参与政务的唐帝", "后任中书令并奉命查问长孙无忌案。", "xu reign t200"),
    (loyal, hong, "继自己受立的异母弟弟", "此前受立为太子的异母兄长", "同父，李忠母刘氏，李弘母武氏。", "sons reign"),
    (su, helu, "西突厥战事中的对手", "受唐廷委任的北道主将", "贺鲁败后被石国方面送交唐军。", "su helu t200"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=refs(evidence),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, evidence in associations
)
family = [
    (loyal, zhi, "father", "唐高宗长子，生母为刘氏。"),
    (hong, zhi, "father", "唐高宗与武氏所生。"),
    (hong, wu, "mother", "武皇后所生，母子关系见高宗诸子传。"),
]
family_pairs = {(origin, target, kind) for origin, target, kind, _ in family}
data["familyLinks"] = [row for row in data["familyLinks"]
                       if (row["from"], row["to"], row["kind"]) not in family_pairs]
data["familyLinks"].extend(
    dict(kind=kind, note=note, sources=refs("sons"), **{"from": origin, "to": target})
    for origin, target, kind, note in family
)
context = next(row for row in data["reignContexts"] if row["person"] == zhi)
context["events"] = unique(context["events"] + list(ids.values()))
context["people"] = unique(context["people"] + [loyal, hong, su, helu, xu])
context["sources"] = unique(context["sources"] + refs("t200 sons su helu xu"))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(row for row in profile["sections"] if row["id"] == "tang-government")
addition = "永徽末更立皇后后，朝廷又改换太子。显庆二年洛阳宫改号东都，此后高宗在长安、洛阳之间往还时，太子一度留在长安监国。同一时期，西突厥战后另行设置昆陵、濛池，安西随后移治龟兹。具体任官与两地政务须按年代阅读。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + refs("reign t200 sons helu"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 202
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
