#!/usr/bin/env python3
"""Trace Wei-Bo succession, fiscal administration and the Huaixi crisis."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (246, 247)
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
    return key[1:] if key.startswith("@") else "v273_" + key

refs = dict(a="v272_t238", jiang="v272_jiang", jifu="v271_jifu", lu="v272_lu")
for key, title, url, note in [
    ("b", "《资治通鉴》卷二百三十九", "https://zh.wikisource.org/zh-hans/資治通鑑/卷239",
     "卷首承接魏博换帅，兼载犒军、归附后的任官、河防争议与淮西交接。"),
    ("wei", "《旧唐书》卷一百四十一·魏博田氏", "https://zh.wikisource.org/wiki/舊唐書/卷141",
     "按家系叙述田季安、田怀谏与田弘正，记魏博兵变和上报六州版籍。"),
    ("cai", "《旧唐书》卷一百四十五·淮西诸将", "https://zh.wikisource.org/wiki/舊唐書/卷145",
     "记吴少诚、吴少阳、吴元济的交接，可与编年所载出任与吊祭互校。"),
    ("geo", "李吉甫《元和郡县图志》及序", "https://zh.wikisource.org/wiki/元和志",
     "卷首收原序及后世提要，可分辨呈进年代、所列军镇、原卷数与今本存佚。"),
    ("law", "韩愈《复讎状》", "https://zh.wikisource.org/wiki/復讎狀",
     "就富平梁悦案讨论礼、律和个案报审，保存韩愈当时的集议意见。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


xian, jiang, jifu, lu = "t_xianzong", "t_lijiang", "t_lijifu", "t_lutan"
pei, han, old = "t_peidu", "t_hanyu", "t_wushaocheng"
xing, jian, yang, ji = "t_tianhongzheng", "t_tianjian_weibo", "t_wushaoyang", "t_wuyuanji"
census, tax, grant, frontier = "v271_obj_census", "v272_obj_tax_valuation", "v272_obj_stop_campaign", "v267_obj_frontier_grain"
weibo, survey, geography, law = (eid("obj_" + key) for key in ("wei_arrangement", "payroll", "geography", "liang_case"))

profiles = [
    (xing, "田弘正", "魏博军中所推的主帅，归附后上报六州版籍",
     "原名田兴。田季安去世后，军士推他主持魏博。他要求军士保全田怀谏，遵守朝廷法令，随后承唐廷任命、报版籍并请补官。",
     "813年朝廷赐名弘正。早于赐名的史事常称田兴。", "wei a b",
     "田弘正如何把魏博六州交回朝廷管辖"),
    (jian, "田季安", "承父田绪领魏博，去世后幼子一度继掌",
     "796年田绪死后掌魏博。元和年间在位日久，田怀谏年幼，父死后的府内用人引发军士不满，军权随即转到田兴手中。",
     "田季安与田兴同出魏博田氏，分属不同支系。", "wei a b",
     "田季安身后的魏博交接为何失控"),
    (yang, "吴少阳", "吴少诚病后掌淮西，先后获留后与节度使职",
     "早年为淮西将，吴少诚病重时控制镇务。809年朝廷先授留后，811年才正式授节度使。814年他去世，淮西再起接任争议。",
     "《旧唐书》说吴少诚以堂弟名义引吴少阳入淮西任职。", "a b cai",
     "吴少阳怎样掌淮西，朝廷为何后来改变态度"),
    (ji, "吴元济", "吴少阳之子，未获任命即自掌淮西",
     "814年吴少阳去世，吴元济控制淮西军政，起初隐匿死讯。朝廷派人吊祭，使者未能入镇，舞阳、叶县等地随后受到波及。",
     "本篇追溯814年的交接和开战缘由，战事另从元和十年读起。", "a b cai",
     "父亲死后，吴元济如何走到与朝廷开战"),
]
for pid, name, call, summary, note, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=yang if pid == ji else None,
        kind="人物", dynasty="tang", era="唐宪宗元和年间", temple="", reign="", sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=[])

topics = [
    (weibo, "魏博六州的版籍、官员与犒赏", "田兴接掌魏博后，军士、户民和地方官各遇到什么变化", [xing, pei, jiang, jian, xian],
     "先从谁来领军说起\n\n田季安死后，军中先奉年幼的田怀谏，旋推田兴主事。田兴要求保全怀谏，遵守朝令，上报版籍并请求任官。朝廷随后正式任命田兴。版籍是了解辖地和户口等情况的行政依据。掌握一支军队和向朝廷提供可以核查的地方簿籍，须各办一道手续。\n\n两笔给付给了谁\n\n李绛建议动用内库，朝廷遣裴度宣慰。编年记赏军士一百五十万缗，六州百姓给复一年。前者犒军，后者使本地居民在期限内得到赋役减免。把钱送到士卒手中与减轻居民负担，是同一次交涉里的不同安排。\n\n归附后怎样任官\n\n田兴请求从朝廷任节度副使，并报州县缺官，请有司拟补、行法令、输赋税。军镇仍由田兴节度，唐廷取得了参与州县人事和赋役的一条渠道。与成德的交涉对读，可见授一个节度使头衔和如何管州县是两层事情。",
     "据《资治通鉴》卷二百三十八、二百三十九及《旧唐书》田氏传。给复的具体项目与普遍落实情况未见同样详尽的逐州账籍。", "a b wei"),
    (survey, "元和六年的州县与官俸核议", "一个职位仍列在簿上，经费怎样复核", [jifu, jiang, xian],
     "请清点三件事\n\n811年，李吉甫请有司核查官员数、州县设置及入仕途径。他注意到有些行政单位规模小，职位和支出却仍具备，因而提出能省官则省官，适合并的州县再并。奏中拿不同朝代和唐前期作比较，服务于当时裁减支出的议题。\n\n官俸以外还给什么\n\n州县和使府除了正式俸钱，还有因职务和差遣给付的费用。奏议要逐项核查，一种情形是职事已经不办，账上仍有名目或给付。只看官品和正式俸额，可能看不见这些款项。\n\n奏请与回报各记了什么\n\n六月命段平仲、韦贯之、许孟容、李绛详定。九月吏部回报减并内外官及诸司流外人员的数字。原文能用来核查中央命令和吏部回报；要知道具体哪一县撤并，还要逐条寻找地方建置记录。",
     "据《资治通鉴》元和六年六月、九月条。奏中对天下户口、职业和兵数的估计须按陈策语境理解。", "a jifu jiang"),
    (geography, "李吉甫《元和郡县图志》", "从一州到治所的路程，能回答哪些政务问题", [jifu],
     "从京畿读到陇右\n\n李吉甫把州县置于军镇和道的框架下，原序列四十七镇、四十卷。条目可检州县的沿革、方位、距离及山川，并随州写贡赋物产或城防设施。与户口和军费统计并读，可以看出官员怎样用不同文书认识地方。\n\n地图和文字怎样搭配\n\n原序说每镇图在文字之前，读者可以先看方位，再查各处沿革。以州城至京师、邻州的道路里程作例，这类数字有助于理解唐人怎样安排通报和交通，具体路线仍须与其他地理记录相证。\n\n今天读到的是哪一个版本\n\n宋人洪迈的跋文系初次呈进于元和八年。通行传本有卷佚，原配地图也已不存，个别条目记到次年。书成、进呈和后来增写可以分别理解。读者仍可从存卷查某州的旧名和交通，但不能从缺载倒推当地当时没有相应设施。",
     "据李吉甫原序与四库本提要所引宋人跋文。后世称《元和郡县志》亦与原图散佚有关。", "geo jifu"),
    (law, "韩愈《复讎状》与梁悦案", "富平一件命案，为什么送尚书省集议", [han, xian],
     "案件从县里报到朝廷\n\n811年，富平人梁悦为父报仇，杀人后到县请罪。朝廷令官员讨论。议题在于，当礼经要求重视亲属遇害，法令又须惩治杀人时，承办机关如何处置这种案件。\n\n韩愈提出怎样的办法\n\n韩愈区分不同情形，例如父亲遭私人杀害与为官府处死，各有应核的事实。他担心普遍许可会让人借复仇名义私下杀人，建议把经过报尚书省，由官员集议请朝廷裁处。文中以《春秋》《礼记》《周官》解释如何讨论个案。\n\n这一案后来怎么判\n\n编年记朝廷减免梁悦死罪，杖一百并流循州。这道处置写的是梁悦本人。韩愈建议的报审程序、朝廷对该案的裁决、后世同类案件的量刑，都可各自查证。",
     "《通鉴》作秦杲，一些传本作秦果。正文保留可由各本共同确认的案情。", "a law"),
]
for oid, title, subtitle, people, body, note, keys in topics:
    put("objects", oid, title=title, subtitle=subtitle, symbol="doc.text", image=None, people=people,
        dynasties=["tang"], body=body, note=note, sources=evidence(keys))


def event(key, year, when, category, title, body, impact, roles, keys, objects=()):
    count = {811: "六", 812: "七", 813: "八", 814: "九"}[year]
    date = "811—812" if key == "december_jiang" else str(year)
    put("events", eid(key), year=f"元和{count}年{when}（{date}）",
        sortYear=year, kind="历史事件", category=category, title=title, body=body, impact=impact,
        people=list(roles), peopleRoles=roles, sources=evidence(keys), objects=list(objects))
    extend(tables["reignContexts"][xian], "events", [eid(key)])


event("wuyang_appointed", 811, "正月", "政治", "朝廷正式授吴少阳淮西节度使",
      "吴少诚死后，吴少阳已实际管领军务，唐廷先给留后身份。811年正月，朝廷正式命他为节度使。",
      "留后主持镇务，正式授节度则另经诏命。两道任命可以和魏博田兴接任的程序比较。",
      {xian:"正式授节度", yang:"获得朝廷任命"}, "a cai", [weibo])
event("jifu_return", 811, "正月", "政治", "李吉甫由淮南还朝再任宰相",
      "李吉甫结束在淮南的任职，回长安担任宰相。随后议减官俸支出，又参与魏博和淮西的交涉与调兵。",
      "让淮南靠近淮西的旧建议和后来的中书议事可分开阅读。", {xian:"召任宰相", jifu:"由外镇还中书"}, "a b jifu", [survey])
event("treasury_transfer", 811, "二月", "经济", "李绛不以左藏公款移入内库作羡余",
      "李绛离翰林改任户部侍郎。皇帝问财政有无羡余可进，李绛回答，将原在左藏的公款转给内库，只是改变钱财的保管处。",
      "这一奏对可和顺宗时将旧设别库财物并回正库，以及次年议动内库犒军并读。",
      {xian:"询问能否进羡余", jiang:"解释移库不是增收"}, "a jiang", [tax, weibo])
event("grain_audit", 811, "四月", "经济", "度支使卢坦请由经办官查代北水运案",
      "代北水运使薛謇被告发隐匿马匹。卢坦已经安排属官核查，听说皇帝还派内使，便请求由财计官查清责任。朝廷召回内使。",
      "查的是经办运输的官员，争论焦点是由哪个官署查账和复核。",
      {xian:"召回另派的内使", lu:"安排所属官吏核查"}, "a lu", [frontier, survey])
event("ploughs", 811, "五月", "经济", "凤翔给无力自备的农户耕牛和农具",
      "李惟简领凤翔后，限制边将擅自到对方地区抄掠，购耕牛、铸农具，交给无力自备者耕作。史书记此后垦田增加，接连有年成较好的年份。",
      "给耕牛和农具是帮助农户恢复耕种的一项措施。书中田亩为史家记述，丰收同时与年成有关。",
      {xian:"任李惟简领凤翔"}, "a", [frontier])
event("payroll_review", 811, "六月", "经济", "李吉甫请核定州县建置、官俸和杂给",
      "李吉甫请有司审查适合裁并的州县与吏员，也请复核有名无事、裁额仍给的俸料。朝廷命段平仲、韦贯之、许孟容、李绛等详定。",
      "改置州县、裁员、核定俸给是三件事，九月有吏部关于人数的回报。",
      {xian:"下令核议", jifu:"提出详核", jiang:"参与详定"}, "a jifu jiang", [survey, census])
event("payroll_report", 811, "九月", "政治", "吏部回报内外官及诸司流外人员省并",
      "六月奉命核查以后，吏部上报减并内外官八百零八员、诸司流外一千七百六十九人。",
      "上报同时计入官员与品阶制度之外的低等职员。仅凭这两个数字无法列出撤并的州县。",
      {xian:"在位时收到吏部回报", jifu:"先奏请省并冗员", jiang:"受命参与核定"}, "a", [survey])
event("liang_yue", 811, "九月", "文化", "梁悦案交官员集议，韩愈提议逐案报审",
      "富平人梁悦为父报仇杀人，自赴县请罪。朝廷令官员讨论礼经与律令的张力。韩愈建议把同类案件的事实报尚书省集议。朝廷对梁悦减死，改杖一百、流循州。",
      "韩愈的奏议保留了他为个案设计的程序，具体裁决所针对的是梁悦。",
      {xian:"命集议案情", han:"以职方员外郎参加议论"}, "a law", [law])
event("qian_labour", 811, "秋", "社会", "黔州水毁后督修城郭，辰、溆出现反抗",
      "大水冲坏黔州城郭。观察使窦群征发溪峒居民修城，史书记催督严急，辰、溆两州继起反抗。窦群未能平定，随即被贬。",
      "灾后修城如何征工，直接关系到附近居民承担何种劳役。史书主要写州府处置，未细记各地居民遭遇。",
      {xian:"在位时黔州灾后征役失当"}, "a")
event("december_jiang", 811, "十二月", "政治", "李绛由户部侍郎入相",
      "李绛先出翰林任户部侍郎，参与核议州县与官俸，年终任中书侍郎、同平章事。",
      "同李吉甫并列宰相后，李绛先后在魏博任命、内库犒军与河防等具体事务上提出意见。",
      {xian:"任李绛为相", jiang:"由户部入相", jifu:"与李绛同在相位"}, "a b jiang", [survey, weibo])
event("east_flood", 812, "春", "社会", "黄河水涨冲毁东受降城",
      "振武一带河水漫溢，东受降城受损。次年出现两种安置意见，一种就近退筑，另一种把原有骑士划给天德军。",
      "这里的水患影响驻军生活和警报联络。城毁在先，改隶处置在后。",
      {xian:"在位时获报城毁"}, "a b", [frontier])
event("jiangnan_relief", 812, "五月", "经济", "淮浙灾情奏报不一，唐廷令减免租赋",
      "一名自淮浙归来的御史说灾情不重。李绛核对淮南、浙西、浙东来报，见各处都称水旱致人口流亡，宪宗随后命从速蠲租。",
      "流亡、县报灾情与租赋减免互相关联。奏报有分歧时，朝廷以多处来报重新判断。",
      {xian:"命速蠲租", jiang:"据三道奏状申明灾情"}, "a jiang", [tax])
event("jian_death", 812, "秋", "政治", "田季安死，魏博一度拥立田怀谏",
      "田季安病势加重，以儿子田怀谏为副大使，自己死后怀谏一度主事。怀谏年幼，蒋士则等人更换不少将领，军心不安。",
      "节帅职位由家内承接，仍须应对军内支持与皇帝诏命。田怀谏留任时间很短。",
      {xian:"在位时收到魏博交接消息", jian:"病后去世", xing:"仍在魏博军中任职"}, "a b wei", [weibo])
event("wei_army_choice", 812, "秋", "军事", "魏博军士拥田兴，田兴请报六州版籍",
      "魏博军士拥田兴暂掌军镇。田兴要求不得侵害田怀谏，须遵朝令、报版籍、请任官吏，军士同意。他随后清除蒋士则等人，并将怀谏移出权力中心。",
      "军士选择主持者、田兴提出条件与朝廷确定正式官职是相邻的三个阶段。",
      {xian:"在位时得到魏博来报", xing:"获军士拥推并提出条件"}, "a b wei", [weibo])
event("wei_appointment", 812, "十月", "政治", "朝廷直接授田兴魏博节度使",
      "李吉甫请先遣使察看，李绛则主张在使者返回之前直接授职。宪宗一度考虑只命留后，最终正式任田兴为节度使。",
      "争的是何时下达什么任命。消息经监军送达，宪宗最后在宣慰使返回前完成授职。",
      {xian:"决定直接授节", xing:"获正式任命", jiang:"主张尽快授节", jifu:"请先遣使察看"}, "b wei jiang", [weibo])
event("wei_reward", 812, "十一月", "经济", "魏博赏军士，六州居民给复一年",
      "朝廷从内库拨钱。裴度到魏博宣慰，史书记以一百五十万缗赏军士，给六州百姓一年复免。",
      "赏钱发给军士，复免面向六州户民。将这两项措施分开，才能理解一份诏命怎样分别安置军人与百姓。",
      {xian:"允从内库拨钱", xing:"接待宣慰使", pei:"赴魏博宣慰", jiang:"建言赏军士"}, "b wei jiang", [weibo])
event("wei_registers", 812, "十一月", "政治", "田兴请朝廷补六州缺官并任节度副使",
      "田兴请裴度遍到州县宣布朝命，请中央任节度副使。朝廷派户部郎中胡证。田兴又报所部缺官并请有司拟补，承诺行朝令、输赋税。",
      "输赋承诺与当年给复各有范围。州县官请补的记录，也有助于具体理解节帅归附的行政后果。",
      {xian:"命胡证副魏博", xing:"请补官并行朝令", pei:"宣示朝命"}, "b wei", [weibo, census])
event("huai_jian_arrives", 812, "十一月", "社会", "田怀谏到长安，改任右监门卫将军",
      "田兴下葬田季安后，送田怀谏赴长安。朝廷任命田怀谏为右监门卫将军。",
      "这次任官把田季安之子安置在京师，其父原掌的魏博由田兴节度。",
      {xian:"授田怀谏京职", xing:"送怀谏到长安"}, "b wei", [weibo])
event("northern_farmland", 812, "冬", "经济", "李绛请在振武、天德开营田",
      "李绛建议选择官员在两军附近开营田，由度支使卢坦估算办理。编年叙数年后有收谷、省费之效。",
      "营田兼顾驻军口粮与运输经费。篇中收谷数字为史书的汇总，可与个别边镇用粮和设备的记载对照。",
      {xian:"准办营田", jiang:"建议择吏开田", lu:"掌度支经度用费"}, "b jiang lu", [frontier])
event("xing_renamed", 813, "正月", "政治", "朝廷赐魏博节度使田兴名弘正",
      "田兴在前一年已任魏博节度使，朝廷于次年正月赐名弘正。传记称田弘正，接掌魏博时的编年仍常用田兴。",
      "人名变化与任官时间相隔数月，田兴和田弘正指同一个人。", {xian:"下赐名诏", xing:"受赐名弘正"}, "b wei", [weibo])
event("east_relocation", 813, "七月", "军事", "东受降城毁后，骑士改隶天德军",
      "李吉甫主张移往天德旧城，李绛、卢坦及城使主张就近退筑，以维持水草、关口和烽候联系。朝廷采用李吉甫方案，将所部骑士改隶天德军。",
      "旧籍与实到兵员相差甚大，也让朝廷看见旧驻军的账面数字须核查。",
      {xian:"决定改隶", jifu:"建议改向天德", jiang:"主张就近退筑", lu:"与李绛同议"}, "b jiang jifu", [frontier])
event("zhenwu_revolt", 813, "冬", "社会", "振武军士因资装虚估和途中露宿作乱",
      "振武出兵，史书记装备发给中有虚估，至鸣沙时牙将居屋、士卒露宿。军士随后杀牙将，回攻军府，节度使李进贤出逃。朝廷遣张煦接掌。",
      "这里的虚估是军中资装供给的问题。和地方折税一样涉及实际物资，承受短缺的人又各不同。",
      {xian:"命张煦赴镇"}, "b", [tax, frontier])
event("liy_hydraulic", 813, "冬", "社会", "调郑滑、魏博军士开凿黎阳古河",
      "滑州有水患，朝廷调郑滑、魏博军士疏凿黎阳一段旧河。编年记所凿为十四里。",
      "魏博归附后，参与工程的不只有本地军队。工程目的为疏减当地水患，河道范围须结合旧地名考证。",
      {xian:"在位时两镇发卒施工", xing:"任魏博节度使时出卒参与"}, "b wei", [weibo])
event("geography", 813, "", "文化", "李吉甫编成《元和郡县图志》",
      "李吉甫依军镇及地域编列州县，记沿革、里程、山川与贡赋等。按原序，每镇原有图与文字配读。宋人跋文系呈进于元和八年。",
      "传本有缺卷，原图已佚，部分条目记到元和九年。现存文本仍可辨认唐人怎样用州县记录处理行政地理。",
      {xian:"在位时呈进", jifu:"主持编撰并作序"}, "geo jifu", [geography, census])
event("jiang_exits", 814, "二月", "政治", "李绛辞相，吐突承璀复任神策中尉",
      "李绛屡以足疾请辞，去相位任礼部尚书。宪宗从淮南召回吐突承璀，而后授他左神策军中尉等职。",
      "史书将两项官职调整相接叙述。和810年吐突承璀战后去中尉职对读，可辨官职复任与战事结局。",
      {xian:"准李绛辞相并复用吐突承璀", jiang:"改任礼部尚书"}, "b jiang", [grant])
event("heyang_moves", 814, "八月", "军事", "河阳军治徙汝州，朝廷调整洛阳周边驻军",
      "李吉甫认为魏博已归朝廷，河阳不必像此前那样屯重兵防备魏博，建议把节度治所移到汝州。朝廷命乌重胤以汝州刺史兼节度。",
      "编年又记朝廷赠魏博军钱，田弘正更看重河阳移治。对一位节帅，邻近的驻军布局和收到的犒赏各有意义。",
      {xian:"命乌重胤移治汝州", jifu:"建议调整驻军", xing:"以移治为喜"}, "b wei jifu", [weibo, geography])
event("wuyang_dies", 814, "九月", "政治", "吴少阳死，吴元济隐匿丧讯主持军务",
      "吴少阳去世，吴元济掌控镇内军政，起初没有对外公布死讯。赴长安办事的杨元卿向李吉甫报告淮西内情。",
      "吴少阳朝廷授职的经历不能直接套到吴元济身上。这次交接首先发生在军府，朝廷也另向边镇换将备守。",
      {xian:"在位时淮西军府交接", yang:"去世", ji:"在镇内接掌军政", jifu:"听取杨元卿报告"}, "b cai")
event("cai_mourning_envoy", 814, "秋", "军事", "淮西未迎吊祭使，舞阳、叶等地遭兵",
      "李吉甫建议出兵，张弘靖请先辍朝、赠官、遣使吊祭。吴元济不接敕使并出兵，舞阳、叶、鲁山、襄城等地先后受侵。唐使未能入镇。",
      "吊祭能提供一次与朝廷协商的机会。使者没有到达，战争又使淮西以外的居民受害。",
      {xian:"先议遣使吊祭", jifu:"主张讨吴元济", ji:"未接诏使并出兵", yang:"所遣使者拟吊祭之人"}, "b cai", [geography])
event("jifu_death", 814, "十月", "政治", "李吉甫去世，淮西问题留待朝廷续议",
      "李吉甫第二次在相位期间去世。此时魏博已重归朝命，汝州等地布防刚经调整，淮西的吊祭与接任又起冲突。",
      "李吉甫去世早于官军后来攻入蔡州。地理著述、财计奏议与战争结局可沿各自时间线阅读。",
      {xian:"在位时宰相去世", jifu:"卒于相任"}, "b jifu", [geography, survey])

chapters = {
    xing: [
        ("田兴为何能在魏博军中任职", "田兴原是魏博田氏一员，与田季安同族分支。田氏自安史乱后长期在当地领军，各支仍须因实际军职与将士关系取得地位。史书说田兴熟习军务，田季安末年又曾外任。他后来被军士拥推，与旧田氏军中关系和新主年幼都有联系。", "a wei", "jian_death wei_army_choice", [jian, xian]),
        ("入府时军士提出什么要求", "田季安死后，田怀谏一度主持军府，实际办事落到蒋士则等人手里。田兴入府时士卒围拢请他任留后。他要求军士不害田怀谏，遵朝廷法令、申报版籍、请授官吏。编年将军士拥戴和田兴附带的条件并记，两件事共同决定了魏博交接的方向。", "a wei", "jian_death wei_army_choice", [jian, xian]),
        ("留后与节度使之间隔着什么", "长安得报以后，李吉甫建议先派人看清情形，李绛怕久候会使任命像是应士卒请托，劝宪宗尽早正式授节。十月朝廷正式任田兴，诏命早于初派的宣慰使回京。从地方开始主事，到朝廷确认官职和品位，中间有一次可以改变交涉结果的政治选择。", "b wei jiang", "wei_army_choice wei_appointment", [xian, jiang, jifu]),
        ("裴度到镇，军士和居民得到不同安排", "裴度赴魏博宣慰，带去朝廷给军士的犒赏。六州居民所得为一年给复。田兴接待裴度，请他遍到州县宣布朝命，又请从朝廷那边任副使。这样一来，军府、州县和居民听到的诏命，分别关系军中供给、地方官任用及住户接下来一年所承担的赋役。", "b wei", "wei_reward wei_registers", [pei, xian, jiang]),
        ("请补州县官，旧主家属亦获安置", "归附后田兴请有司拟补出缺官员，答应依朝廷法令输赋。他下葬田季安，将田怀谏送到京师，朝廷授怀谏卫府职。次年田兴获赐名弘正。若在编年和纪传之间来回翻阅，同一人的姓名可能变动；从补官、输赋与家属安置看，也能发现更换节帅之后要持续处理的日常事务。", "b wei", "wei_registers huai_jian_arrives xing_renamed", [jian, pei, xian]),
        ("为什么他在意河阳移治", "814年，朝廷采李吉甫的意见，将河阳节度治所移到汝州。唐廷同年另向魏博军拨钱，田弘正更看重移治。河阳驻兵旧有牵制魏博的用途，新的部署也会改变北方各镇对朝廷意图的判断。这里可以看出拨钱和调动驻军两项决定在地方具有不同分量。", "b wei jifu", "heyang_moves wei_reward", [xian, jifu]),
    ],
    jian: [
        ("从祖辈形成的军镇读起", "田季安的父亲田绪出自魏博田氏。军镇长官在当地掌握军队和州县，家内继承又涉及朝廷授任。796年田绪死后田季安接掌魏博，此后长期主持军府。理解他的地位，要把家族身份、军中能否推戴和朝廷愿意何时授予名号分别放进时间线。", "wei a", "jian_death wei_appointment", [xing, xian]),
        ("同属田氏，军中支持各有来处", "田季安是田绪之子。田兴另出田氏一支，早年在魏博军中任职。在田季安末年，田兴在军中已经有一定地位。氏族相同不能说明军队一定会按同一顺序接班；继位者能否协调将领，与他是否是前任的儿子关系也各有不同。", "wei a", "jian_death wei_army_choice", [xing, xian]),
        ("田怀谏怎样短暂接掌军府", "田季安在病重时以儿子田怀谏为副大使。父死后，怀谏留下主事。因为他年幼，编年说蒋士则等掌握不少决定，并更易将领。史书描写了军官对此不满。军中反应是后续换帅的重要条件，史家对人物动机的判断则须与可核实的官职和处置分开读。", "a wei", "jian_death wei_army_choice", [xing, xian]),
        ("士卒拥立，田兴也提出条件", "军士拥田兴主持镇务时，田兴以保全怀谏、遵朝廷法令、报版籍并请官为条件。其后蒋士则等被清除，怀谏迁出府内。田兴的安排让田季安的继承中断，也预先决定了将以不同方式和朝廷联系。由军中推戴到皇帝下诏，仍经过另一次对任命时机的讨论。", "a b wei", "wei_army_choice wei_appointment", [xing, xian, jiang]),
        ("这个支系怎样退出魏博的权力中心", "田兴下葬田季安后，将怀谏送至京师。朝廷给怀谏右监门卫将军的官衔，魏博则仍由田兴负责。这个细节帮助区分家属处置与接收地方权力。把怀谏赴京、朝廷遣副使和有司拟补州县官放在一起，可以看到原有家庭和新任政府走向了两条不同路径。", "b wei", "huai_jian_arrives wei_registers", [xing, xian]),
        ("魏博旧例为什么值得同成德对照", "成德在810年刚结束一轮争战，王承宗获复节度，德棣仍归成德。田季安身后的魏博经历了另一种结果：新帅虽也由士卒推起，却愿把任官、法令和税赋交给朝廷参与。两处都有军镇的承继问题，若只比继任者的家族关系，就难以解释为何要采用不同的善后办法。", "wei a b", "@v272_wang_restored wei_registers", [xing, xian, jiang]),
    ],
    yang: [
        ("由魏博旧关系入淮西", "《旧唐书》记吴少阳原是沧州清池人，早先和吴少诚父亲在魏博军中的经历相接。吴少诚到淮西后，以堂弟的名义招少阳入军。少阳曾出任申州刺史，对各项军务已有实际经验。这些经历说明两人如何来往，史书所用的亲属名分不能直接当作血缘证明。", "cai a", "@v272_wus_succession wuyang_appointed", [old, xian]),
        ("吴少诚病中，谁实际发号施令", "吴少诚病重时，府中人员将吴少阳迎回，让他署理军州。吴少诚去世前后发生军府内部争权，本传记其子吴元庆遇害。唐廷所面对的是少阳已经就地管镇的事实。要读清这次交接，可以先看谁调动军队和府内人事，再看朝廷如何在诏令中确认他。", "cai a", "@v272_wus_succession wuyang_appointed", [old, xian]),
        ("先授留后，后来再正式授节", "809年长安正同成德争论德、棣二州，史书说朝廷不愿同时开两处兵事，因而首先准少阳为留后。811年正月始命节度使。过了一年多才正式授节，中间成德已罢兵。这和后来魏博田兴短时间内获正授节度的途径可以对照，朝廷每次衡量的外部条件不同。", "a b cai", "@v272_wus_succession wuyang_appointed wei_appointment", [xian, xing]),
        ("在镇任上怎样取得物资", "史传写蔡州一带多广野、湖泽，可以豢养马畜，又说淮西曾取利于寿州茶山。少阳也曾献牧马于朝廷。几个地理与物资细节让人看到牧养、邻境利益与进献都和军用资源相连。献马见于史传记载，并不能用来推算淮西军府的整体收支。", "cai a", "wuyang_appointed heyang_moves", [old, xian, jifu]),
        ("是否入朝，军府中出现分歧", "史传称吴少阳领蔡州数年未亲自朝觐。苏兆、杨元卿和侯惟清曾劝他入朝，吴元济掌军后打击相关人员。杨元卿此前正在长安，可以将军府情形报给李吉甫。淮西转入冲突前，有人试图保留直接见皇帝的路径，军府内部也有人阻止这种选择。", "b cai", "wuyang_appointed wuyang_dies", [ji, xian, jifu]),
        ("少阳死后，两种任命走向分开", "814年九月少阳去世，吴元济先隐匿消息而接掌军务。朝廷调整附近驻军、后来遣人吊祭，吴元济未迎使者并向邻地出兵。吴少阳在前一次承继中等到了正式俸秩与节度官号。他的儿子遇到不同的朝廷选择，尤其在敕使未能入蔡之后，交接转为公开冲突。", "b cai", "wuyang_dies cai_mourning_envoy", [ji, xian, jifu]),
    ],
    ji: [
        ("父亲在世时任过哪些官", "吴元济是吴少阳的长子，本传说他曾摄蔡州刺史，也任过试协律郎、监察御史等。蔡州是镇府所在，能在那里办州务和承袭一个节度使职分量不同。读他的官历，可先分清生前所署地方职务和父死后自行掌军两件事，再看朝廷收到哪种文书。", "cai a b", "wuyang_appointed wuyang_dies", [yang, xian]),
        ("家里的死讯怎样变成朝廷的军情", "少阳去世后，淮西对外暂称主帅有病。《旧唐书》记军府曾用少阳名义请吴元济主兵，朝廷派医者探问，未能见到本人。编年将这段日子与附近换将备兵并列。在一个主帅继任还没确定的军镇，讣告、奏请和诏书每迟一步，各方所知的情形就可能不同。", "b cai", "wuyang_dies heyang_moves", [yang, xian, jifu]),
        ("杨元卿为何能够向长安报告", "杨元卿曾作为淮西判官参与劝少阳入朝，吴元济接掌时他正在长安办事。史籍载他向李吉甫递交了对淮西的情况判断。与在蔡州当地的苏兆、侯惟清相比，他处在不同位置，得以直接同朝廷官员交涉。朝廷如何选择行动，还取决于对周围各镇和军费的另行判断。", "b cai", "wuyang_dies cai_mourning_envoy", [yang, jifu, xian]),
        ("为什么先要遣人吊祭", "李吉甫主张抓住交接未定时进讨。张弘靖提出先按朝廷礼制暂停朝会、追赠少阳、派使者吊祭，再等对方回应。宪宗先采纳这一意见。派人赴蔡既处理已死节帅的官礼，也给唐廷一个观察新掌军者会怎样对待诏命的机会。前往吊祭与承认吴元济世袭之间还有距离。", "b cai", "wuyang_dies cai_mourning_envoy", [jifu, yang, xian]),
        ("使者未能入蔡，附近居民开始逃避", "吴元济没有接引敕使，并从淮西出兵。舞阳、叶、鲁山、襄城陆续被波及。《旧唐书》还记汝、许等处有人到山谷间躲避。这类记载带有朝廷方面的视角，却能提示各县居民所遇已经超出谁来继位的争论。读这段时可把受侵州县与蔡州军府的位置联系起来。", "b cai geo", "cai_mourning_envoy heyang_moves", [jifu, xian]),
        ("为什么不能沿用父亲的接任结果", "吴少阳在成德战事牵制朝廷时先得留后，后来受节度任命。吴元济自掌淮西后未循同一条途径，长安所获消息与邻境遭遇都发生了变化。李吉甫又在当年十月去世。后续出兵、进蔡州和朝廷处置属于新的阶段，须从814年的换帅和外交形势接着读。", "a b cai", "wuyang_appointed cai_mourning_envoy jifu_death", [yang, jifu, xian]),
    ],
    xian: [
        ("调一笔内库钱和管六州是两件事", "李绛先在户部解释，左藏转给内库的钱不能算作新增财赋。次年魏博来归，他又提议朝廷动内库赏军士，比较犒赏与用兵的代价。裴度的宣慰还涉及百姓给复、田兴请补官和承诺输赋。财库放在哪里、军士何时领到钱、州县由谁办事，需要逐项追踪。", "a b wei", "treasury_transfer wei_reward wei_registers", [jiang, pei, xing]),
        ("两处换帅，为什么收到不同的答复", "812年魏博军士拥田兴，田兴愿意申报版籍并请从朝廷任官，两年后军镇仍由他管领。814年吴少阳去世，吴元济先隐匿死讯，唐使未能入镇。将两处消息如何抵达、使者是否到镇和朝廷承认何种任命并读，能理解转向战争以前还有哪些决定可以作。", "a b wei cai", "wei_army_choice wei_appointment wuyang_dies cai_mourning_envoy", [xing, yang, ji]),
    ],
    jifu: [
        ("核定支出和整理地方地理", "李吉甫811年回朝后，请核定州县建置、内外官及官俸等，秋天吏部有数字回报。其《元和郡县图志》将沿革、方位、道路和贡赋分镇编排。前者关心一项职位及给付是否仍须保留，后者记录办理各地政务所需的空间知识，两类文书可同此前的国计簿一起读。", "a geo jifu", "jifu_return payroll_review payroll_report geography", [jiang, xian]),
    ],
    jiang: [
        ("从移库争议到发内库犒军", "李绛在户部拒绝把左藏的钱移入内库以作羡余，认为这不能增加财政总量。魏博来归时他又建议宪宗从内库拨出犒赏，认为这样既能及时安军，花费也较大举出兵低。两次奏对所问不同：先谈收入怎样计算，后来谈已有的钱该在什么情况下动用。", "a b jiang", "treasury_transfer wei_reward", [xing, xian, pei]),
    ],
    han: [
        ("梁悦案为什么交官员集议", "富平人梁悦为父报仇后到县请罪。韩愈参加集议，既讨论礼经，也顾及允许私下杀人会造成的后果。他提议将同类案件逐件报尚书省审议。朝廷给梁悦的实际裁决是杖一百、流循州。把奏议和裁断分开读，可以避免把一个个案误当成后世通行的法条。", "a law", "liang_yue", [xian, jiang]),
    ],
}

for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v273_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

period = "元和中期"
relations = [
    (xian, xing, "归附后请朝廷补官的魏博节度使", "授他节度并遣裴度宣慰的皇帝", "812年报版籍并请任官。", "a b wei"),
    (xian, jian, "去世后魏博军中更换主帅的节度使", "在田季安死后另授田兴节度的皇帝", "幼子怀谏曾短暂领镇。", "a b wei"),
    (xian, yang, "先授留后、后正式任节度的淮西主帅", "811年授他淮西节度的皇帝", "814年去世，朝廷派使吊祭。", "a b cai"),
    (xian, ji, "父死后自掌淮西的军府继任者", "派使入蔡吊祭、后与淮西起兵争的皇帝", "814年诏使未能入蔡。", "b cai"),
    (jian, xing, "同族中在自己死后接任魏博的将领", "死后引发军府交接的同族节帅", "两人出自不同支系，在魏博先后掌军。", "a b wei"),
    (jiang, xing, "其归附后获议正式授节与赏军的魏博节帅", "为早授节度和拨款赏军进言的宰相", "奏议先论任命时机，再论给付。", "b wei jiang"),
    (pei, xing, "请他到所辖州县宣朝命的魏博节帅", "奉命犒军并到魏博宣慰的使者", "812年十一月宣慰魏博。", "b wei"),
    (old, yang, "以堂弟名义招入军中、后来领淮西的将领", "授他军职的前任淮西主帅", "少阳曾任申州刺史。", "cai a"),
    (yang, ji, "自己死后控制淮西军府的长子", "先领淮西、死后引起任命争议的父亲", "元和九年九月，少阳卒。", "b cai"),
    (jifu, ji, "向朝廷奏请处置的淮西自领军务者", "从杨元卿处获报并倡议讨伐的宰相", "宪宗最先采纳的是遣使吊祭。", "b cai jifu"),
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
previous_succession = tables["events"]["v272_wus_succession"]
extend(previous_succession, "people", [yang])
previous_succession["peopleRoles"][yang] = "接掌军府，后获朝廷留后任命"

data["version"] = 247
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
