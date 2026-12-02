#!/usr/bin/env python3
"""Connect the late Gaozong reign to the 684 succession and regency."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (204, 205)

gao, wu, xian, zhong, rui = "t_gaozong", "t_wuzetian", "t_li_xian_zhanghuai", "t_zhongzong", "t_ruizong"
pei, jing, lou, go = "t_peiyan", "t_xujingye", "t_loushide", "t_gojang"
ji, heuk, liu = "t_lishiji", "t_heukchisangji", "t_liurengui"
book, stele = "v231_obj_houhanshu", "v231_obj_shusheng_stele"
refs = dict(t202="v230_t202", gaoben="v43t_jts5", wuben="v43t_jts6", heirs="v43t_jts7",
            sons="v228_sons", east="v229_east", heuk="v229_heuk", ji="v225_ji", liu="v229_liu",
            tomb="v43t_qianling_site", huiyao="v223_huiyao")

def index(key, field="id"):
    return {row[field]: row for row in data[key]}

def put(key, rows, identifier, **fields):
    if identifier not in rows:
        rows[identifier] = {("person" if key == "articles" else "id"): identifier}
        data[key].append(rows[identifier])
    rows[identifier].update(fields)

def unique(items):
    return list(dict.fromkeys(items))

def evidence(keys):
    return [refs[key] for key in keys.split()]

sources = index("sources")
for key, title, url, note in [
    ("t203", "《资治通鉴》卷二百三·唐纪十九", "https://zh.wikisource.org/wiki/資治通鑑/卷203", "记关中饥荒、遗诏与废立、裴炎下狱、神都改名和扬州战事。"),
    ("pei", "《旧唐书》卷八十七·裴炎传", "https://zh.wikisource.org/wiki/舊唐書/卷87", "记裴炎参与废立、与临朝太后的争议、案件及身后追复。"),
    ("lou", "《旧唐书》卷九十三·娄师德传", "https://zh.wikisource.org/wiki/舊唐書/卷93", "记娄师德出使吐蕃和主管营田，后在武周任宰相。"),
    ("book", "《后汉书》纪传、志及传世注释", "https://zh.wikisource.org/wiki/後漢書", "传世通行本可分读范晔纪传、司马彪诸志及不同年代的注释。"),
    ("stele", "乾陵管理处｜述圣纪碑", "https://shanxiqianling.com/culture/show-453-234.html", "实物编目说明碑在司马道西侧、由七节组成，武则天撰文，李显书丹。"),
]:
    refs[key] = f"v231_{key}"
    put("sources", sources, refs[key], title=title, url=url, note=note)

people = index("people")
for pid, name, call, summary, note, keys in [
    (pei, "裴炎", "唐高宗遗诏所托的宰相", "受命辅佐继任太子，参与废中宗、立睿宗。后请太后归政，因案被杀。", "他参与684年二月废立，后来提出归政，两事发生在不同处境。", "pei t203 heirs"),
    (jing, "徐敬业", "亦称李敬业，李勣之孙", "袭英国公爵，后被贬。684年在扬州举兵，以恢复被废的李显为号召，兵败身死。", "李姓来自祖辈受赐。唐史有李敬业、徐敬业两种写法。", "ji wuben t203"),
    (lou, "娄师德", "曾出使吐蕃，兼管河源营田", "高宗后期参与对吐蕃交涉与河源军务，后来在武周任宰相。", "造作营田、任边地军职和入相是先后不同的任事阶段。", "lou t202"),
    (go, "高藏", "又称宝藏王，高句丽末王", "平壤陷落后被俘赴唐。677年唐给他辽东州都督、朝鲜王等职号，遣归安辑旧部。", "后两项是唐朝授官与封号。平壤的旧王廷已在668年覆亡。", "east t202 gaoben"),
]:
    put("people", people, pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="唐高宗至武后临朝", temple="", reign="", sources=evidence(keys))

rows = [
    ("history_note", 676, "仪凤元年十二月", "文化", "李贤等所注《后汉书》进呈",
     "太子李贤组织张大安、刘讷言等注释范晔《后汉书》，完成后上呈朝廷，奉诏收贮。",
     "李贤组织的是唐代纪传注，范晔正文出自刘宋。传世通行本另合入司马彪的志和梁刘昭的注，阅读时可以先辨卷目及注者。",
     {gao: "接收注书并命官府收贮", xian: "组织东宫人员注书"}, "gaoben huiyao sons book", [book]),
    ("andong_xincheng", 677, "仪凤二年二月", "政治", "安东移至新城，高藏获任辽东州都督",
     "唐又将安东都护府移到新城，封高藏为朝鲜王，令其率部分此前迁居诸州的高句丽人赴辽东。扶余隆同期受命安辑百济余众。",
     "这是继676年从平壤移治辽东故城之后的又一次调整。高藏所获职号出自唐廷，《旧唐书》本纪记其封号为朝鲜郡王。",
     {gao: "下令移治并授官", go: "由入唐的旧王受任辽东州都督"}, "t202 gaoben east", []),
    ("drought", 677, "仪凤二年", "经济", "河南、河北旱，赈济改由州县办理",
     "朝廷原拟遣崔谧等巡问赈济。刘思立上疏称正值收麦、养蚕忙季，百姓迎候使者和办理名簿容易耽误生计，建议先由州县发放。",
     "《通鉴》记巡问使者最终未出行。材料交代的是救济如何组织，各州县实际给粮多寡仍需地方记录。",
     {gao: "在位时听取刘思立意见"}, "t202 gaoben", []),
    ("qinghai", 678, "仪凤三年秋", "军事", "青海之战唐军失利，刘审礼被俘",
     "李敬玄领唐军与吐蕃论钦陵所部交战，前军将领刘审礼被俘。黑齿常之参与掩护余军脱困，随后获任河源军副使。",
     "这是继670年大非川之战之后的另一次失利。前军被俘、余部退回与战后改变任命分属不同节点。",
     {gao: "在位时命军西征并奖擢常之", heuk: "参与救出余军，获任河源军副使", lou: "战后奉命收集散兵"}, "t202 gaoben heuk lou", []),
    ("chiling", 678, "仪凤三年战后", "政治", "娄师德奉命赴赤岭与吐蕃交涉",
     "唐军在青海失利后，娄师德先领命收集散兵，又奉命出使。吐蕃将领论赞婆在赤岭迎接，双方进行交涉。",
     "《通鉴》记此后数年该方未犯边，军务和交涉在战后同时进行。唐史没有保留完整谈判文书。",
     {gao: "遣娄师德出使", lou: "赴赤岭与论赞婆交涉"}, "t202 lou", []),
    ("luoyang_relief", 679, "仪凤四年二月", "社会", "东都发生饥荒，官府出糙米救饥",
     "洛阳出现粮食短缺。《旧唐书》本纪记官府向饥民发放糙米。",
     "这里只能核查救济的地点、所用粮食品种和大致日期。682年关中饥荒发生在另一地，也另有皇帝东行的记载。",
     {gao: "在位时官府出粮救饥"}, "gaoben", []),
    ("postfields", 680, "调露二年七月", "经济", "黑齿常之在河源增设烽戍、经营屯田",
     "黑齿常之在河源军任事时，考虑长距离运粮不易，增设戍守据点、开辟屯田，由当地出粮支撑部分驻军需要。",
     "《旧唐书》本传与《通鉴》所记年收数量不同。可以确认营田与防务配套，不能把其中一个粮数视为精确统计。",
     {gao: "任命河源军经略大使", heuk: "经营烽戍与屯田"}, "t202 heuk", []),
    ("xian_deposed", 680, "调露二年八月", "政治", "太子李贤被废为庶人",
     "朝廷命薛元超、裴炎、高智周等查问东宫。史书记东宫马坊搜出黑甲，相关口供又牵连明崇俨案。高宗下诏废李贤为庶人。",
     "搜检、史书所载口供与朝廷正式处分可以分别查阅。现存材料不足以证明每条指控，关于李贤生母的宫中流言也缺乏证据。",
     {gao: "下诏废储", xian: "由太子废为庶人", wu: "在史书所记废储争议中主张处分", pei: "奉命参与查问"}, "sons gaoben t202 pei", []),
    ("zhe", 680, "永隆元年八月", "政治", "英王李哲受立为皇太子",
     "李贤被废次日，唐廷册立英王李哲为皇太子，改元永隆。李哲原名李显，于此前封英王时改名。",
     "李显与李哲是同一人，李贤是他的兄长。这一年李哲进入东宫，正式即位发生在高宗去世之后。",
     {gao: "另立英王为太子", zhong: "以李哲之名入主东宫"}, "heirs sons gaoben t202", []),
    ("famine", 682, "永淳元年四月", "社会", "关中饥荒，高宗东行，太子留京监国",
     "关中粮食紧缺，米价上涨。高宗赴东都，留太子李哲守长安，刘仁轨、裴炎和薛元超辅佐。《通鉴》记部分随行人员途中饿死。",
     "出行、两京政务分工与粮价有同一时期的记载。《通鉴》所记每斗三百钱指当时所述情势，不能推为全唐或全国平均米价。",
     {gao: "因饥荒赴东都", zhong: "留京监国", liu: "受命辅佐监国", pei: "受命辅佐监国"}, "gaoben t203 heirs", []),
    ("will", 683, "弘道元年十二月", "政治", "李治卒于东都，遗诏命太子继位",
     "高宗在东都贞观殿去世。裴炎受遗命辅政。遗诏要求太子在柩前即位，军国大事有不能决定的，兼取天后指示。",
     "遗诏所写的权限与此后太后实际裁决政务须分别观察。《通鉴》按日分记高宗去世和太子即位。",
     {gao: "病逝前留诏", zhong: "遗诏指定继位者", wu: "遗诏所及的军国大事参决者", pei: "受遗命辅政"}, "gaoben heirs t203 pei", []),
    ("zhong_throne", 684, "弘道元年十二月", "政治", "李显正式即位，尊武氏为皇太后",
     "高宗去世后，太子按遗诏继位。《通鉴》系即位于十二月甲子，武氏由天后尊为皇太后，政事实际多由太后裁决。",
     "旧纪年的十二月跨到公历684年初。中宗首次登基、二月被废、705年复位属于三个节点。",
     {zhong: "首次即位", wu: "受尊皇太后并裁决政事", pei: "受命辅政"}, "t203 heirs wuben pei", []),
    ("deposed", 684, "嗣圣元年二月", "政治", "李显被废为庐陵王",
     "《通鉴》记李显与裴炎争议韦玄贞任官。武太后在乾元殿召集百官，宣布废李显为庐陵王，裴炎等参与执行。",
     "史书里的争执言辞是后世叙事的一部分。废黜有明确日期，李旦于次日即位。",
     {zhong: "由皇帝降为庐陵王", wu: "发布废黜令", pei: "参与商议和执行废黜"}, "t203 heirs wuben pei", []),
    ("rui_throne", 684, "文明元年二月", "政治", "李旦即位，武太后继续临朝",
     "废庐陵王次日，武太后立豫王李旦为帝。睿宗当时居别殿，政务主要由太后决断。",
     "此时仍用唐国号。李旦的皇帝名位与武太后的实际裁决权并存，690年才改国号为周。",
     {rui: "受立为帝", wu: "拥立李旦并继续临朝", pei: "参与废立"}, "t203 heirs wuben pei", []),
    ("xian_death", 684, "文明元年三月", "政治", "废太子李贤在巴州被迫自尽",
     "武太后遣丘神勣赴李贤迁居的巴州，名义是检校其宅。丘神勣到后逼李贤自尽。太后举哀，贬丘神勣，将李贤追封为雍王。",
     "《通鉴》认为派遣时另有授意，《旧唐书》记差遣、强迫自尽及其后处分。公开命令与私下动机的证据各有分量。",
     {xian: "在巴州被迫自尽", wu: "遣丘神勣赴巴州，后来举哀"}, "t203 sons", []),
    ("qianling", 684, "文明元年八月", "文化", "唐高宗入葬乾陵",
     "唐廷将高宗葬于梁山乾陵，定庙号为高宗。陵园地表同一轴线上后来形成石刻、门阙和纪功碑等设施。",
     "684年是高宗入葬的时间。武则天在706年与其合葬。述圣纪碑记录的是皇室怎样纪念高宗，难以据碑独立检验所述政绩。",
     {gao: "葬在乾陵，庙号高宗", wu: "太后临朝期间主持陵事", zhong: "管理处记其为述圣纪碑书丹者"}, "gaoben t203 tomb stele", [stele, "v61_obj_qianling_landscape"]),
    ("shendu", 684, "光宅元年九月", "政治", "东都改称神都，朝廷调整官署名称",
     "太后执政期间改东都为神都，改门下省为鸾台、中书省为凤阁，尚书省等多处改名，又设置右肃政台。",
     "城名、官名和机构安排由此改变。官名不能直接用来判断国号：此时仍属唐朝。",
     {wu: "临朝时推行改名", rui: "在位时东都改称神都", pei: "中书令随改制称内史"}, "t203 wuben heirs", []),
    ("yangzhou", 684, "光宅元年九月", "军事", "徐敬业在扬州起兵",
     "徐敬业与唐之奇、魏思温等在扬州起兵，以匡复庐陵王为号召，骆宾王为记室并作檄文。朝廷命李孝逸领兵前往。",
     "檄文是写给政治对手和州县的公开文书，指控须与别种材料对读。以恢复李显为号召，也不能证明得到李显授权。",
     {jing: "发兵并号召恢复庐陵王", rui: "在位时发生扬州兵变", wu: "临朝时命将平乱"}, "t203 wuben ji", []),
    ("pei_death", 684, "光宅元年十月", "政治", "裴炎请太后归政，随后被处死",
     "扬州起兵后，裴炎建议太后把政务归还皇帝。崔察等以此上奏指称裴炎另有图谋，朝廷命人审讯，后将裴炎处死。",
     "刘景先、胡元范等曾为裴炎申辩。案中指控、廷臣意见和执行死刑分别有记录。材料不足以坐实裴炎参与扬州起兵。",
     {wu: "临朝时命人审讯并处分", pei: "提出归政，后下狱被杀", rui: "裴炎请将政务还给在位皇帝"}, "pei t203 wuben", []),
    ("yangzhou_end", 684, "光宅元年十一月", "军事", "扬州起兵失败，徐敬业被杀",
     "李孝逸所部击败徐敬业军，后者向江都等地败退。徐敬业及其弟敬猷等在逃途中被部下杀死，扬、润等州重新由朝廷控制。",
     "从九月起兵到十一月败亡，地方州县的响应并不一致。《通鉴》既记楚州一部分官员响应，也记盱眙县和润州的抵抗。",
     {jing: "战败后被部下杀死", wu: "临朝期间平定此役", rui: "在位期间发生此役"}, "t203 wuben ji", []),
]
events = index("events")
ids = {"deposed": "v43t_zhongzong_deposed", "yangzhou": "v43t_jingye"}
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    eid = ids.setdefault(key, f"v231_{key}")
    put("events", events, eid, title=title, year=f"{date}（{year}）", sortYear=year, category=category,
        kind="历史事件", body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=objects)

objects = index("objects")
put("objects", objects, book, title="章怀太子等注《后汉书》", subtitle="刘宋纪传与唐代集注如何同读",
    symbol="book.closed", people=[xian], dynasties=["tang", "han"],
    body="先辨正文和注\n\n范晔在刘宋写成后汉纪传。唐高宗时，章怀太子李贤组织张大安、刘讷言等为这些纪传作注，书成之后进呈。读纪传时，正文的时代与夹注的时代相隔两百多年。\n\n志还有另外的作者和注家\n\n传世通行本的礼仪、祭祀、郡国、百官等志，出自西晋司马彪《续汉书》，并附南朝梁刘昭之注。沿目录分辨纪传和志，就能判断读到的是唐注还是较早的志注。\n\n从一条注释追查史料\n\n注释常解释用字、地名或引旧书。遇到同一事件有两种说法时，可以先确认哪段是范晔的正文，再查注家引用了什么书。东宫集合了多位官员和学者，是这层注释得以成书的条件。",
    note="这是传世文献条目。现存不同刊本和数字转录需要按各自版本查阅。", sources=evidence("sons gaoben huiyao book"))
put("objects", objects, stele, title="乾陵述圣纪碑", subtitle="武则天撰文、李显书丹的高宗纪功碑",
    symbol="text.document", people=[gao, wu, zhong], dynasties=["tang"],
    body="从司马道辨位置\n\n述圣纪碑立在乾陵内城朱雀门外、司马道西侧，与另一侧的无字碑相对。碑体、碑顶和碑座组合为七节，俗称七节碑。可以从轴线和石构结构观察它在陵园中的位置。\n\n碑文的作者和书写者\n\n乾陵管理处记武则天撰碑文、李显书丹，碑上文字追叙李治作为皇帝的功业。书丹是为镌刻而书写的环节，撰文、书写和石刻由不同工作构成。\n\n纪功文与丧葬记录\n\n正史本纪可核对李治何时去世、何时入葬。碑文编排的功业则是皇室有意留下的身后形象。读者还可以把它与相对的无字碑比较，各碑的形制、文字与后代题刻须按实物辨认。",
    note="高宗入葬所据纪年与碑文撰写、书丹及镌刻的时间可分别考察。", sources=evidence("stele tomb gaoben"))

def add_roles(eid, roles, keys):
    event = events[eid]
    event["people"] = unique(event["people"] + list(roles))
    event["peopleRoles"].update(roles)
    event["sources"] = unique(event["sources"] + evidence(keys))

add_roles("v43t_goguryeo_fall", {go: "平壤陷落后被俘"}, "east")
add_roles("v229_andong", {go: "战后随唐军赴唐，受授官职"}, "east t202")

chapters = {
    pei: [
        ("由弘文馆进入官场", "裴炎是绛州闻喜人。《旧唐书》记他由弘文馆生经明经科入仕，曾任地方司仓参军，后在兵部、中书等官署任事。传记把熟读《左传》《汉书》作为早年特征，官署差遣则提供了他从经学出身走入朝廷政务的线索。", "pei", "famine will", [gao]),
        ("参与审问李贤", "680年东宫案中，裴炎同薛元超、高智周等奉命审问。太子马坊搜出甲胄，另一条供词涉及明崇俨被杀，随后李贤遭废。裴炎所任是参加审问，废立由高宗下诏。史书保存的查案经过无法代替未见传存的完整卷宗。", "pei sons t202", "xian_deposed zhe", [xian, gao]),
        ("从辅佐监国到受遗命", "关中饥荒时高宗赴东都，令裴炎等辅太子在京监国。高宗死前又命裴炎辅政。遗诏明列军国大事有不能决定的要取太后指示。读辅政安排，要分别看太子、宰相和太后在诏书中各处什么位置。", "pei t203 heirs", "famine will zhong_throne", [gao, zhong, wu]),
        ("曾主张废李显", "中宗即位后，裴炎反对任韦玄贞为侍中，并把争议报给武太后。太后宣布废李显时，裴炎参与执行，李旦次日即位。任官之争可以从史书记载核对，但宫中对话未必能逐字恢复。这次任官争议是废立的直接契机。", "pei t203 heirs", "deposed rui_throne", [zhong, wu, rui]),
        ("在扬州起兵后请求归政", "徐敬业举兵时，裴炎认为在位皇帝不能亲政，给反对者留下话柄，建议太后还政。崔察反将此视为裴炎另有图谋的迹象。把两种意见并列，可以看到争论的焦点是太后继续裁决政务的安排。在此之前，裴炎也曾反对给武氏祖先追封。那一次争论涉及宗庙与封爵。", "pei t203", "yangzhou pei_death", [jing, wu, rui]),
        ("下狱者与为他说话的人", "裴炎被处死前，刘景先、胡元范等曾为他申辩，后来也遭处分。裴炎早年参与废立，临终因归政议论被治罪，构成两段需要分别理解的过程。其传还收录后来恢复名誉的诏书，反映不同政局作出的评价。", "pei t203", "rui_throne pei_death", [wu, rui]),
    ],
    jing: [
        ("何以有徐、李两种称呼", "徐敬业是李勣之孙。祖上本姓徐，归唐后获赐李姓，孙辈也随用李姓。因此唐系叙事中的李敬业通常指的就是徐敬业。两种姓名同时保留，读者可沿祖孙关系理解姓氏变化及英国公爵位的传承。", "ji t203", "yangzhou", [ji]),
        ("由袭爵到贬官", "《旧唐书》把徐敬业放在李勣家传中，记他承袭爵位。扬州起兵以前他已遭贬。唐之奇、魏思温、杜求仁等也各有任职和被贬经历。史书以失职怨望解释其结集，这属于修史者对动机的归纳。", "ji wuben t203", "yangzhou", [ji, wu]),
        ("为何以庐陵王为号召", "起兵者冒用已经结束的嗣圣年号，并以匡复庐陵王为说。这里的庐陵王是684年二月被废的李显。《通鉴》又记起兵者一度声称废太子李贤仍活着。李显与李贤身份不同，史书所载宣传并不能证明两人参加了这支军队。", "t203 heirs", "deposed xian_death yangzhou", [zhong, xian]),
        ("骆宾王的檄文怎样读", "骆宾王为起兵一方写檄，围绕皇帝名位、皇家继承和武太后的施政提出指控。檄文是争取官员与州县呼应的文书。阅读它，可以辨认作者选择哪些政治话题。要查被指控的事情是否发生，还须与本纪、诏令等材料对照。", "t203 wuben", "yangzhou", [wu, rui]),
        ("州县的选择并不相同", "《通鉴》记楚州有官员响应，也记盱眙有人据县拒绝。润州被攻时，徐敬业的叔父李思文在那里任刺史，向朝廷报告了变故并率部抵抗。地方官员的选择有别，连同一家族内部也各有应对。江都、润州和楚州在记载中是不同地点，不能把几个州县都当成扬州军的一体。", "t203 ji", "yangzhou yangzhou_end", [ji]),
        ("三个月留下了什么记录", "九月起兵，十月攻取润州，十一月徐敬业败退后被部下杀死。裴炎在同一时期请太后归政，也被以谋反案处死。两事在时间上交叉，能查到裴炎曾就兵变作答，仍没有足够证据确认他参与了徐敬业一方的行动。", "t203 pei wuben", "yangzhou pei_death yangzhou_end", [pei, wu]),
    ],
    lou: [
        ("从进士到边地使者", "娄师德字宗仁，郑州原武人，本传记他进士出身。高宗后期，他由御史等职参与边事，经历从监察到出使、营田等差遣。按任职阅读他，比把几个常见的宽厚故事当成全部生平，能看清他长期负责的事务。", "lou t202", "qinghai chiling", [gao]),
        ("青海兵败后收集散兵", "678年李敬玄所领唐军在青海失利，前军将领刘审礼被俘。朝廷命娄师德参预收集散亡的士卒。战后收整军伍与改变将领分工，说明这场战事结束后仍需恢复边地驻守，不能只看胜负的结论。", "lou t202 heuk", "qinghai", [gao, heuk]),
        ("在赤岭和谁交涉", "他奉命入吐蕃交涉，吐蕃将领论赞婆在赤岭迎接。《通鉴》接着记此后一段时期局势趋缓。史书保存了使者、地点和结果概述。会谈的每一条要求没有完整留下，不宜把这段材料解释成一份现存的正式条约。", "t202 lou", "chiling", [gao]),
        ("营田与边地粮食共同安排", "娄师德任河源军司马，并兼知营田。营田是安排劳力和土地生产粮食，用于边军供给。同一地区黑齿常之也经营屯田、修设烽戍。旧史所记任职可查，具体粮产和各次屯垦数字仍要看记载属于哪位官员及哪个阶段。", "lou t202 heuk", "chiling postfields", [heuk]),
        ("从军务转入宰相议政", "武周时期娄师德被任为宰相，但并未由此与边事无关。本传还记他受命处理陇右诸军的军务和转运。宰相名位、边区巡察和营田事务要依当时差遣判断，本传把他后来的行军与营田职责也列在相任之后，可用官名和差遣辨认其职务的变化。", "lou", "chiling postfields", [wu, heuk]),
        ("传记中的性情与任事", "史书常借他同人私下交谈的故事写宽容谨慎。可直接按年代追查的材料，则是青海败后收整部伍、在赤岭出使和主管营田等任事。读人物长篇时，可以先把这些有时地的线索串起来，再看后世何以用轶事概括其为人。", "lou t202", "qinghai chiling postfields", [gao, heuk]),
    ],
    go: [
        ("高藏何以又称宝藏王", "唐史多写高藏，朝鲜半岛史书也使用宝藏王之称。渊盖苏文掌军政以后，高藏为王，王的名位与军政权柄的分布应分别看。渊氏兄弟后来争夺权力时，高藏仍是当时的王，并未因内部权力分裂自动退位。", "east t202", "@v229_namsaeng @v43t_goguryeo_fall", ["t_yeongaesomun", "t_yeonnamsaeng"]),
        ("战败赴唐以后", "668年唐军与新罗军攻取平壤，高藏被俘赴唐。唐廷在平壤设安东都护府，后来另有迁户和移治的措施。高藏个人的处置和原有部众的去向各有记录，失去王廷后，各地居民也并非在同一时间被统一安置。", "east t202 gaoben", "@v43t_goguryeo_fall @v229_andong @v230_resettle", [gao]),
        ("赴辽东所任的是新职", "677年唐廷任高藏为辽东州都督，给朝鲜王等封号，并遣其赴辽东安辑旧人。《旧唐书》高宗本纪写作朝鲜郡王。这些是唐廷颁授的职号。高句丽的王廷早在668年于平壤覆亡。唐廷这次命高藏率部分旧人赴辽东，也未让他回到平壤。", "east t202 gaoben", "andong_xincheng", [gao]),
        ("当年安东再度迁治", "在同一轮安排中，安东都护府又由辽东故城迁往新城。前一年熊津都督府等官署也曾迁移。原百济王族扶余隆同时受命安辑百济余众，但并未因此稳居原都城。两位旧王族的处境有相似处，个人下落各不相同。《通鉴》说朝廷曾令扶余隆寓居高句丽原有地界。", "t202 east gaoben", "@v230_move_seats andong_xincheng", [gao]),
        ("被召还与安置细节", "唐系史籍记高藏在辽东谋与靺鞨联络，事情被发现后召还，继而流邛州。史书的案由来自唐廷一方。较可核实的是官职中止、本人被外迁，还有部分跟随人口被再次分配到其他州。", "t202 east", "andong_xincheng @v230_resettle", [gao]),
        ("高句丽旧人并非都随高藏", "平壤失守后，有人跟随高藏赴辽东，有人随安胜投向新罗，还有人被唐廷迁往江淮和其他内地州。官书用旧户、余众等称谓来归类，名单和亲属关系多不具备。将高藏与安胜两条传记并读，可从不同去向理解亡国后的地区变化。", "east t202", "@v230_resettle @v230_an_seung andong_xincheng", ["t_anseung", gao]),
    ],
    gao: [
        ("关中粮荒与两京政务", "高宗晚年，洛阳和关中都曾饥荒。679年东都官府出糙米救饥。682年则是关中米价上升，高宗赴东都，留太子监国。随后高宗在洛阳病逝，遗命中的军国大事与太后权限成为新朝政务的依据。", "gaoben t203 heirs", "luoyang_relief famine will", [zhong, wu, pei]),
        ("遗诏、入葬与纪功碑", "高宗去世前留诏太子继位，次年入葬梁山乾陵。乾陵的述圣纪碑以武则天撰文、李显书丹而为人所知。一个是政务交接文件，一个是陵园中的身后纪念。对读两件材料，可看出政权如何交接以及皇室如何追述先帝。", "gaoben t203 stele", "will zhong_throne qianling", [wu, zhong]),
    ],
    wu: [
        ("皇太后临朝时仍是唐朝", "高宗遗诏允许军国大事难决时听取天后意见。李显继位后尊她为皇太后，684年她又废李显、立李旦并继续掌政。同年东都改神都，官名也有较大变化。国号改周和武氏正式即皇帝位则在690年。", "t203 wuben heirs", "will deposed rui_throne shendu", [zhong, rui, pei]),
    ],
    zhong: [
        ("李哲就是第一次即位的李显", "李显封英王时改名李哲。680年以此名受立，682年关中饥荒时留长安监国。高宗在去世前令他即位。《通鉴》把即位记在旧历弘道元年十二月甲子，公历已到684年初。698年他被召回、再立太子时恢复李显之名。", "heirs gaoben t203", "zhe famine zhong_throne deposed", [gao, wu, pei]),
    ],
    rui: [
        ("登基与亲政有各自证据", "李旦在李显被废次日受立，即位后居别殿。政务由武太后裁决，唐的国号在这一阶段延续。裴炎在扬州兵变发生后提出应还政皇帝，反映当时人已经把在位与亲理政务区分开看。", "heirs wuben t203 pei", "deposed rui_throne shendu pei_death", [zhong, wu, pei]),
    ],
    heuk: [
        ("从百济到青海与河源", "黑齿常之在百济降唐后改变任职地区。678年青海战后获河源军副使之职，后来加领边区经略。为了减轻远程运输压力，他设边地戍守据点并经营屯田。不同的古籍载粮产数不同，可以分读其治理思路与史官所述规模。", "heuk t202 lou", "qinghai postfields", [gao, lou]),
    ],
    xian: [
        ("东宫注书与废储案各有记录", "本纪记李贤在仪凤元年十二月进呈集注《后汉书》。四年后朝廷命薛元超、裴炎等查问东宫，李贤被正式废为庶人。高宗死后，他在巴州被迫自尽。不同阶段留下进书、处分和追封记载，可以据日期先形成生平主线。", "sons gaoben t202 t203", "history_note xian_deposed xian_death", [gao, wu, pei]),
    ],
}

articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v231_" not in part["id"]]
    for number, (title, body, keys, related, figures) in enumerate(parts, 1):
        links = [event[1:] if event.startswith("@") else ids[event] for event in related.split()]
        article["sections"].append(dict(id=f"{pid}_v231_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=links, sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "仪凤至光宅"
associations = [
    (gao, pei, "辅佐东宫并受遗命的宰相", "托付辅政遗命的皇帝", "裴炎曾参与审问李贤，后来辅佐新太子。", "t202 t203 pei"),
    (gao, lou, "奉命赴赤岭的使者", "在位时遣其出使吐蕃的皇帝", "青海兵败后收整散兵，并与论赞婆交涉。", "lou t202"),
    (gao, go, "由平壤旧王变为唐授辽东都督的人物", "颁授辽东州都督等职的唐帝", "高藏赴唐后获授官职，677年被遣赴辽东。", "t202 gaoben east"),
    (pei, xian, "奉命查问的原太子", "参与查问东宫的官员", "680年与薛元超等同按李贤案。", "pei sons t202"),
    (zhong, pei, "先奉遗命辅政、后来参与废立的宰相", "受托辅佐而后参与废黜的皇帝", "任官争议后，裴炎参与684年废中宗。", "heirs t203 pei"),
    (rui, pei, "参与拥立并建议归政的宰相", "受拥立且被建议亲政的皇帝", "裴炎后来请武太后归政李旦。", "heirs t203 pei"),
    (ji, jing, "袭爵英国公的孙辈", "获赐李姓并获封英国公的祖父", "唐史兼用徐敬业、李敬业。", "ji wuben t203"),
    (zhong, jing, "以恢复庐陵王为由起兵者", "被其用于号召的庐陵王", "史书未证实李显同意或参与起兵。", "t203 heirs"),
    (rui, jing, "在其第一次在位时举兵的地方反对者", "扬州起兵时在位的唐皇帝", "徐敬业起兵时李旦在位，武太后临朝。", "t203 wuben"),
    (heuk, lou, "参与恢复河源军供给的同僚", "经营河源屯田和烽戍的将领", "两人先后受命处理河源军、营田与粮运。", "heuk lou t202"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)

contexts = index("reignContexts", "person")
for pid, figures, event_keys, keys in [
    (gao, [pei, lou, go], [key for key, year, *_ in rows if year <= 683], "t202 t203 pei lou east gaoben"),
    (zhong, [pei, jing], ["zhong_throne", "deposed"], "heirs t203 pei"),
    (rui, [pei, jing], ["rui_throne", "xian_death", "qianling", "shendu", "yangzhou", "pei_death", "yangzhou_end"], "heirs t203 pei"),
]:
    context = contexts[pid]
    context["events"] = unique(context["events"] + [ids[key] for key in event_keys])
    context["people"] = unique(context["people"] + figures)
    context["sources"] = unique(context["sources"] + evidence(keys))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(row for row in profile["sections"] if row["id"] == "tang-wuzhou")
addition = "进入武周以前，需先辨高宗遗诏、两次继位与皇太后裁决政务的先后。李显于684年初第一次即位，二月被废，李旦次日受立。武太后临朝时，东都改称神都，裴炎因建议归政而被处死，徐敬业在扬州发兵。此时仍用唐国号，690年才建立武周。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section.get("sources", []) + evidence("t203 heirs pei"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 205
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
