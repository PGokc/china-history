#!/usr/bin/env python3
"""Document the court, army households and Chang’an in 843."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (262, 263)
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
    return key[1:] if key.startswith("@") else "v289_" + key

refs = dict(princess="v288_princess", hui="v288_hui", diary="v287_diary4", mian="v288_mian")
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八上·会昌三年", "https://zh.wikisource.org/wiki/舊唐書/卷18上#會昌三年",
     "记太和公主还京、讨刘稹制、东市火及《宪宗实录》进呈。"),
    ("chron", "《资治通鉴》卷二百四十七·会昌三年", "https://zh.wikisource.org/wiki/資治通鑑/卷247",
     "记北边战事、昭义继任、三镇交涉、太原出军和犒赐。"),
    ("liu", "《旧唐书》卷一百六十一·刘从谏", "https://zh.wikisource.org/wiki/舊唐書/卷161#劉從諫",
     "记刘从谏卒、郭谊等匿丧、刘稹争领军镇及裴氏。"),
    ("shi", "《旧唐书》卷一百六十一·石雄", "https://zh.wikisource.org/wiki/舊唐書/卷161#石雄",
     "记早年从军、流白州、复用、奉命迎公主与出征昭义。"),
    ("hui_mission", "《旧唐书》卷一百七十三·李回", "https://zh.wikisource.org/wiki/舊唐書/卷173#李回",
     "记科举、历官、河朔奉使、入相及宣宗朝任免。"),
    ("he", "《旧唐书》卷一百八十一·何弘敬", "https://zh.wikisource.org/wiki/舊唐書/卷181#進滔子_弘敬",
     "记何进滔子袭魏博、赐名及出兵昭义。"),
    ("zai", "《新唐书》卷一百七十二·王宰", "https://zh.wikisource.org/wiki/新唐書/卷172#智興子_晏宰",
     "王宰为王智兴之子，亦见名晏宰，传载从军及出镇。"),
    ("edict", "李德裕《讨刘稹制》", "https://www.shidianguji.com/zh/book/SK2274/chapter/1m12vj6pc38y1",
     "《会昌一品集》存其制文，可查官军纪律和保护田宅的条款。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wu, dey, prin, mian, wenmo, uke, zhang, liu, en, qiu, shen, gong, ch, lishi, lujun = (
    "t_wuzong", "t_lideyu", "t_taihe_princess", "t_liumian_tang", "t_wenmosi", "t_ujie_khagan",
    "t_zhangzhongwu", "t_liucongjian", "t_ennin", "t_qiushiliang", "t_lishen_tang", "t_cuigong_tang",
    "t_chenyixing", "t_lishi_wenzong", "t_lujun_tang",
)
shi, zhen, lihui, he, zai = (
    "t_shixiong_tang", "t_liuzhen_zhaoyi", "t_lihui_tang", "t_hehongjing", "t_wangzai_tang",
)
home, guiyi, zhaoyi, three, orders, diary, market, pay = [
    eid("obj_" + key) for key in ("home", "guiyi", "zhaoyi", "three", "orders", "diary", "market", "pay")
]
archives = "v288_obj_archives"
profiles = [
    (shi, "石雄", "河东将领，迎太和公主归唐后转赴昭义", "从徐州军校起家，曾在讨伐李同捷时任职，又因被劾长流白州。复用后从刘沔，会昌三年迎回太和公主，继而参与昭义战事。", "", "shi ann chron", "石雄如何从边将转入昭义战场"),
    (zhen, "刘稹", "刘从谏之侄，争领昭义军务", "刘从谏去世后，刘稹在昭义军府支持下暂掌军务，请朝廷授节。朝命令其护丧东归，未准接任。844年，刘稹被部将郭谊所杀。", "编年记其父为刘从素。刘从谏是其叔父。", "liu chron ann", "从昭义军府的继任安排到朝廷拒绝授节"),
    (lihui, "李回", "户部侍郎兼御史中丞，会昌三年奉使河朔", "长庆初进士，又登制科。会昌三年代表朝廷与河朔军镇交涉，昭义平定后入相。", "本名李躔，后来避武宗庙讳改名。", "hui_mission chron ann", "李回怎样从办文书和钱谷到出使河朔"),
    (he, "何弘敬", "何进滔之子，魏博节度使", "父死后由军中推领魏博，次年获朝廷授节。会昌三年赐今名，在军事与外交压力下加入对昭义的战争。", "编年在较早条目中沿用弘敬，本纪作重霸，编年作重顺。", "he ann chron hui_mission", "何弘敬继领魏博以后如何面对昭义之争"),
    (zai, "王宰", "忠武节度使，兼掌河阳行营军务", "王智兴之子，早年随军参加平淄青。会昌三年以忠武军参加对昭义的战争，后又兼河阳行营招讨。", "两《唐书》另可见王晏宰之名。", "zai chron ann", "从平淄青到会昌行营，王宰与军镇差遣"),
]
for pid, name, call, summary, note, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=[])

topics = [
    (home, "太和公主归朝，三段行程与两个封号写法", "迎回、奏捷和入京在史书中分开登记", [prin, shi, mian, wu, uke],
     [
         ("从和亲到北边重逢", "长庆年间太和公主和亲回鹘。回鹘牙帐崩溃后，她先卷入护送受阻和乌介部迁徙，期间遣使接通唐廷。会昌二年唐廷曾遣人送冬衣，直到三年正月，刘沔部将石雄才在塞外战事中迎回公主。"),
         ("何时到长安", "《资治通鉴》把迎回、河东奏捷和入京分条；《旧唐书》武宗本纪二月记捷报、三月记公主至京，编年则将到京系于二月。到塞内与到宫城也有距离，须顺着各条行程辨读。"),
         ("封号和归朝礼仪", "编年写公主到章敬寺前受百官迎，再至光顺门上表，朝廷遣使慰劳，并安排进见与祭告。《资治通鉴》用安定大长公主，《新唐书》列传题定安公主、记原封太和。封号写法与月次都保留两书的记载。"),
     ], "ann chron princess hui shi"),
    (guiyi, "归义军的编置与撤并", "从天德求援、赐名领军到分隶诸道", [wenmo, mian, zhang, wu],
     [
         ("归义军原由谁领", "嗢没斯早先率部求谷，而后归附。唐廷授归义军差遣并赐名李思忠。此处军名指唐廷曾设的一支军，与稍后沙州张议潮所领的归义军相隔数年。"),
         ("朝命安置与河东奏报", "李思忠请求与数位首领赴京。会昌三年二月，唐廷停归义军，令所部士卒分隶诸道并优给粮赐。编年随后载刘沔奏称有三千余士卒拒绝分隶，和四十三名首领一道被杀。这是编年所录一方军报。"),
         ("不同归附人群的遭遇", "张仲武名下另有卢龙收降与分送诸道的记录。两地所报涉及不同军队、批次和时点。朝廷允许部分首领进京，也有士卒被转隶乃至杀害，军籍变化落在具体的人身上。"),
     ], "ann chron hui mian"),
    (zhaoyi, "从刘悟到刘稹，昭义节度可以继承吗", "军中暂领、护丧归洛与朝廷授节", [liu, zhen, wu, dey, he],
     [
         ("先看一次得到认可的继任", "敬宗朝刘悟死后，昭义军府支持刘从谏接手。朝廷经过廷议，先用他暂领，后正式授节。到843年，同一军镇再次由军中安排继任时，朝廷面对的是另一套局势。"),
         ("看病榻、军府和上报", "编年叙刘从谏病重时已有继任部署，刘稹一方秘不发丧，继而请为留后。唐廷命其护送刘从谏丧柩赴洛阳，廷议一度考虑以亲王遥领缓办，李德裕主张及时处置。"),
         ("为何河朔旧例成了争执焦点", "刘稹向朝廷解释其请，朝臣则区分魏博、成德等镇已被承认的交接与昭义新请。此前刘从谏获准接任也曾经过两道任命。这些差别说明军府事实、朝廷承认与正式官职需要逐条查验。"),
     ], "ann chron liu hui_mission"),
    (three, "李回奉使河朔，三镇各自面对什么", "成德、魏博出兵，卢龙与河东协调军务", [lihui, he, zhang, mian, zai, dey],
     [
         ("一使受命，数镇各有事务", "李回传交代出使缘由，会昌三年朝廷欲使昭义不能联结河朔。成德与魏博邻接昭义东部州县，朝廷希望两镇担任邻近方向的军事任务。出使的任命范围和每一站的事迹须按材料分别读。"),
         ("从表态到动兵还有距离", "成德王元逵和魏博何弘敬先后受命。编年对王元逵实际到军、何弘敬等待和朝廷放出忠武军过魏境的命令分有记录。朝廷需要两镇合作，后者也要衡量部众、辖境以及昭义方面的交涉。"),
         ("幽州和太原的另一件事", "幽州张仲武、河东刘沔此前都经办回鹘事务，史书叙两人不协。李回传写朝廷希望他们协调。刘沔调义成和李石接河东另可在十月条中查到。"),
     ], "chron ann hui_mission he"),
    (orders, "《讨刘稹制》怎样约束入境官军", "保存民居、坟墓、桑麻与田苗的制书", [wu, dey, zai, shi, zhen],
     [
         ("文告发布给哪些人", "《会昌一品集》存李德裕起草的讨刘稹制，武宗本纪也录有关制书。文字同时宣布对刘稹的处置、各镇分工，以及官军进入州县以后的纪律。"),
         ("战时什么仍归百姓", "制书不许毁坏民居、发掘坟墓、捉拿平民，对桑麻田苗另有约束。规定所触及的是住宅、祖坟和赖以维生的作物。"),
         ("诏令落地怎样查", "十一月编年记王宰所部焚大小箕村，河东、泽潞双方文书也谈到兵与民。禁毁条文见于中央命令，村落损失要再读各时各地的报告，方能理解诏令与实际的距离。"),
     ], "edict ann chron"),
    (diary, "圆仁日记里的长安寺院和居住文书", "七月登记同住者，以及为弟子求墓地", [en, wu],
     [
         ("同住的人如何进入簿册", "会昌三年七月二日，圆仁记奉命清点寺中住处。他在牒中分列自己、僧人惟正和惟晓、行者丁雄万，注明房内无其他客僧及俗客。禁令要求寺院不得擅留未登记的僧、沙弥和俗客。"),
         ("一场丧事经过哪些人", "七月下旬惟晓久病去世，圆仁次日递交多份文书，其中一份说师徒无钱买地，请寺中执事拨地。惟晓于二十七日葬在春明门外资圣寺瓦窑北角地。日记留下住所、寺院管理和送葬行程，能补朝廷政令里少有的个人经验。"),
         ("这是毁佛前哪个阶段", "日记还记六月部分佛教章疏被焚、秋间查核僧籍。所见涉及京城和传到京城的消息。会昌五年的全国性处置有另条法令，阅读时按年份和地点辨明各项限制。"),
     ], "diary ann"),
    (market, "长安东市失火，两种史料怎样记", "一条日记与一条本纪，月份各有写法", [en, wu],
     [
         ("圆仁记下了货物和市家", "圆仁在会昌三年六月二十七日条记东市大火，连及市场中储存的货物。日记记有四千余家、绢帛与药材等受损，其范围和数字缺少官府逐户清册可供核对。"),
         ("本纪把东市火排在八月", "《旧唐书》武宗本纪八月也有东市失火条。两条都指出东市，月份有异，不能据这两则简短记录确认究竟为一火异记或先后两火。"),
         ("宫寺也有失火记录", "本纪在六月另记神龙寺火，圆仁同月还写长安别处起火。阅读可先区分地点，再谈有无关联，居住区、寺院和市肆各自保存的消息并不一样。"),
     ], "diary ann"),
    (pay, "太原兵出征前为何只发一匹绢", "军中旧例、府库不足和李石的筹措", [lishi, mian, wu, zhen],
     [
         ("北边战事后又准备出军", "刘沔离任河东后，李石接任。昭义战事延续，朝廷又命太原发军。编年说一部分军士此前戍守横水，希望过正旦再行，仍须按令当时开拔。"),
         ("应给两匹，实给一匹", "编年记河东旧例出军给绢两匹，府库不足，李石出私绢相助，实际每人给一匹。这里记的是临行犒赐，可与州县官俸、平日军粮分开看。"),
         ("年底的争执怎样接到后来", "这一条系会昌三年十二月，已近下一公历年。会昌四年正月杨弁逐李石的事另见编年。库绢从哪里来、此前有没有久积欠发，现存文字未留完整账目。"),
     ], "chron ann"),
]
for oid, title, subtitle, persons, sections, keys in topics:
    body = "\n\n".join(f"{heading}\n\n{paragraph}" for heading, paragraph in sections)
    put("objects", oid, title=title, subtitle=subtitle, people=persons, symbol="doc.text", image=None,
        dynasties=["tang"], body=body, note="", sources=evidence(keys))


def event(key, month, category, title, body, impact, keys, roles=None, objects=()):
    civil = "843—844" if month.startswith("十二月") else "843"
    roles = roles or {wu: "在位时所记"}
    identifier = eid(key)
    put("events", identifier, year=f"会昌三年{month}（{civil}）", sortYear=843, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=list(objects))
    extend(tables["reignContexts"][wu], "events", [identifier])


event("new_year", "正月", "文化", "武宗因边军在外停元日朝会",
      "元日原有大朝会，武宗本纪记当年因军队尚在野外，停办元会。",
      "这是当年宫廷节仪的变动。公主归朝时另有百官奉诏出迎的安排。", "ann", objects=[home])
event("shi_rescue", "正月", "军事", "石雄在塞外战事中迎回太和公主",
      "刘沔部将石雄出塞与乌介部交战，迎得太和公主归唐。编年将此事系于正月庚子。",
      "先有塞外迎回，再有河东奏捷和长安入觐。乌介此后仍见于北边记载。", "chron ann shi hui",
      {shi: "从河东出塞迎公主", prin: "随唐军回塞内", mian: "河东主帅", uke: "率部离战地", wu: "在位时接报"}, [home])
event("shi_report", "正至二月", "军事", "河东奏回鹘战事，石雄获擢升",
      "河东上奏战果及迎回太和公主，石雄随后任天德军防御使。武宗本纪将奏报记在二月。",
      "奏报中的战果为唐军统计。公主此时已归唐营，后来才到京。", "ann chron shi",
      {mian: "以河东奏捷", shi: "因迎回公主受擢", prin: "奏报涉及归朝行程", wu: "接奏任官"}, [home])
event("guiyi_reassign", "二月", "政治", "唐廷停归义军，令部众分隶诸道",
      "李思忠请携数位归附首领赴京，唐廷随后下停归义军之命，安排所属士卒分隶诸道并优给粮赐。",
      "分隶是朝廷的安置命令。三月所载河东军报显示，一批士卒抗拒分隶，遭到杀害。", "chron ann hui",
      {wenmo: "请与数人赴阙", wu: "下停军分隶之命", mian: "其后上报部众拒命"}, [guiyi])
event("jiaofang", "二月", "文化", "朝廷申令禁在六坊内立私庙",
      "朝廷对若干京城坊内立官员私家祭祀庙宇的做法重新定界。武宗本纪记六坊内不许，偏坊先前已有的可以保留。",
      "此处私庙为私家祭祖设施，和圆仁日记所记寺院住僧是不同事务。", "ann")
event("kyrgyz_horses", "二月", "政治", "黠戛斯使者注吾合索入朝献马",
      "黠戛斯遣注吾合索献名马二匹，唐廷由太仆卿赵蕃宴劳，武宗随后接见。",
      "使团到京有编年可循。随后讨论册命、安西和北庭，各有独立议程。", "chron ann", objects=[home])
event("anxi_debate", "二月", "经济", "议安西、北庭时，朝臣追问驻军粮运",
      "武宗想通过黠戛斯接洽安西、北庭。李德裕等以路远、须置戍兵、粮食不知从何处运输为由劝止。",
      "奏议留下对人员和供给成本的判断。议案当时停止。", "chron",
      {dey: "奏陈驻兵和输粮困难", wu: "听议后停止"}, [guiyi])
event("gong_out", "二月", "政治", "崔珙离开相位，任右仆射",
      "编年记中书侍郎、同平章事崔珙罢为右仆射。本传把罢相与会昌年间对旧事的追究相连。",
      "崔珙的前任盐铁转运和后来升贬可沿本传读。会昌三年另一位崔姓宰相崔铉在五月入相。", "chron ann",
      {gong: "罢相转任右仆射", wu: "在位时改任"})
event("he_named", "二月", "政治", "魏博节度使获赐名何弘敬",
      "编年在本年二月记赐名弘敬。史书对赐名前本名称呼不同，武宗本纪作重霸，编年作重顺。",
      "何进滔去世后军中推其子，次年朝廷给节度，赐名又在会昌三年。", "chron ann he",
      {he: "魏博在任时获赐名", wu: "赐名弘敬"}, [three, zhaoyi])
event("prin_return", "二至三月", "政治", "太和公主入长安，朝廷迎谒改封",
      "公主抵京，百官在章敬寺前奉迎。她到光顺门易服上表，武宗遣人慰劳，随后入宫。",
      "编年系二月并作安定大长公主，武宗本纪系三月，《新唐书》列传题定安公主。", "chron ann princess",
      {prin: "入朝并改封", wu: "命百官迎接"}, [home])
event("kyrgyz_envoy", "三月", "政治", "赵蕃获命安抚黠戛斯，另议册命",
      "唐廷命赵蕃为安抚使，李德裕奉命起草给黠戛斯可汗的书信。书中提出遣使通意，待回奏之后再行册礼。",
      "命使和完成礼仪须分别确认；书中援引同姓的外交语言，不能充当双方家族谱系的实证。", "chron",
      {dey: "奉命草书", wu: "命赵蕃为使"})
event("guiyi_report", "三月", "社会", "刘沔奏报归义军拒绝分隶后遭杀",
      "《资治通鉴》载河东刘沔奏称，三千余士卒和四十三名首领拒绝改隶，皆遭杀害。",
      "数目来自唐军奏报。同条另报幽州接收人数，各有自己的群体范围，不能相加为一批。", "chron",
      {mian: "向朝廷具奏", wenmo: "此前归义军主将", wu: "在位时收到河东军报"}, [guiyi])
event("weizhou_review", "三月", "政治", "李德裕重论维州旧案，悉怛谋获追赠",
      "李德裕上奏重述当年悉怛谋归附而被送还吐蕃，希望朝廷给予追赠。武宗追赠悉怛谋为右卫将军。",
      "这是一方当事人十余年后递交的申论，原决策还须和文宗朝当时的议论互读。", "chron",
      {dey: "递交重论维州之奏", wu: "下追赠之命"})
event("liu_money", "春间", "经济", "昭义牙府曾从马牧、商旅和盐铁取给",
      "编年在叙刘从谏末年时，追记昭义有马牧与盐铁方面的收益，也有富商得牙职而经商牟利。",
      "概括来自编年对此前事务的回叙。史书附有财用数额，但缺少逐笔账簿，难求准确实收。", "chron liu",
      {liu: "任内军府经营", zhen: "继任所面对的军府", wu: "在位时所见昭义局势"}, [zhaoyi])
event("liu_dies", "四月", "政治", "昭义节度使刘从谏去世，初未公开发丧",
      "刘从谏病重时，昭义军府已布置接掌事宜。其死后郭谊等匿丧，刘稹在军府支持下权领。",
      "病中预做安排、死亡、公开发丧各有时间。编年记刘稹生父刘从素，刘从谏是他的叔父。", "chron ann liu",
      {liu: "去世前安排镇务", zhen: "侄，权掌军务", wu: "此后处置昭义交接"}, [zhaoyi])
event("zhen_claim", "四至五月", "政治", "刘稹请领昭义，朝命护丧赴洛",
      "刘稹一方希望朝廷认可留后并给符节。武宗命其护送刘从谏丧柩赴洛阳、听候处置，刘稹未奉行。",
      "敬宗时刘从谏先暂领、后来获节度；这一次军府的推举未获同样认可。", "chron ann liu",
      {zhen: "昭义暂领，求正式授节", liu: "此前的昭义节度使", dey: "议如何处置刘稹", wu: "命护丧归洛"}, [zhaoyi, three])
event("zhen_debate", "五月", "政治", "昭义继任廷议出现亲王遥领与出兵两案",
      "部分廷臣倾向以亲王遥领，给镇中缓办的余地。李德裕强调昭义地近京畿，应及时处置，武宗支持用兵。",
      "亲王遥领在前已有施用，军府实掌和名义领衔各有其人。此处仍是廷议中的方案。", "chron ann",
      {dey: "主张及时处置", zhen: "交接争议所涉人", wu: "裁决出兵"}, [zhaoyi, three])
event("campaign", "五月", "军事", "朝廷削刘稹官爵，命诸镇讨昭义",
      "编年五月记削刘稹官爵，并分派成德、魏博等镇及邻近军镇承担行营事务。",
      "武宗本纪在九月录载相关制书。命兵和本纪录制的月次分开列出。", "chron ann liu",
      {wu: "下令诸镇出兵", zhen: "被削官爵", he: "魏博受命", zai: "忠武军参战"}, [orders, three])
event("procession", "五月", "社会", "武宗限诸道长官的随身人员数",
      "本纪记节度使随身人员不得过六十人，观察使四十人，经略使、都护三十人。",
      "这些是朝廷对不同地方官职随身人员设置的上限。实际人数还需核对军府名册。", "ann")
event("temple_construction", "五月", "文化", "长安营造望仙设施",
      "武宗本纪在本年记营建望仙观，编年另见望仙台的写法。",
      "纪传写宫廷营造时用名不同。把它同后来寺院查检并读，可见京城同时存在的多类宗教活动。", "ann chron", objects=[diary])
event("qiu_leaves", "六月", "政治", "仇士良致仕，退出神策军权中心",
      "编年记仇士良在六月致仕。本纪与圆仁日记还在这一月记载其去世。",
      "致仕与死亡是两项记录。此前仇士良参与文武两朝交接，掌军时的经历可由人物页回读。", "ann chron diary",
      {qiu: "去职，另有去世记载", wu: "在位时所记"})
event("buddhist_texts", "六月", "文化", "圆仁记长安焚佛教章疏",
      "圆仁日记六月条转述皇帝命焚若干佛教章疏，记述中见《涅槃》相关疏文。",
      "这里是当年针对佛书的消息。寺院查籍与会昌五年的大规模废寺有不同时间。", "diary",
      {en: "记寺中所得消息", wu: "在位时发生"}, [diary])
event("shenlong_fire", "六月", "社会", "武宗本纪记神龙寺失火",
      "武宗本纪在六月记录神龙寺火。圆仁同月也记录京中寺院、草场或市场起火的消息。",
      "先按各史料所用地名分别记。东市和神龙寺应分条阅读。", "ann diary", {en: "日记另记京中火情", wu: "在位时所记"}, [market])
event("market_diary", "六月27日", "经济", "圆仁记长安东市失火，波及市肆货物",
      "圆仁六月二十七日写东市失火，提到烧到市肆和货物，日记还记有当时估计的受损家数。",
      "本纪八月也记东市火。现有文字不足以确认两条是否同一场火，其所载数额亦无逐户清单可校。", "diary ann",
      {en: "日记载东市所闻", wu: "在位时发生"}, [market])
event("en_report", "七月2日", "社会", "圆仁具牒登记寺中同住的僧人与行者",
      "圆仁记七月二日奉命验寺中住户，具牒报自己、惟正、惟晓及行者丁雄万的身份。",
      "这份住处名单是圆仁的个人记录，保存了寺院如何应对查籍。", "diary",
      {en: "在日记中录下住处人员", wu: "在位时长安查籍"}, [diary])
event("lihui_depart", "七月", "政治", "御史中丞李回奉命宣慰河朔",
      "朝廷派李回赴河朔商议昭义之役，向魏博、成德等镇说明朝廷对节度继承的裁决和用兵意向。",
      "奉使任命的范围、两镇出兵进度和对幽州的协调，可对读编年与李回传。", "ann chron hui_mission",
      {lihui: "以御史中丞奉使", he: "魏博节帅受宣慰", zhang: "传记记有协调之事", wu: "遣使"}, [three])
event("lu_recruit", "七月", "军事", "卢钧受昭义招抚差遣",
      "时在山南东道的卢钧获命承办昭义招抚，朝廷在出兵过程中也布置接触、安抚事宜。",
      "招抚职衔体现朝廷对地方接收的安排，不能据任命推当时已入潞州。", "chron ann",
      {lujun: "受昭义招抚差遣", wu: "下任命"}, [orders])
event("shi_deputy", "七月", "军事", "昭义行营先以石雄为李彦佐之副",
      "李彦佐受行营任命而行程延缓，朝廷先让石雄协助。石雄此前奉命任天德军防御使。",
      "任副使和后来实际接替各有阶段，诸书对职衔和月次并不完全相同。", "chron ann shi",
      {shi: "由北边转参与昭义行营", wu: "命石雄为副"}, [three])
event("weixiao_burial", "七月下旬", "社会", "惟晓病逝，圆仁向寺院递牒求葬地",
      "惟晓久病于长安，七月二十四日去世。圆仁记次日为墓地向寺中执事具牒，后来葬于春明门外一带。",
      "从申文到出城安葬中留下时间和地点，墓地的精确位置未能据此确认。", "diary",
      {en: "记同住弟子的病逝和安葬", wu: "在位时所记"}, [diary])
event("chen_out", "八月", "政治", "陈夷行外任河中",
      "此前参与回鹘赈粮和前朝宰相处分等朝议的陈夷行，离中枢出任河中节度使。",
      "河中调任可接续阅读会昌初年陈夷行再次入相的条目。", "ann chron",
      {ch: "外任河中", wu: "任命方镇节帅"})
event("ennin_home", "八月", "社会", "圆仁向长安的新罗出身军官打听归国",
      "圆仁八月到访永昌坊，向新罗出身的神策军官李元佐等求助，希望得到归国的途径。",
      "私人求助经过日记可查。正式获许出城和后来渡海归国各有后续行程。", "diary",
      {en: "亲记在长安求助经过", wu: "在位时圆仁居京"}, [diary])
event("market_annals", "八月", "经济", "武宗本纪记长安东市火",
      "武宗本纪将东市火列于八月。东市也是圆仁当年日记提到发生火灾的地点。",
      "本纪与日记的月次不同，单凭地点吻合无法判定是否同一场火。", "ann diary",
      {wu: "在位时京城失火", en: "同年六月日记另记东市火"}, [market])
event("he_moves", "八月", "军事", "王宰获命取道魏境，何弘敬继而出兵",
      "编年叙朝廷命忠武军王宰经魏博趋磁，何弘敬随后上报渡漳出兵。",
      "读魏博表态时需分清收到朝命、上奏意向与实际动兵三步。", "chron zai he hui_mission",
      {he: "上报魏博出军", zai: "奉命取道魏境", wu: "调动诸镇"}, [three])
event("battle_report", "八月", "军事", "科斗寨受攻，河阳告急",
      "编年记昭义将薛茂卿攻陷科斗寨，河阳方面告急。此后朝廷重新安排河阳的供饷与行营差遣。",
      "各军早期报告的兵力和伤亡来自当事方叙述，宜与后来围绕天井关的进退合读。", "chron",
      {zhen: "薛茂卿所属昭义军", wu: "在位时接战报", zai: "此后兼领河阳行营"}, [orders])
event("edict", "九月", "社会", "讨刘稹制申明保护民居、坟墓和田苗",
      "武宗本纪录制书，申明官军不得毁坏民居、侵掘坟墓、擒执平民，并对原户桑麻、田苗加以保护。",
      "文书可以说明朝廷对军纪的要求，十一月编年仍见战事中有焚村记录。", "ann edict chron",
      {wu: "发布制书", dey: "奉命起草制文", zai: "前线将领", zhen: "制书所讨"}, [orders])
event("zai_heyang", "九月", "军事", "王宰兼管河阳行营，地方另有人筹饷",
      "王茂元去世后，朝廷以王宰兼河阳行营军务，敬昕办理地方供馈。",
      "领兵和供给并置，由不同官员经办。河阳因近东都，也牵涉洛阳的防守。", "chron ann zai",
      {zai: "兼行营军务", wu: "调整河阳及行营差遣"}, [orders, pay])
event("shi_replaces", "秋间", "军事", "石雄接替李彦佐经办昭义行营",
      "编年秋间记用石雄代李彦佐，接手原由李彦佐领办的行营事务。",
      "纪传关于正式招讨职衔及月份有异，行动与任官记载适合分开读。", "chron ann shi",
      {shi: "从副手接替主将", wu: "调整行营人员"}, [three])
event("monk_registry", "秋间", "文化", "圆仁记长安查校僧籍，涉及名册与居处",
      "圆仁记查验僧尼资格和名册，缺名者面临还俗。他此前也记寺院清点一房住户。",
      "日记保存圆仁居处和所得消息。各地实行时间和人数需另据地方材料。", "diary",
      {en: "在长安记录僧籍查验", wu: "在位时所记"}, [diary])
event("archives_finish", "十月", "文化", "李绅监修进呈新修《宪宗实录》四十卷",
      "武宗本纪记李绅监修、史官郑亚等进新修《宪宗实录》四十卷。此前奉诏重修时已要求保留旧本。",
      "进书条明记新本卷数。旧本是否在此时同时进呈，不能仅由旧诏确定。", "ann",
      {shen: "监修进书", wu: "受进书", ch: "曾参与旧本修撰"}, [archives])
event("shi_award", "十月", "军事", "石雄战报至朝，赐帛分给军中",
      "编年载石雄接替李彦佐后攻取五寨；十月武宗在朝议中称许。石雄将受赐之帛分给部属。",
      "军功报告和朝廷受报各有时点。分帛记在编年石雄受赏之下。", "chron ann shi",
      {shi: "上报战果，获赐后分帛", wu: "论功加赏", dey: "在朝参与议论"}, [three])
event("lishi_he_dong", "十月", "政治", "刘沔调义成，李石接河东",
      "朝廷调河东刘沔赴义成，以曾任荆南节度使的李石接掌河东。",
      "编年将调任与幽州、河东两帅不协相连。传记因纪事重点不同，所述调任因由尚须互证。", "chron ann mian hui_mission",
      {mian: "由河东移义成", lishi: "接河东节度", zhang: "前此参与北边军务", lihui: "曾奉使协调", wu: "调任两地军帅"}, [pay, three])
event("official_cost", "十一月", "经济", "朝廷命吏部逐条论减冗官",
      "本纪记吏部奉命条列应减官员。官籍厘核涉及各地官额和长期俸给。",
      "这一年所见是核议之命，后来裁减时另有数额，不能将后来的统计提前。", "ann", objects=[archives])
event("tangut_six", "十一月", "政治", "灵、夏等六道以兖王领衔安抚党项",
      "盐州、邠宁先后上报边情。李德裕请以皇子统六道，朝廷以兖王李岐挂衔，命李回为副、郑亚办判官事务。",
      "衔称所及有诸道和百姓。编年载李回为副，皇子是否亲到州镇还需另据行程。", "chron",
      {lihui: "受安抚党项副使之命", dey: "奏请跨镇协调", wu: "任兖王领衔"}, [three])
event("annam_work", "冬间", "社会", "安南修城役引发军士作乱",
      "编年记安南经略使武浑役将士修城，军士作乱，焚城楼、劫府库。武浑奔广州，监军段士则随后安抚军众。",
      "修城用人、军众举动和地方权力接手是连续的三件事。编年未留修城工役簿。", "chron")
event("zai_pass", "十一至十二月", "军事", "天井关在昭义与王宰军间反复得失",
      "编年十一月先载王宰取天井关、再记昭义军一度复关及陵川之战。武宗本纪十二月又记王宰奏收天井关。",
      "月次和奏报有各自叙事节奏。这几条不可简写成同一日永久易手。", "chron ann zai",
      {zai: "忠武军争天井关", zhen: "所属昭义军一度复关", wu: "收到前线军报"}, [orders])
event("villages_burn", "十一月", "社会", "天井关战事波及大小箕村",
      "编年记王宰所部取关后焚大小箕村。此前制书对破坏民居与擒执平民有禁令。",
      "记载能确认村庄卷入战争，受损住宅、田亩和人口无详册。", "chron edict",
      {zai: "所部在此期间进军", wu: "此前下有保护民居制书"}, [orders])
event("zhen_offer", "冬间", "政治", "李石收到昭义来书，朝廷议受降条件",
      "刘稹遣人携李恬信致李石，提出归命并护刘从谏之丧赴洛。李石上闻，李德裕请须刘稹正式到境请罪，再派人接纳。",
      "来信和唐廷同意的接纳办法分别可见，尚未达成当年受降。", "chron liu",
      {zhen: "遣人致书", lishi: "收到书信后上闻", dey: "议接纳条件", wu: "采纳奏议"}, [zhaoyi])
event("taiyuan_pay", "十二月", "经济", "太原出征军士例给两匹绢，临行只发一匹",
      "编年记河东出军有给绢旧例，府库不足，节度使李石取私绢相助，每名军士临行实得一匹。",
      "犒赐争执发生在岁末。后来的杨弁兵变另系会昌四年正月。", "chron ann",
      {lishi: "河东府库不足时筹绢", wu: "在位时命河东发军"}, [pay])

event("mountain_rain", "秋间", "社会", "河州附近大风与溪谷涨水伴随吐蕃内战",
      "编年叙吐蕃内战时记河州一带飞沙、大风、溪谷水涨，并记战斗期间有人溺亡。",
      "这则材料以战事为主。灾时地貌和行军受阻可据文概知，民户受灾人数及田地损失无详载。", "chron")

chapters = {
    shi: [
        ("从徐州军校到白州流人",
         "石雄早年在徐州军中任事，王智兴讨李同捷时曾用他掌一部军。后来王智兴表劾石雄，朝廷免其死而流白州。本传把处分与军中人心、主帅疑忌联系起来。表劾文书和完整案卷没有一同保存，传记的解释与可确认的流放处分宜分别读。白州在岭南，后来复用又将他带回北边军镇，两段任命的环境相隔甚远。",
         "shi chron", "@v282_shi_xiong_exile shi_rescue", [wu, mian]),
        ("怎样回到北边任事",
         "流放以后石雄重新被起用，会昌初在河东主帅刘沔麾下任将。回鹘局势已由牙帐崩溃转成部众南行、在塞边求食或交战，河东也需同幽州、振武等地通报。监军、节度帅和分道出兵诸将各有权限，石雄的任用要从刘沔主管北边事务说起。",
         "shi chron mian", "@v288_hui_break @v288_three_areas shi_rescue", [wu, mian, zhang]),
        ("迎公主以后，哪件事先上闻",
         "刘沔遣石雄出塞，在与乌介一部的战事中迎得太和公主。编年正月记迎回，本纪二月记捷报。石雄获擢天德军防御使。公主从塞内后来到京，武宗还另命百官迎谒。人的行程和军将受赏是两条可互校的时间线。",
         "shi chron ann princess", "shi_rescue shi_report prin_return", [wu, mian, prin, uke]),
        ("从副使到接替行营",
         "昭义继任争执期间，朝廷先命李彦佐领行营。编年记其久未前进，先用石雄为副，后又令石雄代办。史书有时按职衔记录，有时按实际上军时间写。分开读这几条，可见他由天德军职迅速调往另一方向，其间已有一道副使任命。",
         "shi chron ann", "shi_deputy shi_replaces zai_heyang", [wu, zhen, zai]),
        ("前线报功与军中分帛",
         "编年记石雄接领军务后攻取五寨，后来将战果报朝廷，武宗在十月朝议中称许，赐以帛。编年和本传都留下石雄分赏给士卒的记述。传中以此表彰将领，连续数月的军费和犒赐还须考察河东等地的另外记载。",
         "shi chron ann", "shi_award shi_replaces taiyuan_pay", [wu, dey, lishi]),
        ("接纳潞州来降时还有哪些人",
         "次年昭义部将郭谊杀刘稹，遣使归降，《旧唐书》记石雄受命前往潞州，拘执有关将领。他在前期迎公主、秋间转行营、次年接纳降方所做的事各异。王宰、何弘敬等人的任命和活动可沿相邻事件读，传记叙功各有重心。",
         "shi liu zai chron", "shi_rescue zai_pass shi_award @v43t_zhaoyi", [wu, zhen, zai, he]),
    ],
    zhen: [
        ("刘稹在昭义刘氏家族中的位置",
         "刘稹是刘从谏的侄子。《资治通鉴》记刘稹的父亲为刘从素，《旧唐书》叙刘从谏死时也称刘稹为侄，石雄传在接掌军务一段则作子。家内称谓和掌镇安排相连，读人物世系仍以可核的生父、叔侄分别解释。",
         "chron liu shi", "liu_dies zhen_claim", [liu, wu]),
        ("先前那一次节度交接",
         "刘稹成长前后的昭义由刘氏两代掌握。此前刘悟死后刘从谏受军中支持，朝廷讨论许久，先让他暂领，后来才正式任节度。到843年，昭义再次请沿类似方式交接。理解刘稹的请节理由，需要把昭义本地成例与魏博等镇的用人安排都放进来。",
         "liu chron ann he", "@v280_liu_interim @v280_liu_granted zhen_claim", [liu, wu, he]),
        ("谁在病丧前后参与接掌",
         "编年写刘从谏病重时已安排若干军府人事。刘从谏卒，郭谊等秘不举丧，刘稹被推上前台。刘从谏妻裴氏在列传里另有安抚诸将家属的事迹。把病中布置、将领匿丧和裴氏后来的一次宴会分开，才能把各人可核的行动分辨清楚。列传把宴会系于拒命之后。",
         "chron liu ann", "liu_dies zhen_claim campaign", [liu, wu]),
        ("请节和应当护丧赴洛的争执",
         "刘稹先以军镇继任为目标，希望获得符节。朝廷答以护丧赴洛，曾讨论以亲王遥领给一段过渡时间。李德裕主张出兵，武宗同意。刘稹后来又上书解释请求，朝臣则反复援引昭义靠近京畿、此前授节方式不同等理由加以反对。",
         "chron ann liu hui_mission", "zhen_claim zhen_debate campaign lihui_depart", [liu, dey, wu]),
        ("当战事推到州县和村落",
         "昭义所辖的州县在战事发展中并不都同声同向。有将领向朝廷归附，有部将曾与前线的王宰秘密联络。王宰取天井关后一度又失，后来转争陵川。相关军报须结合朝廷制书和村落受损并读，方能看到军府之外当地人的处境。",
         "chron ann edict", "edict zai_pass villages_burn", [wu, zai, shi]),
        ("书信所求与最终的结局",
         "刘稹曾遣人给河东李石送来洺州刺史李恬的信，表示全族归命、奉先帅丧归葬。李德裕奏定临境接纳的条件，当时没有受降结果。到会昌四年郭谊杀刘稹，石雄奉命赴潞。这里的不同来书、受降方案和最终军府内部行动各有发生时间。",
         "chron liu shi", "zhen_offer @v43t_zhaoyi", [liu, wu, shi, lishi]),
    ],
    lihui: [
        ("李躔与李回为何是同一人",
         "《旧唐书》记李回字昭度，先名躔，后因避武宗庙讳改名。长庆初登进士，再应贤良方正制科，早年任滑台从事、扬州掌书记，继入御史台与京兆府。这些职历使他有了处理使府文书、京城户事和朝廷奏案的经历。滑台是义成军所在，扬州属淮南使府。此后他由地方进入御史台，所任官职的管辖范围随之改变。",
         "hui_mission", "lihui_depart tangut_six", [wu, dey]),
        ("入朝办案，再兼御史中丞",
         "仕途中他任职方员外郎时判户部案，又任吏部员外郎、判南曹，并曾在制诰、刑部任事。武宗即位后由工部侍郎转户部侍郎，会昌三年兼御史中丞。传中所列职名分属钱谷、用人和监察，奉使时他是带着朝命交涉的朝官。七月本纪还记朝议原拟张贾，最终才决定派李回。",
         "hui_mission ann chron", "lihui_depart archives_finish", [wu, dey]),
        ("在魏博和成德怎样解说朝命",
         "昭义争节以后，唐廷希望魏博和成德就近出兵。《旧唐书》记李回向两镇解释朝廷曾认可两镇的交接办法，并强调昭义地近京畿，当另行裁决。此言出自负责交涉的一方，仍需对读刘稹请节和地方上奏的理由。",
         "hui_mission chron ann", "zhen_claim lihui_depart he_moves", [wu, zhen, he]),
        ("奉使还涉及幽州与太原",
         "李回传还叙幽州张仲武、河东刘沔之间有隙，朝廷用李回传达希望协力的意思。编年后来仍写两帅之间未能尽释前嫌，随后出现调刘沔去义成、以李石接河东的命令。两种文字对使者调解的效果侧重不同。",
         "hui_mission chron ann", "lihui_depart lishi_he_dong", [zhang, mian, lishi, wu]),
        ("为什么又受命协理六道",
         "盐州、邠宁奏边患后，李德裕请由皇子名义统合相关各道，另用朝臣办事务。兖王受任大使，李回为副，史官郑亚为判官，另有安抚地方百姓的职责。中央设这些衔名可见于编年，落到各地的办案与调解成效仍少同日记录。",
         "chron hui_mission", "tangut_six lishi_he_dong", [dey, wu, mian]),
        ("从会昌入相到外任",
         "昭义之事结束后，李回获同平章事。武宗去世后本传记他办理山陵，再赴西川。大中初又有调湖南和贬州事，稍后仍回中枢并再任西川节度。把任免顺序、传记对他与李德裕关系的解释及新朝处置分开读，才能看出一次出使以外的仕途变化。",
         "hui_mission chron", "@v43t_zhaoyi lihui_depart tangut_six", [wu, dey, he]),
    ],
    he: [
        ("何氏在魏博怎样立足",
         "何弘敬的父亲何进滔先在魏博军中任职，田弘正讨淄青时也曾随军。太和年间魏博军人杀史宪诚，推何进滔知留后，之后得到朝廷任命。这个过程可用来解释魏博军中职位和朝廷给节为何在不同时间发生，也说明父子接掌之前还有一段军中人事史。",
         "he chron", "@v288_weibo_interim @v288_weibo_granted zhen_claim", [wu, zhen]),
        ("父死后，军中推领与朝廷给节",
         "何进滔去世，军中推其子掌镇。列传记朝廷曾通过河中、沧州方面派人劝他入朝另候命令，何氏没有依从，最终获授魏博节度。武宗初两年的本纪与编年有月次差别，可确认先推掌、再暂领、继而正式授节的次序。",
         "he ann chron", "@v288_weibo_interim @v288_weibo_granted he_named", [wu, liu]),
        ("重霸、重顺和弘敬",
         "《旧唐书》武宗本纪在先前的魏博交接记载里写何重霸，《资治通鉴》会昌三年赐名条作何重顺。何弘敬是后来通行的名字，列传则从头用弘敬称之。军镇相同、父子关系相同、同年赐名的事件可核，据此识别这些记法所指人物。",
         "ann chron he", "he_named @v288_weibo_interim lihui_depart", [wu, lihui]),
        ("收到朝命后为什么还要等",
         "昭义起争后，唐廷命魏博承担邻近州县的军事事务。《旧唐书》说何弘敬未立即出动；编年还记录其上奏和双方联络。魏博已经取得朝廷给节，它既须回答朝使，又须决定是否实际调动本军。有使者来传朝意和军队真正出发，中间隔有时间。",
         "he chron hui_mission", "campaign lihui_depart he_moves", [lihui, wu, zhen, zai]),
        ("渡漳出兵可在哪些文字里看到",
         "编年把王宰受命取道魏博与何弘敬随后率军渡漳连叙。何弘敬传又写在成德进兵以后他才出师。两书各用一段事情解释数镇如何参战。将魏博所领任务、成德接到命令的时间、王宰后改兼河阳分别看，便能分辨同役各军的位置。",
         "he chron zai hui_mission", "he_moves zai_heyang zai_pass", [wu, zai, lihui]),
        ("又一次父子交接和军中态度",
         "宣宗朝何弘敬继续受加官，咸通初去世后何全皞继领魏博，也获朝廷降符节。其后何全皞为军人所害，魏博再推新帅。本传将几次交接连续记述，显示家族延续依赖军中接受和中央授命，两者在不同阶段可能各有先后。",
         "he chron", "@v288_weibo_granted he_named @v43t_zhaoyi", [wu, zhen, zai]),
    ],
    zai: [
        ("何以又称王晏宰",
         "《新唐书》记王智兴有子晏宰，后来去掉晏字而称王宰。元和十三年会攻李师道时，晏平和晏宰随父参与。王宰长成后隶神策军，又先后外任。把书中两种名写法和父兄职历对上，才能从淄青的旧战事走到武宗朝的忠武节帅。",
         "zai chron", "he_moves zai_heyang", [wu, shi]),
        ("从光州、盐州到领忠武",
         "王宰曾为光州刺史，传记载观察使段文昌荐举，后来调盐州，并历邠宁等地。列传评价他持法严，这属史臣所存治事印象。会昌回鹘战事之后王宰徙领忠武，因昭义争节，忠武军很快受到朝廷在东面和河阳之间的调遣。",
         "zai chron ann", "shi_rescue campaign zai_heyang", [wu, zhen, shi]),
        ("取道魏博的命令为何值得单读",
         "王宰曾奉命经魏博趋磁州。编年紧接着写何弘敬渡漳出军，王宰传也把这件事与催促魏博联系起来。忠武军先获的差遣与后改河阳行营的差遣各有时间，它们交错反映了朝廷在要求各镇出兵的同时也在调整人力与地段。",
         "zai chron he", "he_moves zai_heyang lihui_depart", [wu, he, lihui]),
        ("河阳为何分给两人经办",
         "王茂元死后，王宰以忠武节帅兼河阳行营，另有敬昕办理地方供饷。朝廷一边要让军队在前线持续作战，一边须维持河阳及其所邻东都的运输与守备。行营职任与地方经费交付不同人经办，使传记的一段军职安排也能接到当年的钱粮故事。",
         "zai chron ann", "zai_heyang battle_report taiyuan_pay", [wu, lishi, zhen]),
        ("关口得失之外还牵涉村庄",
         "十一月编年先记王宰入天井关，再记昭义军复关，继而王宰攻陵川；本纪在十二月另载王宰奏收天井关。编年还记其所部在这一阶段焚大小箕村。同年制书曾申明保护居民住宅和田苗，两类文件对照后，地方生计受到的影响才看得更具体。",
         "zai chron ann edict", "zai_pass villages_burn edict", [wu, zhen, shi]),
        ("昭义之后为何又见河东",
         "昭义军府内部杀刘稹，王宰、石雄各有事迹见于纪传。之后王宰曾任河东节度，宣宗朝又调河阳等职。个人在不同书传中争功、论职的叙述有所侧重，按每一次领军、奏事和调镇分开查，可循官职从忠武、河阳到太原的变化。",
         "zai shi chron ann", "@v43t_zhaoyi zai_pass shi_award", [wu, shi, zhen]),
    ],
    prin: [
        ("在塞外获迎后，几时才到长安",
         "会昌三年石雄出塞迎回公主，旧唐书本纪二月记河东捷报，三月记公主至京。编年则在二月写她到章敬寺前受百官迎，随后入宫，称她为安定大长公主；《新唐书》列传题定安公主。把报捷、到京和新封号分开，才能接续她从求使、领冬衣到回宫的经历。",
         "ann chron princess shi", "@v288_winter_coat shi_rescue shi_report prin_return", [wu, shi, mian]),
    ],
    en: [
        ("在圆仁房中，谁需要写进文书",
         "会昌三年七月，圆仁按朝命为居处具牒，把本人、同住僧人和行者列出。二十余日后，惟晓病逝，又要向寺中执事申请葬地，后来安葬在春明门外一带。对居住、死亡和出城的记叙，留下寺院日常运作的细部，也给秋间僧籍查检提供了具体背景。",
         "diary", "en_report weixiao_burial monk_registry", [wu, qiu]),
        ("东市火的消息怎样进入两种文字",
         "圆仁日记六月记东市火和受损的市肆，本纪写东市火在八月。两条文字都很短，不能由同一地名确定是否同一次灾害。圆仁同时也有向长安新罗人联系归国的记述。同年日记的城市片段可以同朝廷纪年并读，保留各自的消息来源和取材角度。",
         "diary ann", "market_diary market_annals ennin_home", [wu, qiu]),
    ],
    liu: [
        ("临终安排为何需要回看昭义家产与军府",
         "编年叙刘从谏时提到战马饲牧、盐铁收入以及大商获得牙职，又写他病时用人布置。后来叔死侄掌和家属向诸将妻室求助，各见于不同史条。由此可以把节帅家庭、使府旧人和商业财源放在一起看，史书写定的金帛数目仍无逐笔账簿相校。",
         "chron liu", "liu_money liu_dies zhen_claim", [zhen, wu, dey]),
    ],
    wu: [
        ("北边形势转向昭义的一年",
         "会昌三年初，河东奏得太和公主，唐廷另与黠戛斯议使节。继而昭义刘从谏去世，围绕刘稹请节又有亲王遥领、宣慰河朔、分道出兵等不同安排。同年圆仁记长安住处开始造册，朝廷还要处理军士给绢等事。按不同日期看，更能读出宫廷与州镇何时各有应对。",
         "chron ann diary", "prin_return zhen_debate lihui_depart en_report taiyuan_pay", [prin, zhen, lihui, en, lishi]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v289_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, persons) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=persons, events=[eid(key) for key in events.split()],
                                        sources=evidence(keys)))
    extend(article, "sources", [ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (wu, shi, "先迎回太和公主，后赴昭义行营", "论边功、调赴昭义的皇帝", "天德受职和兼行营各有任命。", "shi chron ann"),
    (wu, zhen, "争承昭义节度的刘从谏之侄", "未准给节并下制讨昭义的皇帝", "先有护丧赴洛之诏，后出兵。", "chron ann liu"),
    (wu, lihui, "奉朝命宣慰河朔的御史中丞", "命李回奉使河朔的皇帝", "同年另任安抚党项副使。", "hui_mission chron ann"),
    (wu, he, "获赐弘敬之名的魏博节度使", "赐名并下令魏博赴昭义的皇帝", "史书对旧名有写法差异。", "he chron ann"),
    (wu, zai, "领忠武军并兼河阳行营的主将", "安排忠武军和河阳行营的皇帝", "供饷和军务分别设置差遣。", "zai chron ann"),
    (wu, lishi, "由荆南调任河东、筹发军绢的节度使", "命李石接掌河东的皇帝", "李石到任不久即须为出军筹绢。", "chron ann"),
    (liu, zhen, "亲侄，后权领昭义军务", "叔父，前任昭义节度使", "编年另记其生父为刘从素。", "liu chron"),
    (prin, shi, "从塞外迎其归唐的军将", "会昌三年获迎的公主", "石雄从刘沔出塞，到京迎谒另有记录。", "shi chron ann"),
    (lihui, he, "所赴宣慰的魏博节度使", "受命解释朝旨的朝臣", "魏博后来出兵，另见编年。", "hui_mission chron he"),
    (zai, he, "得知忠武将过魏境后发军的魏博节帅", "一度奉命取道魏境的忠武节帅", "两军最后所赴方向分别见于编年。", "zai chron he"),
]
period = "会昌三年"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append(
        {"from": a, "to": b, "role": role, "inverse": inverse, "period": period, "note": note,
         "sources": evidence(keys)}
    )
ctx = tables["reignContexts"][wu]
extend(ctx, "people", [shi, zhen, lihui, he, zai, en, lishi])
extend(ctx, "sources", evidence("ann chron diary edict"))

for key, objects, keys in [
    ("v277_tai_depart", [home], "ann princess"),
    ("v288_winter_coat", [home], "ann chron"),
    ("v288_wenmo_army", [guiyi], "chron hui"),
    ("v288_weibo_interim", [three], "he"),
    ("v288_weibo_granted", [three], "he"),
    ("v280_liu_granted", [zhaoyi], "chron liu"),
    ("v282_shi_xiong_exile", [home], "shi"),
    ("v43t_huichang_buddhism", [diary], "diary"),
    ("v283_weizhou_surrender", [], "chron"),
    ("v283_weizhou_reverse", [], "chron"),
    ("v289_weizhou_review", ["v283_obj_weizhou"], "chron"),
]:
    old = tables["events"][key]
    extend(old, "objects", objects)
    extend(old, "sources", evidence(keys))

overview = tables["events"]["v43t_zhaoyi"]
overview.update(body="843年刘从谏死，侄刘稹暂领昭义并请授节，武宗未准。李回奉命宣慰河朔，成德、魏博与邻镇先后参加战事。次年郭谊杀刘稹，石雄奉命赴潞受降。",
                impact="这场战争横跨两年。昭义前后两次继任办法、唐廷与河朔各镇交涉、民户受战事波及的经历，可沿各分条阅读。")
extend(overview, "people", [wu, dey, liu, zhen, shi, lihui, he, zai])
overview.setdefault("peopleRoles", {}).update({wu: "拒授节并布置讨昭义", dey: "议昭义继任和用兵", liu: "昭义前节度使",
                                              zhen: "请节未得，后为部将所杀", shi: "先领行营，后赴潞受降",
                                              lihui: "奉使河朔", he: "魏博出军", zai: "忠武军兼河阳行营"})
extend(overview, "objects", [zhaoyi, three, orders, pay])
extend(overview, "sources", evidence("ann chron liu shi edict"))
extend(ctx, "events", [overview["id"]])
princess = tables["people"][prin]
princess["note"] = "《资治通鉴》记归朝后封安定大长公主，《新唐书》列传题定安公主，记始封太和。"
archive = tables["objects"][archives]
addition = "\n\n新修本何时送进宫\n\n会昌三年十月，本纪记李绅监修、郑亚等进新修《宪宗实录》四十卷。早先诏令要求保存旧本，十月的进书条只记新本卷数。两条分别留下对旧本的要求和新本已成的记录。"
if addition not in archive["body"]:
    archive["body"] += addition
extend(archive, "people", [shen])
extend(archive, "sources", evidence("ann"))

data["version"] = 263
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
