#!/usr/bin/env python3
"""Develop the routes, civilian costs and institutions of the summer 756 crisis."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (221, 222)
tables = {
    key: {row["person" if key in ("reignContexts", "articles") else "id"]: row for row in data[key]}
    for key in ("sources", "events", "people", "objects", "articles", "reignContexts", "dynastyProfiles")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        row = {"person" if table == "articles" else "id": identifier}
        tables[table][identifier] = row
        data[table].append(row)
    tables[table][identifier].update(fields)


def extend(row, key, values):
    row[key] = list(dict.fromkeys(row.get(key, []) + values))


refs = dict(x="v43t_jts9", s="v43t_jts10", g="v245_gao", li="v247_li",
            yang="v60_jts106", consort="v60_jts51", gao="v60_jts184", guo="v43t_jts120", yan="v60_jts128")
for key, title, url, note in [
    ("t", "《资治通鉴》卷二百一十八", "https://zh.wikisource.org/wiki/資治通鑑/卷218",
     "详载嘉山、灵宝、马嵬、成都与灵武两路，以及秋间传递诏书和筹集财赋。"),
    ("du", "《旧唐书》卷一百〇八·杜鸿渐传", "https://zh.wikisource.org/wiki/舊唐書/卷108",
     "载杜鸿渐自朔方迎太子、具陈仓储和军械、拟定灵武即位仪注及其后任职。"),
    ("pei", "《旧唐书》卷一百一十三·裴冕传", "https://zh.wikisource.org/wiki/舊唐書/卷113",
     "载裴冕从河陇任事到平凉劝进、灵武拜相及战时筹饷。"),
    ("sons", "《旧唐书》卷一百一十六·肃宗诸子", "https://zh.wikisource.org/wiki/舊唐書/卷116",
     "载李倓身世、扈从北上、元帅议举及后来追尊。"),
    ("shu", "台北故宫博物院｜《明皇幸蜀图》", "https://digitalarchive.npm.gov.tw/Collection/Detail/28?dep=P",
     "可看绢本画幅、青绿山水、收藏题识和关于成画时代的不同判断。"),
    ("road", "汉中市地方志办公室｜蜀道与唐代皇帝的出奔",
     "https://hzdqw.hanzhong.gov.cn/hzdfz/zjsy/202407/ad9b03f79daa470dbba4f636bda6906c.shtml",
     "从地理与地方文献说明散关、凤州、褒城至兴元的道路联系。"),
]:
    refs[key] = "v248_" + key
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


xuan, su, dai = "t_xuanzong", "t_suzong", "t_daizong"
an, yang, gui, gao = "t_anlushan", "t_yangguozhong", "t_yang_guifei", "t_gaolishi"
geshu, guo, li = "t_geshuhan", "t_guoziyi", "t_liguangbi"
zhen, mi = "t_yanzhenqing", "t_libi"
du, pei, tan = "t_duhongjian", "t_peimian", "t_litan"
painting = "v248_obj_shu"

for pid, name, call, summary, note, parent, keys in [
    (du, "杜鸿渐", "以朔方军府迎太子至灵武",
     "李亨北上时，杜鸿渐与朔方诸吏统计士马、仓储和兵械，迎他从平凉至灵武，参与议定即位礼。",
     "迎接、调集军资、拟仪和掌文书是他在灵武的几项不同职责。", None, "du t s"),
    (pei, "裴冕", "自平凉劝李亨赴灵武的宰相",
     "天宝末曾在河西任职，756年遇太子于平凉，劝其北赴朔方。参与灵武劝进，肃宗即位后拜相，参与筹集军费。",
     "战时官爵、度牒等筹饷见其列传，具体措施宜联系时间和财政处境阅读。", None, "pei t s"),
    (tan, "李倓", "建宁郡王，肃宗第三子",
     "马嵬事变后参与劝太子李亨留关中另谋收复两京，护送父亲北赴灵武。曾典亲军，后被肃宗赐死。",
     "代宗后来追尊他为承天皇帝。追尊是身后名号，生前未即帝位。", su, "sons t"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="唐玄宗至肃宗", temple="", reign="", sources=evidence(keys))

data["familyLinks"] = [row for row in data["familyLinks"]
                       if (row["from"], row["to"], row["kind"]) != (tan, su, "father")]
data["familyLinks"].append({"from":tan, "to":su, "kind":"father",
                            "note":"《旧唐书》列李倓为肃宗第三子。", "sources":evidence("sons")})

rows = [
    ("jiashan", "天宝十五载五月（756）", "军事", "郭子仪、李光弼在嘉山击败史思明",
     "郭子仪、李光弼在河北与史思明相持，后在嘉山一战取胜，史思明退走博陵。河北多郡转向唐廷，通往渔阳的道路再度受阻。",
     "河北一线获胜时，潼关仍由唐军据守。随后两线局势因潼关失守而改变。",
     {guo:"合军作战",li:"追围博陵",xuan:"在位时河北战线推进"}, "t li guo", []),
    ("ba", "天宝十五载六月（756）", "政治", "灞上另募兵，潼关与长安相互猜忌",
     "杨国忠上奏整训监牧人丁，又募兵屯灞上，由亲信杜乾运领兵。哥舒翰奏请灞上军归潼关节制，继而召杜乾运到关中斩杀。",
     "《通鉴》把此事与朝廷猜忌和出兵争论相连。对外防备和各自防范，在同一支新军的部署上交织。",
     {yang:"安排灞上募兵",geshu:"请求统领该军",xuan:"准许另练兵力"}, "t g yang", []),
    ("order", "天宝十五载六月（756）", "军事", "玄宗连遣使者催哥舒翰出关",
     "朝廷得到驻陕燕军兵力薄弱的消息。哥舒翰主张继续据守，郭子仪、李光弼也奏请守关并从河北攻范阳。玄宗听取杨国忠意见，连遣使者催军进发。",
     "唐军原可据关防守，出关以后要在河山夹道中作战。两种方略所依靠的兵力和地形不同。",
     {xuan:"发令催军出关",geshu:"奏请据险以待",yang:"力主把握机会出战",guo:"建议守关",li:"与郭子仪同奏"}, "t x g", []),
    ("lingbao", "天宝十五载六月（756）", "军事", "灵宝西原唐军溃败，潼关随即失守",
     "哥舒翰所部在灵宝西原和崔乾祐军交战。道路夹在山河之间，伏兵发动后唐军前后失序，逃入河中或坠入壕堑者甚多。燕军随后夺取潼关，哥舒翰被部将拘执，押往洛阳。",
     "灵宝败战、燕军夺关和主将被俘先后发生。各书的兵数和死伤不可视为统一的军籍统计。",
     {geshu:"领军出关，败后被俘",an:"其部将崔乾祐夺关",xuan:"得知潼关前线失守"}, "t x g", []),
    ("leave", "天宝十五载六月（756）", "政治", "玄宗清晨离开长安，百官多未获知",
     "潼关失守后，玄宗带皇亲和部分禁军自延秋门出城。事前离京的准备知者有限。宫城内外有人趁乱取库物，京兆官吏随后试图恢复秩序。",
     "离京与燕军进入长安之间还有一段时间。唐廷班底分散，部分官员另觅去处。",
     {xuan:"率部分近臣与禁军离京",gao:"随行",gui:"随驾西行"}, "t x", [painting]),
    ("bridge", "天宝十五载六月（756）", "社会", "咸阳断炊，乡民向西行队伍供食",
     "玄宗车驾过便桥时，杨国忠令人焚桥，玄宗命高力士扑灭，以存百姓逃路。至咸阳时地方接应官吏已逃，随行者一度缺食，有人送来杂有麦豆的饭。",
     "便桥关系逃难通行，县令和驿站失去接应能力，则直接影响一行人当日的食物。留下的记载多从君臣行程观察居民。",
     {xuan:"下令保留桥路并酬偿献食者",gao:"受命灭火",yang:"先令人焚桥，后于咸阳市中取食"}, "t x", []),
    ("@v60t_m04", "天宝十五载六月（756）", "军事", "马嵬兵变中的军令崩解",
     "禁军至马嵬驿后杀杨国忠等，围住驿站，不肯奉命整队。陈玄礼经高力士转达将士要求。玄宗最后命高力士带杨贵妃到佛堂，杨贵妃被缢杀。",
     "史书将军中困顿、对宰相的不满和对报复的恐惧写入事件。对现场密议和具体责任，各种史料所见不一。",
     {xuan:"在兵变中下令处置",yang:"被禁军杀死",gui:"在驿中被缢杀",gao:"传话并奉命执行"}, "t x consort yang gao", []),
    ("@v43t_mawei_lingwu", "天宝十五载六月至七月（756）", "政治", "马嵬之后，玄宗入蜀，李亨转赴朔方",
     "马嵬事变后，玄宗仍向西，太子李亨在父老挽留和二子等劝说下，与玄宗分途。玄宗分兵马给太子。李亨经新平、安定等地至平凉，继而赴灵武。",
     "分途、李亨在灵武即位、成都发出传位册宝，是三步先后发生的事。",
     {xuan:"分拨部分随行兵马，随后入蜀",su:"改向西北",tan:"劝李亨留下另谋兴复",dai:"以广平王身份参与劝留"}, "t s sons road", [painting]),
    ("pingliang", "天宝十五载六月（756）", "经济", "李亨在平凉检阅监牧马、补充人员",
     "李亨北行途中随从和器械大减。彭原太守李遵迎送衣粮，李亨在彭原、平凉招兵，并在平凉查看监牧所养马匹。",
     "驿路食粮、补募人手和有组织的牧场，帮助北行队伍在途中恢复。阅马和实际编入军队的人马数须分别理解。",
     {su:"以太子身份阅监牧、募兵",tan:"随太子北行护卫"}, "t s sons", []),
    ("stocks", "天宝十五载六月至七月（756）", "经济", "朔方造册报送军资，请迎李亨至灵武",
     "杜鸿渐与魏少游等朔方官员认为灵武便于聚兵，命李涵赴平凉，递交士马、兵械和仓库谷帛的数目。裴冕也在平凉劝李亨赴朔方。",
     "朔方官员同时提出具体驻地和可以调集的资源。史书转述了呈报的项目，原册未见于这几条传世记载。",
     {du:"组织清点并派人呈报",pei:"在平凉劝太子赴朔方",su:"接受建议赴灵武"}, "t du pei", []),
    ("west", "天宝十五载六月—至德元载七月（756）", "社会", "玄宗经散关入蜀，成都来帛接济随行将士",
     "玄宗经扶风、陈仓、散关等地继续西南行。在扶风，史书记成都送到一批绢帛，玄宗拿来稳定随行将士。队伍入蜀后最终到成都。",
     "编年史保存了多处驻地，地方史料可帮助辨认道路走向。后世画作提供的是对这段行旅的想象和再现。",
     {xuan:"经散关向成都行进",gao:"随西行队伍入蜀"}, "t x road", [painting]),
    ("capital", "天宝十五载六月至七月（756）", "社会", "燕军进入长安，搜捕官吏与宫中人员",
     "玄宗离京后，安禄山令孙孝哲带兵入长安，另置留守与京兆官。官吏、宦者及宫女遭搜捕，一些人被押往洛阳，随驾官员的留京家属亦遭牵连。",
     "都城易手改变了官民处境。有人逃亡、受胁而任职、潜藏或从其他道路投奔唐廷，传世记载以少数有姓名者为主。",
     {an:"派兵进城并重置官署",xuan:"此前离开都城"}, "t x", []),
    ("enthrone", "至德元载七月（756）", "政治", "李亨在灵武即位，改元至德",
     "李亨到灵武后，裴冕、杜鸿渐等多次劝进。李亨在城南即位，尊玄宗为上皇，改元并颁赦。裴冕入相，杜鸿渐参与拟仪和起草朝廷文书。",
     "灵武先完成即位，消息随后才传到成都。两地朝廷如何认定军国事务的决策次序，要结合后来的诰命理解。",
     {su:"在灵武即位",du:"参与拟礼与劝进",pei:"劝进并于即位后拜相",tan:"随行至灵武"}, "t s du pei", []),
    ("recall", "至德元载七月至八月（756）", "军事", "郭子仪、李光弼回军，分别协防灵武和太原",
     "潼关陷落后，两将退出河北主战场，经井陉西撤。郭子仪带兵到灵武，李光弼后来领原驻景城、河间的部分兵力赴太原。",
     "唐军缩减河北攻势以加强西北行在和河东防务。常山、平原等地仍要另行应对战局。",
     {su:"召将并重新部署",guo:"带兵抵灵武",li:"改赴太原",zhen:"留在河北组织抵抗"}, "t s li guo", []),
    ("wax", "至德元载七月（756）", "政治", "颜真卿以蜡丸达表，赦书经河北传开",
     "颜真卿从河北用蜡丸密送表章至灵武。肃宗授职并令赦书以蜡丸传回。颜真卿再颁至河北诸郡，并派人分送河南、江淮。",
     "史书留下交通受阻时传递表章和赦令的一条路径。各地得知即位消息有早晚，不能想象诏令在同一天传遍各地。",
     {zhen:"以蜡丸传表并转颁赦书",su:"由灵武颁赦和授职"}, "t yan s", []),
    ("tax", "至德元载八月（756）", "经济", "第五琦向在成都的玄宗陈议江淮财赋",
     "贺兰进明派第五琦入蜀奏事，他向玄宗陈说战时财赋宜向江淮筹集，随后被任为江淮租庸使。江淮使者和贡物可以经襄阳、上津等道通往两处行在。",
     "租庸使的设置和后来榷盐制度调整有先后。此时史料记录了筹措财赋的方向与职任，不能据此求得征收总数。",
     {xuan:"在成都任命江淮租庸使"}, "t", []),
    ("seal", "至德元载八月（756）", "政治", "玄宗在成都令军国事先取肃宗处分",
     "灵武使者到蜀后，玄宗下诰，令军国事务先听肃宗处分，仍向自己奏知。又命韦见素、房琯、崔涣奉册宝赴灵武。",
     "李亨即位与玄宗收到消息并发出册宝是不同节点。诰中仍保留奏知，显示权力交接有过程。",
     {xuan:"下诰并命使者奉册宝",su:"在灵武受先处分军国事的承认"}, "t x s", []),
    ("music", "至德元载八月（756）", "文化", "燕军搜捕宫廷乐工，将乐器舞衣运往洛阳",
     "安禄山占领长安后搜捕乐工，将乐器、舞衣和表演所用的部分动物移往洛阳。《通鉴》以凝碧池宴记下被迫演奏的乐工及雷海清遭杀害之事。",
     "朝廷礼乐依赖演奏者、器物与场所。战争迫使乐工转移，书中以宴会和个案留下他们的不同际遇。",
     {an:"令搜捕并把人员器物迁往洛阳",xuan:"其在位时宫廷曾经营这些乐舞"}, "t x", []),
    ("marshal", "至德元载九月（756）", "军事", "肃宗选广平王李俶领元帅，建宁王典亲军",
     "肃宗考虑由建宁王李倓统军东征。李泌认为广平王李俶年长，尚未正位东宫，元帅军功可能影响储位。肃宗遂命广平王任元帅，李倓仍掌亲军。",
     "李俶即后来的李豫。任元帅与正式立为皇太子各有日期。",
     {su:"决定元帅人选",dai:"此时名李俶，受元帅之任",tan:"掌亲兵",mi:"参与讨论兵权与储位"}, "t s sons", []),
]


def event_id(key):
    return key[1:] if key.startswith("@") else "v248_" + key


for key, date, category, title, body, impact, roles, refs_list, objects in rows:
    kind = tables["events"].get(event_id(key), {}).get("kind", "历史事件")
    put("events", event_id(key), title=title, year=date, sortYear=756, kind=kind, category=category,
        body=body, impact=impact, people=list(roles), peopleRoles=roles, sources=evidence(refs_list), objects=objects)

put("objects", painting, title="明皇幸蜀图", subtitle="绢本青绿山水中的玄宗入蜀故事",
    image="heritage_t_xingshu_npm", symbol="photo", people=[xuan], dynasties=["tang"],
    body="从山路上找行旅\n\n画幅本体纵55.9厘米、横81厘米。绢面上山峰层叠，马匹与行人散在道路、石磴和桥旁。台北故宫博物院以其中着朱衣者为故事中的唐玄宗。人物在群山中很小，画师利用山径把分散的行旅串在一起。\n\n故事发生时间与作画年代\n\n玄宗入蜀发生在756年。馆方所用传统题名带有唐人字样，画幅未见可确定作者的款署。馆方研究指出，其青绿设色有较早传统，细致线条和敷染也显出十一、十二世纪摹本的特点，历来对成画年代有不同看法。\n\n怎样与蜀道史料对照\n\n编年史记录了扶风、陈仓、散关与成都等节点。画里可细看后世如何表现崎岖行旅，桥梁和山峰的画法无法逐一对应756年的实际地点。乾隆题诗和收藏印也属于作品后来的流传。",
    note="台北故宫博物院藏，图源《唐人明皇幸蜀图》轴（CC BY 4.0），缩放展示。",
    sources=evidence("shu t road"))

chapters = {
    du: [
        ("战事前已在朔方办军府事务", "杜鸿渐天宝末在朔方军府任事，参与节度使幕下的政务。安禄山起兵后，朔方劲兵多已抽出作战，军府日常事务仍须有人料理。他的传记把这段职务和随后接迎太子接在一起。军镇当时既能发兵入援，也有运输、文书和仓储各项专职需继续运作。", "du t", "jiashan stocks", [guo]),
        ("平凉议事的出发点是兵马粮械", "听说李亨到了平凉，杜鸿渐与魏少游、崔漪、卢简金和李涵商议，请太子迁至灵武。所据除了朔方兵力，还包括谷帛、军械和地方粮储。他们将相关数目列上，交李涵送往平凉。史料存有项目和商议过程，从中可以看到朔方怎样证明自己能接纳太子及其部众。", "du t pei", "pingliang stocks", [su,pei]),
        ("从写信到北境亲迎", "李亨同意西北行后，杜鸿渐等分工接应。编年史记魏少游留待整备宿舍和物资，杜鸿渐则到平凉北境迎接，说明如何召集邻近军镇。他们的建议与裴冕此前劝赴朔方相接，进言发生在平凉，准备行营和即位发生在灵武，读时可循路线逐段查看。", "du t pei", "stocks enthrone", [su,pei]),
        ("临时朝廷怎样拟即位礼", "《旧唐书》记杜鸿渐取旧礼拟定仪节，先呈皇帝审阅。李亨以玄宗仍远在外、战事未平为由，取消拟设坛场的一环，许可其他仪节。现存传记详记拟礼过程，编年史则明确记李亨在灵武城南即位。合读可以分清拟定方案和最后实施的仪节。", "du t s", "enthrone seal", [su,xuan]),
        ("从灵武掌文书到河西与荆南", "即位后杜鸿渐任兵部郎中，知中书舍人事，随后升任并出镇河西。两京收复以后，他又转赴荆南，其治所与此前主持的河西军镇相距很远。官员先在一处军镇掌文书和供给，之后奉调到另一地，是战争中重用与调动的一例。读他的任官先后，可以看到地方节度与朝廷文书如何由同一人经手。", "du s", "enthrone @v43t_two_capitals", [su]),
    ],
    pei: [
        ("先在河陇军中任事", "裴冕出身河东，天宝初由门荫入仕，做过渭南县尉和王鉷的判官。王鉷被处死后，列传记裴冕出面收殓。此后他入哥舒翰幕府，任河西行军司马。边镇和朝廷职务的交接使他在756年奉召东行。此时哥舒翰在潼关指挥唐军，裴冕本人却在平凉遇到正向西北行进的李亨。", "pei du t", "order stocks", [geshu,su]),
        ("平凉会面时的两个朝廷方向", "马嵬事变后玄宗走蜀道，李亨一行仍在平凉寻找可以依据的军镇。裴冕当面说明形势，劝他继续赴朔方。同期杜鸿渐等列报灵武兵力和物资。裴冕的劝说与朔方幕府的准备相互衔接，使太子从继续行军转向在灵武立足。", "pei du t", "@v43t_mawei_lingwu stocks", [su,du]),
        ("劝进与拜相先后相接", "裴冕和杜鸿渐等多次上书，称随从军民需要统一指挥、各郡也在等候号令。李亨最终在灵武即位，裴冕任中书侍郎、同平章事。传记的劝进叙述有礼仪程式。对照官名和行动可见，灵武要迅速形成一个能任官、行令和发兵的朝廷。", "pei du t s", "enthrone seal", [su,du]),
        ("军费吃紧时的临时筹措", "战时常规财政难以照原路输送。裴冕列传记新朝一度出售官爵、允许度僧尼道士以筹经费。可以将这种临时收取与江淮租庸使的设置并看，分别追问谁交钱、朝廷许给何种资格、能否长期供养军队。两种办法的管理方式和可持续性各有差别。列传还记部分不愿接受的人被勒令办理，所得价格转低。筹资确有紧迫用途，负担也落在具体人群身上。", "pei t", "enthrone tax", [su]),
        ("宰相职务并未一直延续", "裴冕在灵武拜相。肃宗移驻凤翔时，他罢知政事，改右仆射。收复两京以后，朝廷封他为冀国公，随后又任成都尹、剑南西川节度使。到代宗大历年间，裴冕才再次入相，接替此前去世的杜鸿渐。由同在灵武劝进到相继担任宰相，中间已经历了两朝和多次外任。", "pei s", "enthrone @v43t_two_capitals", [su]),
    ],
    tan: [
        ("太子第三子与建宁封爵", "李倓是李亨第三子，天宝中封建宁郡王，受太常卿同正员之职。列传记其母为张氏，同时把后来为肃宗皇后的张氏所生诸子另列。史书也提到他善骑射，北上时又有护卫父亲的经历。建宁是他生前爵号，承天皇帝是代宗朝的身后追称。两种名号并读，可以把李倓在皇室中的实际位置和后世褒赠分开。", "sons t", "@v43t_mawei_lingwu marshal", [su,dai]),
        ("马嵬之后说服太子另行", "史书记车驾与太子分途前，有父老留太子，李倓和广平王也赞成留下。他提出依靠西北边兵、联络郭子仪和李光弼，争取收复都城。史书记录的长篇劝说经过整理，仍可看出讨论围绕可以调集哪些军队，以及太子是否应该与玄宗走同一条道路。", "sons t", "@v43t_mawei_lingwu", [su,dai,guo,li]),
        ("北上旅途上的护卫", "太子与玄宗分途后渡渭北上，途中既遇散兵又缺粮，部众与器械散失。列传记李倓挑选骑兵随前后护卫。到平凉后，李亨借当地官员补充粮衣、募集人手，又接到朔方方面的来信。护卫队伍一路的具体人数难以据列传复原。", "sons t s", "pingliang stocks", [su]),
        ("元帅之任与兄弟次序", "灵武即位后，肃宗考虑用李倓任天下兵马元帅。李泌指出兄长李俶尚未正式成为太子，新任元帅若得大功，军中的拥戴可能影响储位。肃宗最后让广平王领元帅，李倓掌亲军。李倓的亲军职责，与兄长统合诸道兵马的权责各不相同。", "sons t", "enthrone marshal", [su,dai,mi]),
        ("身后受到追尊", "《旧唐书》把李倓后来被赐死与宫中关于兵权、储位的指控相连。指控与列传为李倓申说的文字都带有当时关系留下的立场。代宗追赠他为齐王，大历三年又追谥承天皇帝，下令改葬顺陵。追封及追谥可用来观察皇室怎样重述此事，也应与他生前的职任分开。", "sons", "marshal", [su,dai]),
    ],
    su: [
        ("平凉与灵武之间有军资和人事的选择", "从马嵬分途以后，李亨北行时队伍一度损失人马和器械。彭原与平凉接济衣粮和人手，朔方杜鸿渐等列出仓储、士马和军械，裴冕当面劝往灵武。将这几组记载依次读，能看出即位地选在灵武之前，已有地方军府在准备承担朝廷需要的物资和人员。", "t s du pei", "pingliang stocks enthrone", [du,pei,tan]),
        ("即位、传出诏令与太上皇承认是三件事", "裴冕与杜鸿渐等支持李亨在灵武即帝位。颜真卿用蜡丸从河北报信，也将新朝赦书传给邻郡，消息逐步远达。成都接到使者以后，玄宗才明定军国事先由肃宗处分，同时保留奏知程序。将即位与信息、册宝流转并看，可以知道不同地域何时进入新的权力安排。", "t x s", "enthrone wax seal", [xuan,zhen,du]),
    ],
    geshu: [
        ("潼关有险可守，灵宝却要在山河夹道进兵", "朝中收到敌军薄弱的消息，希望哥舒翰出关收复陕、洛。哥舒翰主张凭险固守，郭子仪与李光弼也从河北上奏相近方略。出关后，唐军在灵宝西原受伏，撤退不能保全队伍，关门随后失守。用史书所述地形看这段，可以理解出关怎样改变了唐军的条件。", "t x g li", "order lingbao", [xuan,yang,li]),
    ],
    xuan: [
        ("从两京离散到成都发册宝", "潼关失守后，玄宗出长安，经马嵬与太子分途，最终抵达成都。道路、随军供给和蜀地地方官接应，影响队伍能否抵达。李亨已在灵武即位，玄宗后来发诰命使奉册宝。两条行程同时推进，长安失守后唐廷军队、官员和诏令也由此分行。", "t x s road", "leave @v60t_m04 west seal", [su,gao,gui]),
    ],
    mi: [
        ("元帅职务为什么牵动储位", "肃宗在灵武后要选宗室总领诸将。史书说李泌在肃宗与建宁王李倓、广平王李俶之间提醒，若以弟统军并立大功，军中拥戴可能改变兄弟次序。最后广平王领元帅，李倓典亲军。这段记载可以和两京收复时的统军安排连起来读。", "t s sons", "marshal @v43t_two_capitals", [su,tan,dai]),
    ],
    li: [
        ("嘉山获胜以后为何退出河北", "郭子仪、李光弼春间在常山协作，夏在嘉山取胜。一线推进尚未转为对范阳的控制，潼关失守就迫使双方重分任务。郭子仪抵灵武，李光弼改赴太原。由井陉先入河北再西出，可以看到关中危机怎样改变河北的选择。", "t li guo", "jiashan recall", [guo,su]),
    ],
}

for pid, parts in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=f"{person['name']}：{person['call']}", dek=person["summary"],
            sections=[], sources=[])
    article = tables["articles"][pid]
    article["sections"] = [row for row in article["sections"] if "_v248_" not in row["id"]]
    for number, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(id=f"{pid}_v248_{number}", title=title, text=body,
                                        kind="史实与解读", people=people, sources=evidence(keys),
                                        events=[event_id(link) for link in links.split()]))
    extend(article, "sources", [source for row in article["sections"] for source in row["sources"]])
    extend(person, "sources", article["sources"])

relations = [
    (su, du, "迎太子至灵武并草拟即位仪注", "受迎至灵武并任其办事的皇帝", "杜鸿渐从朔方接引太子，后参与草拟灵武即位仪注。", "t du s"),
    (su, pei, "平凉献策、灵武入相", "采纳建议并任裴冕入相的皇帝", "裴冕与太子在平凉相遇，劝赴朔方，后任宰相。", "pei s t"),
    (su, tan, "北上护卫的建宁王", "由建宁王护卫北上的父亲", "马嵬分途后李倓护卫李亨北行至灵武。", "sons t"),
    (dai, tan, "北上共事的弟弟", "北上共事的兄长", "两人为肃宗之子，同劝李亨分途，后来分别担任元帅和亲军之职。", "sons t"),
    (du, pei, "在灵武共同劝进", "在灵武共同劝进", "二人分别从朔方军府和河西任职经历进入灵武朝廷。", "du pei t"),
]
period = "756年马嵬分途与灵武即位"
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if ((row["from"], row["to"]) not in pairs or row["period"] != period)]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from":start, "to":end, "role":role, "inverse":inverse,
                                 "note":note, "period":period, "sources":evidence(keys)})

for emperor, keys, source_keys in [
    (xuan, "jiashan ba order lingbao leave bridge @v60t_m04 @v43t_mawei_lingwu pingliang stocks west capital", "t x road"),
    (su, "west capital enthrone recall wax tax seal music marshal", "t s du pei sons"),
]:
    context = tables["reignContexts"][emperor]
    extend(context, "events", [event_id(key) for key in keys.split()])
    extend(context, "sources", evidence(source_keys))
# The earlier catalog treated the combined entry as the accession event.
suzong_context = tables["reignContexts"][su]
suzong_context["events"] = [key for key in suzong_context["events"] if key != "v43t_mawei_lingwu"]
extend(suzong_context, "people", [du, pei, tan])

profile = tables["dynastyProfiles"]["tang"]
section = next(row for row in profile["sections"] if row["id"] == "tang-transformation")
addition = ("756年夏，潼关守军转为出关迎战，在灵宝败退，关门随后失守。玄宗和太子在马嵬分途，"
            "一方经蜀道去成都，一方借朔方的兵马和粮储在灵武立朝。秋间由蜡丸传递赦书、由成都使者奉送册宝，"
            "各地依据不同途径得知新朝的诏令。")
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
extend(section, "sources", evidence("t s shu road"))
extend(profile, "sources", section["sources"])

data["version"] = 222
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
