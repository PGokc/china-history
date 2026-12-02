#!/usr/bin/env python3
"""Connect the 645 campaign and the work of Xuanzang's translation bureau."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (198, 199)

tai, zhi, fang = "t_taizong", "t_gaozong", "t_fangxuanling"
xu, bian, ji, dao = "t_xuanzang", "t_bianji", "t_lishiji", "t_lidaozong"
yeon, liang, wen = "t_yeongaesomun", "t_zhangliang", "t_wencheng_princess"
annals, life, t197 = "v43t_jts3", "v43t_cien6", "v224_t197"
campaign, return_home, book_event = "v43t_taizong_goguryeo", "v43t_xuanzang_return", "v43t_xiyuji"
book, stele = "v43t_xiyuji_object", "v225_obj_shengjiao"

def unique(items):
    return list(dict.fromkeys(items))

def records(key, id_key="id"):
    return {row[id_key]: row for row in data[key]}

def save(key, index, identifier, **fields):
    if identifier not in index:
        index[identifier] = {"person" if key == "articles" else "id": identifier}
        data[key].append(index[identifier])
    index[identifier].update(fields)

source_index = records("sources")
for key, title, url, note in [
    ("t198", "《资治通鉴》卷一百九十八·唐纪十四", "https://zh.wikisource.org/wiki/資治通鑑/卷198", "载贞观十九年辽东攻围、安市守御、班师和次年张亮案。"),
    ("samguk", "《三国史记》卷二十一·高句丽本纪", "https://zh.wikisource.org/wiki/三國史記/卷21", "十二世纪高丽官修史。宝藏王条记交涉、守城，并指出安市城主姓名没有传下。所引唐史与唐系史料并非独立证明。"),
    ("ji", "《旧唐书》卷六十七·李勣传", "https://zh.wikisource.org/zh-hans/舊唐書/卷67", "载徐世勣归唐、赐姓、前后两朝用兵及英国公爵位。"),
    ("dao", "《旧唐书》卷六十·江夏王道宗传", "https://zh.wikisource.org/zh-hans/舊唐書/卷60", "载道宗封爵、边地任事、筑土山和永徽年间的流放。盖牟主帅人名可与唐太宗本纪校读。"),
    ("liang", "《旧唐书》卷六十九·张亮传", "https://zh.wikisource.org/wiki/舊唐書/卷69#張亮", "载早年投奔李密、东莱海道出师、袭城及张亮案。"),
    ("gaoli", "《旧唐书》卷一九九上·高丽传", "https://zh.wikisource.org/wiki/舊唐書/卷199上", "以唐系叙事记渊盖苏文掌政、宝藏王及唐与高句丽交涉。"),
    ("xiyu", "《大唐西域记》十二卷", "https://zh.wikisource.org/wiki/大唐西域記", "可按卷核对地名、地势、风俗、寺院与叙事；全书收有亲历及传闻。"),
    ("xiyu2", "《大唐西域记》卷二·印度总述", "https://zh.wikisource.org/wiki/大唐西域記/02", "总述中分记路程单位、岁时、邑居、物产等，另列三地见闻。"),
    ("catalog", "法鼓文理学院｜佛经目录规范资料库", "https://authority-old.dila.edu.tw/catalog/search.php?editor=A000294", "玄奘名下著录《大唐西域记》十二卷，记玄奘述、辩机编及646年成书。"),
    ("beilin", "西安碑林博物馆｜集王圣教序碑", "https://www.beilin-museum.com/index.php?a=index&aid=3001&c=View&lang=en&m=home", "原碑馆方著录。石刻题年为672年，碑首刻七佛，书文由怀仁集字。"),
    ("rubbing", "故宫博物院｜北宋拓唐集王圣教序", "https://www.dpm.org.cn/collection/impres/228597.html", "可看北宋拓本图像和装帧；撰文、集字、刻碑与后世拓印年代有别。"),
    ("edition", "清华大学图书馆｜明拓本《怀仁集王大唐三藏圣教序》", "https://libmonth.lib.tsinghua.edu.cn/bngq/info/1037/1139.htm", "明拓本馆藏著录列出序、记、答敕、笺答及《心经》，与原碑及其他拓本并读。"),
]:
    save("sources", source_index, f"v225_{key}", title=title, url=url, note=note)

aliases = dict(annals=annals, life=life, t197=t197, w="v224_tibet")
def refs(keys):
    return [aliases.get(key, f"v225_{key}") for key in keys.split()]

people = records("people")
for pid, name, call, summary, note, sources in [
    (ji, "李世勣", "又名徐世勣、李勣，封英国公", "从瓦岗、归唐到领兵辽东。他在645年统率辽东陆路军，高宗时再领军攻高句丽。", "本姓徐，归唐后受赐李姓；后因避讳，史书亦称李勣。", "ji t197 t198 annals"),
    (dao, "李道宗", "唐宗室，江夏王", "出任边地军职，641年奉命护送文成公主，645年参加辽东战事。", "先封任城王，后改江夏王。不可因持节送亲便认定他是文成公主的父亲。", "dao w t198"),
    (yeon, "渊盖苏文", "高句丽莫离支，唐史亦称盖苏文", "在高句丽政变后掌权，奉立宝藏王，主持与唐使交涉并应对645年唐军入境。", "盖苏文、盖金等见于传世史籍。莫离支是史书记载的官号。", "gaoli samguk t197 t198"),
    (liang, "张亮", "郧国公，平壤道行军大总管", "由瓦岗进入唐廷，645年率舟师渡海。次年受谋反指控，经廷议后被处死。", "唐初将领张亮，与汉初的张良是不同人物。", "liang t197 t198 annals"),
    (bian, "辩机", "弘福寺译场僧人", "僧传记他参与弘福寺译场的缀文工作，并与玄奘合作编成《大唐西域记》。", "缀文与编录有明确文献依据，私生活记载各有成书背景。", "life xiyu catalog"),
]:
    save("people", people, pid, name=name, call=call, summary=summary, note=note,
         temple="", reign="", era="唐前期", kind="人物", parent=None, dynasty="tang", sources=refs(sources))

events = records("events")
event_ids = dict(dispatch=campaign, return_home=return_home, book=book_event)
rows = [
    ("envoy", 644, "十八年春", "政治", "相里玄奖赴高句丽交涉",
     "新罗向唐告急后，唐遣相里玄奖要求高句丽、百济停止对新罗用兵。渊盖苏文以新罗占据旧地为由，拒绝罢兵。",
     "这次使节交涉先于唐军动员。唐廷公开提出的出兵理由涉及新罗求援和渊盖苏文掌权后的政局。",
     {tai: "遣使要求罢兵", yeon: "向唐使提出归还旧地"}, "t197 samguk gaoli"),
    ("supply", 644, "十八年秋", "经济", "江南造粮船，河北与河南分途转输",
     "唐廷命洪、饶、江三州造船输粮，由韦挺统筹河北馈运，萧锐办理河南诸州粮食的海道运输。史书同时记向营州储粮。",
     "造船、采集粮草、陆路集运和海道运送是不同环节。调发记录能指出责任分工，不能直接推算最后到达军中的粮数。",
     {tai: "下令造船和调度粮运"}, "t197 samguk"),
    ("dispatch", 645, "十九年春", "军事", "太宗亲征高句丽",
     "644年末，朝廷命李世勣率辽东道陆路军、张亮率平壤道舟师。次年太宗从洛阳出发，江夏王李道宗为陆军副帅。",
     "陆路经柳城趋辽东，舟师自莱州渡海。太宗直接统军，长安与定州另有留守、监国安排。",
     {tai: "亲率六军赴辽东", ji: "统辽东道军", dao: "任辽东道副帅", liang: "统海道舟师", zhi: "留定州监国"}, "annals t197 t198"),
    ("regency", 645, "十九年二月", "政治", "李治留定州监国",
     "太宗亲征期间，命皇太子李治留在定州监国。高士廉摄太子太傅，刘洎、马周、张行成、高季辅共同处理机务。",
     "643年立储之后，李治已实际承担监国事务；他仍是太子，到649年才继位。",
     {tai: "诏太子监国", zhi: "在定州监国", "t_gaoshilian": "摄太子太傅"}, "annals t198"),
    ("liaodong", 645, "十九年四至五月", "军事", "盖牟、辽东城相继失守",
     "唐军四月先取盖牟，太宗渡辽后与李世勣合攻辽东城，五月攻下。唐廷以两城置州。",
     "攻下城池后确曾一度设州，646年《通鉴》又记罢辽州都督府。置州的文书不足以证明当地此后长期由唐统治。",
     {tai: "渡辽后督攻", ji: "领陆路军攻城", dao: "参加陆路作战"}, "annals t198 dao"),
    ("bisha", 645, "十九年五月", "军事", "张亮舟师渡海攻卑沙城",
     "张亮率舟师自莱州渡海，部将程名振等袭破卑沙城。战后史书载有俘获当地男女，随后舟师又到建安城一带。",
     "卑沙失守发生在海道一路；这支舟师虽称平壤道军，645年没有攻下平壤。",
     {tai: "遣舟师出莱州", liang: "率舟师出海"}, "t198 liang samguk"),
    ("baiyan", 645, "十九年六月", "社会", "白岩城请降，城中人与军赏另行处置",
     "白岩城主孙代音遣人请降，李世勣担心受降后士卒得不到先前许诺的战利品。编年史记太宗决定另从库中赏军，受降后给城中人食物。",
     "城主决定、守军意见、居民能否保全与围城部队如何受赏，在记载中是不同问题。白岩置岩州，次年又罢。",
     {tai: "接受请降，另出库物赏军", ji: "提出围城将士的军赏问题"}, "t198 samguk"),
    ("anshi", 645, "十九年六月", "军事", "安市城外，唐军击破高句丽援军",
     "高延寿、高惠真率高句丽及靺鞨兵来援。唐军在安市城外分路出击，击败援军，两名将领随后投降。",
     "城外援军溃败之后，安市仍由守军掌握。两场战斗的参战者与结果都有区别，史书记载的战果数字也不能当作全役伤亡统计。",
     {tai: "部署城外战斗", ji: "领军在西岭列阵", dao: "曾建议另趋平壤", yeon: "掌政时期面对战事"}, "annals t198 samguk"),
    ("withdraw", 645, "十九年九月", "军事", "安市未克，唐军撤出辽东",
     "唐军围攻中筑土山逼城，土山崩塌后被高句丽守军夺据。因早寒、草枯与军粮将尽，太宗下令撤军，李世勣、李道宗负责后卫。",
     "《通鉴》还记班师前迁移部分辽、盖两州人口。《三国史记》赞许安市城主，同时明言史书失其姓名；后世传名缺乏同时代证据。",
     {tai: "下令班师", ji: "领兵殿后", dao: "督筑土山，后殿军"}, "annals t198 samguk dao"),
    ("return_home", 645, "十九年正月至三月", "文化", "玄奘归国与弘福寺译场",
     "玄奘正月入长安，房玄龄以留守身份遣人迎接。玄奘到洛阳见太宗，三月回长安入弘福寺，向房玄龄申报译经所需人员。",
     "朝廷在归国后提供场所与人力。玄奘早年自行出关求法，小说中的奉诏取经是后来的叙事。",
     {tai: "同意在弘福寺译经", xu: "携经归来，申报译经所需", fang: "作为留守协调迎接与译场供给"}, "life catalog"),
    ("bureau", 645, "十九年六月", "文化", "弘福寺译场分工开译",
     "僧传记证义、缀文、笔受、书手陆续到齐，也有专门校核梵语、梵文者。辩机列在缀文僧人中，玄奘随后开译《佛地经》等经论。",
     "证义辨析义理，缀文整理汉文表达，笔受和书手承担记录书写。具体译本仍须从卷末记载和目录核对。",
     {xu: "主持译场并开译", bian: "在缀文僧名单中", fang: "协调人员与供给"}, "life catalog"),
    ("trial", 646, "二十年三月", "政治", "张亮案廷议与处决",
     "常德玄告张亮养假子，并称他与术士议及图谶。张亮不服。太宗命百官议罪，李道裕提出谋反形迹未具，张亮仍被处死。",
     "后来的编年记录又写太宗认可李道裕意见并任其为刑部侍郎。这是一宗有保留意见的案件，告发所述与可查办的行为须分别理解。",
     {tai: "命百官议狱", liang: "受指控后否认"}, "t198 liang"),
    ("book", 646, "二十年七月", "文化", "《大唐西域记》成书",
     "玄奘提供见闻，辩机参与编录，形成十二卷《大唐西域记》。书中按地域叙述城邑、土地、风俗及佛教遗迹。",
     "书里同时保存亲历与听闻。研究道路、城址、物产或宗教，应先确定所读卷次，再与相应时期的其他资料互证。",
     {tai: "曾请玄奘修传记述见闻", xu: "提供西行见闻", bian: "参与编录十二卷"}, "life xiyu catalog"),
    ("preface", 648, "二十二年", "文化", "太宗为玄奘译经撰《圣教序》",
     "玄奘奏请作序。贞观二十二年，太宗为新译佛典撰序，李治时为太子，也撰文作记。",
     "序和记后来以不同形式刻碑。西安碑林藏《集王圣教序》题年为672年，隔了二十余年。",
     {tai: "撰序", zhi: "以皇太子身份作记", xu: "奏请题序"}, "life beilin rubbing edition"),
    ("stele", 672, None, "文化", "怀仁集王圣教序碑刊立",
     "怀仁从传存的王羲之书迹中集字，把太宗为玄奘译经所写的序、李治为太子时作的记和玄奘译《心经》等编入同一碑。现存碑刻题年为咸亨三年。",
     "648年撰文、672年刊立与传世拓本的年代各不相同。拓本还保留了拓印之后的装裱、收藏和题跋。",
     {zhi: "以皇太子身份撰记，碑刊立于其在位时", xu: "所译《心经》收入碑文"}, "beilin rubbing edition"),
]
for key, year, date, category, title, body, impact, roles, sources in rows:
    eid = event_ids.setdefault(key, f"v225_{key}")
    label = f"贞观{date}（{year}）" if date else "咸亨三年（672）"
    save("events", events, eid, title=title, year=label, sortYear=year, category=category, body=body,
         impact=impact, kind="历史事件", people=list(roles), peopleRoles=roles, sources=refs(sources))
events[book_event]["objects"] = [book]
for key in ("preface", "stele"):
    events[event_ids[key]]["objects"] = [stele]
for eid, pid, role in [
    ("v43t_wencheng", dao, "奉命持节护送公主"),
    ("v224_nuozhen", ji, "领军击败大度设"),
    ("v43t_goguryeo_fall", ji, "高宗朝再领军攻高句丽"),
]:
    event = events[eid]
    event["people"] = unique(event["people"] + [pid])
    event.setdefault("peopleRoles", {p: "" for p in event["people"] if p != pid})[pid] = role
    event["sources"] = unique(event["sources"] + refs("dao" if pid == dao else "ji"))

objects = records("objects")
objects[book]["people"] = unique(objects[book]["people"] + [bian])
objects[book]["sources"] = refs("life xiyu catalog")
objects[book]["note"] = "可从卷次辨认亲历、转述与佛教叙事；现今通行文本来自历代传抄与刻印。"
save("objects", objects, stele, title="怀仁集王圣教序碑与拓本", subtitle="从译经序文到碑刻",
     people=[xu, tai, zhi], dynasties=["tang"], symbol="doc.text",
     body="序与记\n\n玄奘归国后在弘福寺译经。648年太宗撰《大唐三藏圣教序》，时为太子的李治另作文记。碑文还收入答敕、笺答和玄奘所译《心经》，可读出朝廷与译经僧之间的往来。\n\n集字与勒石\n\n怀仁从王羲之传存书迹中选字拼接，整理为碑文。碑首刻七佛，现藏西安碑林，石刻题年为672年。王羲之生活于东晋，碑上的字形经过唐人选集和镌刻。\n\n原石与纸本\n\n故宫博物院著录北宋拓本，清华大学图书馆藏有明拓本。读拓本要同时看拓印年代、石面状况和纸本后来增加的题跋。",
     note="碑上并存贞观序文与咸亨刊石题记。单以序文年代为拓本定年，会把撰文、刻石和传拓混为一事。",
     sources=refs("life beilin rubbing edition"))

chapters = {
    ji: [
        ("徐世勣、李世勣和李勣", "徐世勣早年投翟让，后来在李密手下从事军务。隋末其部曾夺得黎阳仓并开仓。李密入唐后，徐世勣也率黎阳所部归唐，受赐李姓。《旧唐书》记永徽年间因避太宗讳以李勣行，三个名字可以按时期辨认。", "ji", "@v218_agreement dispatch", [tai]),
        ("从诺真水到辽东道", "贞观十五年，思摩部遭薛延陀军南下，唐遣李世勣等应援。李世勣在诺真水击败大度设。数年后他统领辽东道军，负责陆路进攻，李道宗任副帅。两次战事的对象、地形和主要任务各有不同。", "ji t197 annals", "@v224_nuozhen dispatch liaodong", [tai, dao, "t_ashinasimo"]),
        ("先攻哪座城，关系到粮路", "唐军到安市附近后，太宗一度考虑先取南面的建安。李世勣以军粮存于辽东为由，担心绕过安市会使粮路被截，主张先打安市。唐军击败城外援军，但仍未取下城。留在史书中的争论，可用来理解军粮所在对攻城顺序的限制。", "t198 samguk", "anshi withdraw", [tai, dao]),
        ("两次远征的结局不同", "645年安市久围不下，李世勣与李道宗殿后随唐军撤回。二十余年后，高宗另行部署对高句丽战争，李勣再次统军。668年平壤失守发生在高宗朝，须和太宗时的辽东远征区分。", "annals t198 ji", "withdraw @v43t_goguryeo_fall", [tai, dao, zhi]),
    ],
    dao: [
        ("从灵州守边到江夏王", "李道宗出身唐宗室，武德时在灵州抵御梁师都方面的进攻，受封任城王。他后来从军征吐谷浑，历任礼部尚书，贞观十二年改封江夏王。早年的灵州与后来的江夏分别见于任职、封爵，不能从爵名直接推断他当时住在哪里。", "dao", "@v222_tuyuhun_succession @v43t_wencheng", [tai, wen]),
        ("持节送亲的宗室使者", "641年朝廷让礼部尚书李道宗持节护送文成公主。《旧唐书》吐蕃传把送亲使命系于唐廷，也记赞普率部会迎。李道宗是朝廷指派的护送者。若要确认公主家世，还需亲属材料，不能由送使身份反推。", "dao w", "@v43t_wencheng", [tai, wen, "t_songtsengampo"]),
        ("攻城记载如何互校", "645年李道宗出任辽东道副帅。《旧唐书》本纪把盖牟之功系于李世勣，而道宗本传写到同一战事时另记李靖。《通鉴》也以李世勣为陆路主帅。本传记载其筑土山等任事，读到重复的战役时，还要回到本纪核对纪年和将领。", "annals dao t197 t198", "dispatch liaodong withdraw", [tai, ji]),
        ("土山失守与后来获罪", "道宗督军筑土山，山崩之后守军夺取，已无法维持原来的攻城部署。他请罪而获赦，班师时担任后卫。高宗永徽年间他在房遗爱案中被流放，死于途中，后来恢复官爵。辽东受责与永徽获罪是相隔数年的两件事。", "dao t198", "withdraw", [tai, ji, zhi]),
    ],
    yeon: [
        ("政变之后，宝藏王和莫离支", "《旧唐书》与《三国史记》都记渊盖苏文杀原有君主并拥立宝藏王。此后政务多由渊盖苏文处理，唐朝材料多称其莫离支。王位与掌兵理政的职任并存，读到宝藏王与唐使往来时仍要问是谁在答复。", "gaoli samguk", "envoy dispatch", [tai, dao]),
        ("对唐使说起新罗旧地", "相里玄奖赴高句丽，传达停止对新罗用兵的要求。渊盖苏文以新罗曾在隋军进攻时取地为由拒绝。史书保存了双方对旧疆与既往战事的辩论，但使节言辞各有交涉目的，不能直接当作没有争议的边界资料。", "samguk gaoli t197", "envoy", [tai]),
        ("援军与安市守军各有指挥", "645年援军由高延寿、高惠真率领。城外失利后，安市城中仍在守御。编年史还说早年莫离支曾攻不下安市，后来与城主讲和。现存材料不能把辽东各城的具体守御部署都归到渊盖苏文本人名下。", "t198 samguk", "anshi withdraw", [tai, ji, dao]),
        ("唐军撤走之后", "唐在645年没有攻下安市或平壤。次年宝藏王与莫离支仍派使到唐，往来未就此终止。直到高宗朝，唐与新罗先后对百济、高句丽用兵，668年平壤才失守。两度出兵之间还隔着新的军事与外交形势。", "t198 gaoli samguk", "withdraw @v43t_goguryeo_fall", [tai, ji, zhi]),
    ],
    liang: [
        ("瓦岗旧部进入秦王府", "张亮早年随李密活动，在徐世勣部下任职，后归唐。房玄龄和李世勣推荐他进入秦王府。任职故事可以解释他在唐前期与军将、朝官的联系；传记还把后来的政争带回早年叙述，需按具体年月读。", "liang ji", "dispatch trial", [tai, ji, fang]),
        ("平壤道指的是一路军队", "太宗决定进兵后，任张亮为平壤道行军大总管。他自东莱渡海，部下袭取卑沙，再进至建安城一带。水路与辽东陆路有不同集结点，判断进程要看出发港、登陆和后来驻营，不能由军号推断平壤已被攻取。", "annals t197 liang", "dispatch bisha", [tai, ji]),
        ("建安城外的突然交战", "舟师所部到建安城附近，营垒尚未筑固，一些士卒外出打柴、放牧，高句丽军来袭。列传把张亮的反应和部将张金树等组织作战分别写出。短暂的接战能看出登陆部队也得解决营地、燃料和牧养问题。", "t198 liang", "bisha supply", [tai, yeon]),
        ("定罪时仍有不同意见", "646年常德玄告张亮养假子并与术士谈图谶，张亮称自己被诬。李道裕认为形迹尚不足以判谋反，未阻止处决。《通鉴》又记太宗后来想起这场廷议，任李道裕为刑部侍郎。后来的自悔留下了史料中的另一层判断。", "t198 liang", "trial", [tai, fang]),
    ],
    bian: [
        ("译场名册里的会昌寺僧人", "《大慈恩寺三藏法师传》在645年六月的弘福寺译场人员中列出会昌寺辩机，其列名职掌为缀文。名册另有熟悉汉文音义者、能核查梵语梵文者与笔受书手。根据分工，可把参与译场同主持翻译区别开。", "life", "return_home bureau", [xu, fang]),
        ("把域外见闻组织成十二卷", "玄奘在洛阳见太宗时受请修书。646年玄奘进呈十二卷《大唐西域记》，法鼓文理学院的经录把玄奘、辩机分别著录为述者与编者。它既保留旅行见闻，也经过按地方和主题的编排。", "life xiyu catalog", "return_home book", [xu, tai]),
        ("看卷次才能判断材料来自哪里", "《西域记》不是顺日子记录的一路日记。同一卷可能先讲地势、土产，再记寺院及地方传说。若拿书中的地区描述定位一处遗址，先要确定文本说的是亲见还是转闻，再对照当地铭文、遗迹和年代。", "xiyu catalog", "book", [xu]),
    ],
    xu: [
        ("长安迎接之后，赴洛阳见太宗", "僧传记645年在长安迎接经像的是留守房玄龄所遣官员，太宗当时在洛阳筹备东征。玄奘赴洛阳见帝，随后回长安入弘福寺。明确地点顺序，可以把迎接、觐见和译场开办分清。", "life annals", "return_home dispatch", [tai, fang]),
        ("证义、缀文、笔受各有工作", "房玄龄收到玄奘所申译经需求后遣使奏报，僧人与书手才按所需调集。玄奘主持解释梵本，证义者参与义理辨析，缀文者整理中文表达，还需核查梵文和抄录文字。会昌寺辩机列于缀文名册，他后来又参与编录《大唐西域记》。", "life catalog", "bureau book", [fang, bian]),
        ("648年题序如何留在672年的碑上", "玄奘进呈初译经论时请太宗作序。贞观二十二年有太宗序、太子李治记，唐高宗时怀仁集王羲之字刊石，并收录玄奘译《心经》。今天还可以查看北宋和明代的纸本拓印，原序、石刻和拓本各自留有时代痕迹。", "life beilin rubbing edition", "preface stele", [tai, zhi]),
    ],
    tai: [
        ("远征的军粮与定州监国", "出兵前，唐廷在江南造粮船，分派河北与河南馈运。李世勣、张亮分领陆路与海道，李治留定州监国。从这些记录可分别追踪征运、军队行进与后方日常政务。太宗还在前往辽东之前于洛阳接见了归国的玄奘。", "t197 annals life", "supply dispatch regency return_home", [ji, liang, zhi, xu]),
        ("打散援军之后，安市仍未攻破", "645年唐军取盖牟、辽东城，又在安市城外击败来援军队。高句丽仍守住安市。太宗、李世勣就下一处进军目标曾有争论，后因土山失守、气候转寒、粮食将尽而撤军。《三国史记》称许城主并指出其姓名失载，两部史书都可帮助分清野战和攻围。", "annals t198 samguk", "liaodong anshi withdraw", [ji, yeon, dao]),
    ],
    zhi: [
        ("定州监国在正式即位之前", "645年太宗自洛阳出发东征，命李治在定州监国。高士廉担任辅导，刘洎、马周等另掌机务。此前两年李治受立为太子，此后四年才即位。这里保留下来的是太子临时承担政务的具体安排。", "annals t198", "regency dispatch", [tai, "t_gaoshilian"]),
    ],
}
chapters[ji].extend([
    ("黎阳仓先后供谁使用", "隋末东部水灾，《旧唐书》说隋廷原令饥民到黎阳仓就食，供给却不及时。徐世勣夺仓后放粮，许多人随之聚集，李密也借此扩大兵员。此处开仓发生在黎阳，地点和夺仓将领都应与李密、翟让在洛口的行动分开。后来徐世勣守黎阳抗击北上的宇文化及，仓粮储地又成了交战目标。", "ji", "@v218_luokou @v218_agreement", [tai]),
    ("白岩请降，战士的军赏怎么办", "孙代音谋请降时，李世勣向太宗提到此前已许战士获得城中财物，临近破城而改变处置，会影响士卒。太宗决定受降，并以府库财物另赏有功者。史书用这段对话写君臣意见，背后是降城百姓的处境和朝廷如何兑现战前许诺。", "t198 samguk", "baiyan", [tai, dao]),
])
chapters[dao].extend([
    ("比远征更早的灵州任事", "《旧唐书》记武德五年李道宗出任灵州总管，梁师都遣人引突厥兵来攻，李道宗闭城防守，寻找时机反击。几年之后唐进一步出兵处理朔方，灵州守御和后来梁师都政权瓦解相关，却各有过程。翻看这段履历时，可把任城王的爵名、灵州的职任和后来改封的江夏王一一对应。", "dao", "@v43t_wencheng dispatch", [tai]),
    ("出兵时，城与运道都在考虑中", "高句丽、靺鞨援军到达后，道宗提出另率兵直趋平壤。此议在645年未实施。次年朝廷谈到这场战役，《通鉴》又记太宗向道宗询问当时的意见。一项战后受到重述的主张，能够表明当时另有选择，却无法证明若采用就必能攻下平壤。", "t198 samguk", "anshi withdraw", [tai, ji]),
])
chapters[yeon].extend([
    ("唐廷一面授册，一面议兵", "《三国史记》保留唐廷给宝藏王的册命。册书承认来使所请的王号，而同卷也记太宗与长孙无忌讨论渊盖苏文弑君后的应对。把同一时期的册命与朝议放在一起，能看到礼仪程序与军事决策可以并存。后来唐使要求停止进攻新罗，谈判破裂又是下一步。", "samguk gaoli", "envoy dispatch", [tai, "t_zhangsunwuji"]),
    ("高丽、盖金与高句丽", "《通鉴》记646年宝藏王与莫离支盖金遣使，随文说明盖金即盖苏文。书中的高丽指当时与唐交涉的高句丽，写作该书的时代已在十一世纪。十二世纪官修《三国史记》的高丽王朝是另一政权。辨明称名指的是哪一时代，才能把本纪、列传和编年史放在同一张时间线上。", "t198 gaoli samguk", "envoy withdraw", [tai, zhi]),
])
chapters[liang].extend([
    ("从关中召募到莱州登船", "《通鉴》记舟师兵员来自江、淮等地，并有长安、洛阳募士，计划从莱州出海。受命造运粮船的是另一项调度，不能把筹粮船数算成张亮实际带出的战舰数。即使朝廷拟定兵船与募士数量，列出的动员数字和实际登船人数仍要分别核实。", "t197 annals liang", "supply dispatch bisha", [tai, ji]),
    ("从地方都督到京官", "张亮先后在唐初州郡任职，后由工部尚书、太子詹事转为刑部尚书。《旧唐书》把太宗在侯君集案后褒美张亮早年报告一事，写在他任刑部尚书之前。参与秦王府、主持地方事务、出任刑部尚书以及后来本人受审，分别处在不同的政治环境里。", "liang annals", "@v224_hearing dispatch trial", [tai, "t_houjunji"]),
])
chapters[bian].extend([
    ("同批译经还有字学和梵文校核", "据645年译场名册，玄应承担字学方面的工作，玄谟参与核查梵语与梵文。辩机与道宣、慧立等列在缀文名下。后来的读者可以从这些不同角色反推译经需要何种协作，也要留意名单说明的是参加译场，哪一卷经由哪一人完成另待卷末题记。", "life catalog", "bureau", [xu, fang]),
    ("进呈的地理书和五部译经", "僧传记玄奘646年七月先上表进奉已经译成的经论，不久又进《大唐西域记》。前一批是经论的汉译，后一部是按地域整理的撰著，两者在同一阶段完成一批成果。现存传记保存的是玄奘的进表，辩机的编录身份可从典籍著录复核，两类材料回答的问题不同。", "life xiyu catalog", "bureau book", [xu, tai]),
])
chapters[bian].append(
    ("一由旬为什么有三种折算", "《西域记》卷二先总述印度，再记几处地方。总述提到古传、当地习惯和佛典中不同的由旬折法，三套用法所当的里数不同。同一卷还记雨季、僧人的安居期和城市住房。按编排顺序阅读，可以看到作者怎样让唐人理解异地尺度和生活，同时避免按一种里数直接换算整部书的路程。", "xiyu2 catalog", "book", [xu]),
)
objects[book]["sources"] = refs("life xiyu xiyu2 catalog")
articles = records("articles", "person")
for pid, entries in chapters.items():
    if pid not in articles:
        save("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [section for section in article["sections"] if "_v225_" not in section["id"]]
    for index, (title, body, sources, related_events, figures) in enumerate(entries, 1):
        linked = [key[1:] if key.startswith("@") else event_ids[key] for key in related_events.split()]
        article["sections"].append(dict(id=f"{pid}_v225_{index}", title=title, text=body, kind="史实与解读",
                                        sources=refs(sources), people=figures, events=linked))
    article["sources"] = unique(article["sources"] + [
        source for section in article["sections"] for source in section["sources"]
    ])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "贞观晚期"
relationships = [
    (tai, ji, "辽东道陆路主将", "任命其统领陆路军的唐帝", "645年与太宗会攻辽东城，班师时殿后。", "annals t198"),
    (tai, dao, "送亲使者与辽东道副帅", "两次遣其奉命出行的唐帝", "641年护送文成公主，645年出战辽东。", "dao w annals"),
    (tai, yeon, "主持高句丽对唐交涉的莫离支", "遣使交涉并亲自出兵的唐帝", "先有相里玄奖交涉，后有645年辽东之战。", "t197 samguk"),
    (tai, liang, "受命渡海的舟师统帅", "遣其率舟师、后来命议其罪的唐帝", "645年领水军，次年获罪。", "annals liang t198"),
    (tai, bian, "参与整理《大唐西域记》的僧人", "请玄奘记录西行见闻的唐帝", "辩机参与编录，成书后由玄奘进呈。", "life catalog"),
    (xu, bian, "协助缀文与编录的僧人", "共事的译经僧与西行见闻提供者", "先共同参与译场，又合作完成《大唐西域记》。", "life xiyu catalog"),
    (ji, dao, "辽东道副帅", "辽东道主帅", "两人参加辽东陆路军，班师时同为后卫。", "annals t198"),
    (wen, dao, "奉命持节送亲的宗室使者", "奉朝廷之命护送的公主", "641年文成公主启程，唐令李道宗护送。", "w annals"),
]
pairs = {(origin, target) for origin, target, *_ in relationships}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=refs(sources),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, sources in relationships
)
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"], row["period"]) != (zhi, ji, "显庆至总章")]
data["associations"].append(dict(
    role="高宗朝攻高句丽的主将", inverse="再命其统兵的唐帝",
    note="李勣在高宗朝再次统兵，668年平壤失守。", period="显庆至总章",
    sources=refs("ji"), **{"from": zhi, "to": ji}
))

for pid, keys, figures in [
    (tai, [key for key in event_ids if key != "stele"], [ji, dao, yeon, liang, xu, bian]),
    (zhi, ["stele"], [ji, xu]),
]:
    context = next(row for row in data["reignContexts"] if row["person"] == pid)
    context["events"] = unique(context["events"] + [event_ids[key] for key in keys])
    context["people"] = unique(context["people"] + figures)
    context["sources"] = unique(context["sources"] + refs("t198 samguk life" if pid == tai else "ji beilin"))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
world = next(section for section in profile["sections"] if section["id"] == "tang-world")
addition = "645年唐军攻取辽东等城，却未克安市；668年平壤失守是高宗朝的另一轮战争。同在645年，玄奘自域外归来，先后在长安受迎、在洛阳面见太宗，再回长安组织译场。军队、使者、求法者往来各有目的与条件。"
if addition not in world["text"]:
    world["text"] += "\n\n" + addition
world["sources"] = unique(world["sources"] + refs("annals t198 samguk life"))
profile["sources"] = unique(profile["sources"] + world["sources"])

data["version"] = 199
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
