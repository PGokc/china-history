#!/usr/bin/env python3
"""Connect early Yonghui institutions, households and the Fang Yi'ai case."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (200, 201)

tai, zhi, wuji, chu = "t_taizong", "t_gaozong", "t_zhangsunwuji", "t_chusuiliang"
wang, wu, ke = "t_wang_empress", "t_wuzetian", "t_like"
gao, fangson, fang = "t_gaoyang", "t_fangyiai", "t_fangxuanling"
dao, ji, xu, bian = "t_lidaozong", "t_lishiji", "t_xuanzang", "t_bianji"
law, tablet, shuyi = "v43t_tanglaw", "v227_obj_yanta", "v43t_yonghui_shuyi"
evidence = dict(reign="v43t_jts4", annals="v43t_jts3", chronicle="v226_t199",
                penal="v43t_jts50", code="v43t_law_source", wuji="v43t_jts65",
                fang="v226_fang", dao="v225_dao", stele="v225_beilin", empress="v60_jts51")

def unique(values):
    return list(dict.fromkeys(values))

def index(key, key_field="id"):
    return {row[key_field]: row for row in data[key]}

def save(key, indexed, identifier, **fields):
    if identifier not in indexed:
        id_field = "person" if key == "articles" else "id"
        indexed[identifier] = {id_field: identifier}
        data[key].append(indexed[identifier])
    indexed[identifier].update(fields)

sources = index("sources")
for key, title, url, note in [
    ("chu", "《旧唐书》卷八十·褚遂良传", "https://zh.wikisource.org/wiki/舊唐書/卷80#褚遂良", "载史官职掌、议储、辅政、出任同州及永徽年间还朝。"),
    ("ke", "《旧唐书》卷七十六·吴王恪传", "https://zh.wikisource.org/zh-hans/舊唐書/卷76#吳王恪", "载李恪母系、王爵、地方任事和在房遗爱案中被诛，并记对其处置的异议。"),
    ("ke_new", "《新唐书》卷八十·郁林王恪传", "https://zh.wikisource.org/zh-hant/新唐書/卷080", "记吴王恪、永徽获罪与神龙初赠司空、改葬。"),
    ("princess", "《新唐书》卷八十三·合浦公主传", "https://zh.wikisource.org/wiki/新唐書/卷83", "载高阳公主的封号、婚姻及案中经历。私生活叙事见于后出的史书，缺同时代材料互证。"),
    ("catalogue", "国家图书馆藏《故唐律疏议》清钞本书影", "https://commons.wikimedia.org/wiki/File:NCL-04661_01_故唐律疏議.pdf?page=7", "索书号4661，乾隆十二年曲阜孔氏据元至正本传钞。配图取自第一册第7页，为馆藏公有领域扫描件。"),
    ("yuan", "国立故宫博物院藏《故唐律疏议》元刊本著录", "https://catalog.digitalarchives.tw/item/00/12/86/bf.html", "善本著录编号平图010501，版本标为元刊。"),
    ("trialtext", "《唐律疏议》卷三十·断狱", "https://zh.wikisource.org/zh-hans/唐律疏議/卷第三十", "可核对断罪援引正文、官司出入人罪和死刑覆奏等条。"),
    ("dpm", "故宫博物院｜慈恩寺圣教序", "https://www.dpm.org.cn/collection/impres/234134.html", "院藏明拓本。记录653年立石、褚遂良书与两碑署衔异同。"),
    ("cuhk", "香港中文大学文物馆｜褚遂良雁塔圣教序", "https://www.artmuseum.cuhk.edu.hk/en/collections/results/detail/12972", "藏品编号1996.0158，明初至中叶拓，可对读〈序〉与〈记〉的册页。"),
]:
    evidence[key] = f"v227_{key}"
    save("sources", sources, evidence[key], title=title, url=url, note=note)

def refs(keys):
    return [evidence[key] for key in keys.split()]

people = index("people")
for pid, name, call, summary, note, parent, evidence_keys in [
    (chu, "褚遂良", "贞观史官，永徽宰臣与书法家", "在贞观朝掌起居记注，受太宗托付辅佐新君。永徽年间还朝任政，并书《雁塔圣教序》。", "《雁塔圣教序》的书者是褚遂良，两碑文字则先由太宗和太子李治撰写。", None, "chu reign dpm"),
    (wang, "王皇后", "唐高宗元配皇后", "从晋王妃、太子妃到皇后，本人无子，永徽中支持立李忠为太子，655年被废。", "史书记其姓王，本名无确证。有关后宫动机与隐事，须辨记载出处。", None, "reign empress chronicle"),
    (ke, "李恪", "吴王，唐太宗之子", "母杨妃，曾任安州都督，高宗即位后授司空，653年因房遗爱案被赐死。", "史书确记其受处置，也记后世对其牵连的异议。司空官衔和地方实任需要按任命分别阅读。", tai, "ke reign chronicle"),
    (gao, "高阳公主", "唐太宗之女，又见合浦公主封号", "嫁房玄龄之子房遗爱。房家发生争讼，朝廷鞫问后，高阳公主在653年被赐死。", "高阳、合浦为封号。本名与生母缺可靠记载。宋代史籍所载私生活情节证据有限。", tai, "princess reign fang chronicle"),
    (fangson, "房遗爱", "房玄龄次子，高阳公主夫婿", "以尚主为驸马都尉，官至散骑常侍。永徽年间房氏争讼扩大为谋反案，653年被处死。", "房遗直是兄长，承袭父爵。房遗爱因婚姻获得驸马身份，二者由来不同。", fang, "fang reign chronicle"),
]:
    save("people", people, pid, name=name, call=call, summary=summary, note=note, era="唐初至高宗朝",
         kind="人物", temple="", reign="", parent=parent, dynasty="tang", sources=refs(evidence_keys))

rows = [
    ("queen", 650, "元年正月", "政治", "李治立王氏为皇后",
     "高宗改元永徽后，立原太子妃王氏为皇后，授其父王仁祐特进、魏国公。",
     "王氏先为晋王妃，再为太子妃，最后册立为后。其父所获官爵也须与皇后的册立分开理解。",
     {zhi: "颁册立后的君主", wang: "由太子妃受册"}, "reign chronicle empress"),
    ("audiences", 650, "元年正月", "政治", "高宗召朝集使问州政",
     "高宗召见来京朝集的官员，要求陈说不便于百姓的政事，未便面陈可另行封奏。《通鉴》继而记召刺史入阁询问地方疾苦与政务。",
     "刺史面陈与另递封奏是不同渠道。史书能说明朝廷要求地方报告的内容，地方意见如何送达、如何施行还需逐事核对。",
     {zhi: "召朝集使问政"}, "reign chronicle"),
    ("chebi", 650, "元年六月", "军事", "高侃追擒车鼻可汗",
     "高侃进兵至阿息山，车鼻可汗召集部众，诸部没有赴会，遂逃往金山方向，被追擒送回。",
     "出兵在贞观末年已有部署，擒获发生在永徽元年。车鼻所属突厥势力与稍后阿史那贺鲁所领西突厥不能混作一场战争。",
     {zhi: "在位期间接收战果"}, "reign chronicle"),
    ("relief", 651, "二年正月", "社会", "遣使问灾，准以正仓、义仓赈贷",
     "上年关辅蝗害，各州又有水旱。春耕开始时，高宗下诏准受灾处以正仓、义仓赈贷贫乏者，并遣使赴雍、同二州察问。",
     "诏书把粮食来源、面向的人群和巡问分开记载。赈贷涉及借粮，不能笼统理解成所有灾户都得到无偿发放。",
     {zhi: "下诏赈贷并遣使察问"}, "reign chronicle"),
    ("border", 651, "二年七月", "军事", "贺鲁攻陷金岭城与蒲类县",
     "阿史那贺鲁进攻庭州方面，金岭城、蒲类县失守。唐以梁建方、契苾何力等为弓月道将领，组织府兵与回纥兵应对。",
     "永徽初的军事应对和657年苏定方后来击败贺鲁属于不同阶段。此处可看到回纥兵参与唐的西北用兵。",
     {zhi: "发军应对贺鲁"}, "reign chronicle"),
    ("regulations", 651, "二年闰九月", "政治", "朝廷颁新定律、令、格、式",
     "长孙无忌等奉命删定法制文书。依《旧唐书》高宗纪，永徽二年闰九月颁新定的律、令、格、式。刑法志还说明格分留司与散颁，适用范围不同。",
     "律文及其他制度文书先颁，次年才见召集通律者编疏。传世的《唐律疏议》保存律文及疏解，四类文书的存佚情况不同。",
     {zhi: "诏颁修定制度", wuji: "与群臣共同修定", ji: "在刑法志所载修定人列"}, "reign chronicle penal"),
    ("court_return", 652, "三年正月", "政治", "同州刺史褚遂良被召还朝",
     "此前褚遂良由中枢出任同州刺史，永徽三年正月还任吏部尚书、同中书门下三品。次年升任尚书右仆射。",
     "649年接受遗命、出守同州和后来还朝是他在高宗初年权力位置的三次变化。",
     {zhi: "召褚遂良还朝任政", chu: "任吏部尚书，复参政"}, "reign chronicle chu"),
    ("heir", 652, "三年七月", "政治", "陈王李忠受立为皇太子",
     "高宗立陈王李忠为太子，安排于志宁、张行成、高季辅等辅导。李忠生母是刘氏。史书称无子的王皇后听从舅父柳奭建议，支持立忠。",
     "可以核实的是册立与师保任命。王后支持立储的缘由主要见于史传，不能直接当作她本人留下的解释。",
     {zhi: "立李忠为太子", wang: "史传记其支持立储", wuji: "参与奏请立储"}, "reign chronicle empress"),
    ("households", 652, "三年七月", "经济", "高履行奏报登记户数",
     "高宗询问户部尚书高履行上年新登记户数，又问隋与当时的在册户数。高履行报告上年新进十五万户、当时在册约三百八十万户。",
     "两朝在册户数的统计范围、登记完整性与实际居住人口均有区别。史书记的是户，不能直接换成同一口径的人数。",
     {zhi: "询问户部户籍数字"}, "reign chronicle"),
    ("law_order", 652, "三年", "政治", "召通律者为律文编疏",
     "高宗以律学尚无统一的疏解、明法考试缺共同依据下诏，召熟悉律法的人分条说明，由中书、门下审定。长孙无忌、李勣、于志宁及法司官员等参与。",
     "疏解的用途包括明法考试与司法适用。考试的依据与案件中如何裁断仍属于不同层面的工作。",
     {zhi: "下诏组织编疏", wuji: "奉敕参与编疏", ji: "参加律疏编撰"}, "penal code"),
    ("investigation", 653, "四年正月", "政治", "房氏争讼进入谋反案审理",
     "史书记房遗爱与兄长房遗直因家产和袭爵等事争讼，高宗命长孙无忌审问，随后案件指向房遗爱、高阳公主与数名宗室、驸马。",
     "本纪系房遗爱等获谋反罪于正月，二月执行。案中供词原件没有保存下来，各人罪责不能只凭同一条处刑记录判断。",
     {zhi: "命长孙无忌鞫问", wuji: "受命审问", gao: "与房氏争讼及审案有关",
      fangson: "由家族争讼卷入大案", ke: "在谋反指控中受牵连"}, "reign chronicle fang princess ke"),
    ("executions", 653, "四年二月", "政治", "房遗爱等伏诛，吴王恪等被赐死",
     "房遗爱、薛万彻、柴令武被处死，荆王元景、吴王恪、高阳公主和巴陵公主等被赐死。《通鉴》还记录高宗曾询问能否赦免叔父和兄长。",
     "处刑见于多种史书。《旧唐书》吴王传另记李恪被牵连并有人认为冤屈。对他的实际参与缺独立材料。",
     {zhi: "作最后处置", wuji: "此前奉命审理", ke: "受牵连并被赐死",
      gao: "获赐死", fangson: "被处死"}, "reign chronicle ke fang princess"),
    ("aftermath", 653, "四年二月", "社会", "案后流徙与停房玄龄配享",
     "宇文节、李道宗、执失思力等遭流放，吴王恪同母弟李愔被废为庶人。房遗爱的儿子被流徙，已去世的房玄龄也被停止配享太宗庙庭。",
     "流徙涉及官员与家属，停配享则影响死者的庙庭礼遇。不同史书对李道宗流所写法有异，均记其外徙。",
     {zhi: "在位期间颁处置", dao: "因案流徙", fang: "身后配享被停", fangson: "儿子因案流徙"}, "reign chronicle fang dao"),
    ("classics", 653, "四年三月", "文化", "颁《五经正义》作为明经考试依据",
     "高宗朝颁布孔颖达等编纂的《五经正义》，命明经考试据此。其编纂肇始于贞观时的经学整理。",
     "明经以儒家经典及注疏为据，与明法使用律疏对应不同科目。同年颁行的两类书各有考试与制度用途。",
     {zhi: "颁书作为明经考试依据"}, "reign annals"),
    ("drought", 653, "四年四月", "社会", "旱中亲录系囚，遣使分省冤狱",
     "因旱，高宗避正殿、减膳，亲自审录在押囚犯，又遣使到各地查核冤狱，命文武官陈说政事得失。",
     "灾异仪式、司法查核和征求意见同时出现。史书能确认下令核查，具体哪一案件改变判决仍待案卷。",
     {zhi: "亲录系囚并命各地查狱"}, "reign"),
    ("rebellion", 653, "四年十至十一月", "军事", "陈硕真在睦州一带起兵",
     "睦州人陈硕真与章叔胤起兵，自称文佳皇帝。其军攻入桐庐、于潜等地，向歙州、婺州方向进兵。唐廷遣兵与地方州兵合力镇压，十一月陈硕真被俘并处死。",
     "史书异写陈硕贞、陈硕真。起兵、名号和战事可核对，官修史中的贬称和传说不足以复原参加者各自的动机。",
     {zhi: "朝廷遣军平定"}, "reign chronicle"),
    ("law_publish", 653, "四年十一月", "文化", "《永徽律疏》颁行",
     "《旧唐书》刑法志载，永徽四年十月奏上三十卷律疏。高宗本纪于十一月记颁行。长孙无忌等参与的疏文解释法律术语、适用条件和疑问。",
     "颁新定法制在651年，诏编律疏在652年。653年颁行的是配合律文使用的疏解，传世本经过后世传抄和刊刻。",
     {zhi: "诏颁新律疏", wuji: "参与撰定", ji: "参加律疏编撰"}, "reign penal code trialtext catalogue"),
    ("yanta", 653, "四年十至十二月", "文化", "褚遂良书《雁塔圣教序》立石",
     "太宗为玄奘译经所撰序、李治为太子时所撰记，在永徽四年由褚遂良书写并分刻于大雁塔两碑。碑题分别记十月与十二月。",
     "撰文、书写、立碑与传拓各有年代。后来怀仁集王羲之书另成一碑，题年为672年。",
     {zhi: "其在太子时撰记", tai: "撰原序", chu: "书写雁塔两碑", xu: "译经为序记所述"}, "dpm cuhk stele"),
    ("flood", 654, "五年闰五月", "社会", "万年宫一带暴雨与山洪",
     "高宗驻万年宫时夜间暴雨，洪水冲入宫门，宫中向高处疏避。史书载当值卫士、麟游居民均有溺亡。",
     "这是同一场洪水中宫禁与地方居民共同受灾的记载。史书所报死亡数字为合计，不能据此拆分每类死者人数。",
     {zhi: "驻万年宫期间遭遇洪水"}, "reign chronicle"),
    ("wall", 654, "五年十一月", "经济", "长安外郭动工，雇京兆百姓板筑",
     "三月朝廷曾命阎立德领丁夫修筑长安外郭。十一月本纪又记和雇京兆百姓板筑，并在城门设置门观。",
     "三月的命令与十一月记录的实际施工须分开。所修罗郭是城市外围，非皇城或宫城内墙。",
     {zhi: "发令修筑长安罗郭"}, "reign"),
]

events = index("events")
ids = {"law_publish": shuyi}
for key, year, date, category, title, body, impact, roles, evidence_keys in rows:
    eid = ids.setdefault(key, f"v227_{key}")
    save("events", events, eid, title=title, year=f"永徽{date}（{year}）", sortYear=year,
         category=category, kind="历史事件", body=body, impact=impact,
         people=list(roles), peopleRoles=roles, sources=refs(evidence_keys))
for key in ("regulations", "law_order", "law_publish"):
    events[ids[key]]["objects"] = [law]
events[ids["yanta"]]["objects"] = [tablet]
for eid, role in [("v224_diary", "掌记起居，答复太宗问话"),
                  ("v224_appoint_zhi", "就太子和诸王处境进言"),
                  ("v226_death", "奉命草遗诏")]:
    event = events[eid]
    event["people"] = unique(event["people"] + [chu])
    event["peopleRoles"][chu] = role
    event["sources"] = unique(event["sources"] + refs("chu"))

objects = index("objects")
objects[law].update(
    subtitle="永徽律疏与乾隆钞本", image="tang_code_qianlong_catalogue",
    body="两次颁行\n\n651年朝廷颁新定律、令、格、式。652年又命召通律者逐条编疏，由中书、门下审定，长孙无忌、李勣、于志宁及法司官员等参加。653年三十卷律疏奏上并颁行。律下的疏解说明罪名、用语和适用条件，有时借问答解释疑难。\n\n法官怎样援引依据\n\n卷三十〈断狱〉要求官司断罪列明所用律、令、格、式正文，还规定判轻判重失当等情形。卷首名例则交代刑罚和法律适用的一般原则，身份、官职与亲属关系可能影响程序。条文可以说明制度要求，个案仍要另看奏议、审讯与判决的材料。\n\n书影上的两种年代\n\n配图为馆藏清乾隆十二年（1747）曲阜孔氏据元至正本传钞的《故唐律疏议》，左页可见总目及名例、卫禁、职制、户婚等篇。清钞本的物质年代与唐代律疏的编定年代相隔甚远。另有馆藏元刊本可供比读。",
    note="书影为国家图书馆藏本，索书号4661，第一册扫描第7页。馆藏扫描保留原标记。",
    people=unique(objects[law]["people"] + [ji]),
    sources=unique(refs("penal code trialtext catalogue yuan") + objects[law]["sources"]),
)
save("objects", objects, tablet, title="褚遂良《雁塔圣教序》", subtitle="大雁塔的序、记两碑",
     symbol="doc.text", people=[chu, tai, zhi, xu], dynasties=["tang"],
     body="由文到石\n\n太宗撰序、李治为太子时作记。高宗永徽四年（653），褚遂良书写序、记，两方碑石先后立于大慈恩寺雁塔。故宫博物院的明拓本和香港中文大学文物馆所藏拓本，保留了书写与传拓的不同信息。\n\n两碑两种署衔\n\n文物著录保存了后人对两碑署衔差异的考订。读碑尾怎么署名，还要与史书所载任官时间对照。两碑所存文字也会因石面磨损、拓印时间不同而出现差异。\n\n另见怀仁集王本\n\n咸亨三年（672）题年的怀仁集王圣教序，将序记及《心经》等合于一碑。两件石刻共享一部分文字，地点、书写方式和刊立时间各有来历。",
     note="碑在西安大雁塔。故宫藏品新00045571为明拓本，香港中文大学文物馆藏品编号1996.0158。",
     sources=refs("dpm cuhk stele"))

chapters = {
    chu: [
        ("从起居郎到朝廷议政", "褚遂良早年在陇右任事，归唐后历任秘书郎、起居郎等。太宗曾询问能否看自己的起居记录。褚遂良以史官应记录得失为由，没有答应。这段内容反映史官职责如何被阐释。史书保存的是对话叙述，仍须和具体史录的编纂、查阅方式区分。", "chu", "@v224_diary", [tai]),
        ("议过太子，也奉命起草遗诏", "643年李承乾被废，太宗一度考虑由魏王李泰继任。褚遂良进言，涉及李泰、李治两边以及后续安置。李治受立后，褚遂良依旧任朝官。649年太宗病重，召长孙无忌、褚遂良，后命褚遂良草拟遗诏。议储和草诏是由不同处境产生的两项职责。", "chu annals reign chronicle", "@v224_appoint_zhi @v226_death @v226_accession", [tai, zhi, wuji]),
        ("从同州刺史再回长安任政", "永徽初褚遂良出为同州刺史。652年诏召回，以吏部尚书并同中书门下三品参与机务。次年张行成去世，他继任尚书右仆射。即位时受托、离开中枢、后来复入并任仆射各有年份，若只以辅政大臣概括，会看不见他在永徽朝的去留变化。", "chu reign chronicle", "court_return", [zhi, wuji]),
        ("两块雁塔碑为何署不同官衔", "《雁塔圣教序》的文字分别出自太宗、太子李治。褚遂良书丹，653年刻成两碑，前后有别。故宫博物院介绍的题跋，还讨论两碑为何一处署中书令、一处署右仆射。参照本纪所记任免，能看出用旧衔或现衔的问题。单靠一方碑的署名，未必能推定新任官职。", "dpm cuhk reign", "yanta @v225_stele", [tai, zhi, xu]),
        ("从同一篇序读两种石刻", "672年题年的怀仁集王本也用了太宗序、李治记，却由怀仁从王羲之传存书迹中集字，并附入玄奘译《心经》等。雁塔两碑保有褚遂良的楷书书写，后来藏家又留下不同拓本。对读两组碑帖，可以分辨作者、书者、刻石地点和拓印年代，也能理解同一篇文如何进入不同的碑刻。", "dpm cuhk stele", "yanta @v225_stele", [tai, zhi, xu]),
    ],
    wang: [
        ("从晋王妃到永徽皇后", "王氏出身并州祁，史传称其家与唐宗室有亲缘。她先配晋王李治，李治受立为太子后成为太子妃。650年正月，李治改元永徽并册她为皇后，父亲王仁祐另外获授特进、魏国公。晋王府、东宫与后宫是三个不同阶段，册立只发生在最后一段。", "empress reign chronicle", "@v224_appoint_zhi queen", [zhi, tai]),
        ("李忠的生母和支持册立者", "王皇后无子。652年，陈王李忠受立为太子，朝廷为之安排师保。李忠的生母是刘氏，史书却把说服王皇后支持册立的作用归给她的舅父柳奭。生育关系、后位所带来的支持和太子名分来源不同，不能因为王皇后参与立储便描述为她所生。", "reign chronicle empress", "queen heir", [zhi, wuji]),
        ("柳奭与宫廷外的任官", "柳奭是王后的舅父。永徽年间他任中书令，史书也把他写在支持立李忠的过程里。把亲属关系同中书的职掌分开读，可以看到在牵涉继承的人事中，后宫与朝廷各有活动渠道。至于柳奭与王后在私下说过的话，来自史家追述，未见当事人的书面说明。", "reign chronicle empress", "heir court_return", [zhi, chu]),
        ("宫中旧闻与可核的册废", "史籍写王氏、萧淑妃、武氏在宫中的角力，每书对动机、宫闱细节的安排有不同。可用本纪核定王氏受册的时间，以及655年王氏被废、武氏随后受册。不能用后世流传的极端情节直接补齐没有留下的证词。", "reign empress chronicle", "queen @v43t_wu_empress", [zhi, wu]),
        ("后位和太子名分各由诏令改变", "王氏被废并不使652年立李忠的事实消失，武氏受册也有自己的诏令和礼仪。读这一段时可把王氏的册立、太子册立、废后与新后受册逐次排开。每次处分影响对象不同。由此也可看清皇后位与储位虽互相关联，却由不同命令决定。", "empress reign chronicle", "queen heir @v43t_wu_empress", [zhi, wu]),
    ],
    ke: [
        ("从太宗之子到吴王", "李恪为唐太宗之子，生母杨妃。旧唐书又记杨妃为隋炀帝女。李恪先后有不同王爵，贞观年间改封吴王，任地方都督。王爵显示宗室位次，都督则涉及具体任命。若只按后来的吴王名号倒推，他早年随封号变化所经历的地方任事就容易被抹去。", "ke annals", "@v224_appoint_zhi", [tai, zhi]),
        ("太宗论选储并未改变册立结果", "列传记太宗曾提到吴王有才，并与长孙无忌谈及太子人选。这是史书保存的朝议。可以核实的是，643年受立为太子的是李治，649年即位的也是李治。吴王有没有被认为具备继承条件，与他是否实际受册是两回事。", "ke reign chronicle", "@v224_appoint_zhi @v226_accession", [zhi, wuji, tai]),
        ("高宗授司空，仍见地方都督任命", "高宗继位后，李恪获授司空并兼领地方职任。史书又记他原任安州方面的职务。司空是朝廷高秩，都督处理地方军政，不能用其中一个称号替代全部经历。653年本纪罗列涉案宗室时仍列其官爵，能与往年的任命并读。", "ke reign", "@v226_accession investigation", [zhi, dao]),
        ("被赐死的日期，和涉案证据的限度", "653年房遗爱案扩大，李恪被列为涉案者，二月获赐死。《旧唐书》传中称其被借机牵连。《通鉴》保存临终斥责长孙无忌的叙述。可确认朝廷处置与后来的疑议，现存史书没有保存可核验的讯问记录，不能确认他参与了哪些谋议。", "ke reign chronicle", "investigation executions", [zhi, wuji, fangson]),
        ("同母弟的处分另有记录", "李恪处死后，同母弟蜀王李愔被废为庶人。朝廷还令其他涉案者流徙，所用处分各有名目。宗室称号与亲缘帮助理解谁被波及，却不能从亲属身份推定其行为。后来李恪获追赠，属于新的身后处置。", "ke reign chronicle", "executions aftermath", [tai, dao, wuji]),
    ],
    gao: [
        ("高阳和合浦见于同一人列传", "高阳公主是唐太宗之女。《新唐书》以合浦公主立传，记她初封高阳，嫁房玄龄之子房遗爱。高阳、合浦是封号而非本名。官修史所能支持的是父女与婚姻关系，生母身份和许多生活细节缺少能够相互印证的材料。", "princess fang", "investigation", [tai, fang, fangson]),
        ("房家的袭爵与兄弟分财", "房玄龄去世后，长子房遗直承袭父爵。记载称高阳公主与房遗爱曾要求改变家中财产等安排，后来发生争讼。袭爵、析产、驸马官职各有不同依据。把它们分开看，可以理解为何公主家庭内部的争执会被递到朝廷。", "fang chronicle princess", "@v226_fang_memorial investigation", [fang, fangson]),
        ("争讼由长孙无忌奉命查问", "高宗命长孙无忌审查房家互讼，叙述随后转向对谋反的指控。列传写有高阳参与，编年又列出有关的驸马、宗室和案情线索。传世史书记录的是被采入的叙述和处理结果，未保存完整卷宗，难以给争执双方的说法逐句查证。", "fang reign chronicle", "investigation executions", [zhi, wuji, fangson]),
        ("辩机的译经任事与晚出叙事", "宋代史书载高阳和僧人辩机往来的私生活情节，且以此解释辩机结局。现存材料难以独立核实这些细节。辩机参与弘福寺译场、与玄奘编录《大唐西域记》，另有僧传和典籍著录可核，应把这些不同材料回答的问题分开。", "chronicle princess", "investigation @v225_bureau @v43t_xiyuji", [bian, xu, fangson]),
        ("赐死、流徙与追赠属于不同阶段", "653年二月，高阳公主获赐死，驸马房遗爱被处死，儿子被流徙。公主传另记显庆年间追赠。处刑是当时的司法政治处置，追赠是后来的身后礼遇，不能凭后来的称号推知先前案情究竟如何。", "reign fang princess", "executions aftermath", [zhi, fangson, ke]),
    ],
    fangson: [
        ("因婚姻任驸马，都尉与世爵有别", "房遗爱是房玄龄次子，与太宗女高阳公主成婚，拜驸马都尉，后做过太府卿、散骑常侍。兄长房遗直承袭父亲的爵位。婚姻、荐授与承袭分别影响房氏兄弟的地位。读到后来争取财产、地位的记载时，可以先从这些不同来源厘清孰为家族财产、孰为国家官爵。", "fang princess", "investigation", [fang, gao, tai]),
        ("由房家争讼到谋反指控", "高宗时房遗直和房遗爱继续发生争讼，史籍说高阳公主指责房遗直，房遗直也向上陈说房遗爱与公主之事。高宗命长孙无忌鞫问。编年史随后叙及谋奉荆王元景的指控，案涉薛万彻等人。现存材料能辨认审理从何发动，不能逐项重建各人的证言。", "reign fang chronicle", "investigation executions", [gao, zhi, wuji]),
        ("吴王被列入处刑者之中", "朝廷最后处刑的名单包括驸马房遗爱、薛万彻、柴令武，并包括荆王元景、吴王李恪与数位公主。史书对各人在案中的叙述详略悬殊，吴王本传还记录其被牵连的异议。把处刑结果当作共同时间点，可以再分别核对每个人是否有材料可证其所为。", "reign chronicle ke", "executions", [gao, ke, wuji]),
        ("父亲庙庭的礼遇也受牵连", "案发时房玄龄已去世多年，仍有太宗庙庭配享的礼遇。《旧唐书》写房遗爱伏诛、子嗣流徙，兄房遗直也受处分，房玄龄被停配享。家属受罚与已死父辈失去祭祀礼遇在同一案后发生，却并非同一种处分。", "fang reign chronicle", "executions aftermath", [zhi, fang, gao]),
        ("案件与编律在时间上相遇", "案中处刑发生在永徽四年二月。同年秋冬，长孙无忌等所编律疏奏上、颁行。同一名朝臣受命鞫案，又参与法典解释工作。书中条文说明判断刑责应怎样援引法律。具体案件遵从了哪些步骤，仍要用该案自己的材料核对，不能拿后颁的文本倒推失存的卷宗。", "reign penal trialtext", "investigation executions law_publish", [wuji, gao, zhi]),
    ],
}

chapters[chu].append(
    ("褚遂良离开中枢的两次任命", "任同州刺史后，褚遂良在永徽三年回朝。永徽六年高宗拟立武昭仪，褚遂良进谏，九月贬为潭州都督。十月方有废王氏、立武氏的命令。官职先后可查，史书叙述褚遂良进谏时的言辞，仍要与任免诏令分别读。他第二次离开中枢与第一次出守同州各处于不同环境。", "chu reign", "court_return @v43t_wu_empress", [zhi, wang, wu]),
)
chapters[wang].append(
    ("册废可查，死因仍有不同记述", "本纪对废王氏和立武氏均系于655年。列传写王氏被幽禁后死亡，《旧唐书》甚至在王氏传和紧邻的萧氏传内留下不同死法。并读这些叙述，可以确认两人的败落及大致结局，至于幽禁处的对白、具体死因和行刑者，仅凭这些传文还难以断定。", "reign empress", "queen @v43t_wu_empress", [zhi, wu]),
)
chapters[ke].append(
    ("后来的追赠与家族续封", "《旧唐书》记李恪身后追封郁林王、立庙。《新唐书》另记神龙初赠司空、备礼改葬。这个较晚的记录说明朝廷后来重新处理他的名位与子孙礼制。它与653年赐死相隔半个世纪，不能用后来的褒赠当作当年案卷。判断冤议仍应比较本纪、传记和编年的写法。", "ke ke_new reign chronicle", "executions aftermath", [tai, zhi]),
)
chapters[gao].append(
    ("同案之中还有巴陵公主", "编年史同时记高阳、巴陵两位公主获赐死。巴陵公主嫁柴令武，高阳公主嫁房遗爱，各自对应不同驸马。史书先讲房家的争执，后来才叙及多个宗室和姻亲。检查处置名单时须把两位公主及其夫家分清，婚姻关系有助于辨明人名，但无法单独证明她们在案件中的具体分工。", "chronicle princess fang", "investigation executions", [fangson, zhi]),
)
chapters[fangson].append(
    ("兄长的去向在列传和编年中各有记法", "案后对房遗直的处置，《旧唐书》列传着重记因父功获宥、被除名。《资治通鉴》另载贬为春州铜陵尉。前者写朝廷如何看待父功，后者系具体贬官。现有记载不足以排出房遗直全部去向，能确认的是他与被处死的房遗爱受到的处置不同。", "fang chronicle", "aftermath", [fang, gao, wuji]),
)
chapters.update({
    zhi: [
        ("永徽初年怎样听到地方政务", "高宗初即位，召朝集使陈说政事，用面陈和封奏两条途径了解民情。651年关辅遭灾后，又准用正仓、义仓赈贷，遣使问灾。次年户部报告在册户数。问政、赈贷与户籍统计各有程序，三份史料可以互相补充，不能凭其中一份替代地方实录。", "reign chronicle", "audiences relief households", [wuji]),
        ("颁律和颁疏隔了两年", "651年新定律、令、格、式颁下。652年高宗下诏编疏，653年又颁律疏。明法考试需要解释依据，断狱也需要援引正文。和同年颁下作为明经考试依据的《五经正义》比较，可见两个科目分别取何种文本。", "reign penal trialtext", "regulations law_order classics law_publish", [wuji, ji]),
        ("皇后册立、储位和宗室案", "650年受册为后的是原太子妃王氏，652年陈王李忠受立为储。次年房氏争讼扩大为谋反案，朝廷处置了吴王等宗室与多名驸马。这些人事彼此相邻，能分别查证。朝会与后宫传闻中出现的动机仍要看各书来源。", "reign chronicle empress fang ke", "queen heir investigation executions", [wang, gao, ke, wuji]),
    ],
    wuji: [
        ("从修定律令到汇编法律解释", "永徽初，长孙无忌与李勣、于志宁及各曹官员修定律令格式。随后另有编疏诏令，选通晓律法者参与，交中书、门下监定。署名列首不等于独撰。三十卷本能看到疏解如何用术语说明、条文之间如何照应以及如何答疑。", "reign penal trialtext", "regulations law_order law_publish", [zhi, ji]),
        ("奉命鞫问房氏争讼", "高宗将房家的争讼交长孙无忌查问，其后房遗爱与高阳公主被认定谋反，多位宗室、驸马受处分。李恪本传用较为同情的笔法写其被牵连，其他材料记处置经过。无忌确实奉命审问。是否、如何构陷不能只从一部后出列传倒推。", "reign chronicle ke fang", "investigation executions aftermath", [zhi, ke, gao, fangson]),
    ],
    fang: [
        ("去世后的配享也可能被撤", "高宗即位后，朝廷曾许房玄龄配享太宗庙庭。653年次子房遗爱获罪，家属流徙，《旧唐书》又记停房玄龄配享。配享属于朝廷对功臣的礼制安排。保留与停止受后来的政治和家族事件影响，父辈已经去世这一点也要记清。", "reign fang chronicle", "@v226_fang_memorial investigation aftermath", [zhi, fangson, gao]),
    ],
    xu: [
        ("雁塔楷书与怀仁集王本", "太宗序、李治记写在贞观晚年，随译经事业流传。永徽四年褚遂良书于两碑，刻立大雁塔。672年题年的怀仁碑由集字而成，也纳入玄奘译《心经》。两个载体让前期译经文书沿不同途径传世，馆藏拓本又是后来的纸本记录。", "dpm cuhk stele", "@v225_preface yanta @v225_stele", [chu, tai, zhi]),
    ],
})

articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        save("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v227_" not in part["id"]]
    for number, (title, body, evidence_keys, related, figures) in enumerate(parts, 1):
        event_links = [key[1:] if key.startswith("@") else ids[key] for key in related.split()]
        article["sections"].append(dict(id=f"{pid}_v227_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=event_links, sources=refs(evidence_keys)))
    article["sources"] = unique(article["sources"] + [source for part in article["sections"] for source in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "永徽时期"
relationships = [
    (zhi, wang, "由太子妃册立的皇后", "从晋王到皇帝的夫婿", "650年册王氏为皇后。", "reign empress"),
    (zhi, chu, "受太宗遗命辅政的宰臣", "受遗命辅佐的新君", "永徽三年褚遂良从同州召还参政。", "chu reign chronicle"),
    (zhi, ke, "同父异母的吴王", "授他司空、在位时处置房氏案的弟弟", "李恪为杨妃所生，653年被赐死。", "ke reign"),
    (zhi, gao, "嫁房遗爱的同父姐妹", "下令查问房氏争讼的同父兄弟", "653年高阳公主被赐死。", "princess reign fang"),
    (zhi, fangson, "被命鞫问的房氏驸马", "命长孙无忌审理其争讼的唐帝", "家中争讼后来扩大为谋反指控。", "reign fang chronicle"),
    (tai, chu, "掌起居记录并奉命草遗诏的朝臣", "任他掌起居并托付后事的唐帝", "褚遂良先在贞观任史官，后来进入中枢。", "chu annals"),
    (gao, fangson, "受拜驸马都尉的夫婿", "下嫁房家的公主", "高阳公主嫁房玄龄次子房遗爱。", "princess fang"),
    (ke, wuji, "奉命查问房氏案的宰臣", "房氏案中被赐死的吴王", "李恪本传记其被牵连的异议。", "ke reign chronicle"),
]
pairs = {(origin, target) for origin, target, *_ in relationships}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=refs(evidence_keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, evidence_keys in relationships
)

family = [
    (zhi, wang, "spouse", "先为晋王妃、太子妃，650年受册为皇后。", "reign empress"),
    (gao, fangson, "spouse", "高阳公主下嫁房玄龄次子房遗爱。", "princess fang"),
    (gao, tai, "father", "太宗之女，生母缺可靠材料。", "annals princess"),
    (ke, tai, "father", "唐太宗之子，生母为杨妃。", "ke"),
    (fangson, fang, "father", "房玄龄次子。", "fang"),
]
family_keys = {(origin, target, kind) for origin, target, kind, *_ in family}
data["familyLinks"] = [row for row in data["familyLinks"]
                       if (row["from"], row["to"], row["kind"]) not in family_keys]
data["familyLinks"].extend(
    dict(kind=kind, note=note, sources=refs(evidence_keys), **{"from": origin, "to": target})
    for origin, target, kind, note, evidence_keys in family
)
for pid, event_keys, figures, evidence_keys in [
    (zhi, list(ids.values()), [chu, wang, ke, gao, fangson], "reign chronicle penal chu ke fang"),
    (tai, [], [chu], "chu"),
]:
    context = next(row for row in data["reignContexts"] if row["person"] == pid)
    context["events"] = unique(context["events"] + event_keys)
    context["people"] = unique(context["people"] + figures)
    context["sources"] = unique(context["sources"] + refs(evidence_keys))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(section for section in profile["sections"] if section["id"] == "tang-government")
addition = "高宗永徽初年先修律令格式，继而编疏、颁疏。律疏能说明司法规则，房遗爱案能看到具体处置与史书所记异议。赈贷、户籍奏报和长安外郭施工，则把目光从宫廷移向州县与居民日常。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + refs("reign chronicle penal"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 201
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
