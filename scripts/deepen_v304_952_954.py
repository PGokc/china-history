#!/usr/bin/env python3
"""Deepen the Later Zhou, Wuping and Northern Han in 952–954."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (303, 304)
tables = {
    name: {row["person" if name in ("articles", "reignContexts") else "id"]: row for row in data[name]}
    for name in ("sources", "people", "events", "objects", "articles", "reignContexts", "tombs")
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
    return name[1:] if name.startswith("@") else "v330_" + name


def keys(names):
    return [key(name) for name in names.split()]


for code, title, url, note in [
    ("hui8", "《五代会要》卷八·经籍", "https://zh.wikisource.org/wiki/五代會要/卷八", "记刻版校勘、书手工匠分工及田敏进呈经籍的册数。"),
    ("c291", "《资治通鉴》卷二九一·后周纪二", "https://zh.wikisource.org/wiki/資治通鑑/卷291", "记湖南易手、广顺间财政、郭威与柴荣交接、高平之战。"),
    ("c292", "《资治通鉴》卷二九二·后周纪三", "https://zh.wikisource.org/wiki/資治通鑑/卷292", "卷首先记晋阳围城、拣选禁军、河工与北汉继立。"),
    ("old112", "《旧五代史》卷一一二·周太祖纪三", "https://zh.wikisource.org/wiki/舊五代史/卷112", "记广顺二年围兖、军役和此后诏令。"),
    ("old113", "《旧五代史》卷一一三·周太祖纪四", "https://zh.wikisource.org/wiki/舊五代史/卷113", "记广顺三年、顯德初朝政、郭威遗制与嵩陵。"),
    ("old114", "《旧五代史》卷一一四·周世宗纪一", "https://zh.wikisource.org/wiki/舊五代史/卷114", "记柴荣继立、北汉南下及后周初次围晋阳。"),
    ("old130", "《旧五代史》卷一三〇·周书列传十", "https://zh.wikisource.org/wiki/舊五代史/卷130", "列王峻、慕容彦超、阎弘鲁、崔周度传，可对读晋州救援和兖州军政。"),
    ("song483", "《宋史》卷四八三·世家六", "https://zh.wikisource.org/wiki/宋史/卷483", "有湖南周氏记载，可对读王进逵、周行逢的兵籍和节镇经历。"),
    ("liao6", "《辽史》卷六·穆宗纪上", "https://zh.wikisource.org/wiki/遼史/卷6", "记辽廷救北汉及相关将领的处分。"),
    ("tomb", "郑州市文物局·后周皇陵", "https://wwj.zhengzhou.gov.cn/country/3176952.jhtml", "列嵩陵、庆陵、顺陵和懿陵的位置、墓主及地表遗存。"),
]:
    put("sources", key(code), title=title, url=url, note=note.replace("顯", "显"))

west = "@v329_c290 c291 c292 @v329_xin66 song483"
zhou = "@v329_c290 c291 old112 old113"
battle = "c291 c292 old114 liao6"
courts = "c291 old113 old114 @v329_old110"
printing = "hui8 c291 @v329_old101 @v324_lib @v286_museum"
tomb = "c291 c292 old113 old114 tomb"
gw, cr, lc, lj, mz = "fd_guowei", "fd_chairong", "fd_nh_liumin", "fd_nh_liujun", "s_liao_muzong"
bian, liu, jing, meng, fc = "v329_bian_hao", "v329_liu_yan", "fd_nt_jing", "fd_ls_mengchang", "fd_fengdao"
zk = "fd_zhao_kuangyin"
wang, zhou_x, wang_j = (key(code) for code in ("wang_jinkui", "zhou_xingfeng", "wang_jun"))

profiles = {
    wang: ("王进逵", "武平军将领，先取潭州后夺朗州", "亦见作王逵。起自武陵静江军，率军逐边镐，获后周授武安节度使，后来袭取朗州、夺刘言兵权。", west),
    zhou_x: ("周行逢", "武陵静江军出身，王进逵属将与潭州守帅", "参与武平军收长沙及王进逵夺朗州，后知潭州，曾在湖南大饥中开仓。其后继掌武平军。", west),
    wang_j: ("王峻", "郭威起兵时的谋主，后周枢密使", "参与郭威起兵和掌汴，后领兵解晋州之围。与郭威及储位人选发生权力冲突，953年被贬商州。", zhou + " old130 @v329_c289"),
}
for pid, (name, call, summary, refs) in profiles.items():
    put("people", pid, name=name, call=call, summary=summary, dynasty="five_dynasties", era="五代十国",
        kind="人物", parent=None, temple="", reign="", note="", sources=keys(refs))

readings = [
    ("wuping", "南唐为何只守了一年长沙", "从边镐入潭到武平军分治", west, [jing,bian,liu,wang,zhou_x], [
        ("收降以后，驻军如何吃饭", "951年边镐初入潭州，打开马氏粮仓赈济饥民。南唐又运走一批财物和舟船，派员征租供戍。原由金陵带来的奉节军因粮赏减少而生怨。次年孙朗、曹进起事未成，离开长沙，投奔仍拥有兵马的朗州武平军。"),
        ("武平军沿哪些地方推进", "南唐想从益阳压迫朗州，也召刘言入朝。刘言未行，王进逵、周行逢等率部经沅江、益阳、桥口、湘阴攻向潭州。边镐在援军未到时离城，城内军民出逃，醴陵门桥发生坍塌。《通鉴》所列死者人数难以用其他材料逐一核对。"),
        ("新军府的钱粮和官号从哪里来", "朗州收回潭州后，刘言向郭威报事，并请求贸易售茶、进贡如马氏旧例。后周授刘言武平节度使，另授王进逵武安节度使。南方州镇继续要向外取得官号和贸易渠道，而地方真正受哪支军队管领，还得看官署和驻地。"),
        ("潭州、朗州为什么又换了一次主", "共同出兵时各部将已有各自亲兵。王进逵听周行逢谋划，出其不意接管朗州、拘刘言，后使潘叔嗣杀刘言。954年王进逵由潭州迁朗州，周行逢掌潭州，潘叔嗣领岳州。长沙易手之后的武平军，仍在重新划定几处分驻军的权力。"),
    ]),
    ("grain", "后周怎样重订牛皮、营田与盐禁", "军需怎样落到一头牛、一块田和一次过城", zhou, [gw,wang_j], [
        ("盐从哪里来，为什么还会被当成私盐", "后汉盐、曲禁重，编年记郑州有人用屋税换得官盐，通过州城却被吏员误认私盐处死。妻子称冤之后，后周按斤两定盐、曲犯罪的不同刑罚。朝廷仍有禁榷，改动的是怎样按所涉数量定罪。"),
        ("牛皮为什么可以留一部分自用", "用兵以来，官府曾要求民间交纳剥下的牛皮。952年后周下诏将岁输牛皮减去三分之二，并按田亩立额，其余准民间自用、交易，仍禁售往敌境。原来由军需主导的材料收纳，给日常生产和市场留下余地。"),
        ("取消营田官怎么改变账册", "中原长期驻兵后，营田从军队耕地也发展到招人纳课承佃。曾有专官管理，土地上的佃户和一般州县税户待遇不同。953年后周撤去营田务，令原佃户以所佃田业登记州县，随后随田负担税役。换的是入籍与收取路径，新增与减轻负担仍须按户看。"),
        ("借来的丝，最后还要不要缴", "常思曾在宋州放贷丝，离任前要把未收的丝上交，请州县征了交公。郭威让把债契退给原来负债的人，免追这笔丝。可见军镇移任时，名为给公家添收入的提议，也可能使私债转成官府催收。"),
    ]),
    ("gaoping", "高平取胜之后，后周为何撤离晋阳", "巴公原两军、高平降兵与太原粮道", battle, [cr,lc,mz,zk], [
        ("开战之前，辽兵和北汉兵怎样会合", "郭威病卒后，北汉刘旻向辽求援。辽将杨兖带骑军南下，在晋阳会师，继而取道潞州。柴荣不顾部分朝臣反对亲征，北汉前锋退到高平南面的巴公原一带。两军在不同侧布阵，后周的后军起初未能赶到。"),
        ("后周右军溃退后，哪几股兵还在战场", "樊爱能、何徽率右军退走，辎重队和役夫受惊散失。柴荣留在阵前督战，张永德、赵匡胤等分兵接战。北汉前锋张元徽战死，辽军后来撤开。刘词所领后军又赶来，周军在当日晚间击败仍据涧列阵的北汉兵。"),
        ("从高平追到晋阳，粮草为何越来越难", "后周取得高平胜利后继续攻北汉，陆续接收部分县州，到晋阳城下发夫运粮。辽仍派兵在忻、代一线交战。军中久雨、粮道及役夫供给困难，史彦超又在忻口附近战死。周军撤出时焚弃部分军粮，战后接收的许多州县再失。"),
        ("处置败将和挑选禁军是两件事", "高平之后，柴荣先处死樊爱能、何徽等，随后另行赏功，赵匡胤升任殿前都虞候。到秋冬，后周下令挑选精锐、裁退不任战者，又从地方招募壮士供殿前等军选用。高平促使朝廷改用兵的办法，具体选拔另有诏令和日期。"),
    ]),
    ("water", "从决口到灾民过境，广顺、显德间怎样救急", "黄河、淮水和河北水灾的不同处置", zhou + " c292", [gw,cr,mz,jing], [
        ("洪水过后，官府先得做什么", "952年鄭、滑一带黄河决口，朝廷派人查看并组织修堵。次年有修塞奏报，河阴等段仍出现决口。郭威显德元年又分别遣使赴多处修塞。每次所报的工程地点、开始和完工，不能用一个日期覆盖。"),
        ("河北与江淮为什么都有逃荒者跨境", "辽境幽、瀛、莫一带遇水灾，流民向后周河北州县迁徙，郭威令地方赈给、安置。次年南唐大旱，淮水变浅，饥民试着北渡，后周允许买米。前一案关乎迁来者落脚，后一案关乎能否获取粮食，两批居民所涉边界和补助不同。"),
        ("堤上和城下为何都要征发人手", "显德元年周军围晋阳，要征用附近州县人力搬运粮草。另一次黄河治理也由李谷按视堤岸、征发民夫。灾年民户已经失地失粮，朝廷既曾免部分租税，也需要大量役力维持堤防和前线，两种负担可以落在同一个时期。"),
    ]),
    ("tomb", "后周太祖嵩陵", "河南新郑　后周皇陵之一", tomb, [gw,cr], [
        ("嵩陵与庆陵各葬哪位君主", "嵩陵是郭威陵墓，位于今河南新郑郭店镇。郑州市文物局将嵩陵、庆陵、顺陵和懿陵一起列入后周皇陵介绍。庆陵属柴荣，顺陵属柴宗训，懿陵属世宗符皇后。应按具体陵名辨认墓主和遗存。"),
        ("遗诏想要怎样的葬礼", "《通鉴》记郭威临终前要求用纸衣、瓦棺，催促尽快安排葬事，以免贵重随葬品引来盗掘。《旧五代史》也记他命从俭，并要求营陵工匠用雇募方式。薄葬意见来自文献，纸衣与瓦棺有无实物仍须考古材料支持。"),
        ("显德元年四月为何有两个干支日", "《通鉴》卷二九一将郭威入葬系在四月乙卯。《旧五代史》周太祖纪作乙巳，周世宗纪则以乙巳记为灵驾启程、乙卯记为入葬。共同可确认的是954年四月葬嵩陵。柴荣从晋阳撤回后，再往嵩陵致祭。"),
    ]),
    ("editions", "两套《九经》如何在五代末年刻印", "后周国子监与后蜀学馆", printing, [gw,meng,fc], [
        ("同一年为什么会看到两项刻书记载", "《通鉴》在953年先写后蜀毋昭裔私人出资营建学馆、奏请刻板印九经，孟昶准许。稍后又记后周田敏在版刻完成后进呈印本。《五代会要》列《九经》及《五经文字》《九经字样》，共一百三十册。两个政权都重视经书，一个条目是准许办理，另一个已报成，所指生产进度不同。"),
        ("从西京石经到能印的书要经过什么", "后唐奏请取西京石经文字校经，国子监令博士、儒徒抄录校订，再交刻工。后汉948年仍有四经缺板的奏报。后周进书与932年议项相隔二十余年，经历几次改朝换代，官学、传抄文字和工匠的任务在其间续接。"),
        ("唐代石刻能证明五代木板是什么样吗", "现存的唐代开成石经可以说明被用来校文的材料。五代国子监的版片、印本和后蜀学馆的刻印，各需版本或文书单独认定。后世经书再刻也可能参考此前版本，书名相同仍需查版式、卷次与刊记。"),
    ]),
]
for code, title, subtitle, refs, figures, sections in readings:
    dynasties = ["five_dynasties", "song_liao_xia_jin"] if code in ("gaoping","water") else ["five_dynasties"]
    put("objects", key("obj_" + code), title=title, subtitle=subtitle, hasReadingSections=True,
        isTopic=code != "tomb", symbol="building.columns" if code == "tomb" else "text.book.closed",
        dynasties=dynasties, body="\n\n".join(text for pair in sections for text in pair).replace("鄭", "郑"),
        note="", people=figures, sources=keys(refs))

put("tombs", key("songling"), person=gw, title="后周太祖嵩陵", area="河南郑州",
    location="河南省新郑市郭店镇高家村北", status="第五批全国重点文物保护单位后周皇陵的组成部分。",
    body="郭威葬于今新郑嵩陵。史书共同记在显德元年四月，太祖、世宗本纪与《通鉴》的纪日有异。郑州市文物局公布的后周皇陵还包括柴荣庆陵、柴宗训顺陵与符皇后懿陵。",
    note="郭威薄葬意见见于史书。随葬情况应另据考古记录核实。", sources=keys(tomb))

starts = {
    952: "戊午 丁亥 丁巳 丙戌 丙辰 乙酉 乙卯 甲申 甲寅 甲申 癸丑 癸未",
    953: "壬子 辛亥 庚辰 庚戌 己卯 己酉 戊寅 戊申 戊寅 戊申 丁丑 丁未",
    954: "丙子 丙午 乙亥 甲辰 甲戌 癸卯 癸酉 壬寅 壬申 壬寅 辛未 辛丑",
}
months = "正 二 三 四 五 六 七 八 九 十 十一 十二".split()
cycle = [f"{'甲乙丙丁戊己庚辛壬癸'[i % 10]}{'子丑寅卯辰巳午未申酉戌亥'[i % 12]}" for i in range(60)]


def dates(year, month, stem, era=None):
    label = era or {952:"广顺二年", 953:"广顺三年", 954:"显德元年"}[year]
    if not month:
        return dict(year=f"{label}（{year}）", sortYear=year)
    if month == "leap1":
        first, month_name = "壬午", "闰正"
    else:
        first, month_name = starts[year].split()[month - 1], months[month - 1]
    day = (cycle.index(stem) - cycle.index(first)) % 60 + 1 if stem else None
    assert day is None or day <= 30, (year, month, stem, day)
    boundary = {952:13, 953:1, 954:5}.get(year) if month == 12 else None
    crosses = boundary is not None and (boundary == 1 or day is not None and day >= boundary)
    civil = year + int(crosses)
    period = f"{year}—{year + 1}" if boundary not in (None, 1) and day is None else str(civil)
    return dict(year=f"{label}{month_name}月{str(day) + '日' if day else ''}（{period}）",
                sortYear=civil, **({"lunarYear": year} if crosses else {}))


# Each event has an entry in its period reading and a route from its people.
events = [
    ("two_defectors", 952, 1, "庚申", "军事", "孙朗、曹进夜出潭州，投奔朗州", "南唐奉节军中孙朗、曹进因赏粮冲突发难，未烧成府门，出城投朗州。", "王进逵收纳二将，后来进潭州时令其充前锋。", west, [bian,wang,liu], "wuping", [jing]),
    ("kaifeng_works", 952, 1, "壬戌", "社会", "后周征民夫修大梁外城", "郭威命开封府征发人手，修治东京罗城。", "《通鉴》与《旧五代史》所记人次、工期有出入。两书都记正月壬戌日开工。柴荣后来另颁扩建诏令。", zhou, [gw], "water", [gw]),
    ("yanzhou_siege", 952, 1, "甲子", "军事", "后周发兵围慕容彦超所在的兖州", "慕容彦超引泗水入城壕、征调乡兵。郭威先让沂州、密州不再隶泰宁军，再派曹英等进兵。", "节镇管辖与围城分两步改变。南唐也出兵相助，未能到兖州解围。", zhou + " old130", [gw,jing,wang_j], "grain", [gw,jing]),
    ("nt_exam", 952, 2, "", "文化", "南唐命江文蔚主贡举，取王克贞等", "李璟命翰林学士江文蔚知贡举，王克贞等三人及第。部分执政反对，科举一度停办。", "953年徐铉进言后恢复。进士及第和新制度持续运行是不同阶段。", west, [jing,"fd_han_xizai"], "editions", [jing]),
    ("yanzhou_taken", 952, 5, "乙亥", "军事", "后周攻入兖州，慕容彦超败死", "郭威亲征后，后周军攻入兖州。慕容彦超与妻投井，官军在城内大掠。", "守将此前向居民筹财，官军入城后又剽掠。城中死伤难用单一编年数字确定。", zhou + " old130", [gw,wang_j], "grain water", [gw]),
    ("yanzhou_pardon", 952, 5, "壬午", "社会", "后周赦兖州管内，准逃匿者自首", "窦仪、冯道、范质等曾称兖州将吏多系胁从。朝廷后来颁赦，限定自首期限，并准免已伏诛者的亲属。", "赦令晚于破城与受降，所涉人员还有仍在逃者和亲属。", zhou, [gw,fc], "grain", [gw]),
    ("qufu_rites", 952, 6, "乙酉", "文化", "郭威到曲阜谒孔子祠与孔林", "郭威离开兖州前拜谒孔子祠及墓，令修祠、禁孔林樵采，并访孔、颜后人补地方职事。", "一次礼仪访问同时留下维护林地与祠祀、任命地方人员的记事。", zhou, [gw], "editions", [gw]),
    ("shu_flood", 952, 6, "戊戌", "社会", "成都水灾后，后蜀赈济受灾户", "前一日大水入成都，民家被淹，太庙也受损。孟昶次日下令赦免并救济受灾家庭。", "庙宇受损与居民受灾同时有记，编年所载死亡数字应视为史书记数。", west, [meng], "water", [meng]),
    ("salt_terms", 952, 8, "癸丑", "经济", "后周对犯盐、曲禁者按斤两定刑", "郑州一民众由官府得到盐，过城时却被误当私盐处死。妻子申冤，朝廷下令按所涉斤两定不同刑罚。", "盐、曲禁榷仍在，定刑的依据由一概重断转向分量有差。", zhou, [gw], "grain", [gw]),
    ("liuyan_refuses", 952, 9, "", "政治", "刘言未赴金陵，部署朗州军攻潭", "李璟召刘言入朝。刘言未行，随后在王进逵、周行逢劝说下安排诸将分领部兵。", "南唐在益阳有戍军，朗州武平军的出兵决定仍在本镇。", west, [liu,jing,wang,zhou_x,bian], "wuping", [jing]),
    ("yuanjiang", 952, 10, "戊子", "军事", "武平军先取沅江", "王进逵等以孙朗、曹进为前锋，攻克沅江，执南唐都监，一部唐兵归降。", "取沅江后再攻益阳和湘阴。这些地点构成从朗州进长沙的连续路线。", west, [liu,wang,zhou_x,bian], "wuping", [jing]),
    ("yiyang", 952, 10, "壬辰", "军事", "王进逵、周行逢攻破益阳屯兵", "边镐遣部将拒武平军于益阳，王进逵所率部兵进攻营栅，南唐戍军败。", "《新五代史》突出了周行逢在益阳的单独战功。益阳失守后边镐向金陵告急。", west, [wang,zhou_x,bian,liu], "wuping", [jing]),
    ("bian_retreat", 952, 10, "丙申", "社会", "边镐夜离长沙，军民出逃时桥断", "武平军已至长沙，边镐在援兵未到时弃城。吏民争出，醴陵门桥折，另有乱兵杀害廖偃。", "城将离去、城中人争相逃难与武平军入城是相邻而不同的记事。", west, [bian,wang,zhou_x,liu,jing], "wuping", [jing]),
    ("wuping_enters", 952, 10, "丁酉", "政治", "王进逵入潭州，武平军接收长沙", "边镐夜走后，王进逵次晨进入长沙。刘言自朗州派使向郭威报告已收马氏旧都。", "南唐驻屯结束后，管长沙的军将与给其授职的中原朝廷成为两层关系。", west, [wang,liu,bian,jing,gw], "wuping", [jing,gw]),
    ("flood_refugees", 952, 10, "", "社会", "幽、瀛、莫水灾，后周安置入境流民", "辽境幽、瀛、莫诸地水灾，不少流民越边进入河北。后周令各地赈给并安置。", "记事还提到此前被掠者得以归来。两类跨境人群的经历有别。", zhou + " liao6", [gw,mz], "water", [gw,mz]),
    ("bian_exile", 952, 10, "", "政治", "南唐罢免边镐并流放饶州", "长沙失守后，李璟削边镐官爵、流放饶州，冯延巳、孙晟也请罪。", "编年另记边镐在闽、楚攻取后的安抚表现。安抚居民和长期守住军镇，需要不同条件。", west, [bian,jing,liu], "wuping", [jing]),
    ("hide_tax", 952, 11, "癸酉", "经济", "后周削减民户岁纳牛皮", "朝廷依田亩立牛皮输纳额，将原岁输约减三分之二。余皮可自用或出售，仍不得卖往敌境。", "牛皮是军中物料，也用于日常生产。此令同时调整按额征收和民间交易。", zhou, [gw], "grain", [gw]),
    ("tea_petition", 952, 12, "", "经济", "刘言请移治朗州并沿旧例售茶", "刘言称潭州残破，请将使府设在朗州，也申请进贡、卖茶按马氏旧例，获得朝廷允许。", "贸易安排与武平军的州治和官号并行。具体售额仍需另找记录。", west, [liu,gw,wang], "wuping", [gw]),
    ("wuping_titles", 953, 1, "丙辰", "政治", "后周分别授刘言、王进逵军镇官职", "刘言得武平节度与制置数军的任命，王进逵为武安节度使，周行逢为行军司马。", "收潭州有多人共兵，朝廷分别授职后，军将仍各有亲兵和驻所。", west, [gw,liu,wang,zhou_x], "wuping", [gw]),
    ("camp_land", 953, 1, "乙丑", "经济", "后周撤营田务，将田宅农具交现佃者", "郭威令营田佃户改隶州县，所佃田、房舍、耕牛和农具交现佃者作永业，免租牛课。", "由专官管营田改作州县编户，影响佃户的土地权属与纳税入口。", zhou, [gw], "grain", [gw]),
    ("heir_entry", 953, "leap1", "丙申", "政治", "柴荣由澶州入朝", "柴荣曾多次请求入朝。《通鉴》记王峻在京时屡阻之，赴黄河巡看后，郭威允柴荣来朝。", "闰正月入朝、二月王峻失势、三月柴荣受封属于不同手续。", courts + " old130", [gw,cr,wang_j], "court", [gw]),
    ("wangjun_removed", 953, 2, "癸亥", "政治", "郭威罢王峻政事，贬往商州", "王峻要求以他人替换范质、李谷，引发郭威召宰相等议处。王峻被控制、贬为商州司马。", "王峻曾主军机并救晋州。亲信取得何种枢密和节镇权力，是此案的重要背景。", courts + " old130", [gw,wang_j,fc,cr], "court", [gw]),
    ("jin_prince", 953, 3, "甲申", "政治", "柴荣任开封尹，进封晋王", "此前柴荣领镇宁军，至此进入京城，任开封尹并封晋王。", "京城职务和王号让柴荣从外镇入中枢。正式皇位仍须等待后来遗制。", courts, [gw,cr], "court", [gw]),
    ("silk_contracts", 953, 5, "丁亥", "经济", "后周返还宋州借丝人户契券", "常思要将任内所贷丝收归公家，朝廷却免去征纳，把已交的归还负债人。", "《旧五代史》也记下还契。政策针对这笔特定的民间债务。", zhou, [gw], "grain", [gw]),
    ("shu_books", 953, 5, "", "文化", "毋昭裔出资营学馆，后蜀准印《九经》", "毋昭裔用私资修办学馆，向孟昶申请刻印经书，获准。", "本条能确认出资与批准，具体版片、印数和完成日期另待版本证据。", printing, [meng], "editions @v54_obj_jiujing", [meng]),
    ("nine_classics", 953, 6, "丁巳", "文化", "后周田敏进呈《九经》印本", "经历后唐立案、后汉补议缺版，田敏至广顺三年进呈印本。《五代会要》同时记载随书进呈的文字与字样书。", "这是后周雕版工程的完成记录。成都同期请刻《九经》是另一次项目。", printing, [gw,fc], "editions @v54_obj_jiujing", [gw]),
    ("liu_held", 953, 6, "", "政治", "王进逵袭朗州，拘刘言", "武平军内部各将自有牙兵，王进逵与刘言相疑。王进逵留周行逢掌潭州，亲率兵袭朗州，拘刘言。", "王进逵向后周上表指控刘言。编年称其所言诬陷，拘押与对外陈报须分看。", west, [liu,wang,zhou_x,gw], "wuping", [gw]),
    ("huai_drought", 953, 7, "", "社会", "淮水变浅，南唐饥民渡河到后周买米", "南唐遇旱，淮水浅至可涉。一些饥民北渡，郭威令准其买粮。", "八月后周调整通行范围，人畜负米可过，舟车大宗粮运受限。", zhou, [gw,jing], "water grain", [gw,jing]),
    ("huai_carts", 953, 8, "己未", "经济", "后周区别准许负米和限制舟车运粮", "南唐利用购粮机会筑仓聚米以供军，后周随后规定人畜负载者准过、舟车运输者不予。", "对过境赈饥的许可延续，但军用大量购粮受约束。", zhou, [gw,jing], "grain water", [gw,jing]),
    ("liu_killed", 953, 8, "", "政治", "潘叔嗣奉王进逵之命杀刘言", "王进逵向后周报事并请求移使府。后周使者赴湖南宣抚，其后刘言在朗州被潘叔嗣所杀。", "刘言先被拘押，后周授意宣抚和王进逵自己的处置相隔。", west, [liu,wang,zhou_x,gw], "wuping", [gw]),
    ("river_report", 953, 9, "己亥", "社会", "白重赞奏报黄河决口修塞", "武成节度使白重赞上报完成修塞。953年黄河多段有决口与修治记载。", "这一回奏报反映一段工程。翌年仍另有派使处理八处决口的命令。", zhou, [gw], "water", [gw]),
    ("wangyin", 953, 12, "壬申", "政治", "郭威拘王殷，命郑仁诲赴邺都", "郭威在病中将入朝的王殷扣押，发制称其谋乱，名为流放而出城后杀之。郑仁诲受命赴邺都。", "《通鉴》称谋乱罪名为诬，并记王殷子被郑仁诲擅杀、家属被迁。", courts, [gw,cr], "court", [gw]),
    ("rite_era", 954, 1, "丙子", "文化", "郭威在大梁行郊祀，改元显德", "郭威患病，郊祀中由礼官代行部分仪节；大赦并改元显德。", "显德年号已在郭威末年使用。柴荣即位后继续沿用。", courts, [gw,cr], "court tomb", [gw]),
    ("eight_breaches", 954, 1, "庚寅", "社会", "后周分遣使者修塞黄河八处决口", "郭威遣周训等分别修塞灵河、鱼池、酸枣一带八处河决。", "多处决口并非同时完成。后周当年冬天又另派李谷巡堤治水。", zhou + " c292", [gw,cr], "water", [gw]),
    ("@v54_reign_fd_guowei_b", 954, 1, "壬辰", "政治", "郭威病逝于大梁滋德殿", "郭威在病中把后事托付柴荣，并令李重进先拜晋王以定名分。壬辰日去世，朝廷暂未发丧。", "宣遗制和柴荣即位另在随后数日。四月郭威安葬嵩陵。", courts, [gw,cr], "court tomb", [gw]),
    ("@v54_reign_fd_chairong_a", 954, 1, "丙申", "政治", "柴荣柩前即位，沿用显德年号", "郭威去世后，晋王柴荣奉遗制即位于柩前。", "改元在郭威在世时已经进行。柴荣登极后不久即面临北汉与辽联军南下。", courts, [cr,gw,lc], "court gaoping", [cr]),
    ("liao_marches", 954, 2, "", "军事", "辽发骑兵到晋阳，同北汉军南下", "刘旻闻郭威卒后向辽请兵。辽遣将率骑兵至晋阳，北汉由张元徽领前队，自团柏向潞州。", "《通鉴》与《辽史》叙出兵缘起的立场不同。可并读双方参战和后续撤退。", battle, [lc,mz,cr], "gaoping", [lc,mz,cr]),
    ("@v54_m05", 954, 3, "癸巳", "军事", "高平之战，柴荣在巴公原击败北汉军", "柴荣与刘旻、辽援军相遇。周右军先退，张永德、赵匡胤等率兵反击，北汉前锋张元徽战死，辽军撤走；刘词带后军赶到，再击退北汉兵。", "《通鉴》和《旧五代史》世宗纪系于癸巳，《新五代史》东汉世家作甲午。高平战后刘旻退回晋阳，后周进围未能取城。", battle + " xin70", [cr,lc,mz,zk], "gaoping", [cr,lc,mz]),
    ("gaoping_captives", 954, 3, "甲午", "社会", "后周在高平整编部分北汉降兵", "后周在高平休军，选部分降兵编为效顺指挥，派去淮上，另给部分人员资装遣散。", "史书还记前夜军中处死曾经降敌的周兵。对降军的做法并非一种办法。", battle, [cr,lc,zk], "gaoping", [cr]),
    ("generals_punished", 954, 3, "己亥", "军事", "柴荣以高平先退之罪诛樊爱能、何徽", "右军败退的主将和部分部属被处死。次日朝廷另行赏功，赵匡胤升为殿前都虞候。", "败将处置与后来普遍拣选禁军分别发生。", battle, [cr,zk], "gaoping", [cr]),
    ("songling_burial", 954, 4, "", "文化", "后周葬郭威于新郑嵩陵", "郭威葬于嵩陵。《通鉴》和《旧五代史》周世宗纪都记乙卯。", "《旧五代史》周太祖纪记为乙巳，而周世宗纪以乙巳为灵驾出东京。此处标到四月。", tomb, [gw,cr], "tomb", [gw,cr]),
    ("frontier_posts", 954, 5, "甲戌", "政治", "王进逵移驻朗州，周行逢掌潭州", "王进逵由潭州移朗州，周行逢掌潭州事，潘叔嗣领岳州团练。", "武平军所属人马分驻三州，各有长官；三州分别驻军。", west, [wang,zhou_x], "wuping", []),
    ("taiyuan_siege", 954, 5, "丙子", "军事", "柴荣到晋阳城下，后周发近州运粮", "周军到晋阳后筹备围城，令泽、潞、晋、绛等州民夫输送军粮。辽援军在忻、代之间。", "编年记城外百姓起初送食，驻军发生剽掠后又多避入山谷。柴荣颁令禁掠。", battle, [cr,lc,mz], "gaoping water", [cr,lc,mz]),
    ("xinkou", 954, 5, "丙申", "军事", "后周与辽兵战于忻口一线", "符彦卿等在忻州迎敌。史彦超出击后与大军拉开距离，战死，周军回退。", "《辽史》另以五月丁酉记南院大王挞烈败符彦卿于忻口。两书记日有一日出入。", battle, [cr,lc,mz], "gaoping", [cr,mz]),
    ("withdraw_taiyuan", 954, 6, "乙巳", "军事", "柴荣撤离晋阳，北汉恢复州县", "周军围城未克，连雨、粮运和忻口战事加重压力。撤军时药元福殿后，军中焚弃部分粮草。", "原已来降的一批州县随后重新归北汉。高平会战结束和太原围城失败应分别理解。", battle, [cr,lc,mz], "gaoping", [cr,lc,mz]),
    ("army_selection", 954, 10, "癸亥", "军事", "柴荣下令挑选禁军，招地方壮士赴京", "后周在高平战后数月重新检阅诸军，留精锐、汰弱者。又从各地募兵，令赵匡胤等选编。", "朝廷重新分派宿卫名额与供养，是军费与战斗力共存的调整。", battle, [cr,zk], "gaoping grain", [cr]),
    ("river_workers", 954, 11, "戊戌", "经济", "柴荣遣李谷治堤，征发数万役夫", "黄河下游连年漫溢，田庐受灾，有人靠采菰稗、捕鱼为食。柴荣遣李谷到澶、郓、齐一带按视堤防并修堵。", "《通鉴》与《旧五代史》都记大规模役夫和约一月工期；数字是史籍记录。", "c292 old114", [cr], "water", [cr]),
    ("hunan_relief", 954, 0, "", "社会", "湖南大饥，周行逢在潭州开仓", "湖南遇饥，部分居民以草木果实为食。周行逢领潭州，命发仓粟赈济。", "这是武平军分镇以后的一次救荒，与951年南唐边镐初入潭州开仓是两件事。", west, [zhou_x,wang,bian], "wuping water", []),
]

events.extend([
    ("@v54_reign_fd_nh_liumin_b", 954, 11, "", "政治", "刘旻病逝，北汉由刘承钧接掌",
     "《通鉴》在显德元年冬记刘旻病重，命儿子刘承钧监国，旋即去世。高平败退和晋阳解围都在此前。",
     "此处沿用《通鉴》的954年系年。《新五代史》作次年十一月，《辽史》将告丧和辽册命系于应历五年十一月。", battle + " xin70", [lc,lj,mz], "gaoping", [lc]),
    ("@v54_reign_fd_nh_liujun_a", 954, 11, "", "政治", "刘承钧接掌北汉，后改名刘钧",
     "刘承钧在刘旻死前先监国，后接掌北汉。《通鉴》将继承与遣使告丧连叙。",
     "刘承钧受辽册命后去掉名中的承字。《辽史》把告丧、吊祭与册命记在955年，帝序据《通鉴》将交接系于954年。", battle + " xin70", [lj,lc,mz], "gaoping", [lj]),
])

put("sources", key("xin70"), title="《新五代史》卷七十·东汉世家",
    url="https://zh.wikisource.org/wiki/新五代史/卷70", note="记北汉刘旻、刘钧继立及高平之战，部分日期与编年书不同。")

put("objects", key("obj_court"), title="柴荣怎样从澶州进入大梁中枢",
    subtitle="储位、枢密职权与显德元年的即位", hasReadingSections=True,
    isTopic=True, symbol="text.book.closed", dynasties=["five_dynasties"], people=[gw,cr,wang_j,fc],
    sources=keys(courts + " old130"), note="", body="\n\n".join([
        "为什么柴荣多次请求入朝",
        "郭威建立后周时，旧部王峻领枢密，柴荣到澶州领镇宁军。《通鉴》记王峻屡阻柴荣来京。953年决河后，王峻出京巡看，柴荣才在闰正月获准入朝。储位问题和谁掌中枢、谁能调军相连。",
        "王峻离开中枢后，朝廷怎样安排柴荣",
        "王峻拟更换范质、李谷而遭郭威罢免。三月柴荣任开封尹、封晋王，接近朝廷军政。岁末仍另有邺都王殷的事件，郭威着力控制的是若干握有实兵的军镇。",
        "显德是在哪位皇帝手里启用的",
        "郭威已在显德元年正月郊祀并改元，晚些时候才病重去世。遗制交皇位于柴荣，柴荣在丙申正式即位。宫中发丧与遗制执行各有过程，新君沿用郭威定下的年号。"
    ]))

legacy_roles = {
    "v54_reign_fd_guowei_b": {gw:"病逝于滋德殿", cr:"受遗制继位"},
    "v54_reign_fd_chairong_a": {cr:"奉遗制柩前即位", gw:"临终安排交接", lc:"其后趁国丧发兵"},
    "v54_m05": {cr:"亲征督战", lc:"北汉主帅，败后回晋阳", mz:"遣辽援军参战", zk:"在周军右翼退走后率兵反击"},
    "v54_reign_fd_nh_liumin_b": {lc:"病重命承钧监国", lj:"先监国后继立", mz:"接北汉告丧"},
    "v54_reign_fd_nh_liujun_a": {lj:"继位并受册", lc:"先命承钧监国", mz:"遣使来册"},
}
eras = {"shu_books":"广政十六年", "shu_flood":"广政十五年",
        "bian_retreat":"保大十年", "bian_exile":"保大十年", "nt_exam":"保大十年",
        "@v54_reign_fd_nh_liumin_b":"乾祐七年", "@v54_reign_fd_nh_liujun_a":"乾祐七年"}
for code, year, month, stem, category, title, body, impact, refs, figures, related, owners in events:
    identifier = key(code)
    previous = tables["events"].get(identifier, {})
    people = list(dict.fromkeys(figures + previous.get("people", [])))
    row = put("events", identifier, title=title, body=body, impact=impact, category=category, kind="历史事件",
              people=people, sources=list(dict.fromkeys(keys(refs + " @v307_calendar") + previous.get("sources", []))),
              objects=[key(name if name.startswith("@") else "obj_" + name) for name in related.split()],
              **dates(year, month, stem, eras.get(code)))
    if identifier in legacy_roles:
        row["peopleRoles"] = {**previous.get("peopleRoles", {}), **legacy_roles[identifier]}
    for owner in owners:
        extend(tables["reignContexts"][owner], "events", [identifier])
        extend(tables["reignContexts"][owner], "sources", row["sources"])

bios = {
    wang: ("王进逵为何能先逐边镐、再夺刘言兵权", [
        ("从静江军卒起步，他先跟随谁", "《新五代史》称王进逵为武陵人，少在静江军，由军卒升为指挥使，随马希萼进入潭州。马氏此前在朗州和潭州各有能调动的军队，他所率兵原属朗州。打进长沙以后，马希萼让这批人修理被焚的府舍而无犒给。王进逵与周行逢一同率众返回朗州，原有部队和将领随之离开潭州。", "@v329_military_labor @v329_liuyan_lang", [zhou_x,liu]),
        ("为何后来与南唐来的两名将领合作", "马楚亡后，刘言坐镇武平军，边镐留镇长沙。由南唐带去的孙朗、曹进因军粮给赏争端在潭州起事，未成而走朗州。王进逵接纳二人，听他们陈说南唐内部的情形，后来令其作前锋。这些从敌营转来的人熟悉地方军政，也把南唐自己如何养兵的问题带到了攻城一方。", "two_defectors liuyan_refuses yuanjiang", [bian,liu,zhou_x]),
        ("收潭州的军队经过哪些要地", "王进逵等奉刘言之命出兵，先取沅江，再攻益阳营寨，沿桥口、湘阴逼近潭州。周行逢等各有分领的部伍，《新五代史》特别写周行逢在益阳破兵。边镐等不到援军而离城，次日王进逵进入。军队进入旧都之后，需要从郭威处争取官号，正式受授武安节度使在次年正月。此时刘言另受武平节度使职，受命对象分列两人。", "yuanjiang yiyang wuping_enters wuping_titles", [zhou_x,liu,bian,gw]),
        ("为什么长沙获胜没有平息武平军内的争斗", "围攻边镐之前，武平军已由多个指挥使分管。战后何敬真、朱全琇各置亲兵，官吏处理公事往往面对多个厅署。王进逵与刘言都担心部将离己，随后又有清除何敬真等人的事件。周行逢向王进逵建议先出兵，王进逵安排他留潭州，自己带兵进朗州。", "wuping_titles liu_held", [zhou_x,liu]),
        ("夺朗州和后来杀刘言经过了几步", "王进逵袭取朗州，先拘刘言，随后写奏报说刘有意归南唐。《通鉴》把所奏指为诬告。后周派使者赴湖南宣抚，又接受移治请求。王进逵回长沙后安排周行逢知朗州，并令岳州将潘叔嗣处死刘言。兵扣旧帅、向朝廷陈报与杀刘言发生在不同环节。", "liu_held liu_killed", [liu,zhou_x,gw]),
        ("从潭州迁回朗州，谁继续留在其他州", "954年王进逵自潭州迁到朗州，周行逢知潭州，潘叔嗣领岳州。武平军重要官署和军队跨州安排，前一年请移军府所涉及的权力又进行调整。这些州的役夫、军储和水道不同，考察王进逵实际掌握的地盘，应逐州看任将、出兵及奉表对象。", "frontier_posts hunan_relief tea_petition", [zhou_x,liu]),
    ]),
    zhou_x: ("周行逢怎样从朗州军士成为潭州主政者", [
        ("早期的军籍为什么值得分开读", "《新五代史》把周行逢、王进逵同记为武陵静江军卒，后来都在马希萼军中任职。《宋史》说周行逢年轻时曾因违法被编入镇兵，辞意带有后代评价。两处都提供了入兵伍、升军校的经历。马氏末年他的权力来自本部兵员，在州府有官职则是后来的事。", "@v329_military_labor @v329_liuyan_lang", [wang,liu]),
        ("离开潭州是在哪一任楚王手下", "马希萼在内战中进入长沙，原随同进城的朗州士兵又被派去修被烧的府舍。王进逵、周行逢见兵士因服役无赏而怨愤，先率领这批人撤回武陵。马希萼令兵追击未能制止。故此时回朗州发生于南唐入潭州之前，既有兵籍转换，也受军役待遇影响。", "@v329_military_labor @v329_hengshan @v54_reign_fd_chu_xichong_b", [wang,liu,bian]),
        ("益阳一战为什么留下两种写法", "刘言遣周行逢和王进逵等率兵逐南唐驻军。《通鉴》将沅江、益阳到城下的行动合写为王逵等连续出兵，《新五代史》则给周行逢单记了击破益阳的战功。两处合看，可以看到战事中各部并进，也应保留史书各自突出谁负责一处营寨的区别。", "yiyang bian_retreat wuping_enters", [wang,liu,bian]),
        ("军中职位如何走到掌理州城", "逐边镐后，郭威给刘言、王进逵等授职，周行逢先为武安行军司马，协助军府。此后周行逢支持王进逵突然袭取刘言所守的朗州。王进逵发兵时由周行逢暂掌长沙。《宋史》又记他曾领集州刺史，藩镇中的带兵差遣与名义官衔有时可以并存。在不同首领之间的调动，逐渐令他有权处理地方军政，也积累了得以守城的兵员。", "wuping_titles liu_held liu_killed", [liu,wang]),
        ("954年为什么在潭州而不是朗州开仓", "王进逵移驻朗州后，安排周行逢知潭州事，并让潘叔嗣领岳州。湖南饥荒时，周行逢发潭州仓粮，史书说部分居民此前以草木果实充饥。开仓的主体是潭州军府，不能据此推论所有州的情况一样。三年前边镐曾开马氏仓，可从两件事对读同一城的救荒。", "frontier_posts hunan_relief @v329_tan_relief", [wang,bian]),
        ("地方史书为什么同时写赈荒、任吏和杀人", "《通鉴》称周行逢以廉介之士充官、生活节俭，又有多桩兵变与清除对手的事。《宋史》同样把治州有条理与对属吏猜忌写在一起。阵中升迁、发粮和城内问责来自不同记事。评价武平军政，需要沿着时序看什么时候用兵威、什么时候地方能得到粮食与官署庇护。", "hunan_relief liu_held liu_killed", [wang,liu]),
    ]),
    wang_j: ("王峻为何能掌后周枢密，又在两年后被贬", [
        ("做宫廷歌者的人后来怎样进入军政", "王峻是相州安阳人，父亲与本地乐营有关。《旧五代史》写王峻早年能歌，依附过后梁、后唐官员，后转入担当财政与军务的官府。五代各朝政权屡换，他的关系网由节帅和近臣扩展到后汉开国集团。其后与郭威相交，渐入带兵和机务的人事圈。", "@v329_three_commands @v329_changan_end", [gw,fc]),
        ("在长安、滑州、汴梁，他负责过什么", "后汉平三镇时，王峻任行营都监，与郭从义在长安处置已经出降的赵思绾。郭威从邺都南下时，他又随军至滑州。《通鉴》载其以攻下京城可掠为言鼓动兵卒。入汴之后，坊市确有劫掠，郭威后来下令制止。整顿兵纪的后来诏令与这次动员发生在不同阶段。", "@v329_changan_end @v54_reign_fd_chengyou_b @v329_kaifeng_looting", [gw]),
        ("在刘赟进京之前，王峻掌握哪些消息", "后汉新主尚未确定的时期，王峻先受李太后任为枢密使。听说郭威在澶州被军士拥立后，他同王殷遣郭崇威到宋州控制刘赟一行。王峻虽未亲自领骑赴宋州，却处于发布命令和沟通兵将的位置。郭威后来登极，王峻仍在中枢，官职又添同平章事。按《旧五代史》，王峻后来临行救晋州时，能自选幕下将吏，由官府供行军资用。", "@v329_liuyun_invited @v329_liuyun_deposed @v54_reign_fd_guowei_a", [gw,lc]),
        ("救晋州时，他为什么先停在陕州", "北汉与辽围晋州时，郭威任王峻领兵支援。王峻在陕州等待北汉兵锋转弱，劝郭威留京，防备兖州慕容彦超乘虚。援军向晋州推进后，北汉、辽兵撤出，周军随后追击。王峻的判断关系到京城留兵、晋州坚守和前线供给，援军到来之前，城中守将、雪天口粮和外地调兵都影响战局。王峻到晋州后仍曾犹豫是否立刻追击，最后另派骑兵追到霍邑。", "@v329_jinzhou_siege yanzhou_siege", [gw,lc]),
        ("王峻出京察看黄河时，柴荣怎样入朝", "953年河决令郭威忧虑，王峻请自行查看。当时柴荣还在澶州，过去请求入朝多有阻碍。王峻离京后，郭威允许柴荣闰正月入朝。《通鉴》把此事写在后来罢免王峻之前。沿着两条时间线读，一个选择关乎修河，另一个关系到养子能否进入中枢。", "heir_entry river_report jin_prince", [cr,gw]),
        ("一次更换宰相的提议怎样导致去职", "王峻在枢密使兼节帅位上要求以颜衎、陈观替范质和李谷。郭威没有同意，召宰相、枢密使等入宫，拘王峻，随后外贬商州。柴荣再被任为开封尹、进封晋王。王峻从晋州战役的主将到远离中枢，其离职也改变了将帅、枢密与储位之间的制衡。", "wangjun_removed jin_prince @v54_reign_fd_chairong_a", [cr,gw,fc]),
    ]),
}
for pid, (title, sections) in bios.items():
    refs = keys(profiles[pid][3])
    put("articles", pid, title=title, dek=tables["people"][pid]["summary"], sources=refs, sections=[
        dict(id=f"{pid}_v330_{i}", title=heading, text=body, kind="史实与解读",
             sources=refs, events=keys(related), people=figures)
        for i, (heading, body, related, figures) in enumerate(sections, 1)
    ])

for pid, heading, body, refs, related, figures in [
    (gw, "围兖、营田与临终的薄葬要求", "郭威平兖州时军队先围城，破城后亦有剽掠；他后来颁赦，赦及部分亲属。营田改隶州县、废租牛课则是另一次改令。显德元年病中，郭威要求雇人营陵、衣纸衣、用瓦棺。关于陵所设置和守陵户的指示，体现丧礼如何直接关联人力征用。", zhou + " tomb", "yanzhou_taken yanzhou_pardon camp_land @v54_reign_fd_guowei_b songling_burial", [cr,wang_j]),
    (cr, "高平胜利与太原撤围之间", "柴荣继位后亲征北汉，右军先退，张永德、赵匡胤和随后抵达的刘词部参与反击。继而调诸州军粮围晋阳，多支部队要兼顾忻、代方向的辽援。见不到攻破城池的结果，后周在六月撤军。按秋冬的诏令，禁军的大规模拣选仍在数月以后。", battle, "@v54_m05 taiyuan_siege xinkou withdraw_taiyuan army_selection", [lc,mz,zk]),
    (lc, "从高平北返到由刘承钧监国", "高平战后刘旻一度带少量骑兵北返，继续整修晋阳城垒。后周虽接收若干州县，却未攻下晋阳，刘旻随后令刘承钧监国，旋即病卒。《通鉴》系在954年冬，《新五代史》作次年十一月，《辽史》在955年记告丧和册立。北汉帝序延用《通鉴》系年，可对照异载。", battle + " xin70", "@v54_m05 withdraw_taiyuan @v54_reign_fd_nh_liumin_b @v54_reign_fd_nh_liujun_a", [lj,mz,cr]),
    (lj, "监国、继位和辽册为何有不同记载", "刘承钧在父亲病重时已受命监国。刘旻死后他掌北汉，接受辽的册命后称刘钧。《通鉴》在954年冬连写死讯、继立与册命，《辽史》在955年记北汉告丧、辽廷奉使。朝中接掌政务与使臣抵达辽廷是不同环节，现存记年亦有分歧。", battle + " xin70", "@v54_reign_fd_nh_liumin_b @v54_reign_fd_nh_liujun_a", [lc,mz]),
    (mz, "辽援北汉先到高平，后至忻口一线", "954年辽穆宗派骑兵南下，北汉与辽兵在晋阳会合，进抵高平而败。后周随后围晋阳，忻、代易手时辽再发兵，史彦超战死，符彦卿等退。《辽史》对忻口接战另记一日。辽兵持续介入河东，而后周高平得胜并未结束周辽在晋阳北面较量。", battle, "liao_marches @v54_m05 xinkou withdraw_taiyuan", [lc,cr]),
    (liu, "获节钺以后，为什么失去朗州", "武平军击败潭州的边镐后，刘言获后周正式授节，又请以朗州为使府并沿楚旧例通贡售茶。王进逵已是潭州节帅，与刘言都掌军，军中亲兵和厅署并立。王进逵袭朗州时先拘刘言，后令潘叔嗣杀之。中原的授职文书没能消除原有军队之间的争夺。", west, "wuping_enters tea_petition wuping_titles liu_held liu_killed", [wang,zhou_x,gw]),
    (bian, "为何952年由长沙退去", "南唐进湖南后征租供戍，又遇孙朗、曹进因粮赏有怨而走朗州。周行逢和王进逵等由沅江、益阳进军，边镐虽试图守城，援兵未至即夜逃。醴陵门桥折造成居民死伤。李璟后来将边镐流放饶州，南唐湖南驻军因而告终。", west, "two_defectors yiyang bian_retreat wuping_enters bian_exile", [wang,zhou_x,liu,jing]),
    (jing, "占潭后两个年度，南唐怎样转向", "南唐军进入潭州后仍试图从益阳经略朗州、由全州进取桂州，后因武平军转守为攻失去长沙。李璟罢边镐、议休兵，财政和工役的纠纷并未一并结束。旱年淮南民众渡淮求粮，同一条河上也出现军仓购粮和后周限制舟车的行动。", west + " " + zhou, "bian_retreat bian_exile huai_drought huai_carts", [bian,liu,gw]),
]:
    article = tables["articles"][pid]
    sid = f"{pid}_v330_extension"
    article["sections"] = [row for row in article["sections"] if row["id"] != sid]
    article["sections"].append(dict(id=sid, title=heading, text=body, kind="史实与解读",
                                    people=figures, events=keys(related), sources=keys(refs)))
    extend(article, "sources", keys(refs))
    extend(tables["people"][pid], "sources", keys(refs))

for owner, figure, role, inverse in [
    (gw, wang_j, "参与建立后周，其后被罢免的枢密使", "先授机务，后贬其往商州的后周君主"),
    (cr, wang_j, "在枢密任上多次阻柴荣入朝的旧臣", "任镇宁节度使时请求入朝的郭威养子"),
    (gw, wang, "获授武安军节度使的潭州军将", "在收长沙后授其军职的后周君主"),
    (jing, wang, "受刘言命攻潭，逐走南唐所任边镐", "所遣边镐败走长沙的南唐君主"),
    (gw, zhou_x, "受授武安行军司马的武平军将领", "在潭州易手后分别授职的后周君主"),
]:
    period = "广顺至显德元年"
    if not any((row["from"], row["to"], row["period"]) == (owner, figure, period) for row in data["associations"]):
        data["associations"].append(dict(**{"from":owner, "to":figure}, role=role, inverse=inverse,
                                         period=period, note=profiles[figure][2], sources=keys(profiles[figure][3])))
    extend(tables["reignContexts"][owner], "people", [figure])

for eid, figures, guide in [
    ("v329_military_labor", {wang:"率朗州士兵撤回武陵", zhou_x:"与王进逵共同部领士兵"}, "wuping"),
    ("v329_liuyan_lang", {wang:"参与推刘言任武平留后", zhou_x:"武平军将领"}, "wuping"),
    ("v329_tan_relief", {}, "wuping"),
    ("v329_hunan_dues", {}, "wuping"),
    ("v329_changan_end", {wang_j:"与郭从义入城拘赵思绾"}, "court"),
    ("v329_chanzhou", {wang_j:"事后令郭崇威到宋州"}, "court"),
    ("v329_jinzhou_siege", {wang_j:"奉郭威命率军援晋州"}, "gaoping"),
    ("v329_printing_plan", {}, "editions"),
]:
    event = tables["events"][eid]
    extend(event, "people", figures)
    if figures:
        event.setdefault("peopleRoles", {}).update(figures)
    extend(event, "objects", [key("obj_" + guide)])

chapters = [
    ("five_dynasties", "fd-guowei-revenue-and-rotation-952-954", "从围兖到柴荣继立，后周如何调兵理财",
     "后周建立后，兖州慕容彦超向北汉、辽和南唐联络，举兵拒周。郭威先让沂密两州脱离泰宁军，又遣各将围攻，在援军未能救兖后亲征。攻入兖州出现剽掠，后来下赦处理被胁从的将吏及亲属。守城索财、破城杀掠和发赦安人，分在不同日期，居民面对的压力也相续变化。\n\n同时后周需要牛皮、盐曲收入和营田供给。朝廷削减部分牛皮岁输、允许余皮自用交易，将营田撤出专官，原佃户带田宅、耕牛、农具转为州县户。黄河仍时有大的修塞工程，淮南旱年有人北渡买粮，准许小额粮食通行以后又限制舟车大宗运粮。能减免的财物与需要征用的人力并存。\n\n枢密使王峻有开国与救晋州之功，任内还与柴荣入朝发生冲突，953年被贬商州。柴荣任开封尹、进封晋王，次年奉郭威遗制即位。郭威要求陵事从俭和雇用工匠，四月葬新郑嵩陵。另从国子监进呈九经印本可以看到，一些文教事业跨越几次朝廷改换才完成。",
     zhou + " " + courts + " " + printing + " tomb", "obj_grain obj_water obj_court obj_tomb obj_editions"),
    ("five_dynasties", "fd-wuping-after-nantang-952-954", "长沙再易手，湖南军府怎样分驻三州",
     "南唐边镐进入长沙后以马氏仓赈饥，军府继续需要从地方征租供戍。部分南唐旧军因粮赏不足起事，未成而转投朗州。李璟召军府主将刘言入朝，刘言拒绝赴金陵，王进逵、周行逢等从武陵率兵经沅江、益阳、湘阴，逼至潭州。边镐夜走，城民出逃时桥折，官军的换防过程对在城居民有直接后果。\n\n重新掌潭州后，刘言请将使府治所放在朗州，同时争取按马楚旧规入贡卖茶。后周分别任王进逵、何敬真、周行逢等人，各掌地方军队。后来诸将有自己的兵队与议事厅，刘言和王进逵相互猜疑。王进逵袭取朗州，先拘刘言，再向后周报告，刘言后被其派人杀害。\n\n到954年，王进逵赴朗州，周行逢留潭州，潘叔嗣守岳州。湖南又有饥荒，周行逢在潭州开仓。早先边镐所用马氏仓与此时武平军所掌仓廪，连接了数年里连续变化的赋役、救荒和各州军权。",
     west, "obj_wuping obj_water"),
    ("song_liao_xia_jin", "slxj-gaoping-jinyang-liao-954", "从高平到晋阳，辽的两次出兵怎样影响战局",
     "954年后周君位交接以后，北汉向辽请兵，辽援骑兵与刘旻在晋阳会合，再经潞州南下。柴荣率军到高平一带，最初一翼败退，随后数支军队重整阵线并追击。辽军先撤，北汉主退回晋阳。高平的直接后果是北汉南下遇挫和后周改变部分军将任用，而在晋阳设防的北汉朝廷仍能调兵求援。\n\n柴荣继续向晋阳集兵并征发附近州县运粮。辽在忻、代一线再派援兵，史彦超战死，符彦卿退兵。围晋阳的周军又逢连雨与转运困顿，放弃围城并在撤退中损失粮草。先前降周的许多州县后来又归北汉。辽兵介入的两场较量分别发生在高平和忻口附近，战术进退与一座都城的最后归属需要分开追踪。\n\n《通鉴》在显德元年冬连写刘旻去世与刘承钧掌政，《新五代史》对刘旻卒年另系次年，《辽史》在应历五年记告丧与册封。早于册封的北汉朝内监国、掌政与之后正式有使者往返的辽廷动作各具日期。帝序沿用《通鉴》系年，保留其他记载供对读。",
     battle + " xin70", "obj_gaoping"),
]
for dynasty, cid, title, body, refs, related in chapters:
    profile = next(row for row in data["dynastyProfiles"] if row["id"] == dynasty)
    profile["sections"] = [row for row in profile["sections"] if row["id"] != cid]
    profile["sections"].append(dict(id=cid, title=title, text=body, sources=keys(refs), readings=keys(related)))
    extend(profile, "sources", keys(refs))

data["version"] = 304
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
