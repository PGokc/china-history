#!/usr/bin/env python3
"""Connect campaigns, court decisions and civilian experience in early Zhide."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (222, 223)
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


refs = dict(t218="v248_t", su="v43t_jts10", guo="v43t_jts120", li="v247_li",
            sons="v248_sons", du="v43t_jts190b", ndu="v43t_xts201", poem="v43t_chunwang_source",
            bai="v43t_xts202", zhen="v60_jts128")
for key, title, url, note in [
    ("t219", "《资治通鉴》卷二百一十九", "https://zh.wikisource.org/wiki/資治通鑑/卷219",
     "载彭原筹饷、陈涛斜败战、永王东下、太原与河东战局，以及清渠战后军政。"),
    ("fang", "《旧唐书》卷一百一十一·房琯传", "https://zh.wikisource.org/wiki/舊唐書/卷111",
     "载房琯修缮宫署、入蜀拜相、传送册宝、陈涛斜败战与免相。卷内另有高适传。"),
    ("lin", "《旧唐书》卷一百〇七·永王璘传", "https://zh.wikisource.org/wiki/舊唐書/卷107#永王璘",
     "载李璘排行、赴江陵、调集江淮财赋、舟师东下与败亡。"),
    ("poem_note", "香港教育局｜《春望》导读", "https://www.edb.gov.hk/attachment/tc/curriculum-development/kla/chi-edu/resources/primary/lang/jilei_shi_pdf/jilei_shi_041.pdf",
     "列诗文、字词释义与至德二载春的写作背景。"),
]:
    refs[key] = "v249_" + key
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


su, xuan, tan = "t_suzong", "t_xuanzong", "t_litan"
guo, li, yan, mi = "t_guoziyi", "t_liguangbi", "t_yanzhenqing", "t_libi"
an, du, bai = "t_anlushan", "t_dufu", "t_libai"
fang, lin, poem = "t_fangguan", "t_li_lin_yongwang", "v43t_chunwang"

for pid, name, call, summary, note, parent, keys in [
    (fang, "房琯", "传送册宝、出兵陈涛斜的宰相",
     "玄宗入蜀后在普安拜相，奉命送册宝至肃宗行在。756年率军进攻长安，在陈涛斜败退，次年罢相。",
     "战败与罢相分隔数月。杜甫的上疏针对罢相一事。", None, "fang t219 du ndu"),
    (lin, "李璘", "永王，唐玄宗第十六子",
     "安史之乱中受玄宗命节制四道，以江陵为治所。肃宗命他回蜀，他未从命，率舟师东下，次年兵败身亡。",
     "《旧唐书》和《通鉴》都记东下与败亡，对其谋划和遇害经过的叙述有详略。", xuan, "lin t218 t219"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="唐玄宗至肃宗", temple="", reign="", sources=evidence(keys))

data["familyLinks"] = [row for row in data["familyLinks"]
                       if (row["from"], row["to"], row["kind"]) != (lin, xuan, "father")]
data["familyLinks"].append({"from":lin, "to":xuan, "kind":"father",
                            "note":"《旧唐书》列永王璘为玄宗第十六子。", "sources":evidence("lin")})

for key in ("cross", "luoyang", "retreat", "execution", "command", "pass"):
    tables["events"]["v247_" + key]["lunarYear"] = 755

rows = [
    ("grant", 756, "至德元载七月（756）", "政治", "玄宗命永王李璘节制四道",
     "玄宗入蜀途中发制，命永王李璘领山南东道、岭南、黔中、江南西道，军需由本路自供。其他亲王也受命领兵，李璘实际赴镇。",
     "这道制书出自玄宗一方。灵武即位消息尚未传到蜀中，读此任命须辨明下令者与接令时间。",
     {xuan:"下制分配诸王职任",lin:"受命赴镇"}, "t218 lin", []),
    ("jingling", 756, "至德元载九月（756）", "经济", "永王到江陵募兵，军府动用江淮积赋",
     "永王李璘由襄阳至江陵，招募士兵并自署一些职任。《旧唐书》记当时江、淮租赋有相当一部分积在江陵，被军府用于筹军。",
     "朝廷任命要求本路自供。江陵有储赋和水路，足以支持扩军，也使掌握财赋成为双方争夺的一环。",
     {lin:"在江陵募兵并动用贮赋",xuan:"此前授其节制"}, "lin t219", []),
    ("remonstrance", 756, "至德元载十月（756）", "政治", "肃宗更改谏官奏事与宰相轮值办法",
     "肃宗到彭原后，下令取消谏官先向宰相报告、御史奏事须大夫同署等规定，又让宰相按期轮值起草政务文书和承接诏旨。",
     "这几项规定分别影响意见上达和政务经手次序。《通鉴》将变更与前朝宰相用权相联系。",
     {su:"颁改谏官和宰相办事规则"}, "t219 su", []),
    ("route", 756, "至德元载十月（756）", "经济", "第五琦在彭原议定改运江淮财赋",
     "第五琦建议用江淮租庸收入收买便于搬运的货物，经江、汉水路到洋川，再由汉中王李瑀组织陆运至扶风，以资军用。",
     "八月玄宗授江淮租庸使是任官，十月在彭原则确定路线与换货方式。一河一驿如何运送仍须另外查证。",
     {su:"采纳调运建议"}, "t219 t218", []),
    ("chentaoxie", 756, "至德元载十月（756）", "军事", "房琯兵败陈涛斜，唐军退回行在",
     "房琯请率军收复长安，分兵由宜寿、武功、奉天三路进发。中、北军在咸阳陈涛斜遭安守忠军攻击，所用牛车在火攻中乱阵。房琯后以南军再战，也未能取胜。",
     "两次出战与后来罢相各有年月。史家记录的死伤数字是传世估计，可结合参军任命、阵势和战地条件阅读。",
     {fang:"组织三军并领兵出战",su:"允其领兵，败后暂免其罪",mi:"据《通鉴》为其说情"}, "t219 fang su", []),
    ("civilians", 756, "至德元载十月（756）", "社会", "河间、景城相继失守，军民被掠",
     "尹子奇、史思明攻陷河间，又下景城。颜真卿遣将救河间未能成功，后来离开平原。《通鉴》还写到燕军掳掠人口与财物，部分居民被迫负重随军。",
     "河北早期郡城响应唐廷，冬季守城形势已变。人口被掳和搬运征用只是史书留下的两类遭遇，人数仍难核定。",
     {yan:"自平原派援，后南走",an:"燕方诸将继续经略河北",su:"在位时河北多郡陷落"}, "t219 zhen", []),
    ("hequ", 756, "至德元载十一月（756）", "军事", "郭子仪会回纥援军，在河曲交战",
     "回纥援军到带汗谷，与郭子仪军会合，继而在榆林以北和同罗等部作战。此时唐廷已在彭原接见回纥使者。",
     "此次合作主要在河曲一带。次年回纥参加收复两京有新的会师和约定。",
     {guo:"会合回纥援军",su:"在行在接见回纥使者"}, "t219 su guo", []),
    ("fleet", 757, "至德元载十二月（757）", "军事", "永王李璘率舟师东下，江淮诸郡交兵",
     "肃宗令永王回蜀，李璘没有奉命，率船军自江陵沿江东进。吴郡和广陵官员质询或发兵阻拒，永王派部将反击，双方在江边数处交战。",
     "永王得到玄宗的四道任命，也面临肃宗的召令。任命的来历、公开行动和史官所写的动机可以分开查证。",
     {lin:"率舟师顺江东下",su:"令永王归觐，并调诸镇应对"}, "t219 lin", []),
    ("yan", 757, "至德二载正月（757）", "政治", "安禄山被杀，安庆绪在洛阳继位",
     "《通鉴》记安庆绪与严庄、李猪儿参与杀安禄山。其死起初对外隐瞒，安庆绪受立后才发丧，借进授官爵维持诸将支持。",
     "首领更替后，燕军仍握有若干重镇。史思明后来据范阳自重，战事继续延伸。",
     {an:"在洛阳遇害",su:"在位时燕政权更换首领"}, "t219 su", []),
    ("tan", 757, "至德二载正月（757）", "政治", "建宁王李倓因储位与兵权争议被赐死",
     "此前李倓随父北行、掌亲军。史书把他的死和张良娣、李辅国对他的指控相联系，称肃宗因此赐死。代宗后来追赠齐王、追谥承天皇帝。",
     "宫廷指控是史书保存的一方说法。父子关系、亲军职务、赐死与身后追尊各有记录。",
     {tan:"曾掌亲军，后被赐死",su:"下令赐死",mi:"卷入关于皇子与储位的议论"}, "t219 sons", []),
    ("taiyuan", 757, "至德二载正月至二月（757）", "军事", "李光弼守太原，军民掘壕修垒",
     "史思明等合兵来围。李光弼认为来不及修整全城，率士卒与居民掘壕、备土块，一面受攻一面补垒。围城延续，燕政权更替后史思明离开，李光弼击退留下的蔡希德部。",
     "守住太原有赖组织工役、维持城内调度与邻近驻军。史书记载的攻守人数存在夸张或不同口径。",
     {li:"组织守城与反击",su:"在位时太原守住"}, "t219 li", []),
    ("fengxiang", 757, "至德二载二月（757）", "经济", "肃宗至凤翔，军队与江淮庸调陆续到达",
     "肃宗从彭原等处南行，进驻凤翔。河西、陇右、安西与西域各部陆续会合，江淮庸调也运抵洋川、汉中。行在经散关与成都通信。",
     "作战部队与财赋分别走各自路线。凤翔成为行在，与其靠近关中战场并能接入供给线有关。",
     {su:"转驻凤翔",mi:"与肃宗议先取范阳还是直取两京"}, "t219 su", []),
    ("hedong", 757, "至德二载二月（757）", "军事", "河东官吏开城，郭子仪击退崔乾祐",
     "郭子仪认为河东联通两京，先与陷于燕军控制下的唐官商议接应。部队到达后，河东司户韩旻等在夜间举城归唐，崔乾祐带兵反攻未果。",
     "攻城以外还有地方官吏协助。河东易手之后，潼关与长安附近仍反复交战。",
     {guo:"从洛交进兵河东",su:"在位时唐军复取河东"}, "t219 guo", []),
    ("lin_end", 757, "至德二载二月（757）", "政治", "永王部众离散，李璘南逃败亡",
     "江北官兵逼近时，永王部将相继离去。李璘向江西方向逃走，最终在江西采访使所部追击中身亡，参与其谋议的薛镠等也遭处置。",
     "史书对身亡细节有异文。李白进入幕府及其后受牵连属于另一条可以追查的经历。",
     {lin:"从江东南逃并遇害",su:"组织诸镇与地方官应对",bai:"曾入幕，后受案牵连"}, "t219 lin du bai", []),
    ("spring", 757, "至德二载三月（757）", "文化", "杜甫在陷落的长安写《春望》",
     "长安仍在燕军控制下，杜甫以城中春景写战乱、消息阻断和与家人离散。传世《春望》是一首五言律诗，常系在这一年春天。",
     "诗里没有写具体街道或一家人分离的全部经过。可和杜甫生平及城中搜捕的史料一起读。",
     {du:"作《春望》",su:"此时行在凤翔"}, "poem poem_note ndu", [poem]),
    ("qingqu", 757, "至德二载五月（757）", "军事", "郭子仪在清渠失利，退保武功",
     "郭子仪会合王思礼军后，在长安西与安守忠等相持。燕军佯退，唐军追击时遭夹攻，器械与军资大量遗失，退至武功。",
     "收复长安前并非一路推进。官军接着仍需收集散兵和军资，恢复调动能力。",
     {guo:"领军作战，后退保武功",su:"在凤翔重新招集兵力"}, "t219 su guo", []),
    ("certificates", 757, "至德二载五月（757）", "经济", "唐廷用空名告身奖功并招回散卒",
     "军费紧张时，唐廷给出征将领未写姓名的任官文书，准许临事填名奖功。清渠败后，朝廷也用官爵收集散卒。部分受官者仍按实际军职指挥。",
     "告身可授名位，实任与俸给另有条件。大量发放会改变官爵的价值，也暴露财政和军纪的困难。",
     {su:"以空名告身和官爵用于军中赏募",guo:"清渠败战后朝廷收集散兵"}, "t219", []),
    ("dismissal", 757, "至德二载五月（757）", "政治", "房琯罢相，杜甫上疏申救",
     "御史奏称房琯门客董庭兰收受财物，房琯改任太子少师，由张镐入相。杜甫已到肃宗行在并任拾遗，认为不宜罢免房琯，因上疏受到推问。",
     "陈涛斜战败发生在上年十月。此次直接见于史书的罢相事由另有门客案。两唐书对杜甫投奔地点和官名有出入。",
     {su:"罢房琯知政事",fang:"改任太子少师",du:"上疏申救"}, "t219 fang du ndu", []),
    ("nanyang", 757, "至德二载五月（757）", "社会", "南阳围困至粮尽，援粮入城后守军撤离",
     "鲁炅守南阳时，城中长期缺粮。曹日昇到城内传达诏命，又从襄阳运粮，缓解一时。鲁炅最终率余兵突围退往襄阳。",
     "粮路截断后，长期守城由军民共同承受。史书所记一鼠售价是围城极端情境中的记载，难据此推知普通年月的粮价。",
     {su:"派使者到南阳宣慰",yan:"支持使者入城传命"}, "t219", []),
]


def event_id(key):
    return key[1:] if key.startswith("@") else "v249_" + key


for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", event_id(key), title=title, year=date, sortYear=year, kind="历史事件",
        category=category, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=objects)
tables["events"]["v249_fleet"]["lunarYear"] = 756
old_bai = tables["events"]["v43t_libai_yongwang"]
extend(old_bai, "people", [lin])
extend(old_bai, "sources", evidence("lin t219"))
seal = tables["events"]["v248_seal"]
extend(seal, "people", [fang])
seal["peopleRoles"][fang] = "与韦见素、崔涣自成都奉送册宝"
extend(seal, "sources", evidence("fang"))

put("objects", poem, subtitle="杜甫写于长安失陷后的春天",
    body="春望\n\n国破山河在，城春草木深。\n感时花溅泪，恨别鸟惊心。\n烽火连三月，家书抵万金。\n白头搔更短，浑欲不胜簪。\n\n从城到家\n\n前两联从国都和草木，写到眼前花鸟。后两联收束在一封珍贵的家书与手中愈稀的头发。草木还在生长，长安的日常秩序已受破坏。家书的价值写的是离散者等待消息的着急，无法换算成唐代邮资。\n\n与史书并读\n\n757年春，肃宗的行在已转到凤翔，长安仍在燕军控制中。两唐书都记杜甫后来离开长安赴行在，记述地点和授官有差异。诗与史书可以并读，诗中景物难以用来确定他当时的居所或具体逃亡路线。",
    note="五言律诗，通常系于至德二载春。此处录《全唐诗》传世文本。",
    sources=evidence("poem poem_note ndu du"))

chapters = {
    fang: [
        ("从县令做到华清宫营缮差遣", "房琯由门荫入弘文馆求学，后来曾任地方县令、监察御史。《旧唐书》记他多次治理地方事务，也曾奉命整治华清宫旁官署。天宝中因与李适之、韦坚等交好而贬宜春。从宜春到琅邪、邺郡、扶风，他先后任太守，后再入朝为左庶子、宪部侍郎。这些调动发生在安史战事之前。", "fang", "@v245_arrest", [xuan]),
        ("战时赶赴玄宗行在", "玄宗出长安后，房琯追随入蜀，先在普安见玄宗，获得宰相职任。玄宗得知李亨在灵武即位，又命房琯与韦见素、崔涣奉册宝前往。列传记他们在顺化见到肃宗。所以奉使名义上的目的地与途中实际见面地点，也可以在不同材料里分别查到。", "t218 fang su", "@v248_west @v248_seal", [xuan,su]),
        ("以宰相身份申请领兵", "房琯到肃宗行在后受到礼遇，主动请率兵复两京，获准自行选用部分僚属。李揖、刘秩任行军司马、参谋，王思礼也奉命协助。他分作南、中、北三路，分别由宜寿、武功、奉天进攻。列传和编年史把他的战前选择与随后失利连在一起，仍应分别查行动和史家评论。", "fang t219", "chentaoxie", [su,guo,li]),
        ("陈涛斜失利后仍留朝", "中北两军先遇安守忠，唐军牛车在火势和狭迫军阵中失控，房琯再用南军作战又败。之后房琯赴行在请罪，肃宗一度仍任用他，命收合散卒。记载中的兵数与车数可用来了解史家所见规模，仍难独立核定。战败后继续任职，也显示军事问责和宰相任免没有同日完成。", "fang t219", "chentaoxie dismissal", [su,mi]),
        ("罢相以后杜甫为何涉入", "757年御史弹劾门客董庭兰，房琯罢相，张镐接掌政事。杜甫上疏，认为不应因此罢免房琯，自己也受到推问。《旧唐书》房琯传和《通鉴》记了门客案，杜甫本传又提供上疏的一面。把它和上年陈涛斜战败分开读，才能理解杜甫申说所针对的处置。", "fang t219 du ndu", "dismissal", [du,su]),
    ],
    lin: [
        ("玄宗第十六子，幼年由兄长照料", "李璘是玄宗第十六子，母为郭顺仪。《旧唐书》说他幼年失母，由后来的肃宗照料。他在开元年间受封永王，也曾遥领荆州大都督。较早的遥领和战时真正离宫赴镇，指挥范围和实际可动用的人力财力都有差别。", "lin t219", "grant", [xuan,su]),
        ("分命诸王时实际去江陵的人", "玄宗入蜀途中命多位亲王兼领不同地区。永王受命节制山南东道、岭南、黔中、江南西道，途经襄阳，到江陵扎驻。史书特别指出几位同时受命者没有出镇。读任命时可辨明哪位亲王真正到地方，这决定军队和财赋是否实际交到其手中。", "lin t218", "grant jingling", [xuan]),
        ("江陵聚兵涉及钱粮与任官", "李璘增加兵力、自行补署一些官员。旧史记江淮租赋积于江陵，他取其一部分用于军费，也记谋士建议把握长江下游。史书将这些记录用于说明扩大权力的经过，数目和动机仍需区别看待。此后肃宗要求他回蜀，他仍留在江陵。江陵长史李岘则离开军府，赴肃宗行在，同一道节度的属官后来也有不同去向。", "lin t219", "jingling fleet", [su]),
        ("沿江向东后发生了什么", "李璘自江陵沿江东下。李希言等地方官质问行兵缘由，永王分别遣将向吴郡、广陵施压，后在当涂、丹徒一带交战。编年史记当时江淮震动。可以对照舟师经过的地方与各郡的回应，再看李白何时被卷入幕府，而无需凭诗中表态推断所有人的用意。", "lin t219 bai", "fleet @v43t_libai_yongwang", [su,bai]),
        ("战败与幕府成员后来各有遭遇", "诸镇应对永王东下时，部分永王部将离散，李璘后来逃向江西并遇害。《旧唐书》和《通鉴》记他被江西方面追击，具体死法有异。《旧唐书》写到追兵擒获、李璘中箭的经过，《通鉴》在二月以败死一语记结局。李白因进永王幕府受到追究，后来获赦。皇子、将领与诗人的处置有各自的责任和时间，不能视作同一结局。", "lin t219 du bai", "lin_end @v43t_libai_yongwang", [su,bai]),
    ],
    du: [
        ("春望的春天与城中生活", "长安在756年失陷，肃宗先在灵武即位，后转驻凤翔。《春望》一般系在757年春。诗从长安草木花鸟写到战事与家书，读来可见等待家人消息的沉重。与城内官员、宫人受搜捕的编年记载对读，两种材料各自留下了占领中的生活。", "poem poem_note ndu t218", "@v248_capital spring", [su]),
        ("到行在以后为房琯上疏", "杜甫后来离开长安，投奔肃宗行在，任职拾遗。《新唐书》系在至德二载，记他到了凤翔，任左拾遗。《旧唐书》写彭原和右拾遗。房琯罢相后，他上疏申救，受到推问。两种正史的差异可以和凤翔行程、罢相月份一起核看。", "du ndu fang t219", "fengxiang dismissal", [su,fang]),
    ],
    su: [
        ("彭原定运输线，凤翔等各路兵", "同样是江淮财赋，玄宗先在成都任命第五琦，肃宗后在彭原接受改运建议。转到凤翔后，来自西北镇戍的兵马与送至汉中的庸调相继到达。把行在迁移放到水陆交通图上看，才能理解关中决战准备所需的人、货与时间。", "t218 t219 su", "@v248_tax route fengxiang", [mi]),
        ("陈涛斜和清渠是两次未能取长安", "756年房琯出兵陈涛斜，两路先败，南军再战也未果。次年郭子仪与王思礼合兵到长安西，又在清渠遇伏而败。此后朝廷用官爵收编散卒。两次败战和军费紧张相互交织，也能解释为何收复两京前还要重新集结并倚重外援。", "t219 fang guo", "chentaoxie qingqu certificates", [fang,guo]),
    ],
    bai: [
        ("永王幕府与江上行军", "玄宗令永王节制四道，李璘到江陵募兵，未从肃宗召令，率舟师顺江东下。李白卷入幕府，留下《永王东巡歌》等作品。诗可说明他如何描绘这次出兵，案牍和史传则说明出兵与获罪的经过，两类材料不足以单独解释所有政治动机。", "du bai lin t219", "fleet lin_end @v43t_libai_yongwang", [lin,su]),
    ],
}
for pid, parts in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=f"{person['name']}：{person['call']}", dek=person["summary"],
            sections=[], sources=[])
    article = tables["articles"][pid]
    article["sections"] = [row for row in article["sections"] if "_v249_" not in row["id"]]
    for index, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(id=f"{pid}_v249_{index}", title=title, text=body,
                                        kind="史实与解读", people=people, sources=evidence(keys),
                                        events=[event_id(link) for link in links.split()]))
    extend(article, "sources", [source for row in article["sections"] for source in row["sources"]])
    extend(person, "sources", article["sources"])

relations = [
    (su, fang, "请兵收复长安的宰相", "先任其出战、后罢其相位的皇帝", "房琯奉册宝到肃宗行在，领兵败于陈涛斜，757年罢相。", "fang t219"),
    (su, lin, "幼时由他照料的异母弟", "曾照料他的兄长", "李璘受玄宗命出镇后，肃宗令他回蜀，永王未从命而引船军东下。", "lin t219"),
    (xuan, lin, "受命赴江陵的第十六子", "授他四道节制的父亲", "玄宗入蜀途中发制令永王出镇。", "lin t218"),
    (du, fang, "曾上疏申救的宰相", "曾上疏为他申说的谏官", "房琯罢相后杜甫上疏。", "fang du ndu"),
    (bai, lin, "曾入其幕府的永王", "幕府中的诗人", "李白在永王败亡后受到牵连，后获赦。", "lin du bai"),
]
period = "安史之乱·至德初年"
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if ((row["from"], row["to"]) not in pairs or row["period"] != period)]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from":start, "to":end, "role":role, "inverse":inverse,
                                 "note":note, "period":period, "sources":evidence(keys)})

context = tables["reignContexts"][su]
extend(context, "events", [event_id(row[0]) for row in rows])
extend(context, "people", [fang, lin])
extend(context, "sources", evidence("t219 lin fang poem_note"))
profile = tables["dynastyProfiles"]["tang"]
section = next(row for row in profile["sections"] if row["id"] == "tang-transformation")
addition = ("756年冬至次年春，彭原和凤翔逐步接入江淮供给，但唐军在陈涛斜、清渠两度未能进取长安。"
            "同一时期，永王军与朝廷在长江下游交兵，河北城池相继易手，困在长安的杜甫写下《春望》。")
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
extend(section, "sources", evidence("t219 fang lin poem_note"))
extend(profile, "sources", section["sources"])

data["version"] = 223
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
