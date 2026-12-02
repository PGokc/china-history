#!/usr/bin/env python3
"""Connect the regency to the Zhou accession through institutions and material evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (205, 206)

wu, rui, zhong = "t_wuzetian", "t_ruizong", "t_zhongzong"
yi, wcs, xue, li = "t_liuyizhi", "t_wuchengsi", "t_xuehuaiyi", "t_lizhen_yue"
di, pei, chong = "t_direnjie", "t_peiyan", "t_lichong_langye"
hall, script, clouds = "v232_obj_mingtang", "v232_obj_dunhuang_xiaochao", "v232_obj_dayun_commentary"
refs = dict(t203="v231_t203", wuben="v43t_jts6", heirs="v43t_jts7", pei="v231_pei")

def index(key, field="id"):
    return {row[field]: row for row in data[key]}

def put(key, records, identifier, **fields):
    if identifier not in records:
        records[identifier] = {("person" if key == "articles" else "id"): identifier}
        data[key].append(records[identifier])
    records[identifier].update(fields)

def unique(items):
    return list(dict.fromkeys(items))

def evidence(keys):
    return [refs[key] for key in keys.split()]

sources = index("sources")
for key, title, url, note in [
    ("t204", "《资治通鉴》卷二百四·唐纪二十", "https://zh.wikisource.org/wiki/資治通鑑/卷204", "记刘祎之案、博州和豫州起兵、明堂以及武周建立。"),
    ("yi", "《旧唐书》卷八十七·刘祎之与魏玄同", "https://zh.wikisource.org/wiki/舊唐書/卷87", "同卷两传分别记参与编书、归政争议和遭告发后赐死。"),
    ("wuclan", "《旧唐书》卷一八三·武承嗣与薛怀义", "https://zh.wikisource.org/wiki/舊唐書/卷183", "载武承嗣的任职和封爵，也记薛怀义督建工程及参与佛教符命。"),
    ("princes", "《旧唐书》卷七十六·太宗诸子", "https://zh.wikisource.org/wiki/舊唐書/卷76", "载越王李贞和其子李冲的封号、任职、起兵和处分。"),
    ("hall", "洛阳市考古研究院｜明堂天堂遗址", "https://www.lykgyjy.cn/wenwubaohu/663.html", "介绍两处基址和发掘遗存，包括明堂八角夯土台基、柱坑及柱础。"),
    ("script", "国家图书馆古籍与特藏｜敦煌卷子《小钞》", "https://rbook.ncl.edu.tw/NCLSearch/Selection/Details/15", "馆藏说明辨认抄本所留武周新字及抄写讹误，断为九至十世纪写本。"),
    ("clouds", "京都大学人文科学研究所｜《敦煌写本研究年报》", "https://www.zinbun.kyoto-u.ac.jp/~takata/NIANBAO_13.pdf#page=37", "论文对读《大云经》与敦煌所存经疏，列出 S.2658、S.6502 两个抄本编号。"),
]:
    refs[key] = f"v232_{key}"
    put("sources", sources, refs[key], title=title, url=url, note=note)

people = index("people")
for pid, name, call, summary, note, parent, keys in [
    (yi, "刘祎之", "北门学士，参与文书与朝政", "受武后任用，参与684年废立。后来建议太后归政，遭审讯并被赐死。", "与同在这一时期的刘仁轨为两人。", None, "yi t203 t204"),
    (wcs, "武承嗣", "武则天兄子，后封魏王", "临朝时期任官，史书记他组织进奉洛水瑞石。武周建立后获封魏王。", "列传与本纪可核对任官和封爵。祥瑞文字反映政治主张。", None, "wuclan wuben t204"),
    (xue, "薛怀义", "僧人，曾督造洛阳明堂", "原名冯小宝，出家后受武太后任用，主持明堂营建，并参与围绕《大云经》的政治解释。", "督办工程与具体设计、施工分别由不同人承担。", None, "wuclan t204 hall"),
    (chong, "李冲", "唐代琅邪王，越王李贞之子", "任博州刺史，688年先于其他宗室起兵，在退回博州时被杀。", "此人为唐太宗之孙。北魏孝文帝时期也有同名的官员。", li, "princes wuben t204"),
    (li, "李贞", "唐太宗之子，越王", "任豫州刺史，688年响应其子李冲起兵。李冲在博州败亡后，李贞亦败死。", "李冲是唐代琅邪王。北魏孝文帝时期也有同名的李冲。", "t_taizong", "princes wuben t204"),
]:
    put("people", people, pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="唐睿宗初年与武周前后", temple="", reign="", sources=evidence(keys))

rows = [
    ("petition", 685, "垂拱元年二月", "社会", "朝堂登闻鼓与肺石准民申诉",
     "朝廷撤去守护登闻鼓和肺石的人，命御史接收击鼓或立于肺石者的陈状，上报朝廷。",
     "鼓和石是递交申诉的不同入口。次年增设铜匦时，进言者又可直接投递书面奏疏。",
     {rui:"在位时下诏由御史受状", wu:"临朝阶段发布此令"}, "t203", []),
    ("code", 685, "垂拱元年三月", "政治", "朝廷颁发《垂拱格》",
     "朝廷把《垂拱格》颁行各地。格属于唐代法制中的一类，常把可以继续施用的制敕整理为条文。",
     "颁行日期有编年记载，不能由书名判断某一件案子的判法。仍须对照相关敕令和案件史料。",
     {rui:"在位时颁格", wu:"本纪将此格的编颁归于太后"}, "t203 wuben", []),
    ("recommendation", 685, "垂拱元年五月", "社会", "诏准九品以上官员及百姓自荐",
     "朝廷下诏，内外九品以上官员及百姓均可自举。愿意任事者可以自行陈述所长。",
     "自荐提供表达求仕意愿的渠道。诏令没有说递交文书即可授官，也没有取消原有选官办法。",
     {rui:"在位时允许官员和百姓自荐", wu:"临朝阶段颁自举令"}, "t203 wuben", []),
    ("regency", 686, "垂拱二年正月", "政治", "还政诏下，睿宗辞让，太后仍临朝",
     "武太后下诏把政务交还睿宗，李旦辞让。朝廷随后仍由太后临朝称制，《旧唐书》明载议政安排照旧。",
     "诏书、辞让与实际结局须连着读。685—690年间，李旦的皇帝名位并不等于他一直亲自裁决朝政。",
     {rui:"在还政诏后辞让", wu:"发诏后仍临朝称制"}, "t203 wuben heirs", []),
    ("box", 686, "垂拱二年三月", "社会", "朝堂设置铜匦，接收四类书状",
     "铜匦用于收取书面陈述。《通鉴》记有延恩、招谏、伸冤、通玄四类，分别接收求仕献文、议论政事、申诉冤抑和有关灾异及军机的意见。",
     "铜匦扩大书面进言的渠道，也被用于告发。进言得到受理与指控查实属于不同环节。",
     {rui:"在位时设置铜匦", wu:"下令铸匦并设掌匦官"}, "t203 wuben", []),
    ("yi_case", 687, "垂拱三年", "政治", "刘祎之建议归政，后被赐死",
     "刘祎之私下主张政务交还李旦，由贾大隐奏报。刘祎之另遭指控，武太后命王本立推问。刘祎之质疑命令未经过凤阁、鸾台，后被赐死。",
     "《通鉴》记睿宗上疏为他申理。归政意见、未经寻常程序的命令和案中罪名均能见于史料，现存记载不足以核实全部指控。",
     {yi:"提出归政并被赐死", rui:"为刘祎之申理", wu:"命人查问并处分"}, "t204 yi wuben", []),
    ("relief", 688, "垂拱四年春", "经济", "山东、河南饥，朝廷遣官赈给",
     "《旧唐书》本纪记山东、河南缺粮，朝廷命王及善、欧阳通、狄仁杰等前往巡抚赈给。",
     "史书为赈给留下人名和大致范围。唐代所称山东不能直接套用今天的山东省。实际发粮数量和灾区分布需要地方材料。",
     {rui:"在位时遣官察灾", wu:"临朝期间下令赈给", di:"奉命巡抚赈给"}, "wuben t204", []),
    ("hall_start", 688, "垂拱四年二月", "文化", "乾元殿旧址起建明堂",
     "太后命拆洛阳宫乾元殿，在原址起建明堂，任僧人薛怀义督办工程。朝廷此前已多次就明堂的位置和形制发生讨论。",
     "建在宫城内使明堂紧靠朝政活动。原址、具体施工及后世展示建筑要从文献与遗存分别查读。",
     {rui:"在位时营建明堂", wu:"决定营建地点", xue:"受命督办"}, "t204 wuben hall", [hall]),
    ("stone", 688, "垂拱四年春夏", "政治", "洛水瑞石被呈进，太后号其为宝图",
     "《旧唐书》称武承嗣安排把刻字石块报作洛水所得，文字宣扬圣母临人、帝业永昌。太后将其称为宝图。",
     "祥瑞的刻文可用于研究当时的政治表述。《通鉴》与本纪同样把它写成通过人为安排得到呈进的物件。",
     {rui:"在位时有瑞石呈进", wu:"称呈进之石为宝图", wcs:"被史书记为策划呈进者"}, "wuben t204 wuclan", []),
    ("holy_mother", 688, "垂拱四年五月", "政治", "武太后加号圣母神皇",
     "太后在洛水瑞石呈进后加尊号圣母神皇。史籍又在当年冬天另记拜洛水、受天授圣图的礼仪。",
     "圣母神皇是临朝期间的尊号。唐国号仍在使用，690年改国号与尊圣神皇帝另有日期。",
     {rui:"此时仍在唐帝位", wu:"受尊号圣母神皇"}, "wuben t204", []),
    ("bozhou", 688, "垂拱四年八月", "军事", "琅邪王李冲在博州起兵",
     "李冲时任博州刺史，号召其他宗室举兵。他所部未能继续推进，在退回博州时败亡。",
     "史书记几位宗室先有联络，实际响应者有限。李冲本人、其父李贞及随后列入查办的宗室，应按各自行动区分。",
     {rui:"在位时发生博州兵变", wu:"临朝时派军讨伐", chong:"在博州率先举兵", li:"其子在博州起兵，李贞随后响应"}, "t204 princes wuben", []),
    ("yuzhou", 688, "垂拱四年九月", "军事", "越王李贞在豫州举兵后败亡",
     "李贞在豫州响应其子李冲。朝廷命张光辅等率军讨伐，李贞兵败身死，随后宗室案件进一步扩大。",
     "博州和豫州分属两路。后续查办牵涉未出兵的宗室及家属，史书对死法和具体地点的记法有差异。",
     {rui:"在位时发生豫州兵变", wu:"临朝时命将讨伐", li:"在豫州响应后败亡", chong:"在博州先行起兵，其父随后响应"}, "t204 princes wuben", []),
    ("mingtang", 688, "垂拱四年十二月", "文化", "洛阳明堂建成，称万象神宫",
     "明堂在这一年记为完工，名万象神宫。《通鉴》记朝廷宴赐，并让百姓入观。次年正月太后亲自举行祭礼。",
     "遗址保存的是夯土台基、柱坑和柱础。史书记载的上层形制，主要要靠文本对读。",
     {rui:"在位时明堂完工", wu:"临朝时建成并用于礼仪", xue:"以督造获封赏"}, "t204 wuben hall", [hall]),
    ("cost", 688, "垂拱四年冬", "经济", "王求礼上书批评明堂装饰耗费",
     "明堂既成，侍御史王求礼批评装饰奢华，将今建筑与他所理解的古制相比。《通鉴》记太后没有答复。",
     "奏疏记录了当时对营建规模的争论。工程总耗用和各地承担的劳役数量无法由这封奏疏确定。",
     {rui:"在位时发生营建开支争论", wu:"收到涉及明堂营建的奏疏"}, "t204 hall", [hall]),
    ("pledge", 689, "永昌元年正月", "文化", "武太后在明堂举行祭礼",
     "《旧唐书》记武太后亲自享祀明堂，并改元永昌。666年武皇后参加泰山社首祭地时所任是亚献，此时的礼仪与政治处境已有变化。",
     "明堂在神都宫城，封禅的社首山另在泰山一带。地点、仪式和主持者应按两项记录分别理解。",
     {rui:"在位时改元永昌", wu:"在明堂主持祭礼"}, "wuben t204", [hall]),
    ("wei_case", 689, "永昌元年", "社会", "魏玄同遭周兴奏告，后被赐死",
     "周兴奏称魏玄同希望改奉嗣君，武太后命赐死。《通鉴》把指控写作诬告，也记有官员建议魏玄同另行告密以求自辩。",
     "指控可能导致被告失去公开申辩的机会。此事可对照铜匦的伸冤用途，了解进言制度与审案实际之间的距离。",
     {rui:"在位时发生此案", wu:"下令赐死"}, "t204 yi", []),
    ("calendar", 689, "永昌元年十一月", "文化", "改用周正，以原十一月为载初正月",
     "朝廷改变岁首，以原十一月为正月，原十二月为腊月，原正月改称一月，称用周正。",
     "这是旧历月次和岁首的调整。此时以载初纪年，正式改唐为周在次年九月。",
     {rui:"在位时更改岁首", wu:"临朝期间决定改历"}, "t204 wuben", []),
    ("characters", 689, "载初改历之际", "文化", "朝廷颁行新字，武太后用名曌",
     "《通鉴》记宗秦客献天、地等新字，朝廷颁行。武太后采用曌字作名。",
     "有些写本在后世仍保留新字，也有抄手误认的情况。新字可以作为观察写本流传的线索，须和纸张、内容及题记合读。",
     {rui:"在位时颁行新字", wu:"用曌字作为名字"}, "t204 wuben script", [script]),
    ("clouds", 690, "载初年夏秋", "文化", "法明等进经疏，朝廷颁行并置大云寺",
     "僧人法明等进呈以《大云经》阐释太后受命的文书，朝廷颁行并令诸州设置大云寺。",
     "旧史常以《大云经》统称进呈文书。敦煌残卷可帮助辨别原有佛经和当时借经文解释政治的疏文。",
     {rui:"仍在唐帝位时朝廷颁行", wu:"下令颁行并设寺", xue:"本传记其与法明等参与此事"}, "wuben t204 wuclan clouds", [clouds]),
    ("zhou", 690, "天授元年九月", "政治", "改国号为周，武氏即皇帝位",
     "傅游艺等上表请改国号。《通鉴》分记准请、改国号为周与加尊号圣神皇帝。李旦退为皇嗣，皇太子李成器改称皇孙。",
     "684年开始的太后临朝、688年加号圣母神皇、690年改国号属于不同阶段。李旦由唐皇帝改为皇嗣，名位也随之改变。",
     {rui:"由皇帝退为皇嗣", wu:"改国号并即帝位", wcs:"政权改易后获封魏王"}, "t204 wuben heirs wuclan", []),
    ("temples", 690, "天授元年九月", "政治", "神都设武氏七庙，追尊武氏先祖",
     "改国号后，武周朝廷在神都置武氏七庙，追尊武士彟等先祖。同一阶段武承嗣封魏王、武三思封梁王。",
     "立庙和追尊是新政权安排祖先祭祀的举措。给武氏亲属封王并不等于已确定皇位继承人。",
     {wu:"设武氏宗庙并追尊先祖", wcs:"受封魏王"}, "wuben t204 wuclan", []),
]
events = index("events")
ids = {"zhou": "v43t_wuzhou"}
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    event = ids.setdefault(key, f"v232_{key}")
    put("events", events, event, sortYear=year, year=f"{date}（{year}）",
        title=title, body=body, impact=impact, kind="历史事件", category=category,
        people=list(roles), peopleRoles=roles, sources=evidence(keys), objects=objects)

objects = index("objects")
put("objects", objects, hall, title="洛阳宫城明堂遗址", subtitle="万象神宫留下的台基与中心柱坑",
    symbol="building.columns", people=[wu, rui, xue], dynasties=["tang"],
    body="遗址处在宫城中轴\n\n考古调查把明堂基址定位在紫微城核心、应天门北面。遗址所见是八边形夯土台基和承重基础，中央还发现大柱坑以及多块石料拼成的柱础。可以从中心支撑和夯土边界推知平面构成。\n\n文字记下的上部\n\n《资治通鉴》记万象神宫有不同层次和象征安排。现场保留下来的证据主要在下部，展示建筑用于保护和说明遗址。古代上部形制应结合文字和对遗迹的分析来认识。\n\n明堂和天堂\n\n明堂用于祭礼和朝会等活动。邻近的天堂是与佛教造像有关的另一处建筑，两者分别有基址与柱础材料。",
    note="本条对应唐代宫城明堂。汉魏洛阳城礼制建筑遗址在另一处。", sources=evidence("hall t204 wuben"))
put("objects", objects, script, title="敦煌写本《小钞》中的武周新字", subtitle="九至十世纪抄本保存的字形与误抄",
    symbol="doc.text", people=[wu], dynasties=["tang"],
    body="卷子正反面各有什么\n\n馆藏编目将这件卷子断为九至十世纪写本。正面为佛教杂抄，卷背另抄地方官府文书。两面的内容、写法与用途应分别看。\n\n从误认回看旧底本\n\n馆藏说明指出杂抄中保留武周新字，也有把当时新字误认的例子。抄手仍在使用或转录带有旧字形的底本，却可能已不熟悉它们。\n\n什么年代能由字形推知\n\n武周新字有明确颁行的历史背景。单件抄本出现其字形，只能提示文本传承和书写习惯，不能单独断定卷子写于武周。",
    note="这件实物比新字颁行晚，可用来观察新字的流传。", sources=evidence("script t204 wuben"))
put("objects", objects, clouds, title="敦煌写本《大云经疏》", subtitle="佛经、经疏与武周受命说",
    symbol="book.closed", people=[wu, xue], dynasties=["tang"],
    body="经与疏怎样区分\n\n《大云经》有较早的佛经译本。疏是解释经文的书写。690年前后，朝廷所用的解说把经文同武太后受命联系起来。读唐史时可留意书名有时同时指原经和进呈的解说。\n\n敦煌残卷提供另一条线索\n\n研究者以敦煌写本 S.2658、S.6502 互校经疏。可读的文字使人看到作者如何选择、解释原经片段。留存的为抄本与残卷，其抄写过程还需另行考订。\n\n颁行后的制度\n\n本纪还记敕令诸州置大云寺，使讲经活动有了制度依托。经疏所阐释的政治主张、朝廷发出的命令与各地寺院营建留下的证据属于不同材料。",
    note="残卷可核查经疏文本，无法由残存页确定各地讲授情况。", sources=evidence("clouds wuben t204"))

chapters = {
    yi: [
        ("北门学士参与什么", "刘祎之在高宗时受召，入禁中与元万顷等从事编书。本传列出共同编纂的多种作品，也记这一批学士参与文书和政事。北门学士是当时对这些近臣的称呼，具体分工还需看每人的任职和差遣，不能一概视为正式宰相。", "yi", "@v231_shendu code", [wu, rui]),
        ("高宗去世后的选择", "高宗去世后，李显一度继位。684年武太后宣布废黜李显，刘祎之和裴炎等参与执行，随后李旦受立。《通鉴》与刘祎之本传均记这一段经历。刘祎之在废立中的角色，与后来提出应让新君亲政属于两个不同阶段。", "yi t203 heirs", "@v43t_zhongzong_deposed @v231_rui_throne yi_case", [wu, pei, zhong, rui]),
        ("一道处分怎样解释", "685年朝官降任后向宰相陈诉。骞味道说是太后处分，刘祎之说是臣下奏请。史书记太后听说后贬骞味道，升刘祎之。不同回答涉及朝臣如何说明自身与太后的责任，这一事件也给北门学士的文职身份增加了可核查的实任材料。", "t203 yi", "code yi_case", [wu, rui]),
        ("奏报之前是一次私下谈论", "《通鉴》记刘祎之曾私下对贾大隐表示，既然已废旧君、立新君，就应把政务交还李旦。此话由贾大隐奏报。太后早在686年下还政诏，李旦辞让，临朝安排仍旧。比较两件事可看到，宣布还政与实际行使权力之间仍有距离。", "t204 t203 wuben", "regency yi_case", [wu, rui]),
        ("凤阁、鸾台与敕令", "王本立奉命查问时，刘祎之质疑命令未经过凤阁、鸾台。这两个名称是684年官署改名之后的中书省、门下省名称。史书保存了他对程序的异议，也记录了武太后对这句话的反应。另有案中指控见于传记，但无法从这些文字重建全部案情。", "t204 yi", "@v231_shendu yi_case", [wu, rui]),
        ("在位皇帝也曾求情", "据《通鉴》，睿宗曾为刘祎之上疏申理。刘祎之仍被赐死，称赏他临死前文字的郭翰、周思钧也遭外贬。把这件事同684年裴炎因归政争议被处死并读，可以看出不同案件里的直接罪名与朝廷内部意见。", "yi pei t204", "yi_case @v231_pei_death", [rui, pei, wu]),
    ],
    wcs: [
        ("皇后的侄子怎样入仕", "武承嗣为武则天兄子。《旧唐书》传载其承袭周国公，先后任近侍及礼官。家族关系可以说明他进身的一部分条件，朝廷文书与编年还能查到他何时进入政事机构，何时又罢去相职。", "wuclan t203 t204", "@v231_shendu stone", [wu]),
        ("追封本族引起的争论", "武太后临朝时，武承嗣请求追王祖先并立庙，裴炎反对。《通鉴》把这种争执记录在扬州起兵前后。为亡者加爵、为活着的亲属授职，以及后来在神都设七庙，是读武氏家族地位变化时应分别查证的事项。", "t203 pei wuben", "@v231_pei_death temples", [wu, pei]),
        ("瑞石是怎样被记下来的", "本纪与编年都说，武承嗣组织呈进所谓洛水瑞石，刻辞称武太后为圣母并祝帝业永昌。由谁以何种名义呈石、朝廷如何给它命名均有记载。刻辞所说的祥瑞是政治语言，史书并未把它当作可以脱离呈报过程核实的自然现象。", "wuclan wuben t204", "stone holy_mother", [wu, rui]),
        ("圣母神皇和正式封王之间", "688年武太后加号圣母神皇，李旦还在唐朝的帝位。到690年武氏改国号为周，武承嗣才受封魏王。《旧唐书》有时会在前面的叙事中以人物后来所得爵位称呼他，核对授爵应看专门记下的封王年月。", "wuben t204 wuclan", "holy_mother zhou temples", [wu, rui]),
        ("亲王爵并不自动决定储位", "武承嗣后来位至文昌左相，又有人上表请立他为皇太子。诸人的建议和朝廷最终册立分别有记载。他曾是武周的重要亲王，但李旦仍以皇嗣名义出现。理解这些关系，需要同时辨认内廷名位、爵位和实际掌理政务的官职。", "wuclan t204 wuben", "zhou temples", [wu, rui, zhong]),
        ("读家族传时先把名字分开", "武承嗣与武三思同在武氏家族中，前者封魏王，后者封梁王。改朝之际两人都有升迁，但同卷列传并不意味着其任事完全相同。把文昌左相的任命、瑞石呈报、魏王受封和请立为储各自核对，可以追踪武承嗣在新旧政权交接中的具体角色。", "wuclan t204 wuben", "stone zhou temples", [wu, rui]),
    ],
    xue: [
        ("冯小宝与薛怀义指同一个人", "《旧唐书》记他原名冯小宝。出家后以薛怀义之名活动，受到武太后任用。薛姓在他早年和后来的记事之间有所变更。传记中涉及宫廷私事的说法需要审慎阅读，他担任明堂营建使等任命可用本纪、编年相互核查。", "wuclan t204", "hall_start mingtang", [wu]),
        ("在乾元殿旧址督办营建", "688年朝廷拆乾元殿，在原址建明堂。薛怀义受命督办。《通鉴》还记此前的争论涉及明堂应设在宫城内还是城外。督办者的姓名可以查到，发掘出的台基和柱础则能帮助解释工程如何利用宫城的空间。", "t204 hall wuben", "hall_start mingtang", [wu, rui]),
        ("明堂完工后领取封赏", "万象神宫建成后，薛怀义得到武职和爵位。《通鉴》在此之后另记北面建天堂以安置大像。两处建筑的用途与遗存不同。明堂的中心柱坑和夯土台基保存较清楚，天堂另有方形台基等遗存。工程进度不宜合并成同一个开工日。", "t204 hall wuclan", "mingtang pledge", [wu, rui]),
        ("受授军职还能说明什么", "史书还记薛怀义在永昌年间获任出军的统帅。他从僧人、工程差遣到武职和军职的任命都留下了记录。具体的战阵经历和成效不能只看官职与军号来判断，也不应由这些任命反推他曾亲自设计洛阳的建筑。", "t204 wuclan", "mingtang calendar", [wu]),
        ("进呈的是成书已久的佛经吗", "怀义本传把他和法明等同朝廷用《大云经》解释武太后受命相联系。较早底本、进呈的解释与敦煌后存抄本有不同年代。看懂这个差别，便能读出参与者借已有佛经建立新的政治解释，而非把整部经都当作在690年才写成。", "wuclan clouds wuben t204", "clouds zhou", [wu, rui]),
        ("从祭祀场所到寺院布置", "明堂为宫城祭礼和政治活动场所，大云寺则奉令在各州设置。薛怀义在明堂工程与佛教政治解释两方面都见于史料。可从造址和相关写本追查两类材料所记各自的活动，再用任命与赏赐对照他在其中的角色。", "t204 hall clouds wuben", "mingtang pledge clouds", [wu]),
    ],
    li: [
        ("唐太宗之子如何就任地方", "李贞是唐太宗之子，后来封越王。《旧唐书》在太宗诸子传中记其不同封号及赴任州郡。688年事发时他任豫州刺史。下诏召宗室入朝时，有些人正在州郡任事，必须在朝廷召命与本地职责之间作出选择。了解他既有宗室爵号又有地方任事，可以帮助读到朝廷征召诸王和各地起兵之间的关系。", "princes t204", "yuzhou", ["t_taizong", rui]),
        ("其子李冲在博州先发", "李贞之子李冲封琅邪王，当时正在博州任职。史书记多位宗室原有联络，约定尚未形成一致行动时，李冲先行起兵。父子身在不同州，并非由李贞在豫州发出第一道起兵命令。", "princes t204 wuben", "bozhou yuzhou", [wu, rui, chong]),
        ("宗室对召见心存疑惧", "《通鉴》将诸王联络同明堂礼仪、召宗室朝见等背景相连，也记有人伪托皇帝文书号召起兵。太后的公开命令、宗室对命令的解释和用于号召的文书必须分开辨认。不能据起兵一方所称，认定李旦曾亲自授意。", "t204 princes", "hall_start bozhou yuzhou", [rui, wu]),
        ("从博州败讯到豫州败亡", "李冲在博州起兵未久即败亡，李贞却已在豫州举兵。朝廷另派军队往豫州，越王所部也很快失败。两路的起事日期、官署和调兵记载各有差别。旧书本纪与宗室传对父子身死的叙法亦不尽相同。", "t204 wuben princes", "bozhou yuzhou", [wu, rui]),
        ("列入案件的人并非都出兵", "当时还有韩王元嘉、鲁王灵夔、纪王慎等卷入查办。纪王慎传说他没有答应同谋，仍遭下狱外徙。既有实际出兵，也有查办范围扩大后的波及。按个人记录阅读，可以区分起兵者、被认为同谋者及受牵连的家属。", "princes t204 wuben", "yuzhou zhou", [wu, rui]),
        ("唐国号在当时没有立即改变", "两路兵败在688年，李旦当时还在帝位。当年太后已经有圣母神皇之号，也在洛阳宫城营建明堂。正式改国号发生于690年。把李贞的结局放在这两个节点之间，有助于理解宗室对前景的疑惧与制度改变的先后。", "wuben t204 heirs", "holy_mother yuzhou zhou", [wu, rui]),
    ],
    chong: [
        ("琅邪王与越王的亲属关系", "李冲是越王李贞之子、唐太宗之孙。《旧唐书》把他的事迹附在越王传后。他先受封为王，后来任博州刺史。此处的博州是他举兵前任事的地方。父子分任地方，也使两人响应的时间和各自管辖的军民不同。", "princes t204", "bozhou yuzhou", [li, "t_taizong"]),
        ("诸王怎样理解入朝命令", "《通鉴》将宗室联络同被召往神都参加朝仪相联系。不同宗室之间流传着对朝廷行动的猜测，并有人以皇帝文书的名义劝诸王出兵。这里需要把史书记载的伪托文书与朝廷正式命令分开，李旦没有留下同意起兵的可靠材料。", "t204 princes", "bozhou yuzhou hall_start", [rui, li]),
        ("博州先于豫州举兵", "688年八月，李冲在博州召集部众。按照编年记载，若干宗室此前虽有联络，尚未定好同时出兵。李冲率先行动后，越王李贞才在豫州回应。两处官署、出兵时间和处置分别有记载，可以从两个事件入口对读。", "t204 wuben princes", "bozhou yuzhou", [li, wu]),
        ("当地官员与王的动员并不一致", "李冲起兵后，试图将部众带出博州。周边县官有人拒绝奉从并向其他州求援，李冲所部内部也出现反对意见。《通鉴》据此记其动员迅速瓦解。具体兵数主要来自旧史，很难找到独立的名册检验。", "t204 princes", "bozhou", [rui, li]),
        ("败亡与后续查办有先后", "李冲逃回博州时被杀，武太后随后派来的将领抵达当地，相关官吏和民户受到波及。豫州的李贞另有交战及败亡经过。朝廷之后又以通谋等罪名处置一些宗室。应分别观察作战期间的决定与胜负确定后的追查。", "t204 wuben princes", "bozhou yuzhou", [li, wu]),
        ("两位李冲应按朝代辨认", "唐代李冲是琅邪王，活跃在太后临朝时期。北魏也有一位李冲，参与孝文帝时期的制度改革。读唐代父子的材料时，可以用越王、博州、垂拱四年等线索核对人物。唐史随后写的删改宗室属籍属于惩处，与两人本来的世系相区别。", "princes wuben t204", "bozhou yuzhou", [li, rui, "ns_li_chong"]),
    ],
    wu: [
        ("明堂、岁首与皇帝尊号", "临朝阶段，太后在洛阳宫城营明堂，又在神宫举行祭礼。永昌年间改岁首，颁行新字。此前她已受圣母神皇之号，直到690年改国号后才加号圣神皇帝。把称号、历制、宫城礼仪各按时间观察，可以看清权力逐步变化。", "wuben t204 hall script", "holy_mother mingtang pledge calendar characters zhou", [rui, wcs, xue]),
        ("铜匦里既能进言也能告发", "685年鼓和肺石申诉由御史受状。次年新设铜匦，从求仕、招谏到伸冤等均有入口。铜匦也可能被用于指控他人。判断制度如何运作，需要同时看它准许怎样进言，以及权力如何查办被告，而不能单用设匦诏令概括后果。", "t203 t204 wuben", "petition box yi_case wei_case", [rui, yi]),
    ],
    rui: [
        ("686年还政诏后的结果", "武太后曾下诏还政，睿宗辞让后仍由太后裁决。刘祎之翌年提出归政，也在查问后被赐死。大臣意见、睿宗的正式名位和实际决策安排各有史料，可以具体辨认临朝的持续方式。", "t203 t204 wuben heirs", "regency yi_case", [wu, yi]),
        ("从皇帝改为皇嗣", "690年朝廷改唐为周。李旦原是684年受立的唐帝，随后改称皇嗣，原太子改为皇孙。此处是另立国号及调整皇室名位，时间上与686年辞让还政不同。和710年复位也应分别阅读。", "t204 wuben heirs", "regency zhou temples", [wu, wcs]),
    ],
    di: [
        ("在受命治狱之前也曾巡抚赈给", "688年山东、河南饥荒，《旧唐书》记狄仁杰和王及善、欧阳通同被遣往巡抚赈给。该条留下受命时间和参与者。与狄仁杰后来的审狱、任相经历对读，可以看到他曾承办的地方民政。", "wuben", "relief", [wu, rui]),
    ],
}

articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v232_" not in part["id"]]
    for number, (title, body, keys, related, figures) in enumerate(parts, 1):
        links = [event[1:] if event.startswith("@") else ids[event] for event in related.split()]
        article["sections"].append(dict(id=f"{pid}_v232_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=links, sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "垂拱至天授初"
associations = [
    (rui, yi, "曾为其申理的朝臣", "被建议亲政的睿宗", "刘祎之曾参与拥立，后主张还政，睿宗在案中为他上疏。", "t204 yi"),
    (rui, chong, "在其第一次在位时举兵的琅邪王", "博州起兵之际在位的唐帝", "李冲任博州刺史，先于其父李贞起兵。", "t204 princes"),
    (rui, li, "临朝阶段举兵的宗室长辈", "越王起兵时在位的唐帝", "李贞是太宗之子，688年响应李冲于豫州起兵。", "princes t204"),
    (rui, wcs, "临朝阶段任官的武氏近亲", "武周建立前在位的唐帝", "武承嗣组织呈进瑞石，并在改国号后封魏王。", "wuclan wuben t204"),
    (rui, xue, "在其第一次在位时督建明堂的僧人", "明堂完工时在位的唐帝", "明堂在688年完工，武太后实际裁决政务。", "t204 wuben hall"),
    (wu, wcs, "受任官并封魏王的侄子", "任用他的姑母", "武承嗣为武元爽之子。", "wuclan wuben"),
    (wu, xue, "受命督办明堂的僧人", "下令在乾元殿旧址建明堂的太后", "薛怀义还参与围绕《大云经》的政治解释。", "wuclan t204 wuben"),
    (wu, yi, "先受任用、后因案被赐死的朝臣", "曾召他参与编书、后来下令赐死的太后", "刘祎之曾私议还政，并对查问命令提出异议。", "yi t204"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)
for child, father, note in [(li, "t_taizong", "越王李贞是唐太宗之子。"),
                            (chong, li, "琅邪王李冲是越王李贞之子。")]:
    if not any(row["from"] == child and row["to"] == father and row["kind"] == "father"
               for row in data["familyLinks"]):
        data["familyLinks"].append({"from": child, "to": father, "kind": "father",
                                    "note": note, "sources": evidence("princes")})

contexts = index("reignContexts", "person")
for pid, figures, event_keys, keys in [
    (rui, [yi, li, chong, wcs, xue], [key for key, *_ in rows if key != "temples"], "t203 t204 wuben yi hall script"),
    (wu, [wcs, xue], ["zhou", "temples"], "t204 wuben wuclan clouds"),
]:
    context = contexts[pid]
    context["events"] = unique(context["events"] + [ids[key] for key in event_keys])
    context["people"] = unique(context["people"] + figures)
    context["sources"] = unique(context["sources"] + evidence(keys))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(row for row in profile["sections"] if row["id"] == "tang-wuzhou")
addition = "武太后临朝时，朝堂铜匦接收求仕、谏言和申诉，也出现由递告引发的案件。688年太后加号圣母神皇，洛阳宫城明堂建成。此后朝廷更改岁首、颁行新字。到690年，李旦由皇帝退为皇嗣，武氏改国号为周。阅读史书时，可以将官署、礼仪称号与正式国号分别按年看。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section.get("sources", []) + evidence("t203 t204 wuben hall script"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 206
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
