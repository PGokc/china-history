#!/usr/bin/env python3
"""Deepen the early Five Dynasties in 919–920."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (293, 294)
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
    existing_events = {
        "wu_death": "v54_reign_fd_wu_longyan_b",
        "wu_accession": "v54_reign_fd_wu_pu_a",
    }
    if name.startswith("@"):
        return name[1:]
    return existing_events.get(name, "v320_" + name)


def keys(names):
    return [key(name) for name in names.split()]

for name, title, url, note in [
    ("chron", "《资治通鉴》卷二七一·后梁纪六", "https://zh.wikisource.org/zh/資治通鑑/卷271",
     "载德胜河防、吴国换主、同州转属与前蜀北巡。"),
    ("liao", "《辽史》卷二·太祖纪下", "https://zh.wikisource.org/zh/遼史/卷2",
     "记神册四年修辽阳、五年创制和颁行契丹大字、任官与天德战事。"),
    ("liang", "《旧五代史》卷九·梁末帝纪中", "https://zh.wikisource.org/zh/舊五代史/卷9",
     "从后梁一侧追查贞明年间濮州、河中等地的任命与军事。"),
    ("wuyue", "《吴越备史》卷二·武肃王下", "https://zh.wikisource.org/wiki/吳越備史/卷2",
     "记钱氏父子受命攻吴，另载狼山、无锡和八月通好。"),
    ("hegui", "《旧五代史》卷二十三·贺瑰传", "https://zh.wikisource.org/zh-hans/旧五代史/卷23#贺瑰",
     "载贺瑰由郓入梁、贞明年间河上用兵及于行台退军。"),
    ("lijianji", "《旧五代史》卷六十五·李建及传", "https://zh.wikisource.org/zh-hans/旧五代史/卷65#李建及",
     "记许州本姓王、典亲军、德胜解围、出守代州及援同州。"),
    ("star", "杭州孔庙碑林·钱元瓘墓石刻星图", "https://kmbl.hzwbzx.cn/stele/view?id=52",
     "馆藏著录石刻的年代、出土部位、存星与刻法。"),
    ("star_catalog", "奈良文化财研究所学报第102册", "https://sitereports.nabunken.go.jp/files/attach/54/54283/132169_1_%E6%96%87%E5%8C%96%E8%B2%A1%E8%AB%96%E5%8F%A2.pdf#page=198",
     "列出吴越墓星图考古报告与研究，便于追查比较材料。"),
]:
    put("sources", key(name), title=title, url=url, note=note)

chron = "@v318_chron18 chron"
north = f"{chron} liang hegui lijianji @v319_xie"
wu = f"{chron} @v308_wu"
wuyue = f"{wu} @v309_wuyue wuyue"
shu = f"{chron} @v315_shu"
liao = f"{chron} liao @v318_liao"
xiao, cx, lcs = "fd_youzheng", "fd_cunxu", "fd_licunshen"
he, li = "fd_hegui", "fd_lijianji"
qx, ql, pen = "fd_wy_yuanguan", "fd_wy_qianliu", "fd_pengyanzhang"
yan, pu, meng = "fd_wu_longyan", "fd_wu_pu", "fd_yangmeng"
xu, bian, yq = "fd_xuwen", "fd_nt_bian", "fd_yankeqiu"
wu_ancestor, liu, zhu = "fd_wu_xingmi", "t_liuxun_yanzhou", "fd_zhuyouqian"
sz = "fd_lisizhao"
wy, ly, ma, ba = "fd_fs_wangyan", "fd_sh_liu_yan", "fd_chu_mayin", "s_liao_taizu"

profiles = {
    he: ("贺瑰", "从淮南旧将到后梁河上主帅",
         "早年曾从朱瑄，后归朱温。在后梁末年总领北面行营，与晋军战于胡柳陂、德胜。", north),
    li: ("李建及", "从魏博亲兵到解德胜、援同州的将领",
         "许州人，本姓王。随晋取魏博，统银枪效节军，在德胜助军渡河，后随军解同州之围。", north),
    pen: ("彭彦章", "自舒州出战狼山江的吴国将领",
          "吴舒州刺史。919年与陈汾领水军拒吴越，狼山江战败后身亡，吴国随后处置其副将。", wuyue),
    meng: ("杨濛", "受封庐江郡公而未能嗣吴的杨氏宗室",
           "杨行密之子。杨隆演称吴国王后封庐江郡公，先后外任楚州与舒州；920年由弟杨溥继位。", wu),
}
for pid, (name, call, summary, refs) in profiles.items():
    put("people", pid, name=name, call=call, summary=summary, dynasty="five_dynasties", era="五代十国",
        kind="宗室" if pid == meng else "人物", parent=wu_ancestor if pid == meng else None,
        temple="", reign="", note="", sources=keys(refs))

readings = [
    ("rivers", "德胜和杨村为何要在黄河两岸筑城", "夹河城寨、浮梁和潘张粮垒", north, [cx, lcs, li, he, xiao], [
        ("南北两城靠什么互相接应", "胡柳陂以后，李存审在德胜两岸筑城。渡口两侧都有驻兵，仍需要船运和报信。919年贺瑰围住南城，把连在一起的战船布在河中，北岸的晋军一时不能渡河。擅水的马破龙先到南城，才把守军缺少矢石的情况传回来。"),
        ("两座浮梁的材料为什么不同", "贺瑰死后，王瓒在德胜上游的杨村修两岸营垒，调洛阳竹木为浮梁，军粮由滑州输送。晋方李存进在德胜没有竹索等惯用材料，用苇索维系大船，再固定于岸侧土山巨木。两处工程各依赖不同供料渠道，浮桥既输兵，也维系粮运。"),
        ("粮垒成了双方争夺的目标", "梁在潘张筑垒储粮，连接杨村。李存勖率骑兵沿河南岸截取梁饷，回军遇伏；其后再战，梁军也遭重挫。战报中的损失数字只能随各段史文理解。守住渡口、保障馈运与赢下一次接战，各有不同的时间和代价。"),
    ]),
    ("river_war", "狼山江胜了，吴越为何又在无锡失利", "同一年的江面、陆路与遣还俘虏", wuyue, [pen, qx, ql, xu, bian], [
        ("梁的诏书如何牵动江、淮", "919年后梁诏吴越攻淮南，钱镠令儿子钱传瓘领船队自东洲进军。吴派舒州刺史彭彦章和裨将陈汾迎战。舒州官职说明彭的任所，真正接战的狼山江则位于长江下游。吴方迎敌将领的任所与接战地相隔颇远。"),
        ("一场江战和一场陆战如何分读", "四月在狼山江，钱传瓘击败吴水军，《通鉴》记彭彦章力战后自杀，《吴越备史》则写吴越斩彭彦章。史书保留风向、舟行与船上用物的叙述，舰船、斩俘之数无需视为逐船清册。六月吴在沙山还击，七月钱传瓘攻常州，于无锡遭徐温击退。无锡用兵时久旱，通航和陆上的军情已不同。"),
        ("为何没有乘势一路打到苏州", "徐知诰提议借胜势袭苏州，徐温决定收兵。同年徐温遣使以吴王书送归无锡所俘人员，钱镠也派使议和。从渡江攻吴到遣返战俘隔了数月，不能将两役的战果合成一场决战。编年以长期休兵评价此后吴的境内情势，仍须和边地其他冲突分开读。"),
    ]),
    ("wu_state", "杨隆演怎样建吴国，杨溥又怎样入继", "王号、文书官职与广陵金陵之间的权力", wu, [yan, pu, meng, xu, yq], [
        ("武义元年启用了哪些制度", "杨隆演没有接受徐温等所请的帝号，于919年四月朔即吴国王位，改元武义，置宗庙、社稷与百官，部分宫廷礼仪依天子礼。徐温拜大丞相、都督中外诸军事，徐知诰参政，殷文圭为翰林学士。《吴越备史》称隆演称帝，《吴世家》与《通鉴》都写他不受帝号；这里依后两书使用国王称号。"),
        ("哪些地方事务由广陵过问", "吴曾禁民私藏兵器，卢枢建议编民为兵、使其乡里自卫。次年庐江有人告县令受贿，徐知诰遣杨廷式调查。杨廷式认为应追查上级张崇和受献的都统，谈话随即中止。文献能见到诉讼触及权势的路径，未见这起诉讼的最终裁决。"),
        ("同一家里的三人各站在哪里", "杨隆演生病，徐温到广陵议继承，丹杨郡公杨溥先监国，庐江郡公杨濛又外徙。杨隆演五月去世，杨溥六月即吴王位。927年杨溥才即皇帝位。若读到后世追尊杨隆演为宣皇帝，应同他生前使用的国王称号分开。"),
    ]),
    ("tongzhou", "同州一地如何使梁、晋重新调兵", "节钺归属、河中粮价与渭水追兵", north, [zhu, xiao, cx, lcs, li, liu], [
        ("朱氏为什么向两个军府求任命", "朱友谦借兵袭取同州，委儿子朱令德主持军府。起初向大梁求节钺，后梁不允，稍后转让朱友谦兼领忠武；诏书下达时，朱氏已从晋王取得给朱令德的任命。后梁随即发兵，一地同时有两条授命渠道。"),
        ("远援为何推高河中的粮草价格", "刘鄩领梁兵围同州，晋派李存审、李嗣昭和李建及等驰援。河中长期事梁，当地军将对归向仍有犹疑。诸军聚集，通鉴说草料与粮价高涨，朱氏子弟希望暂归梁以止战。这段记载可见驻军和供给的压力，书中没有连续的市价账。"),
        ("解围以后为什么还要到渭水", "晋援军抵河中渡河，进驻朝邑，分军攻华州。李存审等等待数旬才进逼，梁军初败后仍守罗文寨，后来夜退，再被追至渭水。营垒、粮价和辖地交错出现，使河中易手可以从当地经历细读。"),
    ]),
    ("shu_tour", "王衍北巡途中，前蜀州县要供办什么", "祀庙、散关与嘉陵江上的龙舟", shu, [wy, "fd_fs_wangjian"], [
        ("即位后如何追念先帝", "王衍919年祀南郊、行赦。次年闰六月在万里桥作高祖原庙，在宫廷之外祭父。华阳尉张士乔认为祭礼有违旧章，上疏后获罪，流放途中自尽。可与王建玉哀册对读，永陵葬礼和儿子后来祭庙相隔两个年头。"),
        ("巡行与前线交兵如何重合", "919年蜀军出散关攻岐，遇雨而返，分兵驻守兴元等处。920年王衍发成都北行，在安远城停留，又命王宗俦等从不同道路出军。蜀兵有局部胜战，也因缺粮撤回。沿途的车驾仪仗不能替代各路接战记录。"),
        ("仪仗一路经过哪些居民", "王衍到利州后改由水路往阆州。编年写画船沿江排列、州县须供办。又记阆州民女何氏被纳入宫、原订婚家得到帛。州县负担未有账目可核，这一事件也不宜扩为每州通例。分开读礼仪和地方个案，才能看见王室巡行在州县如何落地。"),
    ]),
    ("script", "契丹大字何时创制，又何时颁行", "神册五年正月与九月", liao, [ba, "s_liao_han_yanhui"], [
        ("本纪给了哪两个时点", "《辽史》太祖纪在神册五年正月记始制契丹大字，九月记字成并下诏颁行。两条都在920年，前一条是开始创制，后一条才是成书后推行。年表若只保留一个年份，可以回到本纪辨别事件阶段。"),
        ("正月乙丑与九月壬寅如何核对", "神册五年九月条先写己丑朔，再写壬寅颁行。壬寅是该月第十四日。同卷还在五月记吴越使献犀角与珊瑚，在闰六月记官职任命。并列读这些条目，可以分清文字改革与外交、职官活动的日程。"),
        ("后来的契丹铭刻怎样使用", "契丹文字可用在墓志等实物上，其出现有不同年代。920年这里谈的是契丹大字。契丹小字另有形成过程。后来的铭刻能说明有人使用这些文字，仍需根据石刻本身的时间、文字类型和出土地点判断具体用途。"),
    ]),
    ("star", "钱元瓘墓石刻星图", "吴越王墓后室顶部的天文图", "star star_catalog @v309_wuyue", [qx], [
        ("星图原来安放在哪里", "据杭州孔庙碑林著录，1965年石刻出土于吴越国王钱元瓘墓的后室顶部，刻成时代标为后晋天福六年（941）。它原是墓室顶部的构件，今天可在杭州孔庙碑林的星象馆参观。"),
        ("石刻用哪些线表示天上的星", "馆藏资料称星点之间以双线相连，现存石刻星数183颗。石面残损、摹本复原以及原刻数是不同的统计口径，这里采用馆方给出的现存数。星点的分组和连线供读图使用，墓主也在同一册资料中得到标明。"),
        ("为什么从919年的钱传瓘可以读到它", "领吴越舟师与徐温交兵的传瓘，后来袭位时改名元瓘，是同一人。狼山江和无锡的记录属于从军时期，星图属其身后的墓葬。将它们相连，可以从钱氏继承读到王墓制度与刻石工艺。石刻出土地本身不能证明制图底本在杭州观测。"),
    ]),
]
for code, title, subtitle, refs, people, sections in readings:
    put("objects", key("obj_" + code), title=title, subtitle=subtitle, hasReadingSections=True,
        isTopic=code != "star", symbol="sparkles" if code == "star" else "text.book.closed",
        dynasties=["five_dynasties", "song_liao_xia_jin"] if code == "script" else ["five_dynasties"],
        body="\n\n".join(value for section in sections for value in section),
        note="", people=people, sources=keys(refs))

# The date table uses the Tang–Five Dynasties calendar, with civil years
# shown as in that table. The last month of 919 begins on December 25.
starts = {
    919: "庚午 己亥 己巳 戊戌 丁卯 丙申 丙寅 乙未 乙丑 乙未 乙丑 甲午".split(),
    920: "甲子 甲午 癸亥 癸巳 壬戌 辛卯 庚寅 己未 己丑 己未 戊子 戊午".split(),
}
months = "正 二 三 四 五 六 七 八 九 十 十一 十二".split()
cycle = [f"{'甲乙丙丁戊己庚辛壬癸'[i % 10]}{'子丑寅卯辰巳午未申酉戌亥'[i % 12]}" for i in range(60)]
liang5, liang6 = "贞明五年", "贞明六年"
jin5, jin6 = "天祐十六年", "天祐十七年"
wu1, wu2 = "武义元年", "武义二年"
shu1, shu2 = "乾德元年", "乾德二年"
liao4, liao5 = "神册四年", "神册五年"

events = [
    ("desheng", 919, 1, "", jin5, "军事", "李存审在德胜夹河筑城",
     "胡柳陂战后，李存审在德胜黄河两岸修筑城寨，控制渡口。晋王命他代周德威统内外番汉马步军。",
     "渡口守备既依赖两侧驻军，也依赖船只、报信和粮运。", north, {lcs: "筑南北两城", cx: "授李存审总管"}, "rivers", []),
    ("shu_altar", 919, 1, "辛巳", shu1, "文化", "王衍祀前蜀南郊并行大赦",
     "王衍在乾德元年正月祀南郊，大赦。上年十二月曾颁改元乾德之诏。",
     "郊礼与改年号、即位、葬先帝各有日期。", shu, {wy: "亲行郊祀"}, "shu_tour @v319_obj_yongling_jade", [wy]),
    ("liaoyang", 919, 2, "丙寅", liao4, "社会", "辽阳故城修为东平郡，迁入汉民及渤海户",
     "《辽史》记修辽阳故城，迁汉民、渤海户填实，改称东平郡，置防御使。",
     "材料称迁入人户及设官，没有留下该次人户的完整名册或数量。", liao, {ba: "修城设东平郡"}, "script @v318_obj_shence", [ba]),
    ("shu_sanguan", 919, 3, "丙戌", shu1, "军事", "前蜀出散关击岐，遇雨还兵",
     "王宗播等从散关渡渭，击退岐军，暴雨后还军，分兵驻兴元、凤州和威武城。",
     "同期王宗昱另攻陇州未克。前锋接战与几处驻守有分别。", shu, {wy: "在位期间北路出军"}, "shu_tour", [wy]),
    ("east_ships", 919, 3, "", liang5, "政治", "后梁诏吴越进兵淮南，钱传瓘从东洲出发",
     "钱镠奉梁廷诏令，以钱传瓘为诸军都指挥使，率船队先从东洲进。吴遣舒州刺史彭彦章与陈汾迎敌。",
     "钱传瓘后来改名钱元瓘，此时在吴越国王钱镠麾下领军。", wuyue,
     {xiao: "下诏", ql: "遣将进兵", qx: "率舰出发", pen: "奉吴命拒敌"}, "river_war", [xiao, ql]),
    ("wu_title", 919, 4, "戊戌", wu1, "政治", "杨隆演即吴国王位，改元武义",
     "徐温等请吴王称帝，杨隆演不许。四月朔即吴国王位，建宗庙、社稷，置百官，一些宫廷仪节用天子礼。",
     "《吴越备史》写作称帝。这里从《通鉴》和《新五代史》，把国王、宫廷礼制与后来的追尊分开。", wuyue,
     {yan: "即吴国王位", xu: "率将吏劝进", bian: "参政并知内外诸军事", yq: "任门下侍郎"}, "wu_state", [yan]),
    ("wolf", 919, 4, "乙巳", liang5, "军事", "狼山江之战，吴越击败吴水军",
     "钱传瓘率水军接战于狼山江，吴军败，彭彦章死。事后吴国治陈汾不救之罪，并给彭家供养。",
     "《通鉴》记彭力战后自杀，《吴越备史》说彭被吴越所斩。两书关于斩俘的数字也有出入。", wuyue,
     {qx: "领吴越水军", pen: "率吴军接战后死亡", ql: "遣钱传瓘", yan: "时为吴国王"}, "river_war star", [ql, yan]),
    ("south_fort", 919, 4, "", liang5, "军事", "贺瑰攻德胜南城，李建及助军渡河",
     "梁军围攻德胜南城，以战舰阻断北岸援军。马破龙先入南城问讯，李建及率亲军打通水道，梁军退离南城。",
     "晋方列传与梁将列传都记夹河相持及这次退兵，详略有别。", north,
     {he: "率梁军围南城", cx: "从北岸来援", li: "领亲军协助打通河道"}, "rivers", [xiao]),
    ("jingnan", 919, 5, "", liang5, "军事", "楚攻荆南，吴两路出兵牵制",
     "荆南向吴求救。吴派刘信由浏阳方向进潭州，同时命李简率水军攻复州。楚军撤离荆南，复州守官为吴所擒。",
     "吴在与吴越交兵同一年还出师荆、楚。潭州方向和复州水路各有任务。", wu,
     {yan: "吴在位君主", ma: "楚在位君主"}, "river_war", [yan, ma]),
    ("shashan", 919, 6, "", liang5, "军事", "吴军在沙山击败吴越军",
     "狼山江交战后两月，《资治通鉴》又记吴在沙山获胜。",
     "沙山一条极简，保留史书记载的月份与结果；长篇的无锡交兵记在七月。", wuyue,
     {yan: "吴国王", ql: "吴越国王"}, "river_war", [yan, ql]),
    ("wuxi", 919, 7, "壬申", liang5, "军事", "无锡交战，徐温击退吴越军",
     "钱传瓘攻吴常州。徐温领军抵御，陈璋走水路从海门趋敌后。无锡交战时旱久草枯，吴军乘风纵火，吴越退。",
     "《吴越备史》也记本次两名将领战死、军队撤回。无锡与四月的狼山江是不同战场。", wuyue,
     {xu: "督吴军作战", qx: "率吴越军攻常州", bian: "战后建议袭苏州"}, "river_war", [yan, ql]),
    ("yang_titles", 919, 7, "丙戌", wu1, "政治", "吴封杨濛庐江郡公、杨溥丹杨郡公",
     "杨隆演在即吴国王位后给四位弟弟和儿子杨继明封郡公。杨濛封庐江，杨溥封丹杨。",
     "封号与后来出任的团练使、监国是不同职事。", wu, {yan: "封弟与子", meng: "受封庐江", pu: "受封丹杨"}, "wu_state", [yan]),
    ("hegui_death", 919, 8, "乙未", liang5, "政治", "贺瑰去世，王瓒领后梁北面行营",
     "后梁宣义节度使贺瑰去世，开封尹王瓒继任北面行营招讨使。",
     "王瓒继而经营德胜上游的杨村渡口，朝廷换将后仍在黄河上维持防线。", north,
     {he: "卒于行台退兵之后", xiao: "改任北面招讨"}, "rivers", [xiao]),
    ("yangcun", 919, 8, "", liang5, "经济", "王瓒经营杨村，调洛阳竹木修浮梁",
     "后梁军从黎阳渡河，此后于德胜上游杨村夹河筑垒，以洛阳竹木构浮梁，滑州接续馈运。",
     "竹木供应、工地与军粮来源分布在不同地方，河防要靠多地持续运输。", north,
     {xiao: "后梁在位君主", cx: "晋方与其长期相持"}, "rivers", [xiao]),
    ("reed", 919, 8, "", jin5, "经济", "李存进用苇索连船，在德胜架浮梁",
     "晋军没有惯用的竹索等物，李存进用苇索联结大船，又缚于岸上土山巨木，一个多月后成桥。",
     "技术细节传自编年，河上没有一套双方通用的取材方式。", north,
     {cx: "晋军主帅", lcs: "此前经营德胜两城"}, "rivers", []),
    ("peace", 919, 8, "", liang5, "社会", "吴遣还无锡俘虏，吴越遣使议和",
     "徐温遣使奉吴王书送还无锡所俘人员，钱镠遣使求和。《吴越备史》从吴来使通好一侧记载议和。",
     "俘虏是否归乡影响他们的家庭。史书所记长期休兵指两国此后关系的总体变化。", wuyue,
     {yan: "书信以吴王名义送出", xu: "命使送还战俘", ql: "遣使议和"}, "river_war", [yan, ql]),
    ("han_order", 919, 9, "丙寅", liang5, "政治", "后梁削刘岩官爵，钱镠受诏而未进兵",
     "梁廷因刘岩另立国号，诏夺其原授官爵，并命钱镠讨之。钱氏虽受命，未发兵。",
     "与三月吴越奉命进攻淮南对读，同是后梁诏书，后来执行有别。", wuyue,
     {xiao: "削授命官爵", ly: "在岭南自建政权", ql: "受命未发兵"}, "river_war @v319_obj_yuehan", [xiao, ql, ly]),
    ("meng_chu", 919, 10, "", wu1, "政治", "杨濛出任楚州团练使",
     "杨濛对徐氏掌权有言，徐温不悦。十月出为楚州团练使。这是吴所辖的楚州。",
     "楚州是淮河附近州名。授楚州官与马殷所治的楚国没有直接关系。", wu,
     {meng: "受命离广陵", xu: "此时掌吴国军政", yan: "在位吴国王"}, "wu_state", [yan]),
    ("north_work", 919, 10, "", jin5, "社会", "晋发徒扩大德胜北城",
     "李存勖到魏州后征发劳力扩建北城，晋、梁继续在渡口交战。编年称发徒数万。",
     "记录可以说明河防需要大量人工，仍无法据此得出每个州县的实到人数。", north,
     {cx: "发徙役修城", "fd_jingtang": "后在河滩上与梁交战", "fd_zhiyuan": "河战中曾让马救石敬瑭"}, "rivers", []),
    ("food_post", 919, 12, "", liang5, "经济", "潘张粮垒被截饷，晋军归途遇伏",
     "后梁在潘张筑垒囤积军粮，距杨村五十里。晋王率骑截饷，回程在要道遇伏而败。",
     "贞明五年十二月跨公元919与920年，截饷未载干支。", north,
     {xiao: "在位时梁设潘张粮垒", cx: "由河南岸西上截饷"}, "rivers", [xiao]),
    ("puyang", 919, 12, "戊戌", liang5, "军事", "王瓒河战失利，晋军随后取濮阳",
     "再战时王瓒先得俘晋将，后来军败渡河，晋军进取濮阳。后梁以戴思远替王瓒主北面。",
     "戊戌是这一月初五，仍在公元919年。文中前后数次进退须同截饷伏击分开。", north,
     {xiao: "以戴思远代王瓒", cx: "出军再战，后取濮阳"}, "rivers", [xiao]),
    ("gold_prefecture", 919, 12, "己酉", shu1, "政治", "王衍夺王宗朗官爵，命桑弘志进讨",
     "蜀廷削雄武节度使王宗朗官爵，复其本名全师朗，命桑弘志讨之，次年正月获全师朗于金州，送成都后赦免。",
     "己酉在乾德元年腊月，已入公元920年。削官、取城与赦免分属不同环节。", shu,
     {wy: "夺官，后释全师朗"}, "shu_tour", [wy]),
    ("militia", 919, 12, "", wu1, "社会", "吴改议团结乡兵自卫",
     "吴先禁百姓私蓄兵器，编年说盗贼反多。御史台主簿卢枢建议编组乡民习战，以卫家乡，得到采纳。",
     "武义元年腊月横跨公元919和920年。《通鉴》未给日次，也未写其后各州实行的规模。", wu,
     {yan: "在位时采纳乡兵建议", bian: "时参与吴国政事"}, "wu_state", [yan]),
    ("magistrate", 920, 1, "", wu2, "社会", "庐江民告县令受贿，杨廷式拟查上司",
     "徐知诰派御史杨廷式到庐江调查。杨廷式说县令为张崇取财，应上查张崇及都统。徐知诰没有继续遣他按其议办理。",
     "传书记的是问答以及徐知诰此后仍重杨廷式，未交代原告最后是否得到赔偿或申雪。", wu,
     {bian: "命御史查官案", yan: "在位吴国王", xu: "当时任都督中外诸军事"}, "wu_state", [yan]),
    ("school", 920, 3, "", "乾亨四年", "文化", "刘岩采纳杨洞潜设学、开举和铨选建议",
     "据编年，杨洞潜向南汉主请立学校、开贡举、设官员铨选，刘岩同意。",
     "书中没有考试名录、取士人数或学校分布。可与刘岩建国时置官和沿用幕僚对读。", chron + " @v319_guang",
     {ly: "采纳杨洞潜建议"}, "@v319_obj_yuehan", [ly]),
    ("post_daizhou", 920, 3, "", jin6, "政治", "李建及离牙军，出任代州刺史",
     "李建及常以所得赏赐分给部下。监军韦令图向晋王报告此事，晋王起疑，令李建及出守代州。",
     "转任后他仍参加同州援军。史书所载猜疑不能当成已有谋反证据。", north,
     {li: "被解除牙军职，出守代州", cx: "命李建及转任"}, "rivers tongzhou", []),
    ("tongzhou_seal", 920, 4, "己酉", liang6, "政治", "同州先后见梁和晋的节度任命",
     "朱友谦袭同州、使子令德任留后，表请节钺未允。梁后来允其兼领忠武军，令下时朱氏已得到晋王任命令德。",
     "梁命任朱友谦兼领，晋命授朱令德节度使，两道命令的受授对象不同。", north,
     {xiao: "授朱友谦兼镇", zhu: "夺同州并请任", cx: "命朱令德为官"}, "tongzhou", [xiao]),
    ("wuyue_liao", 920, 5, "丙寅", liao5, "经济", "吴越使赴契丹，所献有犀角与珊瑚",
     "钱镠遣滕彦休赴契丹。太祖纪列所献物中有犀角、珊瑚，又记阿保机授官遣还。",
     "贡物能显示两地使节携物往来。仅此一条不足以还原各物的原产地和贸易路线。", liao,
     {ba: "接见使臣", ql: "遣滕彦休"}, "script @v319_obj_qianzhou", [ba, ql]),
    ("wu_regent", 920, 5, "", wu2, "政治", "杨溥奉吴王命监国，杨濛外任舒州",
     "杨隆演病时徐温自金陵来到广陵，安排丹杨郡公杨溥监国，改杨濛为舒州团练使。",
     "《新五代史》指出杨濛按兄弟长幼本可入继，并将越次归于徐氏的选择。", wu,
     {yan: "病中命弟监国", pu: "由郡公转为监国", meng: "迁舒州", xu: "定承嗣人选"}, "wu_state", [yan]),
    ("wu_death", 920, 5, "己丑", wu2, "政治", "吴国王杨隆演去世",
     "杨隆演去世，此前杨溥已监国。弟杨溥继位后，另在后来的称帝礼中追尊杨隆演。",
     "去世在五月，杨溥即国王位在六月。", wu,
     {yan: "在武义二年五月去世", pu: "此前已监国", xu: "主持更立"}, "wu_state", [yan]),
    ("wu_accession", 920, 6, "戊申", wu2, "政治", "杨溥即吴国王位",
     "杨溥在武义二年六月即吴王位。此时仍用武义年号，明年才改顺义，927年又举行即皇帝位礼。",
     "吴国王的继位、改元与后来称帝，各自有纪年。", wu,
     {pu: "即吴国王位", yan: "此前为在位吴国王", meng: "其兄，被徙舒州", xu: "仍任吴国大丞相"}, "wu_state", [pu]),
    ("ancestral", 920, "leap6", "庚申", shu2, "文化", "王衍在万里桥作前蜀高祖原庙",
     "王衍在闰六月另建原庙祭父，带后妃及百官往祭。华阳尉张士乔上疏论礼，遭流放，赴水而死。",
     "永陵是王建陵墓，万里桥原庙是后来另设的祭祀空间。", shu,
     {wy: "建原庙并祭祀", "fd_fs_wangjian": "所祭的前蜀高祖"}, "shu_tour @v319_obj_yongling_jade", [wy]),
    ("liao_offices", 920, "leap6", "丁卯", liao5, "政治", "耶律苏任惕隐，康默记任夷离毕",
     "《辽史》在闰六月记阿保机任皇弟苏为惕隐，左尚书康默记为夷离毕。",
     "两项职官任命另有日期，和九月颁行大字可以沿同一卷本纪分别查阅。", liao,
     {ba: "任命耶律苏与康默记"}, "script", [ba]),
    ("relief_tongzhou", 920, 7, "", jin6, "军事", "李存审等奉晋王命赴援同州",
     "刘鄩等领梁军围同州，朱友谦求援，晋王命李存审、李嗣昭、李建及、李存质等赴援。",
     "七月为通鉴发令月份。《旧五代史》李建及传将赴河中系在八月。", north,
     {liu: "领梁军攻同州", zhu: "请求晋军援助", cx: "派援军", lcs: "领晋援军", sz: "赴援", li: "参加援军"}, "tongzhou", [xiao]),
    ("shu_tour", 920, 8, "戊辰", shu2, "政治", "王衍发成都北巡",
     "王衍七月先下巡行诏，八月出成都，九月至安远城。雒令段融曾上言不宜远离都邑，未被采纳。",
     "这一年还有三路出兵攻岐，巡幸车驾的行程和部队推进路线不能合并。", shu,
     {wy: "离成都北巡"}, "shu_tour", [wy]),
    ("price", 920, 9, "", jin6, "经济", "多军会集河中，粮秣涨价",
     "晋援军至河中渡河，屯朝邑。军众集中，草料和粮价上涨，朱友谦子弟提出暂时归梁以解围，朱不从。",
     "史文留下军需对地方供给的影响，但没有逐日粮价或面向民户的完整征粮清单。", north,
     {zhu: "决定继续与晋军协作", lcs: "率援兵驻朝邑", liu: "领梁兵在同州一带"}, "tongzhou", []),
    ("withdrawal", 920, 9, "", jin6, "军事", "同州解围，梁军夜退后再败于渭水",
     "李存审等击退围同州的梁军，刘鄩余部退守罗文寨，随后夜里撤退，在渭水再遭追击。",
     "编年连记相持累旬及其后十余日。九月是上文时序的起点，退军确日未载。", north,
     {lcs: "领晋军解围", liu: "率梁军退走", zhu: "守河中、同州一带"}, "tongzhou", [xiao]),
    ("script_issue", 920, 9, "壬寅", liao5, "文化", "契丹大字完成并颁行",
     "神册五年九月己丑朔。《辽史》继在壬寅记大字制成、诏令颁行。",
     "壬寅是九月十四日。正月的始制条与这里的颁行条分别记了两个时点。", liao,
     {ba: "颁行契丹大字"}, "script", [ba]),
    ("tiande", 920, 10, "丙子", liao5, "军事", "天德先降后叛，契丹军取城迁民",
     "契丹军攻天德，节度使宋瑶先降。班师后宋瑶反叛，丙子城被攻下，宋瑶被擒，居民被徙往阴山以南。",
     "受降、复叛、取城和迁移人户各有先后。迁民的确切人数在所据太祖纪中未见。", liao,
     {ba: "出军攻天德"}, "script @v318_obj_shence", [ba]),
    ("shu_supply", 920, 12, "癸亥", shu2, "经济", "王衍自利州泛江，沿途州县供办",
     "北巡车驾自利州乘船顺流。之所以往阆州，编年记当地团练使林思谔相请；船舶仪仗经过多处，州县承担供办。",
     "乾德二年十二月在公元921年。供办的种类和数量没有完整账目传下。", shu,
     {wy: "北巡回程走水路"}, "shu_tour", [wy]),
]

def date_fields(year, month, ganzi, era):
    first = "庚申" if month == "leap6" else starts[year][month - 1]
    day = (cycle.index(ganzi) - cycle.index(first)) % 60 + 1 if ganzi else None
    assert day is None or day <= 30, (year, month, ganzi)
    month_name = "闰六" if month == "leap6" else months[month - 1]
    rollover = month == 12 and (year == 920 or (day is not None and day >= 8))
    civil = year + int(rollover)
    day_text = f"{day}日" if day else ""
    fields = dict(year=f"{era}{month_name}月{day_text}（{civil}）", sortYear=civil)
    if rollover:
        fields["lunarYear"] = year
    return fields


for code, year, month, stem, era, category, title, body, impact, refs, roles, guides, owners in events:
    row = put("events", key(code), kind="历史事件", title=title, body=body, impact=impact, category=category,
              people=list(roles), peopleRoles=roles, sources=keys(refs + " @v307_calendar"),
              objects=[key(item if item.startswith("@") else "obj_" + item) for item in guides.split()],
              **date_fields(year, month, stem, era))
    for owner in owners:
        extend(tables["reignContexts"][owner], "events", [row["id"]])
        extend(tables["reignContexts"][owner], "sources", keys(refs))

# These annal entries are known to precede a dated event within the month.
tables["events"][key("food_post")]["lunarDayBefore"] = 5
tables["events"][key("wu_regent")]["lunarDayBefore"] = 28

start = tables["events"]["v55_c01"]
start.update(title="契丹大字开始创制", body="《辽史》神册五年正月乙丑记始制契丹大字。九月壬寅才记字成、诏颁行。",
             impact="始制和颁行都在920年，可沿太祖纪及相关专题分别查阅。",
             peopleRoles={ba: "在位时开始创制契丹大字"}, **date_fields(920, 1, "乙丑", liao5))
extend(start, "sources", keys(liao + " @v307_calendar"))
extend(start, "objects", keys("obj_script"))

bios = {
    he: ("贺瑰从郓州旧将到后梁黄河主帅", [
        ("后来对阵晋军以前，曾跟随哪一镇", "贺瑰字光远，濮阳人。晚唐入军后从朱瑄，先为裨将，后主郓州马步兵。他曾同太原援将何怀宝出军，支援兖州的朱瑾，并截断朱全忠一方的粮道。旧史把琐细的地方职任和截粮事件连在一起，说明郓、兖虽同朱氏，仍各有军府和援军，也能同河东协作。这发生在他成为梁将以前。", "@v310_yun yangcun", [xiao, "t_zhujin"]),
        ("从俘将到宣义节度使", "贺瑰在钜野一带被朱全忠擒获，随后被释放，进入汴州军。他参加对青州、荆襄的用兵，也由地方刺史升至行营军职。末帝时又往西参与平庆州，之后领滑州宣义军并任北面行营招讨使。节度使的本镇和奉诏出征的位置不同，后来的口粮和守城劳役由多处共同承担。", "hegui_death @v319_water_barricade", [xiao, "fd_zhuwen"]),
        ("谢彦章为什么在同一行营被杀", "濮州附近两军相持，贺瑰与领骑兵的谢彦章分歧渐深。梁将列传记朱珪从中构陷，贺瑰设伏杀谢彦章等人，再上报他们谋叛。列传和编年都记杀人及上报，具体是否通晋仍只见贺方指控。诛杀同僚所造成的将领更替，可以同胡柳陂前两军如何集结一起看。", "@v319_xie_dead @v319_huliu", [cx, "fd_xieyanzhang"]),
        ("胡柳陂胜败何以要分上午与傍晚", "梁军开始取得优势，周德威战死。贺瑰随后未能守住所争土山，晋军移阵再战，使梁军当日转败。梁将本传记了两个阶段，不能把前一段战报用作全日结局。其后的德胜夹河设城，也表明黄河攻守在会战后继续。援军和军粮仍要靠渡口送达。", "@v319_huliu desheng", [cx, "t_zhoudewei", lcs]),
        ("围一座南城，为什么要横断黄河", "南城隔河接北城，贺瑰令战船在河面拦截过水的援兵，守城者的箭、石将尽。晋方打通水道之后，贺瑰撤到行台。梁方本传记艨艟断开便失去河阻，晋将列传则更详记马破龙送信、李建及引援船进城。各自记载都有取舍，同读可知围城、报信和援兵先后。", "south_fort", [cx, li]),
        ("死后河防由谁接手", "919年八月贺瑰去世。开封尹王瓒继北面行营职，在上游杨村筑两岸营垒，另外调来竹木造桥。主帅换了，黄河两军仍要维持城垒、渡道和粮运。由本镇滑州继续输送军需，也说明有人从地区职事接手军粮工作。贺瑰列传应读到行台退军和身后任命，不能把王瓒的工程挂在他名下。", "hegui_death yangcun", [xiao, cx]),
    ]),
    li: ("李建及怎样从晋阳义儿军走到德胜和同州", [
        ("一名许州军士为何得姓李", "旧史载李建及本姓王，许州人。早年是李罕之的属兵，李罕之到晋阳时，将一批部下交李克用，建及在其中。后来因战功担任亲军牙职，掌义儿军，获赐姓名。军队收人、改名和纳入亲军属于一系列制度与人身安排，赐姓不等于亲生血缘，也不等于可以按宗室身份进入世系。", "@v316_baix desheng", ["t_likeyong", cx]),
        ("从柏乡桥到魏博牙军", "柏乡接战时晋军须保住桥道，李建及从本部选兵截住追军。后来在魏州、莘县和故元城交战，他领银枪兵驰援或冲阵，任魏博的教练使与内外牙都将等职位。亲军番号在多地战役出现，每次随军任务并不相同。写他可以从现存职名追查，不能只把他定格在某一次勇战。", "@v316_baix @v318_yuancheng", [cx, lcs]),
        ("守城矢石短缺，消息如何到达河对岸", "919年梁舰阻德胜渡，晋王在北岸等待能打通水路的人。马破龙擅泅渡，得以先问南城守将氏延赏的困难。李建及等从北岸领兵赴援。晋方旧史把报信和战船交接写得很细，梁将贺瑰传简记河障断后晋军渡河。渡口战事关乎水手、守城兵和上岸援军多方，不能只由主帅的名声解释。", "south_fort", [he, cx]),
        ("分赏给士卒，为何引起监军疑心", "史书说李建及把所得赏赐分给亲军，因而能得部下尽力。监军韦令图把这种做法报告成以私财收买兵士，晋王起了猜疑，令其出守代州。事情体现牙军将领要建立军中信任，主帅又怕军队过度依赖一人。记载有两种对同一行为的解释，没有确凿谋逆案。", "post_daizhou", [cx, lcs]),
        ("转任代州以后为何仍来援同州", "920年河中朱氏求援，晋王派李存审等急进同州，李建及仍在其中。《通鉴》把发兵放在七月，旧史本传把赴河中放在八月，采用的是不同动词和视角。六月后各军分段抵达，随后驻朝邑与梁军相持。没有必要将发令和抵达军中合定为同一天。", "relief_tongzhou price withdrawal", [zhu, lcs, liu]),
        ("后唐还有李建崇，为什么这人不能混看", "李建及没有等到李存勖建后唐。旧史记他赴援同州同年卒于太原，终年五十七。后人可从姓氏变换、代州任命以及最后一次从军核对本传对象。这条年表把主要经历放在晋王时期，虽使用后唐诸将传的材料，也不把这些战事归到923年以后的后唐在位时间里。", "post_daizhou relief_tongzhou", [cx, lcs]),
    ]),
    pen: ("彭彦章为什么出现在袁州和狼山江两段记载里", [
        ("早年袁州的彭彦章", "《新五代史》记江西钟传旧部所在诸州分裂时，袁州彭彦章随抚州危全讽起兵。吴将周本在象牙潭破军，擒危全讽与彭彦章。这个袁州刺史同后来吴国派将拒敌的彭彦章同名。前后之间缺少连续的任命记录，对照其时旧江西军镇逐渐转入淮南控制的背景，踪迹主要见于两次用兵。若要确认两段任职的细节，还需寻找州镇任官记载，现存这段文字也没有写他何时由江西到了淮西。", "@v316_xiangya wolf", [yan, yq]),
        ("狼山江迎敌将领原本在哪里任职", "919年钱镠派子钱传瓘从东洲进攻吴。编年称吴遣舒州刺史彭彦章、裨将陈汾迎之。舒州在长江中游以北内陆，接战在更下游的狼山江。给出舒州的官名，使这一次迎敌能从地方军调援理解，不把他认作历任狼山江的地方守吏。", "east_ships wolf", [qx, ql]),
        ("吴军受挫，史书如何写彭彦章的死", "《通鉴》说彭彦章负伤仍力战，陈汾不发援兵，彭在败后自杀。《吴越备史》从吴越胜军一方记为斩彭彦章，并称其军职百胜军使。两书都说他死于此役；同一人的官名和死法应保留原文差别。不能借吴越一方的报捷推知吴方每条军令如何发出。", "wolf", [qx, yan]),
        ("战事记录为何忽然写到他的家属", "吴在战后处死陈汾，籍没家产。编年说其中一半给彭彦章家，另供养妻子。书中没有家属姓名或实领总额。这是特定一役失援的后果，也让军中处分同家庭生计相连。阵亡将领和普通俘虏的遭遇都体现在战后条目中，但所受处置各自不同。", "wolf peace", [yan, xu]),
        ("吴越赢了江战，为何又有无锡的败军", "六月吴在沙山赢了一仗。七月钱传瓘再攻常州，在无锡败给徐温。吴方称当地久旱、草枯、水路不畅。狼山江主要在江面接战，无锡则受到陆路推进和水军迂回等条件影响。彭彦章在四月已经死亡，之后各役的调兵和指挥不能算到他名下。", "wolf wuxi", [qx, xu]),
        ("如何借八月通使读回到四月", "无锡之后，吴遣还所俘，钱镠也派使议和。吴越方面记吴使以通好为由来到钱氏军府，记功时则仍强调早先的狼山江。彭的故事可据两国史料并读，先确定接战的月份、地点和任务，再看不同作者对死伤和议和的理解。记载之间的差异能帮助辨别每份文献的叙述位置。", "wuxi peace", [qx, ql, xu]),
    ]),
    meng: ("庐江郡公杨濛为何未从杨隆演手中继位", [
        ("杨氏兄弟的身份如何查明", "杨濛与杨隆演、杨溥都是杨行密之子。《新五代史》指出杨溥为第四子，杨濛在兄弟顺序上居其前。只看共同的父亲，仍无法知道成年后各人所在军州和政治位置。因此在亲属关系之外，须把封庐江郡公、出楚州、移舒州的任命按时间接上。", "yang_titles wu_regent", [wu_ancestor, yan, pu]),
        ("919年封郡公有什么用", "四月杨隆演即吴国王位、改武义，七月为弟弟和儿子分别封爵。杨濛得庐江郡公、杨溥得丹杨郡公。此时徐温为大丞相、都督中外诸军事，其养子徐知诰参与政务。封爵把杨氏近亲列入朝廷礼秩，是否实际能号令州兵还应看团练使、都督等不同任命。", "wu_title yang_titles", [yan, pu, xu]),
        ("为何从吴国朝廷调到楚州", "编年引杨濛感叹政权为他人所有，徐温听后不悦，十月杨濛出为楚州团练使。楚州在淮河一带，是吴的辖州，与马殷的楚政权名称相近而归属不同。原话由史家保存，无法独立还原当时在场各方的措辞，却提供观察其转任背景的线索。之后杨濛受调舒州时，徐氏已在议立嗣王。", "meng_chu", [xu, yan, pu]),
        ("病中的杨隆演为何先安排监国", "920年杨隆演病重，徐温自金陵到广陵议立嗣王。杨溥获命监国，杨濛由楚州转舒州。《新五代史》明确说本当立杨濛而徐氏不欲长君，故越次立杨溥。监国先于杨隆演病逝，六月杨溥才即国王位；未被选中的杨濛此时仍领有地方职名。", "wu_regent wu_death wu_accession", [yan, pu, xu]),
        ("同一家为什么有国王与皇帝两个称谓", "杨隆演生前称吴国王，用天子礼的一部分，身后被追尊为宣皇帝。杨溥先即吴王位，后在927年称帝。杨濛身为宗室郡公，既没有在920年监国，也未以国王即位。将宗室、国王和事后追尊分读，有助于理解何以世系图中三人并列，而在位人物列表各自不同。两兄弟后来所用年号各有起点，不能从各人的生年算起。", "yang_titles wu_death wu_accession", [yan, pu, bian]),
        ("为什么要保留两个外任州名", "楚州外任在919年十月，舒州则在杨溥监国时。二者不是关于同一次遣离的两种地名写法。后来的吴世家还记他由临川王降为历阳公，徐知诰派亲信王宏以兵看守。这属于杨溥称帝后的另一阶段。将早年的出任和晚年的监守分开，才能看清杨濛长期拥有宗室身份，却几次被调离能参与继承与政务的位置。随着广陵和金陵的关系变化，谁能统辖自己的属兵也成为关键。", "meng_chu wu_regent", [xu, pu, bian]),
    ]),
}

for pid, (title, sections) in bios.items():
    _, _, summary, refs = profiles[pid]
    put("articles", pid, title=title, dek=summary, sources=keys(refs), sections=[
        dict(id=f"{pid}_v320_{i}", title=heading, text=body, kind="史实与解读",
             sources=keys(refs), events=keys(related), people=people)
        for i, (heading, body, related, people) in enumerate(sections, 1)
    ])

extensions = [
    (qx, "钱传瓘在狼山江和无锡先后出战", "919年梁诏钱镠攻吴，其子钱传瓘领军。四月狼山江获胜，七月攻常州时在无锡失利，双方八月通使。钱传瓘后来袭位改名钱元瓘。杭州孔庙碑林收录从他墓室顶部出土的石刻星图，可另读刻石和墓葬材料。", wuyue + " star", "wolf wuxi peace", [ql, pen, xu]),
    (yan, "从改元武义到命杨溥监国", "杨隆演于919年四月朔改元武义、即吴国王位，置百官。徐温领大丞相，徐知诰参政。920年病中命杨溥监国，杨濛外任舒州。同年五月杨隆演去世，杨溥六月入继。生前国王的名号和后来追尊的宣皇帝须分别理解。", wu, "wu_title yang_titles wu_regent wu_death", [xu, pu, meng]),
    (pu, "入继在武义二年，称帝又隔七年", "杨溥先封丹杨郡公。兄杨隆演病中，徐温与吴廷命其监国，兄杨濛改任舒州团练使。杨隆演五月去世，杨溥六月即吴王位，至次年才改顺义。乾贞元年即927年举行的即皇帝位礼，是另一阶段。", wu, "yang_titles wu_regent wu_accession", [yan, meng, xu]),
    (xu, "无锡打赢之后怎样处理军队和俘虏", "狼山江败后，徐温亲赴无锡领兵抗吴越。获胜后徐知诰愿趁势袭苏州，徐温最终选择收兵，随后以吴王书遣返无锡所获俘虏。钱镠也遣使议和。后人评价他由此使两地歇兵，见于编年和吴越别史，须和各书的出使细节同读。", wuyue, "wuxi peace", [bian, qx, ql]),
    (ly, "岭南建国后怎样安排学校、贡举和铨选",
     "刘岩建国时先从幕府与前来岭南的官员中选人。乾亨四年接受杨洞潜建议，命立学校、开贡举、设铨选。学校培养士人、贡举选拔、铨选安排官职，各有功能。此处所据编年只说采纳，并未记各地设校规模或招考人数。", chron + " @v319_guang", "school @v319_lingnan_staff", [ma, "t_liuyin_qinghai"]),
    (wy, "往安远城巡行时，州县怎样供办", "920年王衍在万里桥作王建原庙，张士乔因上疏获罪。八月王衍离成都北巡，逗留安远城，同时有多路军队伐岐。回程从利州乘龙舟画舸往阆州，州县多有供办。纪年十二月在公元921年，编年写了居民承担的后果，没有各地供奉的全数。", shu, "ancestral shu_tour shu_supply", ["fd_fs_wangjian"]),
]
for pid, title, body, refs, related, people in extensions:
    row = tables["articles"][pid]
    sid = f"{pid}_v320_extension"
    row["sections"] = [section for section in row["sections"] if section["id"] != sid]
    row["sections"].append(dict(id=sid, title=title, text=body, kind="史实与解读",
                                sources=keys(refs), events=keys(related), people=people))
    extend(row, "sources", keys(refs))
    extend(tables["people"][pid], "sources", keys(refs))

tables["people"][qx]["summary"] = "初名钱传瓘，919年领吴越兵战狼山江与无锡。袭位后改名元瓘，继续经营两浙水利。"

period = "919—920年"
data["associations"] = [row for row in data["associations"] if row["period"] != period]
for owner, pid, role, inverse in [
    (xiao, he, "主持北面行营攻德胜的节度使", "任贺瑰为北面招讨使的梁帝"),
    (yan, pen, "奉吴命赴狼山江拒敌的舒州刺史", "时在位的吴国王"),
    (ql, pen, "吴越在狼山江所遇的吴将", "命钱传瓘进兵的吴越王"),
    (yan, meng, "受封庐江郡公的弟弟", "其兄、武义国王"),
    (pu, meng, "入继时已被迁任舒州的兄长", "取代其继承顺位的弟弟"),
]:
    _, _, note, refs = profiles[pid]
    data["associations"].append(dict(**{"from": owner, "to": pid}, role=role, inverse=inverse,
                                     period=period, note=note, sources=keys(refs)))
    extend(tables["reignContexts"][owner], "people", [pid])
    extend(tables["reignContexts"][owner], "sources", keys(refs))

if not any(row["from"] == meng and row["to"] == wu_ancestor and row["kind"] == "father" for row in data["familyLinks"]):
    data["familyLinks"].append(dict(**{"from": meng, "to": wu_ancestor}, kind="father", sources=keys(wu),
                                   note="与杨隆演、杨溥均为杨行密子，杨濛兄弟排行居杨溥之前。"))

for eid, reads in [
    ("v319_huliu", "obj_rivers"),
    ("v319_route_sea", "obj_river_war"),
    ("v319_new_tax", "obj_wu_state"),
    ("v319_wang_accession", "obj_shu_tour"),
    ("v54_reign_fd_wy_yuanguan_a", "obj_star"),
]:
    extend(tables["events"][eid], "objects", keys(reads))

five = next(row for row in data["dynastyProfiles"] if row["id"] == "five_dynasties")
for sid, title, body, refs, related in [
    ("fd-desheng-tongzhou-920", "黄河两岸的城、桥与同州解围",
     "胡柳陂战后，李存审在德胜夹河设城。贺瑰用舰阻河，阻断北城援兵。马破龙先送回缺乏矢石的消息，晋军随后打通渡路。王瓒后来调洛阳竹木，在上游杨村架桥；晋方李存进则用苇索维系大船，德胜北城还征发人力再次修筑。桥、垒和渡口能维持两岸驻军，潘张屯粮因此也成了两军争夺的目标。\n\n920年，朱友谦夺同州，为儿子请求节度任命。梁后来允朱友谦兼镇，晋另以墨制任朱令德。各军陆续集于河中，粮秣价格随之上涨。李存审等救援，其间先在朝邑驻扎，再攻梁营；梁军撤离时又在渭水被追。\n\n北方还有另一套朝廷纪年。神册五年正月，《辽史》记开始创制契丹大字；九月第十四日又记字成颁行。同期辽阳有人口迁徙，吴越使赴契丹所献有犀角、珊瑚。文字、边地和使节的日程可以交叉阅读。",
     f"{north} {liao}", "rivers tongzhou script"),
    ("fd-wu-shu-920", "吴的建国与江上休兵，前蜀的巡行与供办",
     "919年杨隆演接受吴国王号，改武义，设宗庙、社稷和诸官。与此同时钱传瓘奉吴越王命攻吴，先胜狼山江，后败无锡。徐温遣还无锡所俘，钱镠遣使议和。钱传瓘后改名钱元瓘，后世从其墓中发现石刻星图，可以接着读吴越王室随葬和星图传统。\n\n在吴国内部，官制变化没有使庐江的受贿案容易解决。调查者想查到上司，徐知诰未从其议。920年杨隆演病重，杨溥先监国，兄杨濛改任舒州。五月杨隆演去世，六月杨溥成为吴王，又过七年才称帝。\n\n前蜀王衍在万里桥另建原庙祭父，随后出成都北巡。当各路军队与岐军交手时，车驾在安远一带驻留。旧历年底自利州乘龙舟画舸赴阆州。编年将原庙的议礼、山路行军和水路供办分开记，沿途州县也因此有了各自可追问的处境。",
     f"{wuyue} {shu} star", "river_war wu_state shu_tour star"),
]:
    five["sections"] = [row for row in five["sections"] if row["id"] != sid]
    five["sections"].append(dict(id=sid, title=title, text=body, sources=keys(refs),
                                 readings=keys(" ".join("obj_" + item for item in related.split()))))
    extend(five, "sources", keys(refs))

liao_profile = next(row for row in data["dynastyProfiles"] if row["id"] == "song_liao_xia_jin")
chapter = next(row for row in liao_profile["sections"] if row["id"] == "slxj-khitan-founding")
extend(chapter, "readings", keys("obj_script"))
extend(chapter, "sources", keys("liao"))
extend(liao_profile, "sources", keys("liao"))

data["version"] = 294
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
