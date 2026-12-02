#!/usr/bin/env python3
"""Trace the 817 Huaixi settlement, regional dues, and Jiangzhou writing."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (248, 249)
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
    return key[1:] if key.startswith("@") else "v275_" + key

refs = dict(earlier="v273_b", cai="v273_cai", pipa="v274_pipa")
for key, title, url, note in [
    ("chron", "《资治通鉴》卷二百四十", "https://zh.wikisource.org/zh-hans/資治通鑑/卷240",
     "记元和十二年淮西流民、各路军情、蔡州交接与赈恤，并及江淮财赋和明州贡物。"),
    ("su", "《旧唐书》卷一百三十三·李愬传", "https://zh.wikisource.org/zh-hans/舊唐書/卷133#子_愬",
     "李晟传附李愬传，记任唐州、蔡州用兵及后来的调任。"),
    ("you", "《旧唐书》卷一百六十一·李祐、董重质传", "https://zh.wikisource.org/zh-hans/舊唐書/卷161",
     "分别记李祐获宥后受任和董重质战后处置，两人均出淮西，官历有别。"),
    ("ma", "《旧唐书》卷一百五十七·马总传", "https://zh.wikisource.org/zh-hans/舊唐書/卷157",
     "记马总由朝官任宣慰副使及接领淮西。"),
    ("kong", "《旧唐书》卷一百五十四·孔戣传", "https://zh.wikisource.org/zh-hans/舊唐書/卷154",
     "记孔戣奏罢明州海产贡物及出领岭南后的施政。"),
    ("cheng", "《旧唐书》卷一百三十五·程异传", "https://zh.wikisource.org/zh-hans/舊唐書/卷135",
     "记程异的盐铁转运经历，以及淮西用兵期间督办江淮财赋。"),
    ("pei", "《旧唐书》卷一百七十·裴度传", "https://zh.wikisource.org/zh-hans/舊唐書/卷170",
     "记裴度赴行营、任彰义节度和蔡州战后处置。"),
    ("han", "《旧唐书》卷一百六十·韩愈传", "https://zh.wikisource.org/zh-hans/舊唐書/卷160#韓愈",
     "记韩愈以行军司马随裴度及受诏撰碑，另记重撰缘由。"),
    ("stele", "韩愈《平淮西碑》", "https://zh.wikisource.org/wiki/平淮西碑",
     "敕撰碑文，叙唐廷决策、诸军参战和战后处置，再以铭辞总述。"),
    ("cottage", "白居易《庐山草堂记》", "https://zh.wikisource.org/wiki/廬山草堂記",
     "记元和十一年秋初见其地、翌年春草堂建成及当年所作记文。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


xian, pei, han, bai, ji = "t_xianzong", "t_peidu", "t_hanyu", "t_baijuyi", "t_wuyuanji"
guang, zhong, wang, hong = "t_liguangyan", "t_wuchongyin", "t_wangchengzong", "t_hanhong"
su, you, ma, kong, cheng = "t_lisu", "t_liyou_cai", "t_mazong", "t_kongkui", "t_chengyi"
grain, petition, pipa, census = "v274_obj_heyin", "v274_obj_petition", "v274_obj_pipa", "v271_obj_census"
relief, levy, tribute, stele, cottage = (eid("obj_" + k) for k in ("relief", "jianghuai", "mingzhou", "stele", "cottage"))

profiles = [
    (su, "李愬", "接掌唐州方面军务，817年率军入蔡州",
     "李晟之子。袁滋去职后接办唐州一线军务，安抚败后士卒，起用归附人员。817年率军入蔡，吴元济随后被擒。",
     "愬读 sù。同一场战事还有李光颜、乌重胤与裴度分头任事。", "su chron pei",
     "李愬如何从接掌败军走到收取蔡州"),
    (you, "李祐", "本为蔡州牙将，获宥后随李愬入蔡州",
     "先在吴元济军中任将。被李愬部擒获后，李愬为他向朝廷求免，获准后任用他。蔡州平定后朝廷授他神武将军。",
     "祐读 yòu，为蔡州军将，和唐太宗之子齐王李祐同名。", "you chron",
     "李祐如何从蔡州将领成为李愬部将"),
    (ma, "马总", "随裴度赴淮西，先入蔡州慰抚并继领当地",
     "以刑部侍郎出任淮西宣慰副使。吴元济被擒后，受裴度命先入蔡州慰抚。裴度还朝前留他主持军务，后获正式节度任命。",
     "慰抚、留任和正式授节度出现在几个先后相接的阶段。", "ma chron pei",
     "马总怎样从宣慰副使接手战后的蔡州"),
    (kong, "孔戣", "奏请停明州海产岁贡，后来出领岭南",
     "曾任国子祭酒、华州刺史。见明州蚶、蛤等贡物递运劳费，上疏请求停贡。817年朝廷择岭南节帅，宪宗提起此事，命孔戣出任。",
     "戣读 kuí。明州约在今浙江宁波一带，岁贡与盐铁税赋各有制度。", "kong chron",
     "孔戣为什么会为明州几样海产上疏"),
    (cheng, "程异", "以盐铁转运官督办江淮财赋，回报供军额",
     "此前已有盐铁、钱谷任事经历。淮西用兵时奉命到江淮督财赋，817年闰月返报所筹军费。其官历显示外地转运怎样支撑前线。",
     "文献所记为筹得的供军钱额，不能直接当作江淮各户承担的数目。", "cheng chron",
     "程异如何把江淮财赋接到淮西军费"),
]
for pid, name, call, summary, note, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent="t_lisheng" if pid == su else None,
        kind="人物", dynasty="tang", era="唐宪宗元和年间", temple="", reign="", sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=[])

topics = [
    (relief, "蔡州战后的给复与衣粮", "当地住户、近边州县、阵亡者家属各得到什么安排", [ma, pei, xian, su],
     "先辨清给谁\n\n817年朝廷下诏，淮西州县百姓给复二年，邻近战事的四州另免来年夏税。前一项给予淮西居民一定期限的赋役减免，后一项以邻近四州的下一期夏税为对象。阅读时可分别留意适用地区、项目和期限。\n\n军属和伤残士卒分别怎样办\n\n诏令又要求收葬作战阵亡者，给其家衣粮五年；因战伤残者的衣粮则不停止。淮西居民、阵亡者家属与仍在册的伤残者，分别有不同的处理。相关条文给出了赈恤的对象，还须细查各地如何拨付。\n\n诏令之外还有什么\n\n战事期间已有逃出淮西的家庭被安置于行县。攻下蔡州以后，部分原任吏员和士卒获准继续任事，马总先入慰抚，稍后接领军镇。把暂置县、旧吏续任和赈恤分开读，能看到恢复生活所需的几项具体工作。",
     "据《资治通鉴》元和十二年二月和十月条。诏定减免、抚恤范围可核，各户领取情形仍须地方材料。", "chron ma pei"),
    (levy, "程异督江淮财赋与供军钱", "江淮筹饷、行营支出与民间转输负担怎样区分", [cheng, xian],
     "何人在何处筹钱\n\n817年，朝廷遣盐铁转运副使程异督财赋于江淮。《通鉴》在闰月记他回来，称所得供军钱一百八十五万缗。钱额属于这次汇报，可以回看815年河阴仓储受损时，朝廷为何重视江淮物资。\n\n筹得的钱要办哪些事\n\n供军要购粮草、供养士卒，也会用到远程转运。编年说河北行营路远，运畜损耗较多，淮西战区附近也有居民耕作受影响的记述。筹款额和送达前线实际领用的物资，属于两个环节。\n\n传记怎样看程异\n\n程异本传将江淮财赋同其个人才能联系起来。可把传记评价和编年的任命、回报并读；原条没有逐州逐户的加征账册，难凭总额判明某一地居民多负担多少。",
     "据《资治通鉴》及《旧唐书》程异传。缗是当时计钱单位。", "chron cheng"),
    (tribute, "明州海产岁贡与递运", "几样地方海产如何变成水陆递夫的差役", [kong, xian],
     "贡单写的是哪几样\n\n编年提到明州每年贡蚶、蛤、淡菜。朝廷看到的是所贡物品，地方还要准备货物，并有人将它分段运往接收地点。孔戣进言，将注意力放在路上的水递、陆递和人力消耗。\n\n为什么按年送会累积负担\n\n水路、陆路需要不同人员接续，潮候、路程和运输方式都可能影响交付。史书写的是递夫劳费，本案没有留下逐段人名与成本账册。可把这事同江淮财赋并读，区分供给宫廷的贡品与供军款项。\n\n停贡与选任发生在何时\n\n孔戣先就贡物上疏。817年岭南节帅缺任，宪宗提到这道进言，任他出领岭南。《通鉴》把前事作为选官缘由，行文未单列停贡的确切年月。",
     "《通鉴》明记明州。《旧唐书》在任命对答中用“南海进蚶菜”的表述。此处的贡地依编年。", "chron kong"),
    (stele, "韩愈《平淮西碑》与段文昌重撰", "平定淮西后，碑文怎样分述君臣与诸军功劳", [han, pei, su, xian],
     "谁奉诏写碑\n\n韩愈曾作为裴度的行军司马赴淮西。战后奉命撰《平淮西碑》，叙宪宗决定继续用兵、裴度督军、李愬入蔡州及诸军相继任事。碑文再用铭辞归纳战功，其中有史事，也有颂赞。\n\n为什么另写一篇\n\n据《旧唐书》韩愈传，原碑较多叙裴度，李愬一方认为未充分反映其首先入蔡的行动，抱怨传至宫中。朝廷命去原文，令段文昌重撰勒石。这是传记所记的碑文争议，不宜把其中一方的评语直接当作功次档案。\n\n怎样把碑文和编年并读\n\n先看不同人在哪些环节受诏、出兵或接管，再回头看碑文把哪些活动放在开头和结尾。韩愈文字仍能从传本读到。阅读流传的文章，与考辨当时立碑、改刻的物证，是不同的工作。",
     "据韩愈《平淮西碑》及《旧唐书》韩愈传。本文导读指向传世文本。", "stele han chron"),
    (cottage, "白居易《庐山草堂记》", "在江州任职时，白居易怎样选择和使用一处草堂", [bai],
     "从初见山中到次年春入住\n\n白居易写元和十一年秋见庐山香炉峰与遗爱寺之间的地方，愿在此建草堂。文章接着记次年春建成，并在当年写记，时序可同前一年江上送别对照。\n\n记文为什么细写窗、水和山路\n\n他从居住者的位置记朝向、开窗、飞泉、花木和由眼耳所感的景物，也列起居、读书所用的陈设。草堂可以读作一处经过选择的生活空间。写什么、不写什么，则由文章体裁和作者趣味决定。\n\n如何理解贬居中的选择\n\n作者由江州向山中往来，既保留官职，也另外经营结交友人、读书和休息的空间。草堂记写舒适与留恋，琵琶行写相逢和迁谪感。两篇各自留下一个场景，可并读，但不必据任一文本推定他在江州的全部生活。",
     "据白居易《庐山草堂记》，以作者所记年代与地点为线索。传世记文与现地遗迹各须单独考察。", "cottage pipa"),
]
for oid, title, subtitle, people, body, note, keys in topics:
    put("objects", oid, title=title, subtitle=subtitle, symbol="doc.text", image=None, people=people,
        dynasties=["tang"], body=body, note=note, sources=evidence(keys))


def event(key, when, category, title, body, impact, roles, keys="chron", objects=()):
    year = "817—818" if when == "十二月" else "817"
    date = "蔡州平定后（817年起）" if when == "战后" else f"元和十二年{when}（{year}）"
    put("events", eid(key), year=date, sortYear=817, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles),
        peopleRoles=roles, sources=evidence(keys), objects=list(objects))
    extend(tables["reignContexts"][xian], "events", [eid(key)])


event("su_tangzhou", "正月", "政治", "李愬接掌唐州军务，照料败后伤病士卒",
      "袁滋被调离后，李愬至唐州接手淮西一线。军中经历败仗，士卒惮战。编年记李愬亲查军中伤病并存恤。",
      "从此前铁城失利和将领轮换接读，可以看到接任首先面对的是军心和人手。",
      {xian:"调李愬接办", su:"到唐州接掌并照料伤病部众"}, "chron su", [relief])
event("cheng_enroute", "正月", "经济", "朝廷遣程异到江淮督办财赋",
      "盐铁转运副使程异奉命到江淮查办供军财赋。河阴多年承担江淮财物中转，朝廷还须对照财源和行营支出。",
      "赴江淮筹办在先，闰月回报所得数额在后。此条是任事经过。",
      {xian:"遣使督财赋", cheng:"以盐铁转运副使赴江淮"}, "chron cheng", [levy, grain])
event("uyghur_cost", "二月", "经济", "中原仍在用兵，朝廷暂缓回鹘请婚",
      "回鹘数次请尚唐公主，有司估算所需费用。当时战事尚未结束，唐廷暂缓答应，遣李诚赴回鹘说明。",
      "有司所列为预计花费，尚未实际拨出。军费与外交开支在此时均须筹措。",
      {xian:"派使说明暂缓"}, "chron", [levy])
event("cai_hunger", "二月", "社会", "淮西连年兵事，缺粮家庭陆续离开",
      "编年说淮西仓廪多供军士，居民缺粮，曾采菱芡、渔猎求食，食源渐竭，许多家庭转入官军一边。",
      "这是编年叙述的战争影响。逃出者按户统计，人数和在原地仍有多少居民缺粮无法由此推算。",
      {xian:"在位时淮西居民转出", ji:"其辖地因多年用兵出现粮缺"}, "chron cai", [relief, petition])
event("mobile_county", "二月", "社会", "朝廷置行县安置离开淮西的民户",
      "淮西有不少居民逃至官军所控地区。朝廷命设临时性的行县，选县令安抚管理，并置兵保护。",
      "行县在蔡州尚未收取时已设。十月给复与抚恤属于战后措施。",
      {xian:"下诏设行县", ji:"原辖区部分百姓迁出"}, "chron", [relief])
event("dingshiliang", "二月", "军事", "丁士良获释后受李愬任用",
      "丁士良原为吴元济军将，遭官军擒获。李愬询问其经历后释之，并安排他在己方军中任事。",
      "丁士良本曾从安州服役，后来转归吴氏。史书在淮西末期依次写到多名军人的阵营转变。",
      {xian:"在位时行营起用归附将领", su:"释而用之", ji:"丁此前任军将"}, "chron su")
event("wencheng", "春", "社会", "吴秀琳以文城栅降，部分家口迁至唐州",
      "文城栅的吴秀琳率众归降。李愬入其城，将有关妇女移往唐州。编年又写有人因家有父母获给粟帛遣归。",
      "将领投降以后还涉及留营者、家属和可以归乡者的安置。其规模据编年所记。",
      {xian:"在位时文城归附", su:"受降并安置随军和家口"}, "chron su", [relief])
event("yancheng_battle", "三月", "军事", "李光颜在郾城一带击败淮西军",
      "各路官军相继进至殷水、郾城附近。三月李光颜报击败淮西军，郾城守军另在稍后归降。",
      "打败野战军与接管县城分属不同记载，可与数月前陵云栅各次报捷对照。",
      {xian:"在位时接收战报", guang:"领军在郾城一带交战", ji:"其部与官军交锋"}, "chron")
event("you_pardoned", "春夏间", "政治", "淮西牙将李祐被擒，李愬奏请赦用",
      "李祐被官军擒获后，有士卒因旧战伤亡而反对赦免他。李愬将他送往京师并上表求免，朝廷准许，送还李愬军中任用。",
      "从生擒到皇帝免罪及回营任事，有几次处理。李祐日后参与入蔡。",
      {xian:"特许免罪并遣还", su:"上表求免并起用", you:"由淮西军转入唐军", ji:"李祐原为其军将"}, "chron su you")
event("yancheng_surrender", "四月", "社会", "郾城归降，守城者顾虑蔡州家属",
      "董昌龄、邓怀金在官军进迫时举郾城归降李光颜。邓预先向官军陈述，城中多人的父母妻子在蔡州，担忧他们受到追究。",
      "传记保存守军谈判时对亲属安危的顾虑。此前李光颜军报与后来官军入据县城须分别读。",
      {xian:"在位时郾城归附", guang:"接纳归降并入据县城", ji:"吴元济原遣人守郾城"}, "chron", [relief])
event("north_stops", "五月", "经济", "唐廷罢河北行营，停向成德继续进兵",
      "六镇各出部队进讨成德，史书写相距较远、难以协同，饷运和牲畜损耗也大。宪宗最终命河北行营撤销，各军还镇。",
      "接续816年两线用兵。此时淮西战事仍在，关于成德的政治处置尚未终结。",
      {xian:"命各军还镇", wang:"仍领成德"}, "chron earlier", [levy, petition])
event("jianghuai_return", "闰五月", "经济", "程异回报江淮所得供军钱",
      "程异自江淮返回，编年所记供军钱为一百八十五万缗。另有列传记他的盐铁、转运经历。",
      "此为当时记载的筹办总额。钱财从江淮征收、转运及行营领用，过程并不相同。",
      {xian:"接收供军钱额回报", cheng:"自江淮返报所得"}, "chron cheng", [levy, grain, census])
event("yuanji_plea", "六月", "政治", "吴元济一度请自行归朝，最终未能出镇",
      "吴元济上表谢罪，希望入朝处置。皇帝遣使允他不死。编年记他受左右和董重质牵制，终于未能离开。",
      "六月的许免有关当时自行归朝之请，十月城破被擒与十一月送京处置则是后续阶段。",
      {xian:"遣使答允不死", ji:"上表但未出镇"}, "chron cai", [relief])
event("flood", "七月", "社会", "朝廷所辖地区发生大水，编年记有水深处",
      "《资治通鉴》在当年七月记大水，称有平地水深二丈处。原条没有列出所有受灾州县。",
      "数字是史书对局部水深的叙述。用来读当年的水情时，仍须与各地另见的灾记录对照。",
      {xian:"在位时有大水"})
event("kong_to_lingnan", "七月", "经济", "孔戣曾奏罢明州海产贡，后获任岭南节度",
      "明州曾逐年贡蚶、蛤、淡菜。孔戣指出水陆递夫承担劳费，上疏请罢。817年岭南缺任，宪宗因记得他的进言而命其出镇。",
      "七月是出任岭南的时点。停贡为编年在此追叙的前事。",
      {xian:"念及奏罢贡物，命其领岭南", kong:"曾请停贡，此时出领岭南"}, "chron kong", [tribute])
event("pei_selected", "七月", "政治", "裴度请赴淮西，马总与韩愈分任行营职",
      "多路围攻未决，裴度请亲去行营，获任宣慰处置使。马总为副，韩愈为彰义行军司马。韩弘仍有都统名号。",
      "裴度的任命、随行职务和此前都统安排各有职分。正式出京在八月。",
      {xian:"任裴度等赴淮西", pei:"自请督战并荐副使与司马", ma:"获任宣慰副使", han:"获任行军司马", hong:"仍领都统名号"}, "chron pei ma han", [stele])
event("pei_arrives", "八月", "军事", "裴度抵郾城，请撤各路临阵监军",
      "裴度至郾城后，奏请撤去在各路临阵监督进退的中使。编年记此后主将能自行处理更多军务。",
      "裴度此前在长安主持朝议，这时到前线；韩弘的都统身份与行营的实际指挥仍须分开。",
      {xian:"在位时收到裴度奏请", pei:"到郾城并奏撤临阵中使"}, "chron pei", [stele, petition])
event("jiadian", "八月", "军事", "李光颜、乌重胤在贾店作战失利",
      "入秋以后，李光颜和乌重胤仍在淮西外围并力，编年记二将在贾店失利。",
      "郾城曾有降事，外围仍有胜负变化。蔡州在十月才由另一方向进入。",
      {xian:"在位时诸军仍围淮西", guang:"在贾店参战", zhong:"在贾店参战", ji:"所领军迎战"})
event("cai_take", "十月", "军事", "李愬入蔡州，吴元济随后被擒",
      "李愬所部于大雪中抵蔡州，李祐等参与入城。吴元济起初仍在城内，唐军继续攻其军府，吴随后请降，被送往京师。",
      "入城与最终接收州府不是同一个时点。申、光州和诸镇的归附也在随后发生。",
      {xian:"在位时官军取蔡州", su:"率军入蔡", you:"奉李愬命参与入城", ji:"守军府失利后被擒"}, "chron su you cai", [stele, relief])
event("subprefectures", "十月", "政治", "申、光二州及诸镇在蔡州易手后归附",
      "蔡州失守、吴元济被送京后，申、光二州及多处军镇接连归附。李愬暂留蔡州等待裴度。",
      "彰义军原辖多州。蔡州易手后的诸州归附说明辖地接收还须分处办理。",
      {xian:"在位时多州归朝", su:"在蔡州等待裴度", ji:"原辖州镇随后归附"}, "chron su", [relief, stele])
event("retained_staff", "十月", "社会", "蔡州旧吏、军府杂役获准暂时续任",
      "《通鉴》记吴元济被擒后，李愬安排原军府官吏及部分帐下、厨厩人员继续当值。裴度到后又用蔡州士卒充任近卫。",
      "接管军府包括文书、仓储与日常当值。原有人员续任是战后安置之一，不能概括后续全部处分。",
      {xian:"在位时蔡州接收旧役", su:"令原有属员继续任事", pei:"入蔡后使用本地军士"}, "chron su pei", [relief])
event("ma_first", "十月", "政治", "裴度派马总先入蔡州慰抚",
      "吴元济被擒后，裴度先遣马总入蔡州安抚，再以彰义节度使身份入城。李愬此时仍在蔡州。",
      "马总先是主持慰抚的副使。其后留领军务，再奉正式节度任命。",
      {xian:"在位时蔡州改行朝命", pei:"命马总先入", ma:"先入蔡州慰抚", su:"已在蔡州接收军务"}, "chron ma pei", [relief])
event("civil_life", "十月", "社会", "裴度更改蔡州夜间灯火与往来禁限",
      "史书记吴氏掌蔡时严限夜间灯火和聚谈往来。裴度入州后解除旧限，仍禁止盗窃、暴力等事。",
      "居民何时可出门、能否相互往来，是战后管理可以具体看见的变化。史家对新旧的评价与当地生活细节可一并查读。",
      {xian:"在位时蔡州变更管束", pei:"入蔡后放宽旧日禁限", ma:"参与蔡州慰抚"}, "chron pei ma", [relief])
event("civil_relief", "十月", "经济", "淮西百姓给复二年，邻近四州另免次年夏税",
      "朝廷给淮西州县居民两年给复，另免邻近战事四州来年夏税。同诏要求条列平蔡及来降将士功状。",
      "给复与免夏税的对象和期限分别记载。驻军接管、地方恢复与核定战功同时办理。",
      {xian:"下诏规定两项减免", pei:"与韩弘受命条列军功", hong:"参与条列军功", ma:"其后接管淮西"}, "chron pei ma", [relief])
event("soldier_pensions", "十月", "社会", "朝廷令收葬阵亡者，给其家衣粮五年",
      "平蔡后诏令官军战亡者予以收葬，给其家衣粮五年；因战而伤残者，已有的衣粮不停止。",
      "诏令分别处理阵亡者家庭和受伤仍在的军士。这里的五年是一项衣粮给付期限。",
      {xian:"颁布收葬与衣粮诏令", pei:"在淮西督军后受命核功"}, "chron pei", [relief])
event("yuanji_trial", "十一月", "政治", "吴元济被送至京师并处死",
      "吴元济从蔡州被押送到长安。编年记宪宗在兴安门受俘，随后依令处死。",
      "须分开六月请自归、十月被擒与十一月处置。对原属人员还另有留任、论功、减刑等决定。",
      {xian:"受俘并处置", ji:"被押至京师后处死", su:"其部在蔡州擒获吴元济"}, "chron cai su", [stele, relief])
event("you_office", "十一月", "政治", "李祐以平蔡军功授神武将军",
      "李祐在蔡州用兵后，朝廷授其神武将军、知军事。此前他已由李愬上奏获宥并归唐军。",
      "获宥与授功官相隔数月，后者与其参与入蔡有关。",
      {xian:"授李祐神武将军", you:"获军功任命", su:"曾奏免李祐并委任"}, "chron you su", [stele])
event("pei_sentences", "十一月", "政治", "裴度重到蔡州，对吴元济旧将量罪施刑",
      "裴度原已离蔡州，遇到奉诏处置旧将的梁守谦，随后一同回蔡州。裴度按情节分别处置，并上疏说明。",
      "攻下城后部分人员曾暂时照旧任事，之后另有审量责任。不同人员的经历不可一概而论。",
      {xian:"遣人至蔡州处置旧将", pei:"重返蔡州并上疏", ma:"此时留在蔡州主持镇务"}, "chron pei ma", [relief])
event("ma_appointed", "十二月", "政治", "裴度还朝任事，马总正式领淮西",
      "朝廷加裴度爵并令还朝知政事，又任马总为淮西节度使。此前马总曾作为副使先入慰抚，随后留镇。",
      "马总的赴任包括入蔡、留镇与正式授节三个阶段。作为参照，战时已有设行县的地方安置安排。",
      {xian:"授马总节度，召裴度回朝", pei:"归朝知政事", ma:"由留镇转授节度"}, "chron ma pei", [relief])
event("dong_exiled", "十二月", "政治", "淮西降将董重质获免死，贬春州",
      "董重质原为淮西军将。唐廷原拟重处，李愬奏先前已许其不死。朝廷终贬董为春州司户。",
      "不杀的承诺与之后的贬职可以同时发生。此案与吴元济本人刑罚和蔡州原吏续任各有差别。",
      {xian:"决定贬董重质", su:"奏说先许其不死", ji:"董此前为其军将"}, "chron you su", [relief])
event("stele_commission", "战后", "文化", "韩愈奉命撰《平淮西碑》，后有重撰",
      "蔡州平定后，朝廷令曾随裴度赴行营的韩愈撰碑。按本传记，碑文功次受到异议，朝廷后来命段文昌重撰。",
      "碑文出自战后官方纪功，并有不同撰本。817年是平蔡与韩愈受命的起点，重撰另在其后。",
      {xian:"命撰纪功文", han:"奉诏撰碑", pei:"碑文所叙督军者", su:"碑文所叙入蔡者"}, "stele han chron", [stele])
event("bai_cottage", "春", "文化", "白居易庐山草堂建成",
      "白居易在江州任司马时，于香炉峰和遗爱寺之间择地经营草堂。依自作《草堂记》，前一年秋初见其地，次年春草堂成。",
      "记文写建筑朝向、山水与居住体验。它为白居易的江州生活留下另一份自述，可同《琵琶行》读。",
      {xian:"在位时江州司马白居易营草堂", bai:"自择草堂处并作记"}, "cottage pipa", [cottage, pipa])

chapters = {
    su: [
        ("父辈履历和本人到唐州的经过", "李愬是李晟之子，早年以家世入仕，父亲的经历常出现在同卷传记。到元和十二年，朝廷在高霞寓、袁滋之后重新指派唐州军务，李愬受命赴镇。军中此前连受挫折，他开始先询问士卒伤病和供用。读这段应区分李晟时代的京城战事与李愬接手的淮西一线。", "su chron", "@v274_tiecheng @v274_yuanzi su_tangzhou", ["t_lisheng", xian, ji]),
        ("为什么开始先照料士卒", "李愬所接军队此前遭败，编年说士卒惮于再战。到镇后他亲自巡看伤病者，先给存恤。这个场景能补足后来只讲雪夜入蔡时看不见的一段经历。要了解前线力量如何延续，还可以结合程异督军费和后来战亡、伤残者衣粮的诏令。", "su chron cheng", "su_tangzhou cheng_enroute soldier_pensions", [xian, cheng]),
        ("如何起用从对方归来的人", "李愬先后接收丁士良、吴秀琳等人，也奉诏起用李祐。李祐曾在原军中对官军造成伤亡，原有士卒忧他再变或要求惩处。李愬将他送往朝廷并密表请宥，由皇帝下诏遣回。这一步既涉及李愬的判断，也经过朝廷和军中的争论。", "su you chron", "dingshiliang wencheng you_pardoned", [you, ji, xian]),
        ("十月入蔡后为何还未结束", "大雪中官军进入蔡州，李祐等人参与。吴元济仍在军府处拒守，后来才降。编年把入城、擒吴元济和申光等州归附逐步记下。若只用一个破城日期概括，便会漏掉城内军务与多个辖地的接收。后续还有把主犯送京与暂令部分旧吏续任。", "su chron cai", "cai_take subprefectures retained_staff", [you, ji, pei]),
        ("把蔡州交给谁接着管理", "李愬入蔡后暂用旧人任事，等待裴度到州。裴度先派马总慰抚，才以彰义节度身份入城。马总之后留镇接管。李愬也曾为董重质说明此前的免死承诺。由破城到移交，再到分别量罪，几项任务有不同经办人，也各有时间。", "su chron ma pei", "ma_first retained_staff dong_exiled", [ma, pei, xian]),
        ("为什么碑文还要重新撰写", "朝廷让曾随裴度赴军的韩愈撰文记功。传记称李愬一方对碑中怎样分述裴度统筹和李愬入蔡有异议，其后段文昌另作。李愬的行动能从传记和编年互证；碑文如何为君臣叙功，则需要读原文及改撰的经过。", "su han stele chron", "cai_take stele_commission", [han, pei, xian]),
    ],
    you: [
        ("先在蔡州军中担任什么", "李祐原为蔡州牙将，在吴元济一方任行营军职。朝廷从数路围攻淮西时，史书说他多次与官军交锋，熟悉军镇周边。唐代也有齐王李祐，与这位元和年间任军职的人同名。阅读时可用所处年代、归属军镇和后来获授的官职辨认。", "you chron cai", "you_pardoned cai_take", [ji, su, xian]),
        ("被俘后为何没有即刻留营", "李祐被李愬部所擒，营中不少人因过去交战伤亡反对赦免他。李愬看重他的能力，却也不能单凭一面说法使部众接受。李祐于是被送京，由李愬向朝廷奏请。将领个人判断、军中旧怨和中央的赦免，是这个转变的三个条件。", "you su chron", "you_pardoned", [ji, su, xian]),
        ("朝廷的免罪改变了什么", "宪宗准许宽宥并将李祐还给李愬。李愬另命他在部下领兵。此时李祐虽已获赦，原来军中的互疑仍可能延续。编年记录的争论让人看到，改换阵营和正式取得可以履行的军职需要分别办理，也让后来的功官有了可查的前期背景。", "you chron su", "you_pardoned you_office", [su, xian]),
        ("参与入蔡和攻下军府是两个环节", "十月李祐随李愬所部进入蔡州。吴元济仍在军府拒守，随后才被擒。李祐是首先入城的军将之一，李愬负其部整体军务，蔡州接收另有裴度与马总。人物彼此相关，所负责的事却不尽相同，宜把几条记录放在一处按先后查。", "chron you su", "cai_take retained_staff ma_first", [su, ji, ma]),
        ("神武将军的任命意味着什么", "蔡州平定后，李祐获授神武将军、知军事。较早的赦免处理他从对方军中转入的问题，这次授官则认定平蔡过程中的任事。后来的履历还可见别镇任职。攻击进展、战后叙功、将领的日常职务各有记载，不需要合在一个头衔之下理解。", "you chron", "you_pardoned you_office", [su, xian]),
        ("同出淮西者为何处置各异", "董重质同样出自淮西，但史书所记是战末离洄曲归唐。后来朝廷要处置他时，李愬提出先许不死，其结果为贬春州。李祐在围攻期间就已获朝廷特宥，入蔡又获军功。将两人的时间与诏令分开，可以看出归降只是各类任用和处置的起点。", "you chron su", "you_office pei_sentences dong_exiled", [su, ji, xian]),
    ],
    ma: [
        ("从州县官到刑部侍郎", "马总早年在滑台幕府和州县任事，曾因姚南仲与监军不合而遭贬。元和年间先后出任虔州及岭南、桂管官职，后入朝为刑部侍郎。817年裴度请他作宣慰副使。地方经历和出军前的官职，可以从本传追溯到明确的任命。", "ma chron", "pei_selected ma_first", [pei, xian]),
        ("宣慰副使在行营负责什么", "元和十二年七月，裴度请去淮西督军，举荐马总为副使、韩愈为行军司马。三人同在行营，任命各有职责。此时唐廷尚未接收蔡州，马总的任务也未等同节度使。读其后履历，才能看到临时军务怎样转为对地方的长期管领。", "ma chron pei", "pei_selected pei_arrives", [pei, han, xian]),
        ("为什么要先派人进蔡安抚", "李愬入蔡后暂留等候，裴度命马总先去慰抚，再以彰义节度身份到州。上一批官吏和军府人员有人继续任事，当地居民也在等待新规。马总的到来接在军事行动之后，他要面对的是军府、州县如何继续办理事务。", "ma chron pei", "retained_staff ma_first civil_life", [su, pei, xian]),
        ("留镇和正式授节相隔多久", "裴度离开蔡州时先留马总主持军镇。十二月朝廷召裴度还朝，另授马总淮西节度使。马总从奉遣入蔡、暂领军务直到接到正式任命，各有一条记录。把三个环节串接起来，便能知道战后新的负责官署在何时确定。", "ma chron pei", "ma_first pei_sentences ma_appointed", [pei, xian]),
        ("对旧吏、旧将如何分别处理", "史书先记李愬允许原军府人员续任，裴度以蔡卒充近卫。稍后朝廷另派梁守谦处置旧将，裴度回蔡按情节论刑，董重质的贬职也有单独经过。马总留州期间，既要让地方机构运作，又处在原人员经朝廷处分的阶段。", "ma chron pei", "retained_staff pei_sentences dong_exiled", [su, pei, xian]),
        ("战后日常可以从哪几条诏书读起", "朝廷宣布淮西百姓给复二年，邻近四州另免来年夏税；还令给阵亡者家庭衣粮、持续供给伤残士卒。马总任镇是在这些措施之后，可从此观察接管如何延到地方日常。诏文能明确受惠项目，实际发给过程和州县落实细节仍有待别的账册补足。", "ma chron", "civil_relief soldier_pensions ma_appointed", [pei, xian]),
    ],
    kong: [
        ("从地方幕府走到朝中言职", "孔戣登进士第，先在郑滑节度幕府任事，后入朝作御史，元和初领谏议职。本传说他曾处理官员上疏，也对未经法司机构核查的案件进言。其经历有地方文书，也有朝会奏对。后来的奏请能留意到运输者的劳费，与他先后办理的政务可以一并理解。", "kong chron", "kong_to_lingnan", [xian, pei]),
        ("贡品为何牵动不在贡单上的人", "《资治通鉴》记明州岁贡蚶、蛤、淡菜，孔戣注意到水陆递夫所付出的劳力和费用。府中看到的是一项贡物，水陆沿线参与筹办、递送的人虽然不在贡单上，却要承担按年送达的差遣。其进言把这部分纳入朝廷讨论。", "chron kong", "kong_to_lingnan cheng_enroute", [xian, cheng]),
        ("停贡为什么不写在七月同一天", "编年在817年七月岭南择帅时先追叙贡物，交代宪宗提起曾有官员劝停。因而七月可核的是岭南任命，奏罢发生更早。《旧唐书》对话写作南海进蚶菜，编年则明确写明州。两处能互证因贡物进言而受注意，地点表述可保留差异。", "chron kong", "kong_to_lingnan", [xian, pei]),
        ("从国子祭酒到广州履职", "岭南节度使崔咏去世后，朝廷一时未定人选，宪宗问起曾上疏谈海产进贡的人。裴度找出所奏，随即任孔戣为广州刺史、岭南节度使。一次文书内容被回想起来，成为选任的凭据；此前的国子祭酒和新领地方军政的位置各异。", "kong chron", "kong_to_lingnan pei_selected", [xian, pei]),
        ("任岭南以后怎样看额外取索", "本传说孔戣到岭南后请限制正式俸给之外的取索，也拒绝替京城权势家购买当地人为奴婢，并禁止交易女口。这些政令属岭南任上，可同早前的贡物奏疏分开阅读。与节帅的例规相比，书中所言关乎具体的一些人如何免受役使与交易。", "kong chron", "kong_to_lingnan", [xian, cheng]),
        ("把进贡和筹军费放在一起看", "皇帝任孔戣领岭南时，程异正因督江淮财赋返报朝廷，供军款另有出处和用途。两件事都涉及地方付出，明州海产是按年递送的贡物，江淮筹得的是用于行营的钱额。由这两条记录可以分辨宫廷收受、州县递运和官军购粮的负担。", "kong chron cheng", "kong_to_lingnan jianghuai_return", [cheng, xian]),
    ],
    cheng: [
        ("怎样从县职进入盐铁转运", "程异早年明经及第，做过海陵主簿和郑县尉。后在御史、盐铁转运任事，参与扬子院事务。县职是地方文书与行政的起点，转运则涉及更大的区域和物资交拨。看其后军费经历之前，可先知道他为何此前已经熟悉江淮财赋。", "cheng chron", "@v270_fiscal_transfer cheng_enroute", ["t_wangshuwen", xian]),
        ("永贞贬官后为何复用于财计", "程异曾在王叔文用事时被引用，后随政治变化遭贬。元和初盐铁使李巽举荐他晓达钱谷，再任扬子院留后等职。本传把政治牵连和专业荐举同时记下。赴江淮督供军之前，他已有任盐铁官和办理地方两税的经历。", "cheng chron", "@v270_two_wangs cheng_enroute", ["t_wangshuwen", "t_lixun", xian]),
        ("淮西尚未平，朝廷为什么派人赴江淮", "815年河阴转运院曾损失江淮财物，之后淮西仍用兵。817年朝廷命程异到江淮督办财赋。行营需要的军粮、赏给和运输都要筹措，远处税物可能先过转运节点才能投入前线。程异的工作在筹办环节，尚须同运输和各军实际支出区别。", "cheng chron", "cheng_enroute @v274_heyin", [xian, ji]),
        ("闰月的数字说明什么", "编年在闰月记程异回来，所获供军钱为一百八十五万缗。缗是计钱单位，原条给总额，没有逐州来源，也没写明每军最后领到多少。可从早年《国计簿》统计与此次筹饷读出文书各有用途：一份汇录供军负担，一条记当次督办所得。", "cheng chron", "jianghuai_return @v271_census_807", [xian, "t_lijifu"]),
        ("北面撤军怎样改变供给问题", "816年朝廷对淮西和成德同时用兵。817年河北行营因为远道转输等问题撤去，江淮督财赋仍为淮西供用。从仓储和财计角度看，撤去的北面行营、继续的南面军费与战后衣粮都必须分别拨付，应逐项查对账目和诏令。", "cheng chron earlier", "north_stops jianghuai_return civil_relief", [xian, wang, pei]),
        ("本传的好评可以用到哪里", "《旧唐书》说程异调赋时顾及地方，并记其后来正式掌盐铁。这是传记对官员的评价。若要知道一州一县究竟多交多少或是否免征，还得寻找更细的资料。与孔戣争取减贡的事相比，同一年里朝廷一面筹措供军，也会听见对额外递运劳费的陈述。", "cheng chron kong", "jianghuai_return kong_to_lingnan", [kong, xian]),
    ],
    xian: [
        ("停成德一路后，淮西怎样收尾", "817年朝廷先撤河北行营，令诸军还镇。吴元济后来一度请归，未能出蔡。裴度赴行营后，李愬最终率军入城，各州镇随后归附。诏书又分别处置接收旧吏、减税与军属给付。与去年同时两线出兵并读，可见收尾也包括决定哪一处先止。", "chron cai pei", "north_stops yuanji_plea cai_take civil_relief", [ji, pei, su, ma]),
    ],
    ji: [
        ("从六月请归到十月被擒", "淮西各处逐渐有人降唐，吴元济六月上表请自行归朝，宪宗答应不杀。编年记他受左右与董重质牵制，始终未能离蔡。十月军府受攻后，他被擒并押送京师，十一月处死。事件按先后保留了条件不同的许诺和最终处置。", "chron cai su", "yuanji_plea cai_take yuanji_trial", [xian, su, you]),
        ("军府终结以后，各州县怎样接办", "吴元济被擒后，申、光与诸镇相继归附。军府部分旧人暂仍执事，唐廷从朝中另定减税和军属照顾。朝廷稍后还对部分旧将重新量罪。不同人员继续任事与被贬的结果并存，可以从原来的军镇怎样变为新管理来读。", "chron cai ma", "subprefectures retained_staff civil_relief dong_exiled", [su, pei, ma]),
    ],
    pei: [
        ("入蔡以后转入地方交接", "裴度赴郾城时主要协调各路，李愬入蔡后，他先派马总慰抚，再依节度职入州。编年记调整出入的旧限、用当地军士近卫，另有关于旧将量罪的争执与奏报。裴度还朝以前让马总留镇，把临时行营的任务交回到常设军镇。", "chron pei ma", "pei_arrives ma_first civil_life pei_sentences ma_appointed", [su, ma, xian]),
    ],
    han: [
        ("从议军费到亲随行营和奉诏撰碑", "韩愈早先奏议淮西行营供给，817年以彰义行军司马随裴度赴淮西。战后奉命撰碑，通过散叙与铭辞写君臣、统帅和诸军怎样任事。传记随后记碑文被要求重写。用奏议、官历和碑文对照，能看到他在朝、在军与在文书中的位置。", "chron han stele", "@v274_campaign_petition pei_selected stele_commission", [pei, su, xian]),
    ],
    bai: [
        ("江上送别与庐山起居", "《琵琶行》序写元和十一年秋江州送客，同一时期白居易也初见庐山草堂所在。次年春新堂建成，他在记文中清楚记录入居和会友的日子。两篇文本分别把水上转徙与山间停留写给后来读者，可以看到同一位作者在江州的两种生活场景。", "cottage pipa", "@v274_pipa bai_cottage", [xian, han]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v275_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

period = "元和十二年"
relations = [
    (xian, su, "奉诏接唐州并率军入蔡的将领", "调他到唐州接办军务的皇帝", "十月入蔡州，吴元济随后被擒。", "chron su"),
    (xian, you, "由蔡州军转入李愬军、获宥任用的将领", "接纳李愬奏请并赦还李祐的皇帝", "平蔡后授神武将军。", "chron you"),
    (xian, ma, "随裴度赴军、战后正式领淮西的朝官", "任命他在蔡州接领淮西的皇帝", "先入慰抚，后留镇并授节。", "chron ma"),
    (xian, kong, "因论地方贡物劳费而获任岭南的官员", "回想其进言、命领岭南的皇帝", "元和十二年出镇。", "chron kong"),
    (xian, cheng, "赴江淮督办供军财赋的转运官", "命他前往江淮、接收供军回报的皇帝", "闰月程异自江淮还。", "chron cheng"),
    ("t_lisheng", su, "后来领唐州并入蔡州的儿子", "唐德宗时领军收复长安的父亲", "《旧唐书》在李晟传中附记李愬。", "su"),
    (su, you, "奏请获宥后领兵从征的将领", "上表请宥并重新任用自己的将领", "李祐此前为蔡州牙将。", "su you chron"),
    (pei, ma, "任宣慰副使并先遣入蔡的同僚", "荐任副使、到蔡后留他主持军镇的宰相", "十二月朝廷改马总正式领淮西。", "pei chron ma"),
    (pei, han, "奏任行军司马的文臣", "请他随赴行营的宰相", "韩愈参与淮西行营并奉命撰碑。", "pei chron han"),
    ("t_lixun", cheng, "建议重新起用的钱谷官", "荐他再入盐铁任事的使臣", "元和初复为扬子留后。", "cheng"),
]
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

ctx = tables["reignContexts"][xian]
extend(ctx, "people", [row[0] for row in profiles])
extend(ctx, "sources", list(refs.values()))
data["version"] = 249
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
