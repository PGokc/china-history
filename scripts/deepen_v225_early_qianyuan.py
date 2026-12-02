#!/usr/bin/env python3
"""Connect the post-recapture trials, regional appointments and wartime currency."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (224, 225)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "events", "objects", "people", "articles", "reignContexts", "dynastyProfiles")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        row = {"person" if table == "articles" else "id": identifier}
        data[table].append(row)
        tables[table][identifier] = row
    tables[table][identifier].update(fields)


def extend(row, key, values):
    row[key] = list(dict.fromkeys(row.get(key, []) + values))


refs = dict(t="v250_t220", prev="v249_t219", x="v43t_jts9", su="v43t_jts10",
            dai="v43t_jts11", goods="v43t_jts48", gou="v239_park", li="v247_li", han="v250_han")
for key, title, url, note in [
    ("qi", "《旧唐书》卷一百二十三·第五琦传", "https://zh.wikisource.org/wiki/舊唐書/卷123#第五琦",
     "载第五琦在江淮筹措军需、推行榷盐、建议改钱及后续任免。"),
    ("xian", "《旧唐书》卷一百一十二·李岘传", "https://zh.wikisource.org/wiki/舊唐書/卷112",
     "载李岘任京兆尹、详理陷贼官案及后来参知政事。"),
    ("new_xian", "《新唐书》卷一百三十一·李岘传", "https://zh.wikisource.org/wiki/新唐書/卷131#李峴",
     "载其宗室身份、出入京兆、罢离永王幕府及乾元年间议政。"),
    ("shi", "《旧唐书》卷二百上·史思明传", "https://zh.wikisource.org/wiki/舊唐書/卷200上#史思明",
     "载常山、太原、范阳战局，以及史思明受降后与唐廷再度交恶。"),
    ("coin", "台北故宫博物院｜乾元重宝", "https://digitalarchive.npm.gov.tw/Collection/Detail/9725?dep=U",
     "馆藏编号购钱000387，原物为方孔圆钱，正面隶书四字，背面无文。"),
    ("nmc", "中国国家博物馆｜乾元重宝当十钱",
     "https://www.chnmuseum.cn/zp/zpml/hb/202203/t20220301_253938.shtml",
     "国博所藏一枚背穿上有十字，可核当十大钱与重轮当五十钱的不同铸行阶段和版别。"),
]:
    refs[key] = "v251_" + key
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


su, xuan, dai = "t_suzong", "t_xuanzong", "t_daizong"
gao, pei, li, yan = "t_gaolishi", "t_peimian", "t_liguangbi", "t_yanzhenqing"
qi, xian, shi = "t_diwuqi", "t_lixian_qianyuan", "t_shisiming"
coin, palace = "v251_obj_qianyuan", "v239_obj_xingqing"
for pid, name, call, summary, note, keys in [
    (qi, "第五琦", "经办江淮财赋、榷盐与新钱",
     "安史之乱中在成都向玄宗陈说江淮财赋，后来在彭原议定水陆转运，推行榷盐，并于758年建议铸乾元重宝。",
     "第五是复姓。转运、榷盐和改钱是相继推进的不同措施。", "t prev qi goods"),
    (xian, "李岘", "京兆尹，参与审理两京任职燕朝案",
     "出身唐朝宗室，曾在京兆与地方任职。两京收复后参与审理案件，主张辨别首从和情节，后来还奉命安抚长安坊市。",
     "与在剑南任职的兄长李峘是两人。定案由朝廷作出。", "xian new_xian t"),
    (shi, "史思明", "曾随安禄山起兵，后据范阳",
     "由东北边镇军职起家，安史之乱中攻夺河北。两京收复后以所部向唐廷请降，仍掌范阳兵权，后来再次起兵并接掌燕军。",
     "先降唐、再起兵、称帝属于不同阶段，早年从安禄山行事也不等于双方长期互相服从。", "shi t prev"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="唐玄宗至肃宗", temple="", reign="", sources=evidence(keys))

rows = [
    ("escort", 758, "至德二载十一月（758）", "政治", "玄宗从成都到凤翔，命随从交甲兵入库",
     "两京恢复唐廷控制后，玄宗启程离蜀。到凤翔后，他下令把随行兵士的甲兵交给当地郡库。肃宗另派精骑迎接。",
     "行程中的武装交接发生在父子相见之前。二人在关中重逢以后，还有入城及授传国宝的仪仪。",
     {xuan:"从成都返关中，令随从交甲兵",su:"遣兵迎接"}, "t su", []),
    ("meet", 758, "至德二载十二月（758）", "政治", "肃宗在望贤宫迎玄宗，玄宗入居兴庆宫",
     "玄宗至咸阳，肃宗赴望贤宫迎接，史书记两人在仪礼上有相互谦让。玄宗随后进入长安，见百官、拜庙主，转居兴庆宫。",
     "望贤宫相见、入含元殿和迁居兴庆宫是相继发生的事。兴庆宫早年由玄宗旧邸改建，也成为他归京后的居所。",
     {xuan:"回京后居兴庆宫",su:"至咸阳迎接玄宗",gao:"随玄宗入蜀并返京"}, "t su gou", [palace]),
    ("seal", 758, "至德二载十二月（758）", "政治", "玄宗在宣政殿向肃宗授传国宝",
     "玄宗返回长安后，在宣政殿向肃宗亲授传国宝。早在756年，玄宗在成都已命房琯等奉送册宝。此时是两人归京后共同参与的仪节。",
     "灵武即位、成都奉使传册和长安亲授传国宝均有记载。前后礼仪及作用可以逐段查看。",
     {su:"在宣政殿受传国宝",xuan:"亲授传国宝"}, "t su", []),
    ("tribunal", 758, "至德二载十二月（758）", "政治", "李岘参与详理，两京任职案按六等处置",
     "崔器、吕諲主张对受燕官者严惩，李岘认为应分辨首从与情节，也担心严办会阻断河北官员归唐的机会。肃宗接受分等量刑，处置包括死刑、杖、流配与贬官。",
     "十月初起的分类审查与十二月定罪是不同阶段。达奚珣、陈希烈等仍被处死，个别人的赦免也有单独的理由。",
     {su:"采纳分等办法",xian:"主张分辨首从与情节"}, "t su xian", []),
    ("accept", 758, "至德二载十二月（758）", "军事", "史思明首次降唐，受封后仍领范阳",
     "安庆绪遣人到范阳征兵，史思明收夺其甲仗、扣留来使，另遣窦子昂代表所部向唐廷请降。肃宗任他继续统领范阳，赐归义王号。",
     "归附改变了名义上的隶属，也留下原有兵力和地方指挥体系。史料所列归附兵数是呈报与史书记载。",
     {shi:"以所部请降并继续领范阳",su:"受降并封史思明为归义王"}, "t su shi", []),
    ("guard", 758, "至德二载末（758年系年）", "军事", "唐廷设置左右神武军，扩充北衙",
     "两京恢复后，唐廷设置左、右神武军，以随驾人员的子弟充军，合原有四军并称北衙六军。同时又选善骑射者组成殿前射生手。",
     "神武军和殿前射生手分别有其来源。此时左右神武军也与天宝年间石堡城的神武军同名而异。",
     {su:"归京后重整禁卫",xuan:"此时以太上皇身份居长安"}, "t su", []),
    ("markets", 758, "乾元元年正月（758）", "社会", "唐廷停搜散落库物，命李岘安抚坊市",
     "长安失陷期间，宗庙礼器与库中财物散入民间。回京后一度派使者追查搜取，增加扰民。朝廷随后停止检括，令京兆尹李岘安抚坊市。",
     "收复与恢复民间生活之间还有行政上的选择。史料指明为何停查，遗失物品的总数与流向仍难逐项查到。",
     {su:"下令停止检括",xian:"以京兆尹身份安抚坊市"}, "t xian", []),
    ("tax", 758, "乾元元年二月（758）", "经济", "肃宗改元乾元并宣布免当年租庸",
     "肃宗在明凤门颁赦，改元乾元，诏免百姓当年租、庸。同时朝廷恢复以年称纪年。",
     "这是政令中的免除项目。与此并行的还有海盐、井盐之课和军费支出。地方实际执行的范围与速度尚须其他材料核实。",
     {su:"颁赦、改元并宣布蠲免"}, "t su", []),
    ("temple", 758, "乾元元年四月（758）", "文化", "太庙修成，迎九庙神主入新庙",
     "长安失陷期间太庙受毁。收复后朝廷制作神主，至乾元元年四月修成新庙，迎神主入庙。肃宗随后亲享太庙并祭天。",
     "制作神主、重建太庙和公开祭享各有时间。宫城与礼制场所的重开也是恢复京师秩序的一部分。",
     {su:"主持新庙祭享",xuan:"其归京前唐廷已制作神主"}, "t su", []),
    ("province", 758, "乾元元年五月（758）", "政治", "唐廷停多道采访使，调整监察使职",
     "战时各道叠设节度与原有采访等使职，诏书认为造成文书和征发办事重复。朝廷命停相关采访使职，编年史还记改黜陟使称观察使。",
     "观察与节度职责此后在多地由同一人兼领。758年是一次使职调整，各地具体设置仍有差异。",
     {su:"下诏调整使职"}, "t su", []),
    ("heir", 758, "乾元元年五月（758）", "政治", "肃宗立成王李俶为皇太子",
     "李俶曾以广平王身份领兵收复两京，后先封楚王、再徙封成王。肃宗和李揆议储后立他为皇太子。",
     "战时任元帅、改封亲王和正式立储各有日期。两京军功是史书解释立储的一项背景。",
     {dai:"原名俶，受册为皇太子",su:"采纳意见后立太子"}, "t su dai", []),
    ("families", 758, "乾元元年五月前后（758）", "社会", "颜泉明寻访战中流散者，蒲州接济归来亲眷",
     "两京收复、史思明归唐后，颜泉明寻回父亲颜杲卿与袁履谦的遗骸，也寻找流散的亲属和旧部家眷。《通鉴》记颜真卿在蒲州供给归来者，之后再资助他们分赴各处。",
     "战后恢复包括找回家人、赎还被掠者和重新安置。编年史把这段较长的经历附于五月追赠颜杲卿的记载，可与颜真卿当年祭文并读。",
     {yan:"在蒲州接济归来者",su:"在位时追赠颜杲卿","t_yangaoqing":"遗骸被寻回，后获追赠"}, "t su", ["v247_obj_ji_zhi"]),
    ("calendar", 758, "乾元元年六月（758）", "文化", "韩颖改造新历，朝廷开始颁行",
     "朝廷采用韩颖改造的历法。《通鉴》把开始施行系在乾元元年六月。它属于肃宗在位时对朝廷历算制度的调整。",
     "本年先改元乾元，几个月后另行新历。年号、以年或载称呼年序、历法推算是三件事。",
     {su:"在位时首次颁行韩颖新历"}, "t", []),
    ("release", 758, "乾元元年六月（758）", "社会", "两京任职案持续数月，尚未审结者获释",
     "肃宗下诏，对此前在两京任职燕朝、三司尚未推究完毕者予以释放。史书另记已处分者仍依各案处理。",
     "年前定罪与本次释囚针对不同人群。了解恢复城市行政还要看审查持续多久，及未结案件何时停止追究。",
     {su:"下令释放尚未审结者",xian:"曾参与此前详理"}, "t su xian", []),
    ("wuen", 758, "乾元元年六月（758）", "军事", "乌承恩谋兵事败露，史思明与唐廷再生嫌隙",
     "李光弼忧虑范阳会再次起兵，朝廷派乌承恩为节度副使，暗中联络当地将领。谋议暴露后，史思明杀乌承恩，向朝廷奏报。",
     "史思明曾归唐并保有兵权，唐廷也试图从内部制约。史书对谋议起始及经过有详略，全面再战随后才发生。",
     {shi:"拘杀乌承恩并奏报",li:"向朝廷提出制约史思明",su:"此前任乌承恩为副使"}, "t shi li", []),
    ("copper", 758, "乾元元年七月（758）", "经济", "第五琦建议铸乾元重宝，初以一当十",
     "军费紧迫，第五琦奏请增铸大钱。唐廷在乾元元年七月令铸乾元重宝，规定新钱一枚按十枚旧钱计，原来的开元通宝继续流通。",
     "一当十是法定折值。次年另铸重轮当五十钱，物价与市场兑付又有变化。馆藏钱币和制度记载可对照阅读。",
     {qi:"提出另铸当十钱",su:"诏令开铸"}, "goods t qi coin nmc", [coin]),
    ("marriage", 758, "乾元元年七月（758）", "政治", "宁国公主嫁回纥可汗，唐廷发使册命",
     "肃宗以女宁国公主嫁回纥可汗，并命汉中王李瑀等持册出使，裴冕送公主到边境。到回纥牙帐后，使者和可汗之间还有受册礼节的争论。",
     "这是757年回纥协助收复两京之后的结亲和册命。它与先前的盟军赠帛、后来的再度出兵是不同事务。",
     {su:"命女出嫁并遣使持册",pei:"奉命送公主至境上"}, "t su", []),
]


def event_id(key):
    return key[1:] if key.startswith("@") else "v251_" + key


for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", event_id(key), title=title, year=date, sortYear=year, kind="历史事件",
        category=category, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=objects)
for key in ("escort", "meet", "seal", "tribunal", "accept"):
    tables["events"][event_id(key)]["lunarYear"] = 757

old_salt = tables["events"]["v43t_salt_monopoly"]
put("events", old_salt["id"], title="第五琦推行战时榷盐", year="至德年间（756—758）", sortYear=758,
    body="第五琦任江淮等地使职期间，令官府管理盐场出盐和官售，登记旧业户及新入行者，按规定免其部分杂徭，对未经许可的煮售加以处罚。",
    impact="列传把筹盐收入与军用相连。各处由官府收盐、出卖时的实际价额与生产户负担，仍需其他材料核查。后来刘晏调整盐运和销售方式。",
    people=[su,qi], peopleRoles={su:"在位时期推行榷盐",qi:"负责筹盐、筹饷"},
    sources=evidence("qi prev goods"))
for key in ("v248_tax", "v249_route"):
    event = tables["events"][key]
    extend(event, "people", [qi])
    event["peopleRoles"][qi] = "陈议江淮筹饷与水陆转运"
    extend(event, "sources", evidence("qi"))
for key in ("v247_fall", "v249_taiyuan"):
    event = tables["events"][key]
    extend(event, "people", [shi])
    event["peopleRoles"][shi] = "率燕军围城"
    extend(event, "sources", evidence("shi"))

put("objects", coin, title="乾元重宝", subtitle="从758年新钱看唐廷如何筹措军费",
    image="heritage_t_qianyuan_npm", symbol="circle.grid.cross", people=[qi,su], dynasties=["tang"],
    body="先看钱面\n\n图示为台北故宫博物院购钱000387。它是方孔圆钱，钱面为隶书乾元重宝四字，馆方记录钱背无文。中国国家博物馆另藏一枚背穿上有十字的当十钱。两件为不同藏品，可以比较钱背的用字和版式。\n\n一当十怎样计\n\n758年七月，朝廷令乾元重宝一枚按十枚旧钱计，开元通宝仍流通。这里讲的是制度规定的折值。实际成交还受地域、物价、币重和收付习惯影响。图示藏品的铸地及铸造年月并无馆方定论。\n\n次年还有重轮钱\n\n759年另铸重轮当五十钱。一当十和一当五十先后推行，不能由币面共有的乾元重宝四字就断定面额。旧史将改钱与军费相联系，博物馆实物则可提供字形、钱轮和重量等不同层次的证据。",
    note="图源台北故宫博物院《乾元重宝》（CC BY 4.0），原照经裁切缩放。",
    sources=evidence("coin nmc goods qi"))

chapters = {
    qi: [
        ("从韦坚旧部到北海任事", "第五琦早年在韦坚手下做事，韦坚得罪以后曾受牵连外贬。后来贺兰进明在地方任职，用他为录事参军。安史之乱爆发后，北海为河北诸军活动的一处支点。第五琦先参与筹集财物和招募士卒，才以地方官的身份赴蜀向玄宗奏事。", "qi t", "@v248_tax", [xuan]),
        ("成都议筹资，彭原定运路", "第五琦在蜀中向玄宗指出江淮是筹集财赋的重要来源，受命经办江淮租庸。到肃宗行在后，他再提出用当地租庸收入购换便运货物，由江、汉水路入洋川，再转陆路赴扶风。任命与运路各有先后，当时军队作战所需的钱粮也并非只走一条渠道。", "t prev qi", "@v248_tax @v249_route", [xuan,su]),
        ("榷盐怎样触及盐场和盐户", "《旧唐书》记第五琦由盐场、盐井收榷，设官掌卖，并将原有生产户和新入行者登记在册，免部分杂徭。官府借此筹措军费，同时禁止若干私煮私卖行为。可以按生产、官府收购或收榷、销售逐项读制度，各地的市价和生产户成本仍难由传记一一还原。", "qi prev goods", "@v43t_salt_monopoly", [su]),
        ("初铸当十钱的目的与折值", "758年七月第五琦奏请另铸大钱，朝廷下诏开铸乾元重宝，且不废旧钱。规定一枚新钱按十枚旧钱计，是战时希望以新铸所得补充国库的办法。实物典藏能看正面钱文和钱背版别，诏书才说明当时朝廷如何规定折值以及旧钱继续行用。", "qi goods t coin nmc", "copper", [su]),
        ("重轮大钱与随后处分", "759年又有重轮当五十钱，朝廷随后多次改变新旧钱折值。《旧唐书》记物价上涨与私铸增多，也记第五琦后来罢相外贬。他曾同时经手支度、转运、盐铁和铸钱，朝廷对单一官员所委的财计事务也随战争扩大。物价受到战事、运输、铸钱和货物流通多重影响，不能从史书一条米价推算民间普遍购买力。第五琦推动的每项政策也有各自的日期。", "qi goods nmc", "copper", [su]),
    ],
    xian: [
        ("从京兆与宗室身份读起", "李岘为吴王李恪之孙，天宝中做到京兆尹。太守、京兆尹的任职变化并非单按资历升降。《新唐书》记京兆查办安禄山宅中人员后，玄宗为缓和矛盾把李岘调出京。书中还记京城米贵时民间思其旧政。此类传记片段也能说明地方治绩如何成为朝廷复用的依据。", "new_xian xian", "@v43t_anlushan", [xuan]),
        ("从永王江陵幕府到肃宗行在", "李岘曾任长史，进入永王李璘掌事的江陵军府。永王后来不从肃宗召还之命，李岘则离开军府，赴肃宗行在并受任。李岘的任事与李璘后来舟师东下同属一段纷争，需要分清个人在哪时转任和何时已离江陵。传世史书可把这一分途放在两处朝廷的任命中理解。", "xian new_xian prev", "@v249_fleet", [su]),
        ("先查任官，再议首从", "收复两京以后，朝廷对曾受安禄山父子官职者进行审查。李岘任详理使，主张在首从、情节和处境之间作区别。崔器、吕諲倾向较严。李岘还强调河北战事未止，判得过严会影响后来愿意归附的官吏。朝廷采纳分为六等，最重者仍处死。《通鉴》又记受燕任命的河南尹张万顷因保护百姓免于问罪，可以看到处理时也考虑个人行为。", "xian t su", "@v250_review tribunal", [su]),
        ("坊市搜查为什么停止", "长安重新归唐时，宗庙礼器和府库财物散落，奉使查找在坊市造成扰动。758年正月朝廷停止检括，令李岘负责安抚。这是京兆行政中恢复日常秩序的一步。它与三司追究任职案采取不同的办事途径，也影响到不同人群。", "t xian", "markets release", [su]),
        ("从地方治事到宰相办案", "李岘在乾元二年入相。同为执政的包括第五琦、吕諲和李揆。《新唐书》还记李岘因反对内侍权重、参与另一次司法争论，随后出任蜀州刺史。辅政与审案多次交织，不过两京任职案和后来涉凤翔官吏的案件应按不同时间、人物和争点来读。", "xian new_xian", "tribunal release", [su,qi]),
    ],
    shi: [
        ("在营州一带边军起家", "史思明本名窣干，在营州一带从军，曾与安禄山同历边镇职任。列传记他懂多种当地语言，负责互市，张守珪任幽州节度期间曾荐举他为折冲。他后来又受命掌平卢军务。安禄山起兵后，他领兵攻河北郡县。互市和早年的军职是可查的经历，列传的外貌与性情评语另有其叙事用意。", "shi", "@v43t_anlushan", ["t_anlushan"]),
        ("常山与太原的两次围攻", "安禄山起兵后，史思明等围常山，俘颜杲卿和袁履谦。与李光弼交战时，史思明屯兵河北，互相争夺粮道。757年史思明又合兵围太原，继而因安庆绪召令回范阳。常山攻势、太原攻势与他实际控制的军队和驻地有各自变化。", "shi prev li", "@v247_fall @v249_taiyuan", [li,"t_yangaoqing"]),
        ("两京既失，范阳仍有兵", "安庆绪离洛阳后，史思明在范阳招纳撤退的北方部众，也对不从的部队用兵。安庆绪派人征调他的兵马，史思明扣住来使的一部分人，并遣使向唐廷请降。朝廷接受其归附并令他仍领范阳。这时范阳实际兵力主要仍由他支配。", "t shi su", "@v250_reassemble accept", [su]),
        ("归附以后的猜疑如何公开", "史思明归附以后仍在范阳任用旧将。他让部将掌常山，又使其子史朝义领兵赴冀州。朝廷接受归降以后，实际仍须与军府原有的人事和军队打交道。李光弼建议通过乌承恩等人与范阳内部接触，谋议泄露，乌承恩被杀。编年史还记两京旧官定罪消息传到河北后，史思明曾以此说明自己的顾虑。", "t shi li", "accept wuen tribunal", [su,li]),
        ("再举兵与接过燕政权", "史思明与唐廷关系破裂后再次举兵，进入魏州并援救相州。后来杀安庆绪，兼并其军并称燕帝，重新争夺洛阳。此前受唐任命时掌握的军府有部分延续，人事和领地也不断重组。先归唐与后来成为燕政权首领之间，仍有一段可以逐年查证的战争经历。", "shi t", "wuen @v43t_anye", [su,li]),
    ],
    su: [
        ("恢复京师要处理散落财物与旧任官员", "回到长安后，朝廷追访散入民间的库物，对曾任燕官者启动审查。前一种做法因扰民而停，后一种分等定罪，并在数月后释放尚未审结者。两项施政显示战后秩序如何落实到坊市与各级官署，也影响河北仍在等待时机的各方。", "t xian su", "@v250_review tribunal markets release", [xian,shi]),
        ("从诏免租庸到发行新钱", "改元乾元时，唐廷宣布免当年租、庸。到了七月，军费需要仍在，第五琦建议铸乾元重宝，以一当十。租庸、盐课和货币是几种同时作用于军费和民用的办法。法律上的折值与百姓在市上实际支付多少，需要结合物价与交易史料分别判断。", "t su qi goods", "tax @v43t_salt_monopoly copper", [qi]),
    ],
    xuan: [
        ("望贤宫相见与兴庆宫居所", "玄宗离蜀时有部队随从，抵凤翔以后命将甲兵缴入库。肃宗在咸阳望贤宫迎接，父子又先后入长安、祭告宗庙。玄宗最后居兴庆宫，那里曾是他登基前旧邸。此次返京和此前向肃宗使者传册有先后，不能只以一个让位时点概括。", "t su gou", "escort meet seal", [su,gao]),
    ],
}
for pid, parts in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=f"{person['name']}：{person['call']}", dek=person["summary"],
            sections=[], sources=[])
    article = tables["articles"][pid]
    article["sections"] = [row for row in article["sections"] if "_v251_" not in row["id"]]
    for index, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(id=f"{pid}_v251_{index}", title=title, text=body,
                                        kind="史实与解读", people=people, sources=evidence(keys),
                                        events=[event_id(link) for link in links.split()]))
    extend(article, "sources", [source for row in article["sections"] for source in row["sources"]])
    extend(person, "sources", article["sources"])

relations = [
    (su, qi, "为军费筹措江淮财赋与新钱的官员", "采纳新钱和军费方案的皇帝", "第五琦在彭原筹转江淮财赋，后来建议开铸当十钱。", "t prev qi goods"),
    (xuan, qi, "在蜀中献江淮筹饷方案的官员", "在成都授他租庸使的皇帝", "756年第五琦赴蜀陈议江淮财赋，玄宗令其经办租庸。", "qi"),
    (su, xian, "曾为京兆尹、详理使的宰相", "委他参与两京任职案的皇帝", "李岘在论罪时主张分辨首从，后奉命安抚长安坊市。", "t xian"),
    (su, shi, "受封归义王后再次举兵的范阳节度使", "接受其归附而仍令掌范阳的皇帝", "史思明派使请降，肃宗受降并保留其节度，双方后来再起争端。", "t shi"),
    (li, shi, "在常山与太原对抗的燕将", "曾从井陉进入河北、后来守太原的唐将", "李光弼与史思明多次交兵，并曾在受降后议制其权。", "t prev shi li"),
]
period = "两京收复后至乾元初年"
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if ((row["from"], row["to"]) not in pairs or row["period"] != period)]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from":start, "to":end, "role":role, "inverse":inverse,
                                 "note":note, "period":period, "sources":evidence(keys)})

context = tables["reignContexts"][su]
extend(context, "events", [event_id(row[0]) for row in rows])
extend(context, "people", [qi,xian,shi])
extend(context, "sources", evidence("t xian qi goods shi"))
profile = tables["dynastyProfiles"]["tang"]
section = next(row for row in profile["sections"] if row["id"] == "tang-transformation")
addition = ("两京收复后，朝廷处理曾任燕官者并停止在长安坊市追查库物。河北的史思明一度降唐，却仍掌范阳兵力。"
            "乾元初的免租庸和铸乾元重宝，可以与此前江淮转运、榷盐合读，观察战时怎样筹钱粮以及措施怎样进入市场。")
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
extend(section, "sources", evidence("t xian qi goods coin"))
extend(profile, "sources", section["sources"])

data["version"] = 225
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
