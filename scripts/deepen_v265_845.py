#!/usr/bin/env python3
"""Document religious policy, daily life and state finance in 845."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (264, 265)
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
    return key[1:] if key.startswith("@") else "v291_" + key

refs = dict(diary="v287_diary4", zhong="v290_zhong", ministers="v290_ministers",
            prior="v290_ann", compare="v290_compare")
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八上·会昌五年", "https://zh.wikisource.org/wiki/舊唐書/卷18上#會昌五年",
     "载祠部检括、七月并省敕和八月制书，以及悲田养病坊、钱谷分职之议。"),
    ("chron", "《资治通鉴》卷二百四十八·会昌五年", "https://zh.wikisource.org/wiki/資治通鑑/卷248",
     "载义武借粟、吴湘覆按、并省佛寺、昭义军变与备边库等事。"),
    ("memorial", "李德裕《贺废毁诸寺德音表》", "https://www.shidianguji.com/zh/book/SK2274/chapter/1m1f6izmdj0vi",
     "《会昌一品集》存朝臣贺表，可核其合计口径及田产数异文。"),
    ("mint", "上海博物馆·开元通宝（背蓝）", "https://www.shanghaimuseum.net/mu/frontend/pg/article/id/CI00000457",
     "藏品径23.89毫米，铜质，背有蓝字及三朵云，可在馆方页面察看钱面。"),
    ("national", "中国国家博物馆·唐代各类铜钱及会昌开元",
     "https://www.chnmuseum.cn/zp/zpml/201812/t20181218_25624.shtml",
     "介绍唐代通宝与会昌五年开元钱的背文，有馆藏器物图。"),
    ("south_pavilion", "杜牧《杭州新造南亭子记》", "https://www.shidianguji.com/book/SBCK162/chapter/SBCK162_292",
     "杜牧在宣宗朝回顾会昌宗教政策，也转录其后恢复寺院的措辞。"),
    ("hong", "《新唐书》·卢弘宣传", "https://www.shidianguji.com/book/LS0017/chapter/LS0017_1088",
     "记飞狐储粟、义武借粮，以及卢弘宣历任与家祭著述。"),
    ("wei", "《新唐书》卷一百七十七·韦博", "https://zh.wikisource.org/wiki/新唐書/卷177#韋博",
     "载御史籍财、河东幕职、议废佛及灵武差遣。"),
    ("yang", "《新唐书》卷一百六十·杨敬之", "https://zh.wikisource.org/wiki/新唐書/卷160#淩子_敬之",
     "载杨敬之国子祭酒等履历、《华山赋》、荐项斯及家族。"),
    ("case", "《旧唐书》卷一百七十三·李绅与吴湘案", "https://zh.wikisource.org/wiki/舊唐書/卷173#李紳",
     "官传记有原来审判、覆推、吴汝纳申诉及宣宗朝再问。"),
    ("dey", "《旧唐书》卷一百七十四·李德裕", "https://zh.wikisource.org/wiki/舊唐書/卷174",
     "可参看宰相兼使、韦弘质上疏和后来李德裕官职的变动。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wu, dey, en, zhong, lishen, lishi, du, xuan, lihui, shi, zai, lujun, zhang, mu, bai, qiu = (
    "t_wuzong", "t_lideyu", "t_ennin", "t_liuzhongying", "t_lishen_tang", "t_lishi_wenzong",
    "t_ducong_tang", "t_cuixuan_tang", "t_lihui_tang", "t_shixiong_tang", "t_wangzai_tang",
    "t_lujun_tang", "t_zhangzhongwu", "t_dumu_tang", "t_baiminzhong", "t_qiushiliang",
)
zhao, wei, hong, yang, xiang = (
    "t_zhaoguizhen", "t_weibo_tang", "t_luhongxuan", "t_yangjingzhi", "t_wuxiang_jiangdu",
)
policy, totals, journey, metal, coin, welfare, drought, trial, funds, belief = [
    eid("obj_" + key) for key in ("policy", "totals", "journey", "metal", "coin", "welfare", "drought", "trial", "funds", "belief")
]
profiles = [
    (zhao, "赵归真", "曾出入宫廷，武宗朝受道门教授之称",
     "敬宗朝已见于宫廷记载。会昌四年受道门教授职名，后参与武宗朝的崇道活动，受到李德裕、敬晦等奏谏。", "宫廷举措可据官书、日记相证，传闻和宗教立场须另辨。", "ann chron prior diary", "赵归真与武宗朝的宫廷崇道"),
    (wei, "韦博", "主客郎中，曾对废佛令提出异议",
     "进士出身，历御史和河东判官。会昌五年僧尼改由主客管理之际，曾进言要求缓和，后来受灵武差遣。", "", "wei chron ann", "韦博在主客司为何劝缓"),
    (hong, "卢弘宣", "义武节度使，旱时以飞狐储粟供人借取",
     "曾奉命分道赈恤，历东川、义武等地。会昌五年北方旱时，许军民就地借取飞狐粟，约秋后偿还。", "卢弘宣和昭义事中奉命宣慰的卢弘止是两人。", "hong chron", "卢弘宣怎样让储粟在旱时到军民手中"),
    (yang, "杨敬之", "曾掌国学，圆仁离京时为他致书沿途州县",
     "进士出身，历屯田、户部郎中、国子祭酒及大理卿。著《华山赋》，曾称赏项斯诗作。会昌五年圆仁出长安，得到他的书信与帮助。", "", "yang diary", "从《华山赋》到送行书信，读杨敬之"),
    (xiang, "吴湘", "扬州江都县官，武宗朝受审，宣宗朝重问",
     "淮南节度使李绅审其侵用程粮钱与涉婚指控。御史覆按对婚案部分有疑，朝廷仍处死吴湘。其兄吴汝纳在宣宗初申诉。", "纪传对官名和判案过程有异文，颜悦一家的身份是复核争点之一。", "case chron zhong", "吴湘案中，原审与覆按争的是什么"),
]
for pid, name, call, summary, note, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=[])

topics = [
    (policy, "寺院如何从清查走到并省", "祠部登记、两京留寺及地方限额", [wu, dey, zhao, wei, en], "doc.text",
     [
         ("朝廷先查什么", "会昌五年春夏间，祠部奉命检括寺院、兰若和僧尼。武宗本纪把检括列在四月，编年记奏报在五月。祠部是当时办理僧籍等事务的官署。"),
         ("两京分别保留多少", "七月中书所拟和武宗最后答复有别。《旧唐书》记两京原则上每街留两所，每寺三十人。长安左街列慈恩、荐福，右街列西明、庄严。地方按州镇等级另有限额，编年又记东都与部分州镇后来减额。"),
         ("并省与改隶如何影响其他人", "废寺有期限，御史分道督促。部分僧尼归入州县民籍，所留僧人改隶主客。制书还涉及大秦、穆护、祆等名目，须按制度措辞与不同宗教的史料各自查证。"),
     ], "ann chron compare diary"),
    (totals, "会昌制书中的数字能读出什么", "把寺院、人口与田产的统计口径分开", [wu, dey, wei, mu], "doc.text",
     [
         ("寺和兰若在文书里分列", "八月制书分别列被拆的寺四千六百余所和招提、兰若四万余所。李德裕贺表合计约四万六千六百所。早先祠部检括也曾列出相近数值，检括与宣布结果的文书性质不同。"),
         ("两税户数字不只有僧尼", "诏记还俗僧尼二十六万五百人，又另记寺中奴婢十五万编入两税户。贺表以两类合计四十一万余人，相关户籍身份仍各有来由。两税户在此指纳入按两税法编管的户籍。"),
         ("土地数字为何相差很大", "本纪所载制书作数千万顷，传世贺表作约数千顷。没有相同口径的逐州清册，不能从二者得出可信的全国确数。这里同时保留两说，并用诏书与贺表说明各自出处。"),
     ], "ann chron memorial compare"),
    (journey, "圆仁离开长安，如何把经书带到海边", "改服、通行文书、沿途赠物与候船", [en, yang, wu], "doc.text",
     [
         ("离京前先怎样安置经书", "日记载无唐朝祠部牒的外来僧也被纳入还俗例。圆仁把抄得的经论、仪轨和曼荼罗等同衣服整理成四笼，买三头驴待行。他最担心所抄经书不能随身携走。"),
         ("谁让这段旅程能够继续", "五月十三日改俗服，十四日赴京兆府取牒，十五日由春明门出城。杨敬之给了五通书状等，让他递给沿途相识的官员。李元佐等备有行资，地方州县则依牒递送。"),
         ("到海边还要解决什么", "圆仁六月过汴州、泗州一带，日记称部分水路须自己雇船，自备程粮。八月到登州，在文登县进入管理当地新罗人户的机构辖地，经张咏帮助留待归船。他到847年才渡海归国。"),
     ], "diary yang"),
    (metal, "废寺铜、铁、金银和木料去了哪里", "按诏书看钱炉、农具、官署与太庙", [wu, dey, lishi, zhong], "doc.text",
     [
         ("铜和铁分别进哪类作坊", "七月敕议载铜像、钟磬交盐铁使用于铸钱，铁像交当地铸农具；金、银及鍮石诸像归度支处理。物料各类用途出于当时文书，后续执行须参照各地材料。"),
         ("收缴怎样涉及民户", "同一道文书还命民户金属造像限期纳官，并分别处置土、木、石一类造像。圆仁到登州后记有人对金属像剥取金层、称量登记，呈现沿途所见与所闻。"),
         ("拆下的木料为何又用于营造", "编年记废寺建筑材料可补官署和驿舍，东都太庙也议及利用废寺料。武宗本纪十月单记准取定觉寺殿材在武牢关一带建昭武庙，李石负责从东都选画工修饰旧塑。"),
     ], "ann chron diary national"),
    (coin, "会昌开元通宝", "以上海博物馆藏开元通宝（背蓝）为例", [wu, zhong, lishen], "circle.circle",
     [
         ("钱面和钱背分别看什么", "会昌五年新铸的钱正面仍写开元通宝。上海博物馆藏背蓝一例为铜质圆钱，径23.89毫米。钱背有蓝字和三朵云，可由馆藏图对照辨认。"),
         ("为什么读钱背的字", "国博将多见州名背文的这类钱称为会昌开元。背文可以提示铸地或版别的线索，解释单枚钱仍需结合钱文、铸造特征与馆方的著录。"),
         ("铸钱材料从何而来", "并省寺院时朝廷将废寺铜像、钟磬交盐铁使铸钱。柳仲郢本传还留下京畿钱模加字的争议，有助于了解地方铸行的不同做法。馆藏铜钱可见器形和背文，目前没有该枚用铜来源的逐件记录。"),
     ], "mint national ann zhong"),
    (welfare, "僧尼还俗后，谁来维持养病坊", "寺田、粥料和接替主持的人", [wu, en, dey], "doc.text",
     [
         ("原来的照护为什么中断", "十一月敕把悲田养病坊缺人主管与僧尼还俗连在一起。文书特别担心残疾者失去食物支给。这是宗教管理变化波及地方照护的具体一例。"),
         ("朝廷准备用什么支持照护", "敕给两京养病坊一定寺田，州府按七至十顷选拨，并让各地选年长者经办，以作粥料支给。田产收益、主持人和直接救济，在这条敕令里互相关联。"),
         ("怎样判断实际供给", "本纪保留政策和额度，未记每处坊的负责人、租粮和每日供给。登记办法与真实生活之间，可同读圆仁关于还俗者缺衣少食的观察，但两处材料所记的人群未必相同。"),
     ], "ann diary"),
    (drought, "飞狐的储粟为何让军民自己来取", "运输成本、旱时借粮与秋后偿还", [hong, wu, "t_wangyuankui"], "doc.text",
     [
         ("粮食就在关外，运来却未必划算", "朝廷拨给义武的粮食储在飞狐以西。《资治通鉴》记三十万斛，卢弘宣估算转输费用高，先让官吏就地看守。大额拨给与实际到仓之间还有运输和人力。"),
         ("旱年为何改作借给当地人", "易、定一带遇旱，卢弘宣允许军民自行赴储粮地取粮，约秋熟后偿还。本传也记秋后有所收回。这类做法把集中转输改成近需要者分取，并用后来粮收补军需。"),
         ("邻镇的记载各有范围", "编年用成德、魏博饥与易定相比，列传另举幽、魏。两书都突出易定的处理，但周边各镇受灾轻重、粮食损耗和各户借额没有同一套清册。"),
     ], "chron hong"),
    (trial, "吴湘案为什么经历两朝复审", "程粮钱、婚案身份与不同审理意见", [xiang, lishen, zhong, dey, wu], "doc.text",
     [
         ("原来控告什么", "淮南节度使李绅所办吴湘案牵涉程粮钱，也牵涉吴湘迎娶颜悦女时颜家身份、婚姻经过和有关财物如何计赃。后者关系到地方官是否恃权强婚及推定罪责。"),
         ("覆按确认和质疑了什么", "编年记御史崔元藻等核查后确认侵用程粮钱，却发现颜悦曾任军府牙推，原审关于身份和婚案的部分需要复核。覆按官遭贬，柳仲郢等奏争；武宗朝仍按原报处死吴湘。"),
         ("兄长申诉与后来责任", "吴湘兄吴汝纳在宣宗朝申诉，朝廷再次核问。李绅本传和《资治通鉴》在覆按评价上有不同立场。读案宜分清事实证据、罪名的轻重、判决过程及事后追责。"),
     ], "case chron zhong"),
    (funds, "备边库和宰相兼财计为何引起讨论", "专库收入、边费和权责边界", [dey, wu, du, lihui], "doc.text",
     [
         ("专库拟固定哪些收入", "会昌五年九月，编年记李德裕请设置备边库。户部和度支、盐铁按岁缴钱帛，诸道进助军用的财货也入库，另由度支郎中勾管。次年另有减额安排。"),
         ("为何有人反对宰相再管钱谷", "前一年朝廷整合度支、盐铁、转运。韦弘质认为中书权重，主管政务者不宜同时兼领三司钱谷。李德裕反驳说布置职任是皇帝的权限，并对韦弘质的进言动机提出指责。"),
         ("能确认这些款项已入库吗", "库制奏文说明拟如何筹财和分配权力，尚不是已收账册。韦弘质后来遭贬，表明当时关于财权归属的争论有直接政治后果。"),
     ], "ann chron dey"),
    (belief, "在宫中崇道与朝臣议论之间", "赵归真、刘玄静与望仙台", [zhao, wu, dey, zhong, en], "doc.text",
     [
         ("原有道门职衔怎样接续", "赵归真曾进入敬宗宫廷，武宗时获得道门教授称号。会昌五年武宗营望仙设施，诸书对观、台、楼用名与工程月次不一。官书和圆仁日记都保留宫廷仪式的记录。"),
         ("奏谏集中在哪里", "武宗本纪写李德裕指出赵归真曾出入敬宗宫中、外廷有疑虑。武宗表示道谈用于排遣，军国事务仍问宰臣。柳仲郢本传则记他对望仙台的营筑反复进谏。"),
         ("受礼遇的道士各有去就", "本纪载赵归真荐罗浮道士邓元起。《资治通鉴》又记衡山道士刘玄静受号崇玄馆学士，后来固辞归山。史臣对政策因素各有解释，制度与参与人员仍宜按可核事项分开读。"),
     ], "ann chron prior diary zhong"),
]
for oid, title, subtitle, persons, symbol, sections, keys in topics:
    body = "\n\n".join(f"{heading}\n\n{paragraph}" for heading, paragraph in sections)
    note = "背文与云纹可在上海博物馆藏品页面放大查看。" if oid == coin else ""
    put("objects", oid, title=title, subtitle=subtitle, people=persons, symbol=symbol, image=None,
        dynasties=["tang"], body=body, note=note, hasReadingSections=True, sources=evidence(keys))


def event(key, month, category, title, body, impact, keys, roles=None, objects=()):
    civil = "845—846" if month.startswith("十二月") else "845"
    identifier = eid(key)
    roles = roles or {wu: "在位时所记"}
    put("events", identifier, year=f"会昌五年{month}（{civil}）", sortYear=845, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=list(objects))
    extend(tables["reignContexts"][wu], "events", [identifier])


event("title_rites", "正月", "文化", "武宗朝受尊号，郊礼后颁赦",
      "武宗本纪和编年记会昌五年初上尊号，祭告太庙、郊祀后颁赦。编年说尊号中原无道字，朝命后来添入。",
      "尊号、礼仪和赦令各有时点。尊号用字可和宫廷崇道活动合读。", "ann chron", {wu: "受尊号并行礼"}, [belief])
event("tower_order", "正月", "文化", "本纪载诏在南郊营望仙台",
      "正月本纪记在南郊坛营台，李德裕与武宗谈到赵归真在敬宗朝入宫和诸臣疑虑。",
      "会昌三年另有禁中营观记录，六月本纪还有楼与廊舍完工的记录。各处名称及阶段应分别读。", "ann chron diary prior",
      {zhao: "受礼遇，朝臣就此奏谏", wu: "命营望仙台", dey: "议赵归真出入宫中"}, [belief])
event("yi_an_death", "正月", "政治", "敬宗母王氏去世，朝廷商定服制",
      "敬宗生母王氏去世。武宗本纪称义安太后，记归融议以日易月及园陵规格。",
      "编年五月记以恭僖皇后称号葬于光陵柏城之外。身后称谓和当时服制均可核。", "ann chron")
event("yizhou_grain", "春间", "经济", "易定遇旱，卢弘宣准军民到飞狐借粟",
      "卢弘宣先让属吏守飞狐以西的官粮。春旱时准军民随力前往取粮，约定等到秋熟偿还。",
      "列传、编年均记此法。拨给的三十万斛是储粮总数，各家所借数额未详。", "chron hong",
      {hong: "决定就储粮地借取", wu: "在位时义武军用官粟"}, [drought])
event("wu_xiang_charge", "正月至二月", "政治", "淮南审吴湘案，争点包括程粮钱与婚案",
      "李绅以淮南节度使审江都县官吴湘，认定有侵用程粮钱、与颜悦女成婚涉强娶等事。",
      "编年记江都令，旧书吴汝纳事下称江都尉。程粮钱与婚案应沿原报、复核分别读。", "chron case",
      {xiang: "江都县官，受审", lishen: "淮南原审", wu: "在位时所记"}, [trial])
event("xiang_review", "二月", "政治", "御史覆按吴湘案，颜家身份与原审不同",
      "御史崔元藻、李稠覆按。编年称侵用程粮钱有实，颜悦曾做青州牙推，与原审称其为一般百姓的判断有别。",
      "覆按官随后遭贬。旧书列传对覆按证据着力点有出入，宣宗朝又重新追问。", "chron case zhong",
      {xiang: "受覆按的县官", lishen: "先前主持原审", dey: "在朝处置覆按奏报", zhong: "就此上疏"}, [trial])
event("xiang_sentence", "年内", "社会", "吴湘被处死，柳仲郢等曾奏争",
      "编年称朝廷未再交法司详断，依李绅奏处死吴湘。谏官柳仲郢、敬晦曾上疏争论。",
      "入罪、处死和宣宗朝受理吴汝纳申诉属于不同阶段，不能以一条本传概括。", "chron case zhong",
      {xiang: "按原报受刑", lishen: "其奏为判决依据", zhong: "上疏争论", wu: "在位时案件定判"}, [trial])
event("exam_recheck", "二月", "文化", "陈商录取三十七人，白敏中覆试落七人",
      "本纪记陈商主持贡举，起初取三十七人。有人指摘请托，朝廷令翰林学士白敏中覆试，七名原取者落第。",
      "录取与复试有不同名额，这是上年岁末朝议之后的一次具体取士结果。", "ann",
      {bai: "奉命覆试", wu: "在位时朝廷命覆试"}, ["v290_obj_examine"])
event("xuan_out", "三至五月", "政治", "崔铉离相位，李回入相",
      "武宗本纪把崔铉罢相和李回入相合列三月，编年及宰相表把相关人事列在五月。",
      "编年另记杜悰在同一时期离相位。本纪对各人列月不同，可由所任职事互读。", "ann chron ministers",
      {xuan: "离相位", lihui: "新任同平章事", wu: "调整宰臣"}, [funds])
event("du_out", "四至五月", "政治", "杜悰离相位，财计任事随之调整",
      "武宗本纪四月记杜悰罢知政事，编年五月记改右仆射。杜悰上年曾入相并领财计。",
      "此后有韦弘质关于宰相兼管钱谷的奏议。裁并使务、宰臣任免和兼领范围须分别核见。", "ann chron ministers",
      {du: "离相位", wu: "调整中枢人事"}, [funds])
event("temple_census", "四至五月", "政治", "祠部清查寺院、兰若与僧尼",
      "本纪四月记敕祠部检括，编年五月列祠部奏报。主要类别为寺院、兰若和僧尼。",
      "先有检括和奏报，七月另下并省敕，八月制书再宣布所拆与所收编数目。", "ann chron",
      {wu: "命祠部清查", dey: "其后参与朝廷议奏"}, [policy, totals])
event("kyrgyz_mission", "四至五月", "政治", "唐廷任册黠戛斯使并议可汗名号",
      "编年记以陕虢观察使李试充册使，另记拟予可汗宗英雄武诚明可汗之号。",
      "次年编年仍记册使因国丧未行。任使、定名号与现场行册命礼分别有记录。", "chron",
      {wu: "在位时议册命", dey: "当时在中枢处理边地使事"})
event("monks_age", "三至五月", "社会", "圆仁记长安僧尼依年龄与祠部牒分批还俗",
      "圆仁记年龄界线从四十岁一档扩大到五十岁一档，五十岁以上仍要查祠部牒。外来僧还另行请示。",
      "这组条文见于圆仁在京的记录。其月日、分档可用来分辨当时逐步扩大的执行过程。", "diary",
      {en: "在长安记录分批改籍", wu: "在位时所记"}, [policy, journey])
event("ennin_changes_clothes", "五月13日", "社会", "圆仁收拾经论，换上俗衣准备离寺",
      "因无唐朝祠部牒，圆仁和惟正列入还俗名册。圆仁记将抄经、仪轨和衣物装入四笼，购驴准备上路。",
      "列入还俗和获准离城有先后。日记还写他忧心无法携带书籍和法物。", "diary",
      {en: "改服、整理行李", wu: "在位时所记"}, [journey])
event("ennin_pass", "五月14日", "政治", "圆仁往京兆府取通行文书",
      "圆仁赴京兆府求公验。日记记府司给牒，令沿路官府派人递送。同日另有西域僧人也来领通行凭证。",
      "这些文书关系到行路能否获准继续。行程的船费、粮食另见日记。", "diary",
      {en: "经京兆府取得通行牒", wu: "在位时所记"}, [journey])
event("ennin_leaves", "五月15日", "社会", "圆仁从春明门离开长安",
      "圆仁换装并领取官牒后，从长安春明门出城。杨敬之送书状，李元佐等帮助准备行李和行资。",
      "离开京城、获准在文登候船、后来渡海归国相隔较久。", "diary yang",
      {en: "离长安循路东行", yang: "为沿路相识者写书状", wu: "在位时所记"}, [journey])
event("young_monk", "五月16日", "社会", "圆仁在照应县记一名长安出身僧人的离乡困境",
      "一名年轻长安人曾承用师父的名字留寺，官府依据文书按新罗僧递送。他离开家属随行，在照应县一带脱身。",
      "日记没有留下其姓名和后续。这一经历说明官府所据证件与本人实际籍贯可能不符。", "diary",
      {en: "同路时记录这件事", wu: "在位时所记"}, [journey])
event("bian_trip", "六月", "经济", "圆仁行经汴河，部分船费和口粮需自备",
      "圆仁在汴州获协助雇船。往后每到不同县有时仍要自雇，日记说京中通行牒未约定供应程粮。",
      "官牒能说明递送安排，实际在途食宿和交通费由何人承担须另读日记。", "diary",
      {en: "记沿途雇船与粮食", yang: "先为沿途州县致书"}, [journey])
event("sizhoutemple", "六月22日", "社会", "圆仁经过泗州，记普光王寺财产受查",
      "圆仁到泗州一带，记普光王寺的钱物、庄园及奴婢已被官府收检，州司拟依敕拆寺。",
      "此条记收检和拟拆，未记当日已经拆完。可与翌月全国性并省敕对读。", "diary chron",
      {en: "在途中记录普光王寺", wu: "在位时所记"}, [metal, journey])
event("law_procedure", "六月", "政治", "朝廷命疑难礼法和刑狱先经主管官署议复",
      "本纪载礼法有疑先申尚书都省请礼官参议，疑难刑狱先由法官详议，再报刑部参覆。",
      "这是一般程序要求。具体案件经了哪些审核，仍需按原案文献核实。", "ann",
      {wu: "下礼法、刑狱议复之敕"}, [trial])
event("tower_done", "六月", "文化", "神策军奏望仙楼及廊舍完工",
      "武宗本纪六月记神策军上奏望仙楼及廊舍计五百三十九间修毕，圆仁另记登台仪式和听闻尺寸。",
      "奏报的房间数和日记中的台高是不同性质的记载，楼、台各称也须按史条读。", "ann diary",
      {wu: "在位时有工程奏报", zhao: "道士活动另见日记"}, [belief])
event("temple_decree", "七月", "政治", "武宗敕并省佛寺，两京与州镇各设留额",
      "中书原提多留寺、少留僧。武宗敕两京每街暂留二寺，每寺僧三十人，外地按州镇另有标准。",
      "本纪列长安慈恩、荐福、西明、庄严四寺。编年还记东都和诸道后来再减僧额。", "ann chron compare",
      {wu: "颁并省敕", dey: "参与条议", wei: "其后对处置尺度提出异议"}, [policy])
event("mint_order", "七月", "经济", "废寺铜像与钟磬交盐铁使铸钱",
      "本纪所录七月条议，命废寺铜像、钟磬用于铸钱，铁像交本州作农具，金银类等归度支。",
      "命令说明材料的调拨办法。会昌开元的铜钱实物可核器形与背文。", "ann chron mint national",
      {wu: "在位时下金属处置命令", zhong: "本传记京畿铸钱差遣"}, [coin, metal])
event("household_images", "七月", "社会", "衣冠士庶之家也接到限期纳交金属造像的命令",
      "本纪载金、银、铜、铁像限敕出后一月纳官，同时分别安排土、木、石等制作的造像。",
      "条文涉及寺外民户。圆仁经过地方时所记的收缴情形，可补诏令上的分类。", "ann diary",
      {wu: "在位时颁限期命令", en: "行路时另记所见所闻"}, [metal, policy])
event("zhaoyi_muster", "七月", "军事", "昭义军奉命戍振武，部分士卒返回潞州作乱",
      "昭义军受命调部分兵马戍振武，卢钧送行后，有士卒因不愿远役而回城。监军王惟直出面劝谕，受伤后去世。",
      "前一年土团归农和本次昭义军调戍涉及不同人群。战后军镇仍面对远役与军中稳定问题。", "chron",
      {lujun: "昭义节度使，送行并出避", zai: "随后受调守境", wu: "在位时所记"}, ["v290_obj_relief"])
event("zhaoyi_neighbor", "七月", "军事", "潞州事起后，朝廷命河东等镇守备",
      "卢钧出避后，李德裕奏令河东王宰、河阳石雄、河中韦恭甫等镇派兵守境。",
      "八月卢钧还镇后奏请撤去部分外军。调集邻军与昭义军自身的处置可分读。", "chron",
      {dey: "奏调邻镇", zai: "受命守境", shi: "河阳节帅受命", lujun: "事后请撤部分边境兵"}, ["v290_obj_relief"])
event("zhaoyi_suppression", "八月", "军事", "潞州军变后，卢钧回城并处置相关军士",
      "军中意欲推都将李文矩，李文矩不接受。卢钧回城后重发军士出戍，编年记相关军士被截杀。",
      "此为编年所载的镇压过程，与上一年昭义归降和安抚散卒有时间差。", "chron",
      {lujun: "回潞州后处置", wu: "在位时收到奏报"}, ["v290_obj_relief"])
event("decree_totals", "八月", "政治", "会昌八月制书公布拆寺、还俗和编户数字",
      "武宗本纪所载制书分别列寺、招提兰若、还俗僧尼和由寺中奴婢转为两税户等数。",
      "宰臣贺表与此有合计方式和寺田数字的差别，缺少逐州同口径清册可相校。", "ann chron memorial",
      {wu: "下制宣告", dey: "传世文集存贺表"}, [totals, policy])
event("other_religions", "八月", "社会", "制书又涉及大秦、穆护、祆等宗教人员",
      "本纪中七月议及其他宗教祠所，八月制又称相关人员须还俗，并按籍贯、国属递送。",
      "本纪、编年和贺表对人数不同。各名目与宗教社群的对应，要结合具体文献与地区。", "ann chron memorial",
      {wu: "在位时颁令", wei: "主客司负责有关编管"}, [policy, totals])
event("visiting_monks", "秋间", "社会", "五台僧人有人走避幽州，朝廷要求限制入境",
      "编年称并省令后有五台僧走避幽州。李德裕经幽州进奏官传达限制，张仲武随后命关口防止游僧进入。",
      "编年在这段叙事后还记韦博认为执行不宜太过。流动与限制可从地方及中枢两端理解。", "chron",
      {zhang: "领卢龙，命关口限制", dey: "经进奏官传达朝意", wei: "主客郎中对处置尺度有异议"}, [policy])
event("wei_remonstrates", "秋间", "政治", "韦博进言并省佛寺不宜过急",
      "主客郎中韦博认为处置过严。编年记李德裕不悦，后来韦博离朝任灵武节度副使。",
      "《新唐书》也把他的调任与边地军情并叙。异议内容、任官性质和成因要合看。", "chron wei",
      {wei: "参与僧籍管理时进言", dey: "对其奏言不满", wu: "在位时有调任"}, [policy])
event("cash_cast", "年内", "经济", "会昌开元铸行，部分钱币背文可见州名",
      "国博把武宗会昌五年的新开元钱称会昌开元。上博藏一枚正面开元通宝，背蓝字与三朵云。",
      "单枚实物可确认钱文与器形。铜像入钱炉有文书记载，钱币原料不能仅从背字逆推。", "mint national ann zhong",
      {wu: "在位时铸行", zhong: "本传载京畿铸钱职事", lishen: "时镇淮南"}, [coin, metal])
event("ennin_coastal", "八月", "社会", "圆仁到登州和文登，在张咏帮助下候船",
      "圆仁记八月到登州，又由文登县奉牒去管理当地新罗人户的机构。张咏协助安置并请准等待船只。",
      "这一年圆仁留待便船，返日本在847年。登州不是五月离京的同日终点。", "diary",
      {en: "在登州、文登求候船处", wu: "在位时所记"}, [journey])
event("coastal_images", "八月", "经济", "圆仁到登州后记金属佛像被取料称量",
      "日记在到登州后记金铜佛像受查，官府剥取金层、登记重量，也记铜铁像遭处理。",
      "这是圆仁在途所见所闻，能与七月中央细则互读，不能据以计算各地实际收缴数量。", "diary ann",
      {en: "在登州记录收缴", wu: "在位时所记"}, [metal, coin])
event("travel_deviation", "秋冬间", "社会", "圆仁日记另载部分北方军镇执行有别",
      "圆仁在山东停留时记录传闻，说黄河以北几个军镇未同样拆寺；同书在登州又记收缴与拆毁。",
      "圆仁当时并未逐镇到场核查。可分读亲历和转述，讨论地区差异仍需地方文献。", "diary chron",
      {en: "在登州一带记录传闻", zhang: "当时领卢龙"}, [policy, journey])
event("eastern_temple", "八至九月", "文化", "东都议取废寺材料复修太庙",
      "编年八月记李德裕等奏东都太庙需要营修、可用废寺材，九月下诏修复。",
      "奏请和诏命分属不同月份，十月汜水昭武庙又是另一工程。", "chron ann",
      {dey: "参与奏请", wu: "在位时下修庙诏"}, [metal])
event("frontier_fund", "九月", "经济", "李德裕请设备边库，拟由各司按年拨钱帛",
      "编年记户部拟岁入钱帛十二万缗匹，度支、盐铁合计十三万缗匹，诸道助军财货另入库，交度支郎中判管。",
      "钱与帛的单位在奏中并列，次年另有减额安排。这里是库制与拨给额度，实际入库须查账册。", "chron dey",
      {dey: "奏设专库", wu: "在位时听议"}, [funds])
event("princess_petition", "八月", "文化", "朝廷改定公主等人上表称谓",
      "本纪记中书建议公主依长公主例，以封号及排行自称，郡主、县主亦相应处理，武宗准奏。",
      "文书称谓表现皇室亲属礼与君臣名分的区分，同时期也有对数位公主的册封。", "ann")
event("zhaowu_reuse", "十月", "文化", "定觉寺殿材被拟用于汜水昭武庙",
      "中书因定觉寺应拆，奏请用其大殿木材在武牢关附近造庙，另命李石在东都择画手修饰旧塑。",
      "本纪记准奏。此处保存了木料来源、再用途及工艺人员如何选取。", "ann",
      {lishi: "在东都择画手", wu: "准取寺材修庙"}, [metal])
event("liu_daoshi", "十月", "文化", "衡山道士刘玄静受号后请求归山",
      "编年记朝廷授刘玄静崇玄馆学士、号广成先生，设馆置吏；他辞命请归山，获许可。",
      "任命与辞归各有记载。本纪和编年所用的名字写法不同。", "chron ann",
      {wu: "在位时授号、许可归山", zhao: "同朝受礼遇的道士"}, [belief])
event("care_houses", "十一月", "社会", "僧尼还俗后，朝廷给悲田养病坊寺田作粥料",
      "本纪载因僧尼还俗后养病坊缺人主持，命两京酌给寺田，州府七至十顷，选年长者经办以供应粥料。",
      "诏书留下接替主持与经费来源的安排。各地领田、收租和实际给粥数目尚无详册。", "ann",
      {wu: "下养病坊续给之敕"}, [welfare])
event("three_offices", "十二月", "经济", "韦弘质上疏，争论宰相能否兼领三司钱谷",
      "给事中韦弘质议中书权重，不宜兼掌财计；李德裕反驳说任命与分职为皇帝所定。",
      "韦弘质后来受贬。会昌四年的财计合使与本年对财权的争论可相互参看。", "ann chron dey",
      {dey: "回应兼管钱谷之议", wu: "在位时所记"}, [funds, "v290_obj_finance"])
event("secretariat_review", "十二月", "政治", "朝廷命中书舍人先参详钱谷、刑狱等奏事",
      "武宗本纪记宰相援引天宝以前惯例，建议除机密事项，表疏及钱谷、刑狱先经中书舍人六人参详。",
      "参详意见再由宰相合议上奏。该令和韦弘质对中书兼财计的批评同时见于本纪岁末。", "ann",
      {wu: "同意中书奏议", dey: "任相期间所记"}, [funds, trial])
event("tibetan_divisions", "冬间", "军事", "论恐热再与尚婢婢交战，河湟部众有离散",
      "编年记吐蕃内部的论恐热、尚婢婢再战，部分原从论恐热的部众离去。",
      "其中檄文表述的是尚婢婢方面的政治主张。唐廷此前议河湟和后来实际接收旧地另有过程。", "chron",
      {wu: "在位时所记"})
event("winter_health", "秋冬间", "政治", "编年记武宗入秋后患病，冬间活动减少",
      "编年记武宗自秋冬以来感觉不适，朝见时间缩短，游猎次数减少，并命次年正旦朝会停办。",
      "编年亦记服丹与道士说法。现存记述可说明当时症状、解释和朝政变化，无法凭此独断病因。", "chron ann",
      {wu: "晚年患病", dey: "时在朝奏事"}, [belief])

chapters = {
    zhao: [
        ("敬宗时的宫廷道士，武宗时再受任用",
         "赵归真曾在敬宗朝出入宫中。到武宗时，李德裕以这段旧事向皇帝说明外廷疑虑，武宗回答自己当时就认识这位道士。两段经历相隔数朝，赵归真在两朝所做的事还应由不同文献核见。这里能确认的是宫中旧识和会昌年间更明确的道门任命。",
         "ann chron prior", "@v290_zhao_title tower_order", [wu, dey]),
        ("道门教授的名称为什么有异文",
         "《旧唐书》会昌四年条记赵归真为左右街道门教授先生，编年作右街道门教授先生。两街是长安相关事务的一种管理分区。职名的异文影响到对管辖范围的判断。次年书中仍以赵归真为与皇帝谈道、荐人及参与宫廷活动的道士。",
         "prior ann chron", "@v290_zhao_title title_rites tower_order", [wu, dey]),
        ("宫廷为什么还要营望仙设施",
         "武宗本纪先后有望仙观、望仙台、望仙楼等营建条目，春天有南郊修台敕，六月另报楼及廊舍完工。圆仁也记皇帝登台与道士参加仪式，其中夹有听闻的台高和交谈。各来源的观台名称、完工时间及传闻具体层次须分别理解。",
         "prior ann diary", "tower_order tower_done", [wu, en, zhong]),
        ("荐道士入京，朝臣各持怎样的态度",
         "本纪说赵归真向武宗荐罗浮道士邓元起。在他得到礼遇时，李德裕等人曾劝武宗慎重，武宗则说明谈道与议军国的分别。后有刘玄静领崇玄馆而请求归山。宫廷同一时段任用数位道士，个人所受官名、是否留京并不相同。",
         "ann chron", "tower_order liu_daoshi", [wu, dey, zhong]),
        ("他如何出现在并省寺院的史料中",
         "官书把赵归真等的劝说和武宗对寺院人力、财力的判断并叙。正式并省则由皇帝发敕、朝臣条议，并令地方执行。八月制书的统计又有宰臣贺表可对读。史书对道士的评价各有立场，政策究竟怎样推行可先找具体操作条文。",
         "ann chron memorial", "temple_census temple_decree decree_totals", [wu, en, dey]),
        ("武宗之后，赵归真受到什么处置",
         "会昌六年宣宗即位，编年记转任李德裕之际另有处置道士的命令，赵归真等被杖杀。翌月两京寺额和僧尼编管办法开始调整。这段结局让前朝的宫廷礼遇、宗教政策和新朝人事可以按时间顺序阅读，未留下可独立核对的讯问全卷。",
         "ann chron", "winter_health temple_decree @v43t_huichang_buddhism", [wu, dey, wei]),
    ],
    wei: [
        ("从进士到查验财物的御史",
         "韦博字大业，京兆万年人，《新唐书》记其祖父为韦黄裳。韦博登进士后任殿中侍御史。开成年间朝廷查籍萧本家产，韦博与宫中使者一起办理。列传记他阻止私取珠玉，按簿办理。该段叙事可以帮助理解御史受命时与中使共同执法的情形。",
         "wei", "wei_remonstrates law_procedure", [wu, dey]),
        ("河东判官怎样走到主客司",
         "回鹘南来时，韦博曾在河东符澈幕府任判官。他在边镇具体分管事项没有详录，后来入朝为主客郎中则见本传。主客原有接待及相关编管职掌。会昌废寺以后，尚存僧人又由主客管理，使原本做过边镇幕职的韦博卷入一项宗教政策。",
         "wei chron ann", "@v288_three_areas temple_decree other_religions", [wu, dey]),
        ("为什么会在会昌五年提出缓和",
         "七月并省敕后，僧尼与其他宗教人员归属的部门发生变化，本纪和编年都有记录。韦博认为实施过急。这里能确认他对政策尺度提出反对；他有没有针对每一类寺院单独举例，现存列传与编年未保存其奏疏全文。",
         "wei chron ann", "temple_decree other_religions wei_remonstrates", [wu, zhao, dey]),
        ("改赴灵武能说明哪些事情",
         "编年把李德裕不悦和韦博出任灵武节度副使相连；《新唐书》还写羌、浑边情和何清朝领灵武的同时任命。从朝廷发命可见他离开主客司，并赴西北任事。其任职从中央礼制又转回军镇。史书给出的成因各有侧重，离朝和边地差遣的性质可以同时成立。",
         "chron wei", "wei_remonstrates visiting_monks frontier_fund", [wu, dey, zhang]),
        ("后来任京兆尹与平卢节度使",
         "本传载韦博赴西北后仍有召对时机，返朝后历谏职、京兆尹。后来因与御史中丞争执改卫尉卿，又任平卢、昭义等节度。其职历常在言官与地方任事间转换。会昌时议缓并省是其中一段，并不能代替他后来管京师和军镇的履历。",
         "wei", "wei_remonstrates zhaoyi_suppression", [wu, lujun, dey]),
        ("地方来的报告何以值得和他的进言并读",
         "同年圆仁在登州途中记有佛像被拆解、金属称量，也记有对北方军镇执行不同的传闻。韦博在主客司的异议是朝中意见，圆仁是旅行者，二者记录各有位置。这些材料合读，可以看见诏令之外的实行尺度与迁移经历。",
         "chron wei diary", "coastal_images travel_deviation wei_remonstrates", [wu, en, dey]),
    ],
    hong: [
        ("进士出身，先做地方幕府事务",
         "卢弘宣字子章，元和年间登进士第。曾受郑权辟为襄阳幕官，在李愬接掌后仍见于传记；裴度留守东都时又表他为判官。晚唐官员常在地方幕府和朝廷之间迁转。其后卢弘宣做给事中、京兆尹等职，再从朝中到东川，治事所及地区更广。",
         "hong", "yizhou_grain law_procedure", [wu, dey]),
        ("在朝为何退还一份授官诏",
         "本传记驸马韦处仁受任虢州刺史时，卢弘宣认为人选不适，以给事中职掌退还诏书。开成年间山南、江西水灾，朝廷又命他与崔瑨分路赈恤。前一件是中央任官的审核，后一件是前往灾地执行赈济，各可说明其受命时的实际工作。",
         "hong", "law_procedure yizhou_grain", [wu, dey]),
        ("在东川之后为何转向义武",
         "文宗末、武宗初的史料写东川地方饥困，本传说卢弘宣在当地任节度使，招抚归附者，对归附人按当时需要分别安排。此后改领义武。两镇地理和事务不同，本传在义武一段特别记军中旧禁和储粟，编年也以会昌五年春旱为纪事背景。",
         "hong chron", "yizhou_grain zhaoyi_muster", [wu, lujun]),
        ("飞狐储粟为何一开始没有转运",
         "诏赐义武军三十万斛粟，储于飞狐以西。卢弘宣计算把粮运来所需费用高，先留仓并让负责人员看护。这项安排让公家仍能保管储粮。次春旱，军民自行前往取粮，按秋收归还，地方政策由等候调运改为就近分取。",
         "hong chron", "yizhou_grain frontier_fund", [wu, dey]),
        ("义武和邻镇的饥情为什么分开记",
         "编年把易定与成德、魏博对看，本传则提幽、魏。两书都认为自取储粮帮助义武渡过旱时难关，但这不是各镇同时统计的灾损报表。本传记至秋收回所贷，粮仓保管、军民实际取粮及后来偿还可按这三个阶段理解。三十万斛也不能直接用作归还量。",
         "hong chron", "yizhou_grain care_houses", [wu, "t_wangyuankui"]),
        ("制度上的另一项安排是家祭",
         "卢弘宣后历工部尚书、秘书监。本传还记，他整理士庶做家祭时可依的礼仪，将十二家成法取其可用者。他在给事中时办理诏书，在军镇管储粮，晚年又留家祭著述。其所取礼仪各家的完整文本，不能仅凭列传短记复原。",
         "hong", "yizhou_grain title_rites law_procedure", [wu, dey]),
    ],
    yang: [
        ("弘农杨氏与国子祭酒",
         "杨敬之字茂孝，父杨凌与伯父杨凭、杨凝以文学著名。杨敬之元和初登进士，历屯田、户部郎中，曾被贬为连州刺史。文宗时继郑覃任国子祭酒，后兼太常少卿。读他的著述与人际往来，可以从京师所任学官追到地方官经历。",
         "yang", "ennin_leaves exam_recheck", [wu, dey]),
        ("《华山赋》怎样在士人中流传",
         "《新唐书》说杨敬之把《华山赋》给韩愈看，获其称许，得到李德裕赞赏。列传也记他爱读同代人文章，称说项斯诗才。文稿被出示、为人传布和作者本人受任，各有材料。这些事显示文章可以通过书信、诗赋和口头赞许在长安流传。",
         "yang", "exam_recheck ennin_leaves", [wu, dey]),
        ("一家人如何进入科举叙事",
         "本传记杨敬之某次兼太常少卿当天，儿子杨戎、杨戴登科，因此有一家三喜的说法。一家人的经历不能代表整个贡举。可与武宗朝有关主司权责、寒门进身及覆试名额的议论对照，从同科录取、父辈任官两端认识士人家世。朝廷后来亦有针对录取争议的覆试。",
         "yang ann", "@v290_exam exam_recheck", [wu, bai]),
        ("圆仁离京时带了怎样的信",
         "圆仁记会昌五年五月十五日杨敬之派人询问出城时间与路线，给予团茶，又有五通书状等，请他转给沿途相熟官员。此时官府通行牒已经另一日取得。通行牒是官家递送的依据，私下书信则进一步帮助圆仁在州县联络旧识。",
         "diary yang", "ennin_pass ennin_leaves", [en, wu]),
        ("到了州县以后，书信起了什么作用",
         "圆仁在潼关以东多处递交杨敬之的信，日记记路经渭南、华阴、永宁、东都与郑州等。沿途有人接待、赠绢或帮助联系下一程。某些船费、路粮仍自备，书信能使人获得具体帮助，各县递送办法则要看当时的官府命令。官牒并未保证沿路都有供粮。",
         "diary", "ennin_leaves bian_trip ennin_coastal", [en, wu]),
        ("为什么由日记读到正史传里少见的一面",
         "《新唐书》主要记杨敬之为官、著文和赏识后进，圆仁日记从另一方留下问路、赠茶和转交旧识书信的细节。两类记述的时间与观察角度不同，从国学官员转任大理卿的履历和给旅居僧人送行的经历，都有各自可核的原文。",
         "yang diary", "ennin_leaves bian_trip law_procedure", [en, wu, dey]),
    ],
    xiang: [
        ("吴湘的家世和江都任职",
         "吴湘在淮南扬州属县江都任官。史书记其叔父吴武陵有史学著述，兄吴汝纳登进士。《旧唐书》有称吴湘为江都尉的史条，编年称江都令。所能确认的是他在江都任县级官员，案件后来由淮南使府审理并上达朝廷。",
         "case chron", "wu_xiang_charge xiang_review", [lishen, wu]),
        ("程粮钱与婚姻指控如何不同",
         "原审认为吴湘侵用供差役途中吃用的程粮钱，也将其迎娶颜悦女作为恃官强婚来办。后一项中颜家身份、女方嫁妆是否计入赃额，会影响案情。本传和编年记述集中在县官被告发以后，婚姻当事人未留下能独立核见的完整陈述。",
         "case chron", "wu_xiang_charge xiang_sentence", [lishen, dey]),
        ("覆按官带回了哪些不同材料",
         "崔元藻等奉命覆按，编年说他们认可程粮钱一节，却指出颜悦原在青州任牙推、家属身份与案卷叙述有异。旧书又补叙颜家前后婚配等背景。颜悦属于何种身份、被指财物如何计数以及婚姻是否受胁迫，需要分为几项证据。",
         "case chron", "xiang_review xiang_sentence", [lishen, dey, zhong]),
        ("谏官为什么还要向朝廷争论",
         "覆按之后崔元藻等人遭贬，柳仲郢与敬晦上疏。编年称未再提交法司详断，朝廷仍依原报处死吴湘。事件涉及地方原审、监察复核和中枢裁可三层。能确认的是数次意见没有得到采纳，不能从现存案文直接恢复所有审问过程。",
         "chron case zhong", "xiang_review xiang_sentence law_procedure", [wu, dey, zhong]),
        ("判决怎样波及吴、颜两家",
         "《旧唐书》在吴汝纳事下还记吴湘妻颜氏及颜家继母受到笞罚，家中妻儿被送往澧州。县令督送一节也在传中可见，体现地方官府直接介入家属行程。此处记的是官府对家属的处置，材料没有交代他们之后每个人的经历。吴湘处死之外，家属也有离居与返乡等具体影响。",
         "case chron", "wu_xiang_charge xiang_sentence", [wu, lishen]),
        ("宣宗朝重新追问后，追责落在谁身上",
         "新帝即位后吴汝纳申诉，覆按官又受问，后来朝廷下令进一步详审。本传与编年就翻案缘由、李绅和李德裕等人的责任各有叙述，旧书还记追削李绅三任官告。两次审理的文书和史臣解释应分开读，才能具体理解争点如何变化。",
         "case chron", "xiang_review xiang_sentence", [lishen, dey, bai]),
    ],
    en: [
        ("离开的是长安，归国还要等船",
         "会昌五年五月十三日圆仁换俗衣，十四日取牒，十五日出春明门。他把经论、衣物装笼，李元佐等人赠行资，杨敬之给前路书状。同年到登州后在文登获准等船，书籍、衣服和口粮要不断重新安置。出城与渡海分别相隔两年多。",
         "diary yang", "ennin_changes_clothes ennin_pass ennin_leaves ennin_coastal", [yang, wu]),
        ("从泗州收检到登州称量佛像",
         "圆仁过泗州时，称普光王寺庄园钱物等已受收检，地方在筹办拆毁。到登州后又记取金称量等事。还有部分河北军镇执行不同的传闻。日记亲历与听说可以互校文种，朝廷的数字和财物类别则可顺带查七、八月制书。",
         "diary ann", "sizhoutemple coastal_images travel_deviation decree_totals", [wu, wei]),
    ],
    zhong: [
        ("京兆任上如何经办铸钱",
         "柳仲郢本传记废寺后以铜像铸钱，他受任经办京畿铸钱，制钱工匠拟在钱模上添新字，柳仲郢未同意。传记又提淮南做法有所不同。会昌开元实物能印证有背文字的版别，官员对单一钱炉的意见则还应由本传解释。",
         "zhong mint national ann", "mint_order cash_cast @v290_posts_audit", [wu, lishen, dey]),
    ],
    mu: [
        ("怎样用后来的文字回看会昌政策",
         "杜牧在宣宗朝所作《杭州新造南亭子记》，回顾武宗废寺、还俗数，又记新朝准复寺额的敕令。他的写作用了不同于武宗制书的汇总方式，有些数字相近，而涉及附寺人户时更加具体。与李德裕贺表并读，可以分清曾经下诏、时人回述和地方准备复建这三个层面。",
         "ann memorial south_pavilion", "decree_totals temple_decree @v290_dumu_congratulates", [en, dey, wu]),
    ],
    lishen: [
        ("淮南审理吴湘为何后来重问",
         "李绅在淮南任上审理吴湘，程粮钱与婚案分别涉及不同的证据。御史覆按对颜家身份有异议，武宗朝仍处死吴湘。宣宗初吴汝纳申诉，朝廷重新审核。读本传既要看官署职掌和当时处置，也要留意编年与列传在覆按评价上的差别。",
         "case chron zhong", "wu_xiang_charge xiang_review xiang_sentence", [xiang, dey, zhong, wu]),
    ],
    wu: [
        ("寺院政策最终怎样改变地方日常",
         "会昌五年祠部先行查籍，随后并省、核数。圆仁从改服和领牒走到离京、沿州县东行。物料处理涉及铸钱、农具与营建，年底又不得不专门安排养病坊续给。按月读法令和圆仁个人路线，可以清楚分辨朝廷宣示、地方执行与个人经历。",
         "ann chron diary mint", "temple_census temple_decree ennin_leaves mint_order care_houses", [en, zhao, wei, zhong, dey]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v291_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, persons) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=persons, events=[eid(key) for key in events.split()], sources=evidence(keys)))
    extend(article, "sources", [ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (wu, zhao, "受道门教授称号的道士", "曾召见赵归真谈道的皇帝", "两书对街道管辖有不同写法。", "ann prior chron"),
    (wu, wei, "对并省政策执行进言的主客郎中", "在位时改由主客管理保留僧籍的皇帝", "后任灵武节度副使。", "wei chron ann"),
    (wu, hong, "旱时在飞狐用官储借粮的义武节度使", "在位时义武得赐军粟的皇帝", "借取和秋后还粮分别见于传记。", "hong chron"),
    (wu, yang, "会昌五年以大理卿身份见于圆仁日记的官员", "圆仁离京时在位的皇帝", "杨敬之另曾掌国学。", "yang diary"),
    (wu, xiang, "会昌五年经淮南审理的江都县官", "在位时吴湘获死刑的皇帝", "宣宗朝再问此案。", "case chron"),
    (en, yang, "离长安时送来书状的长安官员", "携书状经东都、郑州的日本僧", "日记还载给路用团茶。", "diary yang"),
    (lishen, xiang, "在淮南原审中被判罪的县官", "主持淮南原审的节度使", "御史随后覆按婚案部分。", "case chron"),
    (dey, wei, "批评并省实行过急的主客郎中", "韦博进言时任宰相", "后来韦博出任灵武节度副使。", "wei chron"),
]
period = "会昌五年"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append(
        {"from": a, "to": b, "role": role, "inverse": inverse, "period": period, "note": note,
         "sources": evidence(keys)}
    )
ctx = tables["reignContexts"][wu]
extend(ctx, "people", [zhao, wei, hong, yang, xiang])
extend(ctx, "sources", evidence("ann chron memorial diary"))

for key, objs, keys in [
    ("v289_en_report", [journey], "diary"),
    ("v290_ennin_letters", [journey], "diary"),
    ("v290_festival_offerings", [policy], "ann chron"),
    ("v290_zhao_title", [belief], "ann chron"),
    ("v290_exam", [], "ann"),
    ("v290_fiscal_merge", [funds], "chron dey"),
    ("v290_lishen_huainan", [trial], "chron case"),
    ("v287_en_arrives", [journey], "diary"),
    ("v51t_wuzong_property", [metal, totals, welfare, coin], "ann chron memorial"),
]:
    old = tables["events"][key]
    extend(old, "objects", objs)
    extend(old, "sources", evidence(keys))

overview = tables["events"]["v43t_huichang_buddhism"]
overview.update(body="武宗朝早有查籍和限制巡礼。845年祠部检括，七月下并省佛寺敕，八月制书公布废寺与还俗编户数目。所留寺僧另有限额，制书也涉及大秦、穆护、祆等宗教人员。",
                impact="官府处置寺田、造像与院舍，铜像及钟磬可入钱炉。僧尼还俗还影响照护，十一月另下悲田养病坊续给敕。圆仁途中记录长安改服、递牒和地方执行。", sortYear=845)
extend(overview, "people", [zhao, wei, yang, zhong])
overview["peopleRoles"].update({wu: "颁并省与编户诸敕", dey: "参与朝议，传世有贺表",
                                zhao: "在崇道活动中受武宗任用", wei: "对执行尺度提出异议",
                                yang: "圆仁离京时赠路书", zhong: "后办京畿铸钱"})
extend(overview, "objects", [policy, journey, coin, welfare, totals])
extend(overview, "sources", evidence("ann chron memorial mint"))

data["version"] = 265
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
