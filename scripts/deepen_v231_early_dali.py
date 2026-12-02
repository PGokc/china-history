#!/usr/bin/env python3
"""Connect early Dali governance, regional garrisons and Du Fu's Kuizhou poetry."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (230, 231)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "people", "events", "objects", "articles", "reignContexts")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        field = "person" if table == "articles" else "id"
        row = {field: identifier}
        data[table].append(row)
        tables[table][identifier] = row
    tables[table][identifier].update(fields)
    return tables[table][identifier]


def extend(row, field, values):
    row[field] = list(dict.fromkeys(row.get(field, []) + values))


def eid(key):
    return key[1:] if key.startswith("@") else "v257_" + key


refs = dict(t="v256_next", dai="v43t_jts11", yan="v256_yan", guoy="v256_guoy", poet="v256_poet")
for key, title, page, note in [
    ("cui", "《旧唐书》卷一百一十七·崔宁传", "https://zh.wikisource.org/wiki/舊唐書/卷117#崔寧",
     "记崔宁原名旰、在剑南从军及入朝后的任职。赐名先后可与《通鉴》对读。"),
    ("zhou", "《旧唐书》卷一百一十四·周智光传", "https://zh.wikisource.org/wiki/舊唐書/卷114#周智光",
     "记周智光从军、与鱼朝恩往来、掌同华军镇直到部将倒戈。"),
    ("chang", "《旧唐书》卷一百一十九·常衮传", "https://zh.wikisource.org/wiki/舊唐書/卷119#常袞",
     "记常衮的文名、撰诏和入相经历。"),
    ("chang_new", "《新唐书》卷一百五十·常衮传", "https://zh.wikisource.org/wiki/新唐書/卷150#常袞",
     "记常衮入相后的政务和出任福建观察使后设置乡校。"),
    ("lu", "《旧唐书》卷一百二十二·路嗣恭传", "https://zh.wikisource.org/wiki/舊唐書/卷122#路嗣恭",
     "记路嗣恭在灵州任职及先前在地方办理县政的经历。"),
    ("qiuxing", "《全唐诗》卷二百三十·《秋兴八首》", "https://zh.wikisource.org/wiki/秋興八首",
     "收杜甫组诗八首，涉及夔州秋景、行旅生活及长安记忆。"),
    ("denggao", "《全唐诗》卷二百二十七·《登高》", "https://zh.wikisource.org/wiki/登高",
     "载全诗及若干异文，可与《杜工部集》并读。"),
    ("npm", "台北故宫博物院｜许初篆书杜甫《秋兴八首》", "https://digitalarchive.npm.gov.tw/Collection/Detail/2636?dep=P",
     "馆藏明隆庆三年册页，提供图像及释文，可对读后世所传诗句和篇次。"),
    ("dates", "《故宫文物月刊》｜夔州律诗编年", "https://www.npm.gov.tw/NewChineseArtDownload.ashx?bid=4499#page=11",
     "展览研究将《秋兴八首》系于766年，将《登高》系于767年，并讨论后世不同刻本。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=page, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


da, cui, zhou, chang = "t_daizong", "t_cuining", "t_zhouzhiguang", "t_changgun"
du, hong, guo = "t_dufu", "t_duhongjian", "t_guoziyi"
yu, yuan, liu, qi, yz = "t_yuchaoen", "t_yuanzai", "t_liuyan", "t_diwuqi", "t_yanzhenqing"
ying, yan = "t_guoyingyi", "t_yanwu"
autumn, climb = eid("obj_qiuxing"), eid("obj_denggao")
for pid, name, call, summary, note, keys in [
    (cui, "崔宁", "原名崔旰，由西山将领出任西川节度使",
     "在严武军中参与西山防务。严武死后与郭英乂等人争夺剑南军府，经杜鸿渐荐举，先任成都尹，后由朝廷正式任为西川节度使。",
     "《旧唐书》把赐名与早期加官合叙，《通鉴》系于768年。早年事件使用当时的名字崔旰。", "cui t yan guoy"),
    (zhou, "周智光", "由军功起家，受命镇守同、华而后兵变",
     "在关中东部领兵，曾参与抵御吐蕃。截留漕粮、杀陕州监军后，朝廷密令郭子仪出兵。他的部将在军中倒戈。",
     "陕州监军张志斌与同、华节度使周智光各有职司。周智光最后死于华州牙将之手。", "zhou t"),
    (chang, "常衮", "由撰诏、进谏入相，后来出任福建观察使",
     "代宗朝任中书舍人，曾就国子监用人、节度使进献向代宗进言。元载获罪后参与审理并入相，后来出任福建观察使。",
     "两部《唐书》叙其文名、仕历与地方办学，《通鉴》保存其对两件朝议的主张。", "chang chang_new t"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="唐肃宗与代宗朝" if pid != chang else "唐代宗与德宗朝",
        temple="", reign="", sources=evidence(keys))

rows = [
    ("finance", 766, "永泰二年正月（766）", "经济", "刘晏、第五琦分理诸道财赋",
     "朝廷按区域分授刘晏、第五琦财赋事务。刘晏管都畿、河南、淮南、江南等道，第五琦管京畿、关内、河东、剑南等道。都畿以洛阳为中心，京畿指长安附近。",
     "长安的军粮又有一部分通过江淮、汴河西运。分授财赋以后，水路转运仍须经过多处州镇，周智光截粮正发生在同年。",
     {liu:"经办都畿及江淮等道财赋", qi:"经办京畿、关内等道财赋", da:"在位时按区域分授财赋"}, "t", []),
    ("grain_seizure", 766, "永泰二年正月（766）", "经济", "周智光截留运往关中的漕米",
     "《通鉴》记周智光擅自扣留经过辖区的漕米，还在路上拦截经过的使者。同、华位于长安以东，京畿粮运要穿过各镇有兵把守的地段。",
     "朝廷恢复江淮转运之后，粮道仍需地方军府协作。账面上拨出的粮和关中仓库实际收到的粮可能有差距。",
     {zhou:"截留漕米并阻滞使者", da:"在位时粮道遭地方军府截留"}, "t zhou", []),
    ("students", 766, "永泰二年正月至二月（766）", "文化", "国子监补学生并恢复释奠",
     "上年国子祭酒萧昕上奏兴学。《通鉴》记次年正月恢复补选学生，二月命官员释奠、修国子监。释奠是学校礼仪，京师重开祭祀、补生与修缮堂舍各有进度。",
     "从萧昕奏议到补生、举行典礼与八月工程完成，可读到战后学校从恢复名额到取得教学场所的过程。",
     {da:"在位时恢复学额、学校礼仪与修缮"}, "t", []),
    ("memorial", 766, "永泰二年二月（766）", "政治", "颜真卿反对奏事先报宰相",
     "元载以官员奏事繁多为由，请规定先报告长官，再由宰相审阅。颜真卿上疏反对，认为给进言增加关口会让皇帝难知外间情形。随后他被贬为峡州别驾。",
     "争论关系到地方消息和官员意见经谁送达御前。县州常规文书与官员向皇帝奏事，在这场争议里有具体的职权区别。",
     {yz:"上疏反对并被外贬", yuan:"提出改变奏事流程", da:"在位时收到颜真卿奏疏"}, "t", []),
    ("zizhou", 766, "永泰二年三月（766）", "军事", "崔旰在梓州击败张献诚",
     "唐廷派杜鸿渐处理剑南军府争斗，又命张献诚兼领东川，授崔旰茂州刺史、西山防御使。张献诚与崔旰在梓州交战，张部战败，节度使所持的旌节也被夺走。",
     "旌节是朝廷授予军帅的权力标志。梓州败讯传出后，杜鸿渐改变入蜀时与崔旰交涉的办法。",
     {cui:"以所部击败张献诚", hong:"受命入蜀处理争端", da:"同时任命两方军职"}, "t cui", []),
    ("chengdu", 766, "永泰二年八月（766）", "政治", "杜鸿渐入成都，崔旰受任成都尹",
     "杜鸿渐得知张献诚战败后先遣人接触崔旰。到成都后将州府事务交崔旰，并荐他任节度使。朝廷这时授崔旰成都尹、西川节度行军司马，另任各方将领为本州刺史。",
     "766年任成都尹和行军司马，767年才正式领西川节度。两个任命显示唐廷先承认崔旰主持成都事务，再调整两川的军权。",
     {hong:"到成都后荐举崔旰", cui:"受任成都尹、西川节度行军司马", da:"下诏调整剑南用人"}, "t cui", []),
    ("academy", 766, "永泰二年八月（766）", "文化", "国子监修成，常衮反对鱼朝恩主管",
     "国子监堂舍修成并举行释奠，鱼朝恩登席讲《周易》，借其中典故讥刺宰相。随后唐廷命他主管国子监事务。中书舍人常衮上言，应让有经学声望的人担任这项职务。",
     "同一年先恢复学校，再起何人主管的争论。国子监内既有礼仪与讲学，也有关于学官资格和宦官职权的朝议。",
     {yu:"讲《周易》，后判国子监事", chang:"上言反对这项任命", yuan:"在场听讲的宰相", da:"任命鱼朝恩"}, "t chang", []),
    ("tribute", 766, "永泰二年十月（766）", "经济", "常衮劝代宗拒收节度使寿礼",
     "代宗生辰，诸道节度使进献金帛、衣服、珍玩和马匹。常衮上言，地方长官送来的厚礼要从辖下筹措，建议朝廷退回，代宗未从。",
     "史书保存的是常衮对筹礼负担的质疑。各地究竟如何筹措以及哪些人出钱，须有分地账册才能进一步判断。",
     {chang:"请求退回各镇进献", da:"收取诸道寿礼"}, "t chang", []),
    ("tax_end", 766, "大历元年十一月（766）", "经济", "代宗改元大历，停止京兆什一税",
     "冬至，代宗大赦改元大历，并停京兆尹第五琦实行的什一税。此法前一年施行，《通鉴》记百姓苦于负担，有人逃亡。",
     "同一个公元766年，年初仍称永泰二年，冬至改用大历。这里所停的是京兆这项征税办法，地方财赋仍由原有官署经办。",
     {da:"改元并下令停止什一税", qi:"前一年推动京兆什一税"}, "t dai", []),
    ("zhou_break", 767, "大历元年十二月（767）", "政治", "周智光杀陕州监军张志斌",
     "周智光与陕州刺史皇甫温有隙，又因张志斌责问军中纪律而将其杀害。朝廷随后遣使加官，周智光仍要求增加辖州。郭子仪一度请求讨伐，未获批准。",
     "周智光此时据同、华，陕州由他人治理。他要求兼得陕、虢等五州，是扩大既有辖区的要求。唐历大历元年十二月已进入公元767年。",
     {zhou:"杀张志斌并要求增加辖地", guo:"一度请讨未获准", da:"在用兵前一度遣使授官"}, "t zhou", []),
    ("zhou_end", 767, "大历二年正月（767）", "军事", "郭子仪奉密诏出兵，周智光部将倒戈",
     "代宗密令郭子仪讨周智光，郭子仪派浑瑊、李怀光驻兵渭上。周智光部将李汉惠率众归降，华州牙将姚怀、李延俊杀周智光并献首。",
     "部将先后脱离周智光，使朝廷得以结束兵变。此后往来潼关的百姓仍遇到另一支军队趁机抢掠。",
     {zhou:"在华州被部将所杀", guo:"受密诏调军", da:"下令讨周智光"}, "t zhou", []),
    ("huazhou", 767, "大历二年正月（767）", "社会", "李忠臣借收华州之名，军士沿途抢掠",
     "周智光死后，入朝的淮西节度使李忠臣以接收华州为由带兵进入。史书说潼关至赤水一带财物和牲畜被掠，一些地方官员也陷于饥困。朝廷随后在潼关置镇兵。",
     "周智光部将倒戈、李忠臣部抢掠和朝廷设潼关镇兵，是同一个月的三步。军府归朝以后，沿途村镇仍需面对财物损失和供给中断。",
     {da:"在位时另置潼关镇兵", guo:"先前受命处置周智光"}, "t", []),
    ("alliance", 767, "大历二年四月（767）", "政治", "唐廷在兴唐寺再次与吐蕃盟誓",
     "代宗遣宰相和鱼朝恩在兴唐寺与吐蕃会盟。765年春曾在同一地点议盟，同年秋郭子仪另在泾阳和回纥重新定约。",
     "兴唐寺重盟的对方是吐蕃。秋天吐蕃出兵灵州，说明这次春盟未能维持当年西北边境的安定。",
     {da:"遣宰相与鱼朝恩参加", yu:"参加兴唐寺会盟"}, "t", []),
    ("two_circuits", 767, "大历二年七月（767）", "政治", "剑南分领东川与西川，崔旰正式领西川",
     "年初朝廷在遂州设东川观察使。六月杜鸿渐自成都入朝，再荐崔旰接掌西川。七月朝廷正式任崔旰为西川节度使，并以杜济为东川节度使。",
     "从设置观察使到任命两位节度使，可见朝廷分步处理两川。与764年由严武一人领两川相比，成都与东川此时分设军帅。",
     {cui:"正式任西川节度使", hong:"返京奏陈并举荐崔旰", da:"分别任命东川、西川节度使"}, "t cui", []),
    ("temple", 767, "大历二年七月（767）", "社会", "鱼朝恩兴建章敬寺，高郢上书论役",
     "鱼朝恩请求用先前受赐的庄地建寺，为章敬太后祈福。进士高郢两次上书，称工程催得急，役夫有人因赶工不及受罚，请代宗体察役夫处境。",
     "高郢奏疏表述的是反对者见闻。《通鉴》另记工程调取京城及附近宫馆建材。由两类记载可追问大型工程的征役和用材。",
     {yu:"提出以赐庄建章敬寺", da:"在位时收到高郢上书"}, "t", []),
    ("lingzhou", 767, "大历二年九月至十月（767）", "军事", "吐蕃围灵州，路嗣恭在城下迎战",
     "吐蕃军秋季围灵州，京师戒严，郭子仪自河中出兵，转镇奉天。十月，朔方节度使路嗣恭在灵州城下作战，吐蕃军随后退去。",
     "灵州在黄河河套南缘，奉天在长安西北。驻守京畿的郭子仪与守灵州的路嗣恭各有防区，迁镇和城下战斗是两项行动。",
     {guo:"由河中出兵后移镇奉天", da:"在位时令京师戒严"}, "t lu", []),
    ("kuizhou", 766, "永泰二年秋（766）", "文化", "杜甫在夔州写《秋兴八首》",
     "杜甫从成都沿长江东下，途中曾留居云安，后来到夔州。组诗把白帝城附近的秋景、渔人、赶制寒衣的砧声，和对长安宫苑与战后人事的记忆写在一起。",
     "诗中能听见黄昏时的捣衣声，也能读到远地传来的战争消息。八首的视线反复在夔州和长安之间移动，适合从第一首一路读到第八首。",
     {du:"旅居夔州期间写作组诗"}, "qiuxing dates poet", [autumn]),
    ("denggao_event", 767, "大历二年秋（767）", "文化", "杜甫在夔州写《登高》",
     "杜甫在夔州写下七言律诗《登高》。诗的前半从猿声、回旋的鸟群写到落叶和长江，后半再落到长年在外、多病和独自登台。",
     "同在夔州，《秋兴八首》跨八首来回书写京城与峡江，《登高》用一首诗写完从远景到身体感受的移动。",
     {du:"写作《登高》"}, "denggao dates", [climb]),
]
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", eid(key), title=title, year=date, sortYear=year, kind="历史事件",
        category=category, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=objects)
tables["events"][eid("zhou_break")]["lunarYear"] = 766

put("objects", autumn, title="《秋兴八首》", subtitle="从白帝城的暮砧读到长安的宫苑",
    image=None, symbol="book.closed", people=[du], dynasties=["tang"],
    body="从一城的秋声开始\n\n第一首写枫林、峡江与白帝城，结尾转向“寒衣处处催刀尺，白帝城高急暮砧”。砧是捣衣用的石具。入秋备寒衣原是身边常事，刀尺与暮砧将忙碌的居民写进了秋景。\n\n八首怎样接在一起\n\n第二、三首继续写夔州秋日，孤城落日、江楼和捕鱼人在眼前。第四首以长安局势反复变化转入追忆。后几首写宫阙、曲江、昆明池和城南游地，又不时把读者带回峡江。可以把第一首与写瞿塘峡、曲江的诗并读，体会眼前地点如何牵动远处记忆。\n\n从后世册页看诗的流传\n\n明代许初在1569年以篆书录写这组诗。对照台北故宫博物院的册页释文与《全唐诗》，可看到写法和篇次有异。例如《全唐诗》第六首开头写瞿塘峡与曲江，许初册页把这首题为第七。整组诗的通读可从《全唐诗》入手，明代书迹保留了另一种传本面貌。",
    note="作于766年秋。可在馆藏出处阅览许初册页图像和逐页释文。", sources=evidence("qiuxing dates npm"))

put("objects", climb, title="《登高》", subtitle="八句七律，从长江写到久客与多病",
    image=None, symbol="book.closed", people=[du], dynasties=["tang"],
    body="开篇怎样写峡江\n\n首联从风、猿声写到水边沙洲和回翔的鸟，两句就交代了高处的视野与声音。第二联把向下飘落的叶子和不断奔来的江水并置，远近与动势都有变化。\n\n如何从景转到人\n\n颈联写“万里悲秋常作客，百年多病独登台”。长期离家、秋天、患病和独处叠到两句里，收束到末句放下酒杯的动作。把《登高》和《秋兴八首》第一首并读，同样是江秋，组诗以制冬衣的声音收尾，《登高》落在诗人自己的动作上。\n\n读到的字为什么会不同\n\n传本在个别字词上有异，如“渚清”的“清”有异文。这里采用较常见的读法，原文链接同时列出异字。诗作约系于767年夔州秋日。",
    note="出处链接收录全诗和异文。", sources=evidence("denggao dates"))

event = tables["events"]["v256_jian_nan"]
extend(event, "people", [cui])
event["peopleRoles"][cui] = "率西山军进据成都，后获赐名崔宁"
extend(event, "sources", evidence("cui"))

chapters = {
    cui: [
        ("从剑南步卒到西山将领", "崔宁出身卫州，原名崔旰。做过符离县令后，一度没有获得新任，转到剑南从军。他曾随李宓南征，兵败后回到成都，后来又在崔圆、裴冕及严武所领的军府任事。西山衔接成都平原与山地边防。严武用崔旰守这一线，他手下的军队便有了长期共事的将领和既有的防区。", "cui yan", "@v256_danggou @v256_jian_nan", [yan]),
        ("军帅死后，粮饷先起争端", "765年严武死后，朝廷派郭英乂接任。郭英乂与崔旰互不信任，西山粮饷受到限制，郭英乂又出兵。崔旰获胜后进据成都，郭英乂出奔后遇害。邛州、泸州、剑州的将领先后举兵反对崔旰。占据成都和号令两川之间还有距离，城外军队也有各自的地盘与粮道。", "t cui guoy", "@v256_jian_nan", [ying,da]),
        ("梓州战败怎样改变谈判", "朝廷用张献诚兼东川、用杜鸿渐赴西川，同时授崔旰茂州和西山职务。766年张献诚败于梓州，杜鸿渐入蜀前先遣使联系崔旰，到成都后把州府事务交给他。编年史还记下崔旰迎接宰相时送礼。杜鸿渐的荐举促成唐廷授崔旰成都尹、西川节度行军司马，这时朝廷仍留着节度使的任命。", "t cui", "zizhou chengdu", [hong,da]),
        ("两川分设与赐名的先后", "到767年，唐廷先在遂州设东川观察使。杜鸿渐回京后再次荐举，七月崔旰正式任西川节度使，杜济领东川。来年崔旰入朝，泸州刺史杨子琳趁机突入成都。《通鉴》在这次任命与调度中记朝廷赐名宁，命他回镇。《旧唐书》把赐名和早期任成都尹合叙，读到崔旰、崔宁，可以沿着同一人的仕历核对。", "t cui", "chengdu two_circuits", [hong,da]),
        ("回到长安后又有哪些职务", "大历末崔宁入朝，任司空、同平章事等职，后来还参与朔方事务。德宗遇泾原兵变奔奉天，崔宁稍后赶到行在。按《旧唐书》，卢杞、王翃指他与朱泚私通，所用书信是构陷，他随即被杀。史传中的指控、皇帝的处置和事后归还家产各有记载，不能从处置本身推定指控属实。", "cui", "two_circuits @v60t_m05", ["t_dezong"]),
    ],
    zhou: [
        ("军功与监军人脉", "周智光擅骑射，早年从普通军士升为将领。《旧唐书》记他在鱼朝恩镇陕州时与其亲近，又记他参与关中御敌，逐步领同州、华州。长安东面的同、华有通往黄河渡口和潼关的道路。取得这些州的军权，使周智光可以在首都近旁独立调兵，也能影响向关中输送的货物。", "zhou t", "@v256_fengtian_765 grain_seizure", [yu,da]),
        ("从军镇报复到拦截粮运", "周智光与杜冕有旧怨，本传记他出兵鄜州，杀刺史张麟并害及杜冕亲属，又焚烧民居。766年初，他在华州集结部众，截留输往关中的漕粮，屡阻各镇来使。编年史所载米数和被害人数反映后人掌握的记录，搜括对象却很清楚，既有经过的官府运输，也有附近州县居民。", "zhou t", "grain_seizure finance", [da,liu]),
        ("杀监军后朝廷先遣使授官", "唐历大历元年十二月，陕州监军张志斌由陕州入奏。周智光因张志斌责其部下不肃而杀他。代宗一度派人授官，周智光仍要求加陕、虢、商、鄜、坊。此时同、华已有驻军，所请五州大多不由他统辖。郭子仪请求出兵没有立即获准，直到下一个唐历月，朝廷才密诏讨伐。", "zhou t", "zhou_break zhou_end", [guo,da]),
        ("部将何时离开周智光", "接到密诏，郭子仪令浑瑊、李怀光驻渭上。李汉惠从同州率人投降，原军府内的其他将领也动摇。朝廷下诏把周智光贬为澧州刺史，华州牙将姚怀、李延俊随后杀他献首。从出兵消息、部将离去，到周智光死在本镇，可以看到同、华军并非只随一名将领取舍。", "zhou t", "zhou_end", [guo,da]),
        ("一场兵变如何牵连沿路居民", "朝廷接管华州前后，淮西节度使李忠臣以接收地方为名，所部从潼关到赤水抢掠财物和牲畜。《通鉴》还写到有官吏衣不蔽体或多日不能进食。唐廷随后另置潼关镇兵。兵变平息、确定谁守要道、居民重新取得衣食是三件不同的事，史书只给出了其中若干节点。", "t zhou", "zhou_end huazhou", [da,guo]),
    ],
    chang: [
        ("经手诏书的中书舍人", "常衮字夷甫，以文章知名。入仕后经手诏令文书，代宗朝做中书舍人，与同时撰诏的杨炎并称。知制诰指参与起草诏敕等文书，任职者也可能因日常接近机要而就具体人事进言。《旧唐书》把常衮的文名和官职列在一起，《通鉴》又保存他对国子监与外镇进献的意见。", "chang chang_new t", "academy tribute", [da]),
        ("国子监修成后谁来管", "安史之乱中京师学舍颓坏，部分堂屋被军士借用。萧昕先上奏兴学，朝廷补学生、行释奠，再命官员修复学校。766年八月，鱼朝恩在此讲《周易》，随后得命主管国子监事务。常衮主张这项职事宜选有经学声望的人。学校重开、军官参与听讲和任命主管，是同一场整顿中的几个层次。", "t chang", "@v256_school students academy", [yu,da]),
        ("皇帝寿礼从哪里来", "同一年十月，诸道节度使为代宗生辰献金帛、马匹与器用。常衮问这些礼物的成本由谁承担，指出节度使得从辖区内筹取，建议代宗退还，未获采纳。奏议把朝廷上的一场礼仪与州县百姓可能承受的负担连起来。同年朝廷停止京兆什一税，两件事可并读，理解当时围绕百姓负担的不同争论。", "t chang_new", "tribute tax_end", [da,qi]),
        ("从议论朝政到主持朝政", "777年元载获罪，常衮与刘晏、李涵等受命审理，随后与杨绾同入相。杨绾去世后，常衮继续执政。《新唐书》记他上奏停给宰相家的内厨食，也记他在人事及官员给俸上受到非议。两类记载跟早年劝罢寿礼的事互相参照，可以看到取用公费及取舍官员各有争议。", "chang chang_new", "tribute", [da,yuan,liu]),
        ("出京之后怎样办学", "德宗即位后，常衮因与崔祐甫争执出京，后来任福建观察使。《新唐书》记他设置乡校，让士子练习文章，还亲自讲导。史书把福建贡士的变化和这些措施连写。具体各州已有怎样的讲习和贡举传统，需要地方材料辨明。这里能确认的是他到任后的办学举措，与早年议论国子监的经历相接。", "chang chang_new", "students academy", ["t_dezong"]),
    ],
    da: [
        ("大历改元前后的财赋与边地", "766年初唐廷分授刘晏、第五琦经办诸道财赋。同华截粮、京兆什一税争议，也发生在恢复运输和筹措本地用度的过程中。十一月改大历并停什一税。到次年，代宗密令郭子仪处置周智光，同时把成都与东川分别委任。朝廷对两个地方军镇采取了不同办法。", "t dai cui zhou", "finance grain_seizure tax_end zhou_end two_circuits", [cui,zhou,liu,qi]),
    ],
    du: [
        ("从云安走到夔州", "从成都离开后，杜甫沿长江向东，曾在云安停留，继而到夔州生活。766年的《秋兴八首》从巫峡、白帝城和捣衣声写起，又将曲江与瞿塘峡并置。767年秋的《登高》则由急风、落叶和江水转到久客、多病。两篇并读可以分辨峡江附近的生活细节、诗人的身体感受与他从远方得到的朝廷消息。", "poet qiuxing denggao dates", "@v256_du_journey kuizhou denggao_event", []),
    ],
    hong: [
        ("奉诏入蜀，先取得谈判机会", "杜鸿渐受命领西川节度并处理两川争斗。张献诚在梓州战败后，他先从蜀境派人联络崔旰，入成都以后把州府事务委给崔旰。766年唐廷先任崔旰为成都尹兼行军司马。次年杜鸿渐入朝当面陈说利害，崔旰才领西川节度，杜济领东川。两个任命可分别核查。", "t cui", "zizhou chengdu two_circuits", [cui,da]),
    ],
    yz: [
        ("为什么反对先经宰相审阅奏事", "元载建议百官如有事情要奏，先请长官裁决，再报宰相，最后送皇帝。颜真卿援引唐太宗时的规定，谈官员有急事如何直接奏闻，也以天宝末年朝廷难知外情为例。他当时任刑部尚书，上疏后被贬峡州别驾。这是他由在京任职转到地方的一次具体变动。", "t", "memorial", [yuan,da]),
    ],
    yu: [
        ("讲经、学校与章敬寺", "国子监修成后，鱼朝恩讲《周易》讥刺宰相，随后受命主管国子监，引来常衮反对。次年他请用赐庄为章敬太后建寺，又有高郢上书批评工程征役过急。两次进言各有缘由，一次关乎学校用人，一次涉及工程催役。鱼朝恩在这两件事中都能直接奏请代宗。", "t chang", "academy temple", [chang,da]),
    ],
}
reading_titles = {
    cui: "崔宁与剑南两川",
    zhou: "周智光与同华兵变",
    chang: "常衮的奏议与仕途",
}
for pid, parts in chapters.items():
    person = tables["people"][pid]
    if pid in reading_titles:
        article = tables["articles"].get(pid, {})
        put("articles", pid, title=reading_titles[pid], dek=person["summary"],
            sections=article.get("sections", []), sources=article.get("sources", []))
    article = tables["articles"][pid]
    prefix = f"{pid}_v257_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body,
                                        kind="史实与解读", people=people, sources=evidence(keys),
                                        events=[eid(link) for link in links.split()]))
    extend(article, "sources", [source for row in article["sections"] for source in row["sources"]])
    extend(person, "sources", article["sources"])

relations = [
    (da, cui, "经杜鸿渐荐举后接掌西川的将领", "先后任命成都尹与西川节度使的皇帝",
     "766年授成都尹兼西川节度行军司马，767年授西川节度使。", "t cui"),
    (da, zhou, "据同华、后遭密诏讨伐的节度使", "在位时下诏出兵的皇帝",
     "代宗密诏郭子仪讨周智光，周智光后被部将杀死。", "t zhou"),
    (da, chang, "曾对国子监和诸镇进献进言的官员", "接到常衮奏议、后来任命他为相的皇帝",
     "常衮在大历初上言国子监用人及诸镇寿礼，元载获罪后入相。", "t chang"),
    (hong, cui, "在成都主持州府事务的西山将领", "入成都议和并荐举自己的宰相",
     "梓州交战后，杜鸿渐在成都委崔旰主州府事，次年入朝再次荐举。", "t cui"),
    (guo, zhou, "所奉密诏中的讨伐对象", "奉诏调兵的唐军主将",
     "郭子仪兵驻渭上后，同华部将相继离开周智光。", "t zhou"),
]
period = "永泰末与大历年间"
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

ctx = tables["reignContexts"][da]
extend(ctx, "events", [eid(row[0]) for row in rows])
extend(ctx, "people", [cui, zhou, chang])
extend(ctx, "sources", evidence("t cui zhou chang lu qiuxing dates"))

data["version"] = 231
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
