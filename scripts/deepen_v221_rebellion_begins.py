#!/usr/bin/env python3
"""Connect the first months of the An Lushan rebellion to local records and people."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (220, 221)

tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "events", "people", "objects", "articles", "reignContexts", "dynastyProfiles")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        row = {"person" if table == "articles" else "id": identifier}
        tables[table][identifier] = row
        data[table].append(row)
    tables[table][identifier].update(fields)


def extend(row, key, values):
    row[key] = list(dict.fromkeys(row.get(key, []) + values))


refs = dict(t="v246_t217", x="v43t_jts9", an="v43t_jts200a", g="v245_gao",
            yan="v60_jts128", guo="v43t_jts120")
for key, title, url, note in [
    ("changshan", "《旧唐书》卷一百八十七下·颜杲卿传", "https://zh.wikisource.org/wiki/舊唐書/卷187下",
     "载常山起兵、太原扣留使者、常山失陷及颜泉明战后寻访亲属。并载张巡守雍丘事。"),
    ("li", "《旧唐书》卷一百一十·李光弼传", "https://zh.wikisource.org/wiki/舊唐書/卷110",
     "载李光弼任边职、出井陉与转守太原的经过。"),
    ("draft", "台北故宫博物院｜祭侄文稿", "https://digitalarchive.npm.gov.tw/Collection/Detail/3?dep=P",
     "馆藏编号故书00006000000，可查本幅、引首、拖尾分件尺寸、原件影像与祭文释文。"),
]:
    refs[key] = "v247_" + key
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


xuan, an, yang = "t_xuanzong", "t_anlushan", "t_yangguozhong"
gao, feng, geshu = "t_gaoxianzhi", "t_fengchangqing", "t_geshuhan"
zhen, gaoqing, yuan, ming = "t_yanzhenqing", "t_yangaoqing", "t_yuanlvqian", "t_yanjiming"
guo, li = "t_guoziyi", "t_liguangbi"
draft = "v247_obj_ji_zhi"
for pid, name, role, summary, note, parent, keys in [
    (gaoqing, "颜杲卿", "常山太守", "与袁履谦等夺取井陉通道，联络河北诸郡响应唐廷。756年常山失陷后，与袁履谦被押往洛阳杀害。",
     "与平原太守颜真卿为堂兄弟，分别在两郡组织抵抗。", None, "changshan t draft"),
    (yuan, "袁履谦", "常山长史", "在常山协助颜杲卿议定起兵，参与解除井陉口守军。唐廷有任其为常山太守的记载，城破后与颜杲卿一同遇害。",
     "长史、太守是史书所记的不同阶段，授命和实际接任须分别核对。", None, "changshan t"),
    (li, "李光弼", "由朔方分兵出井陉的唐将", "早年任王忠嗣幕府军职。安史乱起，经郭子仪推荐领兵出井陉，在常山和史思明交战，后转守太原。",
     "井陉是河北平原通往太行山以西的通道；两军争常山时，粮路仍有反复。", None, "li t guo"),
    (ming, "颜季明", "颜杲卿之子", "安史之乱初年在常山事变中罹难。758年，颜真卿写下祭文悼念这位侄辈，草稿即今存《祭侄文稿》。",
     "祭文记他曾携讯往来平原与常山。不同材料详略有别，生年与遇害经过难以细考。", gaoqing, "draft changshan"),
]:
    put("people", pid, name=name, call=role, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="唐玄宗天宝年间", temple="", reign="", sources=sources(keys))

for child, parent, kind, note, keys in [
    (ming, gaoqing, "father", "祭文中的亡侄季明是颜杲卿之子。", "draft"),
]:
    key = (child, parent, kind)
    data["familyLinks"] = [row for row in data["familyLinks"]
                           if (row["from"], row["to"], row["kind"]) != key]
    data["familyLinks"].append(dict(zip(("from", "to", "kind"), key), note=note, sources=sources(keys)))

rows = [
    ("@v43t_anlushan", 755, "天宝十四载十一月（755）", "军事", "安禄山起兵",
     "安禄山在范阳调发所部兵及同罗、奚、契丹、室韦等部众，以奉命入朝讨杨国忠为名南下。留贾循守范阳、吕知诲守平卢、高秀岩守大同。",
     "范阳、平卢、河东三镇的兵权集中在此前逐步形成。史书记载的实际兵力与军中号称的数字不同。",
     {an:"从范阳发兵", xuan:"接报后调兵应对", yang:"被用作出兵名义"}, "t x an", []),
    ("taiyuan", 755, "天宝十四载十一月（755）", "政治", "太原急报，朝廷数日后确认起兵",
     "何千年、高邈预先借献射手为名到太原，劫走北京副留守杨光翽。太原与东受降城随后上报。玄宗一度怀疑报讯是出于与安禄山的嫌隙，确认后才召宰相议事。",
     "北京在这里指唐代太原。急报已经抵达和朝廷判断消息可信，是先后发生的两件事。",
     {xuan:"先疑，后召宰相议事", an:"遣人赴太原截取副留守", yang:"判断叛军将很快溃散"}, "t x", []),
    ("recruit", 755, "天宝十四载十一月（755）", "经济", "两京募兵，内府钱帛用于京师招募",
     "封常清请赴东京洛阳募兵，随后赴任。长安一面动用内府钱帛另募天武军，一面让荣王李琬与高仙芝领军东征。高仙芝实际东行时，所领还包括禁军和在京边兵。",
     "募集人数、随后能出征的人数、实际受训程度，各须分别看待。",
     {xuan:"发内府钱帛募兵", feng:"赴洛阳招募", gao:"领诸军自长安东出"}, "t x g", []),
    ("cross", 756, "天宝十四载十二月（756）", "军事", "安禄山军从灵昌过河，陈留与荥阳相继失守",
     "安禄山军从灵昌渡黄河，逼近陈留。新任河南节度使张介然至陈留不久，尚未完成布防，太守郭纳降城。荥阳太守崔无诐拒守，仍未挡住南下的军队。",
     "由河北过黄河、夺取陈留与荥阳、抵达洛阳，各是行军途中不同节点。",
     {an:"渡河并向洛阳进兵", xuan:"此前已任命河南节度使"}, "t x an", []),
    ("luoyang", 756, "天宝十四载十二月（756）", "军事", "封常清败退，洛阳失陷",
     "封常清在武牢用新募军迎战，失利后在洛阳城内多处继续抵抗，最终率余部西退。东都留守李憕、御史中丞卢奕、采访判官蒋清被俘杀。",
     "洛阳失陷在天宝十四载十二月，已接近唐历岁末；安禄山随后于唐历正月在此称帝。",
     {feng:"率新募军抵抗后西退", an:"占领洛阳", zhen:"后在平原收殓遇害官员"}, "t x g", []),
    ("retreat", 756, "天宝十四载十二月（756）", "军事", "封常清与高仙芝退保潼关",
     "封常清退至陕郡，建议高仙芝移兵潼关。唐军西撤时遭追，队伍混乱，伤亡甚众。部队到关后增修守备，追兵未能入关。",
     "这次主动退入潼关在同年夏季潼关失守之前。两次事件的主将和行动方向各不相同。",
     {feng:"建议先据潼关", gao:"从陕郡率军西撤", an:"遣兵追至关前"}, "t g x", []),
    ("execution", 756, "天宝十四载十二月（756）", "政治", "封常清、高仙芝在潼关军中被处死",
     "监军边令诚入朝奏报战败与弃陕，并指高仙芝克扣军粮。玄宗遣他持诏到军中处死两将。《通鉴》记封常清有遗表，高仙芝承认退军，却否认克扣粮赐。",
     "问责过程影响潼关的指挥交接。监军指控、将领辩白、实际撤退经过都在史书中留下了各自的记录。",
     {xuan:"命监军执行诏令", gao:"被指弃陕与减粮，辩称粮赐之事受诬", feng:"留下遗表"}, "t g x", []),
    ("command", 756, "天宝十四载十二月（756）", "军事", "哥舒翰受命接掌潼关",
     "唐廷召病中的哥舒翰接掌潼关，将新调兵力与高仙芝旧部合在一处。史书记哥舒翰将许多军务交行军司马田良丘处理，王思礼和李承光分别统骑兵、步兵。",
     "部队同驻一关，仍涉及多次编合、分兵及指挥权划分。夏季出关的决定发生在此后。",
     {xuan:"召哥舒翰领军", geshu:"领军并委田良丘分担军政"}, "t g", []),
    ("@v60t_m02", 755, "天宝十四载至十五载（755—756）", "军事", "颜真卿在河北组织抵抗",
     "平原太守颜真卿加固城壕、清点可动员人丁并储粮。安禄山起兵后，他派人取间道向朝廷报信，也与饶阳、清河、常山等地联络。",
     "平原与常山分处河北不同位置。两处的联络、调兵、备粮和临敌形势各可追查。",
     {zhen:"在平原组织守备与联络", gaoqing:"在常山谋求响应", xuan:"收到平原报讯"}, "t yan changshan", [draft]),
    ("pass", 756, "天宝十四载十二月（756）", "军事", "颜杲卿与袁履谦夺取井陉口",
     "颜杲卿与袁履谦趁井陉口守将入郡，除掉守将并遣散所部，继而捕获高邈和何千年。常山发檄称唐军将由太行通道东进，河北多郡响应。",
     "《旧唐书》与《通鉴》对守将姓名、响应范围的数字有差异，均记常山先设法解除守军，随后向各郡传檄。",
     {gaoqing:"主持常山举兵", yuan:"奉命行动并参与调度", zhen:"从平原遣人联络", xuan:"在位时诸郡响应"}, "t changshan", []),
    ("yan_court", 756, "天宝十五载正月（756）", "政治", "安禄山在洛阳称帝，建国号燕",
     "安禄山在洛阳自称大燕皇帝，改元圣武，以达奚珣为侍中，张通儒为中书令，并授高尚、严庄中书侍郎之职。",
     "范阳发兵时以讨杨国忠为名，据洛阳后建立了公开与唐对立的政权。",
     {an:"在洛阳称帝", xuan:"当时仍在位"}, "t x an", []),
    ("fall", 756, "天宝十五载正月（756）", "军事", "常山粮尽矢竭，颜杲卿与袁履谦被擒",
     "史思明、蔡希德率军围常山。颜杲卿向太原告急，援军未至。城破后，颜杲卿、袁履谦等被送到洛阳杀害，颜季明亦在这场事变中罹难。",
     "北宋编年史和唐史列传都记常山求援与城陷。颜真卿两年后写下祭文，留下颜氏亲历这段战事的另一种记录。",
     {gaoqing:"守常山，城陷后遇害", yuan:"协守常山，和颜杲卿同被俘",
      ming:"在常山事变中罹难", zhen:"两年后作祭文", xuan:"在位时常山陷落"}, "t changshan draft", [draft]),
    ("recover", 756, "天宝十五载正月至二月（756）", "军事", "李光弼出井陉，唐军复入常山",
     "郭子仪荐李光弼领兵出井陉。李光弼到常山时，地方团练反正，将安思义交给唐军。史思明从饶阳撤围来攻，双方又在常山周边相持。",
     "正月失城、二月复入及此后粮道被截，显示获得城池和维持供给是两件事。",
     {guo:"推荐李光弼分兵东进", li:"出井陉入常山", xuan:"命其领河东军务"}, "t guo li changshan", []),
    ("supply", 756, "天宝十五载春（756）", "经济", "清河以仓储、兵器和人力向平原求援",
     "清河人李萼赴平原见颜真卿，称清河储有布帛、军粮和武器，可与平原共同守御。颜真卿最终派兵，与清河、博平兵会合，于堂邑击败来军，进取魏郡。",
     "库储数字出自史书所载李萼说辞，能说明商议中怎样衡量物力，数量仍待账簿等材料印证。",
     {zhen:"借兵给清河并派将策应", xuan:"在位时诸郡借重地方仓储"}, "t yan", []),
    ("fodder", 756, "天宝十五载春（756）", "经济", "常山粮道被截，李光弼从石邑取马料",
     "史思明军截断常山粮道，城中马匹缺少草料。李光弼派数百乘车到石邑取草，由披甲人员和弩手护运。蔡希德另率军攻石邑，驻军守住该处。",
     "石邑仍有唐军驻守，才能运回草料。保住城外通道与邻近驻点，和保住郡城一样关系到军需。",
     {li:"组织取草与护运", xuan:"在位时常山粮道被截"}, "t li", []),
    ("villages", 756, "天宝十五载四月（756）", "社会", "河朔居民屯结自保，赵郡居民领回被掠财物",
     "《通鉴》记郭子仪、李光弼军进入河北前后，当地居民结营抵御侵扰，也有人支援唐军。唐军攻下赵郡后有人掠夺，李光弼在城门收缴所得并归还居民。",
     "结营自保、协助军队和被军人夺取财物，是同一战区中各自可见的民间处境。",
     {guo:"与李光弼合兵进攻赵郡", li:"收缴并归还被掠财物", xuan:"在位时河北居民结营"}, "t guo li", []),
    ("memorial", 758, "乾元元年九月三日（758）", "文化", "颜真卿撰《祭侄文稿》追悼颜季明",
     "战事发生两年后，颜真卿为侄辈颜季明起草祭文，追叙常山孤城失守与颜氏亲人罹难。今存手卷上的删改和墨色变化仍清晰可见。",
     "从756年的事件读到758年的纪念，可以分辨战时报告、正史记载与祭文的不同用途。",
     {zhen:"写祭文悼念季明", ming:"受祭者", gaoqing:"祭文追叙其困守常山", "t_suzong":"乾元纪年的在位皇帝"},
     "draft changshan", [draft]),
]


def event_id(key):
    return key[1:] if key.startswith("@") else "v247_" + key


for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", event_id(key), title=title, year=date, sortYear=year, kind="历史事件",
        category=category, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=objects, sources=sources(keys))

put("objects", draft, title="祭侄文稿", subtitle="颜真卿于758年起草，追悼常山事变中罹难的颜季明",
    body="一件手卷的两个年份\n\n756年常山失陷，颜真卿的堂兄颜杲卿及其子颜季明在事变中罹难。758年颜真卿写下祭文，回述亲人因战事分离和常山失援。这两年分别是事发和撰写时间。\n\n从删改读这份稿子\n\n台北故宫博物院所藏纸本手卷的正文部分高28.2厘米、宽77厘米。图中可见涂抹、补字和重新蘸墨后的笔色变化。馆方典藏页提供全卷影像与释文。可以先看文字说了什么，再看哪些地方经历了修改。\n\n和史书对照常山\n\n祭文交代为什么要祭祀季明，列传则着重记常山兵事、向太原求援和城破后的善后。两种材料各有重点。有关季明生命最后几日的细节，传世材料仍有缺环。",
    note="唐乾元元年，纸本手卷。图为正文局部，来自台北故宫博物院《唐颜真卿祭侄文稿》卷（CC BY 4.0）。",
    image="heritage_t_ji_zhi_npm", people=[zhen, ming, gaoqing],
    sources=sources("draft changshan t"), dynasties=["tang"], symbol="doc.text")

chapters = {
    gaoqing: [
        ("从魏州办事到摄常山太守", "《旧唐书》记颜杲卿凭门荫起家，在开元年间做过魏州录事参军，后来进入范阳幕府，天宝末摄常山太守。安禄山曾荐举他，常山也在安禄山任采访使时的辖区内。看懂这种关系，才能明白为什么安禄山南下时先留下他守郡，并另外派人在井陉口驻兵。", "changshan t", "@v43t_anlushan", [an]),
        ("平原和常山为何分头行动", "颜真卿任平原太守，颜杲卿任常山太守，两人是堂兄弟，分别把持城防、动员属吏和联络近郡。平原靠近下游河道，常山可通太行山口。颜真卿派人传递消息，希望合力阻断范阳军的后路。按史料所记的往返路线看，两人并没有把部队集中到同一座城。", "changshan t yan", "@v60t_m02 pass", [zhen]),
        ("常山先从井陉口打开局面", "颜杲卿与长史袁履谦等召来驻守井陉口的将领，杀其将、散其众，随后捕获高邈和何千年。常山发檄声称朝廷援军即将由此东下，一度使饶阳解围、多郡响应。列传和编年史对首名守将的姓、归附郡数各有不同，具体数字宜与记载来源一起阅读。", "changshan t", "pass", [yuan]),
        ("从常山发出的战报在太原遇阻", "颜杲卿派儿子颜泉明等带着俘将以及奏报西行，经过太原。史书说太原方面扣留人使后另行奏报，王承业把功劳归给自己。太原是战报与援军可能经过的一站。战报如何转呈，以及后来围城时太原是否发兵，有各自的记载。", "changshan t", "pass fall", []),
        ("守备耗尽后被押到洛阳", "史思明等围城时，常山举兵未久，能用于守城的兵力与储备有限。颜杲卿向太原求援，援军没有到达。城陷后颜杲卿和袁履谦被押送洛阳，安禄山以此前荐举之事责问颜杲卿。列传记他表明效忠唐廷，随后遇害。城破也使亲属和当地居民遭遇不同程度的离散。", "changshan t draft", "fall", [yuan,an,ming]),
        ("城破之后还有多年善后", "唐军后来重新进入常山。收复两京后，颜泉明受颜真卿所托，走访流散亲友，寻找父亲和袁履谦遗骸。列传记不少相关人员随他回到蒲州，暂由颜真卿供给。758年的《祭侄文稿》专为季明而作，宜和列传的战后善后部分一起读，分别辨认亲属和日期。", "changshan draft t", "recover memorial", [zhen,yuan,ming]),
    ],
    yuan: [
        ("常山军府里的长史", "安禄山派兵南下时，袁履谦任常山长史，陪同太守颜杲卿出迎。史书把两人随后密议抵抗系在这次会见之后。现存传记很少交代袁履谦的早年，能细查的履历主要从常山长史开始。这个官职让他参与郡府内部办事，也直接卷入守备决策。", "changshan t", "pass", [gaoqing,an]),
        ("解除井陉守军的具体分工", "井陉口驻军防备太行山以西的唐军。颜杲卿以郡府名义召其守将来郡，袁履谦与冯虔等参与行动，解除其部众。其后另有人在驿站擒住高邈、何千年。按列传与编年史的记述，可区分袁履谦参与的行动和同日由其他属吏执行的任务。", "changshan t", "pass", [gaoqing]),
        ("朝廷授职之前和之后", "颜杲卿派人送俘和战报入京，经过太原时被留。《旧唐书》记玄宗后来知情，擢颜杲卿并以袁履谦为常山太守。编年史说有关朝命未至，城已陷落。读到长史和太守两个称呼时，可依起兵时的实职、朝廷授命与后来有无机会履任分别理解。", "changshan t", "fall", [gaoqing,xuan]),
        ("与常山守军一起被围", "起兵后形势逆转，史思明、蔡希德围常山。史书记守城者缺乏粮食和箭矢，太原援兵未至。颜杲卿与袁履谦被押到洛阳，先后在这场政治与军事冲突中遇害。他们此前在郡府共事，临城失守时仍在同一处，列传因而把两人的结局合在一段记载。", "changshan t", "fall", [gaoqing]),
        ("家属经历了什么", "《旧唐书》说李光弼再入常山后让此前受拘禁的家属出狱。又记两京收复后，颜泉明在河北寻找颜、袁两家与旧属的亲眷，带一部分人到蒲州，颜真卿为他们供食并资送。城池易手只能标出战役界线，寻找亲人和安顿流散者仍延续到此后。", "changshan t", "recover", [gaoqing,zhen]),
        ("一同收殓如何见于列传", "传记还写颜泉明在洛阳寻获颜杲卿和袁履谦遗骸，分别装殓并扶送长安。袁履谦之妻开棺，看到殓衣和颜杲卿相同。史官用这个场景写颜泉明怎样对待父亲的同僚家属。它与颜真卿祭季明所留下的文字，同属于值得分别追读的战争善后记录。", "changshan draft", "memorial", [gaoqing,zhen]),
    ],
    li: [
        ("从朔方到王忠嗣幕下", "《旧唐书》称李光弼家出营州柳城，父亲李楷洛曾在朔方任职。他本人也从军，天宝年间曾在朔方、河西等边军担任军职。王忠嗣补他为兵马使，领赤水军。安史之乱爆发以前，他已在多处边镇任事，战时才从这里转入河北战场。", "li", "@v245_four", ["t_wangzhongsi"]),
        ("郭子仪推荐后从太行西侧出兵", "起兵消息传到朔方后，唐军先在振武、静边、大同附近行动。玄宗要求分一军由井陉进入河北，郭子仪举荐李光弼。李光弼奉命经太行山口到常山，恰逢当地团练反正。列传和编年史所记调发人数有出入，都能看出朔方兵和地方力量一同进入战局。", "t li guo", "recover", [guo,xuan]),
        ("城已经收回，粮道还未稳固", "史思明从饶阳撤围转攻常山，继而截断常山的粮道。军马缺草料时，李光弼派车到仍有唐军驻守的石邑取草，以部队护送。郭子仪随后从井陉与他会兵。两人进战前的这一段僵持，说明控制常山之后仍得维持山口、城池和邻县之间的运输。", "t li", "recover fodder", [guo]),
        ("攻下赵郡后的军纪", "郭子仪与李光弼会兵后，在常山附近打退史思明并攻入赵郡。《通鉴》说有唐军士卒夺取财物，李光弼在城门收回并发还居民。列传另记他祭奠战争死者，释放此前受拘者。几条记载合看，可以分别看到官军入城、军纪问题和战后安置。", "t li changshan", "villages", [guo]),
        ("从常山战场回到太原", "潼关失守促使朝廷调整河北战线。肃宗在灵武召将，李光弼随后以太原尹、北京留守等身份回到太原。列传记次年史思明等来围，李光弼组织军民整治城防并守住太原。从太行东侧的进军到转任太原，牵动的是两地兵源和各方的防守安排。", "li", "@v43t_mawei_lingwu", ["t_suzong"]),
        ("九节度联军与接任东线统帅", "唐军收复两京后战争仍在继续。诸军围安庆绪于相州，史思明来援，各路向后撤离。列传强调李光弼所部仍能收束队伍。随后朝廷将东线军务交给李光弼，让他接掌朔方节度。这里的统兵关系已经不同于战争初年受郭子仪推荐时的两路配合。", "li guo", "@v43t_anye", [guo]),
    ],
    ming: [
        ("季明的名字从哪里来", "颜季明是常山太守颜杲卿之子。能够直接读到他姓名的材料是颜真卿亲笔祭文，文中称他为亡侄。颜真卿是颜杲卿的堂弟，祭稿中的叔侄称呼由此而来。祭文还记季明身后获赠赞善大夫；这个称号不宜作为他生前任职的依据。", "draft changshan", "memorial", [gaoqing,zhen]),
        ("在常山和平原之间传讯", "祭文把父子与两处郡城一起写进叙述。颜杲卿守常山，颜真卿在平原，季明受命往来传言。常山随后打开通往太行山一侧的土门，诸郡形势一度发生变化。列传还记颜真卿遣人向颜杲卿联络，所记使者不止一人，难据现存材料逐一对定出行和返程日期。", "draft t changshan", "@v60t_m02 pass", [gaoqing,zhen]),
        ("把围城的经过和个人行迹分开", "常山起兵不久，史思明、蔡希德来攻，太原援军没有到达。史书详记了颜杲卿和袁履谦被擒送往洛阳；祭文确认季明也在这场事变中遇害。现有两类记录的详略不同，尚不能用父亲的结局推定季明在最后几日的具体行踪。", "draft t changshan", "fall", [gaoqing,yuan]),
        ("两京收复以后寻找亲人", "两京收复后，颜泉明受托寻找颜氏亲属、旧属及流散家眷。祭文说他带回季明遗骸，颜真卿为此准备安葬。列传另详记颜泉明寻找父亲和袁履谦遗骸、照料流散者的经过。两种材料合起来，可以看到城池收复以后，受难者的家人仍要多年奔走。", "draft changshan", "@v43t_two_capitals memorial", [gaoqing,zhen,yuan]),
        ("草稿的删改留下了什么", "颜真卿在乾元元年九月起草祭文，写下对亲属的称呼、常山告急和季明遗骸归还。馆方释文也标出了被划去的字句。将手卷与释文放在一起看，读者可以辨认颜真卿怎样修改传讯、告急与收殓的表述。季明生年未见于这些资料，所能读到的是亲友留存的战时经历。手卷开头写有乾元元年九月三日，可据此核对祭文的纪年。", "draft", "memorial fall", [zhen,gaoqing]),
    ],
    zhen: [
        ("用城壕和粮仓为平原争取时间", "天宝末年，颜真卿在平原借防雨修城和疏浚城壕，核计可调的人丁、充实仓廪。安禄山起兵后，他遣人经小路报信，并联络其他郡县。从这些行动可以读出，抵抗能否开始，还取决于城防、贮粮与信息能否及时送出。", "t yan", "@v60t_m02", [gaoqing,an]),
        ("清河借兵与联合供给", "清河人李萼游说颜真卿时，把清河的仓储、钱帛和军器列为合作条件。平原于是出兵与清河、博平会合，继而取魏郡。这场地方调度发生在玄宗仍在位、常山方面已失守之后。李萼所列数目来自史书保存的陈说，能看出军粮和库藏怎样进入决策，难据此还原清河各仓实际库存。", "t yan", "supply", [xuan,gaoqing]),
        ("从常山失陷到写下祭文", "堂兄颜杲卿在常山失陷后遭杀害，季明也在事变中罹难。颜泉明承担战后的寻亲与收殓。乾元元年颜真卿作祭文，保留了亲人往来和救援中断的记忆。今天读到的纸本还有多处删改，可以从字句与笔迹同时接近那次书写。", "draft changshan", "fall memorial", [gaoqing,ming]),
    ],
    gao: [
        ("两京募兵之后转守潼关", "安禄山起兵后，玄宗命高仙芝副荣王统军。到陕郡时，封常清从洛阳带余众来，建议先占据潼关以防叛军直趋关中。军队西撤途中发生践踏，到关后重整防御。边令诚随后入朝论罪，玄宗下诏，高仙芝与封常清均死于军中。", "t g x", "recruit retreat execution", [feng,xuan]),
    ],
    feng: [
        ("从洛阳城内的抵抗到潼关遗表", "受命赴洛阳后，封常清迅速召到新兵。武牢失利后，他沿洛阳城内数处退守，最终西走至陕郡。高仙芝采纳了他退守潼关的建议。《通鉴》记他此前多次把敌情写成奏报，朝廷未见，处死时又将遗表交给监军上呈。", "t g", "luoyang retreat execution", [gao,xuan]),
    ],
    an: [
        ("留军守后路后自范阳南下", "安禄山掌握范阳、平卢、河东节度后，南下时仍在范阳、平卢与大同留人驻守。前线渡过黄河进入河南，常山与平原则在河北联系各郡，试图切断往返回路。安禄山据洛阳称帝后，仍须拨兵攻常山、饶阳等地。", "t an changshan", "@v43t_anlushan cross yan_court fall", [gaoqing,zhen]),
    ],
    guo: [
        ("由朔方出兵，与李光弼分合", "安禄山起兵后，郭子仪接任朔方节度使，在振武、静边、云中等处作战。玄宗要求分兵走井陉，郭子仪推荐李光弼。李光弼在常山遇断粮，郭子仪随后率军出井陉会合，再与史思明交战。这是收复两京以前，朔方军在太行两侧的一轮行动。", "t guo", "recover villages", [xuan]),
    ],
    xuan: [
        ("从边镇告急到更换潼关主将", "最初送到的有太原和东受降城的急报。随后朝廷从内府发钱帛募兵，并遣封常清、高仙芝分赴洛阳和陕郡。关前换将时，监军在朝廷追究败退责任的过程中发挥了直接作用。比对报讯、募兵、退守和处死几个节点，可以看清朝廷的判断与守将所遇局势如何变化。", "t x g", "taiyuan recruit retreat execution command", [an,gao,feng,geshu]),
    ],
}
for pid, parts in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=f"{person['name']}：{person['call']}", dek=person["summary"],
            sections=[], sources=[])
    article = tables["articles"][pid]
    article["sections"] = [row for row in article["sections"] if "_v247_" not in row["id"]]
    for number, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(id=f"{pid}_v247_{number}", title=title, text=body,
                                        kind="史实与解读", people=people, sources=sources(keys),
                                        events=[event_id(link) for link in links.split()]))
    extend(article, "sources", [source for row in article["sections"] for source in row["sources"]])
    extend(person, "sources", article["sources"])

relations = [
    (xuan, li, "分兵出井陉的将领", "命其领河东军务的皇帝", "玄宗采纳郭子仪的举荐，令李光弼率军进入河北。", "li t"),
    (xuan, gaoqing, "在常山起兵的太守", "起兵时的唐朝皇帝", "颜杲卿向唐廷报功，获授卫尉卿。", "changshan t"),
    (xuan, yuan, "常山守臣", "下诏授职的唐朝皇帝", "列传记玄宗下诏授袁履谦为常山太守。", "changshan"),
    (zhen, gaoqing, "堂兄、常山太守", "堂弟、平原太守", "两人分守平原、常山并相互传讯。", "changshan t"),
    (gaoqing, yuan, "共守常山的长史", "共守常山的太守", "二人在常山一同起兵，城陷后均遇害。", "changshan t"),
    (zhen, ming, "祭文所悼念的侄辈", "写祭文悼念他的叔辈", "颜真卿于乾元元年作祭文悼念颜季明。", "draft"),
]
period = "安史之乱初期及战后寻亲"
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if ((row["from"], row["to"]) not in pairs or row["period"] != period)]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": sources(keys)})

for emperor in (xuan, "t_suzong"):
    context = tables["reignContexts"][emperor]
    keys = [row[0] for row in rows if (row[1] <= 756 if emperor == xuan else row[0] == "memorial")]
    extend(context, "events", [event_id(key) for key in keys])
    extend(context, "sources", sources("t changshan" if emperor == xuan else "draft"))
extend(tables["reignContexts"][xuan], "people", [gaoqing, yuan, li])

profile = tables["dynastyProfiles"]["tang"]
section = next(row for row in profile["sections"] if row["id"] == "tang-transformation")
addition = ("乱起之初，可以同时读洛阳、潼关与河北。安禄山军渡河攻下洛阳，唐军退到潼关重整。"
            "河北的常山与平原分头举兵，争夺穿越太行的井陉通道；清河地方仓库也卷入调粮和募兵。"
            "常山在756年陷落，颜真卿于758年写下《祭侄文稿》，留下家族如何记住这场战事的手迹。")
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
extend(section, "sources", sources("t changshan draft"))
extend(profile, "sources", section["sources"])

data["version"] = 221
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
