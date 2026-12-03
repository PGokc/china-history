#!/usr/bin/env python3
"""Develop the recapture of Chang’an and the first Guangqi year from chronicles, variant dates and archaeology."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (278, 279)
tables = {
    name: {row["person" if name in ("articles", "reignContexts") else "id"]: row for row in data[name]}
    for name in ("sources", "people", "events", "objects", "articles", "reignContexts")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        field = "person" if table in ("articles", "reignContexts") else "id"
        tables[table][identifier] = {field: identifier}
        data[table].append(tables[table][identifier])
    row = tables[table][identifier]
    row.update(fields)
    return row


def extend(row, field, values):
    row[field] = list(dict.fromkeys(row.get(field, []) + list(values)))


def key(name):
    return name[1:] if name.startswith("@") else "v305_" + name


def keys(names):
    return [key(name) for name in names.split()]

for name, title, url, note in [
    ("campaign", "《资治通鉴》卷二百五十五·中和三年及四年上", "https://zh.wikisource.org/wiki/資治通鑑/卷255", "载关中诸军反攻、陈州守御、峡路贡赋及上源驿争端。"),
    ("return", "《资治通鉴》卷二百五十六·中和四年下至光启", "https://zh.wikisource.org/wiki/資治通鑑/卷256", "载黄巢败亡、长安修葺、还京改元、河中两池与沙苑战事。"),
    ("old", "《旧唐书》卷十九下·僖宗本纪中和三年至光启", "https://zh.wikisource.org/zh-hans/舊唐書/卷19下#中和三年", "参校收复长安、黄巢首级、返京、改元与再赴凤翔的日月。"),
    ("variants", "《资治通鉴考异》卷二十五", "https://zh.wikisource.org/zh-hans/資治通鑑考異/卷25", "列《续宝运录》、旧纪、旧传和新传对黄巢之死及献首的不同记法。"),
    ("new_huang", "《新唐书》卷二百二十五下·黄巢", "https://zh.wikisource.org/zh-hans/新唐書/卷225下", "载狼虎谷的不同经过，与编年及旧传并读。"),
    ("poem", "数字藏经洞·《秦妇吟》P.3381", "https://cave17.e-dunhuang.com/item/FRA.BNF.Pel%403381%40WX.Chs.html", "查看写本影像、编号、材质和收藏机构。藏法国国家图书馆。"),
    ("poem_study", "Christopher M. B. Nugent·The Lady and Her Scribes", "https://www11.ihp.sinica.edu.tw/storage/w2_file/1432GFwrQkN.pdf", "据多种敦煌本考察《秦妇吟》的抄手、异文及P.3381卷尾纪年。"),
    ("edict_archive", "数字藏经洞·僖宗还京师大赦诏 P.2696", "https://cave17.e-dunhuang.com/item/FRA.BNF.Pel%402696%40WX.Chs.html", "法国国家图书馆藏墨书残卷，可核写本影像与编号。"),
    ("catalog", "国际敦煌项目·伯希和汉文写本目录", "https://idp.bl.uk/references/PelliotChinois_II/?page=9", "著录P.2696首尾残缺及中和五年三月十四日，又载P.2700《秦妇吟》残卷及P.3381。"),
    ("books", "陈尚君《唐柳玭〈柳氏叙训〉研究》", "https://www.ch.ntnu.edu.tw/BOC/downloadfile.php?issue_id=17&paper_id=126&periodicalsPage=3#page=8", "据传本及宋人转引辨析柳玭家训，辑录其在中和三年于成都所见的印本类别。"),
    ("cal", "中国哲学书电子化计划·光启元年十二月历日", "https://ctext.org/date.pl?day=13&entityid=5410&if=gb&month=12&year=1", "光启元年十二月乙亥为二十五日，对照公历886年2月，供区分唐历年与公历年。"),
]:
    put("sources", key(name), title=title, url=url, note=note)

xi, huang, ke, tian = "t_xizong", "t_huangchao", "t_likeyong", "t_tianlingzi"
wen, rong, duo, fu = "t_zhuwen", "t_wangchongrong", "t_wangduo_tang", "t_yangfuguang"
ji, rang, chen, cun = "t_zhouji_zhongwu", "t_shangrang", "t_chenjingxuan", "t_wangchucun"
zhao, shi, qin, hui, hou, wei = "t_zhaochou", "t_shipu", "t_qinzongquan", "t_wanghui_xizong", "t_gaorenhou", "t_weizhuang"
profiles = [
    (zhao, "赵犨", "中和年间守陈州、组织储粮与防守", "黄巢退出关中后，赵犨在陈州拒守。各路援军次年攻太康、西华后，陈州解围。"),
    (shi, "时溥", "由感化军领兵、参与解陈州围的徐州节帅", "收纳尚让及所部，派兵追击黄巢，向成都行在报告其死；后来奉命讨秦宗权。"),
    (qin, "秦宗权", "由蔡州刺史、奉国节帅转为拥兵称帝者", "曾与杨复光联合出兵，也曾与黄巢合围陈州。黄巢败亡后，仍由蔡州攻诸镇。"),
    (hui, "王徽", "僖宗朝宰相，长安收复后任留守并修京城", "长安失守时受齐方逼任，后逃河中。883年受命留守，884年兼知京兆，招还流民并修复宫室。"),
    (hou, "高仁厚", "中和年间恢复峡路、后领东川的军将", "曾参与镇压阡能。883年受陈敬瑄遣平峡路，884年讨不受代的杨师立并获授东川。"),
    (wei, "韦庄", "晚唐诗人，《秦妇吟》的作者", "长篇叙事诗《秦妇吟》借流离女子讲述长安战乱。作品开篇系于中和三年，较完整的敦煌抄本成于905年。"),
]
for pid, name, call, summary in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=None,
        dynasty="tang", era="晚唐", kind="人物", temple="", reign="", sources=keys("campaign return old"))

readings = [
    ("capital", "长安收复后，居民何时能回来", "883年军队入城、884年修城、885年还京", "book.closed", [xi, ke, hui, huang], "campaign return old @v304_migration", [
        ("收复京城发生在哪一年", "中和三年，唐方各路先后在沙苑、梁田陂、华州和渭南交战，李克用等由光泰门入长安，黄巢经蓝田向东。883年夺回京城，与881年官军一度入城又失守属于两次反攻。"),
        ("胜报之外，留守接手了什么", "编年在胜报之后还记官军入城劫掠。至于焚毁责任，编年同时写黄巢撤离时焚宫室、诸军随后掠城；旧纪强调诸道兵争货及纵火。王徽留守，与田从异安排防卫。次年王徽兼知京兆，招抚流散人口并修葺宫室，史书只说户口稍归。"),
        ("皇帝为什么两年后才进城", "883年唐廷仍在成都，次年关东诸镇才上表请返，僖宗到885年春才由成都经凤翔返京。史书记入城时荆棘满城，和先前只完成部分修葺相合。军事收复、家户回流及临朝恢复有不同时间。"),
    ]),
    ("city_siege", "陈州如何支撑近三百日的围困", "刍粟储备、城内外人口和诸道援军", "book.closed", [zhao, shi, qin, huang, ke], "campaign return old variants", [
        ("陈州在围城前做了哪些准备", "赵犨判断黄巢撤出长安后可能东来，先修城壕、整器械、蓄刍粟，并令近郊有资粮的居民入城。编年所写六十里是史书口径，不能据以推定城外村民全部撤入。孟楷在项城败亡后，黄巢与秦宗权合兵围城。"),
        ("近三百日是怎样算的", "编年以883年六月起围、884年四月解围为主线，称将近三百日。围军又向附近州县劫掠，史籍留下极端饥荒及掳人的记述。守军储粮亦近见底。精确死亡人数及所谓每日消耗量缺少同时期记录。"),
        ("哪些力量使围军后撤", "赵犨向邻道求援，忠武周岌、宣武朱全忠和徐州时溥等参战，后又求李克用增援。884年四月诸军攻太康和西华，围军后移，陈州方解围。王满渡及狼虎谷发生在解围以后。"),
    ]),
    ("death", "黄巢死于狼虎谷，史书为何有异记", "王满渡、瑕丘、死讯与献首", "book.closed", [huang, rang, shi, ke], "campaign return old variants new_huang", [
        ("陈州围解以后军队怎样离散", "黄巢撤离陈州后转向汴州。编年记李克用在中牟北王满渡击破其部；尚让降时溥，葛从周等另投朱全忠；黄巢继续向东，李克用追至冤句后因人马疲乏、粮尽返兵。"),
        ("狼虎谷经过为何有两种写法", "《资治通鉴》记884年六月武宁将李师悦和尚让追击黄巢，黄巢在狼虎谷被外甥林言所杀。《新唐书》则写黄巢先自刎未死，林言再杀之。《考异》还保留别录的自杀说。败亡有多书可证，最后经过仍有异说。"),
        ("献首日期能否当作去世日期", "编年将狼虎谷一事列在六月丙午，而把时溥遣使至成都献首列在七月壬午。旧纪七月又有另一记法。《考异》把战地取首、送达徐州及奏献行在分处讨论。三环相隔时日，不能以一日覆盖全程。"),
    ]),
    ("offices", "上源驿之后，唐廷怎样处理两镇控诉", "汴州冲突、河东奏报与回避裁断", "book.closed", [ke, wen, xi], "campaign return old", [
        ("共同作战之后为何在汴州出事", "884年解陈州围和追击黄巢之后，李克用经过汴州，应朱全忠所邀入城，宿上源驿。编年载宴后驿舍受围，李克用突围，史敬思等遇害。战地同盟并没有消除两镇对军队和辖境的争执。"),
        ("两份记述如何说明谁下令", "编年叙朱全忠与杨彦洪合谋围驿，也记朱全忠事后移书否认知情，把事归到杨彦洪和朝廷来使。李克用上奏请调查，并报随从、牌印等损失。几项材料各有立场，不能将被引述的一方说法当成独立裁断。"),
        ("朝廷最后给了什么回应", "编年记朝廷以战乱初平为由遣人和解，李克用多次请求问罪未获支持。次年河中盐利争执发兵时，他又提到汴州旧怨。上源驿不是河中争盐的唯一原因，朝廷对两事采取的处置也不同。"),
    ]),
    ("salt", "河中两池盐利如何牵动神策军", "上供锐减、安邑解县与换帅", "book.closed", [rong, tian, ke, cun], "return old @v304_capital @v302_tian_old", [
        ("朝廷为何盯住两池", "僖宗还京时，多数藩镇掌握本地租税，州县上供减少。编年把度支所收不足与禁军赏给拖延相联。安邑、解县两池曾隶盐铁，河中军在中和年间掌其利，仍按编年所记按年送盐供朝廷。"),
        ("田令孜奏准的是何差遣", "885年田令孜先提两池复归盐铁，又自行兼两池榷盐使，拟用其收益养军。王重荣多次上章反对。旧传着重写盐课拟归神策，编年较细叙盐铁旧制、专使任命及此前河中自留，两种材料可对照收钱与用钱的层次。"),
        ("改任诏书为何没有交接成功", "唐廷拟将王重荣移泰宁，王处存接河中，齐克让接义武。王重荣不走，王处存也以新退幽、镇来兵、旧镇防守未稳为由陈情。换帅旨意未成为实际交割。其后河中求李克用援助，双方在沙苑对峙。"),
    ]),
    ("sha", "两次沙苑交兵，对手为何不同", "883年反攻长安与光启岁末的河中冲突", "book.closed", [ke, rong, wen, tian, xi], "campaign return old cal", [
        ("第一次沙苑在对大齐作战中", "中和三年初，李克用所部击黄揆、进屯沙苑，编年此后另记梁田陂合兵及进逼华州。河中、义武、忠武等军当时一起抵抗黄巢。在地图上找到同一处地名，仍须核对日期和敌我。"),
        ("第二次沙苑为何是旧盟友之间交兵", "光启元年河中两池争执后，田令孜使朱玫、李昌符等和禁军赴沙苑，王重荣则请李克用来援。癸酉交战后朱玫、李昌符军败退，接着田令孜奉僖宗离开长安。汴州旧怨和禁军赏给都可见于争端前后。"),
        ("光启元年岁末已是什么公历时间", "旧纪以辛亥为十二月朔，故癸酉是十二月二十三日，乙亥是二十五日。按公历，前者在886年1月底，后者在2月初；传统纪年仍属光启元年。先行去凤翔与光启二年继续经散关、西赴兴元是两个行程。"),
    ]),
    ("shu", "峡路受阻时，成都为何缺盐缺俸", "川峡运输、地方盐井和东川换帅", "book.closed", [chen, hou, xi], "campaign return old @v304_capital", [
        ("江淮来路受阻有什么影响", "883年编年载韩秀升、屈行从据峡路，来自江淮的贡赋受阻，成都百官无俸；云安、淯井运路不同程度受阻，民间缺盐。峡江水运同时运送钱粮、官用物资和日用品。"),
        ("峡道复开与盐价恢复能否同时确定", "编年叙高仁厚受命进击，春夏间俘获两名首领并送交行在。官书能核行营的胜报和首领处理，现有材料不能用这一胜报计算各地盐价或补齐百官俸给的时间。885年河中争的是安邑、解县盐池，和峡区盐井各属不同路线。"),
        ("峡路功劳怎样连到梓州围城", "翌年，东川杨师立听闻陈敬瑄拟以东川赏高仁厚，朝廷召杨师立另任，杨拒代起兵。高仁厚后来围梓州，杨师立死、其将出降，朝廷授高仁厚东川节度。西川举荐、诏令与地方军接管分别有行动和日期。"),
    ]),
    ("guards", "从忠武八都到随驾五都", "杨复光身后、鹿晏弘与兴元交通", "book.closed", [fu, ji, tian, "fd_fs_wangjian"], "campaign return old @v303_fu_bio", [
        ("八都是哪一时期的队伍", "杨复光早先将忠武方面兵马编为八都，王建、鹿晏弘等在其列。883年杨复光卒于河中，各部开始分散。鹿晏弘率兵南下，最后逐牛勖据兴元。此时的行动并未自动延续其在关中行营时的指挥体系。"),
        ("在兴元被任官的人到任了吗", "编年记鹿晏弘以王建等领所属州的刺史名号，却不遣之官。王建、韩建等与鹿氏彼此生疑。官称可以出现于记载，却不能替代是否赴州、由谁统兵或在何处领粮的实际记录。"),
        ("五都如何转到行在", "884年十一月，田令孜招王建、韩建、张造、晋晖、李师泰等赴成都，各领本众，受赐与及授卫将军，号随驾五都。鹿晏弘随后离兴元，东行并一度据许州。八都和五都是不同阶段的军队组织，成员部分重叠。"),
    ]),
    ("poem", "《秦妇吟》敦煌写本", "诗中中和三年与写卷天复五年", "book.closed", [wei, huang, hui], "poem poem_study catalog @v304_migration", [
        ("谁在诗里讲述长安的灾难", "韦庄的长篇叙事诗《秦妇吟》以中和癸卯春三月（883）为叙事开端，在洛阳一带由叙述者遇见一位来自秦地的女子。诗让女子回顾居城、失散、饥困和出逃的经历。这一声音为理解战争体验提供了线索，人物仍是文学叙事中的角色。"),
        ("905年标在卷子的什么地方", "法国国家图书馆藏P.3381为敦煌纸本墨书，卷末记天复五年乙丑及抄手张龟。这里沿写本所书年号，乙丑通常折列905年，也就是中原通行纪年的天祐二年。它晚于诗中的883年，给出的是抄写年代而非诗中遭遇发生的年份。"),
        ("为什么要把几件敦煌抄本并读", "P.3381保存较完整，目录另记P.2700末残。校勘能比较文字、题名和抄手所留信息。诗里的街巷、饥饿和出逃可以同编年以及王徽招抚记录对读，用来看同一战争的不同记述，不能把诗句直接当成精确人口或物价统计。"),
    ]),
    ("edict", "敦煌写本中的僖宗还京大赦诏", "中和五年三月十四日与光启改元", "book.closed", [xi, hui], "edict_archive catalog return old", [
        ("一份还京诏为什么藏在敦煌", "P.2696出自莫高窟藏经洞，今藏法国国家图书馆。国际敦煌项目著录为纸本墨书卷、首尾俱缺，背面还能见到模糊朱印。保存地点说明这里留存过唐朝诏令的文本，流转的具体路线和抄手须另有证据。"),
        ("诏上的日子与编年对得上吗", "目录据残卷记中和五年三月十四日为赦令生效之期。旧纪载三月丁卯到京、己巳御宣政殿大赦并改元光启；当月丙辰朔，己巳正是十四日。卷子沿用中和五年，并不和当天改用光启的纪年相矛盾。"),
        ("一纸诏书能证明恢复到什么程度", "写本可与纪事互证返京赦令及其日期。目录还提到它与《全唐文》所录同类德音相近；传世同名或近名文书不宜直接视作残卷缺页。王徽招还居民、修宫室另见编年，复业规模与具体赦免是否执行也要分别求证。"),
    ]),
    ("printing", "柳玭在成都看到哪些印本", "家训所见书肆与樊赏家历", "book.closed", [xi, chen], "books @v304_fan @v303_calendar_print", [
        ("是在官署还是市面阅书", "据宋人《爱日斋丛钞》转引的柳氏家训序，中和三年夏，柳玭任中书舍人，休假时在成都重城东南阅书。书肆见闻说明士人可以在官署以外接触印本。它的传本来源应和出土书卷分开。"),
        ("哪些书能进入这个书市", "转引材料说其中有字书、小学书，也有占梦、相宅及星占等书，多为雕版印纸。这里的小学指文字、音韵、训诂一类学习，不能理解成今天的小学教科书。见到的书类也不代表整座城市所有印坊的产量。"),
        ("有实物能和这段见闻对读吗", "882年成都樊赏家历在敦煌保存，残卷有可辨署名，又有英国图书馆目录研究印版的说明。柳玭次年的书肆见闻和前一年的这件历书可相互补充，一件说明成都有印书可读，另一件能循署名追索其制作地域及后来保存地。"),
    ]),
]
for name, title, subtitle, symbol, people, refs, sections in readings:
    put("objects", key("obj_" + name), title=title, subtitle=subtitle, symbol=symbol,
        body="\n\n".join(part for section in sections for part in section), note="",
        people=people, sources=keys(refs), dynasties=["tang"], hasReadingSections=True)

event_rows = [
    ("sha_retaking", 883, "中和三年正月", "军事", "李克用进屯沙苑，获东北面行营都统差遣",
     "编年记李存贞在沙苑先败黄揆，李克用再进屯。王铎承制以李克用统东北面，另定杨复光等监军差遣。", "此时各路对付黄巢，和光启元年河中与禁军在沙苑交战不同。", "campaign old", {ke: "进屯沙苑", duo: "承制授职", fu: "任东面监军"}, "sha capital"),
    ("duo_retired", 883, "中和三年正月", "政治", "王铎罢行营兵权，令赴义成",
     "编年在本年正月叙朝廷令王铎实赴义成节镇，崔安潜另调；从前统诸道之任至此解除。", "正月更换行营首脑早于四月长安收复。编年关于田令孜动机的描述是史家叙述。", "campaign old @v302_wang_paper", {duo: "解除都统差遣", fu: "新任东面都统监军", tian: "参与人事调配"}, "capital sha"),
    ("liangtian", 883, "中和三年二月", "军事", "河中、易定、忠武诸军会战梁田陂",
     "李克用进乾干坑，同河中、易定、忠武军会合。编年写次日击败尚让等部，齐军其后又袭据华州。", "一次野战取胜并未终结华州的争夺，后续还有进围和夺取州城。", "campaign old", {ke: "领河东方面军", rong: "河中军节帅", cun: "易定军节帅", rang: "齐方领兵者"}, "capital sha"),
    ("gorge_tribute", 883, "中和三年二月段（编年）", "经济", "峡路受阻，成都百官乏俸、商民缺盐",
     "韩秀升、屈行从据峡路，江淮贡赋不达，编年又记云安、淯井路不通。陈敬瑄奏命高仁厚率兵。", "同一通道承载税赋与盐运，阻断影响官署支俸和市民日用。", "campaign return", {chen: "遣将恢复通道", hou: "获命赴峡路"}, "shu"),
    ("huazhou", 883, "中和三年三月癸巳（编年）", "军事", "李克用等拔华州，黄揆弃城",
     "编年先记二月黄揆等袭据华州，后有诸军进围、零口败齐援、三月拔华州。", "二月齐方入据与三月唐方攻取的方位相同，结果相反。", "campaign old", {ke: "由围州转为攻取", rong: "早先与河东军战于零口", rang: "曾赴援华州"}, "capital sha"),
    ("wen_commission", 883, "中和三年三月（编年）", "政治", "朱全忠获授宣武节度，待克复后赴镇",
     "编年记朱全忠由河中行营招讨副使获授宣武节度，命待克复长安后再赴镇。", "授节时尚在关中军中，七月至汴州是另一个时点。", "campaign old", {wen: "受宣武节度差遣"}, "offices capital"),
    ("poem_setting", 883, "中和三年春三月（诗中时间）", "文化", "《秦妇吟》从中和癸卯写起",
     "韦庄的叙事诗以中和三年洛阳一带为开端，让流离的秦地女子讲述早先长安陷落、饥困和逃亡。", "诗叙时间归883年，藏经洞P.3381所见张龟抄本则署晚出的天复五年乙丑。", "poem poem_study catalog", {wei: "长篇叙事诗作者", huang: "诗中战乱所涉领袖"}, "poem @v304_obj_civilians"),
    ("gorge_receipt", 883, "中和三年四月（编年）", "军事", "高仁厚平峡路，韩秀升等被押送行在",
     "编年叙高仁厚重整峡路官军，韩秀升和屈行从随后被部众拘执送出，四月献于行在。", "可核战事和首领处置，盐货何时恢复常量仍须另证。", "campaign old", {hou: "西川行军司马", chen: "镇西川的节度使"}, "shu"),
    ("capital_recaptured", 883, "中和三年四月甲辰", "军事", "李克用等由光泰门入长安",
     "诸路在渭南等地连战，编年记甲辰李克用等入长安，黄巢撤出后向蓝田、商山转移。", "军队攻入京师在883年，僖宗还京在885年。此前881年一度入城旋败另有记录。", "campaign return old", {ke: "领兵入光泰门", huang: "由关中东撤", rong: "河中军节帅"}, "capital @v304_obj_civilians"),
    ("capital_ransacked", 883, "中和三年四月（收复后）", "社会", "长安再遭诸军劫掠，宫室坊居受损",
     "编年在收复京师条还写诸道兵入城后暴掠，并称黄巢离城时焚宫室；旧纪较强调官军争货和纵火。", "不以战果代替城市状况。诸书记述的破坏比例不可换成精确房屋或人口数。", "campaign return old @v304_migration", {ke: "参战诸军统帅之一", huang: "撤出长安的首领", hui: "随后承担留守事务"}, "capital poem"),
    ("hui_guard", 883, "中和三年四月（编年）", "政治", "朝廷命王徽、田从异布置长安防卫",
     "杨复光报捷后，成都行在令忠武等军留防，由大明宫留守王徽与京畿制置使田从异部署。", "朝廷本身仍在蜀。留守部队、地方行政和皇帝所在并未在同一日移回。", "campaign return old", {hui: "大明宫留守", fu: "遣使报捷", xi: "从行在颁诏"}, "capital"),
    ("xiangcheng", 883, "中和三年夏（编年）", "军事", "孟楷先攻蔡州，继在项城败于赵犨",
     "黄巢出关后遣孟楷进兵，秦宗权初战不利，后称臣与黄巢合兵。孟楷转攻陈州，在项城败亡。", "蔡州转向和围攻陈州是两段史事，秦宗权此前也曾与唐方合军。", "campaign return old", {qin: "由抵抗转为联兵", huang: "遣孟楷为先锋", zhao: "率陈州军迎战"}, "city_siege"),
    ("prepare_chen", 883, "中和三年夏（围城前）", "经济", "陈州修城积粮，近郊有资粮居民入城",
     "编年记赵犨在黄巢东走前修城壕、整器械及蓄刍粟，令近郊有资粮的居民移入。", "此为有条件的搬迁措施，史文不足以确认入城户数或城外所有人口去向。", "campaign old", {zhao: "组织备荒与守御"}, "city_siege"),
    ("chen_siege", 883, "中和三年六月（编年）", "军事", "黄巢与秦宗权合兵围陈州",
     "孟楷在项城败后，黄巢屯殷水，与秦宗权军围陈州，城北筑营作持久之计。赵犨守城并屡次出战。", "围困延至次年。粮源、民户和损失宜分读，不能以告捷或极端记述估算全部人口。", "campaign old", {huang: "合兵围城", qin: "蔡州合兵一方", zhao: "守陈州"}, "city_siege"),
    ("chengdu_print", 883, "中和三年夏（柳氏见闻）", "文化", "柳玭在成都重城东南读到雕版书",
     "宋人所引柳氏家训序记其休假时阅书，见字书、小学及历算卜占类印本。", "与882成都樊赏家历的实物并读，分辨市场见闻、出书署记和流传地点。", "books @v304_fan @v303_calendar_print", {xi: "驻成都行在时在位"}, "printing @v304_obj_fan"),
    ("wen_bian", 883, "中和三年七月丁卯（编年）", "政治", "朱全忠到汴州接宣武节镇",
     "此前三月受命，长安克复后离开关中，七月至汴。编年记汴宋连饥、军需乏和邻军压力并存。", "到镇时间与此前朱温归降、赐名和授节分开。", "campaign old", {wen: "到汴接管宣武"}, "offices @v304_obj_switch"),
    ("ke_hedong", 883, "中和三年七月（编年）", "政治", "李克用获河东节度，郑从谠召赴行在",
     "李克用由长安退往雁门，朝廷令其继郑从谠镇河东。编年另记他对旧镇军民发安抚榜。", "在关中领行营与后来领河东藩镇是不同差遣。", "campaign return old", {ke: "接任河东", "t_zhengcongdang": "被召回的河东前帅"}, "sha offices"),
    ("fu_death", 883, "中和三年七月（编年）", "社会", "杨复光卒于河中，所部八都开始分散",
     "编年记杨复光病卒后，旧部鹿晏弘等各率众离散。旧传在月次上有不同写法。", "军队组织并未完整移交，部分旧将后来转至兴元和成都。", "campaign old @v303_fu_bio", {fu: "此前参与重编忠武八都", tian: "后来接纳部分旧部"}, "guards"),
    ("chen_appeal", 883, "中和三年岁末（编年）", "政治", "赵犨遣人向邻镇求援",
     "陈州派人间道告急，周岌、时溥、朱全忠等响应。编年同时记宣武与齐军在鹿邑一带交战。", "联系邻镇和援军真正抵达并解除州城围困存在时间差。", "campaign old", {zhao: "遣使求援", shi: "发援军", wen: "发宣武兵", ji: "发忠武兵"}, "city_siege"),
    ("lu_xingyuan", 883, "中和三年十二月（编年）", "军事", "鹿晏弘逐牛勖据兴元，自称留后",
     "杨复光旧部鹿晏弘率兵南下过襄邓等州，最后夺兴元。朝廷次年正月另以其为留后。", "据府与获朝命有先后，行在和京师之间的兴元因之易手。", "campaign return old", {fu: "与其旧部兵源相关", xi: "仍在成都的唐朝皇帝"}, "guards"),
    ("other_bridge", 884, "中和四年二至三月", "军事", "李克用改由陕、河中东出以援陈许",
     "编年载李克用出天井关后，诸葛爽称河桥未修并以兵据守，李克用另由陕、河中渡河。旧纪三月另记东下洛阳。", "动员援军与通行各州需要地方协调，召令不能直接变成某一条行军线。", "campaign old", {ke: "改道援陈许", shi: "与诸将请求河东支援", wen: "参与请援"}, "city_siege"),
    ("yang_refuses", 884, "中和四年二至三月（编年）", "政治", "杨师立拒绝离开东川，并向行在发檄",
     "朝廷召东川节帅杨师立为右仆射，杨拒不受代，举兵声讨陈敬瑄。行在随后削其官爵，以高仁厚领东川留后出兵。", "改官旨意未能完成交接，转为东西两川军事冲突。", "campaign return old", {chen: "西川节帅、被杨师立声讨", hou: "奉命领留后进兵"}, "shu"),
    ("chen_ends", 884, "中和四年四月", "军事", "援军攻太康、西华，陈州解围",
     "编年记李克用会合许、汴、徐、兖兵，先攻太康，再攻西华，黄巢退。旧纪又提及夺取围军刍粟。", "解围结束陈州长期被攻，但黄巢尚有军队继续东进。", "campaign old", {zhao: "守城至援军到来", ke: "会诸道军", shi: "徐州援军节帅", huang: "退离陈州"}, "city_siege death"),
    ("wangman", 884, "中和四年五月戊辰（编年）", "军事", "李克用追至王满渡击破黄巢军",
     "编年记黄巢退至中牟北王满渡时遭唐军击败，随后各部大规模离散。", "此时陈州已经解围，黄巢并未在王满渡身亡。", "campaign return old", {ke: "追击河东军统帅", huang: "溃退", rang: "战后转向徐州"}, "death"),
    ("rang_defects", 884, "中和四年五月（编年）", "政治", "尚让降时溥，另有齐将投朱全忠",
     "编年在王满渡战后记尚让率部归时溥，葛从周等率众归宣武。", "降向不是同一处；所在队伍后来还可能参加追捕黄巢。", "campaign return old", {rang: "归时溥", shi: "受降一方", wen: "另收齐军降将"}, "death"),
    ("grain_return", 884, "中和四年五月（编年）", "经济", "李克用追至冤句，因人马疲惫粮尽回师",
     "编年叙黄巢所部继续东走，河东骑兵追至冤句，马匹与口粮难续。李克用退往汴州裹粮。", "粮运限制作战半径，也解释为何狼虎谷末段追击另由徐州方面参与。", "campaign return old", {ke: "追至冤句后返", shi: "其军在后段追击"}, "death offices"),
    ("inn", 884, "中和四年五月甲戌（编年）", "军事", "李克用在汴州上源驿遭围后脱身",
     "解陈围后李克用经过汴州，编年记其在上源驿遇袭，史敬思等遇害。朱全忠事后致书否认预知。", "围袭、遇害和奏报有线索，各方关于下令责任的说法应分别注明。", "campaign return old", {ke: "入驿后突围", wen: "宣武节帅，另有事后回书"}, "offices"),
    ("wolf_valley", 884, "中和四年六月丙午（编年）", "军事", "黄巢在狼虎谷败亡",
     "编年记武宁将李师悦和尚让追击，黄巢到狼虎谷被林言所杀。《新唐书》在林言之前另写自刎未死。", "记死亡地点与当事人之外，仍须保留最后经过的异说。赴成都献首在后。", "return old variants new_huang", {huang: "狼虎谷败亡", rang: "参与徐州方面追击", shi: "武宁节帅"}, "death"),
    ("hou_zizhou", 884, "中和四年六月（编年）", "政治", "梓州围城结束，高仁厚获授东川节度",
     "编年记高仁厚围梓州，杨师立死，郑君雄出降，行在授高仁厚东川节度。关于杨师立最后时刻，奏报措辞和编年详叙有别。", "前任拒代至新帅正式授节，发生于朝廷尚在成都时。", "campaign return old", {hou: "东川围城与授节", chen: "同时在西川掌军"}, "shu"),
    ("head_report", 884, "中和四年七月壬午（编年）", "政治", "时溥遣使向成都行在献黄巢首级",
     "编年六月写狼虎谷死讯，七月另写成都行在受献。旧纪将七月有关林言的报告另行归日。", "死讯、军镇收受与朝廷受献是不同记录，不能全部归到同一日。", "return old variants", {shi: "派使上献", xi: "成都行在受献", huang: "此前已败亡"}, "death"),
    ("inn_appeal", 884, "中和四年七月段（编年）", "政治", "李克用多次奏请追查上源驿事件",
     "编年记李克用回晋阳后报随从与牌印损失、请问责朱全忠；朝廷遣使和解，未同意他自行发兵讨伐。", "奏表中的损失数字出自一方，朝廷的调停亦未使双方真正和解。", "campaign return old", {ke: "上奏请问罪", wen: "被指涉一方", xi: "令使调停"}, "offices"),
    ("zhaohui_return", 884, "中和四年九月（编年）", "社会", "王徽兼知京兆，招抚流散居民",
     "此前已有大明宫留守王徽。次年兼知京兆尹，招抚流散、修葺宫室，编年只说户口稍归。", "复业是逐步实现的事，户口稍归不表示所有坊市恢复或居民悉数返家。", "return old @v304_migration", {hui: "主持招抚和修葺", xi: "尚在蜀中"}, "capital"),
    ("please_return", 884, "中和四年十月（编年）", "政治", "关东藩镇上表请僖宗还京",
     "在长安收复约一年半后，关东诸镇请僖宗回到京师。行在仍保持在成都，返程在次年开始。", "邀约、启程与实际进入长安分别记录。", "return old", {xi: "受表请还京", hui: "京城已有招抚修葺"}, "capital edict"),
    ("fivedu", 884, "中和四年十一月（编年）", "军事", "王建、韩建等赴行在后号随驾五都",
     "编年记王建、韩建、张造、晋晖、李师泰由鹿晏弘军转赴成都，田令孜收为假子，使各领其众。", "这次编组与早年杨复光八都不同。五都中的名字也分别接向其后的地方势力。", "return old @v303_fu_bio", {tian: "招揽并编组", "fd_fs_wangjian": "五都之一"}, "guards"),
    ("duo_dead", 884, "中和四年岁末（编年）", "社会", "王铎赴义昌途中遇害",
     "编年记王铎转义昌，经过魏州时被乐彦祯之子乐从训袭杀，从者也多遇害；地方奏报又称盗杀。", "官员调任后的实际路途存在风险。袭杀叙事与节镇的奏报有不同说法。", "return old @v302_wang_paper", {duo: "赴任途中遇害", xi: "调度仍在行在的皇帝"}, "guards offices"),
    ("qing_lingnan", 884, "中和四年岁末（编年追叙）", "社会", "黄巢败亡后蔡州兵仍进攻邻道",
     "编年回叙秦宗权遣各将出兵荆襄、洛阳及江淮等地，州镇防守和民居受毁各有记载。", "884年黄巢败亡与蔡州军继续战争是两条相接的线，不能用同一结束时间。", "return old new_huang", {qin: "黄巢败后继续扩兵", huang: "此前败亡者"}, "city_siege death"),
    ("depart_shu", 885, "中和五年正月己卯", "政治", "僖宗从成都启程还京",
     "编年记启程时陈敬瑄送至汉州而还，二月份车驾才到凤翔。", "正月出蜀、二月凤翔和三月长安是连续但不同的节点。", "return old", {xi: "由成都出发", chen: "送至汉州"}, "capital edict"),
    ("boss_claim", 885, "光启元年三月段（编年）", "政治", "秦宗权称帝，唐廷命时溥讨蔡州",
     "编年在僖宗返京改元后记秦宗权称帝、置百官，又记命武宁节帅时溥领蔡州四面行营都统。", "蔡州扩张和唐军调兵延续了黄巢败亡后的战争，讨伐在黄巢败亡后继续。", "return old new_huang", {qin: "在蔡州称帝", shi: "受命领诸面招讨", xi: "返京期间任命"}, "city_siege death"),
    ("return_capital", 885, "中和五年三月12日", "政治", "僖宗经凤翔返抵长安",
     "旧纪与编年均以三月丁卯记到京。旧纪记当月丙辰朔，丁卯为十二日。史书描写宫城街巷荒废。", "883年军事收复与885年车驾进城不同，处于光启改元之前。", "return old catalog", {xi: "到京的皇帝", hui: "此前已修葺京师"}, "capital edict"),
    ("guangqi", 885, "中和五年三月14日", "文化", "还京大赦，改中和五年为光启元年",
     "旧纪三月己巳记僖宗御宣政殿大赦、改元。敦煌写本P.2696仍以中和五年三月十四日标赦令。", "同一日可见旧年号纪日和新年号颁行，和前两日抵京也要分开。", "return old edict_archive catalog", {xi: "在宣政殿改元"}, "edict"),
    ("cattle", 885, "光启元年闰三月（旧纪）", "经济", "旧纪载成德王镕进献耕牛与农具",
     "旧纪载镇冀节度使王镕在闰三月进献耕牛、农具及兵仗。", "实物进献与恢复耕作条件有关，献入数量不等于已经分给居民或全部投入复耕。", "old return", {hui: "此前在京招复居民与修城"}, "capital edict"),
    ("taxes", 885, "光启元年闰三月段（编年）", "经济", "京畿等地租税不足以支禁军",
     "编年记多数藩镇自留租税，江淮与两河上供减少，度支主要取京畿及同华凤翔等州收入，军赏有时失期。", "朝廷重返宫城，常赋与军粮依然没有同步恢复。", "return old", {tian: "负责禁军且面临赏给难题", xi: "返京后在位"}, "salt capital"),
    ("salt_office", 885, "光启元年四月（编年）", "经济", "田令孜兼两池榷盐使，王重荣反对",
     "编年载安邑、解县盐利原属盐铁，后归河中，田令孜奏复旧制并自领专使，拟收其利给军，王重荣不肯。", "收取盐课、实际管理盐池和拨给哪支军队是三个可分别查证的问题。", "return old @v302_tian_old", {tian: "兼榷盐使", rong: "争论盐池归属"}, "salt sha"),
    ("swap", 885, "光启元年五月（编年）", "政治", "朝廷命王重荣移泰宁、王处存接河中",
     "编年载朝廷同时安排齐克让接义武，并令李克用领军援王处存赴镇。王重荣不赴，王处存以义武战事陈情。", "三镇任命与人员是否启程、能否进城交接需分别看。", "return old", {rong: "收到改任诏而未赴", cun: "拟接河中", ke: "被拟充赴镇外援", tian: "主张调任"}, "salt sha"),
    ("yiding", 885, "光启元年春夏（编年）", "军事", "卢龙与成德进攻易定，河东发兵援义武",
     "编年记李可举、王镕合攻易州及无极，王处存求李克用援助，两路先后击退。", "义武辖境仍有守备压力，后来拟将王处存调往河中又引发陈情。", "return old", {cun: "守义武并告急", ke: "派兵参与防守"}, "salt"),
    ("luoyang_burned", 885, "光启元年夏秋（编年）", "社会", "洛阳再失守，宫室、官寺与民居受焚",
     "秦宗权部将孙儒攻东都，李罕之乏食而退。孙儒据城月余后焚掠而走，李罕之重入，筑垒市西。", "洛阳的又一次损害和长安复业不是一地一事。首都回驻并未同步恢复两京居民生活。", "return old", {qin: "蔡州方面派将攻陷东都"}, "capital"),
    ("chen_new", 885, "光启元年七月段（编年）", "军事", "陈州再抗秦宗权，赵犨受蔡州节度之命",
     "编年记秦宗权多陷邻道，赵犨与其连战，并获朝廷授蔡州节度。", "赵犨在陈州实际防守，朝命的节度辖境与军队实际控制蔡州须区分。", "return old", {zhao: "守陈州受节", qin: "从蔡州攻陈州", wen: "与赵犨联络的宣武节度"}, "city_siege"),
    ("river_locked", 885, "光启元年八月（编年）", "政治", "王处存率兵至晋州，未得入城而返",
     "河中改任诏后，王处存行军至晋州，刺史闭城不纳。王重荣仍不赴兖州。", "诏书、调兵和完成履任是不同节点，河中节镇的实控没有跟随命令移交。", "return old", {cun: "抵晋州后折返", rong: "未交出河中"}, "salt"),
    ("river_alliance", 885, "光启元年冬（编年）", "政治", "王重荣向河东求援，李克用转助河中",
     "编年载李克用原欲追究朱全忠上源驿旧事，王重荣请先援河中。朱玫、李昌符另领田令孜一方军屯沙苑。", "关中反攻时同属唐军的几镇如今分成两方，财政争端和旧怨在此交汇。", "return old", {rong: "请求河东援助", ke: "领军助河中", wen: "上源驿旧怨所涉", tian: "遣禁军进讨"}, "offices sha salt"),
    ("tongzhou_again", 885, "光启元年十一月", "军事", "河中攻同州，郭璋出战败亡",
     "河中与朱玫诸军对峙期间，编年载王重荣派兵攻同州，刺史郭璋迎战败死。", "这次同州之战发生在唐廷内部军镇冲突中，和朱温先取同州、再举州降唐属于不同战争。", "return old", {rong: "自河中发兵"}, "sha @v304_obj_switch"),
    ("sha_salt", 886, "光启元年十二月23日", "军事", "河中与河东联军在沙苑击败朱玫等军",
     "光启元年腊月癸酉，王重荣与李克用一方击败朱玫、李昌符等军，败军沿途焚掠。", "唐历仍为光启元年，公历已到886年1月底。与883年对黄巢的沙苑战事明确区分。", "return old cal", {rong: "领河中军", ke: "赴援河中", tian: "此前调官军出战"}, "sha salt"),
    ("fengxiang_again", 886, "光启元年十二月25日", "政治", "僖宗再出长安，先赴凤翔",
     "编年与旧纪俱于光启元年十二月乙亥载田令孜奉帝西行，编年记从开远门出。败兵也已入京焚掠。", "公历已是886年2月。此时先到凤翔，之后继续前往兴元另属光启二年的事。", "return old cal", {xi: "离开长安", tian: "奉驾赴凤翔", hui: "此前主持京城修复"}, "sha capital"),
]
context = tables["reignContexts"][xi]
for name, year, date, category, title, body, impact, refs, people, related in event_rows:
    roles = {xi: "在位皇帝", **people}
    entry = put("events", key(name), kind="历史事件", year=f"{date}（{year}）", sortYear=year,
                category=category, title=title, body=body, impact=impact, people=list(roles),
                peopleRoles=roles, sources=keys(refs),
                objects=[key(item if item.startswith("@") else "obj_" + item) for item in related.split()])
    if year == 886:
        entry["lunarYear"] = 885
    extend(context, "events", [entry["id"]])

put("sources", key("zhao_bio"), title="《新唐书》卷一百八十九·赵犨",
    url="https://zh.wikisource.org/zh-hans/新唐書/卷189",
    note="记赵氏家族从忠武军任事、陈州守御与后授蔡州差遣。")
put("sources", key("wei_collection"), title="《全唐诗》卷六百九十五·韦庄",
    url="https://zh.wikisource.org/zh-hans/全唐詩/卷695",
    note="收韦庄传略及传世诗。敦煌《秦妇吟》需另据写本和校勘研究。")

biographies = {
    zhao: ("赵犨守陈州时如何安置人和粮", [
        ("陈州军职从哪里来", "赵犨为陈州宛丘人。《新唐书》写赵氏世为忠武牙将，父赵叔文亦在军中办事。到黄巢军东返时赵犨已领陈州，兄弟和子弟参与分领守军。熟悉一处军镇能帮助他临时募兵，但是亲属军职和正式刺史的差遣还需按各代分别核查。", "zhao_bio campaign old", "prepare_chen chen_siege", [qin, huang]),
        ("围城以前把什么搬进城", "黄巢军尚在长安时，编年已记赵犨着手整治壕垒和甲兵、积储刍粟。附近有资粮的居民也被令入城。这样一来，民户与粮食同时集中，守城可调度的存粮增加。史书没有对应户簿，六十里是报道中的范围，不能等同于所有人全迁。", "campaign old zhao_bio", "prepare_chen chen_siege", [huang, qin]),
        ("项城战事怎样改变陈州处境", "孟楷先攻蔡州，秦宗权败后与黄巢合兵。孟楷进项城后在陈州方面出战中败亡，黄巢大军旋屯殷水并围陈州。黄巢由长安撤离后一段攻势经过蔡、陈各州，赵犨守一州的行动须放在相邻军镇结盟的改变中理解。", "campaign return zhao_bio", "xiangcheng chen_siege", [qin, huang]),
        ("何时有援军，何时真正解围", "长时间守城期间赵犨遣人穿行敌区求外援。许州、汴州、徐州先后发兵，又请求李克用东出。到884年四月进拔太康、攻西华，围军后撤。诸道事先主张进援、实际战于外围及城垒完全撤去是各自能够查到的阶段。", "campaign old", "chen_appeal other_bridge chen_ends", [shi, wen, ke]),
        ("陈州能维持多久怎样读", "《资治通鉴》说围城将近三百日，也叙大小出战和双方粮食将竭。这个数量取决于从何时开始计围，不能据以推算每一天的人口或日粮。史书的极端饥饿记载提示围困严重，而城内外谁有粮、谁被裹挟仍没有完整的名单。", "campaign old zhao_bio", "chen_siege chen_ends", [qin, huang, shi]),
        ("击退围军后还需要防备谁", "黄巢退出并败亡之后，秦宗权继续从蔡州向周围扩大。编年记陈州仍以兵抵抗，朝廷于885年以赵犨领蔡州节度；这并不意味着他已接管秦宗权所据州城。他日后与朱全忠的关系，可以从解围旧谊、军需调发和亲事分别追索。", "return old zhao_bio", "wolf_valley qing_lingnan chen_new", [qin, wen]),
    ]),
    shi: ("时溥从救陈州到向成都报告战果", [
        ("与别镇合兵时领的是哪里", "时溥领徐州方面军，早先中和二年王铎重组行营，编年已经写到他催遣纲运租赋防遏。后来陈州求援，徐州与忠武、宣武同时出兵。此前负责部分运输和此时领镇军救陈分别是他的差遣，不能把所有沿线军粮都归徐州一处供给。", "campaign return old @v304_capital", "@v304_supply_roles chen_appeal", [zhao, wen, duo]),
        ("去救陈州仍需向谁求援", "884年初诸军仍难单独挡住黄巢，周岌、时溥和朱全忠等同请李克用东出。李克用因河阳方面的阻挡改换路线。及春末在太康、西华击退围军后，才有州城解困。从军镇到陈州的路程和不同方镇间的协调均影响进援时间。", "campaign old", "other_bridge chen_ends", [zhao, ke, ji]),
        ("王满渡以后徐州接收了谁", "编年把尚让转投时溥列在王满渡溃败后，葛从周等则投汴州。尚让在此之前一直是黄巢的重要将领，降徐州之后又作为追兵之一出现在史书。这一前后关系比只列他效力的政权更能解释为什么武宁军熟悉东退部伍。", "campaign return variants", "wangman rang_defects wolf_valley", [rang, huang, wen]),
        ("狼虎谷为何见不同追将姓名", "编年作徐军李师悦与尚让追至瑕丘；《新唐书》和《考异》引录另有武宁将领姓名。哪位将领先到、林言如何携首以及搜追的地点，记法并不齐。时溥在徐州一方收受和奏献，有较明确的朝廷文书叙事。", "return variants new_huang", "wolf_valley head_report", [rang, huang]),
        ("六月败亡和七月奏献分开看", "编年六月写黄巢死于狼虎谷一段，七月才载时溥遣使献成都。徐州派使西行所需时间无法逐站补全，但奏献显然是战事之后的环节。成都行在此时尚未回长安，不能把接收首级的地点写在刚收复的旧都。", "return old variants", "wolf_valley head_report return_capital", [xi, huang]),
        ("黄巢败亡后为何仍受命出兵", "秦宗权保蔡州而攻邻镇，光启元年称帝。唐廷以武宁节帅时溥领蔡州四面行营都统，又另命朱全忠领一面。对黄巢的收尾与讨蔡州是两个任务，后者也不能用官命的一纸任命来代替各路是否已经合军的实际经过。", "return old", "qing_lingnan boss_claim chen_new", [qin, wen, zhao]),
    ]),
    qin: ("秦宗权怎样由蔡州守将转为争夺诸镇", [
        ("最初怎样控制蔡州", "广明末许州军变时，秦宗权原在蔡州调发人马，借赴难而聚兵逐刺史。周岌继任忠武节帅后以秦宗权为蔡州刺史。初占军府和获得上级节镇承认应分开。光启时期以蔡州为军事中心，源头可追到此次就地募兵。", "@v304_capital @v304_old campaign", "@v304_xuzhou_mutiny @v304_zhou_return", [ji, fu]),
        ("为什么曾替唐方提供士兵", "杨复光在周岌转归唐廷后前往蔡州与秦宗权交涉，秦令其部将和军队参加讨黄巢。杨复光随后改编部分兵马，扩成八都。即使一度承诺共同出兵，也不能将秦宗权后来在蔡州的行动全部视为听从杨复光和忠武军令。", "@v304_capital @v303_fu_bio campaign", "@v304_zhou_return fu_death", [ji, fu, huang]),
        ("攻陈州为什么出现两支军", "黄巢离长安后命孟楷先击蔡州，秦宗权迎战不利并称臣。孟楷转攻陈州败亡，随后秦、黄军合围陈州。两边曾经交战，后来在一处围城中联合。把称臣和合兵放回时序，可以解释文献为何同时记唐授的旧职和此前齐方的关系。", "campaign return old", "xiangcheng chen_siege", [huang, zhao]),
        ("黄巢败亡后战争如何延续", "陈州得到外援后围军解散，黄巢转向山东败亡。秦宗权仍控制蔡州，编年记其派兵侵掠洛阳、荆襄与邻镇。上述州县据守与弃城各有时间，不宜把诸将攻过的地方视为一直由他占有，更不能以个别灾情计算全部损失。", "campaign return old", "chen_ends wolf_valley qing_lingnan", [zhao, huang, shi]),
        ("洛阳何以再次成为战场", "光启元年编年称孙儒部入东都，李罕之因粮少退守，孙儒占城月余后焚掠而撤，李罕之重新入城，只得筑垒于市西。长安刚迎皇帝还京，东都居民却又遭战争。这些阶段让蔡军影响有具体城市和供给条件可读。", "return old", "return_capital luoyang_burned", [xi, shi]),
        ("称帝之后唐廷怎样调兵", "光启元年，编年在还京改元后叙秦宗权置百官，朝廷命时溥领四面都统。陈州赵犨继续守御，朱全忠在汴州也有军务压力。授都统只是组织征讨的一环，不能凭官号就推定蔡州的局势已被压制，实际攻防尚将延续。", "return old new_huang", "boss_claim chen_new luoyang_burned", [zhao, shi, wen]),
    ]),
    hui: ("王徽如何在收复之后修理长安", [
        ("怎样由京城脱身到河中", "广明末潼关失守前后，王徽受僖宗任命入相。长安陷落后，编年记黄巢欲署他官，王徽假称不能言，后逃往河中并向行在送表。史书常把此事列为避仕的例子，个人所历与所有留城官员的处境有别。", "@v304_capital @v304_old campaign", "@v304_exit_capital @v304_office_lists", [xi, huang, rong]),
        ("曾获昭义差遣为何没有赴镇", "唐廷一度命王徽领昭义节度，他认为孟方立专据邢、洺、磁，朝廷难以节制，推辞后改授大明宫留守、京畿安抚制置等使。原来发出的任命与实际履职需要两条记录，这也解释为何他后来出现在京城而不是昭义治所。", "campaign old", "sha_retaking hui_guard", [xi, duo]),
        ("胜报到成都后怎样守城", "883年李克用等入京、杨复光遣使告捷。唐廷令留部分忠武等军，由王徽和田从异安排守卫。皇帝仍驻成都，军事控制和朝廷机关的恢复尚不同步。官书又载入城军劫掠，王徽接手的是撤军后仍然缺乏秩序的城坊。", "campaign return old", "capital_recaptured capital_ransacked hui_guard", [ke, fu, xi]),
        ("兼京兆有什么实际事务", "884年编年记王徽知京兆尹事，招抚流散、接纳还居者并继续缮治宫室。史书说户口稍归、百司粗有绪，语气有明确限度。原有家户回来和官署重启彼此相关，但不能把公署修复的结果直接套到普通居民的住房与粮食上。", "return old @v304_migration", "zhaohui_return please_return", [xi, ke]),
        ("从留守完成到皇帝回宫还有多久", "关东藩镇于884年冬请僖宗返京，885年春行驾才由成都北行、经凤翔至长安。史书描写眼前荆棘，接着在宣政殿大赦并改元。留守安抚和建制恢复持续数年，一纸赦书也没有记录全城修理的户数与进度。", "return old edict_archive", "please_return depart_shu return_capital guangqi", [xi, chen]),
        ("为何光启岁末会再损修复成果", "田令孜与王重荣争两池盐利后，河东和河中在沙苑击败朝廷一方军。旧纪记溃兵再入京掠夺，王徽经年修葺的设施又受破坏，乘舆离京赴凤翔。这时的破坏是883年收复后又一次遭遇，史书所列成数无需用来计数每座建筑。", "return old cal", "salt_office sha_salt fengxiang_again", [tian, rong, ke]),
    ]),
    hou: ("高仁厚从峡路进军到接掌东川", [
        ("从神机营到眉州防御使", "唐廷驻成都后，西川军既守行在，也发兵赴关中。编年在881年记神机营高仁厚增援前线，后又见其在眉州任防御使、承担邛雅方面的军事任务。几次差遣切换说明军将和辖区不是固定对应，前后应按出兵对象分开。", "@v304_capital campaign return", "@v304_qianxi gorge_tribute", [chen, xi]),
        ("峡路断绝为什么要换将", "中和三年庄梦蝶和胡弘略先后不利，峡路长期受阻。编年不只记官军胜败，也说成都百官无俸、云安淯井盐不能畅运。陈敬瑄奏用高仁厚为行军司马处理峡路，对成都来说此役还关系到贡赋和百姓日用物资。", "campaign return", "gorge_tribute gorge_receipt", [chen, xi]),
        ("胜报能说明道路通到何处", "编年载韩秀升、屈行从被部众交出，并在四月送交行在。高仁厚完成该阶段军务，但材料未给新开通各仓港的货运账。因此能确认水路武装受到打击和首领被捕，至于商船、俸给与盐井恢复到何种水平尚须另求证据。", "campaign return old", "gorge_tribute gorge_receipt", [chen, xi]),
        ("为什么随后要到东川", "陈敬瑄有意为高仁厚争取东川差遣，杨师立不满，唐廷拟召其为右仆射，杨拒代。此后行在削杨官、另命高仁厚为东川留后，虽有新任命仍未控制梓州。朝廷改任、实际进军和东川府城的交接分属三个阶段。", "campaign return old", "yang_refuses hou_zizhou", [chen, xi]),
        ("梓州的终局怎样见于两份记录", "编年先转录高仁厚所奏郑君雄斩杨师立而降，又详叙杨师立在兵变中自尽、郑氏携首。可核实的是前帅在围城中败亡、梓州不再支持他。两条描述有不同重心，不能把奏报中的几字当成最后一刻的唯一叙述。", "return old", "yang_refuses hou_zizhou", [chen, xi]),
        ("授东川之节意味着哪些变化", "杨师立败亡以后，高仁厚由承办征讨的留后正式获东川节度。此人之前在眉州和峡路任职，与陈敬瑄领西川各管事务。两川虽同供行在，任命过程并非成都军府内部升降一项，还牵涉朝廷和地方军人的承认。", "campaign return old", "gorge_receipt yang_refuses hou_zizhou", [chen, xi]),
    ]),
    wei: ("韦庄如何在《秦妇吟》中写下长安战乱", [
        ("从开篇可以知道什么时间", "《秦妇吟》开篇写中和癸卯春三月，把叙述者和秦地女子的相遇设在洛阳一带。883年正是长安即将被收复的阶段，诗中回顾更早的战乱和逃亡。叙事的时间起点、作者动笔和写本抄成年月分属不同信息，不能并成同一天。", "poem poem_study campaign", "poem_setting capital_recaptured", [huang, xi]),
        ("诗为什么选择女子讲述", "诗以留在关中的女子向陌生人说话为框架，写家庭分散、街巷毁坏、食物难得和出走。普通人的经历在许多官书里常被略过，这种叙述提供另一种阅读角度。女子没有可独立核对的户籍或行程，读者仍应区分文学角色与传记人物。", "poem poem_study @v304_migration", "poem_setting capital_ransacked", [huang, hui]),
        ("诗中长安能与编年核对什么", "官书按进兵、守城、逃散等阶段记录破坏，也说王徽恢复京畿后户口稍归。诗以见闻和夸张并用写城内人际关系与生活绝境。两方面可以互为参照，精确米价、死亡人数和个别家庭归来时间却需要其他能直接证明的材料。", "poem poem_study campaign return", "capital_ransacked zhaohui_return", [hui, huang]),
        ("张龟在何时抄写", "法藏写卷P.3381卷尾署天复五年乙丑及抄手张龟。乙丑通常折列905年，敦煌题写年号与唐朝中原的天祐二年并存。这个题记比诗中中和癸卯晚二十余年，说明后来有人传抄流通，无从由它倒推韦庄定稿的具体日期。", "poem poem_study catalog", "poem_setting @v304_fan_calendar", [xi, hui]),
        ("残卷怎样帮助校勘", "同藏经洞所出的P.2700，《国际敦煌项目》目录记卷末缺失，注明可参照较完整P.3381。同一首诗由不同人抄写，错字、篇题、说明语或练字痕迹各有线索。研究抄本时不能把后添的练写、题跋和韦庄作品正文看成同一写作者。", "poem poem_study catalog", "poem_setting", [hui, xi]),
        ("作者的诗集和这批写本如何分辨", "传世《全唐诗》可查韦庄的传略和其他诗篇，晚唐登第及后来的入蜀任官另有时间。读《秦妇吟》须另据敦煌墨书和多本对读。作者关于城市与迁徙的文学叙事有独立传承史，和他任官时所面对的政军人事各有来源。", "wei_collection poem_study catalog", "poem_setting return_capital", [xi, hui]),
    ]),
}
for pid, (title, sections) in biographies.items():
    rows = [dict(id=f"{pid}_v305_{index}", title=heading, text=body, kind="史实与解读",
                 events=keys(events), sources=keys(refs), people=people)
            for index, (heading, body, refs, events, people) in enumerate(sections, 1)]
    sources = list(dict.fromkeys(ref for row in rows for ref in row["sources"]))
    put("articles", pid, title=title, dek=tables["people"][pid]["summary"], sections=rows, sources=sources)
    extend(tables["people"][pid], "sources", sources)
    extend(context, "people", [pid])

updates = [
    (xi, "从成都受捷到宣政殿改元", "883年大明宫已设留守，僖宗仍居成都。884年接到黄巢败亡的奏献，诸镇随后请还。885年春先发成都，到凤翔再入长安，两日后御宣政殿颁赦，改光启。敦煌所存赦令残卷仍题中和五年，可同当天改元的官书记载互相校验。", "campaign return old edict_archive catalog", "hui_guard head_report return_capital guangqi", [hui, shi, chen]),
    (xi, "光启岁末再次离开长安", "王重荣因两池盐利与田令孜相争，朝廷换帅未果，河中获河东相援，击破朱玫等军。败兵入京掠夺，僖宗从开远门赴凤翔。唐历称光启元年十二月，公历已到886年初。由凤翔再向兴元的路程是随后一段。", "return old cal", "salt_office sha_salt fengxiang_again", [rong, tian, ke]),
    (huang, "从蓝田出关到陈州解围", "黄巢军退出长安后越蓝田，遣孟楷去蔡州；秦宗权败后合兵。孟楷转攻陈州失败，随后黄巢在城北立营长期围攻。赵犨向周边求援。884年太康、西华的军情逼使围军后撤，和883年撤离长安是两个相隔数月的节点。", "campaign return old", "capital_recaptured xiangcheng chen_siege chen_ends", [qin, zhao, ke]),
    (huang, "狼虎谷败亡和成都献首有何区别", "王满渡后各部离散，尚让降徐州。编年六月说黄巢在狼虎谷被林言所杀，《新唐书》又有自刎未死再被杀的说法。编年在七月另写时溥遣使至成都献首。传书异记不影响前后事件的区别，也不宜抹成同一天。", "return old new_huang variants", "wangman rang_defects wolf_valley head_report", [rang, shi, ke]),
    (ke, "两次在沙苑列阵的敌我变化", "中和三年初李克用在沙苑与大齐方面作战，后同河中、义武和忠武诸军攻取长安。次年救陈州后在上源驿受围。到光启元年岁末，李克用在沙苑转与河中结兵，对手成了朱玫、李昌符和禁军。这两次军情可以用同一地名按时序对照。", "campaign return old cal", "sha_retaking capital_recaptured inn sha_salt", [rong, wen, huang]),
    (wen, "汴州赴镇与上源驿争端", "赐名全忠后，唐廷以他为宣武节度，883年七月到汴。救陈州时曾请河东援助。后编年记李克用在汴州上源驿遭袭，朱全忠事后回书称不知。双方叙述不一，朝廷使人和解却未作双方都接受的裁断。", "campaign return old", "wen_commission wen_bian chen_ends inn inn_appeal", [ke, shi, zhao]),
    (rong, "由联军复京到争两池盐利", "河中军曾同李克用等一起参与关中反攻。京师还驾后，田令孜拟取安邑、解县榷盐收入支应禁军，王重荣反对上缴并拒绝改镇。此时王重荣再邀河东助战，双方在沙苑面对的已是朱玫、李昌符等官军。", "campaign return old @v302_tian_old", "liangtian salt_office swap sha_salt", [ke, tian, cun]),
    (tian, "随驾五都与军粮缺口", "884年王建、韩建等转投成都，田令孜分领五都。次年入长安，藩镇上供不足，禁军赏给延滞，编年接记其争两池盐利并发兵河中。收部为兵、为军筹给、特定盐课能否交付和此后的战争，不宜用单一的权斗概括。", "campaign return old @v302_tian_old", "fivedu taxes salt_office river_alliance", [rong, xi, "fd_fs_wangjian"]),
    (duo, "失去行营兵权后赴义昌", "编年在883年正月记王铎转实任义成、离开诸道行营，距四月收复长安仍有数月。884年他出任义昌，过魏州遭袭。编年记袭击为乐从训所办，所引魏博奏报则称遇盗。人事决定和赴任路上的死亡也应逐段核对。", "campaign return old @v302_wang_paper", "duo_retired capital_recaptured duo_dead", [fu, wen, xi]),
    (rang, "从太康到徐州追军", "曾围陈州的尚让部屯太康，884年援军攻拔其地。陈州解围后，王满渡战败使原齐军分裂，尚让投时溥。六月的记载又见其加入追黄巢的徐州兵，成为参与其旧主末段军事活动的将领。", "campaign return variants", "chen_ends wangman rang_defects wolf_valley", [shi, huang, ke]),
    (fu, "长安捷报与八都离散", "883年杨复光在关中参与行营督军并遣使报收复长安的捷。其后卒于河中，部下诸将各领兵离开。鹿晏弘据兴元，王建等后入行在成为随驾五都中的将领。八都旧成员的关系没有在杨复光死后直接化为同一支军。", "campaign return @v303_fu_bio", "hui_guard fu_death lu_xingyuan fivedu", [duo, tian, "fd_fs_wangjian"]),
]
for pid, title, body, refs, events, people in updates:
    article = tables["articles"][pid]
    identifier = f"{pid}_v305_{events.split()[0]}"
    article["sections"] = [row for row in article["sections"] if row["id"] != identifier]
    article["sections"].append(dict(id=identifier, title=title, text=body, kind="史实与解读",
                                    sources=keys(refs), events=keys(events), people=people))
    extend(article, "sources", keys(refs))
    extend(tables["people"][pid], "sources", keys(refs))

period = "中和三年至光启元年"
data["associations"] = [row for row in data["associations"] if row["period"] != period]
for a, b, role, inverse, note, refs in [
    (xi, zhao, "守御陈州并获授蔡州节度的刺史", "陈州守御及随后改授时的在位者", "陈州获援与蔡州授职相隔一年。", "campaign return old"),
    (xi, shi, "救陈州、向行在奏献战果的徐州节帅", "在成都受时溥派使报告的在位皇帝", "七月奏献在六月败亡之后。", "return old"),
    (xi, qin, "在蔡州称帝、持续攻邻镇的主帅", "另调时溥等讨蔡州的唐朝皇帝", "蔡州战争延续至黄巢败亡后。", "campaign return old"),
    (xi, hui, "招复户口并修城的长安留守", "长安收复后仍驻成都、后返京的皇帝", "留守与驾返发生于不同年份。", "campaign return old"),
    (xi, hou, "受命通峡江、后镇东川的军将", "在成都接受峡路战报并授东川节度的皇帝", "峡道与东川两次出兵分处两年。", "campaign return old"),
    (xi, wei, "以《秦妇吟》书写这一时期关中战乱的人", "《秦妇吟》所叙战争期间的唐朝皇帝", "诗中时间与抄本纪年需分读。", "poem poem_study catalog"),
    (zhao, shi, "曾遣徐州兵参与解围的节帅", "向诸镇间道求援的陈州主官", "陈州一役由多镇陆续参战。", "campaign old"),
    (zhao, qin, "先围陈州、后仍与陈州交战的蔡州节帅", "守陈州、多次抵御蔡州兵的刺史", "黄巢败亡后两镇仍有攻防。", "campaign return old"),
    (hou, chen, "奏荐高仁厚出兵峡路的西川节帅", "参与川峡、后来掌东川的军将", "奏荐、进兵与授节是分开的事项。", "campaign return"),
    (shi, rang, "在王满渡后降时溥并参与追击的将领", "接受尚让降军的徐州节帅", "另有齐方人马转入宣武。", "campaign return"),
    (ke, wen, "邀宿上源驿、事后否认参与围袭的宣武节帅", "在上源驿突围、事后上奏请按的河东节帅", "编年保留经过与不同立场。", "campaign return old"),
]:
    data["associations"].append(dict(**{"from": a, "to": b}, role=role, inverse=inverse,
                                     note=note, period=period, sources=keys(refs)))

for identifier, extra in [
    ("v51t_changan_damage", "capital poem"),
    ("v304_closure", "capital poem"),
    ("v304_ke_second", "sha capital"),
    ("v304_duo_commands", "capital"),
    ("v304_fan_calendar", "printing"),
    ("v304_chengdu", "edict"),
    ("v304_zhou_return", "guards"),
]:
    extend(tables["events"][identifier], "objects", keys(" ".join("obj_" + name for name in extra.split())))

extend(context, "sources", keys("campaign return old variants poem edict_archive"))
tang = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section_id = "tang-zhonghe-recovery-and-guangqi"
tang["sections"] = [row for row in tang["sections"] if row["id"] != section_id]
tang["sections"].append(dict(
    id=section_id, title="长安复城、陈州解围与光启还京",
    text="883年，河东、河中、义武、忠武等军在关中会战，李克用等由光泰门入京。街坊、宫室在撤军和入城劫掠中受损，王徽留守，次年兼知京兆后继续招抚流民。韦庄《秦妇吟》另以流离女子的讲述写出战乱中的日常，敦煌抄本留下的是诗的流传证据。\n\n黄巢出关后与秦宗权合围陈州，城里城外均被粮食短缺牵动。赵犨求外援，诸军次年攻太康和西华才解围。狼虎谷败亡和成都行在受献隔了月次，黄巢最后如何去世则有不同记法。秦宗权还继续在蔡州出兵，围城结束没有给各地同时带来安定。\n\n885年僖宗由成都回长安，中和五年三月的颁赦可据敦煌存卷查到。城中仍荒，军饷和上供又难恢复。为争安邑、解县盐利，诸镇再次在沙苑交兵；昔日复城的盟军站到了不同一边。光启元年腊月，车驾又赴凤翔，按公历已入886年。",
    sources=keys("campaign return old variants new_huang poem poem_study edict_archive catalog cal"),
    readings=keys("obj_capital obj_poem obj_city_siege obj_death obj_edict obj_salt obj_sha obj_shu obj_printing obj_offices obj_guards"),
))
extend(tang, "sources", tang["sections"][-1]["sources"])
data["version"] = 279
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
