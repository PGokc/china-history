#!/usr/bin/env python3
"""Connect Tang Gaozong's East Asian wars, their aftermath and domestic policy."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (202, 203)

gao, wu, su, ji = "t_gaozong", "t_wuzetian", "t_sudingfang", "t_lishiji"
gae, hong = "t_yeongaesomun", "t_lihong"
liu, kim, pung, heuk, nam = "t_liurengui", "t_kimbeopmin", "t_buyeopung", "t_heukchisangji", "t_yeonnamsaeng"
tower, coin, rubbing = "v229_obj_jeongnimsa", "v229_obj_qianfeng", "v229_obj_namsaeng_rubbing"
fall = "v43t_goguryeo_fall"

def index(key, field="id"):
    return {record[field]: record for record in data[key]}

def put(key, records, identifier, **fields):
    if identifier not in records:
        records[identifier] = {("person" if key == "articles" else "id"): identifier}
        data[key].append(records[identifier])
    records[identifier].update(fields)

def unique(values):
    return list(dict.fromkeys(values))

refs = dict(t200="v228_t200", upper="v43t_jts4", lower="v43t_jts5", su="v228_su",
            ji="v225_ji", money="v43t_jts48", kaiyuan="v219_coin", queen="v60_jts51", sons="v228_sons",
            xu="v228_xu", waner="v60_xts76")
sources = index("sources")
for key, title, url, note in [
    ("t201", "《资治通鉴》卷二百一·唐纪十七", "https://zh.wikisource.org/wiki/資治通鑑/卷201", "载龙朔二年下半年至总章元年，含罢造船、白江、百济战后、封禅、钱法和安东。"),
    ("east", "《旧唐书》卷一九九上·高丽、百济、新罗传", "https://zh.wikisource.org/wiki/舊唐書/卷199上", "同卷列三国传，载百济复国、熊津会盟、高句丽内争与平壤陷落。"),
    ("liu", "《旧唐书》卷八十四·刘仁轨传", "https://zh.wikisource.org/wiki/舊唐書/卷84", "记刘仁轨督运遇风、参与白江战事、留镇百济与入相。"),
    ("heuk", "《旧唐书》卷一〇九·黑齿常之传", "https://zh.wikisource.org/wiki/舊唐書/卷109", "可核对任存山起兵、归唐及后来在河源军经营营田。"),
    ("silla5", "《三国史记》卷五·新罗本纪 武烈王", "https://zh.wikisource.org/wiki/三國史記/卷05", "从新罗一方记金春秋任内、金庾信出征和泗沘失守。"),
    ("silla6", "《三国史记》卷六·新罗本纪 文武王", "https://zh.wikisource.org/wiki/三國史記/卷06", "可对读文武王即位、熊津就利山会盟及新罗军协助攻取平壤。"),
    ("baekje", "韩国国史编纂委员会｜《三国史记》百济本纪", "https://db.history.go.kr/id/sg_028r_0020_0400", "义慈王末年的原典与注释，可对照王都陷落、王族被送至唐及其后抵抗。"),
    ("nihon", "《日本书纪》卷二十七·天智天皇", "https://zh.wikisource.org/wiki/日本書紀/卷第廿七", "以白村江记八月水战，另记周留城降与百济人随舟赴倭。"),
    ("tower", "韩国国家遗产研究机构｜扶余定林寺遗址学术调查", "https://www.nrich.go.kr/seoul/page.do?menuIdx=1277", "考察塔身铭文及中门、金堂、回廊、莲池；高丽时期瓦片见定林寺之名。"),
    ("unesco", "联合国教科文组织｜百济历史遗址区", "https://whc.unesco.org/zh/list/1477", "列出百济后期都城相关的八个遗产点，定林寺属于泗沘一组。"),
    ("rubbing", "故宫博物院｜近拓唐泉元德墓志", "https://www.dpm.org.cn/collection/impres/228690.html", "馆藏拓本与题盖可见泉姓、元德字和唐官方爵位，图录注明原石刻于679年。"),
    ("chu_coin", "中国国家博物馆｜十国楚乾封泉宝", "https://www.chnmuseum.cn/zp/zpml/201812/t20181218_23413.shtml", "另列同名的十国楚钱，正文标明马殷在位时期铸行。"),
    ("coin", "中国国家博物馆｜乾封泉宝等五种唐钱", "https://www.chnmuseum.cn/zp/zpml/201812/t20181218_25624.shtml", "可对看正式年号钱与开元通宝的文字。馆藏说明记666年始铸、行用不足一年。"),
]:
    refs[key] = "v229_" + key
    put("sources", sources, refs[key], title=title, url=url, note=note)

def evidence(keys):
    return [refs[key] for key in keys.split()]

people = index("people")
for pid, name, call, summary, note, parent, keys in [
    (liu, "刘仁轨", "由海运官到熊津留镇、右相", "督运遇风获罪，后与刘仁愿守百济府城，参与白江水战及战后复业。", "刘仁轨与刘仁愿为两人。刘仁愿先留镇，刘仁轨随后渡海增援。", None, "liu east t200 t201"),
    (kim, "金法敏", "新罗文武王", "金春秋之子。即位前后参与对百济、高句丽作战，665年在熊津会盟。", "新罗是唐的盟友。两国后来围绕百济故地和半岛控制权发生战争。", None, "silla5 silla6 east t201"),
    (pung, "扶余丰", "百济王子，复国军拥立之王", "曾居倭国，百济王都失守后由福信、道琛一方迎立。白江败后逃往高句丽。", "《日本书纪》又作丰璋。熊津会盟的扶余隆是另一位百济王子。", None, "east baekje nihon t201"),
    (heuk, "黑齿常之", "百济出身，后为唐将", "百济王都陷落后曾降又起兵，聚众守任存山；归唐后奉命攻取迟受信仍守的任存城。", "他在百济任达率兼郡将，后来长期参与唐朝西北边防。", None, "heuk east t201"),
    (nam, "渊男生", "唐史又作泉男生", "渊盖苏文长子，接任莫离支后与弟弟冲突，派儿子向唐求援，后来随唐军行动。", "莫离支是高句丽权臣所任军政职称。当时高句丽王仍为高藏。", gae, "east lower t201"),
]:
    put("people", people, pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="唐高宗时期", temple="", reign="", sources=evidence(keys))

rows = [
    ("baekje_fall", 660, "显庆五年秋", "军事", "唐与新罗合攻百济，泗沘失守",
     "苏定方率唐军渡海，自熊津江口方向进兵；新罗军由金庾信等率领，在黄山原击败百济军。百济王都泗沘失守，义慈王及王族相继降唐。",
     "唐史着重记渡海、围城和受降，新罗本纪记黄山原及两军会师；可以按各自进军路线对读。",
     {gao: "命苏定方出兵", su: "统率渡海唐军", kim: "以新罗王子身份参战"}, "upper t200 east silla5 baekje", [tower]),
    ("revival", 661, "龙朔元年", "军事", "福信、道琛迎扶余丰，百济复国军围攻唐军",
     "百济故将福信和僧人道琛据周留城，迎先前在倭国的王子扶余丰。复国军围攻留守的刘仁愿，唐遣刘仁轨率部联合新罗兵驰援。",
     "660年王都失守以后，各地仍有成组织的抵抗。关于遣使、还国、受立的具体先后，可从唐史与《日本书纪》分别追看。",
     {gao: "遣刘仁轨驰援", liu: "率军与新罗兵解围", pung: "由倭归来获拥立"}, "t200 east liu silla6 nihon", []),
    ("siege", 661, "龙朔元年秋", "军事", "苏定方进围平壤",
     "唐派多军攻高句丽，苏定方在浿江一带交战后围平壤。朝中一度商议高宗亲征，武皇后上表劝止，皇帝未亲自赴战。",
     "此役延续到次年。高句丽仍能守住王都，和668年李勣攻入平壤的战役相隔七年。",
     {gao: "遣诸军分道出兵", su: "进至平壤城下", wu: "上表劝止高宗亲征", gae: "当时掌高句丽军政"}, "upper t200 east", []),
    ("withdraw", 662, "龙朔二年春", "军事", "唐军从平壤撤围",
     "唐将庞孝泰在蛇水战败身亡。苏定方久攻平壤未克，遇大雪而解围撤军。",
     "庞孝泰部战败与苏定方撤围记录在同一季，属于不同战场上的行动。围城结束后唐仍在百济故地驻军。",
     {su: "自平壤解围撤军", gao: "此次未能取平壤"}, "upper t200 east", []),
    ("shipyards", 663, "龙朔三年八月", "社会", "诏罢三十六州造船并遣使询察",
     "史书记海外连续用兵，州县承担征调，士兵又有战死、溺亡。高宗诏停三十六州承担的造船，遣窦德玄等分赴十道询问民间疾苦并考察地方官。",
     "停的是这批州县造船任务。同一阶段唐军仍在白江口等地行动。",
     {gao: "诏罢造船并派遣使者"}, "upper t201", []),
    ("baekgang", 663, "龙朔三年秋", "军事", "白江口水战与周留城陷落",
     "唐将刘仁轨等率舟师和粮船与陆军会合，击败援助百济复国军的倭国舟师。金法敏与唐将率陆军攻周留，扶余丰逃往高句丽。",
     "《日本书纪》称白村江，并把主要交战系于八月。《资治通鉴》在九月合记白江战胜与周留陷落。这里以秋季统记，保留史书对水战和城降的不同记月方式。",
     {gao: "在位期间遣援军赴熊津", liu: "统水军与粮船", pung: "复国军一方的王", kim: "率新罗军与唐军协同"}, "t201 east liu nihon silla6", []),
    ("imjon", 663, "龙朔三年白江战后", "军事", "任存城在白江战后仍抵抗",
     "白江败后，百济将领迟受信仍据任存城。黑齿常之和沙吒相如归唐后，刘仁轨给他们粮械，令其率旧部攻城。迟受信败走。",
     "任存城的攻守有先后。黑齿常之早前在这一带招集百济人抵抗唐军，后来又率兵攻取此地。",
     {heuk: "归唐后受命率旧部攻城", liu: "命黑齿常之等出兵"}, "heuk t201 silla6", []),
    ("recovery", 663, "龙朔三年战后", "社会", "百济战后修复村落、水利与道路",
     "刘仁轨奉命留镇，史书记其安排埋葬死者、登记户口、整治村落、修桥堤与池塘，又赈济贫困者，并设屯田供应驻军。",
     "史书从留镇官员角度写复业，也记录了村落凋敝。地方居民的实际处境仍须结合其他地区材料判断。",
     {gao: "命刘仁轨留镇", liu: "组织战后修复与屯田"}, "t201 liu", []),
    ("taizi", 663, "龙朔三年十月", "政治", "李弘每五日在光顺门听奏",
     "高宗诏太子李弘每五日在光顺门内听各司奏事，小事委太子裁决。",
     "这次诏命有固定听奏间隔和授权范围，可以与皇帝离京时临时命太子监国分别查读。",
     {gao: "下诏限定听奏与裁决范围", hong: "奉诏定期听奏并可决小事"}, "upper t201 sons", []),
    ("shangguan_case", 664, "麟德元年十二月", "政治", "上官仪下狱，李忠在流所被赐死",
     "上官仪及其子上官庭芝、宦官王伏胜因案被杀，原太子李忠在流所被赐死。《通鉴》把案件前情写作高宗曾命上官仪草拟废后诏书，最终未发。",
     "可分别核查史书记载的处置和宫廷密议。原案卷未见传存，谋反指控与当事人的实际行动不能据单一叙事完全复原。",
     {gao: "在位期间处置上官仪等", wu: "案件牵涉废后议论", "t_lizhong": "在流所被赐死", "t_xujingzong": "史载参与上奏指控", "t_shangguan_waner": "幼年因祖父、父亲获罪与母入掖庭"}, "upper t201 queen sons xu waner", []),
    ("oath", 665, "麟德二年八月", "政治", "金法敏与扶余隆在熊津会盟",
     "高宗命新罗王金法敏与唐所任的熊津都督扶余隆和好。刘仁愿在场，《三国史记》记盟地在熊津就利山，载有盟文。",
     "这里代表熊津一方的是扶余隆。此前由复国军拥立、在白江兵败的是扶余丰。会盟之后，唐与新罗仍因百济故地归属起争执。",
     {gao: "下令双方和好", kim: "代表新罗参加会盟", liu: "史籍记为盟文撰写者"}, "east t201 silla6", []),
    ("taishan", 666, "乾封元年正月", "文化", "高宗封禅泰山，武皇后行亚献",
     "高宗在泰山举行祭天与登封之礼，再到社首山祭地。皇帝初献，武皇后亚献，越国太妃燕氏终献。礼成后宣告改元乾封。",
     "亚献是这一礼节中继初献之后的第二次献祭。武皇后承担的是社首祭地的亚献，名位见高宗本纪。",
     {gao: "行封禅与祭地初献", wu: "在社首祭地行亚献"}, "lower t201", []),
    ("mint", 666, "乾封元年五月", "经济", "朝廷铸行乾封泉宝",
     "新钱以乾封年号入钱文，法定一枚抵旧钱十枚。起初与旧钱并行，朝廷原定行用满一年后停用旧钱。",
     "一当十说的是法定计值。开元通宝仍在市场并行的一段时间，才是理解此次改钱的起点。",
     {gao: "诏铸年号钱并定折算"}, "lower t201 money coin", [coin]),
    ("namsaeng", 666, "乾封元年夏秋", "政治", "渊男生与弟弟争权，遣子向唐求援",
     "渊盖苏文死后，其长子渊男生接任莫离支。渊男生与渊男建、渊男产相争，遣子渊献诚向唐求援；唐派契苾何力等接应，继而授渊男生辽东大都督等职。",
     "唐史把继任和求援放在乾封元年战事的叙述中。《日本书纪》另系渊盖苏文之死于664年，计年存在差异；此条以唐方接应诸命为时间依据。",
     {gao: "派兵接应并任官", nam: "遣子求援", gae: "男生之父，史籍对卒年记载不同"}, "lower east t201 nihon", []),
    ("withdraw_coin", 667, "乾封二年春", "经济", "乾封泉宝停用，原有钱制恢复",
     "《资治通鉴》记新钱行用后谷帛涨价、商贾不行，朝廷下令停用。旧钱开元通宝继续成为唐代长期通用的货币。",
     "从开铸到撤回不到一年。馆藏钱币可说明币样与钱文，史书还记录了流通中的价格变化。",
     {gao: "下诏撤回新钱政策"}, "t201 lower money coin", [coin]),
    ("pyongyang", 668, "总章元年九月", "军事", "平壤失守，高句丽王高藏被俘",
     "李勣所率唐军与新罗军协同推进，围攻平壤。城内有人与唐军联络，城破后高句丽王高藏及掌权的渊男建等被俘。",
     "平壤失守结束了高句丽王廷。安东都护府是战后的行政安排，此后仍有高句丽遗民的抵抗与唐罗争夺。",
     {gao: "在位时发兵攻高句丽", ji: "领唐军围攻平壤", kim: "新罗出兵协同", nam: "归附唐军并助其进兵"}, "lower ji east t201 silla6", []),
    ("andong", 668, "总章元年平壤战后", "政治", "唐在平壤置安东都护府",
     "战后唐设安东都护府，治平壤，以薛仁贵检校安东都护。部分当地首领被授都督、刺史、县令等职，与唐派人员共同理事。",
     "《资治通鉴》在十二月条归叙置府与任命，本纪于九月平壤条连述置府。设置官署、任用地方人员与维持实际统治分属不同层次。",
     {gao: "战后置都护府并命官", ji: "前期攻取平壤的主将", nam: "战后获授右卫大将军"}, "lower east t201", [rubbing]),
]
events = index("events")
ids = {key: fall if key == "pyongyang" else f"v229_{key}" for key, *_ in rows}
for key, year, date, category, title, body, impact, roles, keys, related_objects in rows:
    put("events", events, ids[key], sortYear=year, year=f"{date}（{year}）", title=title,
        category=category, kind="历史事件", body=body, impact=impact, people=list(roles),
        peopleRoles=roles, sources=evidence(keys), objects=related_objects)

# Date the event to the documented work on edicts.
put("events", events, "v60t_p02", sortYear=696, year="武周通天年间至唐景龙四年（约696—710）",
    body="上官婉儿幼年因祖父上官仪案随母入掖庭。《新唐书》记她在通天年间已掌诏命，《旧唐书》又载圣历以来参与裁决百官奏章。中宗复位后，她继续起草制命，后封昭容，也曾参与宫廷诗文的组织与评第。")
events["v60t_p02"]["sources"] = unique(events["v60t_p02"]["sources"] + evidence("queen"))

objects = index("objects")
put("objects", objects, tower, title="扶余定林寺址五层石塔", subtitle="百济石塔与660年的唐军铭文",
    symbol="building.columns", people=[su], dynasties=["tang"],
    body="百济都城里的佛寺\n\n定林寺遗址位于今韩国扶余，即百济后期的都城泗沘。石塔坐落在寺院中轴线上，调查还辨认出中门、金堂、回廊与莲池。各部分的位置显示石塔在寺院布局中的作用。遗址现为百济历史遗址区的组成部分。\n\n塔身上的胜方记载\n\n石塔第一层塔身刻有660年的《大唐平百济国碑铭》，记唐军攻取百济的功绩。铭文属于王都失守后的刻写，塔本身承载着百济佛寺的建筑史。用两种证据可以分别阅读佛教营造和军事纪功。\n\n寺名从何得知\n\n讲堂附近发现高丽时期的带铭瓦片，纪年对应1028年，其上有定林寺之名。这给寺名提供了明确的出土证据。瓦片的年代与石塔建造、唐军刻字各异。",
    note="遗址、660年刻铭和高丽时期铭瓦，分别回答寺院原貌、战争纪功与寺名的来源。",
    sources=evidence("tower unesco east"))
put("objects", objects, coin, title="唐乾封泉宝", subtitle="高宗在666年铸行的年号钱",
    symbol="circle.grid.cross", people=[gao], dynasties=["tang"],
    body="先看钱文\n\n中国国家博物馆将乾封泉宝与乾元重宝、大历元宝等唐钱同列。辨读钱面的乾、封、泉、宝四字，可以确认钱名。乾封取自唐高宗年号，开元通宝的开元早已见于武德年间始铸的钱文。\n\n一枚当十枚\n\n666年朝廷规定新钱当旧钱十枚，旧钱先继续使用，原计划一年后停旧钱。十枚是法定折算，钱面仍是钱名。史书次年记市场谷帛贵、交易困难，朝廷随即停用乾封泉宝。\n\n同名钱要辨年代\n\n五代十国的楚也曾铸乾封泉宝。辨认单枚钱币时可参考馆藏的断代说明、钱文书体和形制，并看是否有出土信息。",
    note="这里收录的是唐高宗朝钱币。新钱流通不足一年。",
    sources=evidence("coin money t201 kaiyuan chu_coin"))

put("objects", objects, rubbing, title="唐泉元德墓志拓本", subtitle="故宫所藏拓本记泉男生的唐朝履历",
    symbol="doc.text", people=[nam, gae], dynasties=["tang"],
    body="拓本与志石\n\n故宫博物院收藏的是墓志的拓本。馆藏说明记原石刻于679年，1922年在洛阳出土。题盖以篆书署大唐故特进泉君墓志，志文用正书，由王德真撰文、欧阳通书写。\n\n同一个人有几种写法\n\n墓主名男生，字元德。泉男生和渊男生指同一个人。题盖用泉姓和唐朝的官阶，适合与正史中他赴唐之后所受的职衔对读。\n\n墓志说的是怎样的一生\n\n墓志以送葬与纪念为目的，往往强调门第、职官和功劳。用它核对姓名、官衔和年代，还可以与新罗本纪及唐史叙述对照，观察不同文献如何选择同一场战争中的经历。",
    note="679年是志石的年代。馆藏拓本以墨纸保存原石的文字与书法。",
    sources=evidence("rubbing east t201"))

chapters = {
    liu: [
        ("一场失船案为何改变仕途", "刘仁轨由给事中出为青州刺史。为征百济督运时，船队遭风，史书记有船只覆没和役夫溺死。调查之后，高宗令他除名，以无官身份随军。李义府催运、御史讯问等经过见于《通鉴》，海运事故也留下了征发人员的伤亡记录。", "t200 t201 liu", "baekje_fall shipyards", [gao]),
        ("谁先留镇，谁随后来援", "苏定方攻取百济王都后，先留刘仁愿在府城。担任熊津都督的王文度渡海而死，复国军围攻府城。刘仁轨带原调兵员，沿途联合新罗兵救援。两位刘姓将领先后进入同一个战场，并各有职责。", "t200 liu east", "revival", [su, pung]),
        ("舟师、粮船与陆军", "白江作战之前，援军孙仁师已经渡海。刘仁轨与杜爽、扶余隆所部以舟师和粮船向周留移动，新罗王法敏等另从陆路推进。《日本书纪》记双方在白村江交战的两天，唐系史料把白江与随后攻城连记。", "t201 liu nihon", "baekgang", [kim, pung]),
        ("留在战后百济的人", "白江口交战之后，刘仁轨让先前抗唐的黑齿常之和沙吒相如率旧部攻任存城。此后他在百济镇守。《通鉴》记修堤、修桥、登记户口、赈济和屯田。修复村落与供应驻军同时发生，史书把两类事务写在一次治理中。", "t201 liu heuk", "imjon recovery", [heuk]),
        ("从会盟文到右相", "665年，高宗促成扶余隆与金法敏熊津会盟，《三国史记》把盟文归于刘仁轨。刘仁轨还率来自新罗、百济故地、耽罗和倭国的使节渡海，赴泰山参加礼仪。666年他获授右相，海东经历由此与唐廷政务相接。", "silla6 east t201 liu", "oath taishan", [kim, gao]),
        ('县尉所见的秋收劳力', '刘仁轨早年任陈仓尉、栎阳丞，贞观十四年还就太宗计划赴同州校猎上表。疏中算的是秋收尚未结束、修桥治道又需征发人手，建议把行程延后。由此可追问，一个仪式或出行怎样占用农户劳力。这与他后来负责军粮和战后屯田的经历可以相互参看。', 'liu', 'shipyards recovery', [gao]),
        ('使节与接兵都是渡海', '刘仁轨在两次海东战争之间承担多种差遣。《三国史记》记668年他以右相兼安抚、行军副帅等职赴党项津，新罗派金仁问迎接，以商定派兵。会盟、接运粮船和约束军期各有文书，也各有需要协商的对象。', 'silla6 t201 liu', 'oath pyongyang', [kim, ji]),
    ],
    kim: [
        ("父亲金春秋在位时", "金法敏是新罗武烈王金春秋之子。百济与新罗长期相争；高宗致百济王的书信已经载有法敏请求归还城地的话，可见他在父亲在位时参与对唐交涉。奏书里的边境局势反映新罗一方的主张。", "silla5 east", "baekje_fall", [gao]),
        ("新罗陆军选自己的进军路线", "660年新罗将金庾信等自陆路出兵，与百济阶伯之军战于黄山原。苏定方率军由海路进逼泗沘。新罗史记法敏在接应唐军和战后受降时有所行动，能补足唐史偏重渡海主将的叙述。", "silla5 east baekje", "baekje_fall", [su]),
        ("继位后面对百济复国军", "金法敏在661年继位，后称文武王。百济还有据周留城的复国军，唐兵留在府城，营中粮运常受阻。663年援军会集，法敏率陆军向周留进发。白江交战、周留城降及任存城仍守，反映抵抗在各城结束的时刻不同。", "silla6 east t201", "revival baekgang imjon", [pung, liu]),
        ("熊津会盟的双方", "665年，法敏与唐任熊津都督扶余隆会盟。《三国史记》具体写到就利山、歃血、盟文入庙。盟约要求双方和好，内容能说明当时的安排；此后唐、新罗在百济故地仍发生冲突。", "silla6 east t201", "oath", [liu, gao]),
        ("新罗为何也记平壤之战", "668年新罗遣军助唐攻高句丽，《三国史记》记金仁问等军将出师，也记文武王告祭先庙。唐史接着写安东都护府的任职，新罗史则接着叙写城地和遗民的争议。两条记事重点有别，可用来追问同一盟约怎样解体。", "silla6 lower t201", "pyongyang andong", [nam, ji]),
        ('即位纪年怎样与唐史对读', '《三国史记》从金春秋之后另立文武王条，唐系编年则按高宗龙朔纪年载新罗父子相继。叙述政事的书写起点不同。用新罗本纪观察任将与粮运，用唐史观察诏书与受封，可以分别认识新罗内部命令和对外交涉。', 'silla5 silla6 t200', 'baekje_fall revival', [gao]),
        ('战后赏给什么人', '文武王本纪在平壤战后逐一列军将和士卒的赏格。记录中有授位、赐租、赐谷，也记一名军官虽有战绩，却因未经军令而未录功。书中提供的不只是一场胜利，还留下新罗如何编列军功、评定责任的细节。', 'silla6', 'pyongyang', [ji]),
    ],
    pung: [
        ("从倭国归来的王子", "百济王都失守以前，扶余丰在倭国。《日本书纪》也称他为丰璋。百济故将福信、僧人道琛招集部众，遣使迎他回国。把迎请、渡海和受立分开，可看出复国运动依赖本地城邑和海外援助。", "east baekje nihon t200", "baekje_fall revival", [su, heuk]),
        ("复国军内部的权力变化", "最初福信和道琛各自统众。唐史记福信杀道琛、收其兵，扶余丰随后又杀福信。不同史书对个别行动的记月和起因叙述有差异。可以确认的是，白江一战前，拥立扶余丰的联盟已经经历两次内部分裂。", "east t200 nihon t201", "revival baekgang", [liu, kim]),
        ("在白村江等待海外援军", "《日本书纪》叙述丰璋前往白村一带接应倭国援兵。主要水战发生在唐与倭的舟师之间，唐、新罗陆军同时向周留进逼。战败后扶余丰逃离，周留城另行投降。日本史书还记部分百济人随船赴倭。", "nihon east t201", "baekgang imjon", [liu, kim]),
        ("两位百济王子，各有去向", "扶余丰在白江失利后逃往高句丽，唐系编年又在668年战后记其被流岭南。扶余隆则曾随义慈王降唐，后来受唐任为熊津都督，代表熊津参加就利山会盟。两人的姓名只差一字，政治履历和留下的记录各有来路。熊津盟约所称的百济余众是在扶余隆职权下安抚的人群，并不能统称为白江交战时扶余丰直接指挥的部队。", "east t201 silla6", "baekgang oath andong", [gao, kim]),
        ('一份援兵请求面对两个政权', '唐史记复国军分别向高句丽与倭国求援。《日本书纪》提供的细节主要是倭国调兵、运送和船师抵达。把两种记载合看，可以确认海路援助的重要性；两份请求也需要分别观察，不能从倭军到场推定高句丽同样投入了兵力。', 'east nihon t201', 'revival baekgang', [kim]),
        ('城降之后谁离开百济故地', '《日本书纪》把军队退走、周留城投降和部分居民搭船赴倭连续记下，还记一些人的官名与集合地点。它保留了唐朝纪功铭文很少说到的一面。定林寺刻铭属于胜方留下的现场文字，这部史书保存的离乡叙述又来自另一方。', 'nihon tower baekje', 'baekje_fall baekgang', [su, heuk]),
    ],
    heuk: [
        ("从百济的达率、郡将读起", "黑齿常之出生于百济，在当地担任达率兼郡将。达率是百济官等，唐史编者以熟悉的官职作比，对具体职权仍须按百济制度理解。他后来的唐朝军阶来自不同政权。", "heuk east", "baekje_fall", [su]),
        ("同一人先降又起兵", "苏定方攻下百济王都后，黑齿常之一度降唐。《通鉴》记唐军劫掠，他因而逃归，聚众守任存山。那里后来还有福信等不同力量活动。史书所记聚众数字可以反映叙述的规模感，实际人数无法据记录精确复原。", "heuk t201", "baekje_fall revival", [su, pung]),
        ("归唐后再次来到任存城", "白江与周留的失利以后，黑齿常之与沙吒相如归唐。刘仁轨给他们粮械，让其率旧部攻还由迟受信控制的任存城。黑齿常之早先聚众抵抗、后率旧部为唐作战，两次行动在同一带，各有战场形势。", "heuk t201", "baekgang imjon", [pung, liu]),
        ("转到河源军以后", "黑齿常之后来在唐西北军中任职。《旧唐书》记他在河源军设烽戍、经营营田，用当地种粮配合驻防。他早年在半岛所处的粮运环境不同，留下的材料也分别反映百济战后安置和唐西北常年防务。", "heuk t201", "recovery", [gao, liu]),
        ('任存城为什么不能并入白江', '《三国史记》写周留等城降后，迟受信仍守任存城，新罗部队曾攻而未克。《通鉴》记录黑齿常之和沙吒相如后来受唐命出兵。两书记述的部队和行动不同，可以并读出白江以后的数次攻守。', 'silla6 heuk t201', 'baekgang imjon', [liu, kim]),
        ('从唐将本传回看百济记录', '传记称许黑齿常之治军得人心，也记他在武后临朝期间被周兴等以谋反罪名拘捕，随后死于狱中。传末的评价与案中指控都经过后世史官叙述。回读他在百济的任职、降附和归唐过程，姓名一贯而政治身份几次变化。后来担任唐军将领的经历也不能用来推定他在660年就一直效忠于唐。任存山的聚众与受刘仁轨命攻任存城，是传记中需要前后区分的两个节点。', 'heuk t201', 'baekje_fall imjon', [su, liu]),
    ],
    nam: [
        ("父亲的职位与高藏的王位", "渊男生是渊盖苏文长子，父死后承其莫离支之职。高句丽王仍为高藏。唐史按渊氏掌政的过程记叙，《日本书纪》对渊盖苏文卒年另有记载。接任、兄弟冲突与唐派军接应可以分别核查。", "east lower t201 nihon", "namsaeng", [gae]),
        ("巡城之后无法回到平壤", "唐史说男生巡历诸城，令弟弟留掌事务，随后相互猜疑，平壤以王命召男生时他没有返回。渊男建夺取莫离支地位。史书对密谋的叙述很细，能核实的结果是兄弟各据部众，男生遣自己的儿子献诚向唐求援。", "east t201", "namsaeng", [gao, gae]),
        ("从接应到随军", "唐遣契苾何力等接应，授男生辽东大都督、平壤道安抚大使等职。到667年，史书又记薛仁贵等所领军与男生所部会合。授唐官与率原来的人马归附相伴，解释了他此时何以能参与接下来的战役。", "east lower t201", "namsaeng pyongyang", [gao, ji]),
        ("668年后，兄弟各有结局", "平壤陷落后，唐廷授渊男生右卫大将军。《通鉴》记渊男建流黔州、渊男产获任司宰少卿。安东都护府是另一项战后安排，首任由薛仁贵检校，渊男生此前所受的辽东大都督任命与该府长官有别。", "t201 east lower", "pyongyang andong", [gao, ji]),
        ('字元德，志盖题泉君', '阅读故宫收藏的墓志拓本，能看清正书正文与篆书志盖的区别。元德是字，男生是名，志盖称泉君。墓志刻成于679年，题衔从唐朝授官的角度介绍他；《旧唐书》高句丽传保留了他此前与兄弟争权的过程。两件材料都牵涉入唐，却回答不同的问题。', 'rubbing east', 'namsaeng andong', [gae]),
        ('新罗还记了另一支归附者', '同一时期，《三国史记》另记高句丽贵臣渊净土带城邑和人口投奔新罗，新罗为从官提供衣粮与住所，并派士卒守城。本纪也特意交代了这些城的城防与归附人数。渊男生投向唐，渊净土一支投向新罗。读者从这两件事可以观察平壤尚未失守时，周边部众已如何选择安身与自保。', 'silla6 east t201', 'namsaeng pyongyang', [kim, ji]),
    ],
    gao: [
        ("海上远征如何落到各州", "660年唐军渡海攻百济，随后又围平壤。662年朝廷以河北居民劳于征役为由暂停封禅，663年另下令停三十六州造船并遣使询民疾苦。读征役的诏书以及百济战后的桥梁、水利、屯田记载，可见远征怎样牵动各地人力和粮食。", "t201 t200 liu", "baekje_fall siege shipyards recovery", [su, liu]),
        ("社首祭地与乾封钱法", "665年熊津会盟后，刘仁轨率多方使节赴泰山。次年武皇后在社首祭地行亚献。五月开铸的乾封泉宝取改元后的年号入钱文，以一当十。行用不久因谷帛价格和交易发生问题而停，两事之间可由改元连接，礼仪和钱价则各有史料。", "lower t201 money coin silla6", "oath taishan mint withdraw_coin", [wu, liu, kim]),
        ("七年间两次到平壤城下", "苏定方661年围平壤，次年撤围。渊盖苏文死后，继任的渊男生与弟弟争权并求援，唐廷增派将领。668年李勣所部与新罗协同攻取平壤，战后另设安东都护府。若从百济陷落读起，可以看到朝鲜半岛政权和唐军的合作对象怎样变化。", "t200 east lower t201 silla6", "siege withdraw namsaeng pyongyang andong", [su, ji, nam, kim]),
    ],
    su: [
        ("渡海之后，平壤仍未攻克", "660年苏定方率军渡海至熊津江口，继而攻百济王都。定林寺石塔上有王都陷落后刻成的纪功文字。661年他又率军围平壤，次年久攻未果而撤围。文物与史书对读，可把百济取胜和高句丽撤围放在各自年份。", "su tower t200 east", "baekje_fall siege withdraw", [gao, kim, gae]),
    ],
    ji: [
        ("从667年新城到668年平壤", "李勣晚年再统辽东道军，陆军先取新城，水路郭待封部却曾因馈运船破陷于缺粮。668年与新罗协同攻下平壤。前后两次高句丽战事都要面对远距离运输；高宗朝战事还遇上渊氏兄弟的争斗与渊男生归附。", "ji t201 lower silla6", "namsaeng pyongyang andong", [gao, nam, kim]),
    ],
    gae: [
        ("渊盖苏文之后，兄弟分掌", "《旧唐书》把渊盖苏文之死、渊男生继任与向唐求援都记入乾封元年，《日本书纪》把他的死亡记在664年。唐于666年派军接应渊男生的任命有可查纪年。渊氏内部争权经过复杂，王高藏仍在位，直到668年平壤失守才被俘。", "east nihon lower t201", "namsaeng pyongyang", [nam, gao]),
    ],
    hong: [
        ("光顺门内定期听奏", "663年高宗令李弘每五日听各司奏事，小事委由他决定。这里有明确的场所、间隔和授权。659年和高宗离京相连的监国又是另一道诏命，两件事显示东宫实际参与政务的方式与范围。", "upper t201 sons", "taizi", [gao]),
    ],
}

articles = index("articles", "person")
for pid, chapters_for_person in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [section for section in article["sections"] if "_v229_" not in section["id"]]
    for number, (title, body, keys, related, figures) in enumerate(chapters_for_person, 1):
        article["sections"].append(dict(id=f"{pid}_v229_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=[ids[key] for key in related.split()], sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [source for section in article["sections"] for source in section["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "显庆末至总章初"
associations = [
    (gao, liu, "熊津留镇官及右相", "续命留镇并任右相的唐帝", "刘仁轨从海运案后随军，到镇守百济和入相。", "liu t201"),
    (gao, kim, "先协同出兵、后来发生争地的新罗王", "在位期间协同作战的唐帝", "665年高宗命文武王与扶余隆会盟。", "silla6 east t201"),
    (gao, pung, "唐军在白江战局中的百济一方对手", "遣驻军与援军的唐帝", "白江战后扶余丰奔高句丽，668年后被流岭南。", "east t201 nihon"),
    (gao, heuk, "由百济归附、后来受任的将领", "其任河源军职时的唐帝", "先在百济以旧部作战，后来转到西北边防。", "heuk t201"),
    (gao, nam, "高句丽内争中向唐求援的前莫离支", "遣军接应并授官的唐帝", "666年高宗遣契苾何力等接应渊男生。", "lower east t201"),
    (kim, pung, "百济复国军拥立之王", "进攻周留的陆军统帅之一", "双方在663年周留城及白江战局中对立。", "silla6 east nihon"),
    (liu, heuk, "归附后受命攻任存城的百济将领", "为攻任存城提供粮械的唐将", "黑齿常之归附后受刘仁轨之命再赴任存城。", "t201 heuk"),
    (ji, nam, "带本部来会合的高句丽前莫离支", "后次远征唐军主帅", "唐军进至高句丽境内后，渊男生所部与唐军会合。", "t201 east"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)
data["familyLinks"] = [row for row in data["familyLinks"]
                       if (row["from"], row["to"], row["kind"]) != (nam, gae, "father")]
data["familyLinks"].append({"from": nam, "to": gae, "kind": "father",
                            "note": "《旧唐书》记渊男生为渊盖苏文长子。", "sources": evidence("east t201")})

context = next(row for row in data["reignContexts"] if row["person"] == gao)
context["events"] = unique(context["events"] + list(ids.values()))
context["people"] = unique(context["people"] + [liu, kim, pung, heuk, nam])
context["sources"] = unique(context["sources"] + evidence("t201 east liu heuk silla6 nihon coin"))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(row for row in profile["sections"] if row["id"] == "tang-world")
addition = "七世纪中叶，海路既供使节往来，也承载士卒与粮食。唐和新罗先后在百济、高句丽共同作战，百济复国军则向倭国寻求支援。泗沘遗址上的百济石塔与660年唐军刻铭把寺院营造和战争叙事留在同一件遗存上。白江口之后还有村落重建、熊津会盟与安东设官，盟友之间随后也为城地发生战争。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + evidence("east silla6 nihon tower unesco"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 203
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
