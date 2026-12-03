#!/usr/bin/env python3
"""Document the Dazhong succession, regional administration and early Xiantong."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (270, 271)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "people", "events", "objects", "articles", "reignContexts", "tombs")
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
    return key[1:] if key.startswith("@") else "v297_" + key


refs = dict(earlier="v296_chron", official="v296_ann", prince_old="v295_ann_new", wei="v293_wei_ao",
            jiang_old="v296_chron", du_earlier="v290_du", cui="v290_xuan", shen="v296_shenzhi",
            bi="v295_bi", ye="v296_ye", zi="v296_zi", gui="v293_ann", nanzhao="v267_nanzhao",
            nanzhao_old="v267_nanzhao_old", lit="v294_liu", stone_old="v61_shaanxi_tombs")
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八下·宣宗末年", "https://zh.wikisource.org/wiki/舊唐書/卷18下#大中十二年", "载大中末政事、八月七日遗诏与宣宗卒、次年葬贞陵。"),
    ("after", "《旧唐书》卷十九上·懿宗大中末与咸通元年", "https://zh.wikisource.org/wiki/舊唐書/卷19上#大中十三年", "载监国、柩前即位、追尊、贞陵葬事及十一月郊祀改元。"),
    ("new", "《新唐书》卷九·懿宗本纪", "https://zh.wikisource.org/zh-hant/新唐書/卷009#懿宗", "载癸巳即位，与旧纪日次有异；记杜审权入相、贞陵及仇甫、播州。"),
    ("chron", "《资治通鉴》卷二百四十九·大中十二至十三年", "https://zh.wikisource.org/wiki/資治通鑑/卷249", "载晚年立储争议、南方军镇、洪水、859年继位及南诏换代。"),
    ("next", "《资治通鉴》卷二百五十·咸通元年", "https://zh.wikisource.org/wiki/資治通鑑/卷250", "载县仓赈济、薛调禁科率议、裘甫入京、李德裕追复与改元。"),
    ("compare", "《资治通鉴》四库本卷二百四十九·胡注及考异", "https://zh.wikisource.org/zh-hant/資治通鑑_(四庫全書本)/卷249", "并列崔慎由出镇的不同叙事，辨安南李涿名号、旧戍与南诏入境纪事。"),
    ("women", "《新唐书》卷七十七·元昭晁皇后", "https://zh.wikisource.org/zh-hans/新唐書/卷077#宣宗元昭晁皇后", "载由王邸入宫、生郓王与万寿公主、赠昭容、追尊及庆陵。"),
    ("princes", "《旧唐书》卷一百七十五·宣宗诸子", "https://zh.wikisource.org/zh-hant/舊唐書/卷175#宣宗子", "载李滋封夔王、咸通四年卒，可核李漼与诸弟的世系。"),
    ("zhi", "石河子大学学位论文·《唐故夔王墓志》撰者表", "https://lwtj.shzu.edu.cn/openfile?dbid=72&lwsing=2bc561d9e73049842d2ca7aebc58309a&objid=49_55_51_49_50#page=18", "据墓志录文列志主李滋和奉敕撰志的驸马于琮。"),
    ("jiang", "《新唐书》卷一百三十二·蒋伸", "https://zh.wikisource.org/zh-hant/新唐書/卷132#乂子_伸", "载蒋伸进士、史馆、判户部、辅政及咸通时出镇。"),
    ("du", "《旧唐书》卷一百七十七·杜审权", "https://zh.wikisource.org/zh-hant/舊唐書/卷177#杜審權", "载字殷衡、江西幕府、主贡举及镇海转饷；入相系年与编年有异。"),
    ("wang", "《新唐书》卷一百六十七·王氏列传", "https://zh.wikisource.org/zh-hant/新唐書/卷167", "王播、王起诸传及相关家世，王式所出尚可与墓志材料互证。"),
    ("wang_study", "中央研究院历史语言研究所·王氏家世考订", "https://www11.ihp.sinica.edu.tw/storage/w2_file/3293bzYXvij.pdf#page=6", "黄清连对读王播神道碑、王龟墓志、传世文献，指出王式父系有不同记法。"),
    ("tomb", "陕西省地方志·《陕西省志·建设志》贞陵", "https://dfz.shaanxi.gov.cn/zslm/fzzlk/xbsxsz/szdylpdf/201404/P020240923623109161543.pdf#page=141", "记仲山南麓的陵址、因山为陵、门阙与石刻调查。"),
    ("stele", "西安理工大学数字唐陵·帝陵石刻", "https://ysdh-ysxy.xaut.edu.cn/lmjj/skdb.htm", "比较各陵华表等石刻，著录贞陵八棱柱身和蔓草纹线刻。"),
    ("lecture", "《浙江大学学报》·法成《瑜伽师地论》讲解流程考", "https://www.zjujournals.com/soc/CN/Y2024/V54/I11/5", "据敦煌诸本分经文、分门记与手记，对读抄写、科分、讲解过程。"),
    ("notes", "国家图书馆·法成《瑜伽师地论》笔记写卷著录", "https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=4ccca7a2787e4ccf8c409e80beaa8bcefDc0OTEz0.96g3_f6gUkKWrn9qK2YIWtCylh4II32F_GsNYk1ahIY_&page=", "唐末福惠写卷；著录把手记、手镜记、分门记与法成讲经联系起来。"),
    ("idp", "国际敦煌项目·法成译本与智惠山听讲题记", "https://idp.bl.uk/references/Petersen_1998/", "OA 102-MS-12 的第一卷的朱书题记载大中九年三月十五日智惠山随学听。"),
    ("transmission", "释理扬·敦煌藏文写卷P.T.705考释", "https://www.fuyan.org.tw/download/journal/seminer/1050925-4.pdf#page=9", "整理法成讲经时段异说与弟子法镜、悟真后来讲经的材料，另辨P.T.705的归属。"),
    ("fragments", "全国哲学社会科学工作办公室·张涌泉论敦煌文献缀合", "https://www.nopss.gov.cn/BIG5/n1/2023/0104/c448883-32599638.html", "研究者辨析法成与玄奘异译，说明跨收藏机构辨认写本与缀合的方法。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


xuan, yi, ling, bai, deyu, zi, ye, shen, liu, bi, cui, gui, hong, rang, zheng, pei, du_cong = (
    "t_xuanzong_late", "t_yizong", "t_linghutao_tang", "t_baiminzhong", "t_lideyu", "t_xiahouzi",
    "t_xiaoye_tang", "t_cuishenzhi", "t_liuzhuan_tang", "t_bixian_tang", "t_cuixuan_tang",
    "t_zhangyichao", "t_hongbian_dunhuang", "t_lijingrang", "t_zheng_xiaoming", "t_peixiu_tang", "t_ducong_tang",
)
prince, jiang, du, wang, qiu, fa, chao = (
    "t_lizi_kui", "t_jiangshen_tang", "t_dushenquan", "t_wangshi_late", "t_qiufu_tang",
    "t_facheng_dunhuang", "t_chao_yuanzhao",
)
profiles = [
    (prince, "李滋", "宣宗之子，受封夔王", "宣宗晚年一度属意的皇子。859年即位的是其兄郓王李温；李滋到咸通四年才去世，列传与墓志著录可对照。", "princes chron new zhi", "夔王李滋为何没有成为储君"),
    (jiang, "蒋伸", "史馆修撰出身，宣宗、懿宗两朝宰相", "字大直。先任史馆修撰，后入翰林、判户部。宣宗末入相，懿宗即位后仍知政事，后出镇河中。", "jiang chron ann after", "蒋伸如何从史馆进入两朝政事堂"),
    (du, "杜审权", "曾主礼部贡举，宣懿之际进入中枢", "字殷衡。由地方幕府历中书舍人、礼部贡举和陕虢观察，其入相月年须对读本纪与列传。", "du chron ann after new", "杜审权的贡举、入相与浙西转饷"),
    (wang, "王式", "先任安南都护，后任浙东观察使", "在安南有恢复上供、重通使者的记载。咸通初受命接掌浙东，曾令县仓赈济贫乏。", "chron next after new wang_study", "王式在安南和浙东接手了哪些事务"),
    (qiu, "裘甫", "大中末至咸通初在浙东聚众", "编年作裘甫，两唐书相关条目作仇甫。其众由象山、剡县一带扩大，后被王式所部擒送京师。", "chron next after new", "裘甫起事如何波及浙东州县"),
    (chao, "晁氏", "懿宗与万寿公主的生母", "早年入宣宗王邸，宣宗即位后为美人。大中年间身故获赠昭容，懿宗即位以后追尊为元昭皇太后。", "women after new chron", "晁氏如何由王邸旧人被追尊为元昭皇太后"),
    (fa, "法成", "河西讲经、译经僧", "生活于吐蕃统治河西至归义军初期，通晓梵、汉、藏文。敦煌保存其译本及听讲者的分门记、手记。", "lecture notes idp fragments", "法成的敦煌讲席怎样留下几种写本"),
]
for pid, name, call, summary, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=xuan if pid == prince else None,
        dynasty="tang", era="晚唐", kind="人物", temple="", reign="", sources=sources(keys))
    article = put("articles", pid, title=title, dek=summary, sources=sources(keys))
    article.setdefault("sections", [])


succession, reign_title, tomb_guide, treasury, workshops, handoff, zhedong, relief, southern, scholar, appointments = [
    eid("obj_" + key) for key in ("succession", "reign_title", "tomb", "treasury", "workshops",
                                 "handoff", "zhedong", "relief", "southern", "scholar", "appointments")
]
guides = [
    (succession, "李温怎样从郓王走到柩前即位", "监国、受位与储位异记", [xuan, yi, prince, ling, chao], "doc.text", "after new chron ann princes", [
        ("宣宗在位末年为何仍未正式立储", "李温是宣宗长子，封郓王。编年和《新唐书》又记宣宗属意夔王李滋，长幼与君意之间未能早定。本纪写到宣宗病重以后才正式出现立太子监国的公开诏令。"),
        ("同一个八月有两道节点", "《旧唐书》懿宗纪把立太子、监国与改名漼系在大中十三年八月初七，将柩前即位系于十三日。监国是代理军国事务，即位是继承皇位。分开读可知新旧两朝怎样交接。"),
        ("禁中传令为何留下两种裁断", "《新唐书》说王宗实等矫诏立郓王，《资治通鉴》则记王宗实反过来指责王归长等矫诏。两书对即位日干支也不同。公开结果可以确认，临终私命和谁改动诏书需保留各书记法。"),
    ]),
    (reign_title, "懿宗即位以后，为何还有大中纪年", "859年受位与860年十一月改元", [xuan, yi], "doc.text", "ann after new next", [
        ("即位当年还在大中十三年", "859年八月，郓王李漼继位，九月又追尊生母晁氏。两件事都在大中十三年。皇帝的年序从即位开始，正式颁行年号另有礼仪和日期。"),
        ("书里的咸通元年包含二月", "《旧唐书》宣宗纪把葬贞陵写成大中十四年二月；懿宗纪已把同一年的全段放在咸通元年之下。编年和《新唐书》也把贞陵葬事列在860年二月。年号写法有异，葬事仍在同一年。"),
        ("改元诏到十一月才出现", "旧纪记十一月郊庙礼毕御丹凤门，随后大赦、改元；编年记郊祭圆丘后赦、改元。史书用新年号统摄这一年早先月份，和改元命令的颁行时间可以同时保留。"),
    ]),
    (tomb_guide, "从仲山南麓读宣宗贞陵", "葬期、陵园门阙与残存石刻", [xuan, yi], "building.columns", "tomb stele ann after new", [
        ("去世和安葬分别是哪一年", "宣宗于大中十三年八月去世，次年二月葬贞陵。《旧唐书》宣宗纪和懿宗纪分别用大中十四年、咸通元年记葬期，都指860年。贞陵的命名不意味着去世当月已经下葬。"),
        ("因山为陵如何识读", "《陕西省志·建设志》记陵在泾阳崔黄村仲山南麓，陵园四门外见成对土阙，并记录华表、翼马等地面石刻。山体、门阙与置石是此前调查可以辨认的部分。"),
        ("华表上哪些细节得以保存", "数字唐陵项目用形制比较贞陵、端陵等陵的华表，可见八棱柱身及线刻蔓草纹。现存、残损和旧志著录应分别核查。此处依据地面材料释读，地下空间尚无足够依据作细部复原。"),
    ]),
    (treasury, "藩镇库有余钱，朝廷为什么仍要问来路", "张潜奏议、衣粮与税外征派", [xuan, yi, cui, jiang], "doc.text", "chron next", [
        ("交任为何要报仓库盈余", "张潜说藩府更换长官时会上报仓库所存，朝廷把羡余多寡当作考绩的一项依据。应缴、应发与账上结余分属不同栏目，余额多只能先回答交任时库里还剩多少。"),
        ("他担心谁承担了多出来的数", "张潜问，若不超征、不减将士衣粮，盈余从何而来。他主张不加赋、不减军粮，以节宴游和省浮费所得者方可奖励。朝廷嘉纳其言，具体地方是否照办还需别证。"),
        ("两年后薛调又从逃户提出问题", "咸通元年薛调说各地征敛无度，流入聚众的有许多逃户，请禁州县税外科率并令长吏察办。两道奏议内容相接，当事人不同，能看到征派与地方秩序的关系。"),
    ]),
    (workshops, "法成讲席留下经文、分门记和手记", "敦煌写卷的朱书题记与听讲笔记", [fa, gui, hong], "doc.text", "lecture idp notes fragments", [
        ("经卷为何记有听讲的日子", "国际敦煌项目所录OA 102-MS-12的《瑜伽师地论》卷一有朱书题记，记大中九年三月十五日智惠山随学听。带经赴讲的时间可核，题记并没有写法成在这一天翻译了整部论书。"),
        ("分门记和手记各读什么", "研究将写本归为经文、分门记和手记。分门记着重分科，展开论书结构；手记多是随讲解释与问答内容。对读这些卷页，可复原僧人预抄经文、读诵和解释的若干环节。"),
        ("同一论书也有两种汉译", "《瑜伽师地论》通行汉译可见玄奘本，敦煌还存法成异译残本。题记可辨抄者和讲者，正文可核译本关系。馆藏中的不同卷次与不同文字需要逐卷分辨。"),
    ]),
    (handoff, "858年的南方军镇为何接连换帅", "岭南、湖南、宣歙与江西各有处置", [xuan, cui, wang], "doc.text", "ann chron compare", [
        ("数地接连告乱", "大中十二年编年先写岭南都将囚杨发，随后有湖南逐韩悰、江西逐郑宪、宣州逐郑薰。发生地点、月份及本地当事人不同，可按方镇分别对照，不宜归结为一次跨道的共同起事。"),
        ("诏命亦会被封还", "岭南更帅时，编年记给事中萧倣封还李燧的任命制书，此后另以李承勋出镇。编者《考异》说明这段的编年推定依据。地方发生军乱、朝廷择帅和制书被封还，各有记载。"),
        ("宣州与江西的继任由各道协作", "崔铉本镇淮南，又兼宣歙并奏告宣州处置结果；江西任韦宙为观察使，年底报洪州平。编年叙事详于任命，旧纪又有康全大、毛合等异名，分条保留。"),
    ]),
    (zhedong, "裘甫起事之后，浙东怎样换帅与安民", "859年末象山、860年剡县与越州", [yi, qiu, wang, zi], "doc.text", "chron next after new", [
        ("前后两年发生在哪些地方", "大中十三年十二月，编年写裘甫攻取象山，局势扩至剡县。次年正月裘甫入剡县后开库募人，州县文书与编年所载兵数不宜等同人口统计。两唐书也有仇甫一名。"),
        ("赴任与实际交政有时间差", "郑祗德先向邻道请援，夏侯孜后荐前安南都护王式。编年接记三月王式入对、四月到越州交政，任命和接办当地事务是两个步骤。"),
        ("裘甫被擒与京师处置还隔一段", "编年载裘甫六月被擒，八月至长安处置；新纪也列八月。旧纪把王式平浙东概记于二月条下。三种时间可分别对照，不以平定一词替代各项经过。"),
    ]),
    (relief, "战时县仓怎样同时关系到军粮和民食", "徐泗水灾、浙东开仓与禁止额外科率", [xuan, yi, wang, qiu], "doc.text", "chron next earlier", [
        ("徐泗大水后的数字是什么", "大中十二年编年记河南、河北与淮南发生水灾，徐、泗特别严重，称数万家受淹。这是传世记事中的量级，找不到逐州逐户清册时，应留其奏报性质。"),
        ("王式为什么主张给贫户粮食", "浙东军费和军粮吃紧，王式到任却令诸县开仓赈贫。编年记其解释，饥民得到口粮便可减少走投无路者。此为主事者自己的理由，实际开仓数量和受助各县未一一列出。"),
        ("税外科率与饥民处境", "薛调随后请禁税外征派，指出地方加征与居民逃散有关。要看一地百姓如何受影响，仓廪、征派和安置是三类材料。855年的差科簿则属于此前对常规差役的规定。"),
    ]),
    (southern, "安南与南诏的关系为何在两朝之间转紧", "王式到任、告哀使节与播州", [xuan, yi, wang, du_cong], "doc.text", "ann chron compare next new nanzhao", [
        ("安南的边地供给先有问题", "编年把罢林西原防冬兵、边地归附改变和858年安南受扰连在一起。《考异》引《蛮书》说罢戍发生更早，亦辨旧纪所指进攻一方。史料对军镇失序的解释有差异。"),
        ("同一时期两边都有丧事", "宣宗身故后唐遣告哀使，南诏丰祐也已去世，酋龙继位。编年写告哀、吊祭和新王册礼没有接上。史书还记成都接待入贡人员和在蜀学习者的开支此前已经使双方争执。"),
        ("播州与交趾不能并成一次失守", "859年新纪载南诏攻陷播州，编年记酋龙自行建号；860年李鄠复取播州，年末交趾又受攻而失。两地所在与前后控制者不同，安南之后的求援应接着次年读。"),
    ]),
    (scholar, "后朝怎样重审李德裕的旧处置", "刘邺上言与860年复官赠官", [xuan, yi, deyu], "doc.text", "next after ann", [
        ("宣宗初的数次贬任", "会昌时李德裕参与军政，宣宗即位后先后改任地方及分司机关，覆按吴湘案后再贬，最终卒于崖州。每次迁谪可循任命条核对，身后复官并未抹掉这些任职事实。"),
        ("懿宗朝的奏议具体请求什么", "咸通元年九月刘邺上言其家在贬逐后的处境，又称李德裕父子任相有成效，请身后予以荣典。编年十月载复太子少保、卫国公，赠左仆射。"),
        ("复官与案件复查有哪些边界", "本条有依奏追复官爵的记载，未见逐条翻案的判词。它能反映新朝对前朝大臣的重新评价，若要判断原案各方责任，还须看先前的覆按、奏章和列传。"),
    ]),
    (appointments, "两朝交替时，宰相日期为何在史书中不齐", "蒋伸、杜审权与兼任差遣", [xuan, yi, jiang, du, ling, bai], "doc.text", "chron ann after new jiang du", [
        ("蒋伸在宣宗朝何时议政", "编年大中十二年十二月载蒋伸入相，旧纪十三年四月又载翰林学士承旨、兵部侍郎蒋伸同平章事。两条以不同官衔写入，保留各自月年，不把四月写成无异记的初任。"),
        ("杜审权在新朝官职怎样写", "编年与新纪在859年十二月载杜审权入相，旧纪把该月写为出镇河中，至860年二月另列召任、入相。本传又系于咸通三年。几套材料可按任命、实任和官衔原文分别查。"),
        ("留任与出镇也在这个冬天发生", "令狐绹在宣宗末摄冢宰，懿宗初仍知政事，此后出镇河中；编年还载白敏中由荆南回到中枢。职衔暂留和继续在京处置政务各有不同。"),
    ]),
]
for oid, title, subtitle, people, symbol, keys, sections in guides:
    put("objects", oid, title=title, subtitle=subtitle, people=people, symbol=symbol, image=None,
        dynasties=["tang"], body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note="", hasReadingSections=True, sources=sources(keys))


def event(key, owner, year, month, category, title, body, impact, keys, roles, *objects):
    identifier = eid(key)
    era = {855: "大中九年", 858: "大中十二年", 859: "大中十三年", 860: "咸通元年", 863: "咸通四年"}[year]
    roles = {owner: "在位时事", **roles}
    put("events", identifier, year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=list(objects), sources=sources(keys))
    extend(tables["reignContexts"][owner], "events", [identifier])

event("listen_lecture", xuan, 855, "三月15日", "文化", "智惠山在经卷记下随学听讲",
      "国际敦煌项目所录OA 102-MS-12有朱书题记，记大中九年三月十五日智惠山随学听。卷中所存首卷文字被目录认作法成所译。",
      "写本把一位听讲者、经文和日期放在一起，可与不同馆藏的分门记、手记对读。", "idp lecture notes", {fa: "译本相关的敦煌讲经僧"}, workshops)
event("wang_annam", xuan, 858, "正月", "军事", "王式由康王傅出任安南都护",
      "编年大中十二年正月载王式由康王傅、分司改任安南都护、经略使。他到任后参与重新整理地方事务。",
      "此时已见边地侵扰和旧戍调整。王式咸通初再赴浙东，不能把两次任职合并。", "chron compare", {wang: "出任安南都护"}, southern)
event("liu_chancellor", xuan, 858, "正月", "政治", "刘瑑由判度支进同平章事",
      "编年载刘瑑由河东召入，任户部侍郎判度支，正月进同平章事。他与崔慎由又就官员取舍如何评议。",
      "刘瑑早年所辑大中法书属另一阶段；财赋差遣、议政和选官意见可查当时官职与奏对。", "chron lit", {liu: "进同平章事", shen: "同列宰臣"}, appointments, "v295_obj_law")
event("xuanyuan_arrives", xuan, 858, "正月前后", "文化", "轩辕集到长安，宣宗问养生之道",
      "编年载宣宗遣人迎罗浮山轩辕集，后来召问长生；答语以节欲崇德为先，又记轩辕集坚请返山。",
      "年初的问答和几个月后还山是编年叙事的两段。这些问答可见当时的观念，不能当作药物疗效记录。", "chron compare official", {}, succession)
event("ling_rites", xuan, 858, "二月", "文化", "罢公卿朝拜光陵与忌日赴陵行香",
      "编年记朝廷停止公卿到穆宗光陵朝拜和忌日行香，并把供奉宫人移往诸陵。",
      "朝拜与日常供奉各有执行人。陵寝礼节的调整没有取消陵号，也不能据此判断地面石刻发生变化。", "chron compare", {}, tomb_guide)
event("shen_east", xuan, 858, "二月", "政治", "崔慎由离相位出任东川节度使",
      "编年二月载崔慎由改镇东川。关于离相，传记有同列关系，《唐阙史》系统有赦礼、立储的奏对。",
      "《考异》保存各家叙事。出镇可核，促成这次任命的单一原因仍不能由其中一条独断。", "chron compare shen", {shen: "转任梓州、东川", yi: "当时仍是郓王", ling: "参与赦礼奏对"}, appointments, succession)
event("bohai_change", xuan, 858, "二月", "政治", "渤海王大彝震去世，弟大虔晃继立",
      "编年在大中十二年二月载渤海王大彝震卒，大虔晃继立。",
      "官书给出渤海王位承接，与次年唐朝自身皇位交接可各循纪年对读。", "chron", {}, appointments)
event("lingnan_start", xuan, 858, "四月", "军事", "岭南都将作乱，囚节度使杨发",
      "编年载都将王令寰作乱，杨发被囚。次月朝廷重新议岭南节度使人选。",
      "囚帅和朝廷改派不是同一日。后续是否受命赴镇，还会受到给事中封驳。", "chron compare", {}, handoff)
event("zi_chancellor", xuan, 858, "四至五月", "政治", "盐铁转运使夏侯孜受命入相",
      "编年将授夏侯孜同平章事列于四月，本纪列五月；两书均记他以兵部侍郎、盐铁转运使任之。",
      "保留授职月次不同。旧传重点另记懿宗即位后以本官继续知政事。", "chron ann zi", {zi: "领转运时获授相职"}, appointments, treasury)
event("liu_dies", xuan, 858, "五月", "政治", "刘瑑在相位去世",
      "编年五月记工部尚书、同平章事刘瑑去世，并说病重仍有手疏。",
      "刘瑑早年的刑法汇编和晚年宰相任事来源不同，从任官可对读两段仕历。", "chron lit", {liu: "在相位去世"}, appointments, "v295_obj_law")
event("li_sui_review", xuan, 858, "五月", "政治", "萧倣封还制书，岭南改遣李承勋",
      "编年载李燧原拟领岭南，给事中萧倣封还制书，此后用李承勋。《考异》交代这段放在五月的依据。",
      "朝廷已准备传命，仍可因封还而改议。史书所记出镇者与原拟人选可分别核对。", "chron compare", {}, handoff, "v296_obj_court")
event("hunan_shuai", xuan, 858, "五月", "军事", "湖南军逐观察使韩悰",
      "编年记湖南都将石载顺等逐观察使韩悰。史家把起事与主帅待将士失礼相联。",
      "湖南与岭南同月有事，所属军镇与人物不同。后来朝廷遣山南东道兵处理湖南。", "chron", {}, handoff, treasury)
event("jiangxi_shuai", xuan, 858, "六月", "军事", "江西都将逐观察使郑宪",
      "编年六月记江西都将毛鹤逐观察使郑宪；旧纪写毛合，并将攻掠与宣州事合列八月。",
      "可依编年接读年底韦宙的奏报。人物异名和事件月份保留各书记法。", "chron ann", {}, handoff)
event("southern_border", xuan, 858, "六月", "军事", "安南告边事，官书所记来兵有异",
      "旧纪六月称南蛮攻安南府，编年结合早年的罢戍、部落关系与南诏侵境解释形势。《考异》还辨旧纪与《蛮书》的叙述。",
      "边户归附、军食与州府受扰需要分别核对，不能把所有前事都写成发生在六月。", "ann chron compare", {wang: "当时任安南都护"}, southern)
event("xuanzhou_shuai", xuan, 858, "七月", "军事", "宣州军逐郑薰，郑薰奔淮南",
      "编年七月记宣州都将康全泰逐观察使郑薰，郑薰奔扬州。旧纪同类条目写康全大。",
      "随后崔铉由淮南兼管宣歙，温璋率先受团练差遣。编年保留本地与邻道处置的先后。", "chron ann", {cui: "时镇淮南，随后兼宣歙"}, handoff)
event("surplus_plea", xuan, 858, "七月", "经济", "张潜请奖节支的羡余，勿以加征减饷邀功",
      "张潜指出藩府交任时常报库中羡余，担心其中有加重税敛、削减衣粮所得。建议从节宴游、省浮费求余，宣宗采纳。",
      "账面有余只说明留存的钱物，不能单凭结余评价交任者；还要看军民所负担和该发款物。", "chron", {}, treasury, "v296_obj_finance")
event("wang_tribute", xuan, 858, "七月前后", "经济", "编年记王式恢复安南上供并重通使者",
      "编年叙安南经历饥乱后长期未上供，王式任内恢复贡赋、犒军，又同占城、真腊恢复使节往来。",
      "这段是史书概述任内治理，所叙事项未逐一列月日。上供、军粮和使节各有事务。", "chron compare", {wang: "安南都护任内恢复贡赋"}, southern, treasury)
event("flood_xusi", xuan, 858, "八月前后", "社会", "河南、河北和淮南水灾，徐泗尤重",
      "编年在八月条附近记河南北、淮南大水，徐州、泗州一带有数万家被淹之说。",
      "数万家是史书记下的量级。缺少逐户册籍时，流亡与受灾数量只能依来源范围陈述。", "chron compare", {}, relief)
event("cui_dual", xuan, 858, "八月", "政治", "崔铉兼宣歙观察使，温璋任团练使",
      "编年记淮南节度使崔铉奏已出兵应对宣州事；八月加兼宣歙观察使，并以温璋为团练使。",
      "同一时段有兼管与当地新差遣，局势缓和后崔铉辞兼，温璋另获观察使任命。", "chron cui", {cui: "淮南兼宣歙"}, handoff)
event("prefect_audience", xuan, 858, "十月前后", "政治", "编年载刺史迁调须先到京面察",
      "史书叙宣宗想在刺史任命前面询其施政。又载令狐绹所拟官员曾便道赴任，成为执行争论。",
      "皇帝所定程序与个别任命怎样办理可以分读。编年未逐县留下受询人数。", "chron compare", {ling: "参与拟任及解释便道赴任"}, "v296_obj_atlas", appointments)
event("wen_takes", xuan, 858, "十一月", "政治", "崔铉辞兼宣歙，温璋任观察使",
      "编年记宣州事已处理，崔铉请辞兼职，十一月授温璋宣歙观察使。",
      "温璋先有团练使、后有观察使的任命。地方应急差遣和正式接任要逐月读。", "chron cui", {cui: "辞宣歙兼任"}, handoff)
event("jiang_appointments", xuan, 858, "十二月", "政治", "编年记蒋伸论官赏后拜相",
      "蒋伸以兵部侍郎、判户部事向宣宗谈官爵授予过易。编年十二月载任同平章事。",
      "《旧唐书》次年四月又以不同官衔记同平章事。本条的十二月以编年为据。", "chron ann jiang", {jiang: "面陈官赏并获相命"}, appointments)
event("jiangxi_end", xuan, 858, "十二月", "军事", "韦宙奏洪州恢复控制",
      "宣宗任韦宙为江西观察使后，编年十二月载其奏洪州告平。旧纪另记攻掠与发兵。",
      "一个是先前军逐观察使，后来另有接任与告成。官书的军事结果不能代替地方居民损失资料。", "chron ann", {}, handoff, relief)
event("du_hubu", xuan, 859, "正月", "经济", "杜审权由陕虢入判户部",
      "《旧唐书》宣宗纪在大中十三年正月载陕虢观察使杜审权入为户部侍郎、判户部事。",
      "这一职务不同于此前负责贡举和其后拜相。《旧唐书》与编年对后者也有不同写法。", "ann du", {du: "由地方入判户部"}, appointments, "v296_obj_finance")
event("datong_jurisdiction", xuan, 859, "三月", "军事", "云、蔚、朔三州改隶大同军",
      "编年三月记河东所领云、蔚、朔三州改隶大同军。",
      "此条能查行政与军政隶属发生变化，并未说明各州人口、府库同日迁移。", "chron", {}, "v296_obj_atlas", handoff)
event("ye_removed", xuan, 859, "三月", "政治", "旧纪载萧邺罢知政事，守吏部尚书",
      "旧纪大中十三年三月列宰相萧邺罢知政事。懿宗纪十月又列其依前知政事，编年十一月出荆南。",
      "同年出现罢与仍知政事两类文字，可逐条对读，缺少明确材料时不强定复相的月日。", "ann after chron ye", {ye: "本纪记去知政事"}, appointments)
event("jiang_ann", xuan, 859, "四月", "政治", "旧纪载蒋伸以翰林承旨、兵部侍郎入相",
      "宣宗纪在四月以蒋伸本官同平章事，编年则已见前一年十二月拜相。",
      "史书还有其后解除判户部、升中书侍郎的叙述，须分别核官衔与实际职掌。", "ann chron jiang", {jiang: "旧纪记获授相命者"}, appointments)
event("emperor_ailing", xuan, 859, "五月起", "社会", "宣宗患病，逾月不能临朝",
      "旧纪说宣宗五月不豫，逾月未视朝。编年又载服药后背疽与晚年病情。",
      "病发与服药的联系属于史书叙事，缺少可独立核查的诊疗案，病因不作医学定论。", "ann chron", {yi: "当时仍是郓王", prince: "当时仍是夔王"}, succession)
event("reserve_dilemma", xuan, 859, "夏秋之间", "政治", "宣宗晚年迟未正式建储",
      "编年于大中十三年记郓王李温为长子，而宣宗爱夔王李滋，因长幼之序迟未正式建东宫。",
      "史书所叙君意与公开册立分开核查。八月病中最后几道传令仍有不同版本。", "chron new princes", {prince: "编年与新纪记宣宗曾属意", yi: "当时封郓王，宣宗长子"}, succession)
event("death_xuan", xuan, 859, "八月7日", "政治", "宣宗在大明宫去世",
      "旧纪载大中十三年八月七日宣宗崩于大明宫，并在同日叙立太子诏。编年所列诏令、冢宰和继位的日次与本纪有异。",
      "亡日、监国和宫中重新分配权力相接，安葬则发生于次年二月。", "ann after chron new", {yi: "随后监国、即位", prince: "储位争议中的夔王", ling: "随后摄冢宰"}, succession, tomb_guide)
event("regent", yi, 859, "八月7日", "政治", "郓王李温立为皇太子监国，改名李漼",
      "据《旧唐书》懿宗本纪，八月七日宣遗诏立郓王为皇太子、监国，改名为漼。《资治通鉴》记权理军国政事。",
      "此时记的是监国，旧纪另列八月十三日柩前即位。两唐书与编年的日次及对内廷传令的说法有异。", "after ann chron new", {xuan: "去世后宣遗诏", prince: "未被公开立为储君"}, succession, reign_title)
event("enthronement", yi, 859, "八月13日", "政治", "旧纪载李漼在宣宗柩前即位",
      "《旧唐书》懿宗纪系在八月十三日。《新唐书》写癸巳，《资治通鉴》写丙申。三书都记李漼即皇帝位。",
      "本条日号沿用旧纪，其他两种干支同时列出。即位仍在859年，正式改元另在860年。", "after new chron", {xuan: "前任皇帝、李漼生父", prince: "兄长承继皇位", ling: "在交接时摄冢宰"}, succession, reign_title)
event("two_empresses", yi, 859, "八至九月", "社会", "郑太后尊为太皇太后，晁氏被追尊",
      "编年记八月尊皇太后为太皇太后，所指宣宗生母郑氏；九月又追尊懿宗生母晁昭容为元昭皇太后。",
      "一位是祖母受尊号，一位是生母身后受尊。两道礼命分别连接两代皇帝的母系。", "chron after new", {zheng: "宣宗生母，获尊太皇太后", chao: "懿宗生母，身后追尊"}, succession)
event("ministers_continue", yi, 859, "十月", "政治", "懿宗初令原宰臣依前知政事",
      "旧纪记令狐绹、萧邺、夏侯孜、蒋伸等加改官衔，明确依前知政事，又见若干方镇调动。",
      "皇位承接时宰臣仍有留任；随后去留各不相同，不能一概写成新君即位当天全数换相。", "after chron new", {ling: "初仍辅政", ye: "仍有旧纪任职记载", zi: "依前知政事", jiang: "依前知政事"}, appointments)
event("ye_leaves", yi, 859, "十一月", "政治", "萧邺带同平章事出领荆南",
      "编年十一月载萧邺出镇荆南，仍带同平章事。《新唐书》在同月用罢字记离开中枢。",
      "带相衔到外镇与在京主持议政应分读。两种叙述可分别理解其官衔和所在。", "chron new ye", {ye: "由中枢出任荆南"}, appointments)
event("du_new_record", yi, 859, "十二月", "政治", "编年与新纪载杜审权入相",
      "编年及新纪十二月记翰林学士承旨、兵部侍郎杜审权同平章事。旧纪同月却记任河中，至次年二月另列入相。",
      "保留三个材料的记录差异。判户部、入翰林、出镇和同平章事，属于可以分别查验的职衔。", "chron new after du", {du: "新纪与编年所载新宰相"}, appointments)
event("bai_returns", yi, 859, "十二月", "政治", "令狐绹出河中，白敏中由荆南回朝",
      "编年十二月载令狐绹带相衔出河中，白敏中转司徒兼门下侍郎、同平章事。旧纪将令狐绹出镇列于次年二月。",
      "皇位交接至新朝任命相隔数月。编年与本纪提供不同系月。", "chron new after", {ling: "出领河中", bai: "回朝知政事"}, appointments)
event("xiangshan", yi, 859, "十二月", "军事", "裘甫聚众攻入象山，浙东州县告急",
      "编年在大中十三年十二月记裘甫攻象山、逼近剡县。浙东观察使郑祗德遣兵并请求别州协作。",
      "此处是起事蔓延的早段。次年正月裘甫入剡县与朝廷换帅见于另卷。", "chron next new", {qiu: "聚众攻象山"}, zhedong, "v296_obj_circuits")
event("nanzhao_court", yi, 859, "", "政治", "南诏丰祐去世、酋龙继立，唐廷未行新册礼",
      "编年叙唐使来告宣宗之丧时丰祐也已去世，酋龙认为未得吊祭；唐廷又以对方未报丧及名讳等为由未行册礼。",
      "告哀、吊祭与授册没有衔接，史书保留两方争执。播州的军事变化另见同年条。", "chron new nanzhao", {xuan: "其死讯为告哀使出行缘由"}, southern)
event("bozhou_taken", yi, 859, "", "军事", "新纪载南诏攻陷播州",
      "新纪在大中末纪年下记南诏兵陷播州。编年把这件事接在南诏酋龙自行建号之后。",
      "播州与安南交趾为两地。次年李鄠复取播州，而交趾年末又失守。", "chron new next", {}, southern)
event("shan_entered", yi, 860, "正月", "军事", "裘甫进入剡县，开库募众",
      "编年正月记裘甫入剡县，开府库与募众。新纪同年以仇甫记起事。",
      "起事者所获物资、聚众数和波及州县并不等同。规模数据宜保留史书语境。", "next new", {qiu: "进入剡县、扩充其众"}, zhedong)
event("zhenling_burial", yi, 860, "二月", "文化", "唐宣宗葬于泾阳仲山贞陵",
      "旧纪宣宗纪称大中十四年二月葬贞陵，懿宗纪记于咸通元年二月；新纪与编年均以二月丙申记葬。",
      "两套年号指公元860年。今日地面可读门阙与石刻遗存，陵址和葬日各见不同材料。", "ann after new next tomb stele", {xuan: "贞陵墓主"}, tomb_guide, reign_title)
event("du_old_record", yi, 860, "二月", "政治", "旧纪载杜审权自河中召入并获相衔",
      "旧纪咸通元年二月记杜审权由河中节度使入为兵部侍郎、判度支，寻以本官同平章事。",
      "与新纪、编年859年冬授相不同，此处保留旧纪的调任经过和月次。", "after new chron du", {du: "旧纪所载由河中还朝的新宰相"}, appointments)
event("wang_zhe", yi, 860, "二至三月", "军事", "夏侯孜荐王式接掌浙东",
      "编年载郑祗德告急、向邻道请援，朝廷议更帅，夏侯孜荐前安南都护王式，三月乃有王式入对。",
      "新纪将起事和任命并书正月。任命、京中面见和赴越州交政有前后，应分别查读。", "next new", {wang: "获任浙东观察使", zi: "荐王式赴浙东", qiu: "其起事后朝廷改派主帅"}, zhedong, southern)
event("open_granaries", yi, 860, "四月", "经济", "王式到越州交政，命诸县开仓赈贫",
      "编年记王式四月到任，命诸县开仓。有人忧虑军粮，他仍令赈济，并在事后就饥民为何需要口粮作解释。",
      "和宣宗朝常平义仓核实灾户之法相接读，可以看到战时打开县仓的个案。编年未列放粮总数。", "next earlier", {wang: "下令县仓赈济", qiu: "起事造成地方动荡"}, relief, "v295_obj_grain")
event("surtax", yi, 860, "五月", "经济", "薛调奏禁州县税外科率",
      "编年记薛调说征敛无度，逃户有转入聚众者，建议州县额外征派一律禁止，由长吏纠察，朝廷从之。",
      "薛调所说的比例是奏议估计。禁令内容可核，各县后来执行程度仍需其他材料。", "next", {}, treasury, relief, "v296_obj_labor")
event("qiu_captured", yi, 860, "六月", "军事", "裘甫在剡县一带被擒，随后押送京师",
      "编年六月记裘甫被擒后至越州，王式将裘甫送往长安。旧纪用二月条概记浙东平，新纪则列八月结案。",
      "被擒、押送与京市处置各是不同节点。对科率和赈济的讨论也不能因军事行动告一段落而省去。", "next after new", {qiu: "被擒送京", wang: "负责浙东军政"}, zhedong)
event("qiu_judgement", yi, 860, "八月", "政治", "编年载裘甫到长安东市受刑",
      "编年与新纪均记八月裘甫在京师被处置，编年又列王式及诸将获赏。",
      "六月浙东擒获和八月京师结案分别有记录。旧纪二月条的概述须与编年互相参看。", "next after new", {qiu: "官书作裘甫或仇甫", wang: "随后获加官", zi: "编年记曾支持供给需求"}, zhedong)
event("deyu_restored", yi, 860, "九至十月", "政治", "刘邺奏请褒恤李德裕，懿宗复官赠官",
      "编年九月载刘邺请褒恤贬逐后去世的李德裕，十月复其太子少保、卫国公，并赠左仆射。",
      "这一命令是身后复官赠官。吴湘覆按、逐步贬任可另在宣宗初年条目查读。", "next ann", {deyu: "去世后获复官、赠官"}, scholar)
event("bozhou_retake", yi, 860, "十月", "军事", "李鄠复取播州",
      "新纪十月载安南都护李鄠克播州，编年同月亦有恢复记录。859年此地曾被南诏占据。",
      "播州与安南府治所在交趾，不能因经手者同为安南都护而合写。", "new next", {}, southern)
event("bi_replaces", yi, 860, "十月", "政治", "旧相夏侯孜出镇，毕諴由判度支进同平章事",
      "编年记夏侯孜带平章事出领西川，户部尚书、判度支毕諴改礼部尚书并入相；新纪亦记相位更替。",
      "毕諴早年任邠宁、昭义、河东，这次由财计官入政事堂，可沿不同阶段查读。", "new next bi zi", {bi: "入相", zi: "出镇西川"}, appointments, "v296_obj_finance")
event("era_decree", yi, 860, "十一月", "文化", "懿宗郊祀后大赦，颁行咸通年号",
      "旧纪载十一月行郊庙礼，礼毕御丹凤门而赦、改元；编年同月记祀圆丘及改元。",
      "史书已经用咸通元年统摄这一年较早的记事。年首标题与下诏的十一月都应保留。", "after next", {}, reign_title)
event("jiaozhi_lost", yi, 860, "十二月", "军事", "交趾失守，安南都护李鄠奔武州",
      "编年十二月记地方力量与南诏军合而攻交趾，安南都护李鄠同监军退往武州。",
      "和十月复取播州是两处不同事件。此后唐廷另调邻道军与安南长官，进入下一阶段。", "next new", {}, southern)
event("prince_dies", yi, 863, "", "社会", "宗室传载夔王李滋去世",
      "《旧唐书·宣宗诸子》列夔王李滋在咸通四年去世。相关墓志著录还有奉敕撰者于琮。",
      "这条在859年交接数年后。争储叙事与他的去世时间应分别看。", "princes zhi", {prince: "旧纪宗室传记咸通四年卒"}, succession)

chapters = {
    prince: [
        ("会昌六年获封夔王", "《旧唐书》在宣宗诸子条下记李滋在会昌六年封夔王，封王在宣宗即位之年。太子和亲王的名位有别。郓王李温同是宣宗之子，后来进入储位的也是他。两人的公开名位可按获得爵号与立储的文书分时核对。诸王封号在宗室传中各有条目，也同后来能否监国无必然关系。", "princes prince_old after", "reserve_dilemma", [xuan, yi]),
        ("储位何以久未确定", "《新唐书》懿宗纪和《资治通鉴》都说宣宗喜欢夔王，有意让他继位。李温是长子，官书记载宣宗因长幼次序没有及早定储。现有材料留下史家所述的意向，还须同大中末公开的立太子和监国诏合读。", "chron new ann", "reserve_dilemma emperor_ailing", [xuan, yi]),
        ("病中传令哪些地方有异", "《新唐书》写宣宗病笃时将立夔王的事交付王归长、马公儒、王居方等，接着指王宗实方面矫诏。编年把王宗实入宫后指责另一方矫诏的说法也保存下来。双方是否持有可核真伪的文书，今日难以完整重建。", "new chron after", "death_xuan regent enthronement", [xuan, yi]),
        ("公开改名和即位属于李温", "旧纪在859年八月初七记郓王监国并改名李漼，十三日柩前即位。另两书对即位日干支有异。夔王在这两道公开制度中没有获得太子或皇帝的记录，读家族页时应当由父子、兄弟线索辨清两个名字。", "after new chron princes", "regent enthronement", [xuan, yi]),
        ("他何时在宗室传中去世", "《旧唐书》卷一百七十五列夔王滋卒于咸通四年。这是863年，距大中末储位争议已数年。因此可以把他的身后记载接在懿宗朝，而不会和当年内廷官员受处置的记录混同。关于死因，所据宗室条没有详述。", "princes chron zhi", "prince_dies", [xuan, yi]),
        ("墓志与本纪各能回答什么", "整理资料著录奉敕撰写的《唐故夔王墓志》，列志主李滋、撰者为驸马于琮。本纪重点在皇位交接，墓志是为身故宗室所作，记录人、爵与葬礼另有侧重。核对时宜看录文、撰者题署，并区分碑文称谓与官书所列排行。", "zhi princes chron", "prince_dies reserve_dilemma", [xuan, yi]),
    ],
    jiang: [
        ("蒋氏几代为何见于史馆", "蒋伸字大直，进士出身。《新唐书》将他附在蒋乂之后，并写蒋氏成员相继历任史馆，旧时称蒋氏日历。蒋伸由右补阙兼史馆修撰，后来兼知制诰。修纂前朝记载与撰写当朝命令是两类文职。传把他兼史馆修撰系于大中二年。他的兄弟蒋偕则在大中八年参与修撰《文宗实录》，两人的史馆履历可以分别查。", "jiang", "jiang_appointments @v295_wenzong_records", [xuan, 't_weiao']),
        ("幕府与财赋履历怎样衔接", "白敏中领邠宁时曾表荐蒋伸自副，蒋伸随后又在中央知户部侍郎。大中九年入翰林，后来为承旨、兵部侍郎并判户部。幕府经历、翰林近职和财计差遣不必相互排斥，年月宜随本传和官书对照。", "jiang chron official", "@v296_xiahou_accounts jiang_appointments", [xuan, bai]),
        ("为何在御前谈官赏过易", "编年和本传都记宣宗问政，蒋伸谈爵赏容易使人图侥幸。本传写皇帝反复召留与问话。它提供史家关于信任形成的叙述，不能凭这段对话恢复所有宰相人选的排序。任命仍应按两处有纪年的文字阅读。", "jiang chron", "jiang_appointments jiang_ann", [xuan, shen]),
        ("宣宗末两书如何写入相", "《资治通鉴》把蒋伸同平章事列在大中十二年十二月，称兵部侍郎、判户部。旧纪十三年四月以翰林承旨、兵部侍郎等不同衔记之。本传还记四月后解除户部并加中书侍郎，入相与罢兼差各有线索。", "chron ann jiang", "jiang_appointments jiang_ann", [xuan, du]),
        ("懿宗登极后缘何仍任中枢", "宣宗去世后，旧纪记蒋伸与令狐绹、萧邺、夏侯孜等继续知政事。本传另见兼刑部尚书、监修国史。改朝时并未同时更换全部宰辅。以史馆起步的蒋伸，再次以宰相身份领修国史，职衔已不同。", "after jiang new", "ministers_continue bai_returns", [yi, ling, zi]),
        ("出任河中后的相衔", "蒋伸后来出领河中，仍带同中书门下平章事。本传将之系咸通二年，编年在三年正月列其出镇，任月与年仍可分别引用。继历宣武、分司东都、任华州，最终获准致仕。地方任事与在京知政事各有阶段。本传称其卒后赠太尉，身后追赠与在河中实任的节度使也须分别读。", "next jiang", "ministers_continue", [yi, ye]),
    ],
    du: [
        ("杜氏家世之外怎样入仕", "杜审权字殷衡，京兆人。旧传载其父杜元绛，伯父杜元颖也曾入相。审权先登进士，任江西观察判官，再以书判拔萃入京任拾遗、补阙。进士、幕职、官员补选是先后的经历，不能用门第替代这些实际任命。", "du", "du_hubu du_new_record", [xuan, "t_duyuanying"]),
        ("从拟诏到主礼部贡举", "大中初他历司勋官，后知制诰、为中书舍人。旧纪大中十年九月命他知贡举。传又写次年取士三十人，很多后来显达。试官取得任命、举行考试和考生之后的仕历是三种材料，不能据后人名位倒推当年的选试标准。", "du official", "@v296_exam_review du_hubu", [xuan, rang]),
        ("陕虢赴户部做了什么转换", "他任礼部侍郎，继出领陕虢观察。《旧唐书》大中十三年正月载由陕虢入判户部。礼部贡举负责选举考试，陕虢所管是地方，户部又涉及财计。旧纪还在大中十一年九月另列他赴陕州的官衔，和此前任礼部侍郎、其后回朝判户部各有文字可查。", "du ann", "du_hubu", [xuan, zi]),
        ("入相条文为何前后相差数年", "编年和新纪859年十二月载杜审权入相，旧纪十二月却记河中，至次年二月写召还拜相。本传又记咸通三年。不同记载所列任职和时间应同时提供，分别确认首次相命、随后迁官或史传合叙，避免为求整齐定一日期。", "after chron new du", "du_new_record du_old_record", [yi, ling, bai]),
        ("罢相后为何又管浙西粮运", "列传写他后来离中枢赴镇海，治润州，领苏、杭、常等州。庞勋据徐、泗期间，他同令狐绹、崔铉等奉诏应对，传中强调浙西饷运相续。读府镇时，出兵与保证运送粮饷各有功用，也分别留下记录。", "du", "du_old_record @v43t_pangxun", [yi, ling, cui]),
        ("兼衔说明了哪种责任", "地方节度使可以带检校官或同平章事。杜审权的陕虢、河中、镇海履历要以驻地及实际差遣辨认，不宜把一切高位称号都当成在长安处理政务。由他曾监贡举、判户部和在浙西馈运，可以分读晚唐朝廷与方镇的协作。", "du chron after", "du_hubu du_old_record", [yi, jiang]),
    ],
    wang: [
        ("王氏家世与最早可核的任命", "传世王氏列传把王式列在王起名下。中央研究院历史语言研究所黄清连对比王播神道碑、王龟墓志等，指出父系记法有分歧。行迹上，编年可明确看到858年王式由康王傅、分司出任安南都护。", "wang wang_study chron", "wang_annam", [xuan, yi]),
        ("安南上供与地方事务如何恢复", "编年称安南饥乱相继，长期未上供，王式任内复行贡赋、给犒赏，又重通占城与真腊使节。材料保留的是在任政事的概述，具体数额与办理日期不能一概推算。安南边事与他后来赴浙东的任命分别有记录。", "chron compare", "wang_annam wang_tribute southern_border", [xuan, yi]),
        ("朝廷为什么让他到越州", "浙东告急，郑祗德向邻道请援。夏侯孜荐前安南都护王式，编年记三月他在朝议支援及其开销，四月至越州接印交政。任命、新主官抵达和接手城中具体事务之间相隔一段，可见诏命何时在地方落实。", "next new", "wang_zhe", [yi, zi, qiu]),
        ("开仓是否会减少军粮", "史书保存王式到任后命诸县开仓赈贫的故事。当地有人以军粮急为由不赞同。王式后来称给饥者以口粮，能减少居民因困窘走入聚众。理由属于主事者自述，所读文字未留下各县出粮和给付名单。", "next", "open_granaries surtax", [yi, qiu]),
        ("六月报告和八月结案各记什么", "编年记录六月擒获裘甫，随后由越州遣送长安；八月才在京师处置。旧纪把平浙东的结果概写在二月项下。将两个端点按编年分别列出，读者可同时核对地方接办、俘获、京师结案并非一事。编年在八月附录朝廷给王式的加官和诸将所获赏赐，以另一种记录呈现收尾。", "next after new", "qiu_captured qiu_judgement", [yi, qiu]),
        ("地方秩序的其他证据在哪里", "王式所涉安南与浙东，一处留下上供与通使，一处留下州县开仓与军务。朝廷在浙东事中又听薛调请禁税外科率，反映地方争议还有财政的一面。立场各异的奏报与史家转述可互看，民户实际负担仍要另查。", "chron next", "wang_tribute open_granaries surtax", [yi, zi]),
    ],
    qiu: [
        ("裘甫和仇甫为什么都是检索线索", "《资治通鉴》在大中末及咸通初多写裘甫，两唐书懿宗相关条目则写仇甫。名字异写对应同一场浙东起事。可分别核对时间、地点及浙东观察使的姓名；现有官书对其籍贯、职业和早年经历没有留下同样详细的材料。", "chron next after new", "xiangshan shan_entered", [yi, wang]),
        ("先见于象山，再进入剡县", "大中十三年末，官书写危及象山与明州一带、渐逼剡县。次年开春，又载裘甫入剡、开库招募。该地的遭遇同前几年李讷被逐之后的方镇变化各有前因，不能把855年的军乱直接写成裘甫起事的同一阶段。", "chron next earlier", "xiangshan shan_entered @v296_zhedong_mutiny", [yi, 't_line_tang']),
        ("何以有人聚集到其部下", "编年写开府库、募人，称有数千乃至数万之众，但这是史书所录量级。薛调另从征派、逃户角度解释居民处境，王式又从口粮着眼。参与者可能来自多处，应保留史料的说话人，不凭一条奏议归纳所有人的行动。", "next", "shan_entered surtax open_granaries", [yi, wang]),
        ("有年号和印名的记录意味着什么", "《资治通鉴》载裘甫称天下都知兵马使，另用罗平年号、天平印名。称号、年号和印名说明编年如何记其组织扩张，现存材料中并无可逐日对照的自立政权政令，不能直接按史书的数字重建所辖版图。", "next", "shan_entered", [yi, wang]),
        ("浙东地方官做了哪些处置", "郑祗德向邻道求援，夏侯孜荐王式，后来王式抵越州接事。编年在战争叙述中同时记县仓发粮和请求禁止额外科率。这些是不同人的任命、地方开仓及谏议，能显示一些进入战事叙述的居民生活问题。编年还提到越州有人准备舟船、裹粮拟避，记下普通住户在军报之间的另一种动向。", "next new", "wang_zhe open_granaries surtax", [yi, wang, zi]),
        ("何时被擒，何时在京结案", "编年在六月记裘甫被擒，由越州送京；八月记抵长安后被处置。新纪也列八月，旧纪则在二月一段概记平浙东。若想对照相关年份，可先把军报结语与有月日的经过分开，再看旧县、县仓和逃户的后续。", "next after new", "qiu_captured qiu_judgement", [yi, wang]),
    ],
    fa: [
        ("为什么称他为翻译僧和讲经僧", "法成活跃于吐蕃统治河西及归义军初期。研究据相关汉、藏文写本，称他通晓梵、汉、藏文。可以从译文核对语言交流，也能从听讲笔记读到他在沙州向僧众讲论。译著写成和寺中开讲两个环节证据不同。", "lecture fragments", "listen_lecture", [gui, hong]),
        ("朱书题记是哪位听众留下的", "国际敦煌项目目录著录OA 102-MS-12的《瑜伽师地论》卷一，卷首尾有卷题，并存朱书题记，记大中九年三月十五日智惠山随学听。目录把该经文辨为法成异译。题记的人名和日期，提供了观察听讲过程的线索。目录还指出，同一听众有一份同文抄本曾由僧人悟真收藏。", "idp lecture", "listen_lecture", [gui, hong]),
        ("经文可以先抄再带进讲席", "浙江大学学报论文将若干写本互相对读，认为听讲者有提前抄好经文再赴讲的做法，讲时依次读诵、解题、科分、解释。写本可见同一阶段的经文本与笔记，这些实际遗存帮助理解讲论活动不只发生在口头。", "lecture idp notes", "listen_lecture", [gui, hong]),
        ("分门记给结构，手记保留释义", "分门记将经论按讨论层次整理，帮助僧人辨明从哪一部转到哪一部；手记多保存具体词义和讲解。国家图书馆著录的福惠写卷提示抄录、讲授与以后传藏分别涉及不同人。题名相近的卷页也要逐卷查卷次。", "lecture notes", "listen_lecture", [gui, hong]),
        ("玄奘译本怎样参与对照", "同一种论书可有不同的汉译。国际敦煌项目把智惠山所抄本和玄奘译文相应处列作可对照的资料。张涌泉讨论敦煌残卷缀合时也区分两种译本。是否出自同一卷书，可比文字、保存部位、纸张和书写形态。", "idp fragments lecture", "listen_lecture", [gui, hong]),
        ("弟子后来是否继续讲论", "现代研究讨论了法成持续讲经的年份，有学者把较晚的记录系在859年，另有研究断至858年。法镜等人的后续讲经写卷还需按题记辨认。可以按文字判别谁讲、谁记录及何时誊写，不能因为内容近似就都题为法成亲笔。", "transmission lecture notes", "listen_lecture", [gui, hong]),
    ],
    chao: [
        ("从王邸到宣宗宫中", "《新唐书》后妃传说晁氏早年进入王邸，宣宗即位任她为美人。传中明确说其家世不详。旧纪能核她是懿宗生母，却未详载入邸的年龄、地点和亲属身份，读她的早年只可依据这一段有限文字。旧纪另给出懿宗生于太和七年十一月十四日、出生地为藩邸，所记是儿子的生辰。", "women after", "two_empresses", [xuan, yi]),
        ("谁把她的子女写入墓铭", "后妃传记晁氏生郓王李温和万寿公主，大中年间去世，赠昭容。朝廷命翰林学士萧寘撰铭，这一身后文书保留了子女身份的文字。亲缘可与懿宗本纪所记生母互核，公主的婚姻及郓王即位则各有其他史料。", "women after", "regent two_empresses", [yi, "t_wanshou_princess"]),
        ("郓王出阁为何影响身世议论", "后妃传写郓王居外而另几位皇子在内院，懿宗即位后有人议论排行。传文还记萧寘以此前所撰铭辞示外廷。铭辞内容在此由史家转述，仍可看见文臣怎样援母族和宗室文书回应继位议论。", "women after chron new", "reserve_dilemma regent enthronement", [yi, prince]),
        ("昭容和皇太后为何见于不同段", "晁氏身故后先赠昭容。旧纪大中十三年九月才记懿宗追尊生母为太后，谥元昭。后妃传将后来的追尊继续写到配享与亲属加官，还说按亲等授官。宗室礼制与外家获官均记在追尊之后。不能从太后称号倒推她在宣宗任内已在宫中有此地位。", "women after", "two_empresses", [xuan, yi]),
        ("郑氏与晁氏的尊号怎么区分", "同年宣宗生母郑氏受尊为太皇太后，懿宗生母晁氏身后受尊为皇太后。两道尊号各自有时间，亲缘也不同。郑氏是懿宗祖母，晁氏是生母；列传称孝明与元昭，依各自谥号可以在宗庙记载中辨认。", "after new chron women", "two_empresses", [yi, zheng]),
        ("庆陵与宣宗庙留下哪些名目", "后妃传记晁氏之主配享宣宗庙，另为她的陵寝称庆陵并置宫寝。庙中祭祀与陵园命名同出身后礼遇，各有用途。宣宗葬贞陵又有独立纪年。现仅循传世文献解释庆陵其名，相关遗址和内部形制仍须考古证据。", "women ann after", "two_empresses zhenling_burial", [xuan, yi]),
    ],
    xuan: [
        ("大中后期怎样评议地方的盈余", "858年南方多镇告乱，张潜称交任以羡余多为考绩，容易促使地方增敛、减军粮。他提议只有节减游宴和浮费所得才应奖励。此前县制差科簿、州检署轮差，后来懿宗朝又禁税外科率。三条议论可接起来读，效果仍各需地方证据。", "chron next earlier", "surplus_plea @v296_labor_register surtax", [cui, yi]),
        ("病重之后留下多少可核的传位材料", "宣宗多月不能视朝，史书又记未早议定长子与所爱皇子之间的名位。旧纪列公开宣遗诏日期，新纪和编年对宫中私命及矫诏各有交代。宣宗去世、郓王监国、改名、柩前即位可以分开读，不能由其中一书记叙独定全部细节。", "ann after new chron", "death_xuan regent enthronement", [yi, prince, ling]),
    ],
    yi: [
        ("从郓王李温到大中十三年即位", "懿宗为宣宗长子，本名温，受封郓王。依旧纪，859年八月七日立太子监国并改名漼，十三日柩前即位。另两书记日干支有异，且对内廷矫诏的归责不同。公开继位结果明确，临终命令需保留各书异记。", "after new chron", "regent enthronement two_empresses", [xuan, prince, chao]),
        ("即位、葬先帝和改元为什么跨年", "即位当年仍用大中。860年二月安葬宣宗，旧纪前后两卷分别称大中十四年和咸通元年。到十一月，旧纪才写郊礼后在丹凤门赦天下、改元。史书以咸通纪年统摄同一年的较早事目，不能据此把即位时日移到改元当天。", "ann after next new", "enthronement zhenling_burial era_decree", [xuan, ling]),
        ("早期浙东与南方为何分别读", "裘甫起事始于大中末，次年王式整顿地方、开县仓，薛调奏请禁税外征派。南诏与安南方面则有丰祐去世、告哀使争执、播州分合与交趾失守。两地同在新朝初期，影响地方秩序的因素并不一样。", "chron next new", "xiangshan open_granaries surtax bozhou_retake jiaozhi_lost", [qiu, wang, zi]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v297_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    entries = [
        dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
             people=people, events=[eid(key) for key in events.split()], sources=sources(keys))
        for index, (title, body, keys, events, people) in enumerate(sections, 1)
    ]
    if pid == yi:
        article["sections"][1:1] = entries
    else:
        article["sections"].extend(entries)
    extend(article, "sources", sources(" ".join(section[2] for section in sections)))
    extend(tables["people"][pid], "sources", article["sources"])

relationships = [
    (xuan, prince, "受封夔王、曾获考虑立储的儿子", "在位时曾考虑立夔王的父亲", "夔王直到懿宗咸通四年才去世。", "princes chron new"),
    (xuan, jiang, "曾任史馆、判户部而后入相的蒋伸", "向蒋伸问政的皇帝", "旧纪和编年记入相的月年不同。", "ann chron jiang"),
    (xuan, du, "由陕虢召回判户部的杜审权", "在位末年授杜审权户部差遣的皇帝", "杜此前曾主贡举。", "ann du"),
    (xuan, wang, "受命赴安南的都护王式", "王式出掌安南时在位的皇帝", "858年任安南、860年任浙东。", "chron next"),
    (xuan, fa, "大中年间在沙州讲经的法成", "法成在沙州授课时在位的皇帝", "这段年代据多地敦煌写卷题记。", "idp lecture notes"),
    (yi, prince, "曾出现在储位议论中的弟弟夔王", "由郓王承继皇位的兄长", "859年先立郓王监国，李滋后来仍见咸通卒年。", "after princes chron"),
    (yi, jiang, "初年继续知政事、兼修史的蒋伸", "即位后以蒋伸留任的皇帝", "宣懿两朝有连续任职。", "after jiang"),
    (yi, du, "纪传在任月上有异的宰臣杜审权", "在位时启用杜审权的皇帝", "新纪与旧纪记法不同。", "new after chron du"),
    (yi, wang, "受命接办浙东军政的王式", "王式接掌浙东时在位的皇帝", "王式到越州后令诸县开仓。", "next new"),
    (yi, chao, "在即位后追尊为元昭太后的生母", "即位后追尊晁氏的儿子李漼", "晁氏也生万寿公主。", "women after chron"),
    (yi, qiu, "在859年末、860年于浙东起事的裘甫", "裘甫起事时在位的皇帝", "裘甫另作仇甫，编年分六月被擒、八月京师处置。", "chron next after new"),
    (wang, qiu, "赴越州后所对付的浙东聚众领袖", "赴越州接办并处置起事的观察使", "按两年的地名、月份及官员调动串读。", "chron next new"),
    (gui, fa, "归义军初期在沙州讲经的翻译僧", "沙州讲经时期归义军节度使", "并时据题记与官书，现存材料各有明载。", "lecture idp gui"),
]
period = "大中末与咸通初"
pairs = {(a, b) for a, b, *_ in relationships}
data["associations"] = [
    row for row in data["associations"]
    if row["period"] != period or (row["from"], row["to"]) not in pairs
]
for a, b, role, inverse, note, keys in relationships:
    data["associations"].append(dict(**{"from": a, "to": b}, role=role, inverse=inverse,
                                     note=note, period=period, sources=sources(keys)))
for child, parent, kind, note, keys in [
    (prince, xuan, "father", "《旧唐书·宣宗诸子》记夔王李滋。", "princes chron"),
    (yi, chao, "mother", "《旧唐书·懿宗本纪》记生母晁氏。", "after new women"),
    ("t_wanshou_princess", chao, "mother", "《新唐书·元昭晁皇后》载她生郓王和万寿公主。", "women"),
]:
    if not any(row["from"] == child and row["to"] == parent and row["kind"] == kind for row in data["familyLinks"]):
        data["familyLinks"].append({"from": child, "to": parent, "kind": kind, "note": note, "sources": sources(keys)})

extend(tables["reignContexts"][xuan], "people", [prince, jiang, du, wang, fa])
extend(tables["reignContexts"][yi], "people", [prince, jiang, du, wang, qiu, chao])
for pid in (xuan, yi):
    extend(tables["reignContexts"][pid], "sources", sources("ann after new chron next"))
for identifier, objects, keys in [
    ("v43t_hehuang", [workshops], "lecture idp"),
    ("v296_ordination_platforms", [workshops], "lecture"),
    ("v296_zhedong_mutiny", [zhedong], "chron next"),
    ("v296_labor_register", [treasury, relief], "chron next"),
    ("v296_appointment_changed", [appointments], "chron ann after"),
    ("v293_dey_death", [scholar], "next"),
    ("v43t_pangxun", [appointments], "du"),
]:
    row = tables["events"][identifier]
    extend(row, "objects", objects)
    extend(row, "sources", sources(keys))

tomb = tables["tombs"]["v61_tomb_zhenling"]
tomb.update(title="唐宣宗贞陵", location="陕西泾阳仲山南麓，崔黄村一带",
            status="宣宗卒于859年八月，860年二月葬于贞陵。",
            body="《旧唐书》宣宗本纪称大中十四年二月葬贞陵，懿宗本纪将同月列在咸通元年。两种纪年都指860年二月，改元诏另见该年十一月。\n\n《陕西省志·建设志》著录贞陵因山为陵，四门前有相对的土阙，并录华表、翼马等遗存。数字唐陵项目据残存石刻比较贞陵与建陵、端陵等陵华表，记录贞陵八棱柱面有线刻蔓草。\n\n陵寝信息据葬期和地面遗存整理。陵园历经损毁，旧志石刻数和今日保存情形应随各次调查分别核对。",
            note="关中唐十八陵之一。墓室内部未据地面遗存复原。")
extend(tomb, "sources", sources("tomb stele ann after new"))
for row in data["sequence"]:
    if row["person"] == yi:
        row["transition"] = "先立郓王监国，后于宣宗柩前即位"

tang = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section_id = "tang-dazhong-xiantong"
tang["sections"] = [section for section in tang["sections"] if section["id"] != section_id]
tang["sections"].append(dict(id=section_id, title="从大中到咸通，晚唐的地方压力怎样显现",
    text="大中朝先后调整会昌旧政、接纳河陇地方力量并整顿赋役。地方上，县令照差科簿轮派，刺史按例验署。军镇却可能以多留库钱物作为考绩，张潜因而请朝廷分辨节用、额外征派和减发衣粮。查看这些具体办法，比仅用大中之治评价宣宗更能看出政策怎样影响州县。\n\n859年的交接经历立太子监国、柩前即位。新朝官员留任与调换持续数月，860年十一月郊祀后才颁行咸通年号。浙东的裘甫起事、王式开县仓与薛调请禁税外科率，和南诏、安南战事各有地方条件。读宫廷纪年和各地账簿、奏议，才能把更替的影响放回同一段时代里。在同时期的敦煌，法成的讲经又留下带日期的经卷与听讲笔记，保存了官书记事以外的寺院生活。",
    sources=sources("ann after chron next lecture idp")))
extend(tang, "sources", sources("ann after chron next lecture idp"))

data["version"] = 271
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
