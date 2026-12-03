#!/usr/bin/env python3
"""Trace the Hexi and Longyou transitions and Dazhong institutions."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (266, 267)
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
    return key[1:] if key.startswith("@") else "v293_" + key


refs = dict(dey="v291_dey", previous="v292_chron", trial="v291_case", wei="v283_wei", hou="v292_hou")
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八下·大中二至五年", "https://zh.wikisource.org/wiki/舊唐書/卷18下#大中二年", "见吴湘案复勘、州府交簿、接收三州七关、实录旧本及沙州置军。"),
    ("chron", "《资治通鉴》卷二百四十八·大中二、三年", "https://zh.wikisource.org/wiki/資治通鑑/卷248", "记录清水、三州七关、延喜门接见及河陇战后安排，又记周墀与郭太后礼议。"),
    ("later", "《资治通鉴》卷二百四十九·大中五年", "https://zh.wikisource.org/wiki/資治通鑑/卷249", "十一州图籍来献系于十月，沙州置归义军系于十一月。"),
    ("tibet", "《新唐书》卷二百一十六下·吐蕃传", "https://zh.wikisource.org/wiki/新唐書/卷216下", "述论恐热、尚婢婢的争战及张义潮举事、天德受表和归义军授职。"),
    ("cave156", "敦煌研究院·莫高窟第156窟", "https://www.dha.ac.cn/info/1425/3631.htm", "有咸通题记、窟主张议潮与宋氏出行图的现场照片及分段解说。"),
    ("cave17", "敦煌研究院·莫高窟第17窟", "https://www.dha.ac.cn/info/1425/3608.htm", "区分洪辩影堂与后来的藏经洞，附彩塑、壁画及P.3730所见手迹。"),
    ("cave94", "敦煌研究院·莫高窟第94窟", "https://www.dha.ac.cn/info/1425/3623.htm", "据张淮深墓志和变文说明张氏家族与石窟供养。"),
    ("qi", "杜牧《唐故江西观察使武阳公韦公遗爱碑》", "https://zh.wikisource.org/wiki/唐故江西觀察使武陽公韋公遺愛碑", "载大中三年受命撰碑日期及韦丹在洪州修屋、陂塘、水门、道路诸事。"),
    ("memorial", "杜牧《进撰故江西韦大夫遗爱碑文表》", "https://zh.wikisource.org/wiki/進撰故江西韋大夫遺愛碑文表", "与碑文互证撰述目的，可见杜牧自陈怎样择取地方治绩。"),
    ("zhou", "《旧唐书》卷一百七十六·周墀、崔龟从", "https://zh.wikisource.org/wiki/舊唐書/卷176#周墀", "载周墀行历、判度支及出镇东川，也可查崔龟从礼议及史馆工作。"),
    ("princess", "《新唐书》卷八十三·宣宗诸女", "https://zh.wikisource.org/wiki/新唐書/卷083#宣宗", "载宣宗十一女、万寿公主下嫁郑颢及婚礼车饰之议。"),
    ("zheng", "郑颢《奏进科目记》及传世文", "https://ctext.org/wiki.pl?chapter=297191&if=gb&remap=gb", "《全唐文》辑录郑颢文字，可查所进《科目记》的卷数与取材。"),
    ("wei_ao", "《新唐书》卷一百六十九·韦贯之附韦澳", "https://zh.wikisource.org/wiki/新唐書/卷169#韋貫之", "可核韦澳出身、义成入幕及在宣宗朝所任官职。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


xuan, dey, guo, zheng_m, mu, xian, bai, ma, li, appeal, du, dumu, zhong, shi = (
    "t_xuanzong_late", "t_lideyu", "t_guo_yian", "t_zheng_xiaoming", "t_muzong", "t_xianzong",
    "t_baiminzhong", "t_mazhi_tang", "t_lishen_tang", "t_wuruna", "t_ducong_tang", "t_dumu_tang",
    "t_zhangzhongwu", "t_shixiong_tang",
)
zhang, hong, zhou, ao, wan, hao = (
    "t_zhangyichao", "t_hongbian_dunhuang", "t_zhouchi", "t_weiao", "t_wanshou_princess", "t_zhenghao",
)
profiles = [
    (zhang, "张议潮", "敦煌起事，首任沙州归义军节度使", "848年在沙州起事并遣使东行。851年十一州图籍入朝，唐廷在沙州设归义军。莫高窟第156窟保留这位节度使的出行画。", "官书多作张义潮，敦煌题记与研究资料常作张议潮。", None, "tibet ann later cave156", "张议潮如何从沙州走到归义军"),
    (hong, "洪辩", "敦煌僧人，后任河西都僧统", "俗姓吴，通晓吐蕃语，协助张议潮。莫高窟第17窟最初是他的影堂，历史文书和其后的藏经洞故事可在这里相接。", "名末字原为上巩下言的字，今常写洪辩。", None, "cave17 cave156", "洪辩与藏经洞的第一重身份"),
    (zhou, "周墀", "兼有史馆、财计和地方治理经历的大中宰相", "进士出身，曾供职集贤、翰林，历洪州、义成。大中初判度支入相，举韦丹为循吏；数次论列任官与开边，后出镇东川。", "", None, "zhou chron ann qi", "周墀怎样论地方治理、任官和开边"),
    (ao, "韦澳", "曾佐周墀，后为宣宗编《处分语》", "韦贯之子，登进士及宏辞科。由义成幕府入朝，后历翰林、京兆。曾编次州郡风土、物产和利害供宣宗阅览。", "", None, "wei_ao chron later", "韦澳怎样把州县情形写给皇帝"),
    (wan, "万寿公主", "宣宗与晁氏之女，嫁郑颢", "宣宗为她婚事下诏，令婚车由银饰改铜饰，就夫家服礼等事另有告诫。她是懿宗李漼的同母姊妹。", "", xuan, "princess chron ann hou", "万寿公主的婚礼与唐代宗室生活"),
    (hao, "郑颢", "驸马、史官与贡举官", "郑絪之孙，进士出身，历校书郎、右拾遗，继而尚万寿公主。曾为周墀出镇事进言，任礼部时上进《科目记》。", "", None, "ann chron later zheng", "郑颢从进士、驸马到贡举官"),
]
for pid, name, call, summary, note, parent, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=parent, dynasty="tang",
        era="晚唐", kind="公主" if pid == wan else "人物", temple="", reign="", sources=sources(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=sources(keys))

passes, settlement, shazhou, mural, shrine, wedding, books, wei_dan, accounts, verdict, weizhou = [
    eid("obj_" + key) for key in ("passes", "settlement", "shazhou", "cave156", "cave17", "wedding",
                                 "books", "wei_dan", "accounts", "verdict", "weizhou")
]
guides = [
    (passes, "三州七关分几路接收", "请降、派使、收关与设置州治", [xuan, zhou, du], "doc.text", "ann chron tibet", [
        ("三州七关指的是哪里", "大中三年初，纪、传先列秦、原、安乐三州；安乐另见长乐的书写，后来称威州。七关中六关归泾原方向应接，萧关由邠宁方面收取。三州七关与西面沙州送来的十一州图籍各有来路。"),
        ("何时请降，何时收取", "《旧唐书》正月记康季荣奏及陆耽奉使，编年系于二月。六月以后又有分路进驻、接报和升置州治的记录。秦州收克与李玭奏报在官书中跨七、八月，日期须按各书原有的排列读。"),
        ("先看六关和萧关", "泾原奏报所记六关为石门、驿藏、木峡、制胜、六磐、石峡。萧关另由张君绪一线办理，随后诏设武州。地名照本纪或编年著录，转写异形及现代位置仍须逐关考证。"),
    ]),
    (settlement, "边地如何耕种、通商与换防", "五年免税、温池盐利和家书通关", [xuan, zhou], "doc.text", "ann chron", [
        ("给百姓和戍卒的办法", "招徕百姓垦三州七关土田，五年内不课租税，之后重定户籍。军中能就驻地营田者，度支可给耕牛、粮和种，收成补充军用。诏书另请筹用温池盐利支边。"),
        ("两份衣粮，两年轮换", "本纪制书分常例衣粮与度支加给，合两份，戍卒两年一替。长吏还应安存其家，已有田籍的官健在州县差役上有免除安排。诏书写明的是待遇标准，实际发放要另据核销记录。"),
        ("道路上的商旅与家信", "秦、陇之间筹设堡栅。商人往来、戍卒家属传信，关司不得任意阻滞；同一诏书也限制蕃人求市，反映放行有对象与边防条件。编年还记以新收地安置一部分配流者。"),
    ]),
    (shazhou, "沙州起事到归义军设置", "敦煌起事、道路传表和十一州图籍", [zhang, hong, xuan], "doc.text", "cave156 cave17 tibet ann later", [
        ("敦煌先有地方起事", "敦煌研究院据地方材料把张议潮在沙州起事系于848年。《新唐书》叙述州城接管、整军、遣使等先后，有关驿途还有经天德军上奏的记载。长安方面接报与沙州城内举事相隔一段时间。"),
        ("图籍什么时候到朝廷", "851年张议潮遣兄奉十一州资料入朝。《旧唐书》系于八月，称所献为户口，《资治通鉴》写作图籍，系十月。两书都记同年十一月在沙州置归义军。"),
        ("十一州可怎样理解", "编年列沙州外另十州，文书反映归附及授官所涉范围。同期三州七关另有朝廷分道接收，后来凉州、河渭仍有收取事。版图、军镇实际能及之处，须把不同地点与日期逐一核对。"),
    ]),
    (mural, "莫高窟第156窟的张议潮出行图", "咸通题记、两壁仪仗和河西生活", [zhang, hong], "building.columns", "cave156 cave94 tibet", [
        ("先给壁画定位", "张议潮出行图在第156窟南壁下部，与对壁宋国河内郡夫人宋氏出行图相对。前室另存咸通六年正月十五日的《莫高窟记》。壁画的成画背景因此可和大中年间起事分开。"),
        ("在长幅画面上看队列", "先看吹奏、击鼓和舞伎，继看骑仗、旗节与桥边执勤人，张议潮骑白马，身后来者继续成列。敦煌研究院页面有分段照片。观看时可以用榜题和仪物找到画面的中心。"),
        ("画卷里的河西日常", "出行图还绘随行的马、驮畜、飞驰的猎犬和道路旁田野，对壁则有辎车、乐舞和侍者。它是功德窟的供养与纪功图像，可以读衣装、仪节和社会身份。"),
    ]),
    (shrine, "莫高窟第17窟最初是洪辩影堂", "彩塑、树下侍者与后来的藏经洞", [hong, zhang], "building.columns", "cave17 cave156", [
        ("从第16窟甬道进入", "第17窟位置在第16窟甬道北侧，平面较小，北壁前为禅床和洪辩像。敦煌研究院把初建年代置于九世纪中叶，即洪辩活跃的归义军早期。"),
        ("看树与侍者怎样衬托塑像", "中坐的洪辩身着袈裟，背后对画菩提树，枝间有净水瓶与布袋。东、西两侧壁画各有侍者。图文资料还示出藏经洞文书中归于洪辩的手迹，可与塑像所处的影堂语境对读。"),
        ("文书晚些时候才进入小窟", "后来洞室封闭，内存写卷、绘画和文书，1900年才重新发现。藏品远至宋初，封闭的准确缘由还有不同解释。初建纪念空间、后来储置、近代发现是这处小窟的三段经历。"),
    ]),
    (wedding, "万寿公主的婚车为何改用铜饰", "下嫁诏、外命妇礼与编年月次", [xuan, wan, hao, bai], "doc.text", "chron ann princess later", [
        ("郑颢如何成为驸马", "郑颢是郑絪的孙子，先中进士，历校书郎、右拾遗等。编年记白敏中荐他，又有卢氏婚约被召还的叙述。女方和卢氏的声音在传世材料中都很少，婚事主要由朝廷一侧记录。"),
        ("车饰与夫家礼节", "有司原依惯例拟银饰，宣宗改令用铜，并要求万寿公主依命妇、士人家礼相处。诏书谈到奉舅姑，编年又载不得轻夫族、预政的告诫。车饰是节用示范，其他语句关乎宫廷与外家关系。"),
        ("下嫁月次怎样核对", "编年于848年十一月记婚事，《旧唐书》在850年二月记出降、授驸马都尉。《新唐书》公主传未标同样的年月。这里保留两书所记，暂将相关叙述和明确授官分别展示。"),
    ]),
    (books, "《具员御览》与两种《宪宗实录》", "官员名籍、修史与版本流传", [xuan, dey, zhou, ao], "doc.text", "ann chron wei_ao later", [
        ("皇帝案上的五卷册子", "令狐绹向宣宗解释六品以下多由吏部拟官，五品以上有相关名籍。编年记帝命宰相编《具员御览》五卷，置之案上。它便于看现任官员，与后来记地方利害的《处分语》不同。"),
        ("大中二年诏用旧本", "十一月本纪载令重行路随等旧修《宪宗实录》，会昌新修本及私抄交史馆，地方奉命查收。现存的是诏书所记处置，不能据之逐字恢复两个版本的内容。"),
        ("处分文书又怎样引用修史", "次年李德裕再贬制以改修《元和实录》为归责项目之一，同时提及吴湘案。原书今非完整存世，诏书所列罪名可用来理解新朝论争和版本取舍。"),
    ]),
    (wei_dan, "杜牧怎样为江西治水与修屋立碑", "从防火瓦屋、陂塘到史馆撰碑", [zhou, dumu, xuan], "doc.text", "qi memorial chron", [
        ("碑的开头在京城", "大中三年正月，宣宗问元和地方官谁最有治绩，周墀举曾领江西的韦丹，称他离世多年仍为人怀念。杜牧碑文自记正月二十日受诏，地方还被要求核实、呈递功状。"),
        ("洪州的办法很具体", "按碑文，居民原用竹茅，旱天失火易蔓延，逢涨水又受淹。韦丹让人烧瓦、备木料，给愿建屋者以赋役便利，再收归工料价。另疏水、筑堤、置斗门，修陂塘灌田。"),
        ("数字出自褒功文体", "碑文列瓦屋、楼、陂塘和田亩数，杜牧另有进表说明写作意图。碑的体例本在表彰政绩，数额依据这一传文列读，可以和地方遗迹及其他史书互核。"),
    ]),
    (accounts, "州府账物怎样交到下一任", "官本钱、共判文簿与欠项追征", [xuan, zhou, ma], "doc.text", "ann zhou chron", [
        ("官本钱是谁经手", "场院官领有官本钱，可用于机构经办财货。大中二年六月崔龟从奏称隐匿或欠官者应征足，按官典犯赃例处置，遇赦也不能一概免除。制度把经手和欠负责任连在一起。"),
        ("交割时应当交什么", "魏扶十一月奏，州府钱物、斛斗和文簿归录事参军专判，与长史通判，交代须具数上报。实物与账册都在交割范围内；没有悬欠时，经手者在选授上可获一定酬奖。"),
        ("边地财政也依赖接续", "后一年的边地营田、温池盐利、关镇衣粮增给又交度支办理。地方交账与朝廷调拨钱谷各有职掌，州府财计的运作可沿两组诏奏分别理解。"),
    ]),
    (verdict, "吴湘案复勘后怎样追责", "三司勘状、削官告与身后裁处", [appeal, li, dey, xuan], "doc.text", "ann chron trial", [
        ("从申诉接着查哪些人", "大中元年吴汝纳陈冤，次年本纪收录三司推勘。文书涉及案件初起、地方提讯、覆核官遭贬以及挽送家属差遣。最初的程粮钱和颜氏婚案之外，办案人如何供词也进入复查。"),
        ("生者贬官，死者削告", "新制对李回、郑亚、淮南判官等分别处分，又追夺已去世的李绅三任官告；崔元藻的原贬获议洗雪。处分照各人行职展开，法司和相府责任也在诏中被重提。"),
        ("旧案进入李德裕再贬制", "李德裕先贬潮州，再至崖州；再贬制并列吴湘和史书改修。诏、朝廷勘状和不同纪传提供不同侧面的文字，须保留责任认定与案件事实的材料来源。"),
    ]),
    (weizhou, "维州的三次变化如何连起来", "太和退城、会昌追赠与大中接管", [xuan, dey, du], "doc.text", "ann chron wei tibet", [
        ("831年先接收而后交还", "悉怛谋自维州归唐，李德裕遣人入城；文宗朝随后还城并交还降人。这个过程留下唐蕃和约、边防进退及降人的几方面争论。"),
        ("843年先追赠旧案当事人", "李德裕会昌三年上奏重述旧案，武宗追赠悉怛谋右卫将军。此时处分变动针对人的身后名位，维州的控制还未因此改变。"),
        ("849年才有西川重收奏报", "《旧唐书》九月、编年十月记收复维州。西川主帅在编年作杜悰，本纪传本有作杜忭。两书的月次保留分记，维州也应和北面三州七关分开。"),
    ]),
]
for oid, title, subtitle, people, symbol, keys, sections in guides:
    note = "敦煌研究院的洞窟页面收录两壁出行图分段照片。" if oid == mural else (
        "敦煌研究院的洞窟页面可对看塑像、影堂壁画及洪辩手迹。" if oid == shrine else "")
    put("objects", oid, title=title, subtitle=subtitle, people=people, symbol=symbol, image=None,
        dynasties=["tang"], body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note=note, hasReadingSections=True, sources=sources(keys))


def event(key, year, month, category, title, body, impact, keys, roles, objects=()):
    identifier = eid(key)
    era = {848: "大中二年", 849: "大中三年", 850: "大中四年", 851: "大中五年"}[year]
    put("events", identifier, year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=list(objects), sources=sources(keys))
    extend(tables["reignContexts"][xuan], "events", [identifier])

def add(year, key, month, category, title, body, impact, keys, roles, *objects):
    event(key, year, month, category, title, body, impact, keys, {xuan: "在位时事", **roles}, objects)


add(848, "dey_defended", "正月", "政治", "丁柔立上疏为李德裕申辩，贬南阳尉",
    "编年在吴湘案续审期间记右补阙丁柔立上疏，希望纠正李德裕贬潮州处分，随后坐阿附遭贬。",
    "编年还说丁柔立当初曾被荐给李德裕而未获用。进疏内容与朝廷定性各有一层。",
    "chron trial", {dey: "被丁柔立上疏申辩"}, verdict)
add(848, "trial_records", "二月", "政治", "三司上报吴湘案复勘，列明衙吏与官员",
    "宣宗本纪保留三司所报的多名经手人及供词。原判、覆按、后来受命押送家属者均有记载。",
    "复核比前一年上诉更进一步，具体裁断还可从后接的处置敕文查看。",
    "ann chron trial", {appeal: "此前申诉", dey: "案中被追责"}, verdict)
add(848, "trial_decrees", "二月", "政治", "吴湘案处分李回等，追夺李绅三任官告",
    "本纪列李回改湖南观察使、郑亚贬循州，另处置若干御史、判官和地方吏。李绅已卒，追夺三任官告，崔元藻此前贬命另议洗雪。",
    "任职变更、追削官告和本人罪责是不同结果，敕文还有不以父辈之罚及于李绅后人的规定。",
    "ann chron trial", {li: "死后追削官告", dey: "仍先依上年敕", "t_lihui_tang": "改授湖南"}, verdict)
add(848, "court_catalog", "二月", "政治", "宣宗命编五卷《具员御览》",
    "令狐绹讲到五品以上官有名籍、六品以下多由吏部注拟，宣宗命宰相编五卷御览，平时置在案上。",
    "同一记载还写宣宗读《金镜》和《贞观政要》。官员名籍与政书明显是不同用途。",
    "chron", {xuan: "命宰相汇编官籍"}, books)
add(848, "five_princes", "二月", "社会", "大明宫筹设五王院安置年幼皇子",
    "编年将择地与立濮王相邻记载。宣宗拟设五王院，术士柴岳明奉召就宫城择址应对，获束帛遣还。",
    "筹设和择地可确认，院舍什么时候完工没有在此条交代。",
    "chron ann", {xuan: "拟置五王院"}, wedding)
add(848, "uyghur_relocation", "二月", "军事", "室韦所收回鹘余众又被黠戛斯带往漠北",
    "编年记遏捻部众失去奚部接应，依室韦，遏捻另与亲属西走。其余人先分入室韦各部，随后被黠戛斯所收。",
    "编年另列甘州回鹘，两个支部的去向应分别理解。",
    "chron previous", {zhong: "编年记其催索遏捻"}, shazhou)
add(848, "go_chess", "三月", "文化", "宣宗本纪记侍诏顾师言与海外来客对弈",
    "《旧唐书》书作日本国王子来贡，宣宗命棋待诏顾师言与之对局。",
    "本纪有对弈的记载，来客的王子身份尚需异域史料独立核对。后出的棋话有更多细节，史实层只取本纪所载。",
    "ann", {xuan: "命顾师言对弈"}, books)
add(848, "zhou_chancellor", "三至五月", "政治", "周墀、马植由财计任职入相",
    "周墀先判度支。周墀、马植入相，《旧唐书》系于三月，编年列在五月并分别写到度支、户部与盐铁。",
    "大中初宰臣人事与财计使职多相衔接，马植授相月次在官书另有早记，按来源并存。",
    "ann chron zhou", {zhou: "由判度支入相", ma: "以盐铁任职入相"}, accounts)
add(848, "wei_counsel", "春夏间", "政治", "韦澳劝周墀以公议裁定赏罚",
    "周墀曾在义成幕府任用韦澳，入相之后问怎样处理繁重职任。韦澳以官赏刑罚应共同评议回答。",
    "这段对话见编年，留下幕府旧僚向新宰相提出的意见。",
    "chron zhou wei_ao", {zhou: "问佐政之道", ao: "劝以公议"}, accounts)
add(848, "guo_death", "五至六月", "社会", "懿安郭太后去世，身后礼议未定",
    "编年把郭太后去世系于五月，本纪系于六月。史传对其宫中最后一日有异议，宣宗当时命有司安排葬礼。",
    "郭氏是穆宗的生母、敬文武三帝的祖母。去世、安葬与神主祔庙是各有日期的事项。",
    "ann chron hou", {guo: "太皇太后去世", zheng_m: "同时代的太后"}, wedding)
add(848, "wang_rite", "六月", "文化", "王皞争郭太后合葬与配享，贬句容令",
    "太常礼官王皞主张郭氏合葬景陵、神主入宪宗庙。白敏中召问，周墀旁听，王皞随后遭贬。",
    "当时采用景陵旁葬安排；懿宗朝又处理配享。祔庙和陵园位置分别见于诸书。",
    "chron hou ann", {guo: "其葬地、庙享受议", bai: "召问礼官", zhou: "见证其辩"}, books)
add(848, "public_capital", "六月", "经济", "崔龟从奏追足场院经手的官本钱",
    "本纪载判度支崔龟从请足征欺隐、欠负之本钱，将隐盗依官典犯赃处置，例赦也不放免。",
    "问题落在场院官出入款项的责任，十一月另有州府账册、实物交代的奏请。",
    "ann zhou", {xuan: "听从判度支所奏"}, accounts)
add(848, "dey_yazhou", "九月", "政治", "李德裕自潮州再贬崖州司户",
    "编年记李德裕自潮州司马改崖州司户，李回另贬贺州。旧纪把再贬制列在次年九月，制书同时谈修史与吴湘案。",
    "迁命月份存纪传异文；崖州迁谪和前任潮州司马可沿官书区别。",
    "ann chron trial", {dey: "由潮州迁崖州", "t_lihui_tang": "同次左迁贺州"}, verdict, books)
add(848, "street_letters", "九月", "社会", "朝廷命焚埋街市所投匿名文书",
    "本纪诏文提到街市投匿名书、在箭或旗幡上写言，令经手人捕察，获此类物即焚埋。",
    "诏书处理无名文书的递传，与吴汝纳实名赴阙并送御史台属不同程序。",
    "ann chron", {xuan: "下有关匿名文书敕令"}, verdict)
add(848, "ledger", "十一月", "经济", "魏扶奏州府钱物、斛斗、文簿交代须报数",
    "魏扶在判户部事时请录事参军专判，长史参与通判，官员交割钱物、账簿、粮数时具报。",
    "报告无悬欠者，按例在选授上考虑优待。这条奏请同时规定了经手人与交代程序。",
    "ann", {xuan: "准奏州府财务交代"}, accounts)
add(848, "annals_revert", "十一月", "文化", "朝廷命恢复《宪宗实录》旧本",
    "宣宗命路随等修撰的旧本重新施行，收会昌所修新本和抄本入史馆，并令州府查访。",
    "诏书保存了恢复及收缴两个动作。李德裕再贬制又以会昌改修为一项指控。",
    "ann chron", {xuan: "令用旧本", dey: "其会昌修史随后被追责"}, books)
add(848, "marriage_chron", "十一月", "社会", "编年记万寿公主婚事，车饰改铜",
    "编年大中二年十一月载万寿公主与郑颢的婚事，宣宗令依外命妇规制以铜饰车。",
    "公主传也记易铜。《旧唐书》在大中四年二月才记出降并授驸马官，月次需要保留。",
    "chron ann princess", {wan: "公主出嫁见于编年", hao: "参与婚事"}, wedding)
add(848, "guo_burial", "十一月", "文化", "懿安郭皇后葬景陵之侧",
    "《资治通鉴》在十一月壬午记郭氏葬景陵旁。王皞此前主张合葬并祔宪宗室，其意见在当时未能采纳。",
    "配享此后再议；葬地位置与入庙时间可按出处分别找。",
    "chron hou ann", {guo: "葬景陵旁", xian: "景陵墓主"}, books)
add(848, "qingshui", "十二月", "军事", "崔珙奏克清水，县暂隶凤翔",
    "《资治通鉴》载凤翔奏克清水。清水原属秦州，秦州当时未复，朝廷暂使凤翔接管。",
    "这一临时归属说明收复通常分县、关、州逐个完成。次年再有秦州收取及相应调度。",
    "chron ann", {xuan: "准暂隶凤翔"}, passes)
add(848, "shazhou_uprising", "", "军事", "张议潮在沙州起事，遣人东行",
    "敦煌研究院把沙州举事系于大中二年。《新唐书》吐蕃传说张义潮联络地方人士，接掌州事，又遣使取道天德。",
    "沙州率先换手至长安任命需要时间。851年图籍到朝廷和置归义军各另立条。",
    "cave156 cave17 tibet ann later", {zhang: "在敦煌起事", hong: "据敦煌研究资料参与协助"}, shazhou, mural, shrine)
add(849, "wei_dan_stele", "正月20日", "文化", "周墀举江西韦丹，杜牧受命撰遗爱碑",
    "宣宗问宰臣元和循吏，周墀举韦丹。杜牧碑文记大中三年正月二十日受命，并载瓦屋、治水与陂塘事。",
    "史馆褒功与地方治理相联系。碑文和杜牧进表还可用来对照他的写作意图。",
    "chron qi memorial zhou", {zhou: "举韦丹治绩", dumu: "受诏写碑"}, wei_dan)
add(849, "river_conflict", "二月", "军事", "论恐热与尚婢婢仍争河州、鄯州一带",
    "编年载论恐热、尚婢婢两方相持。尚婢婢属将出战受挫，收余众回鄯州。",
    "这是吐蕃内争的一段，同时朝廷收到近边州关归附的消息。内争两方与沙州地方举事各有主体。",
    "chron tibet", {xuan: "在位时相关边情"}, passes, shazhou)
add(849, "pass_offer", "正至二月", "军事", "三州七关来降，陆耽奉使应接",
    "秦、原、安乐三州及石门等七关来降。旧纪正月记康季荣奏报，编年二月记诏遣太仆卿陆耽宣谕，另命沿边方镇应接。",
    "报降、派使和各镇入驻分属阶段。三州七关与后来沙州十一州的呈报分别阅读。",
    "ann chron tibet", {xuan: "命宣谕和分路应接"}, passes, settlement)
add(849, "appointments_discussed", "春间", "政治", "周墀论王宰求宣武、韦让求京兆",
    "编年记王宰入朝希望以使相领宣武，周墀上疏，王宰仍还河东；韦让欲领京兆，周墀另陈选任标准。",
    "边镇与京兆的任命分别经过议论。同卷又载周墀不赞成继续开边。",
    "chron zhou", {zhou: "分别对两项任官提出异议", "t_wangzai_tang": "求领宣武"}, books)
add(849, "zhou_leaves", "三至四月", "政治", "周墀出镇东川，郑颢再论其直言",
    "本纪三月载周墀改东川节度使，编年四月又记郑颢说周墀因直言入相、也因直言罢相，周墀随后加检校右仆射。",
    "官职任命、当事时的评价和后追加的官阶，分别有文本可查。",
    "ann chron zhou", {zhou: "由相位改镇东川", hao: "向宣宗论周墀"}, wei_dan, books)
add(849, "cui_wei", "四月", "政治", "崔铉、魏扶入相",
    "本纪载崔铉由御史大夫拜相，魏扶以兵部侍郎、判户部事拜相，另记马植移太子宾客、分司东都。",
    "魏扶前一年议州府交代，说明参与财计和入相的履历在大中朝可以接续考读。",
    "ann chron", {"t_cuixuan_tang": "再拜平章事", ma: "本纪记罢相分司"}, accounts)
add(849, "lulong_succession", "四至五月", "军事", "张仲武去世，卢龙军先推张直方",
    "编年有四月卢龙报丧、军推仲武之子直方继事，旧纪在五月载卒和知留后。",
    "先由军中推立，随后唐廷任留后、节度使。张直方年底离镇另见编年。",
    "chron ann", {zhong: "在卢龙任去世"}, passes)
add(849, "wuning_mutiny", "五月", "军事", "武宁军逐李廓，朝廷改授卢弘止",
    "编年载徐州军逐节度使李廓，郑鲁此前已就当地状况奏请更换。朝廷以义成节度使卢弘止改镇武宁。",
    "徐州军中先发生驱逐，再有朝廷任命。武宁军与同年幽州继任是两起事件。",
    "chron", {xuan: "改授武宁节度"}, passes)
add(849, "transport_coffins", "六月", "社会", "流贬者死于远方，家属可向刑部请归葬",
    "本纪载已经徒流、贬逐而死者，案情非属恶逆，允许经刑部陈牒归葬；绝远处可酌由官府给棺。",
    "诏有申请和核查条件。并非所有因罪离乡者的家属都能依此同样办理。",
    "ann", {xuan: "规定申请与给棺条件"}, verdict)
add(849, "six_passes", "六月", "军事", "康季荣奏收原州及石门等六关",
    "泾原奏称已接原州、石门、驿藏、木峡、制胜、六磐、石峡。本纪与编年都记原州和这六处。",
    "六关所涉泾原，萧关归邠宁一线。出接完成与先前受降奏报不在同一时间。",
    "ann chron", {xuan: "接收泾原奏报"}, passes)
add(849, "xiaoguan", "六至七月", "军事", "邠宁方面收萧关，朝廷诏设武州",
    "旧纪六月载张君绪奏收萧关，诏设武州；编年在七月记取萧关。",
    "萧关另于康季荣所收六关，合成七关，先后记日略异。",
    "ann chron", {xuan: "敕置武州"}, passes)
add(849, "street_space", "六月", "社会", "长安怀真坊侵街屋九间遭拆",
    "御史台奏义成军节度使韦让在怀真坊建屋侵街九间，已经令拆。",
    "这是里坊公共道路边界见于执法的个案。它与同年边地新设的堡栅、放行商旅，分别是都市与边地空间的安排。",
    "ann", {xuan: "收到御史台奏"}, accounts)
add(849, "changley", "七至八月", "政治", "长乐州改名威州",
    "编年记灵武节度使朱叔明聚长乐州，八月改威州。旧纪六月已记改名敕，初报来降则称安乐。",
    "安乐、长乐和威州分见受降、聚置和改名诸文，现代地望需结合志书考证。",
    "chron ann", {xuan: "敕改威州"}, passes)
add(849, "qinzhou", "七至八月", "军事", "李玭奏收秦州",
    "编年七月列凤翔李玭取秦州，本纪八月记奏报收复，随即收载相关诏书。",
    "秦州原属县清水此前暂隶凤翔。州的接收涉及道路、关镇和军民安置。",
    "chron ann", {xuan: "接凤翔奏"}, passes, settlement)
add(849, "yanxi", "七至八月", "社会", "宣宗在延喜门接见河陇来人",
    "本纪七月记数千人，编年八月记千余。都写到朝廷在延喜门接见河陇军民，并有变服、赐物。",
    "人数各依记录保留，宫门接见发生于三州七关接收时期。另一组沙州使臣带图籍入朝在两年以后。",
    "ann chron", {xuan: "登延喜门接见"}, passes, shazhou)
add(849, "land_relief", "八月", "经济", "三州七关招垦，五年内不课租税",
    "诏募百姓垦边地土田，五年不加租税。本纪还说五年后重定户籍为永业。",
    "免税前有招垦，期满后另定籍，属于三州七关接收后的民户安置。",
    "ann chron", {xuan: "颁招垦与免赋诏"}, settlement)
add(849, "salt_and_seed", "八月", "经济", "温池盐利拟供边费，军中营田给牛种",
    "诏委度支筹议温池盐利，以补边费。官军能在所驻处营田者，给牛、粮、种，所获供军。",
    "盐税经办、营田支给和民户垦田各有对象，文书多载制度标准。",
    "ann chron", {xuan: "令度支商议"}, settlement, accounts)
add(849, "guards_rotation", "八月", "军事", "三州七关驻卒倍给衣粮，两年换防",
    "制书将常年衣粮和度支加给并列，要求两年一替。长吏应看顾戍卒家口，有庄田户籍者可免某些差役。",
    "制度包含常例给付、额外经费和替期三件事。各军实际执行与否须另有拨运记录。",
    "ann chron", {xuan: "设守戍待遇和替期"}, settlement)
add(849, "letters_and_merchants", "八月", "社会", "关镇须放行商旅与戍卒家书",
    "秦州至陇州筹设堡栅。诏不许随意拦阻往来商旅、递家书的戍卒亲属；本纪同时另列对蕃人求市的限制。",
    "边关兼管守备与通行。开路并不等于对所有群体无条件开放市场。",
    "ann chron", {xuan: "明定边关通行对象"}, settlement)
add(849, "weizhou_recovered", "九至十月", "军事", "西川奏重新收取维州",
    "《旧唐书》在九月载西川奏报，编年十月记杜悰取维州。太和五年曾先受悉怛谋归附又还城，至此另一次接管。",
    "831年交还、843年追赠、849年再收是三个阶段。史书主帅名有传写异文，编年作杜悰。",
    "ann chron wei tibet", {du: "编年所载西川主帅"}, weizhou)
add(849, "reserve_renamed", "十月", "经济", "备边库改称延资库",
    "编年记冬十月把备边库改名延资库。会昌时备边库已见于战后财货处置，后来在大中朝继续作为财储名目出现。",
    "库名更改有据，库存实数和各类收入还须以财计文书分别查证。",
    "chron previous", {xuan: "改定库名"}, accounts)
add(849, "lulong_leaves", "闰十一月", "军事", "张直方离卢龙，军推周綝",
    "编年载张直方在当地面临军中异动，离镇入朝。卢龙军改推牙将周綝为留后。",
    "张仲武死后由子承职，到当年再度换人，可以看出地方军推和朝廷授官的两层程序。",
    "chron ann", {zhong: "此前主卢龙"}, passes)
add(849, "dey_death", "闰十一月", "政治", "编年记李德裕卒于崖州",
    "《资治通鉴》在大中三年闰十一月己未记崖州司户李德裕卒。此时其先前的吴湘案责任及会昌修史争论已经写入处分文字。",
    "这是编年所立时间。《旧唐书》本传载大中三年十二月卒，参读时保留月次区别。",
    "chron ann trial", {dey: "在崖州去世"}, verdict, books)
add(849, "temple_titles", "闰十一月", "文化", "宣宗追尊顺宗、宪宗并改题神主",
    "河陇收取后相臣请上宣宗尊号，编年称宣宗转命增顺宗、宪宗谥号，并重题神主。",
    "边地事件进入宗庙礼书。顺、宪二帝追尊与新占州地实际安置各有纪事。",
    "chron ann", {xuan: "命加二庙谥号", xian: "身后加谥"}, books, passes)
add(850, "marriage_ann", "二月", "社会", "本纪记万寿公主出降，郑颢授驸马都尉",
    "《旧唐书》在大中四年二月记皇女出降，郑颢本官为右拾遗，改授起居郎与驸马都尉。",
    "《资治通鉴》将婚事写在大中二年十一月。两条相连，可保留本纪明确记载的授官与不同月次。",
    "ann chron princess", {wan: "下嫁见于本纪", hao: "受起居郎及驸马都尉"}, wedding)
add(851, "eleven_registers", "八至十月", "政治", "张议潮遣兄奉十一州户口图籍入朝",
    "《旧唐书》八月记张义潮之兄义泽奉十一州户口，编年十月记图籍；《新唐书》吐蕃传称地图。",
    "唐廷受图籍和沙州置军分月记录。内容有户口和地理两种描述；边地实际治理须按各州后续记录核对。",
    "ann later tibet cave156", {zhang: "遣兄奉图籍"}, shazhou, mural)
add(851, "guiyi", "十一月", "政治", "唐廷在沙州置归义军",
    "本纪与编年均记在沙州设归义军，以张议潮为节度使；编年另载兼十一州观察使。",
    "这是敦煌张氏所领军镇。此前会昌年间嗢没斯部也用归义军称号，二者有不同设立和终止史。",
    "ann later cave156", {zhang: "任归义军节度使", hong: "归义军初期在河西掌佛事"}, shazhou, mural, shrine)

chapters = {
    zhang: [
        ("在敦煌遇到怎样的局面", "安史之乱以后，河西不少州县先后归吐蕃管领，沙州即今天敦煌一带，受大唐中枢直接调度有限。九世纪中叶吐蕃出现内部争斗，《新唐书》把张议潮的举事放在这一背景下。敦煌研究院所列大中二年起事日期，可以与官书记述的过程对读。", "tibet cave156 cave17", "river_conflict shazhou_uprising", [xuan, hong]),
        ("沙州先接城，再整顿地方", "《新唐书》叙称张议潮联络州中人士，守者离城，张议潮接手州事，随后整治甲兵与耕作。张氏在敦煌的地方动员、州内行政与稍后长安授职分别有先后。有关最初的参与者，还能从洪辩和张氏石窟供养人的研究中循迹。", "tibet cave17 cave156", "shazhou_uprising guiyi", [hong, xuan]),
        ("使者从哪里送出消息", "吐蕃传记张议潮派出部下，取道天德城，由防御使李丕上奏。这是沙州与唐廷重新建立联系的传表路线之一。列传还把张议潮初受沙州防御使与后领归义军分开，显示朝廷先确认州事，再扩展正式任命。851年另有遣兄奉十一州户口、图籍入朝的记载。传表报信和献呈图籍在史文中各有职责，不宜同系在起事当日。", "tibet ann later", "shazhou_uprising eleven_registers", [xuan, hong]),
        ("十一州与沙州军名", "《旧唐书》记大中五年受献十一州户口，继于十一月记沙州置归义军；编年记十一州观察使。军名和观察范围能够从册命中查见。前期唐廷亦有嗢没斯部的同名军号，时代、原领者和地方不同；凉州另在后来见于献归。", "ann later tibet", "eleven_registers guiyi", [xuan, hong]),
        ("在莫高窟见到的节度使", "第156窟是张议潮的功德窟，前室存咸通题记。主室南壁出行图有仪仗、乐舞，是画家组织的长幅纪功图像。以旄节、骑队、张议潮榜题逐处看，可以追问军府礼仪、地方供养与大中初的战事怎样由后来人重新讲述。", "cave156 cave94", "shazhou_uprising guiyi", [hong, xuan]),
        ("入京后河西由谁接续", "咸通八年张议潮入朝，后居长安，返乡事在史料中并无同样清晰的交代。敦煌研究院据第94窟题记、张淮深墓志和变文解读张淮深继守，显示窟主谱系有时能补足官书语焉不详处。第156窟题记、册命和第94窟材料各记录了不同片段。", "tibet cave156 cave94", "eleven_registers guiyi", [hong, "t_yizong"]),
    ],
    hong: [
        ("敦煌僧人洪辩的身世", "敦煌研究院据当地资料称洪辩俗姓吴，幼年出家，通晓吐蕃语，也有转译典籍的经历。名字的末字在古文献写作上巩下言，今常代作“辩”。这个异体字与地方背景都可从洞窟资料核实，他早年具体主持何处寺务则不宜从后事倒推。", "cave17", "shazhou_uprising", [zhang, xuan]),
        ("曾协助接收沙州", "敦煌研究院介绍大中二年张议潮起事时，洪辩曾相助。正史吐蕃传多记州城、使者与官号，地方石窟材料则突出高僧的礼遇和公共作用，二者观察位置不同。能确认其与张氏政权有联系，具体参与过程在史料里没有完整日录。纪念他的第17窟位于更大的第16窟旁，僧务与建窟的联系也由这处实际空间保存下来。", "cave17 tibet", "shazhou_uprising guiyi", [zhang, xuan]),
        ("朝廷所授河西都僧统", "洪辩辅佐后受宣宗敕命为释门河西都僧统。这个职名与中原两京功德使、祠部给牒的体制可以各自对照。地方僧团有自己所需的译写、出入和供养安排，现存材料也显示语言环境与京师有所不同。", "cave17 cave156 ann", "guiyi @v292_clergy_register", [xuan, zhang]),
        ("影堂摆放与造像", "第17窟初建为他的影堂，位在第16窟甬道北面，薄壁之间保存禅床与袈裟结跏像。北壁描画两树，枝间在研究院解说中辨有水瓶、布袋。两侧侍者显示窟内供养与纪念安排，借敦煌研究院所附照片，还可看出彩塑同背后壁画的关系：塑像坐在禅床上，两株树与树下人物交代了庄重而私密的纪念环境。", "cave17", "guiyi", [zhang, xuan]),
        ("一个洞室有不同生命阶段", "影堂的建造在晚唐。写经、画幡、契约等后来汇入洞内，封闭原因仍有争议，年代也远晚于洪辩主持河西僧务之时。1900年藏经洞重新发现后文物流散多地，院方介绍还收有十九、二十世纪之交的历史影像。", "cave17", "shazhou_uprising guiyi", [zhang, "t_yizong"]),
        ("由一件写本文书辨认识字者", "研究院洞窟资料列P.3730手迹，可以与影堂内彩塑、树下侍者图一起看。敦煌文书往往能把官名、事务人与书写痕迹放在同一件原料上。关于高僧身份，本篇以洞窟与材料著录为据，后来的职务和影堂建置保留各自年月范围。", "cave17", "eleven_registers guiyi", [zhang, xuan]),
    ],
    zhou: [
        ("从起居记录到制诰", "周墀字德升，汝南人，长庆二年进士。文宗朝曾为起居郎，入集贤院，随后知制诰、供职翰林并改中书舍人。起居记录、史馆修撰与草诏分属事务，具备古文与史才使他能在若干文职间递迁。开成二年至四年从知制诰进入翰林，再拜中书舍人，内职仍旧，官号迁转并不等于退出禁中工作。", "zhou", "court_catalog annals_revert", [xuan, "t_wenzong"]),
        ("从洪州看地方官如何办事", "周墀在武宗朝曾出守华州、鄂州，宣宗初一度领洪州、江西。当地留下他对韦丹治水、修屋旧事的题奏，杜牧碑用以说明前任循吏如何影响村州居民。地方经历又带来幕府人脉，义成任内周墀曾任用韦澳。义成节度使驻滑州，管郑滑等地，与他此前在鄂岳和江西面对的军政、钱谷并非一处。", "zhou chron qi", "wei_dan_stele wei_counsel", [ao, dumu]),
        ("相位由判度支接入", "大中二年周墀由兵部侍郎、判度支入相。本纪和编年对任相月次略有不同，兼有监修国史等职位。韦澳就赏罚劝他收束私人爱憎，强调可否由有关官员议。周墀的变迁串起幕府、财计和中枢。", "zhou chron ann wei_ao", "zhou_chancellor wei_counsel", [ma, ao, xuan]),
        ("为什么推荐元和的韦丹", "周墀举韦丹为值得表彰的江西观察使，并陈说任过江西时所闻所见。杜牧接诏，把洪州修瓦屋、筑堤、置陂塘等写入碑。碑文用于褒扬，与奏议合读能看出朝廷怎样在本朝旧政中寻找循吏榜样。碑文还记江西守臣上呈事状，周墀回忆与州府调查一起进入杜牧笔下。", "qi memorial chron", "wei_dan_stele", [dumu, xuan]),
        ("对任官与开边如何分别奏议", "编年所写的大中三年，周墀对王宰求宣武、韦让求京兆均有论列，又曾就开边进言。前三者分属边帅任官、京畿官选与边事判断。郑颢称他以直言罢相，能看到时人如何解释周墀的去位。", "chron ann zhou", "appointments_discussed zhou_leaves", [hao, xuan]),
        ("出镇东川之后", "周墀离相后任东川节度使，本传记临行追加检校右仆射和食邑，编年还载郑颢的话怎样传到皇帝那里。本纪列三月，编年在四月接叙。职官名、时间和他人评价分别记载，编年另记白敏中召礼官王皞论郭太后葬祔时，周墀在侧称许其直。周墀与礼官交往也可和后来郑颢论周墀直言分读。", "zhou chron ann", "zhou_leaves cui_wei", [hao, xuan]),
    ],
    ao: [
        ("从韦贯之之后走到幕府", "韦澳字子裴，是宪宗朝宰相韦贯之的儿子。登进士及宏辞后，史传说他多年未求差遣。考第、获荐和实际出任有间隔，官传用高元裕托兄相劝的叙事说明初仕。周墀节度郑滑时辟入地方幕府，由此开始可核的实任。史传把韦澳对兄长的答话写入荐举故事，周墀征辟则是另一次正式差遣。", "wei_ao chron", "wei_counsel zhou_chancellor", [zhou, xuan]),
        ("劝宰相节制赏罚裁量", "周墀入相后问他治事的办法。韦澳提出官员的赏罚、任用不宜因个人喜怒变动，让百司各举其职。编年和列传语句略异，所关心的仍是朝廷制度如何限制掌权者的独断。此事见于幕僚与旧主之间的问答。", "wei_ao chron zhou", "wei_counsel zhou_chancellor", [zhou, xuan]),
        ("史馆与翰林的差遣", "韦澳由考功员外郎、史馆修撰任知制诰，又受任翰林学士承旨。官传多写他参与草诏、与萧寘等被宣宗召问政务。遇到中使传来的命令有不安，曾要求等面见皇帝或取得明白的诏意，反映内外传宣的环节。他与萧寘同值时屡被召问，草诏前的核实和参与顾问都留下了具体场景。", "wei_ao later", "annals_revert court_catalog", [xuan, zhou]),
        ("怎样编成《处分语》", "《新唐书》记宣宗希望在差遣刺史、方镇前掌握所任州郡的风俗事务。韦澳据十道方志材料采辑为《处分语》，供皇帝接见官员时参看。它与宰相编五卷《具员御览》不同，前者依州县梳理事项，后者依官阶整理人事。", "wei_ao chron later", "court_catalog appointments_discussed", [xuan, zhou]),
        ("到京兆后怎样追租", "韦澳任京兆尹，按问郑光庄吏积年不纳租税。宣宗问能否减免，传记称韦澳主张同等执行，最后补足应输。此事在韦澳传里与他受宣宗礼遇并见，算是京畿地方官在亲贵事务上用法的个案。", "wei_ao", "ledger public_capital", [xuan, zheng_m]),
        ("在河阳等待召命", "韦澳随后出镇河阳。史传说宣宗曾在出使时以手诏约秋日召见，临朝安排尚未实现，宣宗即去世。懿宗朝韦澳又经历平卢、邠宁与分司，最终致仕。由义成幕职到河阳地方任官，其履历大体可查，若干内廷对话须守住史传记述边界。", "wei_ao later", "zhou_leaves ledger", [xuan, "t_yizong"]),
    ],
    wan: [
        ("她在宣宗诸女的位置", "《新唐书》公主传把万寿公主列在宣宗十一女之首。后妃传另说宣宗晁氏生郓王与万寿公主，故她与后来的懿宗是同母姊妹。列传留下正式称号，而未传下私人名字。排行也不能只根据章节列序认定。传中另列永福、广德等公主，各有封号与婚姻记录。先查同母与父系，才容易分辨相近的封号。", "princess hou", "five_princes marriage_chron", [xuan, "t_yizong"]),
        ("择婿怎样联系士大夫家门", "史书记宣宗择郑颢尚主，郑颢出自有相臣的家族，又以进士任职。编年另写白敏中作荐、郑颢此前曾与卢氏有婚约。这些材料出自宫廷决策与男方仕历，公主自己如何理解这门婚事，传世文字没有直接交代。", "chron later ann princess", "marriage_chron marriage_ann", [hao, bai]),
        ("婚车换装出于什么敕令", "公主出嫁时有司想沿惯例用银饰车，宣宗命改铜饰，并把它作为近亲先行节俭的例子。《新唐书》、编年都留下银铜变更的描述。可据它们看到婚仪中某项物料的变化，其他仪卫、妆奁仍应各以有据文书分析。", "chron princess", "marriage_chron marriage_ann", [xuan, hao]),
        ("朝廷要求她怎样对待夫家", "下嫁诏涉及奉舅姑依士人礼，后来编年又记父亲就夫家、政事向她分别告诫。据编年还有一段她观慈恩寺戏、未省病中的郑颢弟，后来当面受责的叙述。故事是作者用来讲贵戚礼法的例证，无法恢复公主的一日行程。", "chron princess", "marriage_chron", [xuan, hao]),
        ("婚事为何有两个年份", "《资治通鉴》在大中二年十一月记公主适郑颢及铜饰车，《旧唐书》本纪到大中四年二月才载出降、命郑颢为驸马都尉。具体月日和是否为同一道仪节须留两书次序。本篇将车饰和有明文的职名分别互证。", "chron ann princess", "marriage_chron marriage_ann", [xuan, hao]),
        ("公主家事何时可以发牒", "大中五年诏限制公主邑司向府县发牒，除征封外须先由宗正寺斟酌；这是一项针对公主家机构的通行命令。万寿公主的个案可同此诏合读，区分皇族婚事、封邑日常与地方官署的文书往来。宗正寺在皇族事务中承担复核，州县因此有途径判断邑司传来的牒件能否执行。", "ann princess", "marriage_ann", [hao, xuan]),
    ],
    hao: [
        ("郑絪之孙与进士出身", "编年记郑颢为宰相郑絪的孙子，早年中进士，做过校书郎、右拾遗内供奉。士族谱系与考试任官两项都可见于叙述。校书郎、谏官与稍后的起居官职各有差别，可以从他如何在宫廷内外供职读起。编年特记其文雅之名，择婿时看中的家庭门第和已在官场取得的资格可同时见到。", "chron ann zheng", "marriage_chron marriage_ann", [wan, xuan]),
        ("与万寿公主成婚", "白敏中推荐郑颢，编年还记郑颢原有卢氏婚约以及被召返的经过。大中二年十一月载婚事，大中四年二月本纪又列出降与授驸马都尉。两条文书为不同史家所采，未见郑颢本人有关前后婚约的文字。", "chron later ann princess", "marriage_chron marriage_ann", [wan, xuan, bai]),
        ("驸马与起居官", "记出降的本纪明列郑颢改为起居郎、驸马都尉。婚姻称号和记录宫廷政事的官名同时出现。他后来还在翰林、礼部供职，传称以文见用，这些经历与姻亲关系均列于史料，两类记录可以顺次查看。", "ann chron zheng", "marriage_chron marriage_ann", [wan, xuan]),
        ("他如何评价周墀罢相", "周墀出镇东川之际，郑颢向宣宗说周墀以直言得相、也以直言罢相，编年还载皇帝听后追加检校官。此处保存的是时人在君前的评语，周墀此前分别对边事、任帅和京兆尹的选任有不同奏议。", "chron ann zhou", "appointments_discussed zhou_leaves", [zhou, xuan]),
        ("《科目记》从哪些过去的考试取材", "郑颢在贡举任内奏说，前代公卿进士题名多有私家记载，吏部、礼部与史馆各存材料，需要采访和汇编。所进《科目记》十三卷，从武德写到大中。传世奏表可用来读书的编撰过程，无法由奏表恢复全书。其中还有请祠部员外郎采访各家《科目记》的细节，可知材料整理并非一人独自完成。", "zheng ann", "court_catalog @v292_exam_847", [xuan, zhou]),
        ("婚姻与政事在史书中的重合", "编年在白敏中外任时追叙荐婚和双方后来的不和，并用内廷所存书函说明宣宗对有关意见已有所知。作为驸马，郑颢也参与礼部考选与内廷奏对。评其任官和评价同僚，须和婚姻争议各沿不同书写线索。前一事有出降、授官文书，后一事靠诸臣的言语被记入编年，二者能确证的内容并不相同。", "later chron zheng", "marriage_ann zhou_leaves", [wan, bai, xuan]),
    ],
    xuan: [
        ("接收河陇以后怎样安顿", "大中三年先有三州七关来降，再由各镇接收并处理管辖。夏秋间长安接见河陇来人。朝廷在接地后设垦田免赋期，计划拨温池盐利、给营田牛种，戍卒与家属另有轮换、衣粮和递信安排。读财政条文可看到地名之外的居民与官兵。", "ann chron", "pass_offer six_passes yanxi land_relief guards_rotation", [zhou, du]),
        ("河西沙州怎样与长安重新联系", "张议潮在大中二年举事，大中五年奉十一州图籍，十一月唐廷设置归义军。史书给入朝八月、十月的不同月份。敦煌第156窟的出行图完成于咸通年间，第17窟保留洪辩纪念空间，可带出归义军时期的军府及寺院。", "tibet cave156 cave17 ann later", "shazhou_uprising eleven_registers guiyi", [zhang, hong]),
    ],
    guo: [
        ("去世、安葬和入庙的年月", "郭氏在大中二年去世，本纪系六月，编年系五月。同年十一月编年记葬景陵之侧，王皞关于合葬和祔庙的意见此前未采用。至懿宗朝后妃传又记入庙，可以沿皇家葬地、神主祭享和当时礼官的主张三处逐一比对。", "ann chron hou", "guo_death wang_rite guo_burial", [xuan, zheng_m, xian]),
    ],
    dey: [
        ("崖州之前后，诏书为何再提修史", "御史、刑部重问吴湘案之后，李德裕由潮州改贬崖州。关于调贬月次，本纪与编年分别有不同排次。再贬制同时追究会昌改修实录，体现宣武两朝政治评价的改换。《旧唐书》本传又说李德裕南迁途中曾作《穷愁志》。", "ann chron trial dey", "trial_decrees dey_yazhou annals_revert dey_death", [xuan, appeal, li]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v293_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=sources(keys)))
    extend(article, "sources", [ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (xuan, zhang, "沙州归义军首任节度使", "为沙州置归义军并授节度的皇帝", "张议潮此前主持沙州起事，随后奉十一州图籍。", "cave156 tibet ann later"),
    (xuan, hong, "受授河西都僧统的敦煌僧", "在位时给洪辩授职的皇帝", "莫高窟第17窟最初为洪辩影堂。", "cave17"),
    (xuan, zhou, "曾判度支、举韦丹的宰相", "先任周墀为相，后命出东川的皇帝", "兼历史馆与两处地方观察差遣。", "zhou chron ann qi"),
    (xuan, ao, "编地方《处分语》的翰林学士", "命编州郡风土物产的皇帝", "韦澳后任京兆尹、河阳节度使。", "wei_ao later"),
    (xuan, wan, "出嫁时获敕以铜饰车的女儿", "调整公主婚礼并告以家礼的父亲", "后妃传载其母为晁氏。", "hou princess chron ann"),
    (xuan, hao, "尚万寿公主的驸马与史官", "任郑颢起居郎的皇帝", "两书载婚事年月各异。", "chron ann princess"),
    (zhang, hong, "地方资料所记协助张氏的僧人", "洪辩协助的敦煌首领", "可从第17窟影堂与第156窟出行图互相参照。", "cave17 cave156"),
    (zhou, ao, "曾受辟入义成幕府的属官", "延请韦澳入幕后受其建言的宰相", "韦澳在周墀入相后论赏罚以公议。", "zhou wei_ao chron"),
    (zhou, hao, "离相时以直言为之陈说的驸马", "被郑颢论其上任、离任皆缘直言的宰相", "几人的应对在编年有记。", "chron zhou"),
]
period = "大中初年"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append({"from": a, "to": b, "role": role, "inverse": inverse, "period": period,
                                 "note": note, "sources": sources(keys)})
existing_links = {(row["from"], row["to"], row["kind"]) for row in data["familyLinks"]}
for a, b, kind, note, keys in [
    (wan, xuan, "father", "《新唐书》列为宣宗女。", "princess hou ann"),
    (wan, hao, "spouse", "本纪记万寿公主出降郑颢。", "ann chron princess"),
]:
    if (a, b, kind) not in existing_links:
        data["familyLinks"].append({"from": a, "to": b, "kind": kind, "note": note, "sources": sources(keys)})

ctx = tables["reignContexts"][xuan]
extend(ctx, "people", [row[0] for row in profiles])
extend(ctx, "sources", sources("ann chron later tibet cave156 cave17"))
for event_id, objects, keys in [
    ("v43t_hehuang", [passes, settlement, shazhou, mural, shrine], "ann chron later tibet cave156"),
    ("v91t_dazhong_finance", [settlement, accounts], "ann chron"),
    ("v91t_dazhong_recovery", [books, wei_dan, verdict], "ann chron qi"),
    ("v292_wu_report", [verdict], "ann chron"),
    ("v283_weizhou_surrender", [weizhou], "ann chron"),
    ("v289_weizhou_review", [weizhou], "ann chron"),
    ("v290_posts_audit", [accounts], "ann"),
]:
    extend(tables["events"][event_id], "objects", objects)
    extend(tables["events"][event_id], "sources", sources(keys))

overview = tables["events"]["v43t_hehuang"]
overview.update(title="三州七关归唐与沙州归义军建立", sortYear=848,
                body="848年张议潮在沙州起事。849年，唐廷分道接收秦、原、安乐三州和石门等七关，陆续安排垦田、守戍和通行。851年张议潮遣兄奉十一州图籍，唐廷于十一月在沙州置归义军。",
                impact="两条进程分别从陇右州关和沙州开始。敦煌壁画、影堂与朝廷奏诏各见不同侧面，可沿进驻、安置和授职三段找到来由。")
extend(overview, "people", [zhang, hong, zhou])
overview["peopleRoles"] = {xuan: "遣官接收州关并设归义军", zhang: "沙州起事并献图籍",
                           hong: "协助沙州地方行动", zhou: "曾参与开边议论"}
old_dunhuang = tables["objects"]["v60_obj_dunhuang"]
extend(old_dunhuang, "people", [hong, zhang])
extend(old_dunhuang, "sources", sources("cave17 cave156"))

data["version"] = 267
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
