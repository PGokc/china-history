#!/usr/bin/env python3
"""Document county labor, examinations and regional government in 855–857."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (269, 270)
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
    return key[1:] if key.startswith("@") else "v296_" + key


refs = dict(
    weiao="v293_wei_ao", pei="v294_pei", du="v290_du", cui="v290_xuan", zhong="v290_zhong",
    bi="v295_bi", tong="v295_tong", rang="v295_rang", yuan="v290_yuan", stele="v294_stele",
    early="v295_chron", temple_early="v295_ann", ann_new="v295_ann_new",
)
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八下·大中九至十一年", "https://zh.wikisource.org/wiki/舊唐書/卷18下#大中九年", "载宏词漏题案、明经伪帖案、贡举九科、宰辅任命、华清宫奏议。"),
    ("chron", "《资治通鉴》卷二百四十九·大中九至十一年", "https://zh.wikisource.org/wiki/資治通鑑/卷249", "载差科簿、韦澳撰书、淮南更帅、两寺戒坛、回鹘册使及成德继任。"),
    ("shenzhi", "《旧唐书》卷一百七十七·崔慎由", "https://zh.wikisource.org/zh-hans/舊唐書/卷177#崔慎由_(本傳)", "载制科、翰林与方镇经历，入相、监修国史及与萧邺同朝。"),
    ("zi", "《旧唐书》卷一百七十七·夏侯孜", "https://zh.wikisource.org/wiki/舊唐書/卷177#夏侯孜", "载宝历二年及第、婺绛任职、判户部及以后镇西川。"),
    ("ye", "《新唐书》卷一百八十二·萧邺", "https://zh.wikisource.org/zh-hant/新唐書/卷182#蕭鄴", "载衡州、翰林、户部、入相及懿宗朝的镇任。"),
    ("lang", "《旧唐书》卷一百七十三·郑朗", "https://zh.wikisource.org/zh-hant/舊唐書/卷173#子_朗", "附郑珣瑜，载文宗查起居注、出镇、入相与辞位。"),
    ("ne", "《新唐书》卷一百六十二·李讷", "https://zh.wikisource.org/zh-hant/新唐書/卷162#建子_訥", "附见李建传，载浙东被逐、河南尹任内洛水及其晚年。"),
    ("book", "《新唐书》卷五十八·艺文志", "https://zh.wikisource.org/wiki/新唐書/卷058", "地理类著录韦澳《诸道山河地名要略》九卷，一作《处分语》。"),
    ("p2511", "国际敦煌项目·Pelliot chinois 2511", "https://idp.bl.uk/collection/6FB6476D4C23F549BB2CC461F16B7F6A/", "目录著录《诸道山河地名要略》卷二残本，卷尾有书名及抄写月日。"),
    ("p2511_notes", "国际敦煌项目·伯希和中文写本详细目录", "https://idp.bl.uk/references/PelliotChinois_II/", "P.2511条列经卷题名、卷二阙首、河东道段与尾记。"),
    ("p2511_geog", "《济南大学学报》·唐代边地祠庙与代北社会", "https://journal.ujn.edu.cn/rc-pub/front/front-article/download/118494009/lowqualitypdf/兵农兼事：唐代边地祠庙与代北社会.pdf#page=9", "据P.2511考释代州关塞记载，并引敦煌写本的断代与史源研究。"),
    ("tangyulin", "加州大学伯克利分校图书馆藏《唐语林》卷二", "https://digicoll.lib.berkeley.edu/record/140651/files/000000000262071003_1A002.pdf#page=4", "记宣宗曾询地方风俗土产、求韦澳撰书，属宋人辑录。"),
    ("kiln", "故宫博物院·上林湖后司岙窑址出土的秘色瓷器", "https://www.dpm.org.cn/Uploads/File/2020/05/18/u5ec2461a35661.pdf#page=12", "发掘者介绍大中、咸通前后层位差异及带纪年的窑具，附叠烧状态图。"),
    ("kiln_study", "《故宫博物院院刊》·后司岙窑址秘色瓷的成分特征", "https://www.dpm.org.cn/journal/246807.html", "据考古样本比较胎釉特征、匣钵和封釉，说明窑具如何影响釉色。"),
    ("bottle", "故宫博物院·越窑秘色瓷八棱净瓶", "https://www.dpm.org.cn/collection/ceramic/227521.html", "可查实物图及著录，另以法门寺地宫衣物账碑解释秘色瓷定名。"),
    ("arrears", "夏侯孜《户部积欠奏》", "https://zh.wikisource.org/zh-hant/戶部積欠奏", "咸通年间奏文，涉及旧欠、定期纳延资库钱绢和岭南用兵支出。"),
    ("cash", "《唐会要》卷五十九·延资库相关记载", "https://zh.wikisource.org/wiki/唐會要/卷059", "保存以后延资库核钱绢、定两限与处理积欠的奏议，可与奏文互参。"),
    ("textiles", "《普门学报》第三十二期·敦煌寺院财务文书", "https://dlbs.liberal.ntu.edu.tw/FULLTEXT/JR-MAG/mag134095.pdf#page=33", "列S.6350-2为大中十年寺主德胜、神嗣交割匹段文书。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


xuan, pei, weiao, du, cui, zhong, bi, tong, rang, guang, weimo, bai, ling, lu, liu, yuan, gui = (
    "t_xuanzong_late", "t_peixiu_tang", "t_weiao", "t_ducong_tang", "t_cuixuan_tang",
    "t_liuzhongying", "t_bixian_tang", "t_liutong_tang", "t_lijingrang", "t_zhengguang_tang",
    "t_weimo_tang", "t_baiminzhong", "t_linghutao_tang", "t_lujun_tang", "t_liuzhuan_tang",
    "t_wangyuankui", "t_zhangyichao",
)
shenzhi, zi, ye, lang, ne = "t_cuishenzhi", "t_xiahouzi", "t_xiaoye_tang", "t_zhenglang_tang", "t_line_tang"
profiles = [
    (shenzhi, "崔慎由", "由翰林、户部入相，后出镇东川", "字敬止。进士后再登制科，大中初掌制诰，历翰林、方镇。856年获授同平章事，随后兼修国史。", "shenzhi chron ann", "崔慎由怎样从拟诏走到政事堂"),
    (zi, "夏侯孜", "历州县、御史台，后掌户部和盐铁", "字好学。历婺、绛二州与御史台。857年任户部侍郎、判户部事，随后又领盐铁转运。", "zi ann chron arrears cash", "夏侯孜怎样从州刺史走到掌管财赋"),
    (ye, "萧邺", "两年间两见于宣宗的宰相任命记录", "字启之。曾任衡州刺史、翰林学士。856年一度拟入相而命改，857年正式获授，并判度支。", "ye chron ann shenzhi", "萧邺的宰相任命为何见于两个年份"),
    (lang, "郑朗", "由起居郎、方镇进入政事堂", "字有融，郑覃之弟。文宗朝曾记起居，宣宗朝历义武、宣武与中枢，晚年任宰相。", "lang ann chron", "郑朗的起居注、方镇与相位"),
    (ne, "李讷", "浙东观察使，军乱后被贬朗州", "字敦止。进士出身，任中书舍人、华州刺史。浙东军中将他逐出后，朝廷另行处置监军并任命继任者。", "ne ann chron", "李讷怎样从州官到浙东，又为何被逐"),
]
for pid, name, call, summary, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=None, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=sources(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=sources(keys))

labor, exams, atlas, famine, circuits, appointment, finance, altars, diplomacy, temples, steppes, court = [
    eid("obj_" + key) for key in ("labor", "exams", "atlas", "famine", "circuits", "appointment",
                                 "finance", "altars", "diplomacy", "temples", "steppes", "court")
]
yue = "v54_obj_yueyao"
guides = [
    (labor, "差役轮到谁，县令凭什么派", "差科簿上的户等、役等与审核", [xuan], "doc.text", "chron early", [
        ("把谁承担什么记进册", "大中九年闰四月，朝廷针对州县差役不均下诏。县里要按户的贫富与差事的轻重编制差科簿。这里的差役是地方征派的事务，跟此前秋夏两税和灾年仓粮并非同一张账。"),
        ("刺史验署，县令保管", "簿册先送州刺史检验签署，再锁存县令厅。遇到需要人户服役，朝廷令县令依据簿中次第轮派。此处能看到县里编排、州里复核、县里照簿执行三个环节。"),
        ("怎样判断百姓实际负担", "诏书明列户的贫富与役的轻重，尚看不出各县怎样估定具体财产，也没有留下大中九年全国服役天数。若要衡量一家承担的差事，还要查其户籍、簿册和地方执行。"),
    ]),
    (exams, "贡院如何查漏题、伪帖与冒龄", "大中九年两案与十年停科议", [xuan, rang], "doc.text", "ann rang", [
        ("宏词漏题后，十人落第", "大中九年三月，旧纪记宏词试泄题，御史台弹劾。已经列名的十人一并落下，侍郎裴谂改官，其他考官也受处置。这一案关注试题流转与考官责任。"),
        ("明经另有一件伪帖案", "同月追录正月在礼部贡院查获的伪造堂印、堂帖案。史载约定以钱换取及第，钱尚未交付。发现伪帖的主司获免，处置与宏词案有别。"),
        ("次年停的是九科三年", "大中十年三月有权停部分科目三年的奏准，旧纪列明算、学究、童子等，合称九科。期满再试要覆问，童子另须核实年龄、能答一经并自己书写。进士常科没有列在这份停科名单里。"),
    ]),
    (atlas, "敦煌残卷里怎样写一方山河", "韦澳《处分语》与写本P.2511", [weiao, xuan], "doc.text", "p2511 p2511_notes chron book p2511_geog tangyulin", [
        ("皇帝为什么请人编地方书", "《资治通鉴》把韦澳编《处分语》叙在大中九年。《唐语林》说宣宗向新任州镇长官问风俗物产，需要一部便于参照的书。邓州刺史入谢的故事可见书与任官之间的联系。"),
        ("卷二残页留下什么", "《新唐书》著录《诸道山河地名要略》九卷，一作《处分语》。伯希和敦煌写本P.2511的第二卷开头残缺，存河东道内容。学者用其中山名与关塞条目考释雁门一带的地理。"),
        ("书的编成与这个卷子的抄写", "写卷尾部存书名，另记八月初七及干支。现存页并没有写明抄写年号，抄写年月需结合其他线索研究。大中九年指史书所系的编书故事，不能借此给每一张留存纸页都定年。"),
    ]),
    (famine, "淮南饥荒之后，扬州为何更换主帅", "流民、地方问责与漕运枢纽", [xuan, du, cui, pei], "doc.text", "chron ann du cui pei", [
        ("史书先写到人离开家乡", "大中九年秋，编年写淮南饥、多有流亡，并批评杜悰任节度使时政事不治。史书记下灾情与问责的联系，现存这条没有数出流民户口，也没有列各州收成。"),
        ("崔铉从中枢到扬州", "编年七月记崔铉充淮南节度，继命杜悰为太子太傅、分司。旧纪在八月记崔铉的正式长衔及宣宗设宴送行。两书月次并列，赴镇与在朝廷授职也可分读。"),
        ("转运粮和本地赈济分别查", "扬州所在的淮南关系到江淮漕运，但地方灾情、漕米运输和朝廷赈济各自留有文书。裴休前几年整饬转运损耗，852年另有常平义仓赈法；两事可帮助理解当地官员面对的不同职责。"),
    ]),
    (circuits, "浙东军乱后，军将和监军分别担什么责", "李讷被逐、沈询接任与连坐新敕", [xuan, ne], "doc.text", "chron ann ne", [
        ("哪一年受命，哪一卷记被逐", "《资治通鉴》将军逐李讷列在大中九年七月，《旧唐书》却将李讷自华州授浙东列为大中十年正月。两书记年不齐，不能按表面顺序把正月任命放在前一年七月逐帅之前。"),
        ("接替与问责不是同一层", "编年记九月李讷贬朗州，监军王宗景也被处分。朝廷命从此戎臣失律并问责监军，另以礼部侍郎沈询接任。承接的是观察使差遣，新敕处理的是监督责任。"),
        ("越州刺史与浙东观察使", "旧纪的任命文书并列越州刺史和浙江东道都团练观察使。前者对应治所所在的州，后者管一道事务。窑业可以从浙东境内的器物看，军乱主要仍由官书与传记提供线索。"),
    ]),
    (appointment, "一份宰相任命为何在传旨时改变", "翰林草诏、内廷复奏与两次任命", [xuan, shenzhi, ye, lang, weiao], "doc.text", "chron ann shenzhi ye lang", [
        ("856年拟任萧邺", "编年把事件系在大中十年十一月。宣宗起先传命为萧邺拟相命。枢密使问是否还让他判度支。编年记宣宗认为有人在替萧邺说话，改以手书传崔慎由新命。"),
        ("崔慎由实际获授什么", "崔慎由由户部侍郎、判户部出，拜工部尚书、同平章事，并不继续判户部。判户部是主持户部有关事务的差遣，能与中书议政的相位同时授予，也可随授命另有更替。"),
        ("857年的萧邺才正式拜相", "旧纪记大中十一年六月萧邺拜相，编年书七月。两书都记他在拜相时仍判度支。前一年传旨改命和本年就任，分别见于史书的叙事和任命条。"),
    ]),
    (finance, "户部、度支、盐铁为何各有主事者", "差遣交接、转运场官与钱绢旧欠", [zi, ye, shenzhi, liu, zhong, pei], "doc.text", "ann chron zi ye arrears cash zhong", [
        ("855年柳仲郢怎样回绝任命", "编年十一月载柳仲郢领盐铁转运，有诏给宫中相识的医工刘集一个场官。柳仲郢认为医工可以任医职，铜盐场需要另行考核，皇帝最终改赐绢。场官是一项具体差遣。"),
        ("857年两套财计职衔不能合并", "正月夏侯孜判户部；稍后萧邺以判度支入相，至年末另有人主度支。户部事务与度支调计各有命授，盐铁转运也有自己的使职与下属场务。列衔可以认出同一时段谁在办哪部分。"),
        ("以后钱绢为何会有旧欠", "咸通时夏侯孜曾奏延资库钱绢有旧欠，并议先按数交当年额，再由户部定期补欠。用兵所需、地方场务钱和定额送库关系可见于奏文。此奏后出，不能把文中总数并入大中十一年。"),
    ]),
    (altars, "从州寺的一个僧缺走到戒坛", "灵感寺与会善寺的选补、受戒和给牒", [xuan, pei, gui], "doc.text", "chron early temple_early", [
        ("先有名额，再择其人", "大中十年十一月，敕于灵感、会善二寺置戒坛。填补僧尼缺额时，由长老僧先选择合格者。议定优先考虑旧僧尼，旧人无可选方从外人中补。"),
        ("赴坛有补助，回州有凭证", "敕令给应赴坛者公赁，两京各选大德十人主持。合格者受戒、给牒、遣还本州。不见戒坛公牒不得私容。经办者、资格与凭证可以在同一份诏意中辨认。"),
        ("把三次条例接起来读", "大中五年按州县准修寺，六年重申祠部发牒与远游取本州公验，十年细定戒坛受戒与给牒。寺宇、僧尼身份和出州凭证各有条文，当地寺院仍另有收支账。"),
    ]),
    (diplomacy, "回鹘可汗有册命，使者为何未到", "856年议册与857年阻道返还", [xuan], "doc.text", "chron ann", [
        ("三月先议何时册命", "大中十年敕追述唐与回鹘的婚姻及前事，听说有可汗寓在安西，原拟待回牙帐再加册命。材料说明朝廷在变化之后重新接洽，也显示消息来自特定渠道。"),
        ("十一月命王端章出使", "随后编年记回鹘使入贡，唐廷十一月授怀建可汗号，以卫尉少卿王端章充册使。册文发出和受者实际领册是两个时间点，在史书中各有记载。"),
        ("第二年出塞受阻而回", "大中十一年十月，旧纪与编年都记黑车子阻道，王端章未至而返。旧纪还列副使与判官被贬。能确定这一使团未抵达，可汗是否另由其他途径接到消息仍需材料。"),
    ]),
    (temples, "敦煌寺院交割为何用匹与段记账", "从S.6350-2读寺主交接", [gui], "doc.text", "textiles", [
        ("856年的交割留下两个寺主名字", "《普门学报》据敦煌文书列S.6350-2为大中十年寺主德胜、神嗣交割匹段文书。匹、段是纺织品计件的用语。僧人姓名与物项并见，说明接交并非只有职名变动。"),
        ("同类寺账还有哪些记录", "相关研究并列报恩寺牧羊人算会字据、乾元寺有关斛粮账，及后出成帐文书。羊口、粮食、织物使用的计量不同，哪一寺、哪一年的账也应分别查明。"),
        ("一纸交割能确认到什么程度", "这条交割可与十六寺三禅窟的后出抄账并读。前者可见一次物项移交，后者显示汇查牵连多个寺窟。书面记录足以读出账目种类，个别寺院的财产总数仍须有相应册据。"),
    ]),
    (steppes, "成德节帅为何先见留后，再见授节", "王元逵、王绍鼎与王绍懿的先后", [xuan, yuan], "doc.text", "chron ann yuan", [
        ("王元逵去世后有两次命令", "大中九年正月成德奏王元逵去世，军中立其子王绍鼎，朝廷先命留后。到五月再有节度使任命。留后表示接掌事务，何时给旌节还要查另一条任命。"),
        ("857年兄弟承接又经过留后", "王绍鼎去世，军中立其弟王绍懿，朝廷以之为留后。旧纪另写昭王汭兼成德节度大使，王绍懿掌实务。留后、遥领大使、正式节度使出现在同一时期的不同条目。"),
        ("正式授职的月次有异", "《旧唐书》于十月列王绍懿任节度使，《资治通鉴》列在十一月。先暂领后正式任职，两书顺序一致。现有文字足以区分职位和任命阶段，无法还原军中各部的意见。"),
    ]),
    (court, "宣宗朝的谏言怎样影响已经拟下的命令", "奉诏、封还与朝廷复议", [xuan, rang, weiao, lang], "doc.text", "ann chron rang lang", [
        ("给事中为何退回一份敕书", "编年载康季荣擅用官钱，皇帝原准以家财偿，给事中封还敕书，谏官也上言。后来康季荣受贬。封还是审议环节能否发出这道命令的一种办法。"),
        ("两省官如何奏止行幸", "大中十一年拟到骊山华清宫，两省官上状陈论。旧纪载宣宗回诏说出本意，又言担心劳人，最后允其所请。行幸所需与礼敬理由可以在同一份诏中对读。"),
        ("太庙之议为何没有定案", "李景让以宣宗与前朝皇帝的兄侄关系为由，请调整太庙。编年称百官奉命议论而未定。议、奏和新制的实施各有阶段，这条留下提议与讨论的边界。"),
    ]),
]
for oid, title, subtitle, people, symbol, keys, sections in guides:
    put("objects", oid, title=title, subtitle=subtitle, people=people, symbol=symbol, image=None,
        dynasties=["tang"], body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note="", hasReadingSections=True, sources=sources(keys))

yue_obj = tables["objects"][yue]
yue_obj.update(subtitle="上林湖窑具、晚唐净瓶与法门寺衣物账", hasReadingSections=True, note="",
               body="\n\n".join([
                   "窑址怎样给早期烧造定时",
                   "浙江慈溪上林湖后司岙出土带大中、咸通、中和年款的窑具。发掘者据纪年器和堆积关系判断，秘色瓷至少在大中年间前后已开始生产，咸通前后所占比例增加。年款用来锚定地层，不能把同一窑址的器物都系于一个年份。",
                   "匣钵为何跟成品一起看",
                   "匣钵是入窑时装瓷器的容器。后司岙出土普通粗质匣钵，也有瓷质匣钵，部分口沿以釉封合。胎釉检测与窑具研究可解释为何某些成品青色更稳定，也能从窑业废料还原生产过程。",
                   "法门寺的账碑怎样帮助定名",
                   "法门寺地宫同时保存青瓷和写有瓷秘色的衣物账碑，为对认这一类器物提供依据。故宫所藏八棱净瓶可与地宫同类器、上林湖出土残片对照。窑址、入藏地点和现藏机构是三条信息。",
               ]))
extend(yue_obj, "dynasties", ["tang"])
extend(yue_obj, "people", [xuan])
yue_obj["sources"] = sources("kiln kiln_study bottle") + [sid for sid in yue_obj["sources"] if sid not in sources("kiln kiln_study bottle")]


def event(key, year, month, category, title, body, impact, keys, roles, *objects):
    identifier = eid(key)
    era = {855: "大中九年", 856: "大中十年", 857: "大中十一年"}[year]
    roles = {xuan: "在位时事", **roles}
    put("events", identifier, year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=list(objects), sources=sources(keys))
    extend(tables["reignContexts"][xuan], "events", [identifier])

event("chengde_first", 855, "正月", "军事", "成德奏王元逵去世，王绍鼎先任留后",
      "编年正月载王元逵去世的奏报。军中推原节度副使王绍鼎，朝廷随后以他为留后。",
      "地方推举、朝廷准以留后接事和五月正式授官，在史书中分别可查。", "chron yuan", {yuan: "其身后由儿子王绍鼎接事"}, steppes)
event("li_junshi", 855, "二月", "社会", "醴泉人请留县令，李君奭改任怀州刺史",
      "编年载醴泉百姓在佛祠祷告，希望让任满的县令李君奭留下。宣宗向当地人问明后来任怀州刺史。",
      "县令任满、居民请留、皇帝另授州职各是一个环节。故事也保留百姓向上表达地方意见的方式。", "chron tangyulin", {}, labor, atlas)
event("forged_exam", 855, "正月至三月", "社会", "礼部贡院查明经伪帖案",
      "旧纪三月追录正月有人持伪造的堂印、堂帖求明经及第。审讯记有拟收的钱款，称尚未交付即已事发。",
      "此案有关伪造资格凭据与请托，主司因查获作伪者获免。它和同年宏词泄题案有不同的案情与处理。", "ann", {}, exams)
event("leaked_topics", 855, "三月", "文化", "宏词试泄题，十名已录者一并落下",
      "《旧唐书》记御史台劾宏词试漏泄题目，已经登科的十人一并落下，裴谂调国子祭酒，另外处置郎中、试官及监察御史。",
      "这条留下监察到改录取结果的过程。旧纪同月的明经伪帖案，涉及另一批人和凭据。", "ann", {}, exams)
event("binning_return", 855, "三月", "军事", "诏毕諴还邠州，邠宁军移回原治",
      "编年说河湟初附、边情未安时移邠宁军于宁州。此时威、盐、武三州军食具足，朝廷命毕諴还治邠州。",
      "军粮和驻治见于这道诏的理由。它接续852年出镇与来降奏报，可分开查各年的决定。", "chron bi", {bi: "奉命还驻邠州"}, "v295_obj_border", "v293_obj_passes")
event("labor_register", 855, "闰四月", "经济", "县造差科簿，按户等和役等轮差",
      "因州县差役不均，敕各县按人户贫富、差事轻重编簿，送刺史检署，锁存县令厅，实际差发依簿轮派。",
      "定等、复核、分派都有相应经办人。能确认这是一道制度命令，各地执行效果尚须其他材料。", "chron", {}, labor)
event("chengde_grant", 855, "五月", "军事", "王绍鼎由留后获授成德节度使",
      "此前正月军中推王绍鼎，朝廷令为留后。编年五月丙寅正式授成德节度使。",
      "先由留后理事，继而正式授官。王绍鼎身后由王绍懿接事，又经历暂任与正式任命。", "chron yuan", {yuan: "前任节度使"}, steppes)
event("local_atlas", 855, "", "文化", "韦澳为宣宗整理地方地理，书称《处分语》",
      "编年把宣宗密令翰林学士韦澳整理州郡境土、风物与利害的叙事放在大中九年。书目另题《诸道山河地名要略》。",
      "敦煌写本P.2511存卷二和河东部分。编书据官书记载，残卷的抄写年代还要读卷尾和写本研究。", "chron book tangyulin p2511 p2511_notes", {weiao: "奉命纂次州郡山川与风俗"}, atlas)
event("budget_copy", 855, "", "政治", "度支奏章改字后重入，宣宗命查经手人",
      "编年记度支奏文误字，枢密承旨孙隐中在传送过程中改字。文书再入，朝廷查问擅改奏章者。",
      "该条未系月日。由此能看出奏章在内廷与中书间传送和复入的环节，不能据此推知所有奏章的流程完全相同。", "chron", {}, atlas, finance)
event("zhedong_mutiny", 855, "七月", "军事", "浙东军逐观察使李讷",
      "《资治通鉴》把李讷被逐系于大中九年七月。《新唐书》列传也记此事，以李讷待士卒失礼解释事发。",
      "《旧唐书》把从华州授浙东的任命列于次年正月。留存两书的时间分歧。", "ann chron ne", {ne: "被军中逐出"}, circuits, yue)
event("huainan_famine", 855, "七月", "经济", "淮南饥荒出现流民，朝廷派崔铉接任",
      "编年在七月记淮南饥、民众流徙，并调崔铉至扬州。旧纪八月载任命长衔及宴饯。",
      "灾情、地方问责、派遣接任可以连着读。现存条目没有各地的收成数字和受助户数。", "chron ann du cui", {du: "原淮南节度使", cui: "自中枢出镇"}, famine, "v295_obj_grain")
event("du_reassigned", 855, "七月", "政治", "杜悰离开淮南，改太子太傅分司",
      "编年先记崔铉接任，再记杜悰改太子太傅、分司。旧纪后来仍可见杜悰另被授职。",
      "处分通过改官落实，后续还有新的差遣。分司与仍否在淮南处理政事可分别判断。", "chron ann du", {du: "离淮南改分司", cui: "接掌淮南"}, famine)
event("zhedong_account", 855, "九月", "政治", "李讷贬朗州，军将失律新敕兼问监军",
      "编年九月写李讷改朗州刺史、监军王宗景受处分。诏今后军臣失律并问监军。",
      "军将与监军各有职责。个案之后另立问责规则，并有沈询接任浙东的记载。", "chron ne", {ne: "贬授朗州刺史"}, circuits)
event("shen_replaces", 855, "九月", "政治", "礼部侍郎沈询接掌浙东",
      "编年接在军乱问责后，载沈询由礼部侍郎出任浙东观察使，注明沈询为沈传师之子。",
      "朝廷既处置旧任和监军，也重新命一道长官。接任与处分分查，能辨明浙东军乱怎样收束。", "chron", {ne: "此前任浙东观察使"}, circuits)
event("liang_grant", 855, "冬", "社会", "医工治病获钱给，另一任场官的提议被止",
      "编年在柳仲郢任盐铁使后连叙刘集、梁新。刘集拟补场官，经柳仲郢奏止改赐绢；梁新治病请官，朝廷改命按月给钱。",
      "两位医工、两种赏给各有记录。掌盐铁场务所需的职能，也可以从柳仲郢进言看出。", "chron zhong", {zhong: "就刘集的场官任议进言"}, finance)
event("kang_seal", 855, "十二月", "政治", "康季荣官钱案经封驳后贬夔州",
      "编年载康季荣擅用官钱，曾请以家财偿。宣宗先允，给事中封还敕书，谏官又进言，十二月改贬。",
      "偿钱、官员处分与发敕复议各有环节。具体数额是编年所录，未见逐项账目。", "chron", {}, court, finance)
event("zheng_first_reign", 856, "正月", "政治", "编年记郑朗拜工部尚书、同平章事",
      "《资治通鉴》将这一官衔列在大中十年正月。《旧唐书》大中七年已有郑朗拜相，列中书侍郎、同平章事。",
      "保留853和856两条记法的时间与官衔。仅凭这两条不能认定他何月初入政事堂。", "ann chron lang", {lang: "获授同平章事"}, appointment)
event("li_ne_commission", 856, "正月", "政治", "旧纪载李讷自华州改授浙东",
      "大中十年正月本纪记李讷由华州刺史改越州刺史、浙江东道都团练观察等使。",
      "《资治通鉴》在855年已记军中逐李讷。两条都保留原纪年，另以《新唐书》传核对任官与被逐的先后。", "ann chron ne", {ne: "以越州刺史兼浙东观察"}, circuits, yue)
event("pei_heir", 856, "二月前后", "政治", "裴休请早建太子，继而以疾请辞",
      "编年在春正月条后载宣宗请裴休直陈时政，裴休请早建太子。二月裴休请辞，未获允。",
      "请立储与请辞是两次事。史书写了储位议论，本年并未因这次陈请授太子。", "chron pei", {pei: "面陈早立太子"}, appointment)
event("exam_review", 856, "三月", "文化", "若干贡举科权停三年，期满拟覆问",
      "中书门下称明算、学究、童子等九科取人失当，请暂罢三年，期满令中书舍人覆问。童子须核年龄、通一经并能书写。",
      "这一条明确列出调整的科目范围。前年两起考试案与本次整顿前后相接，但诏议未说二者有直接因果。", "ann", {}, exams)
event("uyghur_renewal", 856, "三月", "军事", "朝廷议等回鹘可汗归牙帐再行册命",
      "编年记唐廷追述旧日通婚与贡使，以闻有可汗暂寓安西，议待其回牙帐再册。",
      "这是议定条件，十一月命王端章出使与次年受阻而返另有记录。", "chron", {}, diplomacy)
event("weiao_capital", 856, "五月", "经济", "编年记韦澳任京兆尹，查郑光庄租",
      "《资治通鉴》将韦澳以工部侍郎出任京兆尹记在大中十年五月，并载郑光庄吏补足所欠租。《旧唐书》另在854年记韦澳以中书舍人出掌京兆。",
      "852年赐庄免役之议、854年旧纪任命及856年编年的欠租案应沿各自来源追读。", "chron ann weiao early", {weiao: "京兆查欠租", guang: "其庄吏牵涉欠租"}, "v295_obj_estates", atlas)
event("pei_out", 856, "六月", "政治", "编年记裴休出领宣武，仍带平章事",
      "编年大中十年六月载裴休以中书侍郎、同平章事出领宣武。旧纪在大中九年二月有宣武长衔，月年不同。",
      "任命保留平章事衔，在地方主事则属另一职责。两书月年之异亦需保留。", "chron ann pei", {pei: "由中枢转领宣武"}, finance, appointment)
event("textile_transfer", 856, "", "经济", "敦煌寺主德胜、神嗣交割织物",
      "敦煌文书研究将S.6350-2系于大中十年，著录寺主德胜、神嗣交割匹段。账名保留当事人及布帛计量所用词。",
      "可与咸通四年敦煌寺窟算会互看。一次交割和多寺成账的统计对象不同。", "textiles", {gui: "当时归义军节度使"}, temples, "v295_obj_cave")
event("zhenghao_recusal", 856, "十月", "政治", "郑颢由判户部改秘书监",
      "编年载郑颢父郑祗德写信劝其慎求相位。郑颢屡表辞事，十月改任秘书监。",
      "郑颢的驸马身份、原有财赋差遣、是否升相各有依据。官职迁改可与其父上一年的辞事分查。", "chron", {"t_zhenghao": "由户部任改秘书监"}, appointment, finance)
event("bi_zhaoyi", 856, "十月", "军事", "毕諴由邠宁调昭义，治所在潞州",
      "旧纪大中十年十月记毕諴由邠宁改昭义节度副大使、知节度使，又兼潞州大都督府长史。",
      "852年任邠宁、855年移回邠州、856年转潞州是不同阶段。次年年底另有河东任命。", "ann chron bi", {bi: "由邠宁移昭义"}, "v295_obj_border", steppes)
event("crown_envoy", 856, "十一月", "军事", "唐廷命王端章出使，册怀建可汗",
      "编年载回鹘使入贡后，唐以卫尉少卿王端章为册礼使，授怀建可汗号。",
      "朝廷授号有纪年，册使是否抵达须查次年记载。本次命使后并未按计划完成当面册礼。", "chron ann", {}, diplomacy)
event("rang_ancestral", 856, "十一月", "文化", "李景让请议太庙四主，百官议未定",
      "编年记吏部尚书李景让议宣宗与穆宗兄弟、与敬宗等兄侄的庙中次序，建议迁出四主。",
      "朝廷令百官议其事，未定而止。这里保留建议内容及议而未行的结局。", "chron rang", {rang: "上疏请改太庙祀序"}, court)
event("ordination_platforms", 856, "十一月", "文化", "灵感、会善两寺设戒坛，填缺先选旧僧尼",
      "编年载灵感寺和会善寺设坛。旧僧尼中先择；赴坛给公赁，两京各择十位大德主事。适合者给牒回州。",
      "852年记祠部给牒和本州公验，这次诏意把受戒地点、考核、持牒返州细化。", "chron early", {}, altars, "v295_obj_temple")
event("appointment_changed", 856, "十一月", "政治", "萧邺相命拟而未发，崔慎由入相",
      "编年记原拟宣萧邺相命，内廷复问是否仍判度支。宣宗改授户部侍郎崔慎由工部尚书、同平章事，去判户部事。",
      "正式获授的是崔慎由。萧邺次年正式拜相，两条记录可用来认识拟命、传旨与任命的区别。", "chron shenzhi ye", {shenzhi: "获授相位", ye: "原拟拜相"}, appointment)
event("xiahou_accounts", 857, "正月至二月", "经济", "夏侯孜由御史台任户部侍郎、判户部",
      "本纪与编年皆在正月载夏侯孜由御史中丞兼尚书右丞入掌户部。本传将判户部系于二月。",
      "任月留异记。此前皇帝曾询韦澳是否接任，韦澳辞后出河阳。二人可沿各自任官读下去。", "ann chron zi", {zi: "判户部事", weiao: "曾被问补缺，后改河阳"}, finance)
event("rang_censor", 857, "正月", "政治", "李景让由吏部尚书转御史大夫",
      "旧纪正月列李景让迁御史大夫。此前他历吏部、又曾上言太庙议。",
      "作为御史大夫，他又参与郑光死后停朝的讨论。新官职和上年用吏部官衔上奏可分别查读。", "ann rang chron", {rang: "由选官转入御史台"}, court, exams)
event("no_huaqing", 857, "正月", "社会", "两省官上状，宣宗准停华清宫行幸",
      "朝廷拟赴骊山，两省官上状劝止。本纪载宣宗回诏说明致敬之初意，也说行幸恐劳人，采纳奏请。",
      "史书记了拟行和允停两步。遗址所见可帮助理解地点与宫苑历史，本年这次行程停办。", "ann chron", {}, court, "v245_obj_huaqing")
event("wei_sichuan", 857, "二月", "政治", "魏謩带同平章事出任西川节度使",
      "编年二月记魏謩自中枢出镇西川，并以奏对直言及同僚关系解释其出任。",
      "任官与史家给出的动因属两类材料。魏謩此前曾在国舅税役和官员任命上进言。", "chron ann", {weimo: "由政事堂出镇", ling: "编年提及同列关系", bai: "此前离西川移荆南"}, court, finance)
event("song_moves", 857, "四至六月", "军事", "宋涯由安南、邕管宣慰转任容管",
      "编年先记四月出任安南、邕管宣慰使，五月改安南经略使。容州军逐王球后，六月命宋涯为容管经略使。",
      "宣慰与经略各有官职和辖境。容管之任接在军乱之后，不能把三道命令合成一次调动。", "chron ann", {}, circuits)
event("tong_grain", 857, "六月", "军事", "刘潼因边兵粮给不及时改郑州刺史",
      "旧纪六月载朔方灵武等城节度使刘潼改郑州刺史、驰驿赴任，理由是边兵粮给未按时到。",
      "此前刘潼曾主管河湟供军案。差遣不同，供给责任与职位变化在本纪和传中可互参。", "ann tong", {tong: "离朔方灵武，赴郑州"}, finance, "v295_obj_border")
event("xiao_chancellor", 857, "六至七月", "政治", "萧邺正式入相，仍判度支",
      "旧纪将萧邺任同平章事列在六月，编年列七月。两书记载他在成为宰相时仍判度支。",
      "856年相命拟后改授崔慎由。此次实际就任，年末又有罢判度支记录。", "ann chron ye shenzhi", {ye: "拜相并仍领度支", shenzhi: "时为同列宰臣"}, appointment, finance)
event("pipa_case", 857, "秋", "文化", "编年记琵琶乐工罗程入狱，乐工曾为之求情",
      "编年在大中十一年秋叙乐工罗程以善琵琶受宠，后来犯案，乐工在宫中以空席放琵琶，请宽宥。",
      "故事把后苑演奏、乐工群体与京兆司法写入同一段。编年没有另标发案日期，演奏声和曲名也无从据此复原。", "chron", {}, court)
event("chengde_second", 857, "八月", "军事", "成德王绍鼎去世，王绍懿暂领",
      "旧纪与编年皆载王绍鼎去世，军中立其弟王绍懿。旧纪同时列皇子昭王为节度大使、王绍懿为副使留后。",
      "昭王遥领名位与王绍懿接办军政各有称谓。王绍懿随后正式授节，另见秋冬任命。", "ann chron", {}, steppes)
event("lu_hanzhong", 857, "九月", "军事", "卢钧出任山南西道节度使",
      "本纪九月以太子太师卢钧兼兴元尹、充山南西道节度，带同平章事。编年亦记是月。",
      "此次赴兴元与852年接掌河东分属不同镇任。读兼衔时，应分出朝廷加授与赴当地治事。", "ann chron", {lu: "由东宫师傅官出镇兴元"}, steppes)
event("huigu_return", 857, "十月", "军事", "王端章册使阻于黑车子，未至折返",
      "两书均载册使王端章未达。旧纪列王端章贬贺州司马，副使李寻、判官李寂一并贬调。",
      "可与前一年唐廷授怀建可汗号对读。派出使团与册礼实际完成，是两条分别可核的记录。", "ann chron", {}, diplomacy)
event("zheng_retirement", 857, "十月", "政治", "郑朗辞位，史书记东宫师傅官衔有异",
      "旧纪记郑朗反复请告后，十月兼太子少师，编年记其为太子太师。本传将辞位系于大中十年。",
      "辞位与身后赠官分别核对。本纪十一月记郑朗卒，列赠司空。", "ann chron lang", {lang: "因疾离相位"}, appointment)
event("chengde_second_grant", 857, "十至十一月", "军事", "王绍懿由成德留后获授节度",
      "八月王绍鼎卒，王绍懿接掌后，旧纪十月、编年十一月另列王绍懿为成德节度使。",
      "这一记法保留两种月次。先留后再授节与855年王绍鼎承接相似，详细官衔仍须各查原书。", "ann chron", {}, steppes)
event("zheng_mourning", 857, "十一月", "文化", "郑光丧礼停朝日数有两种记法",
      "旧纪十一月载郑光卒后停朝三日、赠司徒。李景让传则说议停三日时，李景让援先例奏，改停二日。",
      "本纪列诏予礼遇，传记保存改议过程。两种日数均注明所据，避免简写成同一条无异记的定制。", "ann rang", {rang: "为停朝日数援例进言", guang: "身后丧礼所议对象"}, court, "v295_obj_estates")
event("financial_rotation", 857, "十二月", "经济", "萧邺罢判度支，旧纪载刘瑑接任",
      "编年记萧邺十二月罢判度支。本纪同月载刘瑑自河东入为户部侍郎、判度支，又列毕諴从昭义改河东。",
      "度支更替与军镇更替彼此相接。萧邺已在政事堂，解除判度支不等于此月离相位。", "ann chron ye", {ye: "去判度支", liu: "由河东入掌度支", bi: "转任河东节度使"}, finance, appointment)

chapters = {
    shenzhi: [
        ("在崔家，科第和父辈履历如何并读", "崔慎由字敬止，清河武城人。父崔从曾历御史台、地方军镇和户部。慎由在太和初登进士，又登贤良方正制科，先入方镇幕府。传给出了父子各自升迁的次序，家世可以解释他在同代官员中的位置，科第与辟署仍是实际的入仕环节。", "shenzhi", "appointment_changed", [xuan, ye]),
        ("知制诰是拟作什么文书", "大中初崔慎由自方镇入朝，任右拾遗，后知制诰，正式任中书舍人并入翰林。拾遗可以论朝事，翰林和中书有关官员又承担起草命令。传载同在翰林的萧邺后来也曾获拟相命，此阶段两人的经历均可由各自传记查证。", "shenzhi ye chron", "appointment_changed", [xuan, ye]),
        ("一次传旨怎样改变授相人选", "编年大中十年十一月先记朝廷拟用萧邺，两位枢密使复问度支差遣如何处置，后改颁崔慎由相命。皇帝对复奏的判断属编年叙事。最后任命可见崔慎由为工部尚书、同平章事，原判户部另行解除。", "chron shenzhi", "appointment_changed xiahou_accounts", [xuan, ye, zi]),
        ("宰相又怎样参加修史", "崔慎由入相以后兼集贤殿大学士、监修国史，旧纪大中十一年十月还列他兼修国史，有具体官名可核。崔铉和魏謩先后进呈会要与实录，崔慎由此时的兼衔说明仍有宰臣主持修史，不能据此推定他编过两年前已进呈的书。", "ann shenzhi early", "appointment_changed @v295_wenzong_records @v295_huiyao_presented", [xuan, cui, weimo]),
        ("从政事堂出掌东川", "他与萧邺曾同在翰林，后来在政事堂再度同列。列传以相互评价解释二人的政争。大中十二年二月崔慎由转为梓州刺史、东川节度使，制诰可核新职；其由京城中枢赴地方，不能用一条评价概括此前全部政事。", "shenzhi chron", "xiao_chancellor", [xuan, ye]),
        ("晚年的地方任命与东都分司", "本传记咸通初他历华州、河中，回朝入吏部，后因疾请退，授太子太保、分司东都。他出入方镇与中央多年，工部、礼部尚书和节度使分别有文书与职责。大中十年相位是宣宗朝的一段，晚年迁授应看懿宗时的记录。", "shenzhi", "appointment_changed xiao_chancellor", [xuan, "t_yizong"]),
    ],
    zi: [
        ("宝历进士如何走到州刺史", "夏侯孜字好学，谯人。旧传称宝历二年登进士第，先到方镇府任职，继而任婺州和绛州刺史。州刺史掌当地政务；接下来他进入京官序列，传记列有谏议、给事中等职。几种官职反映他经手事务范围逐渐变化。", "zi", "xiahou_accounts", [xuan, weiao]),
        ("御史台、刑部和户部有什么分工", "旧传记大中十年迁刑部侍郎，十一年兼御史中丞、尚书右丞，又移户部。由法司、监察走到财赋，在官历上有明确的次序。旧纪与编年载正月判户部，本传系二月。三条均指向接掌户部，月次保留各自来源。", "zi chron ann", "xiahou_accounts", [xuan, rang]),
        ("原来还考虑过韦澳", "编年写判户部有缺时，宣宗先问京兆尹韦澳，韦澳辞，以后出领河阳。接任者夏侯孜有御史中丞与尚书右丞履历。被问话、获任命和获得地方差遣分落在两人身上，可由此读出官员更换怎样经过若干程序。", "chron ann zi weiao", "weiao_capital xiahou_accounts", [xuan, weiao]),
        ("掌户部和领盐铁转运先后不同", "夏侯孜后来由兵部侍郎领盐铁转运。掌户部与转运使是两个差遣，既要查看同一人什么时候换任，也要看萧邺任相后仍判度支、刘瑑又接度支等记录。同年三套职司有人专领，交接不必同时发生。", "zi ann chron", "xiahou_accounts xiao_chancellor financial_rotation", [xuan, ye, liu]),
        ("《户部积欠奏》里是哪些旧账", "以后任延资库使时，他上奏所收钱绢有旧欠。奏文分列当年应纳、先前积欠和按两限送纳，提及岭南用兵动用户部钱物。各书传录数字有出入，从奏文可先确认他想把年度额度与补交旧欠分开办理。奏文还明说次年照旧在三月和九月两次送纳。", "arrears cash", "xiahou_accounts financial_rotation", [xuan, ye]),
        ("后来入相和出镇西川", "宣宗末、懿宗初是他进入政事堂并继续领使的阶段，本纪及列传对入相起点记法有异。咸通时他离朝镇西川，蜀地有饥与边事，后改河中。任内处境和后来的责诏各有材料，本传还载朝廷追责，改授太子少保、分司东都。财赋职的履历与西川任内的政绩各有记录。", "ann zi", "xiahou_accounts", [xuan, "t_yizong"]),
    ],
    ye: [
        ("衡州之前的进士与翰林经历", "萧邺字启之。新传记中进士，历监察御史、翰林学士，出为衡州刺史。衡州属地方任职，翰林则关乎皇帝身边的制诰。列传列其早期官序，具体调动年要再对编年与纪传。同朝的崔慎由也出入禁署与方镇。", "ye shenzhi", "appointment_changed", [xuan, shenzhi]),
        ("召还以后参与什么财赋事务", "传记载大中朝他自地方召回，任中书舍人，历户部侍郎及判本司。编年在相命讨论中称他为兵部侍郎、判度支。列传压缩了多次迁官，读当日所议的罢使问题应看编年如何记当时的职衔与差遣。", "ye chron ann", "appointment_changed xiao_chancellor", [xuan, zi]),
        ("大中十年相命停在哪一步", "宣宗当时拟命他为相，枢密使复问是否兼留度支。编年据此叙皇帝怀疑有人相助，改将相职授予崔慎由。原来拟定的名单与最终诏命须区别，此时萧邺仍未由这一次奏复获得同平章事。", "chron shenzhi ye", "appointment_changed", [xuan, shenzhi]),
        ("次年入相仍判度支", "大中十一年旧纪六月、编年七月都载萧邺由兵部侍郎、判度支进同平章事。承接财赋使职的结果和上一年传旨讨论恰可对照。到十二月罢判度支时，他仍列宰相；政事堂任职、兼财赋差遣分别会有始末。旧纪还记他十月兼集贤殿大学士，十一月兼工部尚书，两项兼衔各有月次。", "ann chron", "xiao_chancellor financial_rotation", [xuan, shenzhi, liu]),
        ("西川与河东都是以后的事", "新传称懿宗初离开中枢，带平章事衔出镇荆南，后来迁西川。南诏方面事后又调山南西道，随后回朝历户、吏部尚书，终又镇河东。方镇任命应按各次官衔读，不能把西川遇到的边情借来解释大中年间的拟相事件。", "ye ann", "xiao_chancellor", [xuan, "t_yizong"]),
        ("为什么以编年补列传", "萧邺本传篇幅短，记官历而不展开每道命令的传递。编年详记一次改命和次年授相，本纪可核官衔与月次。把拟命、拜相、去判度支三个阶段联读，可以看到同一人物在不同类型的史书中如何出现。", "ann chron ye shenzhi", "appointment_changed xiao_chancellor financial_rotation", [xuan, shenzhi]),
    ],
    lang: [
        ("从郑家与进士起步", "郑朗字有融，郑珣瑜子、郑覃弟。《旧唐书》记长庆元年登进士第，历右拾遗。郑覃后来以经学和开成石经见称，郑朗自己的履历还包括起居、监察和方镇。兄弟可沿家世相关，但各自所修书和所掌政事都有独立出处。", "lang", "@v43t_kaicheng_stone @v295_zheng_lang", [xuan, "t_zhengtan_tang"]),
        ("文宗想看起居注时如何作答", "在开成中任起居郎，郑朗记录文宗与宰臣议论节俭。文宗要求看刚才所记，郑朗最初援旧例说明史官直书的用意，后应要求呈进。全段见本传，保留他先引制度、皇帝再说明理由以及最后呈录的三步。文宗说自己担心日常闲话传世，望借看史官所记录的言辞自警。", "lang", "@v295_wenzong_records", ["t_wenzong", weimo]),
        ("由给事中到地方军镇", "会昌初郑朗任给事中，历华州、御史中丞和户部。大中朝又任定州，继迁汴州，分别主义武、宣武军镇。定州与汴州的行政、军务各有范围，回朝所领的度支、御史台等职也可从传文查到。", "lang ann", "@v295_zheng_lang zheng_first_reign", [xuan, weimo]),
        ("拜相在本纪和编年怎么写", "大中七年本纪记由御史大夫拜中书侍郎、同平章事。编年又在大中十年正月列工部尚书、同平章事。本传有工部、御史大夫和礼部等职的连叙。读者可以对照具体月份与官衔，材料对首次入相的系年并不完全相合。", "lang ann chron", "@v295_zheng_lang zheng_first_reign", [xuan, shenzhi]),
        ("离开相位时挂哪个东宫衔", "旧纪大中十一年写多次请告后在十月领太子少师；《资治通鉴》列太子太师。本传则将因疾辞位写于大中十年。不同文本共同保存离相和东宫师傅官，具体年份、品级须留异文，不从一条转录覆盖另一条。", "lang chron ann", "zheng_retirement", [xuan, ye]),
        ("郑朗与郑光两种身后记录", "宣宗本纪十一月在同段列郑朗与郑光身故，前者赠司空，后者因是皇帝舅父另有停朝和赠司徒。郑朗的政事堂履历，与郑光以外戚身份获得的礼遇可以并读。两人同姓，家世出处和朝廷礼遇须分别按人检索。", "ann lang rang", "zheng_retirement zheng_mourning", [xuan, guang]),
    ],
    ne: [
        ("从李建之家到中书舍人", "李讷字敦止。《新唐书》把他附于父李建传，记其进士及第，累迁中书舍人。中书舍人负责朝廷文书，上林湖一带窑业与浙东政务则是他后来赴任的地方背景。从京官到观察使，两种官职分别可从传与本纪核对。", "ne ann", "li_ne_commission", [xuan, rang]),
        ("任命列出越州与浙东两层", "旧纪载从华州出任越州刺史，兼浙江东道都团练观察等使。一张任命里有州与道，说明治所和辖境分别有官衔。越州城与道内的上林湖窑区各有两种地理尺度，不能用一个州名代指整个道的所有产业。", "ann ne kiln", "li_ne_commission", [xuan, cui]),
        ("被逐与受命为何年份相左", "《资治通鉴》大中九年七月先记军逐李讷，《旧唐书》却在十年正月才列授浙东。《新唐书》列传记先任后逐，未给具体年月。能确认他任浙东后被逐。编年所记事发时间与旧纪所列任命时间有异，须对照阅读。", "ann chron ne", "zhedong_mutiny li_ne_commission", [xuan, shenzhi]),
        ("军将与监军分别受处置", "编年称此后李讷贬为朗州刺史，监军王宗景同受处分。还记自今戎臣失律并坐监军，并以沈询接任。叙事中的性情判断来自史书，制度的改变可另从新敕确认。军乱过程和具体人员动向还需地方文书佐证。", "chron ne", "zhedong_account shen_replaces", [xuan, cui]),
        ("后来何以又领河南府", "列传说他被召为河南尹。久雨洛水暴涨，李讷到魏王堤察水，后来水毁民居，传记据此记当时对其才干的指摘。可核之处是这些灾情与官员行止见于传述；实际居民损失数量、河堤工料等没有在这条交代。传中另说杨收欲买他的旧宅被拒，所记又是他持守家产的一面。", "ne", "zhedong_account", [xuan, du]),
        ("晚年三任华州与治丧命令", "本传称李讷先后多次出任华州刺史，历兵部尚书，至太子太傅去世，遗命不请葬礼仪仗，辞赠谥。皇帝许其请。将其身后礼命、晚年官职和较早的浙东军乱连看，能明白一次贬调也不等于仕途结束。", "ne ann", "li_ne_commission zhedong_account", [xuan, rang]),
    ],
    weiao: [
        ("一部州郡手册如何留下敦煌残卷", "宣宗为了解州郡境土与风俗，命韦澳纂次，史书称《处分语》。艺文志另载《诸道山河地名要略》九卷。P.2511残本存第二卷和河东道内容，留下了地理条目与书尾。这些文字是后世所见的写卷，无法由编书年份直接定其抄写时间。", "chron book p2511 p2511_notes", "local_atlas", [xuan, zhong]),
    ],
    guang: [
        ("两个停朝日数怎样留在史书里", "《旧唐书》宣宗本纪记录郑光卒、停朝三日、赠司徒。李景让传保存议礼时援太后母丧停朝二日之例，并记宣宗允改。合读可以看到列传补足了奏议经过，同时保留两处不同的日数，不用列传写法抹去本纪文字。", "ann rang", "zheng_mourning", [xuan, rang]),
    ],
    bi: [
        ("先还邠州，再历昭义与河东", "大中九年，邠宁军以边地状况与军粮好转奉命还邠州。次年毕諴转任昭义，十一年十二月又出任河东。移回原治所和调往另一节镇是两种变化，可以由宁州、邠州、潞州和太原几处地点串出顺序。", "ann chron bi", "binning_return bi_zhaoyi financial_rotation", [xuan, liu]),
    ],
    rang: [
        ("议太庙四主到御史台议国舅丧", "大中十年他以吏部尚书议太庙祀序，朝廷令百官议而未定。次年改御史大夫，又以旧例谈郑光停朝的天数。《旧唐书》本纪和他的传记各有停朝日数，可从记录角度区分朝命、奏议和后来如何记入国史。", "ann chron rang", "rang_ancestral rang_censor zheng_mourning", [xuan, guang]),
    ],
    cui: [
        ("淮南饥荒后，从朝廷来到扬州", "大中九年淮南饥，有人离乡。编年记崔铉七月领淮南，旧纪八月列其新命全衔并载朝廷宴饯。此前他监修会要，此次转主一方军政。地方官的调换表示朝廷作出回应，受济人数与恢复情况仍要查当地材料。", "ann chron cui", "huainan_famine du_reassigned", [xuan, du]),
    ],
    zhong: [
        ("盐铁场官如何成为朝廷议题", "大中九年编年载柳仲郢领盐铁，随后从刘集案说明场官的职任。刘集懂医术，拟赴场务，柳仲郢以拟任与所长不同向皇帝奏止。宣宗改赐绢。传记中李商隐所佐的东川幕府，和柳氏回朝管盐铁是前后两段。", "ann chron zhong", "liang_grant @v295_zizhou_writing", [xuan, "t_lishangyin"]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v296_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=sources(keys)))
    extend(article, "sources", sources(" ".join(section[2] for section in sections)))
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (xuan, shenzhi, "856年由翰林户部经历入相的宰臣", "中途改拟相命的宣宗", "原定人选为萧邺。", "chron shenzhi"),
    (xuan, zi, "由御史台改任户部财计的夏侯孜", "授夏侯孜户部差遣的宣宗", "本纪、编年与本传月次不同。", "ann chron zi"),
    (xuan, ye, "曾拟拜相，后来兼度支入相", "先拟任又改命，次年授相的宣宗", "857年正式就任，另见罢判度支。", "ann chron ye"),
    (xuan, lang, "曾任起居郎、方镇和宰相的郑朗", "郑朗由方镇回朝时在位的宣宗", "入相及辞位在本纪、编年和本传中有异记。", "ann chron lang"),
    (xuan, ne, "曾领浙东而被军中逐出的李讷", "朝廷处理浙东逐帅时在位的皇帝", "浙东更帅后同时问责监军。", "ann chron ne"),
    (shenzhi, ye, "曾同在翰林、后来同列政事堂的萧邺", "曾在萧邺拟相命改时获授相位的崔慎由", "两人任职与史书所记的同列评价可分别读。", "chron shenzhi ye"),
    (zi, weiao, "曾获问是否接掌户部的京兆尹", "接掌户部事务的夏侯孜", "韦澳辞后出领河阳，夏侯孜入掌户部。", "ann chron zi weiao"),
    ("t_zhengtan_tang", lang, "曾任起居郎的弟弟郑朗", "曾参与奏进开成石经的兄长郑覃", "《旧唐书》卷一百七十三记兄弟任官。", "lang"),
]
period = "大中九至十一年及相关仕历"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append({"from": a, "to": b, "role": role, "inverse": inverse, "period": period,
                                 "note": note, "sources": sources(keys)})

ctx = tables["reignContexts"][xuan]
extend(ctx, "people", [row[0] for row in profiles])
extend(ctx, "sources", sources("ann chron p2511 kiln"))
for identifier, objects, keys in [
    ("v91t_dazhong_finance", [labor, famine, finance], "ann chron"),
    ("v91t_dazhong_recovery", [exams, atlas, altars], "ann chron p2511"),
    ("v295_weiao_capital", [atlas], "chron weiao"),
    ("v295_clergy_documents", [altars], "chron"),
    ("v295_monastery_census", [temples], "textiles"),
    ("v294_pei_transit", [famine, finance], "ann chron"),
    ("v43t_hehuang", [atlas, temples], "p2511 textiles"),
    ("v295_zheng_lang", [appointment], "ann chron lang"),
    ("v294_zongmi_stele", [altars], "chron"),
]:
    row = tables["events"][identifier]
    extend(row, "objects", objects)
    extend(row, "sources", sources(keys))
extend(tables["events"]["v295_zheng_lang"], "people", [lang])
tables["events"]["v295_zheng_lang"]["peopleRoles"][lang] = "旧纪所记获授同平章事者"

data["version"] = 270
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
