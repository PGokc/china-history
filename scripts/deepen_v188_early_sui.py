#!/usr/bin/env python3
"""Deepen the institutions, places and people of the early Kaihuang years."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (187, 188)
prefix = "v214_"

yang, gao, su, kai = "sui_wendi", "sui_gaojiong", "sui_suwei", "sui_yuwenkai"
guang, niu, sheng = "sui_yangdi", "sui_niuhong", "sui_changsunsheng"

source_rows = {
    "s1": ("《隋书》卷一·高祖上", "https://zh.wikisource.org/wiki/隋書/卷01", "开皇初年设置行台、命建新都、求书、罢郡、置义仓和突厥使聘的纪年。"),
    "s2": ("《隋书》卷二·高祖下", "https://zh.wikisource.org/wiki/隋書/卷02", "淮南行台与伐陈军令、建康陷落、巡抚和议定礼乐。军数出自官史。"),
    "food": ("《隋书》卷二十四·食货志", "https://zh.wikisource.org/wiki/隋書/卷24", "户口核验、输籍定样、赋役、漕运、义仓与五铢钱。账籍新增口数并非自然人口增量。"),
    "law": ("《隋书》卷二十五·刑法志", "https://zh.wikisource.org/wiki/隋書/卷25", "开皇初议律、583年再修与地方审断。法令和司法实践须分别观察。"),
    "ministers": ("《隋书》卷四十一·高颎、苏威传", "https://zh.wikisource.org/wiki/隋書/卷41", "高颎、苏威的北周旧历、开皇任官与职责。传记赞语及政敌指控有叙事立场。"),
    "kai": ("《隋书》卷六十八·宇文恺传", "https://zh.wikisource.org/wiki/隋書/卷68", "宇文恺参与营新都、开漕渠、议明堂与营建东都的履历，须分辨不同工程。"),
    "t176": ("《资治通鉴》卷一百七十六·陈纪十", "https://zh.wikisource.org/wiki/資治通鑑/卷176", "585—588年隋陈边境、接收江陵、可汗交涉与伐陈的部署。"),
    "t177": ("《资治通鉴》卷一百七十七·隋纪一", "https://zh.wikisource.org/wiki/資治通鑑/卷177", "589年多路渡江、建康陷落和其后接收的编年材料，临阵对白与兵数须审读。"),
    "coin_collection": ("中国国家博物馆·五铢钱", "https://www.chnmuseum.cn/zp/zpml/201812/t20181218_25257.shtml", "馆藏隋五铢的周郭、钱文形制及开皇验钱措施。藏品页提供实物图。"),
}

def refs(keys):
    return [prefix + key for key in keys.split()]

new_source_ids = {prefix + key for key in source_rows}
data["sources"] = [item for item in data["sources"] if item["id"] not in new_source_ids]
data["sources"].extend(dict(id=prefix+k, title=t, url=u, note=n)
                       for k, (t, u, n) in source_rows.items())
# This is the preceding volume, which stops before the 589 crossing.
next(s for s in data["sources"] if s["id"]=="v209_zztj176")["note"] = (
    "陈末至588年的编年材料，含隋接收江陵、出师部署和陈廷江防决策；589年战事见《资治通鉴》下一卷。"
)

rows = [
    ("v50s_daxing", 582, "582—583", "政治", "龙首原营建大兴城",
     "582年隋文帝下诏建新都。高颎总领工程，宇文恺任副监并承担规划，583年文帝迁入。",
     "诏书、新宫和迁都具有不同时间点。官署可以先入驻，城市建设和人口迁入仍会持续。",
     {yang:"决策迁都的皇帝",gao:"营新都总领者",kai:"营新都副监"}, "s1 kai ministers"),
    ("regional", 582, "582年", "政治", "三地分置行台尚书省",
     "隋在并州、洛州、益州分别置河北道、河南道、西南道行台，以晋王广、秦王俊和蜀王秀为尚书令。",
     "新朝用派出机构和宗王处理跨州军政。行台的设置和撤销随地域与任务变化，不能把这一时的配置看成固定制度。",
     {yang:"设置行台的君主",guang:"河北道行台尚书令"}, "s1"),
    ("v50s_kaihuang_law", 583, "583", "政治", "苏威、牛弘等再修开皇律",
     "隋文帝因刑部奏报断狱仍多，命苏威、牛弘等再次修律，定为十二卷、五百条。",
     "条目删并改变了定罪依据。法典可以较为简明，具体案件仍受官吏取证、解释和文书程序影响。",
     {yang:"下令再修",su:"参与修律",niu:"参与修律"}, "law ministers"),
    ("county", 583, "583年", "政治", "隋初罢郡，州县直接相接",
     "开皇三年十一月，文帝诏罢郡。此时陈仍在江南，诏令所指是当时隋廷治理的范围。",
     "旧有州、郡、县三层省为州、县两层，减少了一层中间机构。大业年间行政名称再改，不能套用到隋代全期。",
     {yang:"颁诏的皇帝"}, "s1"),
    ("books", 583, "583年", "文化", "进入新都后购求遗书",
     "《隋书》把向各地购求遗书的诏令记在文帝迁入大兴次日。都城重建也包括整理此前散佚的典籍。",
     "诏令可确定搜求行动的时间，却不能据此知道每一种书何时进京或收集了多少完整卷帙。",
     {yang:"求书诏的颁布者"}, "s1"),
    ("relays", 583, "583年", "经济", "黄河沿线设置分段转运仓",
     "隋廷在卫州、洛州、陕州、华州设黎阳、河阳、常平、广通等仓，又在沿水州招募运粮人员。",
     "关东和汾晋粮食分段运往关中。运粮免征戍的条款可见招募用到役制，不能只从仓名推断粮食实数。",
     {yang:"在位皇帝"}, "food"),
    ("canal", 584, "584年", "经济", "宇文恺主持广通渠工程",
     "因渭水深浅与沙淤阻航，隋命宇文恺带水工开渠。广通渠连接大兴城以东与潼关方向，服务转运。",
     "新都要有粮食接续，水工和役夫承担施工。此渠早于大业年间的大运河工程，两者不可混称。",
     {yang:"下诏开渠者",kai:"督办工程者"}, "food kai"),
    ("coin", 583, "583年", "经济", "关津以新铸五铢验钱",
     "隋廷把新钱发给关津作样，查验关外入境的钱。未合样的钱面临销毁回收。",
     "《食货志》记旧钱仍在交易，次年和再下一年又下令禁用。查验落实在关津，各地流通变动还有不同步的阶段。",
     {yang:"在位皇帝"}, "food coin_collection"),
    ("v50s_household_check", 585, "开皇初年（通常系于585年）", "经济", "大索貌阅核查登记人口",
     "州县核查户口、年龄与实人，要求部分旁支分户。登记失实可能处罚基层正长，同时准许相互检举。",
     "账簿中增加的丁口有重新登记、分户等制度因素，不等于当年人口突然增长。核查也给家庭和基层官吏带来压力。",
     {yang:"下令州县核查"}, "food"),
    ("v50s_tax_register", 585, "开皇初年（通常系于585年）", "经济", "高颎制定输籍样式",
     "高颎认为原有征纳文账难以核对，请将定样下发州县。县令组织邻近乡里，依据统一格式定户等。",
     "貌阅主要核丁口，输籍定样主要处理户等与征纳文账。统一格式提供复核依据，不能证明基层弊病全消。",
     {yang:"采纳定样建议",gao:"提出输籍定样"}, "food"),
    ("granary", 585, "585年", "社会", "社内出谷置义仓",
     "长孙平建议由各社在收获后积存谷麦，社司持账检查，以便歉收时救济。文帝随后下诏置义仓。",
     "民间粮食须先入仓、再记账和保管，之后才能用于救济。初建方式与后来归并仓储的办法需要分开理解。",
     {yang:"下诏置仓者"}, "s1 food"),
    ("relief", 585, "585年", "社会", "苏威赴河南水灾州赈给",
     "河南诸州发生水灾，朝廷遣民部尚书苏威赈济。《食货志》亦记有关开仓、减免和就食的做法。",
     "灾后救助需要使者、地方官和仓粮配合。派人赈给的记载与各户实际获粮的细节并非同一种证据。",
     {yang:"发出赈令的皇帝",su:"奉命赈济的使者"}, "s1 food"),
    ("appeal", 585, "585年", "社会", "义仓冒领案推动断案引用律文",
     "《隋书》记有人告发冒领义仓粮，县中负责律学的人员反使告发者受责。朝廷随后撤去部分律学职官，要求经办官署据律文断案。",
     "修律之后还有地方如何读法与审案的问题。此案能说明官史所载的政策转折，不能代表所有审理实践。",
     {yang:"作出司法调整的皇帝"}, "law"),
    ("yong", 587, "587年", "文化", "每州岁贡士三人",
     "编年史记隋廷要求诸州每年贡送人才。这项政令仍以州向中央荐送为主要形式。",
     "规定名额能说明州廷荐士受到制度约束，不能等同于后世已经成熟的分科考试。",
     {yang:"在位皇帝"}, "t176"),
    ("jiangling", 587, "587年", "政治", "隋撤西梁，命高颎安集江陵",
     "西梁主萧琮入朝，隋派兵驻江陵。西梁部分宗室率人奔陈，隋随后废梁国，并派高颎安集遗民。",
     "上游政治格局先于渡江大战改变。迁离江陵涉及军民与家庭，记载人数难以逐户核实。",
     {yang:"决定废西梁的皇帝",gao:"奉命安集江陵的官员"}, "t176 ministers"),
    ("steppe", 587, "587年", "军事", "长孙晟参与册使与阿波处置",
     "沙钵略死后，隋遣长孙晟持节册命莫何可汗。莫何擒阿波后请示处置，长孙晟和高颎都主张宽处。",
     "突厥内部争立自有政治背景。隋能够承认可汗并参与交涉，仍不能把诸部争斗说成全由隋一手安排。",
     {yang:"作出最后裁决",sheng:"持节出使与参加廷议",gao:"参与廷议"}, "t176"),
    ("v50s_conquer_chen", 588, "588—589", "军事", "从淮南行台到多路渡江",
     "588年隋置淮南行台，杨广总节度，高颎任元帅长史。翌年韩擒虎渡采石，贺若弼由广陵渡江取京口，杨素等由上游推进。",
     "建康失守依赖多个渡口和上游战线的推进，朝廷仍须另遣使巡抚。总兵数与各路实际到达人数不得等同。",
     {yang:"部署南征",guang:"总节度","sui_yangsu":"上游行军元帅",gao:"元帅长史","sui_hanqinhu":"采石方向统帅","sui_heruobi":"京口方向统帅"}, "s2 t176 t177"),
    ("after", 589, "589年", "社会", "陈亡后巡抚与暂免赋役",
     "隋廷遣使巡抚原陈州县。食货志记江表获给复，其他州免当年租赋，并在新都犒赏南征归来的军队。",
     "给复是一定期限内的赋役优免安排，不能据诏书认定各州完整执行。次年江南再起反抗，显示接收仍在进行。",
     {yang:"主持战后接收",guang:"南征总节度"}, "s2 food t177"),
    ("music", 589, "589年", "文化", "牛弘等奉命议定礼乐",
     "灭陈当年，隋廷命牛弘、许善心、姚察等议乐，参与者有熟悉南朝典章的官员。",
     "朝廷兼并的不只有州县，还要处理不同典章和学术传统。诏议当年可核，实际乐制的成形另有过程。",
     {yang:"下诏议乐",niu:"参加议乐的太常"}, "s2"),
]

events = {item["id"]: item for item in data["events"]}
ids = {key: key if key.startswith("v50s_") else prefix+key for key, *_ in rows}
for key, year, label, category, title, body, impact, roles, keys in rows:
    eid = ids[key]
    if eid not in events:
        events[eid] = dict(id=eid, kind="历史事件")
        data["events"].append(events[eid])
    events[eid].update(year=label, sortYear=year, title=title, category=category, body=body,
                       impact=impact, people=list(roles), peopleRoles=roles, sources=refs(keys))

readings = {
    yang: [
        ("建隋后，怎样接手北周州县", "581年政权交接后，杨坚仍要借此前的官吏、军府和州县办事。开皇二年在并州、洛州、益州分设行台；次年又撤河南道行台并下诏罢郡。两种安排可同时存在：某些区域由中央派出机构处理军政，县的上级则不再经过郡这一层。", "s1", "regional county", [guang, gao]),
        ("大兴城先要解决粮从哪里来", "582年文帝命建大兴，次年迁入。新都宫署的管理与粮食供应同步展开。沿黄河各仓可分段转运，渭水水浅沙多又会搁船，朝廷到584年命宇文恺开广通渠。区分选址、迁入和输粮，可以理解都城为什么需要城外绵延数百里的工程与储粮点。", "s1 kai food", "v50s_daxing relays canal", [gao, kai]),
        ("删律条之外，还得解决基层断案", "583年杨坚命苏威、牛弘等再次修律。两年后涉及义仓的案子，却因县里执行问题使告发者被反坐。朝廷随后要求经办者写出所据律文。把法典与这个案例并读，可以区分中央更定条目、县中怎样认定事实以及谁从最后的判决中承担后果。", "law", "v50s_kaihuang_law appeal", [su, niu]),
        ("户口增加与按样定户是两件事", "貌阅核验名籍和年龄，并有析户、检举等措施。输籍定样则要求按样核定户等，使征纳记录较易核对；据《隋书》，这一建议来自高颎。账面新增丁口可能来自对原来漏籍者重新登记，不能直接当作人口自然增长，更不能从中推知每户都有田可授。", "food", "v50s_household_check v50s_tax_register", [gao]),
        ("义仓是平时出谷、歉年赈给", "隋初义仓由长孙平建议在社内积谷，社司执账，遇不熟时赈济。同年河南水灾，苏威又奉命赈给。社仓的日常管理和朝廷下令开仓、派使并不是同一条程序。史料看得见设仓办法和部分赈令，实际救济人数与每户所得仍很难还原。", "s1 food", "granary relief", [su]),
        ("建康失守以前先改变了江陵局势", "587年西梁主萧琮入朝，部分西梁宗室率人归陈，隋撤掉西梁政权并派高颎安集江陵。588年设淮南行台后，才有配合上、中、下游的南征部署。江陵和寿春是两个不同的行政军事节点，能够帮助读者理解隋军为什么不只从一个渡口过江。", "t176 s2", "jiangling v50s_conquer_chen", [gao, guang]),
        ("589年之后仍须接收和协商", "建康失守后，隋派使者巡抚州县，并用给复暂缓江表的赋役；同年又命牛弘等讨论礼乐。政权统一、地方官府接收和制度逐步调整有不同节奏。食货志也记次年江南再起反抗，这使人能从居民的负担和地方关系理解统一的后续。", "s2 food t177", "v50s_conquer_chen after music", [guang, niu]),
    ],
    gao: [
        ("从北周记室到营新都总监", "高颎曾为北周宗王幕僚，在杨坚辅政时入相府。建隋后任尚书左仆射，另领营新都大监。宇文恺传将具体规划归于宇文恺，高颎传强调高颎统筹制度。两传可以互证不同职掌：重大工程需要有人汇总政务与经费，也需要能把规划落实的官员。", "s1 ministers kai", "v50s_daxing", [yang, kai]),
        ("定样究竟要解决什么", "《食货志》称同一户在逐年征纳时容易出现临时增减，案卷又缺固定样式。高颎建议颁发统一标准，由县在每年按乡里核定户等。做法涉及档案是否能互核、同等级户怎样承担征纳。史书对改革效果的肯定不等于能断定县吏一定照表办事。", "food", "v50s_tax_register v50s_household_check", [yang]),
        ("从幕府调度到战后安集", "萧琮入朝而西梁宗室南奔后，高颎奉命料理江陵遗民。次年南征，高颎任元帅长史，参与决策和军务协调；晋王广负责总节度，多个将领分别渡江。只问谁第一个入建康，会遗漏战前的地方接管与战时指挥的分工。", "t176 t177 ministers", "jiangling v50s_conquer_chen", [guang, yang]),
    ],
    su: [
        ("北周旧臣参与新朝修律", "苏威是西魏度支尚书苏绰之子，曾在北周名义下任官，入隋又任纳言、民部尚书。开皇三年再修律条由苏威、牛弘等共同参与。官员经历延续到新朝，新法则须面对不同地方的案情和执行经验；这正是不能把一部法典归给一位君主独自完成的原因。", "ministers law", "v50s_kaihuang_law", ["ns_su_chuo", yang, niu]),
        ("赈济需要一座能开仓的州县", "585年河南水灾，文帝派民部尚书苏威前往赈给。《食货志》还把开仓、调运、免当年租赋放在水旱应对中。使者能够督促各地，仍需地方有可用仓粮以及能接触流亡者的官吏。文献详载奉命者，却没有连续登记受赈家庭生活是如何恢复的。", "s1 food", "relief granary", [yang]),
        ("貌阅、定样和苏威的职责分开", "苏威的人事履历与律令、赈济相连。户籍核验和税籍格式是同时代的制度，但《食货志》明确把输籍定样的提议归于高颎。顺着材料区分谁起草、谁采纳、谁赴地方执行，才能理解开皇政务的分工，也能避免把同朝重臣都写成同一项政策的提出人。", "food law ministers", "v50s_tax_register relief", [gao, yang]),
    ],
    kai: [
        ("大兴新都由谁总办、谁规划", "开皇二年，朝廷选龙首原营建新都。隋书本纪列出了命营新都的官员，宇文恺本传又记他以副监承担规划，高颎总领全局。两处材料能区分诏命、工程管理与设计。大兴后来成为唐长安的基础，唐代增建不应直接投射到583年初入新都的一刻。", "s1 kai ministers", "v50s_daxing", [gao, yang]),
        ("漕粮经过城外数个接力点", "大兴城依靠关东和汾晋粮食。渭水沙淤、深浅不定，船运耗时，朝廷命宇文恺带水工修广通渠。史料中的分段仓点和开渠诏说明水道并不独立运行，粮食还需沿程转储。隋初这项工程主要服务关中供给，与后来贯通更大范围的渠系有先后区别。", "food kai", "relays canal", [yang]),
        ("营都与搜书属于不同任务", "文帝进入大兴后下诏求遗书，另由官署负责搜求整理。宇文恺的职责集中在土木规划和水工监督，此前还曾参与营宗庙。把营建、收藏与管理分开，有助于理解新都既是河渠与道路连接的工程，也是官署、典籍与礼仪各得其所的行政空间。", "s1 kai", "v50s_daxing books", [yang]),
    ],
}

people = {person["id"]: person for person in data["people"]}
for article in data["articles"]:
    pid = article["person"]
    if pid not in readings:
        continue
    old_sections = [section for section in article["sections"] if "_v214_" not in section["id"]]
    new_sections = [
        dict(id=f"{pid}_v214_{i}", title=title, text=body, kind="史实与解读",
             sources=refs(keys), events=[ids[k] for k in linked.split()], people=related)
        for i, (title, body, keys, linked, related) in enumerate(readings[pid], 1)
    ]
    if pid == su:
        # Earlier generic passages linked him to the proposals of a different minister.
        article["sections"] = new_sections + [section for section in old_sections
                                               if section["title"] in ("行动与转折", "史料边界")]
    else:
        article["sections"] = old_sections[:1] + new_sections + old_sections[1:]
    article["sources"] = list(dict.fromkeys([s for section in new_sections for s in section["sources"]] + article["sources"]))
    people[pid]["sources"] = list(dict.fromkeys(article["sources"] + people[pid]["sources"]))

for context in data["reignContexts"]:
    pid = context["person"]
    if pid not in (yang, guang):
        continue
    context["events"] = list(dict.fromkeys(context["events"] + [
        ids[key] for key, year, _, _, _, _, _, roles, _ in rows
        if pid in roles and any(p["start"] <= year <= p["end"] for p in context["periods"])
    ]))

profile = next(p for p in data["dynastyProfiles"] if p["id"]=="sui")
section = next(section for section in profile["sections"] if section["id"]=="sui-unification")
section["text"] = (
    "580年杨坚主持北周政务、平定州镇反抗。581年受禅后，隋接手北周已有的州县、军府和官员。582年营新都，次年迁入大兴；中央修律、罢郡，并通过关东转运仓和广通渠维持京师供给。"
    "户口核验使一部分原来漏登的人重新进入文账，高颎另订输籍样式以确定户等。两项做法影响家庭承担的赋役，不能把登记增长直接当成人口增长。\n\n"
    "587年隋撤西梁并接收江陵，后来又在寿春设淮南行台。588—589年多路军队从上中下游推进，建康失守，陈亡。"
    "随后还有州县巡抚、暂免赋役和礼乐调整；江南在次年再起反抗。581年建隋、589年结束南北主要政权对峙以及此后地方归并，是三个可分辨的阶段。"
    "建康失守前，韩擒虎和贺若弼分别从采石与京口方向进入长江南岸，上游也有隋军。分辨各路和渡口，有助于理解隋朝如何让沿江各处守军难以相互支援。"
)
section["sources"] = refs("s1 s2 food t176 t177")
profile["sources"] = list(dict.fromkeys(profile["sources"] + section["sources"]))

coin = dict(id="v214_obj_sui_wuzhu", title="隋五铢钱", subtitle="开皇新钱与关津验样",
            symbol="sparkles", dynasties=["sui"], people=[yang],
            body="中国国家博物馆所藏隋五铢有周郭，钱面“五”字旁有直划形成的内郭。开皇新钱推行时，朝廷把样钱送到关津，由关吏查验外来钱是否合样。把钱面形态与食货志的文字对读，可以看见铸币标准如何被落实到交通节点。",
            note="藏品图见中国国家博物馆页面。钱面形态有助于识别品类，单件实物不能证明各地旧币何时退出流通。",
            sources=refs("coin_collection food"))
data["objects"] = [obj for obj in data["objects"] if obj["id"] != coin["id"]] + [coin]
city = next(obj for obj in data["objects"] if obj["id"]=="v50s_obj_daxing")
city["sources"] = list(dict.fromkeys(city["sources"] + refs("s1 kai food")))
city["people"] = list(dict.fromkeys(city["people"] + [yang, gao, kai]))
city["body"] = (
    "隋开皇二年在龙首原营建大兴城，次年文帝迁入。高颎总领工程，宇文恺任副监并参与规划。"
    "宫城、皇城、里坊和道路有不同用途，也需要黄河沿线的转运仓和广通渠提供粮食。"
    "唐长安在大兴基础上沿用并增建。今天辨认隋唐城址，要结合文献、道路遗迹和各期建筑层位。"
)
city["note"] = "所见格局历经隋唐建设。后来的宫殿和街道遗迹不能全部定为开皇二年初建。"

data["version"] = 188
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
