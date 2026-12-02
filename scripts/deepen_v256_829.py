#!/usr/bin/env python3
"""Connect the Taihe 3 settlements, recovery and Sichuan crisis."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (255, 256)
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
    return key[1:] if key.startswith("@") else "v282_" + key

refs = {"wen":"v280_wen","baoli":"v279_chron","tong":"v281_tong","yin":"v281_yin","pei":"v275_pei"}
for key, title, url, note in [
    ("chron","《资治通鉴》卷二百四十四·太和三年","https://zh.wikisource.org/wiki/資治通鑑/卷244","载横海收尾、魏博易帅、殷侑治沧州及唐与南诏事。"),
    ("you","《旧唐书》卷一百六十一·李祐传","https://zh.wikisource.org/wiki/舊唐書/卷161#李祐","同一传记李祐早年归李愬及晚年领横海、卒于太和三年。"),
    ("guo","《旧唐书》卷一百二十·郭钊传","https://zh.wikisource.org/wiki/舊唐書/卷120#曖子_釗","记郭钊家世、东川任职及与南诏交涉，兼述移任西川。"),
    ("bo","《旧唐书》卷一百五十四·柏耆传","https://zh.wikisource.org/wiki/舊唐書/卷154#柏耆","载柏耆历次宣慰及横海事后被贬。"),
    ("he","《旧唐书》卷一百八十一·史宪诚、何进滔传","https://zh.wikisource.org/wiki/舊唐書/卷181#何進滔","记魏博分镇、易帅与何氏后继。"),
    ("du","《旧唐书》卷一百六十三·杜元颖传","https://zh.wikisource.org/wiki/舊唐書/卷163#杜元穎","记杜元颖入翰林、出镇西川、南诏入蜀及贬官。"),
    ("nz","《新唐书》卷二百二十二中·南诏","https://zh.wikisource.org/wiki/新唐書/卷222中#南詔_續","载南诏入成都外郭及退出，记有另一组战事叙述。"),
    ("lu","《旧唐书》卷一百五十九·路随传","https://zh.wikisource.org/wiki/舊唐書/卷159#路隨","记路随的翰林、修史及入相经历。"),
    ("ting","《旧唐书》卷一百三十三·李听传","https://zh.wikisource.org/wiki/舊唐書/卷133#子_聽","用于核对李听在横海、魏博及此后的调任。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wen, jing, shi, yin, tong, you = "t_wenzong","t_jingzong","t_shixiancheng","t_yinyou_tang","t_litongjie","t_liyou_cai"
jiang, zai, pei, deyu, wang, du, lu, he, bo = "t_lijiang","t_lizaiyi","t_peidu","t_lideyu","t_wangzhixing","t_duyuanying","t_lusui","t_hejintao","t_boqi_tang"
end, weibo, recovery, shu, silk = [eid("obj_"+key) for key in ("henghai_end","weibo","recovery","chengdu","silk")]
guo, dowager, guoziyi = "t_guozhao_tang","t_guo_yian","t_guoziyi"
profiles = [
    (guo,"郭钊","郭子仪之孙，以东川节度使兼理西川，参与对南诏交涉",
     "郭钊为郭暧和升平公主之子。太和三年南诏入蜀，朝廷命他由东川改领西川并权东川，史书记他同南诏方面往返传书。",
     "西川、东川为两个军镇。郭钊本传对正式授镇的叙述次序与本纪有别。","guo chron wen","郭钊如何同时面对成都、梓州与南诏"),

    (bo,"柏耆","奉命宣慰行营，接走已请降的李同捷，后获罪",
     "曾奉使劝谕成德。横海用兵末期，以朝廷使臣身份到诸军，进沧州带走李同捷。杀降、诸将奏劾与后续处分各有记载。",
     "纪、传对带走李同捷前与李祐商议的叙法有异。","bo chron tong wen","柏耆为何从宣慰使变成被贬的官员"),
    (he,"何进滔","魏博牙将，军变后暂领，随后获唐廷任命",
     "曾随田弘正攻淄青。太和三年魏博军杀史宪诚，军中推何进滔暂领。他拒李听入州，随后获授魏博节度使。",
     "本纪与编年所系正式授节月份不同，专题并列。","he chron wen","何进滔如何从军中所推走到朝廷授节"),
    (du,"杜元颖","曾为宰相，出镇西川，南诏入成都外郭后被贬",
     "曾任翰林、知制诰，穆宗朝入相，后来出镇西川。太和三年南诏军进邛州、入成都外郭，朝廷改派郭钊并将杜元颖外贬。",
     "后出的史书和南诏呈文对边境纠纷带有各自立场。","du chron wen nz","杜元颖怎样从中枢文臣走到西川失守"),
    (lu,"路随","由翰林入相，劝宰相分出度支财计职务",
     "早年任职使府和翰林。韦处厚去世后，文宗任路随为相。太和三年提出宰相不宜兼管财计细务，后来又主持史书编修。",
     "就相职职责的意见与后来监修国史分别有据。","lu chron wen","路随怎样议宰相职责，又怎样参与修史"),
]
for pid,name,call,summary,note,keys,title in profiles:
    put("people",pid,name=name,call=call,summary=summary,note=note,parent=None,dynasty="tang",
        era="中晚唐",kind="人物",temple="",reign="",sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (end,"横海请降、接管与柏耆获罪","一封请降书送到之后，谁有权接管州城和俘将",[wen,tong,you,bo,zai],
     "各路军先取得什么\n\n太和三年李载义进攻沧州一带，李祐破德州。李同捷向李祐请降，李祐上奏。决定是否受降、谁先接管沧州和如何押送，是相接的几道程序。\n\n史书怎样写柏耆入城\n\n《资治通鉴》写李祐先派万洪接管，柏耆随后入城带走李同捷；《旧唐书》柏耆传则写柏耆与李祐商议后进城。柏耆押行途中杀李同捷。编年系于四月，文宗纪记于五月。\n\n平定之后仍有什么争议\n\n诸将奏论柏耆擅行，柏耆及判官沈亚之获贬，柏耆后来被赐死。李同捷母、妻和儿子获宥，安置湖南。地方安置另见后续诏令，不能从战争收尾推断所有家属同罚。",
     "以编年、文宗纪和柏耆、李同捷两传并读。","chron wen bo tong you"),
    (weibo,"魏博分三州与何进滔受节","三州一度拟另成一镇，唐廷的安排为何改变",[wen,shi,he],
     "六月最初怎样安排\n\n唐廷令史宪诚移往河中，由李听兼魏博节度，又划相、卫、澶三州让史孝章统领。史孝章是史宪诚之子，曾名唐。中央同时尝试换帅和调整三州归属。\n\n魏州发生了什么\n\n军变中史宪诚被杀，魏博军推何进滔暂领，李听未能入城，后来战败退走。军中推举当时只说明谁控制魏州，中央的诏命尚未改变。\n\n何进滔何时获命\n\n文宗纪将朝廷授任接记于七月，编年系八月，并记三州复归魏博。两书都把军变置于正式授命前。接管魏州和划回三州属于不同处置，须分别查证。",
     "据《旧唐书》文宗纪与列传，对读《资治通鉴》太和三年。","wen chron he ting"),
    (recovery,"殷侑与沧州战后复耕","流民如何重新耕作，驻军的钱粮何时能由当地承担",[wen,yin,tong],
     "先看战后情形\n\n横海战事停歇，沧州一带城野萧条。文宗命殷侑出镇，编年记他招徕流散者、劝种桑谷。户口数字是史书概述，未见完整的逐县战前战后户籍。\n\n耕牛和绫绢各是什么\n\n殷侑本传记回乡农户缺力，他请借牛三万，朝廷随后拨绫绢让度支买牛。一个数字是请求，一个数字是拨付物资；实际买牛及分给各地的数量仍须另查。\n\n钱粮怎样接续\n\n战后最初军粮取给度支，史书称殷侑到任后地方赋入渐能供军，后来才请罢中央给赐。本纪已在太和三年记其任命，本传在太和四年记其加官和任事。",
     "据《旧唐书》文宗纪、殷侑传与《资治通鉴》。","chron yin wen"),
    (shu,"南诏军入成都外郭与东川交涉","祸及邛州、成都与梓州，进城、退兵和人员被掳各有记载",[du,guo,wen,jiang],
     "为什么先看边州\n\n太和三年，《资治通鉴》先记南诏军进巂、戎及邛州，再记进入成都外郭。杜元颖仍守内侧的牙城。某些本纪只称陷成都府，结合编年可见外郭与牙城的分别。\n\n唐方援兵和东川交涉\n\n朝廷使郭钊兼权东西川事务，先后发数道兵援。《资治通鉴》记郭钊致书交涉，《旧唐书》杜元颖传强调郭钊御兵使敌退。两种叙述各有侧重，离境不是单一诏令当日发生。\n\n普通人受到了什么影响\n\n唐方史书均记人口、工匠与财物被掳，也留下大渡水边家园离别的叙述。具体人数是史书所传，缺少可相互校核的名册。南诏将领上表以唐边军扰境解释其行动，应读作当事方说法。",
     "据《资治通鉴》、文宗纪、杜元颖传及《新唐书》南诏条。","chron wen du guo nz"),
    (silk,"太和三年贡织限制与衣服敕令","宫中服料和地方进献，限制对象有什么不同",[wen,du,lu],
     "九月限制的是谁穿什么\n\n文宗纪载两军、诸司及内官不得穿若干轻细华丽织物，编年另记文宗当面劝驸马改服。命令对象有范围。\n\n十一月改变的是谁进献什么\n\n南郊礼后大赦的节文限制四方制作和进献新样织品，列及花丝布、缭绫，还规定处理特定机杼。敕文涉及贡纳与制作两个环节，可与此前节礼折纳并读。\n\n从诏令还能看出什么\n\n珍异贡物的制作与征调会牵连地方工役，杜元颖传也以西川进奉记军民受累。禁令有明文，是否各地照办及民间纺织是否转产，还须别据地方记录。",
     "据《旧唐书》文宗纪、杜元颖传及《资治通鉴》。","chron wen du"),
]
for oid,title,subtitle,people,body,note,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note=note,sources=evidence(keys))


def event(key,month,category,title,body,impact,roles=None,keys="chron wen",objects=()):
    roles = roles or {wen:"在位时所记"}
    civil = "829—830" if month.endswith("十二月") else "829"
    put("events",eid(key),year=f"太和三年{month}（{civil}）",sortYear=829,kind="历史事件",category=category,
        title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=list(objects))
    extend(tables["reignContexts"][wen],"events",[eid(key)])

event("qi_retreat","正月","军事","李听等击败亓志绍，魏博叛军分散",
      "亓志绍从魏博行营倒戈后遭李听、史唐等击败，一部分投成德，另有余众向昭义投降。",
      "亓志绍冲突发生在横海围攻尚未结束时。后来魏州另有军变。",
      {wen:"诏调行营兵援救",shi:"在魏博告急"},objects=[weibo])
event("li_jiang_goes","正月","政治","李绛由太常卿出任兴元尹及山南西道节度",
      "本纪记李绛在正月授兴元尹、山南西道节度使。年底西川需援，山南西道是诏征对象之一。",
      "初授兴元是官职变动；实际发援和回镇另有时序。",{wen:"授山南西道节度",jiang:"受命出镇"},objects=[shu])
event("dezhou_moves","二月","军事","李祐领行营兵进攻德州",
      "编年记横海节度使李祐击李同捷后进攻德州。拔城和李同捷递请降书发生在后。",
      "受命领横海与控制各州之间有一段实际征战。",{wen:"在位时行营进攻",you:"率师进攻德州",tong:"所部抵抗"},objects=[end])
event("shi_petition","二月","政治","史宪诚遣史唐入朝，请所管听命",
      "史宪诚闻沧景将平，在其子史唐劝说下遣其奉表。史唐后来奏改名孝章。",
      "奉表、朝廷改授与魏州事变是数月间的不同节点。",{wen:"收到奉表",shi:"遣子入朝"},"chron he",[weibo])
event("court_music","三月","文化","战事未息，教坊乐人暂停每日祗候",
      "本纪记文宗命教坊每日备召乐人权停，明载当时战事未止。",
      "是暂缓日常当值，可与即位初教坊裁冗分读。",{wen:"下诏暂停每日备召"},"wen",[eid("@v281_obj_court")])
event("shi_xiong_exile","四月","政治","王智兴表劾石雄，朝廷免死长流白州",
      "王智兴表告石雄动摇军情。朝廷未依请求处死，改判长流。编年还记石雄先出任壁州刺史。",
      "军中指斥和最后处分分属不同文书。",{wen:"免死、长流",wang:"上表劾石雄"},objects=[weibo])
event("tong_request","四月","军事","李祐取德州，李同捷向他请降",
      "编年记李祐夺得德州。李同捷随后致书请降，李祐把来书上奏。卢龙李载义同时对沧州用兵。",
      "请降书可以定位交涉双方。州城交接和押解仍有后续。",
      {wen:"收到请降书奏报",you:"取德州并奏来书",zai:"攻沧州",tong:"向李祐请降"},"chron tong you",[end])
event("bo_seizes","四至五月","军事","柏耆入沧州带走李同捷，途中杀之",
      "李同捷请降后，奉使宣慰的柏耆入沧州带走他及家属，至将陵杀李同捷。柏耆入城前后如何同李祐交涉，各书叙法不同。",
      "编年系于四月，文宗纪系于五月。请降、押送与正式接管各有记录。",
      {wen:"在位时发生受降争议",bo:"入城并押送李同捷",tong:"押送途中被杀",you:"受请降的行营主帅"},"chron wen bo tong",[end])
event("family_settlement","五月","社会","李同捷的母、妻和儿子获宥，安置湖南",
      "京师收到沧州方面送来的李同捷亲属。文宗纪记其母、妻和儿子在获宥后被安置到湖南。",
      "家属处置有专诏，与李同捷本人在押途中被杀分别记录。",
      {wen:"下诏宽宥与安置",tong:"亲属获宥",you:"横海军送其亲属赴朝"},"wen tong",[end,recovery])
event("bo_demoted","五月","政治","诸将奏劾柏耆，柏耆和判官沈亚之均贬",
      "文宗纪记柏耆贬循州司户、沈亚之贬虔州南康尉。各镇对柏耆擅入沧州、带走李同捷有异议。",
      "初贬官职与柏耆后来被赐死分属不同处分。",{wen:"下令贬官",bo:"由宣慰使被贬"},"chron wen bo",[end])
event("you_dies","五月","政治","李祐在横海事平后去世",
      "本纪和李祐本传都记李祐太和三年五月去世，朝廷另命傅毅领横海。",
      "李祐早年是蔡州牙将。淮西归唐与此时的横海受降是相隔十余年的两段经历。",
      {wen:"随后另命横海节帅",you:"去世"},"wen you chron",[end,recovery])
event("withdraw","六月","军事","唐廷令围成德各道军归本镇",
      "横海事平后，文宗下诏令镇州四面行营各归本道休整、守境。",
      "撤行营是军事部署改变。成德主帅官爵另有恢复诏。",{wen:"下令各军回本镇"},objects=[weibo,recovery])
event("weibo_divide","六月","政治","史宪诚改授河中，诏分相、卫、澶三州",
      "朝廷命史宪诚移河中，令李听兼魏博，分三州拟由曾名史唐的史孝章统领。",
      "分镇有诏，实际接管受随后的魏州军变影响。",{wen:"下诏改授并分三州",shi:"改授河中但未及赴任"},"chron wen he ting",[weibo])
event("coin","六月","经济","朝廷调整铅锡钱交易禁令及告发赏钱",
      "文宗纪记改定以铅锡钱交易的处分和告发给赏办法，并回顾元和时一项禁令。",
      "条文反映朝廷如何区别交易金额。各地真实流通量仍需其他材料。",{wen:"颁行新条文"},"wen")
event("bo_final","六月","政治","柏耆在初贬后再被处置",
      "《资治通鉴》系柏耆赐死于六月。《旧唐书》本传在贬循州之后又载长流爱州，再记赐死。",
      "各史的中间步骤详略有别。可确认贬官在前、死令在后。",{wen:"对柏耆下死令",bo:"再受处置"},"chron bo",[end])
event("he_interim","六月","军事","魏州军变，何进滔被推暂领魏博",
      "文宗纪七月载使者回报，六月末军中杀史宪诚，推何进滔为留后。李听未能入城。",
      "事变发生和消息抵京有时间差。留后又早于正式朝命。",
      {wen:"朝廷随后收到报告",shi:"魏州军变中遇害",he:"由军众推为留后"},"chron wen he",[weibo])
event("ting_repelled","七月","军事","何进滔拒李听入魏州，李听战败退走",
      "编年记何进滔在李听不能入城后，又与其军交战。李听退回滑州。",
      "朝廷前月已任李听，实际未能接掌。三州是否归入魏博也在此后解决。",
      {wen:"任命未能在魏州落实",he:"掌握魏州并击退李听"},"chron he ting",[weibo])
event("he_appointed","七至八月","政治","朝廷正式授何进滔魏博节度，三州复归魏博",
      "何进滔在军变后主持魏博。文宗纪接记七月授职，编年系八月，并记相、卫、澶三州复归魏博。",
      "获任年月有异文。两书均在军中推举之后才记正式授节。",
      {wen:"改授魏博节度",he:"获唐廷正式授职"},"chron wen he",[weibo])
event("yin_appointed","七至八月","政治","殷侑在横海事平后获授齐德沧等州",
      "文宗纪列在七月，编年接记八月授殷侑。两书都将任命置于横海战事收尾之后。",
      "任命、到镇招流民和购耕牛分属不同阶段。",{wen:"任殷侑治理战后州镇",yin:"由卫尉卿出镇"},"chron wen yin",[recovery])
event("rehabilitate","夏秋间","社会","殷侑到镇招徕流散居民，劝复耕桑",
      "编年在太和三年殷侑获任之后记他招抚百姓、劝耕桑。其后请求为归来农户置办耕牛。",
      "史书叙述延及到任后数年。不能把流民回乡和赋入恢复都系到初到任当月。",
      {wen:"在位时任官恢复战后民生",yin:"到镇后组织恢复生产"},"chron yin",[recovery])
event("chengde_restore","七至八月","政治","朝廷恢复成德王庭凑官爵",
      "王庭凑经邻道表达服从，朝廷赦其将士并恢复官爵。文宗纪与编年记录见于不同月次。",
      "此前撤军不等于官爵即时复原，可分别核对。",{wen:"赦成德将士并复官爵"},objects=[weibo])
event("field_damage","秋","社会","京畿数县旱损田，宋、亳另有水害",
      "文宗纪记京畿奉先等地旱损田，又载宋、亳因水伤稼。",
      "同季不同地区有相反灾情，各条没有合计受灾户数。",{wen:"在位时收到各地灾情"},"wen",[eid("@v281_obj_fields")])
event("cloth","九月","文化","文宗敕限两军、诸司和内官服用华细织物",
      "本纪记两军、诸司、内官不得服用若干纱縠绫罗。另有劝驸马少用华服的记载。",
      "限制某些人服用和禁止外地进贡在不同月次。",{wen:"下令限制宫内有关人员服饰"},objects=[silk])
event("budget","秋冬间","经济","路随论宰相不宜兼财计细务，裴度辞度支",
      "路随认为宰相职任重，不宜兼管金谷细务。文宗采纳其议，许裴度辞度支。",
      "本条涉及相臣分工。度支机构仍承担财计，个人辞兼职不等于撤销机构。",
      {wen:"批准辞兼度支",lu:"就相职分工提出意见",pei:"辞去度支兼任"},"chron lu pei",[eid("@v281_obj_court")])
event("silk_tribute","十一月","经济","南郊礼后，诏禁四方进献若干新样织品",
      "本纪载南郊礼后敕书限制进献新样织成的异常物品，并列花丝布、缭绫等，规定相关机杼处置。",
      "文书说明限制对象和地方责任，未给出实际产量和执行统计。",{wen:"在大赦节文中定贡织限制"},"chron wen",[silk])
event("nanzhao_moves","十一月","军事","南诏进兵西川，攻至邛州",
      "西川杜元颖奏报南诏进兵。编年写巂、戎一带先有战事，继而南诏进邛州。",
      "本次地方奏报在前，朝廷调援和成都外郭失守尚在后。",
      {wen:"收到西川奏报",du:"任西川节度并上报"},"chron wen du nz",[shu])
event("relief_armies","十一至十二月","军事","朝廷先后调数道兵入蜀救援",
      "文宗命东川、兴元、荆南等道救西川，又命鄂岳、襄邓、陈许等继进。",
      "诏命说明调兵对象。各路援军是否及时到达仍要逐道核对。",
      {wen:"令诸道出师",jiang:"山南西道奉诏发兵",du:"当时尚领西川"},objects=[shu])
event("chengdu","十二月","军事","南诏军进入成都外郭，杜元颖守牙城",
      "编年将成都城防分作外郭与牙城，记南诏入外郭，杜元颖率众守牙城。东川方面另报南诏入梓州西郭。",
      "本纪概称成都府陷，编年保留不同城防层次，便于辨认哪些位置失守。",
      {wen:"在位时收西川告急",du:"仍守牙城"},"chron wen du nz",[shu])
event("guo_takes","十二月","政治","郭钊改任西川并权东川，杜元颖被贬",
      "朝廷改任东川节度使郭钊接管西川并权东川事。杜元颖先贬刺史，又贬循州司马。",
      "改授人选、成都实际防守和敌军撤离应分开核时。",
      {wen:"改派两川主理者",du:"失去西川职任并被贬",guo:"改任西川并权东川"},"chron wen du guo",[shu])
event("nanzhao_leaves","十二月","社会","南诏撤军，蜀地人口和工匠被掳",
      "编年记南诏撤出时掳走部分居民、工匠及财物。郭钊报告退兵，并与南诏约不相侵扰。",
      "人口数字为史书概数，缺少实到名册。朝廷后来罢还部分赴援诸军。",
      {wen:"在位时收到撤兵奏报",du:"已被免西川职任",guo:"报告撤兵并参与交涉"},"chron wen du guo nz",[shu])
event("deyu_transfers","九月","政治","李德裕由浙西入朝后，出任义成节度",
      "八月前后朝廷征李德裕为兵部侍郎，九月再改义成节度使。编年把裴度推荐和李宗闵入相都记在这一时段。",
      "可定位几道任命的先后。对彼此任免动机的解释应保留史书记载的性质。",
      {wen:"先召入朝、后任义成节度",deyu:"由中朝官改任义成",pei:"曾荐李德裕"})
event("ordination","十月","社会","沈传师请设方等戒坛，朝廷以旧敕不许",
      "江西沈传师请在皇帝生月为僧尼起方等戒坛。文宗以此前不度僧尼的敕令为由责罚俸料。",
      "这是一次针对地方奏请的答复。不能仅据该条推定所有寺院活动停止。",
      {wen:"驳回奏请并罚俸"},"wen")

chapters = {
    bo: [
        ("早年为何会奉命到成德", "柏耆是将军柏良器之子。元和后期唐廷还在处理成德问题，柏耆到行营向裴度陈说愿奉朝命劝谕王承宗，得授拾遗后出使。本传将成德送子入朝、献两郡与他的交涉相联。早年奉命劝谕和后来到横海行营，都是使事，现场权力却各有界限。", "bo pei", "tong_request bo_seizes", [pei,"t_wangchengzong"]),
        ("宣慰使到行营做什么", "太和初柏耆任谏议大夫，横海围攻经年，他再以使者身份到诸军宣慰。李祐当时任横海节度，李同捷给他的请降书由他奏报。朝廷使者、受降将领与请降一方职责并不相同，对谁先接收沧州，史书也有先后不同的记述。", "bo chron tong", "dezhou_moves tong_request", [you,tong,wen]),
        ("柏耆是怎样进沧州的", "编年记李祐先遣将领万洪去接守，柏耆后来入城并带走李同捷及家属。《旧唐书》柏耆传的叙事把李祐和柏耆协商放在前面，记事重点与编年不同。共同可以确认的是柏耆入城带走李同捷，以及后来受诸将上表论告。", "bo chron tong", "tong_request bo_seizes bo_demoted", [you,tong,wen]),
        ("将陵的处置有哪些不同记录", "李同捷被带走后至将陵一带被杀。《资治通鉴》系于四月，文宗纪系于五月。史书还有担心成德来夺人的说法，属于事发时所闻，不能代替独立查实的命令。李同捷家属到京后获宥安置湖南，相关文书与其本人所受处置应分别阅读。", "chron wen bo tong", "bo_seizes family_settlement", [tong,you,wen]),
        ("诸将的责难如何变为处分", "柏耆被诸军奏劾，文宗先贬他为循州司户，同来的判官沈亚之也被贬。柏耆本传还载再流爱州的中间处分，编年重点记录最后赐死。使者奉命宣慰并不自然拥有接管和处置俘将的权力，此案最值得分清朝命原本授何职以及之后争议所指。", "bo chron wen", "bo_demoted bo_final", [wen,you]),
        ("战事结束后谁继续治理", "柏耆押走李同捷后并未出掌横海。李祐短期入沧州后去世，朝廷又选新的横海主帅，另用殷侑治理战后沧州及邻近州。受降、官军进城和安置流散百姓需要的职掌各异。换看殷侑的奏请，可接着理解危城平定后如何重新生产。", "chron wen yin", "you_dies yin_appointed rehabilitate", [wen,you,yin]),
    ],
    he: [
        ("何进滔怎样进入魏博军府", "何进滔出自灵武一带军人家庭，后来寄居于魏州，从田弘正部下任事。本传记他任衙内都知兵马使，曾随军讨李师道。这份履历与太和三年军众推举相关，彼时军中选择的是已在魏博军府带兵多年的将领。其早年军功与后来获唐廷旌节各有记载。", "he chron", "he_interim he_appointed", ["t_tianhongzheng",shi,wen]),
        ("朝廷最初准备把魏博交给谁", "太和三年横海将平时，史宪诚先遣史唐奉表。六月朝廷拟让史宪诚移河中，魏博改由李听兼领，三州另归史宪诚之子史孝章。史唐与史孝章是一人，前后称名在编年可以对证。这里是按诏确定的州镇分合，随后魏州局面发生变化。", "he chron wen ting", "shi_petition weibo_divide", [shi,wen]),
        ("六月军变和七月奏报如何区分", "文宗纪写使者七月回朝，报告六月二十六日魏博军杀史宪诚。何进滔由军中推为留后。史书从使者回京入笔，很容易把七月误读为事件本身的日期。此时李听虽有朝命，在魏州城外不能入。何进滔先取得军府支持，随后才有朝廷任命。", "he chron wen", "weibo_divide he_interim", [shi,wen]),
        ("李听为什么并未接手魏州", "何进滔控制魏州后拒李听入城，编年又记翌月交兵，李听败走并退回滑州。朝命本拟让李听兼领魏博，直到失败后，他的任命已无法落实。魏州城内的留后与朝廷所拟的节度当时并存，局势到新任命发出后才在名义上发生改变。", "chron wen he ting", "he_interim ting_repelled he_appointed", [wen,shi]),
        ("正式受节月份为何要两列", "本纪把何进滔获任接记于七月，编年系于八月。编年还写相、卫、澶三州复归魏博，回应此前分州之诏。两书记日不同，但都支持先有军中暂领，再有朝廷承认。从分镇、拒帅到复合三州，可见太和三年政策因新的地方局面改变。", "chron wen he", "weibo_divide ting_repelled he_appointed", [wen,shi]),
        ("何氏后来如何继续掌魏博", "何进滔在魏博任职十余年，本传记卒后其子何弘敬继领。朝廷当时先遣人劝其回京等候安排，随后仍授节制，这段情形属于后续继承。何进滔本人在军变中获推和其子在父死后接任是两种场景，均须把军府内的安排与朝廷命令分开。", "he", "he_interim he_appointed", [shi,wen]),
    ],
    du: [
        ("先前在朝中以什么受用", "杜元颖出自杜氏，贞元末登进士，先任使府属官，宪宗时入翰林及任知制诰。史传将他参与起草朝廷文书和淮西战后受赏相联。穆宗朝任户部侍郎并入相，文书职掌和宰辅任命是不同履历。后来出镇西川，面对的事务则变成军民供给与边地治理。", "du wen", "guo_takes nanzhao_moves", [jing,wen,guo]),
        ("西川的进奉怎样牵连当地", "《旧唐书》杜元颖传记西川向敬宗朝进献蜀地珍异，同时描述地方工役与征敛带来的不满。太和三年又有贡织限制。前者是人物本传中的政绩批评，后者是文宗一次明确的敕令，两种材料可看出贡物的生产成本，但缺少可核算每户所付份额的簿册。", "du wen chron", "cloth silk_tribute nanzhao_moves", [jing,wen]),
        ("关于开战原因，史书写的是谁的说法", "编年批评杜元颖削减戍卒衣粮、没有重视边州报告，杜元颖传保存南诏将领上表，称唐边军曾扰其境。南诏来文也是当事方解释，唐史对杜元颖的归责则带事后评断。可以确认太和三年成都受到进攻，争端的全部起因不可仅从单方表文定案。", "chron du nz", "nanzhao_moves chengdu", [guo,wen]),
        ("外郭和牙城的分别如何核对", "文宗纪记西川奏成都府陷，编年写南诏军进成都外郭、杜元颖等守牙城。把两个称谓分开读，可以知道城的外围区域失守，而掌节度府的一处内侧据点仍守。梓州西郭是东川另报的一处，不能同成都西郭合并成一个地名或同一天的奏报。", "chron wen du nz", "nanzhao_moves chengdu", [guo,wen]),
        ("转授郭钊以后杜元颖去了哪里", "朝廷命东川郭钊改领西川并权东川，杜元颖先被贬为刺史，后又贬循州司马。其属官中也有人获贬，处分见本传。郭钊的任命与其到成都并正式处理后续交涉并非同日。杜元颖长期在西川任职后的归责，有多份文书及史书叙述。", "du guo wen chron", "guo_takes nanzhao_leaves", [guo,wen]),
        ("城中居民留下了怎样的记录", "史书记唐军守牙城、双方通信之外，还有成都外郭的市肆、城中居民与工匠遭掳，以及撤退到大渡水一带的记载。人数的概数不能像现代名册一样相加。民众遭到离散是这场军事冲突的重要结果，阅读时可以把居民经历从各方主帅任免的记事中找出来。", "du chron nz", "chengdu nanzhao_leaves", [guo,wen]),
    ],
    guo: [
        ("郭钊属于郭家哪一支", "郭钊是郭子仪的孙子，父郭暧、母升平公主。懿安郭氏同出郭暧一家，后来随儿孙即位依次获尊号。郭钊本传也记其早期任事与穆宗朝外镇经历。家世能帮助读者辨人物，郭钊晚年在东川和西川如何用兵与交涉仍要按官书中的任职逐事查。", "guo wen", "@v280_three_palaces guo_takes", [dowager,guoziyi,wen]),
        ("为何会从东川改领西川", "唐在蜀地分别设东西川节度。太和三年冬成都告急，郭钊当时已任东川节度使。朝廷改变西川人选，命他由东川改领西川并暂权原东川事。诏命说明他兼理两镇怎样开始；本传强调其应对南诏获嘉奖，对正式任职将事情按另外次序叙述。", "guo chron wen", "relief_armies guo_takes", [du,wen]),
        ("梓州和成都各发生了什么", "文宗纪把西川上报成都和东川上报梓州分列。编年记南诏曾进成都外郭，又进梓州西郭，郭钊是东川相关交涉者之一。两座城有相近的城郭称呼，放入两川分治的背景才不易混淆。朝廷向数道发援兵和地方各自抵挡的情况也不相同。", "guo chron wen", "relief_armies chengdu", [du,wen,jiang]),
        ("唐方史书怎样写双方退兵", "编年记郭钊致书，南诏将领回书称此次进兵是在报复此前扰边，双方达成不再相侵的安排。杜元颖传同时突出郭钊在梓州御守使敌退。通信、退兵和撤援各有记载，需要保留军事实录与人事传记叙述的角度。对边境责任也应注明是何方声称。", "guo du chron nz", "guo_takes nanzhao_leaves", [du,wen]),
        ("约定不相侵以后还有什么", "南诏军退出，唐廷命出援诸兵回归，并派人赐国信。已有被掳的居民和工匠并未因此有完整归还记录，西川日后仍要处理防务。次年郭钊因疾求代，李德裕接任西川，这在编年有明确的任免。交涉的结果和长期恢复须接着读下一年。", "guo chron wen", "nanzhao_leaves deyu_transfers", [deyu,wen,du]),
        ("与李绛的援蜀经历怎样相接", "朝廷援蜀诏涉及兴元的李绛，同时命郭钊兼理两川。后续史书明载部分兴元援兵尚未到达，南诏已经退去，募来军士又涉及遣散。把发诏、兵至和战后解散分开看，可以辨识郭钊传的两川处置与兴元后来的问题如何关联。", "guo chron", "li_jiang_goes relief_armies nanzhao_leaves", [jiang,wen]),
    ],
    lu: [
        ("从家事与使府进入朝廷", "路随字南式。其父路泌在平凉会盟后陷于吐蕃，路随长成后曾请朝廷处理两方交聘及失陷人员归还。路随先由使府任事，随后转为中央官员，担任翰林起草文书。早年的对外请奏和后来的枢要职掌各有时间，不宜由其入相倒推他早年已有决策权。", "lu wen", "@v281_wei_dies budget", [wen,pei]),
        ("草遗制时与执政时的地位有何分别", "敬宗遇害后，编年记有人令翰林路随起草交由绛王暂理的遗制。文宗正式受册后，另有当朝任官。又过两年韦处厚去世，路随才获任同平章事。文书起草者奉所传命令执笔，并不等于一项安排由执笔者自己决定。", "lu baoli wen", "@v280_jing_dies @v280_wen_ascends @v281_wei_dies", [wen,jing,"t_weichuhou"]),
        ("他为什么请宰相放下财计细务", "太和三年路随向文宗表示，宰相职掌关乎大政，金谷出纳细务宜有自己的经办官。他列以往兼领者的事例，属于用来论证的规劝。文宗接受，裴度辞去所兼度支。财计如何运作没有因此中止，度支仍按其他诏令供军和拨付物资。", "chron lu pei wen", "budget yin_appointed", [wen,pei,yin]),
        ("横海的支出能怎样帮助读懂这道意见", "战时东南调粮、报功给赏都牵涉财计，在横海停战后，沧州战区一开始仍仰度支。后来殷侑令地方慢慢恢复赋入，才奏请减少中央支援。路随针对的是宰相本人要不要兼度支，与州镇怎样上报费用各有职掌，不宜把几项不同政务看成同一改革。", "lu chron yin", "budget withdraw rehabilitate", [wen,pei,yin]),
        ("路随后来以什么身份修史", "文宗时路随兼涉监修国史，旧传记有关《顺宗实录》的争论。他的奏议提到韩愈原文、史官亲属关系及谁应据材料改订的问题。诏命只令史官详正特定禁中记事，其他不要更修。读此争论可以看到监修、受命撰修和最后奉诏调整各是不同职事。", "lu wen", "@v281_wei_dies budget", [wen,"t_hanyu",pei]),
        ("修成实录与今人读到的引文", "《旧唐书》又记路随表上史官所修《宪宗实录》和《穆宗实录》。实录是依皇帝朝次编修的史书，奏上记事可确认著作曾成，传世史籍另有节引。考察路随如何修史宜分清本传所录奏议、官修实录与后人根据材料编出的本纪或编年。", "lu wen", "@v281_wei_dies budget", [wen,jing,"t_hanyu"]),
    ],
    yin: [
        ("从出任到田亩复业", "太和三年本纪与编年分别记录殷侑出镇。编年接叙战后城野人烟少、招流民后逐步恢复，本传再写购置耕牛与本地租赋。几段叙述所覆盖的时间不一，朝廷任命当月并不能包含此后数年的复业。", "chron yin wen", "yin_appointed rehabilitate", [wen,tong]),
    ],
    you: [
        ("蔡州归唐之后为何又出现在横海", "蔡州旧将李祐早年助李愬入蔡州，后来历任禁军和地方节帅。太和初年受任横海并进攻德州，李同捷向他致书请降。李祐传将蔡州归唐与横海军事先后并载，可以核实是同一人。", "you chron wen", "dezhou_moves tong_request you_dies", [wen,tong,"t_lisu"]),
    ],
    tong: [
        ("向谁请降，最后谁实际进了沧州", "李同捷给李祐写请降书。编年与柏耆本传对谁先入城、是否经协商叙法有异，均记柏耆带走李同捷。各书所载遇害月次不一，后来有关母妻和子弟的诏令应分别读。", "tong chron wen bo", "tong_request bo_seizes family_settlement", [you,bo,wen]),
    ],
    shi: [
        ("改授河中以后为何没有离开魏博", "史宪诚先遣子史唐入朝。唐廷六月决定改授河中，原领三州拟别立一镇。魏博军后来杀史宪诚，推何进滔暂领。文宗纪在七月记使者回报六月末事变，何进滔正式获授又是另一步。", "he chron wen", "shi_petition weibo_divide he_interim he_appointed", [wen,he]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v282_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=evidence(keys)))
    extend(article,"sources",[source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

relations = [
    (wen,bo,"领宣慰使之命、后来被处分的使臣","下宣慰命并作处分的皇帝","柏耆入沧州后杀李同捷，诸将奏劾。","bo chron wen"),
    (wen,he,"军中暂领后得到正式任命的魏博节帅","改变魏博任命的皇帝","已任李听，后来转授何进滔。","he chron wen"),
    (wen,du,"西川失守时被贬的节帅","改派郭钊并贬杜元颖的皇帝","初贬刺史，再贬循州司马。","du chron wen"),
    (wen,guo,"危急时改领西川并权东川的节帅","下诏改领西川的皇帝","史传亦载郭钊同南诏交涉。","guo chron wen"),
    (wen,lu,"就宰相兼度支上言的相臣","听从其意见的皇帝","裴度随后辞度支。","lu chron"),
    (wen,you,"任横海、受李同捷请降书的节帅","任命李祐的在位皇帝","在横海事平后不久去世。","you chron wen"),
    (guo,dowager,"同出郭暧一家的太皇太后","同出郭暧一家的外戚","郭暧女为懿安皇后，郭钊为郭暧子。","guo"),
    (guo,guoziyi,"祖父","孙子","郭钊父郭暧为郭子仪之子。","guo"),
]
period = "太和三年前后"
pairs = {(start,end) for start,end,*_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"],row["to"]) not in pairs]
for start,end_id,role,inverse,note,keys in relations:
    data["associations"].append({"from":start,"to":end_id,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
extend(tables["reignContexts"][wen],"people",[pid for start,pid,*_ in relations if start == wen])
extend(tables["reignContexts"][wen],"sources",list(refs.values()))
for key, object_ids in [
    ("v281_weibo_mutiny",[weibo]),("v281_heng_next",[end]),("v281_supply_cost",[end,recovery]),
    ("v281_yin_debate",[recovery]),
]:
    extend(tables["events"][key],"objects",object_ids)

data["version"] = 256
path.write_text(json.dumps(data,ensure_ascii=False,indent=2) + "\n")
