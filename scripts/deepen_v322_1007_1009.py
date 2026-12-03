#!/usr/bin/env python3
"""Connect the early Dazhong Xiangfu rites to the people, budgets and border records."""
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (321, 322)
prefix = "v348_"
song = "song_liao_xia_jin"
zhen, sheng, xiao, han = "s_zhenzong", "s_liao_shengzong", "s_liao_xiaochuo", "s_liao_handerang"
qin, dan, cao, deming = "s_wangqinruo", "v347_wang_dan", "v347_cao_liyong", "v347_li_deming"
ding, chen, zeng = (prefix + name for name in ("ding_wei", "chen_yaosou", "wang_zeng"))

tables = {
    name: {row["person" if name in ("articles", "reignContexts") else "id"]: row for row in data[name]}
    for name in ("events", "people", "objects", "articles", "sources", "reignContexts")
}


def put(table, identifier, **fields):
    index = tables[table]
    if identifier not in index:
        row = {"person" if table == "articles" else "id": identifier}
        index[identifier] = row
        data[table].append(row)
    index[identifier].update(fields)
    return index[identifier]


def extend(row, field, values):
    row[field] = list(dict.fromkeys(row.get(field, []) + list(values)))


def ids(codes, modifier=""):
    return [code[1:] if code.startswith("@") else prefix + modifier + code for code in codes.split()]


wiki = "https://zh.wikisource.org/wiki/"
for volume, note in enumerate((
    "景德四年上半年，朝陵、狱案、边渠与裁减贡物。",
    "景德四年七至九月，群牧、茶法、国史和《景德会计录》。",
    "景德四年冬，赵湘请封禅、馆籍校核、礼部试卷封印。",
    "大中祥符元年正月至四月，内廷迎书、贡举、辽中京和东封准备。",
    "大中祥符元年五月至八月，泰山黄帛奏报、礼器与仪注。",
    "大中祥符元年秋冬，出京、封泰山、禅社首、减免及曲阜谒庙。",
    "大中祥符二年上半年，石材运输、工役、王曾奏疏及节日。",
    "大中祥符二年下半年，工役轮替、边城争议及辽太后告哀。",
),65):
    put("sources",prefix + f"long{volume}",title=f"《续资治通鉴长编》卷{volume}",
        url=wiki + f"續資治通鑑長編/卷{volume:03d}",note=note)
for code,title,url,note in (
    ("rites","《宋史》卷一〇四·礼志","宋史/卷104","分载封禅用地、发运、玉册文和社首祭地。"),
    ("ding","《宋史》卷二八三·丁谓","宋史/卷283#丁謂","丁谓的转运、三司、修宫及后来的宰执经历。"),
    ("chen","《宋史》卷二八四·陈尧叟","宋史/卷284","载陈尧叟在岭南、群牧、枢密与随驾任事。"),
    ("zeng","《宋史》卷三一〇·王曾","宋史/卷310","载王曾科举、馆职、进谏与仁宗初年经历。"),
    ("liao71","《辽史》卷七十一·景宗睿知皇后","遼史/卷71","萧绰在圣宗初年主持政务及其晚年的记载。"),
):
    put("sources",prefix + code,title=title,url=wiki + url,note=note)
for code,title,url,note in (
    ("stele","泰山管委会·宋大中祥符封祀坛颂碑","https://tsgw.taian.gov.cn/art/2023/4/13/art_322517_2073.html","碑名、撰者题署和碑文释读。"),
    ("gazetteer","《泰山志》·大宋封祀坛颂碑","https://shandong-chorography.org/database/b9/section/1/article/415/","碑的立置年月、形制及迁藏记录。"),
    ("zhang","张维玲《宋太宗、真宗朝的致太平以封禅》","https://thjcs.site.nthu.edu.tw/var/file/452/1452/img/1762/114608448.pdf","从宋初政治理想与太宗前例讨论真宗东封。"),
):
    put("sources",prefix + code,title=title,url=url,note=note)

origins = "long67 long68 long69 @v43s_ss007 @v43s_ss283 zhang"
journey = "long68 long69 long70 rites"
expense = "long66 long68 long70 long71 long72 rites ding"
work = "long71 long72 ding zeng"
inscription = "stele gazetteer rites long70 long71"
selection = "long65 long67 long68 long70 zeng"
frontier = "long65 long68 long72 liao71 @v347_long58 @v43s_ls14"

topics = [
    ("origins","两地黄帛与宋真宗封禅之议","从承天门、泰山奏报到诏定东封",origins,[zhen,qin,dan,chen],[
        ("封禅在澶渊之盟以前就有人讨论","宋太宗也曾议封禅，最终未行。景德四年，殿中侍御史赵湘再次奏请。王钦若传把议论同澶渊之盟连起来，记他以遭围而订约的旧语批评寇准。张维玲的研究把告成礼放回宋初君臣追求太平的语境，并结合真宗回顾太宗先志的言论讨论。奏请与政治解释，各有史料可以查对。"),
        ("正月宫门的黄帛怎样进入朝仪","依真宗向辅臣的叙述，他先梦见神人，后有皇城司报告左承天门有黄帛。史书又记王旦奉进、陈尧叟启封，朝廷设礼供奉并改元。梦中所见出自皇帝自述，黄帛如何交接和接下来颁布的诏令则见于编年记载。"),
        ("为何四月已定出行，六月又有泰山奏报","四月朝廷已下诏定十月东封，分派官员营办。五月真宗再以梦告谕王钦若，六月王钦若奏称木工董祚在醴泉亭北见黄素。正月宫门与六月泰山的地点、经办者和公文各异。官书把两次报告解释为符命，这项解释是当时朝廷的政治主张。"),
    ]),
    ("rites","泰山祭天与社首祭地分在两日","登山、玉册、三献与朝觐",journey,[zhen,dan,chen,qin],[
        ("从开封到乾封县","车驾十月从京师出发，经长垣、韦城、卫南、范县、寿张等地，进乾封县奉高宫。乾封县在礼后改名奉符县。上山以前，有官员奉玉册先行，从驾官和宿卫也按山路条件分布。"),
        ("辛亥在山上封祀","泰山上设圜台，祭昊天上帝，以宋太祖、宋太宗配享。同时诸官在山下另祭五方帝等神。周起读玉册、玉牒，三献告毕，王旦奉玉匮置于石函，冯拯奉金匮下。祭文由史籍保存，内容说明皇帝如何把继承祖宗与向天告成写入典礼。"),
        ("壬子祭地，癸丑受贺","翌日真宗到社首山，行祭皇地祇的禅礼。再隔一日于朝觐坛受贺并颁赦。封祀、禅祭和朝贺分别有地点与程序，曲阜谒孔子庙还在回程，各项礼仪可沿行程先后阅读。"),
    ]),
    ("supply","东封所需的粮草、道路和州县差役","三司账册、发运与田租",expense,[zhen,ding,dan,cao,chen],[
        ("编账在前，办东封粮草在后","景德四年，丁谓进《景德会计录》，朝廷命藏于秘阁。四月议定东封之后，他承担泰山路粮草的计度，随后任行在三司使。前一项是综计财政资料，后一项是具体行程的供应。真宗问经费能否承担时，列传保存的是丁谓对库存的判断。"),
        ("为什么器物要走水路","仪仗与用具先沿汴、蔡、御河等转往广济河，木料另经黄河水路送到郓州。沿途添置驿马，部分从官使用官舍和佛寺作宿顿，兖、郓兵承担山下差役。州县、发运官和军队各承担不同环节，靠近行宫的家庭也受到车辆宿顿的影响。"),
        ("查一条诏令，也查后续减免","出发前诏令修行宫不得占民田，车骑不得践苗。行在又禁止损坏民舍、树木和什器，并限制随行使臣私役急脚递铺负重。朝贺后兖、郓获免次年夏秋税等，其他经过州县的减免另有等差。丁谓沿途报粮草有余、物价不高，仍可与征役和减免条文分别核对。"),
    ]),
    ("work","玉清昭应宫的工地与王曾五议","采石、轮役、暑期与财政",work,[zhen,ding,dan,zeng],[
        ("开工之后，石材和军匠怎样到场","大中祥符二年四月，丁谓出任修昭应宫使。郑州贾谷山采下的石段难以车运，主管者请求由汴河转送。禁军参与施工，朝廷另给补贴并安排换替。宫名后来加上玉清二字，因此同一工程在前后诏令里可见不同名称。"),
        ("谁提出减工和停伏日土作","王曾为知制诰，奏陈输材劳民、积财难聚、京城人众、盛暑营造和礼意之间的五项顾虑，主张缩减规模用度。谢德权也因劳役繁重而求免经办。丁谓欲赶工，王旦主张遵守时令。夏季诏令叫停三伏期间的土作，其他工种视天气处理。"),
        ("轮役怎样写进新命令","七月另下令禁军按月更代，厢军至冬休息。施工命令、王曾的奏疏和轮换诏书留下不同侧面的记录。朝廷在这阶段仍推进营造。留有具体条文的变动是工作时间和差役安排，工程用度则不能靠一份劝谏推算。"),
    ]),
    ("exam","贡院里谁封卷，谁复考","礼部试、殿试与别头试",selection,[zhen,dan,zeng],[
        ("卷首先由另一组官员经手","景德四年冬，同知贡举有晁迥、朱巽、王曾和陈彭年。同时周起、滕元晏掌试卷封印，另派官员监贡院和封印院。读到卷首封印，要把负责封卷与阅读试卷评定等第的两组人分开。"),
        ("复核成绩不止一道","礼部程试初定等第后另作封存，再送官员覆考，校看初评和复评。大中祥符元年真宗亲试，史料又列出殿试考官、覆考官、主持糊名以及详定名次者。礼部试与殿试是前后环节，所用官员和复核方式须就各次记录核对。"),
        ("亲属应试如何处理","《长编》记张士逊在贡举差遣中因有亲戚赴试，请求回避，真宗因此下令有亲嫌者改赴别头试。封卷处理评分者看到的姓名，别头试则另行组织有回避关系的应试者。两种办法处理的是取士过程中的不同关口。"),
    ]),
    ("frontier","澶渊盟约遇到边渠、新城和国丧","从边州牒报到两国使节",frontier,[zhen,sheng,xiao,han,chen,cao],[
        ("雄州疏渠为什么要问是否过界","景德四年，李允则在雄州城外疏治渠田，边官担忧渠道连入界河。陈尧叟请停止，宋廷随后重申旧城修缮可以照办，移寨开河等另作限制。边州的农田工程也可能触及宋辽誓书，水道和军防常用的是同一片地方。"),
        ("宋使所见的新都","大中祥符元年，宋抟一行使辽还京，报告所见辽中京的城垣、殿名和入见礼仪。使者也判断萧太后有意维持盟好，这是宋使向本朝提交的见闻。次年雄州再报告辽方改筑新城，真宗令边臣举旧誓交涉。两件事可以看出宋廷怎样同时接收出使所见和边州文书。"),
        ("国丧由谁报到开封","萧绰去世后，辽先经涿州向雄州发牒，又另派耶律信宁告哀。宋廷定停朝、服制和接使礼，由曹利用向在京的辽贺正使出示边牒，并派出祭奠、吊慰使。原来为边务所用的递报渠道，在国丧时也先于正式使节传来消息。"),
    ]),
]
for code,title,subtitle,refs,people,sections in topics:
    put("objects",prefix+"obj_"+code,title=title,subtitle=subtitle,hasReadingSections=True,
        isTopic=True,symbol="text.book.closed",dynasties=[song],
        body="\n\n".join(value for section in sections for value in section),note="",people=people,sources=ids(refs))

put("objects",prefix+"obj_stele",title="大宋封祀坛颂碑",subtitle="大中祥符二年立，今在泰安岱庙",
    hasReadingSections=True,isTopic=False,symbol="building.columns",dynasties=[song],
    body="碑从何处迁来\n\n据《泰山志》，颂碑立于大中祥符二年七月十五日，原在泰安城东南封禅台旧址，1972年迁入岱庙。碑额分两行篆书题名。现在在岱庙看到的存放地点，与石碑原来的礼仪空间相隔一段距离。\n\n谁在碑上署名\n\n碑首称王旦奉敕撰文，列天书仪卫使、封禅大礼使和一系列官爵。王旦参与组织祭典，也负责以朝廷名义记录这场活动。官方释文保存了石碑开首与颂文，可与史籍记载的官员分工互相对读。\n\n该怎样读一块颂碑\n\n碑文讲王朝受命和礼乐，颂扬太祖、太宗与真宗。它能证实这场礼仪在当时如何被刻写、呈现和纪念。发生在各日的祭祀、地方减免与人事差遣，仍可另用《长编》与《宋史·礼志》追索。碑文中对祥瑞的评价出自撰碑者与其所奉的朝命。",
    note="碑文释读见泰山风景名胜区管理委员会。立置和迁藏见《泰山志》。",
    people=[dan,zhen],sources=ids(inscription))

events = [
    ("ling_visit",1007,"正月","政治","真宗朝宋陵，陈尧叟留守东京","车驾自开封往宋陵，知枢密院事陈尧叟留守东京。狱无系囚后，真宗另谕重案应交有司查问。","一度迅速裁遣囚犯的留守奏报，与皇帝要求慎判重案的诏谕可合读。","frontier","long65 chen",{zhen:"赴宋陵",chen:"留守东京"}),
    ("timber",1007,"四月","社会","鄜州擅派马棚木料被叫停","朝廷获报鄜州向民户征木修马棚，且退回一些合常例的木料，遣人停止并考劾相关官吏。","修整军需设施的征发仍受地方官是否奉诏的限制。","supply","long65",{zhen:"罢派木并查问"}),
    ("canal",1007,"五月壬寅","军事","宋申沿边旧城与河渠约束","雄州城外疏渠可能通向界河，陈尧叟请罢。宋下诏，依景德誓约只许修葺旧城，另移寨栅、开复河道从禁。","此前誓书条款在具体边渠工程上得到重申。","frontier @v347_obj_oaths","long65 @v347_long58",{zhen:"重申沿边工程限制",chen:"请罢通界河渠"}),
    ("tribute",1007,"闰五月","经济","宋减免六十余州军年贡","剑、陇等三十九州军减贡，夔、贺等二十七州军罢贡，按规定改为岁初上表。","诏书同时禁止地方官借年贡向民户摊派。","supply","long65",{zhen:"减罢年贡"}),
    ("horse",1007,"八月","军事","陈尧叟论罢兵后的群牧","边事稍缓后，有人认为马匹采购与饲养费高，陈尧叟强调群牧仍关乎边备，撰文陈述利害。","《长编》记篇名为《群牧议》，陈氏本传称《监牧议》。","frontier","long66 chen",{chen:"奏议保留群牧",zhen:"询议马政"}),
    ("archives",1007,"八月","文化","宋诏重修太祖、太宗正史","命王旦监修，王钦若、陈尧叟、赵安仁和翰林学士等分任修撰。","中央档案、实录与修朝代正史有不同写作程序。","origins","long66",{zhen:"命修两朝正史",dan:"监修",qin:"参修",chen:"参修"}),
    ("budget",1007,"八月","经济","丁谓进《景德会计录》","权三司使丁谓进呈汇计朝廷财用的书，《长编》记六卷，诏予褒奖并藏入秘阁。","史料中的进书时间早于次年东封粮草差遣。","supply","long66 ding",{ding:"进财政账册",zhen:"命藏秘阁"}),
    ("confucian_repair",1007,"九月甲子","社会","州县修文宣王庙改由官给","华州官属向民户征钱修孔子庙，民户提告，相关官员受罚。随后诏诸州县修葺费用由官府支给。","曲阜谒庙以前，地方孔庙修费已有这项官给条文。","supply rites","long66",{zhen:"禁止擅派修庙钱"}),
    ("petition",1007,"十一月庚辰","政治","赵湘上奏请议封禅","殿中侍御史赵湘奏请封禅，中书上闻。真宗答以此事不可轻议。","编年另附王钦若等人的议论，正式诏定在次年四月。","origins","long67 zhang",{zhen:"接到奏请",dan:"参与讨论",qin:"另议封禅条件"}),
    ("proofread",1007,"十二月乙未","文化","真宗规定君臣事迹类书复核","真宗手札王钦若，令参与者互校门目、年代和帝号，登记错误，按卷上报。","编修工程后来完成为《册府元龟》。这时令旨所关注的是分工与校核。","origins","long67 @v43s_ss283",{zhen:"规定互校程序",qin:"主持编修"}),
    ("sealed",1007,"十二月","文化","礼部贡举另派官封印卷首","朝廷命晁迥、朱巽、王曾、陈彭年同知贡举，另命周起、滕元晏封印卷首。","初评、复考和参校分别经手。封卷官的职责与评分者分开。","exam","long67 zeng",{zhen:"命官分工",dan:"参与选定试官",zeng:"同知贡举"}),
    ("silk",1008,"正月乙丑","政治","宋廷在承天门迎取黄帛","真宗向辅臣叙述梦兆和皇城司所报，朝廷举行迎奉，由王旦奉进、陈尧叟启封。黄帛被朝廷奉为天书。","诏令与仪式可以按日追踪，梦中神人属于真宗的叙述。","origins","long68 @v43s_ss007",{zhen:"召辅臣并亲迎",chen:"启封",dan:"奉进黄帛",qin:"参与受诏"}),
    ("era",1008,"正月戊辰","政治","真宗改元大中祥符","左承天门改名左承天祥符门，朝廷大赦、改元，文武官加恩。","稍后东京赐酺五日，军营教阅和部分官署工作停假。","origins","long68 @v43s_ss007",{zhen:"改元大中祥符"}),
    ("capital",1008,"三月","政治","宋使回奏所见辽中京","宋抟一行出使回朝，报告辽中京的方位、城垣、殿名与接见礼节，也转述对辽朝政局的判断。","使臣报告可与辽朝建中京的纪年合读。","frontier","long68 @v43s_ls14",{zhen:"听取使臣回报",sheng:"接见宋使的辽主",xiao:"使臣报告所述辽太后",han:"使臣报告所述辽相"}),
    ("exam_review",1008,"三月庚辰","文化","礼部贡举初评后另送覆考","晁迥等上报初评结果，宋廷命张秉等闭处御书院复阅试卷，完成后再送中书看详。","这里办理的是礼部试后覆考，四月另有殿试及其复核。","exam","long68",{zhen:"命官覆考",zeng:"同知此届贡举"}),
    ("set_date",1008,"四月4日甲午","政治","宋诏十月东封泰山","兖州父老、各地贡举人、宰臣领衔的多批官民相继请封。四月朝廷下诏，定十月举行泰山礼。","王钦若在六月报告泰山黄帛时，出行计划已经颁定。","origins rites","long68 rites zhang",{zhen:"下诏择期",dan:"率百官上表",cao:"传谕兖州父老"}),
    ("duties",1008,"四月","政治","王旦为大礼使，丁谓计度粮草","朝廷定大礼使、礼仪使、仪仗使、卤簿使、桥道顿递使，又差官筹办粮草、发运和行宫道路。","同一礼典需要礼官定仪、军队护卫与地方沿路供应。","rites supply","long68 rites",{zhen:"设使分任",dan:"大礼使",qin:"礼仪与经度制置",chen:"卤簿使",ding:"计度粮草",cao:"勘道路行宫"}),
    ("protect_fields",1008,"四月","社会","东封筑行宫不得侵占民田","诏禁沿路采捕，扈从车骑践踏苗稼由御史纠察。兖州民供东封外免当年徭役及支移税赋。","禁入田与免其他徭役，是仪式准备对民户影响的两项记录。","supply","long68 rites",{zhen:"定田地与差役约束"}),
    ("palace_exam",1008,"四月","文化","崇政殿殿试分置考官和糊名官","真宗亲试，朝廷分别命考官、覆考官和糊名官，另由张秉、周起详定等第。","又诏举人与试官存在亲嫌时移赴别头试。","exam","long68",{zhen:"主持殿试",dan:"参与复核部分经义卷"}),
    ("mountain_report",1008,"六月","政治","王钦若奏报在泰山发现黄素","王钦若奏称木工董祚在醴泉亭北见有字黄素，随后送京，王旦导迎，陈尧叟跪读。","黄素发现经过见于官员奏报，朝廷将其按天书礼奉迎。","origins","long69",{zhen:"在京奉迎",qin:"从泰山奏报",dan:"导迎",chen:"奉命宣读"}),
    ("gear",1008,"五月至八月","文化","太常礼院校订封禅仪注与玉册","真宗见仪注后交五使厘正疑处，又调用先朝置于库中的玉册材料。","玉册、匮与祭台分别由礼官和工官经办。","rites","long69 rites",{zhen:"审仪并调礼器",dan:"领五使议仪",qin:"经度礼仪"}),
    ("depart",1008,"十月4日辛卯","政治","真宗从开封出发赴泰山","礼官先奉天书出乾元门，车驾继发。一路经长垣、范县、寿张、郓州等地进乾封。","回程才先后经过曲阜、澶州等地。","rites","long70 rites",{zhen:"率车驾东行",chen:"主管卤簿"}),
    ("route",1008,"十月17日甲辰","社会","扈从宿营不得损坏民舍什器","朝廷命沿路宿处保护居民房屋、器物与树木，也规定急脚递铺非奉旨不得被私役运重物。","急递原办传送文字，沿路供役有不同职分。","supply","long70",{zhen:"颁行沿途约束",ding:"主管行在供应"}),
    ("feng",1008,"十月24日辛亥","文化","宋真宗在泰山圜台封祀","于泰山上祭昊天上帝，以太祖、太宗配享，读玉册、玉牒。山下另由群官祭五方帝等。","翌日才在社首山举行祭地之礼。","rites stele","long70 rites stele",{zhen:"主祭天礼",dan:"奉玉匮",chen:"随升山任卤簿"}),
    ("shan",1008,"十月25日壬子","文化","宋真宗在社首山禅祭皇地祇","真宗由山下步行至坛，依禅祭仪式祭皇地祇，以宋先帝配享，读祭地玉册文。","告天、祭地分置泰山圜台和社首山，次日另受朝贺。","rites stele","long70 rites",{zhen:"主祭地礼",dan:"领礼仪差遣"}),
    ("remission",1008,"十月26日癸丑","经济","东封礼毕，宋颁赦并按地减税","兖、郓获免次年夏秋税、屋税，并免两年支移税赋工役。其他经行或供办州军按地另有不同减免。","乾封县同日改称奉符县。","supply stele","long70 rites",{zhen:"受贺并颁赦减税",ding:"主管随驾三司"}),
    ("qufu",1008,"十一月戊午朔","文化","真宗还程至曲阜谒孔庙","车驾在曲阜谒文宣王庙，真宗酌献并再拜，另派官分奠弟子。","随后的诏令赐庙九经、三史，并由兖州择儒生讲说。","rites","long70 rites",{zhen:"谒孔庙"}),
    ("calendar",1008,"十一月","社会","宋置天庆节，州县奉诏休假设醮","定正月初三纪念承天门迎书，京师休假五日、设道场与张灯，地方按令办道场。","次年又为泰山奏报所纪之日另定休假，两个日期各有来历。","origins","long70 long71",{zhen:"下诏定天庆节",dan:"轮值道场"}),
    ("palace_work",1009,"四月己亥","经济","丁谓奉命主管修昭应宫","丁谓任修宫使，李宗谔、刘承珪等同办。主管者随后奏请将郑州贾谷山石段由汴河输送。","宫廷营造的物料交通可从运石奏请查见。","work","long71 ding",{zhen:"派修宫使",ding:"主管修宫"}),
    ("labor",1009,"六月","社会","昭应宫三伏土工奉诏暂停","丁谓请求三伏天不停工，王旦主张顺时令。诏三伏土作者停作，其余工种按天气办理。","王曾同期上疏，请减少宫观工程用度与劳役。","work","long71 zeng",{zhen:"颁暑期停作诏",ding:"请求不停工",zeng:"奏陈营造五项不便",dan:"主张顺时令"}),
    ("stele",1009,"七月15日","文化","泰安封禅台立《大宋封祀坛颂》碑","王旦奉敕撰颂，追记封禅并颂扬宋先帝。地方志记石碑原在泰安城东南封禅台旧址。","1972年移入岱庙，碑文与史书可对读。","stele rites","stele gazetteer long70",{dan:"奉敕撰碑文",zhen:"碑文所记东封皇帝"}),
    ("rotation",1009,"七月8日辛酉","社会","修宫禁军改为每月换替","诏修昭应宫的禁军每月更代，厢军入冬休息。此前禁军按季换替。","工役轮替可以查到政令的前后变化。","work","long72",{zhen:"调整工役轮值",ding:"修宫使"}),
    ("settle_debt",1009,"七月27日庚辰","经济","宋核销东封赦前积欠","侍御史赵湘等和三司有关官员列上封禅赦前的积欠，诏悉除之。","这项清理依据前一年的封禅赦，办理延至祥符二年。","supply","long72",{zhen:"准核销逋负",ding:"时任三司使"}),
    ("new_wall",1009,"十月癸未","军事","雄州报辽边改筑新城，宋援誓交涉","宋真宗问及景德誓书限制新建城池的规定，令边臣就改筑一事向辽方交涉。","沿边城池条款在盟后仍是双方争议的依据。","frontier @v347_obj_oaths","long72 @v347_long58",{zhen:"令边官就约交涉",chen:"参与议处"}),
    ("mourning",1009,"十二月","政治","辽太后萧绰去世，宋廷定发哀与接使礼","辽先经涿州、雄州传牒，继派告哀使耶律信宁。宋停朝七日，议发哀服制，安排使者祭奠和吊慰。","当时辽贺正使已在宋，曹利用奉命向他出示边牒。","frontier","long72 liao71 @v43s_ss007 @v43s_ls14",{zhen:"定停朝和使礼",sheng:"遣使告哀",xiao:"去世的辽皇太后",cao:"向辽贺正使出示边牒"}),
]
era = {1007:"景德四年",1008:"大中祥符元年",1009:"大中祥符二年"}
for code,year,date,category,title,body,impact,related,refs,roles in events:
    row = put("events",prefix+code,title=title,year=f"{era[year]}{date}（{year}）",sortYear=year,
        category=category,kind="历史事件",body=body,impact=impact,people=list(roles),
        peopleRoles=roles,sources=ids(refs),objects=ids(related,"obj_"))
    for pid in roles:
        context = tables["reignContexts"].get(pid)
        if context and any(period["start"]<=year<=period["end"] for period in context["periods"]):
            extend(context,"events",[row["id"]])

biographies = [
    (ding,"丁谓","从茶盐转运到东封粮草和宫观营造","历地方转运与三司，向真宗进会计录，负责泰山供顿及昭应宫营造。",expense,[
        ("饶州、福建与茶盐公务","丁谓字谓之，后更字公言，苏州长洲人。淳化三年登进士科，先通判饶州，后来直史馆、赴福建察访。自福建回京后，他上陈茶盐利害，再任转运使和三司户部判官。从江南州郡到中央财计，这些差遣接触到的贡赋、流通与账籍各有职掌。其传的早年任官也解释了朝廷后来为什么让他经办远程供应。","budget",[zhen]),
        ("夔州军粮为什么要就近筹取","奉命察看峡路以后，丁谓出任峡路转运使。王均事变后西南诸州局势仍不稳，他在夔州方面与部落首领约定，以当地较多的粮食换取盐，并调整部分军寨补给。依其传所述，原需从夔、万运粮往施州，改后驻军有机会从近处取得补给。现存记述多从朝廷及地方官的角度保存。","timber budget",[zhen]),
        ("《景德会计录》与东封准备","景德四年丁谓进呈会计录，朝廷命将书交秘阁。次年真宗就东封经费询问三司，丁谓答称财计有余，继奉命计度泰山路粮草。出行时帐目由行在三司经办，调度工作又包括草料和车驾沿途供给。读他的财计经历，可以沿进书、受命和沿路报粮价三个环节查考。","budget duties route",[zhen,cao]),
        ("修昭应宫的石材和差役","大中祥符二年丁谓任修昭应宫使。营造须采石、长途运输，也由禁军入役并安排轮值。夏季他希望维持工期，王旦主张遵守时令，王曾陈奏工程劳费。朝廷先定三伏暂停土作，后又改禁军的轮替办法，仍然继续营建。负责工期的意见与朝廷最后所行的诏令有不同出处。","palace_work labor rotation",[zhen,dan,zeng]),
        ("由三司事功到宰执进退","丁谓后来参与汾阴和亳州奉祀，又入枢密院和政事堂。真宗病中，史籍记他与寇准、李迪等先后发生权力冲突。仁宗即位后他曾任山陵使，卷入雷允恭擅改陵地一案，遭到降黜。治财、营造与晚年政治处境要按时间分别考察，列传末尾的道德评价也可同当年诏令和差遣互参。","palace_work duties",[zhen,zeng,"s_kouzhun"]),
    ]),
    (chen,"陈尧叟","从岭南转运到枢密、群牧与东封","曾掌岭南转运，参与河北边务与群牧，景德四年权留东京，东封时为卤簿使。","long65 long66 long68 long69 long70 long72 chen rites",[
        ("在岭南怎样调整军粮交接","陈尧叟字唐夫，其父陈省华，弟陈尧佐。任广南西路转运使时，他注意到岸北诸州调兵渡海送粮时多有覆溺，改把靠近海岸的几州租米运到递角场，再由熟悉舟船的琼州方面取走。他的请求包含改变交接地点和承运人的办法，地方转运因此有具体水程可查。","duties",[zhen,ding]),
        ("药方、饮水和苎麻","其本传还记他把验方刻在桂州驿，倡植树、凿井与设亭舍，让道路行人有水可饮。朝廷命各地劝种桑枣时，他指出辖境多山石，有些地方更宜苎麻，请把种麻面积计入考课，并便利布匹卖官。相关措施保留在本传，具体到地方的实行范围还须另查各州材料。","tribute",[zhen]),
        ("澶州以后怎样讨论养马与边渠","他在景德元年曾赴澶州北寨察看军务。议和后，有人认为买马和饲养耗费，陈尧叟认为群牧仍关系军力，撰文陈说。雄州开渠引起疑议时，他又请停办可能通向界河的工程。两份奏议所处的情境不同，一项关乎平时马政，一项需遵守双方的沿边约定。","horse canal new_wall",[zhen,sheng]),
        ("东京留守有什么司法责任","真宗往宋陵时，陈尧叟在东京留守。他办案迅速，报告狱中无人系留。真宗肯定他的裁断，也特意告诫重大案件要交有司细审。紧急留守与日常法司之间仍有职责分界，囚犯数量只能说明一时羁押情况，重案的取证和判决过程须另作考察。","ling_visit",[zhen]),
        ("从启封黄帛到山门卤簿","大中祥符元年，陈尧叟先奉命开启承天门迎取的黄帛，六月又在京宣读送来的泰山黄素。东封设置五使时，他担任卤簿使，负责仪仗相关事务，从车驾登山。文书启封、护从和山上亲祭是不同职掌。后人可以把同一个官员出现在中枢和行在的条目接起来，知道两处礼仪怎样分工。","silk mountain_report duties feng",[zhen,qin,dan]),
    ]),
    (zeng,"王曾","从贡举文书到玉清昭应宫之谏","早年以科举入仕，参与封卷覆考时期的贡举差遣，1009年就修宫用度奏陈五事。",selection+" "+work,[
        ("从益都到济州","王曾字孝先，青州益都人，幼年由叔父养育。咸平年间应举，本传记礼部与廷对皆居第一。初授将作监丞、通判济州，期满回京后由寇准特别在政事堂试之，转著作郎、直史馆及户部判官。读他的经历，可分别看宋初考取功名、赴州任职与被荐入中枢的过程。","sealed exam_review",[zhen,"s_kouzhun"]),
        ("贡举差遣中承担哪一环","景德四年升知制诰，年末受命与晁迥、朱巽、陈彭年同知贡举。周起和滕元晏另管封印，便于把辨识应试者的卷首信息交不同人员经手。次年春，张秉等再作覆考。王曾本人从应试者变成知举官，参与时须按程序和其他职官分工。","sealed exam_review palace_exam",[zhen,dan]),
        ("东封沿途怎样接见父老","东行途中，王曾和张秉管勾所过州县事务，让赴行在的父老经閤门引见、领受饮食，州县把在狱囚徒所坐情由开列呈报。这类工作和山上仪节分开，直接面对经过的地方。地方事务也见于朝贺减免诏，并不限于史书详载的祭文、玉册和仪仗。","depart remission",[zhen,dan]),
        ("为什么要求缩减宫观工程","昭应宫要用外地石材、木料并动用军匠。王曾上疏从运输、库藏、京城秩序、暑期劳役与礼意五方面陈说，提出缩减工用制度。其措辞仍承认朝廷奉书的名义，同时追问为礼仪使用巨大物力是否与养民相称。甄别工程规程和奏疏观点，需要同时读修宫命令与士大夫的奏议。","palace_work labor rotation",[zhen,ding,dan]),
        ("从谏疏一事看到后来的任官","王曾后来判大理寺、任翰林学士。真宗病重至仁宗即位前后，他已经历馆阁、诏诰、贡院和司法差遣。仁宗初年，王曾参与查视真宗山陵新址是否可用，迁复旧址是继位后中枢议定的一项事务。宋史把这些差遣连同执政经历收入本传，能看出他如何进入影响军国决策的官位。","ling_visit labor",[zhen,ding]),
    ]),
]
for pid,name,call,summary,refs,sections in biographies:
    put("people",pid,name=name,call=call,summary=summary,kind="文臣",dynasty=song,
        era="北宋",parent=None,temple="",reign="",note="",sources=ids(refs))
    put("articles",pid,title=f"{name}：{call}",dek=summary,sources=ids(refs),
        sections=[dict(id=f"{pid}_section_{index}",title=title,text=body,kind="史实与解读",
                       people=[pid]+people,events=ids(codes),sources=ids(refs))
                  for index,(title,body,codes,people) in enumerate(sections,1)])

for first,second,role,inverse,refs in (
    (zhen,ding,"计度东封粮草并奉命修昭应宫的三司官","命丁谓办东封粮草和修宫的宋帝",expense),
    (zhen,chen,"曾留守东京并任东封卤簿使的枢密官","命陈尧叟留守并领卤簿的宋帝",journey+" chen long65"),
    (zhen,zeng,"同知贡举并上疏议宫观工役的知制诰","命王曾同知贡举、接其修宫奏疏的宋帝",selection+" "+work),
    (ding,zeng,"上疏议减用度与工役的文臣","主持修昭应宫工程的三司使",work),
    (dan,chen,"负责封禅卤簿与仪卫的五使同僚","主持东封礼的大礼使",journey),
):
    period = "景德四年至大中祥符二年"
    edge = next((row for row in data["associations"] if
                 (row["from"],row["to"],row["period"])==(first,second,period)),None)
    if edge is None:
        edge = {"from":first,"to":second,"period":period}
        data["associations"].append(edge)
    edge.update(role=role,inverse=inverse,note=role,sources=ids(refs))
extend(tables["reignContexts"][zhen],"people",[ding,chen,zeng])
extend(tables["reignContexts"][zhen],"sources",ids(origins+" "+journey+" "+expense+" "+work))
extend(tables["reignContexts"][sheng],"sources",ids(frontier))

original = tables["events"]["v43s_fengshan"]
original.update(body="大中祥符元年，真宗以朝廷认定的天书为祥符，诏定赴泰山。十月辛亥在泰山祭天，翌日壬子在社首山祭地，随后受贺并颁赦。",
                impact="朝廷的天书奏报、封禅仪节与所过州县的差役减免，可分别沿档案查读。")
extend(original,"sources",ids(origins+" "+journey))
extend(original,"objects",ids("origins rites supply stele","obj_"))
extend(tables["events"]["v43s_liao_zhongjing"],"objects",ids("frontier","obj_"))
extend(tables["events"]["v347_song_oath"],"objects",ids("frontier","obj_"))
extend(tables["events"]["v62s_p02"],"objects",ids("supply","obj_"))
extend(tables["people"][qin],"sources",ids(origins))
extend(tables["articles"][dan]["sections"][-1],"events",ids("set_date feng stele"))
extend(tables["articles"][dan]["sections"][-1],"sources",ids("long68 long70 stele"))
extend(tables["articles"][cao]["sections"][-1],"events",ids("duties mourning"))
extend(tables["articles"][cao]["sections"][-1],"sources",ids("long68 long72"))

chapters = [
    ("debate","宋初议封禅与两次黄帛奏报","宋初礼官以封禅告成讨论王朝如何宣示太平。太宗曾议行礼，终未赴泰山。景德四年赵湘奏请，编年史同时保存王钦若谈澶渊和议及封禅条件的说法。读这段争论，应把宋太宗未行的旧议、真宗一朝的边境局势和后来的天书叙事放回各自的时间。\n\n1008年正月，真宗向辅臣叙梦，接着在承天门迎奉黄帛。王旦奉进、陈尧叟启封。四月奏请后下诏东封，六月王钦若再奏泰山黄素。两地黄帛的报告、当时赋予它们的祥瑞含义，以及朝廷据此举办的礼仪，各有不同性质的记述。\n\n真宗这一年的贡举也留下细致的资料。礼部试另命官封印卷首与覆考，殿试委派考官和糊名官。来自各地的贡举人有一批在赴阙时请行封禅，也有考生对礼部取士发起申诉。官方分别把前者写入礼典的筹备，把后者交由考官、朝臣复试处理。二者发生在同一春天，可以将礼仪动员与选官程序顺着月份对读。字纸上的祥瑞记载也由宫门与礼官逐步经手。",origins+" "+selection,"origins exam"),
    ("rites","真宗到泰山的行程、仪礼与沿路供应","泰山大礼在祥符元年四月确定。王旦领大礼使，王钦若、赵安仁筹办，三司官丁谓计粮草，曹利用等看视道路行宫。役夫、运木路线、驿马与随行官住处也逐项有令。当地有的民户要供办，有的土地受到保护，不能用朝廷庆礼的叙词代替这一层的记录。\n\n十月车驾从开封到乾封县。到泰山后先于辛亥祭天，次日于社首山祭地，再次日受贺颁赦。兖、郓和其他经过州县各获不同等次的赋税、工役减免，返程还谒曲阜孔庙。\n\n祥符二年封禅台立颂碑，王旦奉敕作颂。碑文作者既是大礼使，又代表朝廷叙述礼典。可以先读碑题和颂文所告，再用行程诏令考察典礼所触及的人、地与钱物。石碑今在泰安岱庙，原立地点另有地方志记载。回程谒庙后，真宗又赐曲阜孔庙九经、三史，令兖州选儒生讲说，到翌年还追封孔门弟子。由这三份不同的命令，可顺着皇帝的巡礼读到州县里的讲学和祀典。沿途路役与回程赐书各有当事州县。",journey+" "+expense+" "+inscription+" long71","rites supply stele"),
    ("after","营建昭应宫和宋辽盟后的边务","东封之后，宋廷于祥符二年始修昭应宫，同年加称玉清。工地采石、运送、使用军匠，当时已有诏书与奏议记录。丁谓主张赶工，王旦要求遵循时令，王曾陈列五项营造不便。夏季土工休停和七月禁军轮役都能对读到具体政令。\n\n同一时期宋使往返于辽中京。雄州曾报疏渠通界河的疑虑，又报辽改筑新城。誓书中旧城与新工事的条文由此受到具体检验。萧绰去世，辽又经边州传牒并派告哀使，宋讨论废朝、服制和吊祭。\n\n宋廷一面举行宫观礼典，一面处理边城工程和邻国国丧。把在京的礼仪、用于边地的誓书和在途使节的职务对照起来，能够看见停战之后国家如何继续在不同层面运转。每次前往辽廷的使者承担的事项也不相同，贺正、生辰和吊慰各有名目。国丧消息抵达时，辽贺正使已在宋，曹利用依边牒通知，朝廷于是另为来使安排吊礼。这次罢朝七日与宋廷另行派出的祭奠、吊慰两路使节，都是参与辽国丧礼的具体举措。送信与赴祭所任之事也各有不同。",work+" "+frontier,"work frontier"),
]
profile = next(row for row in data["dynastyProfiles"] if row["id"]==song)
for code,title,body,refs,readings in chapters:
    ident = "slxj-xiangfu-"+code+"-1007-1009"
    profile["sections"] = [row for row in profile["sections"] if row["id"]!=ident]
    profile["sections"].append(dict(id=ident,title=title,text=body,sources=ids(refs),readings=ids(readings,"obj_")))
    extend(profile,"sources",ids(refs))

data["version"]=322
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
