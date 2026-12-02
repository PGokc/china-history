#!/usr/bin/env python3
"""Connect the end of the Sui to rival courts, grain distribution and material evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (191, 192)

yang, you, hao, tong = "sui_yangdi", "sui_gongdi_you", "sui_yanghao", "sui_gongdi_tong"
yuan, hua, mi, xiao = "sui_liyuan", "sui_yuwenhuaji", "sui_limi", "sui_xiaohou"
zhao, zhang, su = "sui_yangzhao", "sui_zhangxutuo", "sui_suwei"
new_sources = {
    "t183": ("《资治通鉴》卷一百八十三·隋纪七", "https://zh.wikisource.org/wiki/資治通鑑/卷183", "615至617年雁门之围、瓦岗攻势、洛口仓及其他地方势力。"),
    "t184": ("《资治通鉴》卷一百八十四·隋纪八", "https://zh.wikisource.org/wiki/資治通鑑/卷184", "617年晋阳起兵、进取大兴与义宁朝廷。"),
    "t185": ("《资治通鉴》卷一百八十五·唐纪一", "https://zh.wikisource.org/wiki/資治通鑑/卷185", "618年江都兵变、北返军队、唐朝建立、杨侗即位及李密受职的次序。"),
    "t186": ("《资治通鉴》卷一百八十六·唐纪二", "https://zh.wikisource.org/wiki/資治通鑑/卷186", "618年偃师战事、李密归唐、杨浩之死与宇文化及在魏县自立。"),
    "t187": ("《资治通鉴》卷一百八十七·唐纪三", "https://zh.wikisource.org/wiki/資治通鑑/卷187", "619年聊城、王世充代隋及杨侗遇害。杨侑卒月和《隋书》有异。"),
    "store": ("巩义市人民政府·文物保护单位名录", "https://public.gongyishi.gov.cn/D280805X/8022549.jhtml", "记载洛口仓遗址所在的站街镇七里铺村与文物保护信息。"),
    "survey": ("郑州市文物局·2024年度考古成果汇报", "https://wwj.zhengzhou.gov.cn/mtgz/9093758.jhtml", "刊载《郑州日报》对考古研究院成果会的报道，提到洛口仓范围和布局的调查勘探。"),
}
sources = {key: "v218_" + key for key in new_sources}
source_ids = set(sources.values())
data["sources"] = [s for s in data["sources"] if s["id"] not in source_ids]
data["sources"].extend(dict(id=sources[key], title=t, url=u, note=n)
                       for key, (t, u, n) in new_sources.items())
sources.update(later="v50s_suishu4", you="v50s_suishu5", food="v50s_suishu24",
               hao="v215_yong", heirs="v50s_suishu59", xiao="v50s_suishu36",
               mi="v50s_suishu70", zhang="v50s_suishu71", tomb="v50s_yangdi_tomb", t180="v216_t180")

def refs(keys):
    return [sources[key] for key in keys.split()]

rows = [
    ("yanmen", 615, "大业十一年（615）", "军事", "始毕可汗围雁门，义成公主传警",
     "杨广巡行北部，义成公主先遣人告警。始毕可汗围雁门，隋诏各郡募兵救援，九月突厥解围。",
     "与隋和亲的公主能在两方之间传递消息。告警、郡县赴援和解围有先后，史料不足以把解围全归于某一人。",
     {yang: "被围于雁门的皇帝"}, "later t183"),
    ("v50s_famine", 615, "大业后期（约615—617年）", "社会", "郡县有粮，饥民为何难得救济",
     "《食货志》记一些地方百姓逃聚城堡，失去耕业，虽有官仓，官吏因畏法不敢发放。《通鉴》把江淮供奉、地方征敛与饥荒并列记载。",
     "官仓保有存粮，与百姓能否领到粮相隔一道审批和发放程序。文字记录不能代表每一州县在同一期的处境。",
     {yang: "在位皇帝"}, "food t183"),
    ("stay", 616, "大业十二年（616）", "政治", "杨广赴江都，杨侗与诸臣留守东都",
     "七月杨广前往江都宫，以越王杨侗、段达、元文都等在东都统领留后事务。此后直至杨广死于江都，东都仍由留守官处理政务。",
     "留守是当时的任命，杨侗在618年经留守官拥立即位是另一件事。东都与江都的分工早于皇泰朝廷。",
     {yang: "赴江都并任命留守", tong: "留守东都的越王", xiao: "随行皇后"}, "later heirs xiao t183"),
    ("v50s_wagang", 616, "大业十二年（616）", "军事", "张须陀战死，瓦岗势力扩至荥阳",
     "翟让聚众在前，李密随后加入。616年张须陀以荥阳通守身份出战，在与瓦岗军交战时阵亡。东都留守另派裴仁基接抚其部。",
     "此时瓦岗已经能够威胁东都外围，尚未夺得洛口仓。李密、翟让合作以及后来的权力冲突分属不同阶段。",
     {mi: "参加瓦岗军", zhang: "交战中阵亡的荥阳通守", tong: "当时留守东都的越王"}, "zhang mi t183"),
    ("luokou", 617, "617年二月", "经济", "翟让、李密夺洛口仓并开仓",
     "瓦岗军攻取巩县一带的洛口仓，又称兴洛仓，并开放仓粮让百姓领取。《通鉴》记有老人和携儿者沿路到仓。",
     "开仓同时改变粮食取得、聚众和东都供给。沿路所见写入史书，但领取多少、领粮者是否留在瓦岗均无法逐户确认。",
     {mi: "与翟让共同夺仓开仓", tong: "派兵应对的东都留守"}, "t183 mi store survey"),
    ("texts", 617, "617年", "文化", "祖君彦为李密起草檄文",
     "祖君彦归李密后负责军中书檄。《隋书》保留相关文字，展示以文字列举征役与失政、召集支持者的做法。",
     "檄文写给潜在响应者。它能说明起兵集团如何公开陈述理由，有关罪状、人口及灾情仍须和其他记载核对。",
     {mi: "委托祖君彦掌书记"}, "mi t183"),
    ("regional", 617, "617年", "政治", "江淮与河北的地方政权逐步成形",
     "杜伏威据历阳，自称总管，派人治理属县。窦建德在乐寿称长乐王、设置百官。两地局势与大兴和东都各有脉络。",
     "设置官职与得到各县支持是两回事。不同区域有自己的粮食、官吏和归附关系，并非都由瓦岗或晋阳起兵直接带动。",
     {yang: "当时仍在江都的隋主"}, "later t183"),
    ("v50s_changan_court", 617, "义宁元年（617）", "政治", "李渊入大兴，拥立代王杨侑",
     "李渊从晋阳起兵，入大兴后于十一月立杨侑，改元义宁，遥尊在江都的杨广为太上皇。军国事务集中在李渊相府。",
     "遥尊来自大兴朝廷，江都仍由杨广及随行官署控制。史书可辨两地的名义和实际联系，不能把义宁纪年套到所有地区。",
     {you: "受拥立的代王", yuan: "掌相府与军国事务", yang: "在江都被遥尊"}, "you t184"),
    ("v50s_jiangdu_coup", 618, "618年三月", "政治", "江都兵变，杨广遇害",
     "部分北方籍宿卫因久居江都想西归，司马德戡、宇文智及等参与兵变，后推宇文化及主持。杨广遇害，萧皇后幸存。",
     "兵变参与者起初有不同打算，想归乡与拥立新君先后发生。朝廷官员及部分宗室也在事变中遇害。",
     {yang: "在江都遇害", xiao: "兵变后幸存", hua: "兵变后掌握军政"}, "later you xiao t185"),
    ("hao_install", 618, "618年三月", "政治", "宇文化及拥立杨浩",
     "杨广遇害后，宇文化及立秦王杨浩，自己任大丞相。队伍离开江都后，杨浩由卫士看守，文书经官吏送去画敕。",
     "杨浩是杨坚之孙、杨广的侄子。名义上的皇帝随军移动，朝廷号令和军队实际控制权由宇文化及一方掌握。",
     {hao: "受拥立的秦王", hua: "实际控制军政的大丞相"}, "hao you t185"),
    ("v50s_regime_displacement", 618, "618年", "社会", "江都北返征用舟楫与车牛",
     "宇文化及所部离开江都时夺取民间船只。到彭城水道不通，又征取车牛运送宫人和资物，士卒自行负担军具。",
     "这条记载让人看见水运中断后负担转到陆路。受波及的包括船户、役畜所有者、随军宫人及兵士。",
     {hao: "随军北行的名义皇帝", hua: "率军北返", xiao: "随军至聊城"}, "t185 xiao"),
    ("tang", 618, "618年五月", "政治", "杨侑逊位，李渊建立唐朝",
     "江都凶讯到大兴后，五月杨侑逊位，数日后李渊在太极殿即位，改元武德。杨侑随后为酅国公。",
     "唐朝建立使义宁朝廷结束。东都此后仍另立杨侗，政权交接在不同地点有各自日期。",
     {you: "逊位的义宁皇帝", yuan: "建立唐朝"}, "you t185"),
    ("v50s_parallel_courts", 618, "618年五月", "政治", "东都拥立杨侗，改元皇泰",
     "李渊在大兴即位后，东都留守官得到杨广死讯，拥立越王杨侗。杨侗改元皇泰，尊母亲刘良娣为皇太后。",
     "杨侗和杨侑是同父异母兄弟。皇泰朝廷和北返军中的杨浩一度并立，义宁朝廷此时已经结束。",
     {tong: "在东都即位", you: "此前已逊位的同父兄弟", hao: "同时在北返军中的秦王"}, "you heirs t185"),
    ("agreement", 618, "618年", "政治", "杨侗授李密官爵，命其拒宇文化及",
     "东都面临宇文化及北返，元文都等建议联络李密。李密接受东都所授太尉、尚书令等官爵，与宇文化及所部交战。",
     "授官反映临时的共同需求。李密仍掌兵，王世充反对这一安排，东都内部对如何对待瓦岗存在分歧。",
     {tong: "批准招纳李密", mi: "接受东都官爵", hua: "与李密交战"}, "heirs t185 t186"),
    ("mi_defeat", 618, "618年秋", "军事", "李密败于偃师，转入关中",
     "李密先与宇文化及所部交战，随后被王世充击败，部属分散，李密入关投唐。偃师战败发生在王世充代隋以前。",
     "同年招纳、冲突与归唐改变了各方关系。瓦岗旧部的去向各不相同，李密归唐不能概括全体。",
     {mi: "战败后归唐", tong: "名义上仍在位的皇泰主"}, "mi t186"),
    ("hao_end", 618, "618年秋", "政治", "杨浩在魏县遇害，宇文化及自立",
     "北返军队受挫，宇文化及至魏县杀杨浩，自称皇帝，国号许，改元天寿。此前以杨浩名义发布文书的时期至此结束。",
     "《通鉴》把天寿附在宇文化及自立之后。杨浩在江都兵变后获立，现存纪传未明确记其另立年号。",
     {hao: "在魏县遇害", hua: "杀杨浩后自立"}, "hao t186"),
    ("liaocheng", 619, "619年", "军事", "窦建德取聊城，萧皇后辗转北去",
     "窦建德攻取聊城，宇文化及败死，萧皇后因此进入窦建德控制地区。后来突厥遣使迎接萧后，她又辗转到突厥。",
     "聊城败亡终结宇文化及政权。萧后此后的去向还能从本传追至贞观四年归唐，时间长过江都兵变本身。",
     {hua: "在聊城败亡", xiao: "由聊城辗转赴突厥"}, "t187 xiao heirs"),
    ("zheng", 619, "皇泰二年（619）", "政治", "王世充在东都代隋，杨侗被幽禁",
     "四月，王世充逼杨侗逊位，国号郑。杨侗幽于含凉殿，后来因复立之谋被王世充一方杀害。",
     "皇泰朝廷结束早于杨侗去世。杨侗在东都的统治时间也晚于大兴义宁朝廷，两个年份可分别理解。",
     {tong: "逊位后被幽禁的皇泰主", su: "被借名参与劝进的旧臣"}, "heirs t187"),
]
event_ids = {key: key if key.startswith("v50s_") else "v218_" + key for key, *_ in rows}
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
    yang: [
        ("雁门解围经过数道消息", "615年，东突厥始毕可汗率众围雁门。杨广进入雁门城以前，义成公主已遣人告警；朝廷随后命郡县募兵赴援。九月围兵撤去。《通鉴》还记义成公主使人向始毕传北边警讯。各书能对照告警、被围和撤围的次序，无法把解围完全归于一位人物。", "later t183", "yanmen", [xiao]),
        ("东都有人留守，江都另有朝廷", "616年杨广赴江都，留越王杨侗与段达、元文都等办理东都事务。东都附近的粮仓和道路接下来多次易手，江都州县又承担巡幸供给。617年李渊在大兴拥立杨侑，遥尊杨广为太上皇。这个称号来自大兴，杨广在江都仍有随行官署和宿卫。", "later heirs t183 t184 you", "stay luokou v50s_changan_court v50s_famine", [you, tong, xiao, yuan]),
        ("江都兵变与三个不同的结局", "618年，江都部分宿卫有西归意愿，后来参与兵变的诸将推宇文化及主持。杨广遇害后，北返军中立杨浩，萧皇后随队北行。大兴的杨侑随后逊位，李渊建立唐朝。东都得知江都凶讯后才立杨侗。把各地行动分开，可以知道江都的变故如何传到两京，也可解释为何东都皇泰朝廷延续到619年。", "later xiao t185 t187", "v50s_jiangdu_coup hao_install tang v50s_parallel_courts zheng", [you, hao, tong, xiao, hua]),
    ],
    you: [
        ("祖父是杨广，父亲是杨昭", "杨侑是杨昭与韦妃之子，也是杨广的孙子。杨昭606年去世，杨侑受封代王，兄弟杨侗封越王、杨倓封燕王。炀帝本纪把受封代王系于606年，恭帝本纪则另载先封陈王、后徙代王，后者的封王纪年有校勘异议。三兄弟同父而异母，分别受封，往后并不在同一地点任职。", "heirs you", "@v50s_yangzhao_death", [zhao, yang, tong]),
        ("留守大兴，与东都各有班底", "大业年间杨侑在西面的京师大兴留守，613年本纪尤见朝廷命他与卫玄镇京师。东面的洛阳另有杨侗和樊子盖等。两位皇孙的身份相近，所遇事务却不同。一城失守或消息传来，会改变这座城的政务安排，不能用一个朝廷的称号代替另一城当时的行政事实。", "you later heirs", "@v217_hold stay", [tong, yang]),
        ("义宁诏书同时交付军国事务", "617年李渊自太原起兵，进大兴后拥立杨侑。十一月杨侑在大兴殿即位，改元义宁。诏书又把军国政务交由李渊相府处理。它能说明官员向谁请示和批复，相府实际如何主持各项军务，还可与具体任命和军情对读。杨广在江都被遥尊为太上皇，大兴与江都当时各有实际班底。", "you t184", "v50s_changan_court", [yuan, yang]),
        ("义宁时的任命围绕相府展开", "杨侑即位后，李渊由唐公进封唐王，兼掌尚书省与内外军务。本纪同卷还记李建成为唐国世子，李世民任京兆尹。杨侑名下的诏书列出军国机务归相府，说明当时已有一套以李氏相府为中心的安排。日后的唐朝官职和这里的任命有承继，也不能把这时的唐王称作已经即位的皇帝。", "you t184", "v50s_changan_court", [yuan]),
        ("大兴周边仍有未定之地", "义宁元年冬，薛举一方进入扶风，李世民奉命领军应对；同月，本纪记屈突通在閿乡被擒。打开大兴城、管领关中和使各处隋军归附，所需时间不同。此前杨侑只是大兴留守，后来作为义宁皇帝名列诏令；这些军情说明大兴的朝廷虽已改组，周边各方并未随即一致承认李渊。", "you t184", "v50s_changan_court tang", [yuan]),
        ("五月逊位，东都后来才拥立杨侗", "618年江都凶讯传到大兴，杨侑下诏逊位。几日后李渊即位、改元武德，杨侑受封酅国公。《通鉴》随后才记东都拥立杨侗。杨侑卒于619年，本纪与《通鉴》所记月份不同，都可确认其身后被称为恭帝。逊位、封公和去世有各自日期，不能合写成同一天。", "you t185 t187", "tang v50s_parallel_courts", [yuan, tong]),
        ("恭帝称号为什么需要看地名", "唐朝谥杨侑为恭帝，王世充在东都也给杨侗上了相同谥号。两人确为兄弟，如果只看恭帝两字，容易把唐朝所承接的义宁朝廷和东都皇泰朝混在一起。大兴的杨侑、东都的杨侗连同各自年号和停朝日期，才足以辨认一段诏书指向的是哪一位。", "you heirs t185 t187", "tang zheng", [tong, yuan]),
    ],
    hao: [
        ("秦王杨浩是杨俊的儿子", "杨浩为杨坚之孙，父亲是秦孝王杨俊，杨广是他的伯父。《隋书·文四子》记杨广继位后封杨浩为秦王，以承继杨俊一支。杨昭的儿子杨侑和杨侗都比杨浩低一辈。梳理世代可以看出，江都兵变后可被推立的宗室并不限于杨广皇孙。", "hao heirs later", "hao_install @v50s_yangzhao_death", [yang, zhao, you, tong]),
        ("河阳任职，因和宇文述来往免官", "杨浩做过河阳都尉。613年杨玄感起兵，宇文述奉命前来参与讨伐，杨浩与其有公私往来，后来被有司以宗王交结内臣劾免。这个时期可以确认他的任职、往来及被劾，史料并未据此说他参与杨玄感举兵。宇文述是宇文化及的父亲，两人的活动须分别阅读。", "hao later", "@v50s_xuangan hao_install", [hua, yang]),
        ("获立之后随军，文书仍要署敕", "江都兵变后宇文化及拥立杨浩，自任大丞相。队伍离开江都，官员把文书送到杨浩所在处让他画敕；《通鉴》还说百官已不再正常朝参。君主名义为文书提供形式，军队走向、征取民船和改走陆路却由掌握军政者决定。杨浩所在的朝廷也没有固定于江都。", "hao you t185", "hao_install v50s_regime_displacement", [hua, xiao]),
        ("彭城水路不通，队伍改用车牛", "《通鉴》记北返队伍从江都取船，至彭城水路不通，又夺民间车牛运宫人和行李，部分军具交给士卒携带。史籍以杨浩为被立之君，书写这段移动时，负责的人却常是宇文化及。随着交通条件改变，船户以外的居民也被牵连。记载有车牛名数，没有留下足以逐户还原损失的簿册。", "t185 xiao", "v50s_regime_displacement", [hua, xiao]),
        ("江都被拥立以后仍有内部争权", "宇文化及主持北返后，调动原来统领骁果的司马德戡等人。德戡后来筹划反抗，事败被杀。记载中行军号令和将领配置皆由军中掌权者处理，杨浩所在处则有人看守。即使公文仍使用杨氏名义，左右行军和任用的人也未因此向杨浩交出其所掌握的兵权。", "hao t185", "hao_install v50s_regime_displacement", [hua]),
        ("从北返军中的皇帝到魏县遇害", "宇文化及所部北返，在东都以东与李密交战，失利后往魏县。杨浩被杀，宇文化及另立国号许、改元天寿。《通鉴》把天寿写在宇文化及自立之后，杨浩本传没有记另立年号。史料可以确认谁以秦王身份受拥立、谁后来称帝，具体诏书在多大范围内被执行，留下的线索有限。", "hao t185 t186", "agreement hao_end", [hua, mi, tong]),
        ("杨浩与皇泰朝廷何时并立", "618年三月杨浩受立时，大兴仍有义宁朝廷。到五月，杨侑先逊位，李渊即位之后，东都才立杨侗。此后杨浩与杨侗的名义帝位一度并立。按城和月份读这些记载，可以认出杨浩的在位始终依附于北返军，大兴与洛阳各有不同的文书和官员。", "you heirs t185 t186", "hao_install tang v50s_parallel_courts", [you, tong, hua]),
    ],
    tong: [
        ("越王杨侗是杨昭与刘良娣之子", "杨侗的父亲是杨昭，母亲是刘良娣。606年父亲去世，杨侗受封越王，异母兄弟杨侑受封代王。杨广巡幸时，杨侗多次留守东都，613年杨玄感来攻时，他与樊子盖参与守城。任命和共同守城见于纪传，具体行动还须分清哪些由年幼宗王名下发令，哪些由留守官施行。", "heirs later", "@v50s_yangzhao_death @v217_hold @v50s_xuangan", [zhao, you, yang]),
        ("留守期间遇到洛口仓失守", "杨广616年到江都后，东都事务仍由越王和留守官处理。次年翟让、李密夺洛口仓开粮，东都遣兵应对，战后杨侗赦免败将。《通鉴》并写居民领粮和留守出兵，说明仓粮既关系百姓能去哪里求生，也关系城中官兵能否继续得到给养。", "later t183", "stay luokou", [yang, mi]),
        ("皇泰朝廷成立时，唐已在大兴建立", "杨广死讯到洛阳后，段达、元文都、王世充等拥立杨侗，改元皇泰。杨侗追尊父亲杨昭，尊母亲为太后，并以明皇帝追谥杨广。这一套名号和官职反映东都留守集团继续以隋朝自居。按《通鉴》五月的记事，李渊先在大兴即位，杨侗的皇泰朝随后成立。", "heirs t185", "tang v50s_parallel_courts", [zhao, you, yang]),
        ("东都政务由哪些人经手", "与杨侗一同出现的留守官，在称帝后转任新的职位。元文都、卢楚任内史令，段达、王世充任纳言，皇甫无逸任兵部尚书，还有官员掌内史、黄门之职。当时以七贵称这一批辅政大臣。同处皇泰朝不代表他们在招纳李密或如何防备外敌等问题上意见一致。", "heirs t185", "v50s_parallel_courts agreement", [mi, hua]),
        ("东都称杨广为明皇帝", "杨侗在东都追谥祖父为明皇帝，庙号世祖；后来唐朝追谥杨广为炀帝。同一人的两种谥号来自彼此分立的政权。父亲杨昭死后被谥为元德太子，后来又被东都追尊。这些追尊与尊杨侗生母刘良娣为皇太后同时见于史书，也说明皇泰朝廷如何建立自己的宗庙和朝廷名分。读到皇泰朝发出的诏书，辨认这些称号可以知道诏书来自哪一方、何时把亲属纳入本朝礼制。", "heirs t185 t186", "v50s_parallel_courts tang", [yang, zhao, you]),
        ("招纳李密，也激化了东都的分歧", "宇文化及带兵北返后，元文都等提议争取李密拒敌。杨侗授李密太尉、尚书令等职，王世充却反对。李密有军队与仓城，接受官爵后仍自行统军。东都需要它的军力，又担心其地位；这种分歧延续到后续争权和偃师之战。", "heirs t185 t186", "agreement mi_defeat", [mi, hua]),
        ("逊位于郑以后，复立之谋失败", "619年王世充取得东都权力，迫使杨侗逊位，国号郑，杨侗被幽禁于含凉殿。裴仁基等后来谋复立杨侗，事败遭诛，杨侗也被杀。《隋书》和《通鉴》保存了相应经过。四月皇泰朝结束，杨侗后来遇害，两个事件分别显示统治权丧失和个人命运的终结。", "heirs t187", "zheng", [su, you]),
    ],
    mi: [
        ("洛口仓里的粮吸引了谁", "617年翟让和李密夺取兴洛仓，仓粮向居民开放。《通鉴》记有携幼者到仓领粮。军队获得可掌握的粮源，东都失去一处供给点，灾民则有短期求食之路。这三种变化可以同时发生。仓城勘察可帮助理解储粮位置与范围，史书的开仓叙述无法变成准确的领粮名册。", "mi t183 store survey", "v50s_wagang luokou", [tong, zhang]),
        ("从军中檄文到接受东都官爵", "祖君彦为李密起草书檄，向各地陈述兴兵理由。618年杨侗又授李密官爵，用来联合抵御宇文化及。两种文字面向不同群体，一种争取外部响应，一种暂时协调既有力量。李密仍有自己的兵与仓储，随后败于王世充，进入关中归唐。", "mi heirs t183 t185 t186", "texts agreement mi_defeat", [tong, hua, yuan]),
    ],
    xiao: [
        ("从梁明帝之女到晋王妃", "萧氏是梁明帝萧岿之女。她成长在荆州西梁宗室与母族家庭之间，后来由隋廷为晋王杨广选作王妃。梁明帝所在的西梁是当时江陵的小朝廷，有自己的宗室和官员。由两边宫廷安排的婚事，使她的经历早在杨广即位前便与南北政权往来相连。", "xiao heirs", "@v214_jiangling @v216_heir", [yang, zhao]),
        ("皇后留下了一篇《述志赋》", "萧氏在605年立为皇后，随杨广出行。后妃传在记述巡幸时录入她的《述志赋》，其中谈到居于高位的忧惧、节俭与自警。赋是作者表达处境的文体，也经史书择录。读它可以看到萧氏作为写作者留下的声音，至于她在哪次巡幸写成，现存纪传没有确切纪年。", "xiao heirs", "@v216_heir stay", [yang, zhao]),
        ("江都兵变后，她随北返队伍移动", "杨广死于江都时，萧后幸存。宇文化及所部北返，她也随队至聊城。编年记载写到江都民船被夺、队伍在彭城改用车牛运送宫人与物资；后妃传则用几句交代她后来所到之地。两种写法合读，能把个人行踪放回船户、车户和随军家属也被牵动的迁移过程。萧后的传记把她列在这一支队伍中，却没有逐日记载途中停在哪里、由谁照管。", "xiao later t185", "v50s_jiangdu_coup v50s_regime_displacement", [hua, yang]),
        ("聊城之后入突厥，贞观时回到中原", "619年窦建德攻取聊城，萧后转入其势力范围。随后突厥遣使迎她，她又转往北方，杨暕遗腹子杨政道后来也在突厥。贞观四年唐灭东突厥，萧后与杨政道归唐。由江都、聊城、突厥到唐，是十余年的辗转，不能把各阶段压成兵变后一次出走。", "xiao heirs t187", "liaocheng", [yang, hua]),
        ("曹庄相邻两墓的证据不同", "曹庄一号墓出土墓志等证据，二号墓则以墓葬形制、遗骸和高等级随葬品与文献对读辨识墓主。2013年的考古论证确认这里是杨广与萧后最后的埋葬地。相邻两墓和后妃传分别说明身后安葬和生前辗转，萧后一生的地理范围比最终葬地广得多。", "xiao tomb", "v50s_jiangdu_coup liaocheng", [yang]),
    ],
    hua: [
        ("大丞相带军北返，杨浩随行", "宇文化及在兵变后被推为首，立杨浩而自己任大丞相。离开江都时征用民船，在彭城一带水路难通，又把行装和宫人转到车牛上。《通鉴》所记杨浩画敕、百官不复朝参，可以与宇文化及决定征船和官员去留的记载对照，以分辨两人之间的实权。", "hao t185", "hao_install v50s_regime_displacement", [hao, xiao]),
        ("魏县称许与聊城败亡", "宇文化及北返途中与李密交战，受挫后至魏县，杀杨浩并自立为许帝，年号天寿。次年窦建德攻克聊城，俘获宇文化及，其政权随之结束。江都兵变、拥立杨浩与自立有相当的时间间隔；萧皇后等随行者也在聊城以后转归别处。", "hao t186 t187 xiao", "hao_end liaocheng", [hao, mi, xiao]),
    ],
}

def unique(items):
    return list(dict.fromkeys(items))

people = {p["id"]: p for p in data["people"]}
for article in data["articles"]:
    pid = article["person"]
    if pid not in readings:
        continue
    chapters = [
        dict(id=f"{pid}_v218_{index}", title=title, text=body, kind="史实与解读",
             sources=refs(evidence), events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()],
             people=related)
        for index, (title, body, evidence, linked, related) in enumerate(readings[pid], 1)
    ]
    previous = [section for section in article["sections"] if "_v218_" not in section["id"]]
    if pid == yang:
        previous = [s for s in previous if "_v216_" in s["id"] or "_v217_" in s["id"]]
    elif pid in (you, hao, tong, xiao):
        previous = []
    article["sections"] = previous + chapters
    article["sources"] = unique(s for sct in article["sections"] for s in sct["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

for item in data["sequence"]:
    pid = item["person"]
    if pid == you:
        item["transition"] = "大兴义宁朝，618年逊位于李渊"
    elif pid == hao:
        item.update(eraLabel="另立年号未见确载", transition="江都兵变后被拥立，随军北返")
    elif pid == tong:
        item["transition"] = "唐建立后在东都即位，619年被迫逊位"

for link in data["familyLinks"]:
    if link["from"] in (you, tong) and link["to"] == zhao:
        link["note"] = "杨昭与韦妃所生。" if link["from"] == you else "杨昭与小刘良娣所生。"
        link["sources"] = refs("heirs")
people[you]["note"] = "义宁朝廷以大兴为中心，江都仍由杨广及随行官署控制。杨侑逊位之后，东都才另立杨侗。"
people[hao]["summary"] = "隋文帝杨坚之孙，秦孝王杨俊之子。618年江都兵变后，宇文化及拥立他，并带他随军北行。"
people[hao]["note"] = "杨浩另立年号未见确载。天寿见于宇文化及在魏县建立许政权之后。"

reign_events = {
    yang: "yanmen v50s_famine stay v50s_wagang luokou regional v50s_changan_court v50s_jiangdu_coup",
    you: "v50s_changan_court tang",
    hao: "hao_install v50s_regime_displacement v50s_parallel_courts hao_end",
    tong: "v50s_parallel_courts agreement mi_defeat zheng",
}
context_notes = {
    you: "大兴义宁朝廷在617年设立，618年五月逊位于李渊；杨广此前仍在江都。",
    hao: "江都兵变后受立，随宇文化及北行；未见另立年号，天寿是宇文化及后来所立。",
    tong: "唐朝在大兴建立后，杨侗才在东都即位改元皇泰，619年逊位于王世充。",
}
for context in data["reignContexts"]:
    pid = context["person"]
    if pid in reign_events:
        related = [event_ids[key] for key in reign_events[pid].split()]
        context["events"] = unique(context["events"] + related) if pid == yang else related
        evidence = "later t183 t184 t185" if pid == yang else "you hao heirs t185 t186 t187"
        context["sources"] = unique(context["sources"] + refs(evidence))
        if pid in context_notes:
            context["note"] = context_notes[pid]

profile = next(item for item in data["dynastyProfiles"] if item["id"] == "sui")
section = next(item for item in profile["sections"] if item["id"] == "sui-collapse")
section["text"] = (
    "辽东征发和黄河流域灾害使许多家庭同时缺粮、缺人手。地方起兵者包括逃役者、豪强和原有官员。"
    "613年杨玄感在黎阳督运时起兵，616年杨广去了江都，东都仍由留守官办理政务。"
    "617年翟让、李密夺洛口仓开粮，窦建德在河北置官，杜伏威据历阳。各方仰赖不同的粮仓、地方官吏和人力。《食货志》记一些地区仍有仓粮，官吏却因怕获罪而不敢开仓。存粮与居民能领到粮之间，还隔着谁有权发放、谁能把粮送到饥民手里的问题。\n\n"
    "617年李渊入大兴，拥立杨侑；杨广仍在江都。618年江都兵变后，宇文化及立杨浩并带他随军北返。"
    "同年五月杨侑先逊位，唐在大兴建立，东都随后才立杨侗，改元皇泰。杨浩同年遇害，619年王世充在洛阳代隋。"
    "这不是全国在同一天完成交接：大兴、东都与北返军的号令，各自只能到达所控制的地方。"
)
section["sources"] = unique(section.get("sources", []) + refs("food t183 t184 t185 t186 t187"))
profile["sources"] = unique(profile["sources"] + section["sources"])

site = dict(
    id="v218_obj_luokou", title="洛口仓遗址", subtitle="巩义站街的兴洛仓",
    symbol="building.columns", dynasties=["sui", "tang"], people=[yang, mi, tong],
    body="洛口仓又称兴洛仓，文献记大业二年设在巩县一带，与洛阳城外的回洛仓分处两地。617年翟让、李密夺取此仓，开粮供百姓领取，东都随后派兵应对。遗址在今巩义市站街镇七里铺村一带。郑州考古部门在成果汇报中公布了遗址范围和布局的勘探进展。",
    note="文献的仓窖数、仓容与考古勘探所见是不同来源，难据任一数字还原617年开仓时的实储或领粮人数。",
    sources=refs("store survey t180 t183 mi"),
)
data["objects"] = [obj for obj in data["objects"] if obj["id"] != site["id"]] + [site]
data["version"] = 192
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
