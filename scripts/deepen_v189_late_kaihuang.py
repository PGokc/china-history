#!/usr/bin/env python3
"""Connect the later Kaihuang years to dated events and material evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (188, 189)

yang, su, gao, so = "sui_wendi", "sui_suwei", "sui_gaojiong", "sui_yangsu"
dugu, yong, guang = "sui_dugu", "sui_yangyong", "sui_yangdi"
kai, niu, sheng = "sui_yuwenkai", "sui_niuhong", "sui_changsunsheng"

source_rows = {
    "annals": ("《隋书》卷二·高祖下", "https://zh.wikisource.org/wiki/隋書/卷02", "开皇后期诏令、赈饥、出兵高丽、废立储君及仁寿纪年。"),
    "palace": ("《隋书》卷三十六·后妃", "https://zh.wikisource.org/wiki/隋書/卷36", "内官职掌、独孤皇后生平及宣华夫人所涉宫中叙事。密室对话与本纪纪年证据不同。"),
    "yong": ("《隋书》卷四十五·文四子", "https://zh.wikisource.org/wiki/隋書/卷45", "杨勇治洛、参与政务、上书论徙民、东宫失势及被废后的经历。"),
    "yangsu": ("《隋书》卷四十八·杨素传", "https://zh.wikisource.org/wiki/隋書/卷48", "江南反抗、杨素的官职、营仁寿宫与储位更易。"),
    "t178": ("《资治通鉴》卷一百七十八·隋纪二", "https://zh.wikisource.org/wiki/資治通鑑/卷178", "开皇十二至十九年的土地、礼乐、营建、公廨、突厥交往及高颎离职。"),
    "arch": ("宝鸡市文物局·九成宫遗址保护利用答复", "https://wwj.baoji.gov.cn/col12953/col12954/col12980/202108/t20210810_840161.html", "四号殿址的实际发掘范围、隋代始建和唐代增筑证据。唐代殿名为推测。"),
}
for key, (title, url, note) in source_rows.items():
    data["sources"] = [source for source in data["sources"] if source["id"] != "v215_" + key]
    data["sources"].append(dict(id="v215_" + key, title=title, url=url, note=note))

sources = {key: "v215_" + key for key in source_rows}
sources.update(t177="v214_t177", food="v214_food", ministers="v214_ministers",
               law="v214_law", kai="v214_kai", early="v214_s1", tang="v50s_suishu3")
def refs(keys):
    return [sources[key] for key in keys.split()]

rows = [
    ("inner", 582, "开皇二年（582）", "政治", "以内官分掌文书、服章和膳食",
     "《隋书·后妃传》记开皇二年设置内官，设六尚等职。尚宫负责宫内文书传达，尚服、尚食等分掌服章与膳食，医药也有职官负责。",
     "宫廷日常依靠分职处理。制度能找到后宫女性承担公事的位置，具体职位由谁担任、怎样轮转则多无连续记录。",
     {yang: "在位皇帝", dugu: "在位皇后"}, "palace"),
    ("military_register", 590, "开皇十年（590）", "政治", "军户隶入州县，军府继续统领",
     "五月诏令军人归州县管籍，垦田、簿籍与百姓同；军府继续统领。诏书另撤山东、河南缘边为镇防而设的新军府。",
     "州县清理的是户口与土地，军府仍有军事职权。撤去部分缘边军府有具体范围，全国军府与军役并未随诏令一起取消。",
     {yang: "颁诏的皇帝"}, "t177"),
    ("v50s_south_revolt", 590, "590—591年", "军事", "越州、婺州和苏州相继起兵",
     "灭陈后的第二年冬，越州高智慧、婺州汪文进与苏州沈玄懀等在不同地区起兵。文帝遣杨素等镇压，战事波及长江下游和东南沿海。",
     "各处有不同的首领和地方关系。官史详录军队行动，较少留下普通住户所受损失与迁徙的记录。",
     {yang: "下令发兵", so: "督军镇压"}, "annals yangsu t177"),
    ("five_teachings", 590, "开皇十年（590）", "社会", "江南推行五教与迁户流言",
     "编年史把地方官宣示五教、百姓对新法的疑虑，以及将迁往关中的传言，写在江南反抗之前。传记把五教之议与苏威联系起来。",
     "教化、政令和迁徙疑虑可以解释接收何以受阻。现存记载不足以证明每处起兵的原因相同，也不能把流言当成已颁发的迁户令。",
     {yang: "在位皇帝", su: "与五教推行有关的官员"}, "t177 ministers"),
    ("land", 592, "开皇十二年（592）", "经济", "京辅与三河地少，朝廷遣使均田",
     "朝廷因京辅及三河人多田少，派使者核定授田。记载中有的狭乡每丁只能得到二十亩。",
     "二十亩是部分狭乡的实例。均田条文、可供分配的实田和各户实际获得的田数，必须分别判断。",
     {yang: "遣使核田"}, "t178 food"),
    ("renshou", 593, "593—595年", "经济", "杨素与宇文恺营建仁寿宫",
     "文帝在岐州以北营建仁寿宫，杨素监理，宇文恺参与工程。史书记有大规模役使及死亡，宫成后又记文帝与皇后对离宫的不同评价。",
     "四号殿基发现隋代夯土和唐代沿用增筑的证据。建筑层位可以判断修筑先后，服役和死亡人数仍主要来自官史。",
     {yang: "命建离宫", so: "工程监理者", kai: "检校将作大匠", dugu: "传记记其议论离宫"}, "annals yangsu t178 arch"),
    ("mingtang", 593, "开皇十三年（593）", "文化", "牛弘、宇文恺参与明堂廷议",
     "牛弘等讨论明堂制度，宇文恺提交木样。朝廷对古制的解释不一，工程议而未定。",
     "模型使文献中的尺度和布置可以被讨论。提出木样、批准形制和真正开工是三个阶段。",
     {yang: "主持廷议的皇帝", niu: "参与考议礼制", kai: "提交木样"}, "t178 kai"),
    ("music", 594, "开皇十四年（594）", "文化", "开皇新雅乐付诸施用",
     "灭陈后奉诏讨论礼乐的工作延续数年。至开皇十四年，编年史记录新定雅乐颁行。",
     "从议乐到颁用需要择定律吕、曲目和仪式。颁行记载能标定朝廷采用时间，地方乐人所用曲目仍需另证。",
     {yang: "在位皇帝", niu: "前期参与议乐"}, "annals t178"),
    ("famine", 594, "开皇十四年（594）", "社会", "关中旱饥，文帝率户口赴洛阳就食",
     "开皇十四年，关中因旱缺粮，文帝带领京师部分户口赴洛阳求食。洛阳连接关东产粮区及黄河转运仓。",
     "丰年储粮、灾年运粮，以及把一部分人送到有粮处是不同办法。本纪记行程和诏命，赈济人数及沿途代价难以逐户核定。",
     {yang: "率户口赴洛阳就食"}, "annals food t178"),
    ("office_land", 594, "开皇十四年（594）", "经济", "给公廨田，禁官署出钱营利",
     "编年史记官署曾用公廨钱取息。苏孝慈建议改给公廨田，朝廷下令禁官署经营取利。",
     "改革涉及办公经费从哪里来，也影响受官署放贷约束的人。苏孝慈与曾参与修律的苏威是两位不同的官员。",
     {yang: "采纳建议并颁令"}, "annals t178"),
    ("boats", 598, "开皇十八年（598）", "经济", "江南三丈以上船只括入官",
     "诏令登记并收归江南三丈以上船舶，官史把措施与此前江南局势相连。",
     "江南船只也用于运货和出行。一项以管控为由的收船令可能改变船户生计，各州实际收船数及执行差异尚不能由诏书得出。",
     {yang: "颁诏的皇帝"}, "annals"),
    ("goguryeo", 598, "开皇十八年（598）", "军事", "杨谅等出兵高丽后撤军",
     "隋命汉王杨谅等领兵，水陆并进。出兵期间发生疾疫，隋军当年撤回。这里的高丽指高句丽政权。",
     "本纪所记死者比例无法用连续的兵籍复核，不可折算为精确人数。此役与大业年间杨广多次出兵有先后之别。",
     {yang: "在位并下令出兵的君主"}, "annals t178"),
    ("qimin", 599, "597—599年", "政治", "从安义公主和亲到册立启民可汗",
     "597年隋以安义公主与突利可汗染干和亲。其后突利败走入隋，长孙晟参与接应。599年隋廷册封启民可汗，并在大利城一带安置。",
     "和亲、败走、册封是不同阶段。草原诸部各有争斗，隋廷的封号与城镇支持改变了染干可依靠的资源。",
     {yang: "主持和亲和册命", sheng: "参与往来、接应与安置"}, "annals t178"),
    ("gao_removed", 599, "开皇十九年（599）", "政治", "高颎被免官",
     "高颎在文帝后期受到奏劾，599年被免官。后妃传把其失势与独孤皇后对他的态度相联，官员传还保留君臣政见冲突与有司追究的线索。",
     "免官时间可定。朝议、亲属关系与宫中冲突各有来源，难以从单篇传记确定唯一原因。",
     {yang: "在位皇帝", gao: "被免官者", dugu: "后妃传记其介入"}, "annals palace ministers t178"),
    ("v50s_depose_yong", 600, "开皇二十年（600）", "政治", "杨勇被废，晋王杨广入东宫",
     "十月，文帝废太子杨勇及其诸子为庶人。杨勇传称东宫属官姬威告发，杨素奉命办理；十一月，原为晋王的杨广被立为太子。",
     "本纪可核废、立的次序。姬威的告词与杨素的奏报来自争储现场，须与太子实际政务经历区别阅读。",
     {yang: "下诏废立", dugu: "后妃传记其推动废立", yong: "被废的皇太子", guang: "继立皇太子", so: "参与东宫案查办"}, "annals yong palace yangsu"),
    ("dugu_dies", 602, "仁寿二年（602）", "社会", "独孤皇后去世，宫中职制随后增改",
     "独孤皇后于仁寿二年去世，葬泰陵。《隋书·后妃传》把若干后宫名号与员额的改动置于她去世之后。",
     "葬礼与职制改动可以分读。史书借德行或妒忌评议女性，宫中人员的实际工作可从官职分工另行观察。",
     {yang: "在位皇帝", dugu: "去世并葬泰陵的皇后"}, "annals palace"),
    ("v50s_accession_604", 604, "仁寿四年（604）", "政治", "文帝卒于仁寿宫，杨广即位",
     "文帝病重并卒于仁寿宫，皇太子杨广继位。杨勇传记杨勇在此后被杀，后来追封房陵王。",
     "后妃传和编年史保存关于病榻、宣华夫人与传诏的不同叙述。杨坚确切死因及宫中对话均难凭现存材料判定。",
     {yang: "卒于仁寿宫的皇帝", guang: "即位的皇太子", yong: "交接后被杀的废太子", so: "政权交接中的执政大臣"}, "annals tang yong palace yangsu"),
]

event_ids = {key: key if key.startswith("v50s_") else "v215_" + key for key, *_ in rows}
events = {event["id"]: event for event in data["events"]}
for key, year, label, category, title, body, impact, roles, evidence in rows:
    eid = event_ids[key]
    if eid not in events:
        events[eid] = dict(id=eid, kind="历史事件")
        data["events"].append(events[eid])
    events[eid].update(title=title, year=label, sortYear=year, category=category, body=body,
                       impact=impact, people=list(roles), peopleRoles=roles, sources=refs(evidence))

readings = {
    yang: [
        ("军户入州县，军府继续统领", "590年五月，文帝要求军户纳入州县登记，土地与簿籍照民户办理，军府继续统领。观察同一军户时，问县里怎样登记和分田，得到的是一套答案；问谁指挥这些人出征，得到的是另一套答案。诏令撤的是山东、河南缘边的一类新军府，不能由此说军户改籍等于解散军队。", "t177 food", "military_register land", [gao]),
        ("给复之后，江南仍有多地起兵", "589年陈亡，隋向江南遣使巡抚并暂缓征发。次年冬，越州、婺州和苏州等地分别起兵。《通鉴》提到五教推广、对新法的疑虑和迁户的流言，但这些线索并非每地都有同等证据。随后数年，江南居民要面对的变化既有文书与差役，也有军队和交通控制。598年收缴长船的诏令说明，在地方重建秩序时，船户的日常工具也可能被纳入管制。", "t177 annals yangsu", "five_teachings v50s_south_revolt boats", [so, su]),
        ("狭乡田少，关中饥民赴洛阳", "592年京辅与三河一些地方人多田少，朝廷派使者核田。书中二十亩的记录只适用于若干狭乡。594年关中旱饥，文帝又率部分京师户口到洛阳就食。这两件事发生在推行户籍和转运仓之后，帮助人看清制度的条件：有簿账未必有足够耕地，有粮仓也要有道路和运力把粮送到缺粮者身边。", "annals food t178", "land famine", [gao, kai]),
        ("离宫落成之后，明堂仍未开工", "593年文帝命杨素、宇文恺营仁寿宫，又有牛弘等议明堂。离宫最终落成，明堂木样却因议制分歧没有在这次廷议中落实。雅乐则另经多年考议，于594年施用。把三件事并读，可以看见诏令、设计、开工和使用相隔多远。麟游四号殿基可见隋初营造与唐代增筑，文献中的役夫伤亡仍须依记载本身审读。", "t178 kai yangsu arch", "renshou mingtang music", [so, kai, niu]),
        ("储位改变与仁寿宫的交接", "599年高颎被免，600年杨勇被废，次月立杨广为太子。文帝去世则在四年以后，中间还隔着独孤皇后之死。把年月列开，可以辨认不同人物何时仍在朝、何时已经不能参与。604年文帝于仁寿宫去世，新君继位；后妃传中的密室情节仍应和本纪所能确认的年月地点分读。", "annals yong palace yangsu", "gao_removed v50s_depose_yong dugu_dies v50s_accession_604", [gao, yong, guang, dugu, so]),
    ],
    so: [
        ("从北周将领到灭陈上游主帅", "杨素在北周已有军职，隋初参与平定地方兵变。灭陈时，朝廷编组多路军队，他负责上游方向，乘船沿江推进。杨广掌总节度，韩擒虎、贺若弼等由下游入江南。杨素的传记顺着本部历述战事，高祖本纪则把各路置于同一道朝命之下，两处记载合起来才见得到分工。", "yangsu annals t177", "@v50s_conquer_chen", [yang, guang]),
        ("镇压发生在陈亡之后", "590年冬，新朝在原陈州县遭遇多地起兵。杨素所受任务已经从夺取陈的军事据点转为压制地方反抗。杨素传按其军事行程叙述，涉及京口、晋陵、当时称浙江的钱塘江及沿海。各地组织关系与居民的遭遇，多数未进入列传；记功的地名不能直接换算为全境治理已经恢复。", "yangsu t177", "v50s_south_revolt five_teachings", [yang, su]),
        ("和高颎同掌政，又监理离宫", "592年杨素任尚书右仆射，与高颎共掌政事。次年监营仁寿宫，宇文恺参加营建，高颎随后参与检查。杨素传把工程的奢丽与劳役损耗写入廷议，又记皇后从离宫使用出发所作的评议。麟游考古能帮助确定殿基施工的先后，无法验证两人当时逐字说过什么，也无法独立推算工程死亡数。", "yangsu t178 arch", "renshou", [yang, gao, kai, dugu]),
        ("武将为什么出现在东宫案中", "废黜杨勇之前，东宫属官姬威的告发进入朝廷。杨素已经是执政大臣，参与查问和奏报，判断东宫案件不能只看他过去的军事职务。文帝有权作废立决定，独孤皇后对储位的意见见后妃传，杨素参与办理则有杨勇传与杨素传可对读。各方掌握证据和陈述机会也不对等。", "yong palace yangsu annals", "v50s_depose_yong", [dugu, yong, guang]),
        ("604年以后仍有新的政治任务", "杨广即位当年，汉王杨谅在并州起兵，杨素奉命领军，随后仍居显位。杨素死于606年，至613年其子杨玄感起兵，父子处在不同的政治时段。关于604年病榻安排，杨素参与政权交接的地位可知；后妃传所叙对话不能单独用来证明杨坚死因。", "yangsu annals tang palace", "v50s_accession_604", [guang, "sui_yangxuangan"]),
    ],
    dugu: [
        ("从北周婚姻进入隋朝中宫", "独孤氏是西魏、北周军政人物独孤信之女，嫁给杨坚时，杨家与独孤氏家族都在北朝政治网络中。581年杨坚代周，她成为皇后，长子杨勇立为太子。她后来的政治位置来自家族关系、中宫身份和长期参与家政与政务，多项条件须放在一起看。", "palace early yong", "@v50s_zhou_sui", [yang, yong]),
        ("尚宫文书与尚食膳事", "后妃传记录开皇二年的内官职制，尚宫承担宫内文书传达，尚服与尚食分别处理服章及膳食，医药也有相应分工。这些职位让人看见中宫周围的日常事务，远不只有后妃名次。尚宫所处的是宫内传达与登记环节，与外朝负责草拟和发出政令的官署各司其职。具体由谁担任、怎样升迁，现存材料留下的人名与年月并不完整。", "palace", "inner", [yang]),
        ("离宫与朝廷里的两种声音", "仁寿宫建成后，杨素传说高颎向文帝陈述役使和奢丽，皇后从皇帝偶尔避暑的需要出发议论宫室。发掘材料能确认殿基多期修筑，却无法证明谈话原貌。后来高颎被免，后妃传强调皇后的态度，官员传还记君臣冲突与有司追究。顺着两个事件分读，可以辨别独孤氏可见的意见和后人对其影响的解释。", "yangsu palace ministers arch", "renshou gao_removed", [so, gao, yang]),
        ("两个儿子与两次不同的安排", "杨勇、杨广同出独孤氏。关于皇后为何转向杨广，后妃传强调家庭行为和夫妇关系；杨勇传则记录东宫先受监看，后有属官告发，杨素奉命办案。600年十月废杨勇，十一月立杨广，是可以核对的诏令次序。传记用家庭美德解释权位兴替，其中的劝说和指控仍各有立场。", "palace yong annals", "v50s_depose_yong", [yong, guang, so]),
        ("602年以后，宫中名号继续变化", "独孤皇后卒于602年，葬泰陵。她死后，宫中称号和员额发生增改；这些变化在后妃传中有前后次序。她没有亲历604年文帝在仁寿宫去世。把继承决定与实际交接分开，也能防止把关于宣华夫人和病榻的后起叙述混入独孤氏生平。", "annals palace", "dugu_dies v50s_accession_604", [yang, guang]),
    ],
    yong: [
        ("在北周治理洛州", "杨勇是杨坚与独孤氏的长子。建隋以前，他任北周洛州总管，接触旧朝州镇政务。杨坚辅政时安排宗室和亲信分掌要地，洛州处在其间。把这段经历放在581年之前，可以知道他在做太子之前已有外任，也能区分北周的总管与隋朝东宫的职权。", "yong early", "@v50s_zhou_sui", [yang, dugu]),
        ("太子曾参与政务，也谈百姓迁徙", "杨勇传记文帝令部分军国事务由太子参与，尚书有时也向太子请示。朝廷议将山东流民迁往边地时，他上书指出许多人是因旧齐末年的失政和北周接收后的扰动才逃散，宜让他们回乡，迁往边地反会增加劳扰。本传记所议迁徙随后搁置。可以由此看到他怎样陈说一项政策；关于整个东宫最终能决定哪些事务，还需要更多具体政令，不能从一次上书推断。", "yong", "@v50s_zhou_sui", [yang]),
        ("兄弟同母，所处职位和资源不同", "杨勇作为太子常居中央，杨广则以晋王身份出镇，曾获南征总节度权。手足同为皇后所生，却各自有官属、接触政务的途径和向皇帝陈述的机会。后妃传借日常举止对比二人，也记录皇后的偏向；这种写法不能独自解释多年间二人权势的变化。", "yong palace annals", "@v50s_conquer_chen v50s_depose_yong", [guang, dugu]),
        ("冬至受贺，东宫与朝廷的礼有何不同", "杨勇传记百官冬至前往东宫，太子着礼服设乐受贺。文帝问礼官，随即限制地方官另向东宫进贡、集体朝贺。争执涉及皇帝与储君怎样公开接受官员致礼。随后，文帝又反对按力量将优秀宿卫单独保留给东宫。礼仪与宿卫两个问题能说明东宫的地位如何逐渐改变。高颎主张保留能胜任的东宫宿卫，传记又提到他与太子的儿女婚姻关系，这两层线索不宜相互代替。", "yong", "v50s_depose_yong", [yang, gao]),
        ("告发、办案与两道诏令", "东宫属官姬威的告发涉及太子言行，由杨素等参与办理，杨勇本人受限制。600年十月废杨勇及诸子为庶人，次月立杨广。重看史书时，废立发生的年月可以和君主曾公开责备太子的文字互核；办案所取材料出自争储的一方，尚不足以让今日读者逐条定案。", "annals yong yangsu", "v50s_depose_yong", [yang, so, guang]),
        ("被废四年之后", "杨勇被废后未能恢复储位。604年文帝病逝，杨广即位，杨勇很快被杀，后来追封房陵王。他的死亡属于权力交接的后果。后世通常以废太子称呼他，生平却还包括治理洛州、处理奏报和提出民生意见，这些经历可以用他自己的传记和事件纪年重新排出次序。", "annals yong tang", "v50s_accession_604", [yang, guang]),
    ],
    su: [
        ("五教到了江南，为什么会遭抵触", "《隋书·苏威传》把五教的推广与苏威联系起来。《通鉴》记江南接收过程中，地方官执行教化，新法和迁往关中的传言又引起疑虑。把这些线索与各地起兵时间对读，可以确认中央政令抵达地方，也能看见地方所理解的政令未必与中央本意相同。另有苏孝慈建议改给公廨田，应与苏威的经历分别记载。", "t177 ministers t178", "five_teachings v50s_south_revolt office_land", [yang, so]),
    ],
    gao: [
        ("同掌朝政以后，高颎为何离职", "高颎负责过营都和南征，592年起与任右仆射的杨素同掌政事。仁寿宫落成时他奉命检查，据杨素传曾陈说工程损耗。到599年他被免官。后妃传将此事与皇后联系，官员传还叙述朝议与奏劾。连续几年的分工和冲突比一句失宠更能交代高颎离任前的处境。", "annals yangsu palace ministers", "renshou gao_removed", [yang, so, dugu]),
    ],
    kai: [
        ("一处离宫落成，一座明堂仍在廷议", "开皇十三年，宇文恺以检校将作大匠参与仁寿宫营建，也呈交明堂木样。前者两年后落成，后者仍有形制争论。陕西麟游四号殿基发现隋唐两期夯土和增筑，可据此辨别一处工程怎样被后世沿用。明堂木样见于文字史料，无法用仁寿宫殿基来推求当年的明堂设计。", "kai t178 arch", "renshou mingtang", [so, niu, yang]),
    ],
}

def unique(items):
    return list(dict.fromkeys(items))

people = {person["id"]: person for person in data["people"]}
for article in data["articles"]:
    pid = article["person"]
    if pid not in readings:
        continue
    old = [chapter for chapter in article["sections"] if "_v215_" not in chapter["id"]]
    chapters = [
        dict(id=f"{pid}_v215_{index}", title=title, text=body, kind="史实与解读",
             sources=refs(evidence),
             events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()],
             people=related)
        for index, (title, body, evidence, linked, related) in enumerate(readings[pid], 1)
    ]
    if pid in (so, dugu, yong):
        article["sections"] = chapters
        article["sources"] = unique(s for chapter in chapters for s in chapter["sources"])
    else:
        insertion = next((i for i, chapter in enumerate(old) if chapter["title"] == "行动与转折"), len(old))
        article["sections"] = old[:insertion] + chapters + old[insertion:]
        article["sources"] = unique([s for chapter in chapters for s in chapter["sources"]] + article["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

for context in data["reignContexts"]:
    pid = context["person"]
    if pid not in (yang, guang):
        continue
    context["events"] = unique(context["events"] + [
        event_ids[key] for key, year, _, _, _, _, _, roles, _ in rows
        if pid in roles and any(period["start"] <= year <= period["end"] for period in context["periods"])
    ])

profile = next(profile for profile in data["dynastyProfiles"] if profile["id"] == "sui")
section = next(section for section in profile["sections"] if section["id"] == "sui-governance")
overview_addition = "590年军户归州县登入簿籍，军府仍负责统领。592年一些狭乡田不足额，594年关中旱饥，文帝率部分户口赴洛阳就食。把诏令与两次应对并读，可以看出地方有多少地可授、粮从何处调来，都会影响制度实际怎样施行。"
if overview_addition not in section["text"]:
    section["text"] += "\n\n" + overview_addition
section["sources"] = unique(section.get("sources", []) + refs("t177 t178 annals"))
profile["sources"] = unique(profile["sources"] + section["sources"])

site = dict(
    id="v215_obj_renshou", title="仁寿宫与九成宫遗址", subtitle="陕西麟游的隋唐离宫",
    symbol="building.columns", dynasties=["sui", "tang"], people=[yang, so, kai, dugu, "t_taizong"],
    body="隋开皇年间，杨素监营仁寿宫，宇文恺参与土木。唐随后沿用这处离宫，称九成宫。中国社会科学院考古研究所于2019至2020年发掘四号殿址，揭露约2300平方米，所见仅为殿基西半部。夯土与构筑痕迹显示隋代始建、唐代抬高并扩建。站在同一处宫址上，可以用叠压关系辨认两次建设。",
    note="四号殿可能是唐代咸亨殿，名称仍待证实。已发掘的部分可以支持殿基分期，整座宫苑的规模与布局仍需各处遗迹共同印证。",
    sources=refs("arch annals yangsu kai"),
)
data["objects"] = [item for item in data["objects"] if item["id"] != site["id"]] + [site]
data["version"] = 189
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
