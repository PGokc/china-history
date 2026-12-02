#!/usr/bin/env python3
"""Connect Zhenguan settlement policy, the Jiucheng inscription and Tuyuhun succession."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (195, 196)

tai, gao, wei, jing = "t_taizong", "t_gaozu", "t_weizheng", "t_lijing"
empress, jieli, dai = "t_changsun_empress", "t_jieliqaghan", "t_daizhou"
ou, cheng, shun = "t_ouyangxun", "t_lichengqian", "t_murongshun"
rubbing, palace = "v222_obj_jiucheng", "v215_obj_renshou"

new_sources = {
    "t194": ("《资治通鉴》卷一百九十四·唐纪十", "https://zh.wikisource.org/wiki/資治通鑑/卷194", "贞观六年至九年的封禅之议、焉耆通道、巡察与吐谷浑战事。"),
    "tuyuhun": ("《旧唐书》卷一九八·吐谷浑传", "https://zh.wikisource.org/wiki/舊唐書/卷198#吐谷渾", "吐谷浑的地理与生计、伏允和慕容顺事迹及唐封顺诏书。"),
    "ou": ("《旧唐书》卷一八九上·欧阳询传", "https://zh.wikisource.org/wiki/舊唐書/卷189上#歐陽詢", "欧阳询的隋唐仕历、类书编纂、书名与弘文馆任职。"),
    "lei": ("欧阳询《艺文类聚序》", "https://zh.wikisource.org/zh-hans/藝文類聚", "可核对类书如何按事类组织文献，并将相关诗文附于其后。"),
    "cheng": ("《旧唐书》卷七十六·恒山王承乾传", "https://zh.wikisource.org/wiki/舊唐書/卷76#恆山王承乾", "可核对立储、监国、东宫属官进谏以及被废后的处置。"),
    "teacher": ("《旧唐书》卷六十二·李纲传", "https://zh.wikisource.org/wiki/舊唐書/卷62#李綱", "载李纲历任太子属官，以及在太宗朝辅导李承乾的情形。"),
    "dpm": ("故宫博物院｜宋拓唐九成宫醴泉铭", "https://www.dpm.org.cn/collection/impres/234546.html", "馆藏号新00044517。可辨北宋拓本与唐碑；其释文说明一处作贞观七年，出泉系年可依拓本正文校为六年。"),
    "npm": ("台北故宫博物院｜《九成宫醴泉铭》册", "https://digitalarchive.npm.gov.tw/Collection/Detail/1999?dep=P", "故帖000075，藏品页附释文、题跋和图像。配图为首开低阶图像（CC0）。"),
    "inscription": ("魏徵《九成宫醴泉碑铭》", "https://zh.wikisource.org/wiki/九成宮醴泉碑銘", "碑文记贞观六年四月太宗与皇后游观发现泉水，后段将出泉解释为祥瑞，并申戒满之意。"),
}
sources = {key: f"v222_{key}" for key in new_sources}
data["sources"] = [entry for entry in data["sources"] if entry["id"] not in sources.values()]
data["sources"].extend(
    dict(id=sources[key], title=title, url=url, note=note)
    for key, (title, url, note) in new_sources.items()
)
sources.update(t192="v221_t192", t193="v221_t193", turk="v221_turk", annals="v43t_jts2",
               late="v43t_jts3", jing="v219_jing", wei="v43t_jts71", empress="v60_jts51",
               arch="v215_arch", law="v43t_jts50", fiscal="v43t_jts48", dai="v221_wang_dai")

def refs(keys):
    return [sources[key] for key in keys.split()]

def unique(items):
    return list(dict.fromkeys(items))

people = {person["id"]: person for person in data["people"]}
for pid, name, call, era, summary, note, parent, evidence in [
    (ou, "欧阳询", "弘文馆学士", "陈、隋至初唐", "参与编纂《艺文类聚》，贞观年间任弘文馆学士，奉敕为《九成宫醴泉铭》书丹。", "后世所称欧体是书法史上的归纳；具体作品应区分原石、拓本、翻刻与临写。", None, "ou lei npm"),
    (cheng, "李承乾", "唐太宗长子", "武德至贞观", "626年被立为皇太子，太宗守丧及出行时在东宫听断政事，643年因案被废。", "长孙皇后所生。储君监国、支持者的活动与失位是三个阶段。", tai, "cheng empress t192 t194"),
    (shun, "慕容顺", "吐谷浑可汗", "隋大业至唐贞观", "伏允嫡子，曾在隋廷为侍子。635年请降并受唐册封，同年被部下所杀。", "唐授西平郡王及可汗名号；此事反映唐与吐谷浑之间的关系变化。", None, "tuyuhun t194"),
]:
    if pid not in people:
        people[pid] = dict(id=pid)
        data["people"].append(people[pid])
    people[pid].update(name=name, call=call, era=era, temple="", reign="", kind="人物",
                       summary=summary, note=note, parent=parent, dynasty="tang", sources=refs(evidence))

events = {event["id"]: event for event in data["events"]}
rows = [
    ("crown_son", 626, "武德九年十月（626）", "政治", "李承乾被立为太子",
     "李世民八月即位后，十月立中山王李承乾为太子。李承乾是太宗与长孙皇后的长子，当时年少。",
     "六月李世民受立为高祖的太子，十月李承乾受立为太宗的太子。同一年两次立储，所继承的皇位不同。",
     {tai: "立李承乾为太子", cheng: "由中山王立为皇太子", empress: "太子的生母"}, "t192 annals cheng empress"),
    ("title", 630, "贞观四年三月（630）", "政治", "西北君长请称唐太宗为天可汗",
     "唐大败颉利所部后，《通鉴》记有君长到朝廷请唐太宗称天可汗。此后唐廷发给西北君长的文书，有用此称号者。",
     "同一位君主在不同政治关系中使用不同名号。称号的传播与部落归附、官署设置要分别考察，不能由名称画出一条固定边界。",
     {tai: "受天可汗称号"}, "t193 annals"),
    ("settlement", 630, "贞观四年春夏（630）", "社会", "唐廷议定东突厥部众的安置",
     "东突厥败后，一部分部众投向薛延陀或西域，一部分归唐。温彦博建议保全部落，安置在边塞；魏徵主张遣还故地，反对内徙。太宗采纳温彦博的建议，并在相关地区置都督府。",
     "战败后的去向各异。唐廷既要给归附者生计，又希望他们成为边防力量，如何保留原有部落组织是争论的核心。",
     {tai: "采用温彦博的方案", wei: "主张遣还故地", jieli: "其旧部有一部分受安置"}, "t193 turk"),
    ("ransom", 631, "贞观五年五月（631年奏报）", "社会", "赎回滞留在突厥的隋末流散者",
     "隋末一些人口流散在突厥。东突厥败后，太宗遣使携金帛赎回。贞观五年五月，有司奏报赎回人数。",
     "626年会盟后的归还被掳者是另一次交涉。631年的奏报涉及隋末流散者，史书记有数目，缺少名籍可逐人核对。",
     {tai: "遣使持金帛赎回流散者"}, "t193 annals"),
    ("three_reviews", 631, "贞观五年（631年系年）", "政治", "张蕴古案后，下令死刑三覆奏",
     "大理丞张蕴古审理李好德案，被御史奏称徇私，太宗一怒之下下令处死，随后悔悟。诏书规定，即使奉命立即处决，也要复奏三次再行刑。",
     "反复奏报给纠正成命留下时间。朝廷后来又调整京城与外地覆奏次数，具体规定应按年代区分。",
     {tai: "处决张蕴古后下诏增设复奏"}, "t193 law"),
    ("palace", 631, "贞观五年九月（631）", "经济", "修隋仁寿宫，改名九成宫",
     "《通鉴》记太宗修仁寿宫并改名九成宫。同一段也记戴胄就洛阳宫修造提出异议，指出战后户口衰弱、府库难以承受持续营建。",
     "隋唐叠筑的殿基、魏徵关于改修的铭文和戴胄针对另一宫殿的奏言，分别记录工程遗存、宫廷表述与赋役压力。",
     {tai: "修仁寿宫并改名", dai: "就洛阳宫修造提出异议"}, "t193 arch inscription dai"),
    ("rites", 632, "贞观六年（632）", "经济", "魏徵以户口和仓储反对封禅",
     "群臣再请封禅，魏徵指出隋末战争后户口尚未恢复、仓廪未足，御驾、随从及赏赐皆需地方供应。河南、河北数州后来发生水灾，封禅之议搁置。",
     "一项礼仪牵涉沿途粮草、接待和差役。魏徵的理由留下了治世叙述之外关于地区恢复程度的判断。",
     {tai: "参与封禅之议", wei: "以供顿费役劝止"}, "t194 wei"),
    ("stele", 632, "贞观六年（632）", "文化", "《九成宫醴泉铭》刻石",
     "碑文记四月太宗与皇后游观九成宫时发现泉水，引流成渠。魏徵奉敕撰文，以泉为瑞，又提醒居位者戒盈。欧阳询奉敕书写，碑额用篆书，正文为楷书。",
     "铭文可用来读宫廷如何描述旧宫改修和节俭。这里的祥瑞是唐人的政治解释。要看具体字形，可对照原碑的早期拓本与后代翻刻拓本。",
     {tai: "赴九成宫避暑", empress: "碑文所记同游的中宫", wei: "奉敕撰铭", ou: "奉敕书丹"}, "inscription npm dpm"),
    ("yanqi", 632, "贞观六年七月（632）", "经济", "焉耆请复开碛路，高昌出兵",
     "焉耆使者请求恢复直通唐的沙碛旧道。该道隋末闭塞，来往改经高昌。唐同意后，高昌发兵袭击焉耆。",
     "交通路线改变会影响沿路城国与使者、商队的关系。史籍能确认复开道路的请求和高昌的军事反应，未提供各段通行量。",
     {tai: "允焉耆复通旧路"}, "t194 tuyuhun"),
    ("inspect", 634, "贞观八年正月（634）", "政治", "分遣使者察地方吏治与民间疾苦",
     "太宗遣李靖、萧瑀等十三人分赴各地。任务包括考察长吏、访问民间疾苦、赈济贫乏，以及访求未获任用的人才。",
     "这是一项把监察与赈恤放在一起的巡行任务。使者能把地方情形带回朝廷，巡察诏令本身不能覆盖所有基层事务。",
     {tai: "分遣巡察使", jing: "出使巡察的官员之一"}, "t194 annals"),
    ("tuyuhun_war", 635, "贞观八年末—九年（634—635）", "军事", "李靖督诸军进击吐谷浑",
     "634年唐、吐谷浑交涉未果，段志玄等先出兵。年底唐再以李靖统诸军，次年在库山等地作战后分南北道深入。史籍记驻军与行军中缺水草、遇霜雪，补给十分困难。",
     "从一轮边地出兵到多路进军，唐方调动的范围扩大。各路战功在本传与编年史中的分配有所不同，应对照阅读。",
     {tai: "任命李靖总领诸军", jing: "督诸军进击吐谷浑", shun: "战后请降的伏允之子"}, "t194 tuyuhun jing annals"),
    ("tuyuhun_succession", 635, "贞观九年五月至冬（635）", "政治", "唐册慕容顺为可汗，吐谷浑再换首领",
     "唐军进逼后，慕容顺杀天柱王并率众请降。伏允逃亡后身死。唐封慕容顺为西平郡王和可汗，命李大亮留兵支援。慕容顺很快被部下所杀，其子诺曷钵继立。",
     "这是册封和留军声援之下的政权续立。关于伏允死亡，《通鉴》说被左右所杀，《旧唐书》说自缢，此处保留两说。",
     {tai: "对慕容顺授爵册命", shun: "受册后不久被杀"}, "t194 tuyuhun"),
    ("estate", 635, "贞观九年三月（635）", "经济", "诏将民户资产分等由三等改为九等",
     "贞观九年诏称原按资产将民户分为三等未够详尽，命改分为九等。官府借户等区分财产状况，为赋役、征纳等提供依据。",
     "户等依据是资产，与户籍所登记的年龄、丁口不能直接等同。诏书可核对分等变化，具体评估和各地负担仍需地方材料。",
     {tai: "诏改民户资产分等"}, "t194 fiscal"),
    ("regency", 635, "贞观九年五月至六月（635）", "政治", "高祖去世，承乾在东宫处理庶政",
     "李渊去世后，太宗暂未接受群臣请他处理军国事务的建议，并命太子李承乾在东宫听断。六月太宗允复听政，部分日常事务仍交太子。",
     "守丧中分理政务使储君获得办理事务的机会。太宗复听政与太子保留部分职务可以同时发生。",
     {tai: "守丧时命太子处理庶政", gao: "去世的太上皇", cheng: "在东宫听断"}, "t194 annals cheng"),
]
event_ids = {key: "v222_" + key for key, *_ in rows}
for key, year, label, category, title, body, impact, roles, evidence in rows:
    eid = event_ids[key]
    if eid not in events:
        events[eid] = dict(id=eid, kind="历史事件")
        data["events"].append(events[eid])
    events[eid].update(title=title, year=label, sortYear=year, category=category, body=body,
                       impact=impact, people=list(roles), peopleRoles=roles, sources=refs(evidence))
events[event_ids["stele"]]["objects"] = [rubbing, palace]
events[event_ids["palace"]]["objects"] = [palace, rubbing]
school = events["v221_school"]
school["people"] = unique(school["people"] + [ou])
school["peopleRoles"][ou] = "任弘文馆学士"
school["sources"] = unique(school["sources"] + refs("ou"))

readings = {
    tai: [
        ("天可汗称号与安置降众是两件事", "630年唐军击败东突厥，西北部分君长请李世民称天可汗。与此同时，不同部众选择向北、西迁或归唐。唐廷讨论归附者的住地及原有组织能否保留，最后采用温彦博的建议，沿边安置并设都督府。称号用于与君长往来，安置则涉及成群的人如何生活和受谁管辖。次年另有赎回隋末流散者的官府奏报。", "t193 turk annals", "title settlement ransom", [wei, jieli]),
        ("九成宫的铭文与封禅的费用", "太宗修隋代仁寿宫，改名九成宫。次年魏徵奉敕作铭，把旧宫整修、发现泉水与戒盈写在一起。也是这一年，魏徵以战后户口、仓储和供顿尚难负担为由，反对举行封禅。把铭文和议政记载并读，可看到宫廷如何以节俭自许，也能具体追问什么样的工程和仪式会消耗地方粮草与劳力。", "t193 t194 inscription npm", "palace stele rites", [wei, ou, dai]),
        ("西边战事之后仍要处理继承", "634年唐与吐谷浑先有交涉、继有出兵。李靖次年率诸军深入后，慕容顺杀天柱王、率众请降。唐授他可汗之号，又令李大亮留兵声援，仍未能阻止慕容顺被杀。伏允、慕容顺、诺曷钵在很短时间内接连更替，用一场战役的起止无法交代青海一带接下来由谁统治。", "t194 tuyuhun jing", "tuyuhun_war tuyuhun_succession", [jing, shun]),
    ],
    wei: [
        ("对边部去向，与温彦博意见不同", "唐军击败颉利以后，温彦博希望让归唐者保留部落组织，居塞下，作为守边力量。魏徵主张让他们返回原住地，反对将其留在唐境。朝廷最后采用温彦博的方案，同时授若干部落首领官爵。史书详载在朝大臣的利害判断，对于迁居者如何看待这几种方案，留存的直接声音很少。", "turk t193", "settlement", [tai, jieli]),
        ("宫廷颂文也能留下劝戒", "贞观六年魏徵奉敕撰《九成宫醴泉铭》，该文称旧宫可以因地修补，也用祥瑞语言赞颂太宗。文章最后从赞颂转入告诫，提醒处在尊位更需谨慎。同年他就封禅指出百姓和仓储的负担。这两件事留下不同场合的文字：一是奉命铭刻，一是就将要办理的活动作具体劝议。", "inscription npm t194 wei", "stele rites", [tai, ou]),
    ],
    jing: [
        ("从630年北征转到635年西征", "李靖630年攻东突厥，634年又与萧瑀等奉命分行地方。年末朝廷命他统诸军讨吐谷浑。第二年在库山等地交战后分南北道前进，艰难之处也在水草、霜雪与粮食。两场战争发生在不同方向，李靖的任事之间还有巡察，足以分辨传记里的数次差遣。", "t193 t194 jing tuyuhun", "inspect tuyuhun_war @v43t_eastturk", [tai, jieli, shun]),
        ("战胜后，续立可汗由朝廷决定", "唐军进展使伏允失势，慕容顺利用国内矛盾杀天柱王，请降后受封。李靖上报战果，唐廷决定延续吐谷浑的统治谱系，并由李大亮留兵支援新可汗。军队的报告、朝廷的册命和部众是否接受新领袖，各有不同的结果，慕容顺的迅速遇害尤其说明了这一点。", "t194 tuyuhun jing", "tuyuhun_war tuyuhun_succession", [tai, shun]),
    ],
    gao: [
        ("635年去世，东宫再次承担政务", "唐高祖退位以后以太上皇身份生活。贞观九年五月，李渊在垂拱殿去世。李世民在守丧期间令李承乾于东宫处理庶政，六月才同意复听政，部分日常事务仍留给太子。626年高祖传位、新君登基，与635年高祖去世、储君暂时参与政务，涉及两次不同的权力安排。", "t194 annals cheng", "regency @v220_abdication", [tai, cheng]),
    ],
    empress: [
        ("《醴泉铭》里的中宫", "贞观六年铭文记皇帝与中宫在九成宫游观时发现水源。长孙皇后是当时的中宫，也是李承乾的生母。铭文对同行和出泉的记录可与太宗朝宫廷活动并读，后文把出泉解释为祥瑞，则是唐人借自然景象表达政治评价的写法。读拓本还应分辨唐代的碑文与后来的摹拓年代。", "empress inscription npm", "stele crown_son", [tai, cheng, wei]),
    ],
    ou: [
        ("从陈末家变到隋代太常博士", "欧阳询是南朝陈大司空欧阳頠之孙，父亲欧阳纥获罪后，他由与父亲有旧的江总收养。列传记他在隋朝曾任太常博士，唐建国后又历任给事中等职。成年后在朝廷经手的工作包括典籍与书写，他的名声虽以后世碑帖最显，官职却提供了认识其职业生活的另一条线索。", "ou", "@v221_school", [gao]),
        ("《艺文类聚》怎样把旧书材料重新编排", "唐高祖朝，欧阳询与裴矩、陈叔达等奉敕编纂《艺文类聚》。欧阳询在序中谈到，单收文章和只记典故都不便同读，于是按主题排列材料，把相关赋、诗等作品附在其后。今日还可以用此书寻找早期作品的片段，但读到的是经过摘引的材料，仍应留意原书上下文有多少保存下来。", "ou lei", "@v221_school", [gao, "sui_peiju"]),
        ("弘文馆学士不只承担书写", "太宗即位后在弘文殿旁置馆，选欧阳询、虞世南等以本官兼学士。诸人轮流宿直，有机会参加在内殿进行的讲论。馆内藏书与讲议相连，也有面向高官子弟的教育职能。欧阳询的学士经历和他奉敕书碑相隔数年，各自可以看到唐廷何时因典籍、何时因文字形制用人。", "ou t192", "@v221_school stele", [tai]),
        ("谁写文章，谁把文章写到碑上", "贞观六年，魏徵为九成宫出泉撰铭，欧阳询奉敕书丹，即书写供刻石的字样。拓本开头可辨撰文者衔名，文末列书写者。正文是楷书，碑额为篆书。把碑的文字内容与书体分别观察，能从同一件遗珍同时认识官员如何用文字劝戒，以及公家碑刻如何由几种工作完成。", "inscription npm dpm ou", "stele palace", [wei, tai]),
        ("从碑石到纸，用拓本认识传写", "碑刻长期传拓会有损泐，后人也曾依旧本再刻。故宫博物院藏有北宋拓本，台北故宫所藏另一册可见翻刻本的传写。比较版本时，可留意字在版面上的位置、笔画完整程度与拓边。看到相近的字形，并不能立刻断定是同一块石头在同一时期拓出。", "npm dpm", "stele", [wei]),
    ],
    cheng: [
        ("626年十月，被立为太宗的太子", "李承乾是唐太宗与长孙皇后的长子。列传记他在武德年间先后受封恒山王、中山王。父亲于626年八月登基，他在十月被立为太子。那年六月刚刚经历高祖改立李世民的事变。两次立储容易因年代相同而混合，前者连接高祖和太宗，后者开启太宗本人的东宫安排。", "t192 annals cheng empress", "crown_son @v220_crown", [tai, empress, gao]),
        ("东宫官员如何陪他习政", "贞观四年，李纲任太子少师，年龄已高，太宗准其乘步舆出入。李承乾在殿上礼见李纲，听讲君臣父子和日常礼节。《旧唐书》还记承乾亲自处理政务时，房玄龄、王珪与李纲可在座。东宫的课程连着政务实践，参与者也有不同官职与经历。", "teacher cheng", "crown_son regency", [tai, "t_fangxuanling", "t_wanggui"]),
        ("高祖去世后，在东宫听断", "635年李渊去世，李世民守丧，命李承乾在东宫处理庶政。群臣再次请太宗听政后，仍有细务交太子办理。列传记后来太宗外出也常令承乾居守监国。临时主持事务使储君熟悉官员与政务，同时仍需要分清哪些事由太子办理、哪些事由皇帝决定。", "t194 cheng annals", "regency", [gao, tai]),
        ("储位之争扩大后，朝廷审理东宫案", "年长以后，李承乾和魏王李泰各自聚集支持者。列传记于志宁、孔颖达等人先后劝诫承乾，贞观十七年又因纥干承基告发，朝廷命长孙无忌、房玄龄等参鞫，承乾最终被废并徙黔州。有关宫中私生活的描写来自后修正史，辨认此案首先应核对告发、审理与后续人事处置。", "cheng late", "crown_son regency", [tai, "t_zhangsunwuji", "t_fangxuanling"]),
        ("监国经历与后来失位须分别阅读", "李承乾任储君多年，父亲在635年的授权可从诏令层面核对，643年废为庶人也有列传与本纪互证。他在徙所去世，史书称以国公礼葬。用后来的结局回看早年，容易压缩他曾处理政务的经历；顺着封王、立储、居守、审案和废黜的次序读，更容易看清东宫究竟何时有什么权限。", "cheng late t194", "crown_son regency", [tai, empress]),
    ],
    shun: [
        ("隋朝侍子的身份牵连继承", "慕容顺是吐谷浑可汗伏允的嫡子，也是隋氏的外甥。隋朝进兵吐谷浑前后，他长期作为侍子留在隋境。《旧唐书》记隋廷一度想送顺回去统领余众，旋即召回；其父后来另立太子。可汗之子的来去同时受两方决定，长期留在外边也影响了他在本国的继承地位。", "tuyuhun", "@v50s_tuyuhun tuyuhun_succession", [gao]),
        ("从江都到长安，再返吐谷浑", "唐高祖即位后，慕容顺从江都来到长安。当时李轨占据河西，唐与伏允交涉，希望其出兵对付李轨，并以遣还慕容顺为条件。伏允与李轨在库门交兵，双方各自退去。此后伏允又多次遣使求其归还，唐最后遣顺返回。慕容顺的行程连接了隋唐朝廷交替、河西战局与草原一方的储位问题。", "tuyuhun", "tuyuhun_war", [gao]),
        ("唐军进逼后，慕容顺利用内部矛盾", "唐军深入以后，伏允所部遭到冲击。慕容顺利用部众对天柱王的怨恨，杀天柱王并向唐请降。伏允逃亡后身死，关于其死因《旧唐书》和《通鉴》叙述不同。慕容顺出面交涉的原因既有眼前战况，也与此前长期未能取得继承地位有关。", "t194 tuyuhun", "tuyuhun_war tuyuhun_succession", [tai, jing]),
        ("册封、声援和实际掌权", "唐授顺西平郡王与可汗名号，决定保存吐谷浑政权的延续，又因担心他控制不了局势，令李大亮留军声援。诏书向外公布授官与册封，史书则记当地有人不服。将唐朝文书和顺在当地的短暂统治分开，可以看出此时新可汗仍要取得部众支持。", "t194 tuyuhun", "tuyuhun_succession", [tai, jing]),
        ("儿子诺曷钵接续汗位", "慕容顺在受封当年即被部下所杀，燕王诺曷钵继立。诺曷钵年少，大臣争权，唐廷再命侯君集等准备援助并先遣使劝谕。635年唐军的胜利改变了力量对比，却留下了如何维持新可汗地位的问题，唐与吐谷浑此后的互动也要接着这次继承看。", "t194 tuyuhun", "tuyuhun_succession", [tai]),
    ],
}

articles = {article["person"]: article for article in data["articles"]}
for pid, entries in readings.items():
    if pid not in articles:
        articles[pid] = dict(person=pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
        data["articles"].append(articles[pid])
    article = articles[pid]
    additions = [
        dict(id=f"{pid}_v222_{index}", title=title, text=body, kind="史实与解读", sources=refs(evidence),
             events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()], people=related)
        for index, (title, body, evidence, linked, related) in enumerate(entries, 1)
    ]
    article["sections"] = [section for section in article["sections"] if "_v222_" not in section["id"]] + additions
    article["sources"] = unique(source for section in article["sections"] for source in section["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

relationships = {
    ou: ("奉敕书碑的学士", "任用他的皇帝", "任弘文馆学士，632年书《九成宫醴泉铭》。", "ou dpm npm"),
    cheng: ("在东宫听断的长子", "授他处理庶政的父亲", "626年立为太子，635年守丧期间受命处理庶政。", "cheng t192 t194"),
    shun: ("受唐册封的吐谷浑可汗", "授爵册命的唐代皇帝", "635年受封为西平郡王、可汗，同年被部下所杀。", "tuyuhun t194"),
}
period = "贞观前期"
data["associations"] = [link for link in data["associations"]
                        if not (link["from"] == tai and link["period"] == period and link["to"] in relationships)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=refs(evidence), **{"from": tai, "to": pid})
    for pid, (role, inverse, note, evidence) in relationships.items()
)
data["familyLinks"] = [link for link in data["familyLinks"] if not (link["from"] == cheng and link["kind"] in {"father", "mother"})]
data["familyLinks"].extend([
    dict(kind="father", note="长子，626年立为太子。", sources=refs("cheng t192"), **{"from": cheng, "to": tai}),
    dict(kind="mother", note="长孙皇后所生。", sources=refs("empress"), **{"from": cheng, "to": empress}),
])

context = next(item for item in data["reignContexts"] if item["person"] == tai)
context["events"] = unique(context["events"] + list(event_ids.values()))
context["people"] = unique(context["people"] + list(relationships))
context["sources"] = unique(context["sources"] + refs("t193 t194 tuyuhun cheng npm dpm inscription"))

profile = next(item for item in data["dynastyProfiles"] if item["id"] == "tang")
section = next(item for item in profile["sections"] if item["id"] == "tang-government")
addition = "630年败东突厥之后，唐廷辩论降附部众在何处安置、是否保留原有组织。632年魏徵又因户口未复、沿途供顿费役而反对封禅。到635年，吐谷浑战后册封和民户资产九等之制也先后见于史籍。军功、安置与基层负担有各自的证据，可以同看一朝如何运转。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section.get("sources", []) + refs("t193 t194 tuyuhun fiscal"))
profile["sources"] = unique(profile["sources"] + section["sources"])

artifact = dict(
    id=rubbing, title="《九成宫醴泉铭》拓本", subtitle="唐贞观六年刻石，图为清翻刻本拓页",
    symbol="doc.text", image="tang_jiucheng_rubbing_npm", dynasties=["tang"], people=[ou, wei, tai, empress],
    body="贞观六年（632），魏徵奉敕撰铭，欧阳询奉敕书丹。拓页从右向左读，首开写着铭名、撰者官衔与贞观六年纪年。全文先写隋仁寿宫改为唐九成宫，再记出泉及引水，末尾借祥瑞提醒处尊位者戒盈。",
    note="故宫博物院藏有北宋拓本。图示为台北故宫博物院藏《九成宫醴泉铭》册首开，出自清顺治十三年翻刻本，与唐原碑和北宋拓本分别著录。图像为馆方开放的 CC0 低阶图档。",
    sources=refs("npm dpm inscription"),
)
data["objects"] = [obj for obj in data["objects"] if obj["id"] != rubbing] + [artifact]
data["version"] = 196
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
