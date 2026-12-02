#!/usr/bin/env python3
"""Deepen Northern Wei from the two regencies to the fall of Xiaozhuang."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (183, 184)

ming = "ns_wei_xiaoming"
hu = "ns_hu_taihou"
zhuang = "ns_wei_xiaozhuang"
rong = "ns_erzhu_rong"
hao = "ns_yuan_hao"
prefix = "v210_"

sources = {
    "ming": ("《魏书》卷九·肃宗纪", "魏書/卷9", "元诩即位、边镇战事、诏令减调和末年继承，诏令与施行结果须分别理解。"),
    "hu": ("《魏书》卷十三·宣武灵皇后", "魏書/卷13", "胡太后身世、两度临朝及继承争夺。此卷原文亡佚，今本由后人据《北史》等补入。"),
    "zhuang": ("《魏书》卷十·孝庄纪", "魏書/卷10", "元子攸受拥立、元颢入洛、明光殿诛杀和尔朱氏反攻。诏书记录当事一方的辩护。"),
    "rong": ("《魏书》卷七十四·尔朱荣传", "魏書/卷74", "秀容起兵、河阴屠杀、擒葛荣与安置降众的传记；兵数、对话和祥异不能直接当作实录。"),
    "525": ("《资治通鉴》卷一百五十·梁纪六", "資治通鑑/卷150", "524—525年北方镇乱、元义失势、柔然出兵和镇户安置的编年材料。"),
    "temple": ("《洛阳伽蓝记》卷一·城内", "洛陽伽藍記/卷一", "永宁寺的位置、木塔、宫廷赞助与寺院遭际。作者在北魏洛阳毁坏后追述旧城。"),
}

for key, (title, url, note) in sources.items():
    source_id = prefix + key
    data["sources"] = [s for s in data["sources"] if s["id"] != source_id]
    data["sources"].append(dict(id=source_id, title=title, url="https://zh.wikisource.org/wiki/" + url, note=note))

def refs(keys):
    return [prefix + key for key in keys.split()]

# The existing IDs keep article, search and reign links intact.
events = [
    ("regency", 520, "520年", "政治", "元义与刘腾控制宫门",
     "领军元义与宦官刘腾联手，清河王元怿被杀，胡太后被隔离于北宫，孝明帝仍居帝位。",
     "政变没有更换皇帝，却更换了能接近皇帝、传达诏令和调动宿卫的人。", [ming, hu], "ming hu 525"),
    ("return", 525, "525年", "政治", "胡太后复临朝",
     "刘腾死后，胡太后与孝明帝逐步恢复往来，再与高阳王元雍等谋夺元义领军之权。胡太后随后复摄政。",
     "元义先失禁军、再失入宫资格。复政依赖的是接触皇帝和撤换宿卫首领的具体步骤。", [ming, hu], "hu 525"),
    ("v53ns_m07", 524, "524—525年", "军事", "从沃野到诸镇的起事",
     "破六韩拔陵在沃野聚众，起事波及多个军镇。北魏调李崇等出征，又在525年借柔然阿那瓌的力量从北面攻打拔陵。",
     "边镇战事牵动朝廷与柔然的关系。军事压制改变了战线，镇户迁置又把危机带入河北。", [ming], "ming 525"),
    ("v53ns_e12", 523, "523—525年", "经济", "边镇生计与军粮告急",
     "北部军镇平时要维持守边与当地生计，遇到连年战事，人员与粮食补给更加吃紧。朝廷先后调军应对，最终将大批降户迁往内地。",
     "镇民处境可以从战事和迁置观察。现存记载不足以还原每一镇的仓粮、口粮和耕作收入，也难厘定各种困境的先后轻重。", [ming], "ming 525"),
    ("resettle", 525, "525年", "社会", "镇户迁往冀、定、瀛",
     "北方镇乱后，朝廷将大批降户迁入冀、定、瀛三州就食。河北随后又成为杜洛周、鲜于修礼、葛荣等起事或转战的地区。",
     "迁置解决眼前安顿，却要当地接济和安顿异地家庭。各支武装的人员来源并不相同，不能把全体降户当成一支军队。", [ming], "ming 525"),
    ("levy", 525, "525年", "经济", "诏减诸调之半",
     "孝明帝孝昌元年九月下诏，将诸调减半。同一时期，北边、河北和关陇的战事仍在持续。",
     "减调诏能说明朝廷承认赋调压力。不同州郡能否实际减征、临时军需如何筹措，诏书没有给出账目。", [ming], "ming"),
    ("temple_build", 516, "516年", "文化", "胡太后营建永宁寺",
     "胡太后在洛阳宫城以南、御道西侧立永宁寺。杨衒之以多层木塔、门楼和周围官署为线索记下寺院的位置与规模。",
     "寺院嵌在帝都政治空间里。书中塔高和远望距离带有追忆笔法，不能直接换算成已知的工程尺寸。", [hu], "temple"),
    ("succession", 528, "528年", "政治", "孝明帝骤逝后的两次宣布",
     "元诩突然去世后，宫中先以潘嫔所生女婴为皇子发布继承消息，旋即改立宗室幼儿元钊。尔朱荣随即举兵南下，另拥元子攸。",
     "公开诏令与宗室血统能给立君提供名义，接受谁为君还取决于宿卫和州镇军力。元诩死因留有疑问。", [ming, hu, rong, zhuang, "ns_wei_yuanzhao", "ns_yuan_girl"], "ming hu rong zhuang"),
    ("v53ns_p16", 528, "528年", "政治", "河阴之变",
     "尔朱荣拥元子攸为帝后，召集迎驾百官至河阴一带，加以围杀。胡太后和元钊同日被害。",
     "拥立与屠杀出自同一个军事集团。迎驾中的宗室与朝官无法约束拥立者，新帝也失去兄弟和相当一部分朝廷人手。",
     [hu, rong, zhuang, "ns_wei_yuanzhao"], "hu rong zhuang"),
    ("v53ns_s11", 528, "528年", "社会", "河阴之后的逃亡与抚恤",
     "《魏书》记洛阳士人恐惧出逃，宿卫与官署一度缺员。朝廷随后派人安抚，追赠遇难者，并准许部分无后者立嗣。",
     "恐惧通过家庭继承和官署空缺影响整座都城。史书提供的是政治中心一带的记录，无法据此统计全城损失。",
     [rong, zhuang], "rong zhuang"),
    ("v53ns_m08", 528, "528年", "军事", "尔朱荣出滏口擒葛荣",
     "葛荣吞并杜洛周后扩大控制。尔朱荣率骑兵自太行山东出，在邺城以北击败葛荣，并将他押送洛阳。",
     "此役使朝廷得以重整河北，也让尔朱荣获得更强的任官与军队调动能力。传记中的兵数差距带有夸功色彩。",
     [rong], "rong zhuang"),
    ("mingle", 528, "528年", "社会", "葛荣降众分道安置",
     "尔朱荣先许葛荣所部家属相随、任择去向，队伍散开以后，再分道押领安置，部分首领获授职任。",
     "记载保留了战后的人口处理过程。官书所说众人悦服是叙述者的判断，安置有押领环节，不能理解为完全自由迁居。",
     [rong], "rong"),
    ("memorial", 530, "530年", "文化", "明光殿事变后的诏书",
     "孝庄帝杀尔朱荣、元天穆后颁诏列举对方罪行，也承认尔朱荣平葛荣和击败元颢的功劳。",
     "诏书试图向官员与军队解释处决的正当性。它能反映孝庄帝如何表述冲突，所称谋逆须另觅旁证。",
     [zhuang, rong], "zhuang rong"),
    ("guanzhong", 530, "530年", "军事", "尔朱天光部在关中擒获万俟丑奴、萧宝夤",
     "尔朱天光所部在安定击败万俟丑奴、萧宝夤，将二人送往洛阳，朝廷以关中平定颁布大赦。",
     "收俘和颁诏出自洛阳，征讨依赖能够就地部署的军府。大赦诏无法衡量战后州县恢复的速度。",
     [zhuang], "zhuang"),
    ("palace", 530, "530年", "政治", "孝庄帝诛尔朱荣与反攻",
     "尔朱荣与元天穆自晋阳入朝，孝庄帝在明光殿杀二人。尔朱氏在外的军队仍在，尔朱兆等反攻洛阳，元子攸被俘遇害。",
     "宫门内能改变决策者的生死，朝廷要控制州镇仍需可调动的军队与运粮体系。", [zhuang, rong], "zhuang rong"),
]

event_by_id = {e["id"]: e for e in data["events"]}
event_ids = {}
for key, year, display, category, title, body, impact, people, sources_used in events:
    eid = key if key.startswith("v53ns_") else prefix + key
    event_ids[key] = eid
    event = event_by_id.get(eid)
    if event is None:
        event = dict(id=eid, kind="历史事件")
        data["events"].append(event)
    event.update(year=display, sortYear=year, category=category, title=title,
                 body=body, impact=impact, people=people,
                 peopleRoles={pid: "相关人物" for pid in people}, sources=refs(sources_used))

readings = {
    ming: ("胡太后两度临朝，孝明帝逐渐参与争夺宫廷实权。北方军镇的危机和继承失序同时逼近洛阳。", [
        ("幼主身边的权力如何运作", "515年宣武帝去世，元诩以幼年即位，生母胡氏随后临朝。公卿继续分掌尚书行政和地方军政，宫中却必须有人决定谁能见到幼主、哪些奏报可以递进。母子共享帝室权威，成年后对用人和政令的不同意见逐渐显露。", "ming hu", "regency", [hu]),
    ("一道宫门改变谁能理政", "520年元义与刘腾联手，清河王元怿被杀，太后被隔离。元诩仍然是皇帝，能代他发号施令的人却变了。刘腾身后宫禁放松，母子才得以联合元雍等人解除元义领军职。权力的转移发生在宿卫、入见和侍中等具体位置上。", "ming hu 525", "regency return", [hu]),
        ("沃野之后，边患进入河北", "北魏必须同时应对北部军镇反叛、柔然压力和关陇战乱。525年阿那瓌受朝廷委托进击破六韩拔陵，军镇降户随后迁往河北。在镇外安顿成批人口，需要粮食、土地与地方保护。杜洛周和葛荣兴起另有各自过程，但这样的迁置把边疆治理和河北生计连在了一起。", "ming 525", "v53ns_m07 resettle", [hu, rong]),
        ("减调诏能说明多少", "525年朝廷一面差遣都督应战，一面下诏减调。诏文有明确时点，能让人看到战争当中朝廷也试图维持民户负担。州县征到了多少、军粮缺口如何填补，仍缺少可以逐地核验的账册。读诏令要保留这道差距，避免把承诺直接写成施政成果。", "ming", "levy v53ns_e12", [hu]),
        ("骤逝如何变成继承危机", "528年元诩骤逝，宫中先公布幼女为皇子，再改立元钊。关于元诩死因，太后传使用疑词，尔朱荣的奏表则以毒杀传闻为举兵理由。两种文字的用途不同。能确定的是洛阳短期内两次改变继承安排，给已在外掌兵的尔朱荣提供了另立宗室的机会。", "ming hu rong", "succession v53ns_p16", [hu, rong, "ns_wei_yuanzhao"]),
    ]),
    hu: ("孝明帝生母，两度临朝。永宁寺、宫门政变与末年的废立，把她置于北魏都城政治的中心。", [
        ("皇帝生母如何取得临朝资格", "胡氏是宣武帝妃嫔、孝明帝生母。元诩即位时年幼，她由皇太妃进尊皇太后，得以临朝听政。太后发令仍借帝室名义，政务要经过公卿、侍中和军将。母子关系给了她临朝的地位，能否维持则取决于实际的宫廷联盟。", "hu ming", "regency", [ming]),
        ("永宁寺为何靠近宫城", "熙平元年营建的永宁寺在洛阳宫城南门外，紧邻官署和御道。寺院由宫廷发起，又进入首都日常可见的空间。杨衒之追忆木塔的重檐、铃声与装饰，使人看到宗教建筑如何被用于展示赞助。远望距离和塔高不能直接当作测绘数据。", "temple", "temple_build", ["ns_yang_xuanzhi"]),
        ("先被隔离，再夺回宿卫", "元义与刘腾除掉元怿后，以卫兵分隔太后和皇帝。太后复政要等母子能重新往来，再拉拢元雍并迫使元义放弃领军。元义一度保留其他高位，随后才被清除。这些先后让人看到，决定局面的职位是能管宫门与近兵的领军。", "hu 525", "regency return", [ming]),
        ("复政面对的已经是多个战场", "525年复政并没有把局势恢复到五年前。柔然因北魏求援而介入军镇战事，降户安置又牵涉河北州县。元义集团先前任用的地方官也可能转投南梁。中枢的人事胜负很快可以决定，重建地方征调、交通和治安的能力需要更长时间。", "hu ming 525", "return resettle", [ming]),
        ("末年的废立与史书的归责", "元诩去世后，胡太后改立元钊，试图延续宗室继承。尔朱荣以追究帝死为名进军，杀害她和元钊。史书对这场政变留下了道德化评语。把幼主废立、军队入洛和君主死因逐项理解，才能同时看到太后的决策责任和尔朱荣发兵、杀人的责任。", "hu rong zhuang", "succession v53ns_p16", [ming, rong, zhuang]),
    ]),
    zhuang: ("元子攸凭尔朱荣拥立登位，在洛阳与晋阳的权力夹缝中夺回主动，最终遭尔朱氏反攻。", [
        ("长乐王为什么被选中", "元子攸是彭城王元勰之子，曾在宫中侍奉孝明帝，也历任侍中等职。孝明帝去世后，尔朱荣秘密接洽元子攸，元子攸与兄弟渡河会合。这次拥立需要宗室出身、宫中经验和军队的联合，双方在即位前已形成相互依赖。", "zhuang rong", "succession", [rong, ming]),
        ("河阴屠杀改变新朝能依靠的人", "元子攸即位的几天内，尔朱荣召聚百官，杀害大批官员和宗室，元子攸的兄弟也遇害。朝廷随后追赠死者并安抚逃散者。名位可以补授，死者长期形成的行政经验、地方联系与亲属网络却很难立刻补回。", "zhuang rong", "v53ns_p16 v53ns_s11", [rong, hu]),
        ("元颢入洛再度暴露兵权所在", "529年，北海王元颢在梁将陈庆之护送下入洛，元子攸北走。尔朱荣集结军队和粮仗，渡河反攻，元子攸得以回到洛阳。对皇帝而言，军府是复位所需的援军。对军府而言，迎回皇帝又能为它继续调兵和任官提供名义。", "zhuang rong", "", [hao, "ns_chen_qingzhi", rong]),
        ("明光殿的胜负只在宫墙之内", "530年尔朱荣、元天穆从晋阳入朝，元子攸在明光殿将二人杀死，随后颁诏陈述理由。他能够布置宫中动手，也能以皇帝身份公布定性。尔朱兆仍能从外率军渡河入洛，朝廷来不及将一次近距离的袭杀转化为对州镇的军事控制。", "zhuang rong", "palace memorial", [rong]),
        ("一份诏书怎样为处决辩护", "孝庄帝的诏书先承认尔朱荣两次以武力解围，接着列举河阴杀戮和擅权，最后宣称对方将谋夺帝位。承认军功使这份宣告更能解释何以此前长期合作。谋逆细节仍是处决者提出的罪状，和可由其他记载对照的入朝、遇杀、反攻应分开理解。", "zhuang rong", "memorial", [rong]),
    ]),
    rong: ("依托秀容与晋阳起兵，尔朱荣拥立孝庄帝、制造河阴之变并平定葛荣，最终死于宫中。", [
        ("秀容怎样供养一支军队", "尔朱荣承袭秀容一带的部落领袖地位。《魏书》记他散出畜产、给义勇发衣马，继而受命讨伐北部叛乱。朝廷授予的官爵与他自有的骑兵和供给相互加强。攻入肆州、私置刺史后，朝廷难以追责，军力已能直接干预地方任官。", "rong", "v53ns_m07", [ming]),
        ("拥立和杀戮发生在同一场进军里", "孝明帝死后，尔朱荣以调查帝死和纠正继承为由南下，又与元子攸秘密约定拥立。河阴杀戮却指向来迎驾的官员和宗室。传记载有策划者、奏表和具体人数，也有铸像卜验等传闻。追究谁发动和指挥，可从军队与被害者入手。", "rong hu zhuang", "succession v53ns_p16", [ming, hu, zhuang]),
        ("击败葛荣后，还要处理降众", "尔朱荣自滏口东出，击败葛荣。传记尤其着力叙述胜后如何解散聚众：先许家属相随，散开后分道押领，再吸收领兵者。能看到的是多重措施大体相继发生，书中关于兵力悬殊、降众规模与人人满意的文字，都是需要保留距离的胜方叙述。", "rong", "v53ns_m08 mingle", [zhuang]),
        ("洛阳与晋阳构成两处权力中心", "尔朱荣拥立后回到晋阳，洛阳仍是皇帝和百官处理政务的地方。元颢入洛时，晋阳方面可以迅速集结兵马与资粮，再迎元子攸还都。两个中心能合作，是因为各自握有对方需要的资源。此后朝廷仍难自行调度尔朱氏亲族掌握的部队。", "rong zhuang", "", [zhuang, hao]),
        ("尔朱荣死后，尔朱氏仍能发兵", "明光殿之变杀死了尔朱荣和元天穆，却未消除外地的统兵者。尔朱兆等随后攻入洛阳并控制皇帝。这个次序有助于理解北魏为何会继续分裂：有能力发动战争的集团可以换一位宗室为名义上的君主，朝廷却缺少把这些军队收归统一调度的能力。", "zhuang rong", "palace memorial", [zhuang]),
    ]),
}

readings[ming][1][3:3] = [
    ("柔然从边患变为援军", "阿那瓌势力一度入掠北魏边境，后来却应邀从武川方向向沃野进军。北魏派使者慰劳并赐物。把这两段放在一起，才能理解北魏和柔然并非始终敌对：朝廷需要外援打开军镇战局，阿那瓌则拥有独立的部落和军事目标。编年史的兵数不宜当作点名册。", "525 rong", "v53ns_m07", [rong]),
    ("河北的安置并没有结束战事", "把降户迁出军镇，能够暂时拆解原有战场，却需要河北州县为新来家庭提供生计。孝昌元年，柔玄镇人杜洛周又在上谷聚众，攻没郡县并威胁燕州。朝廷调行台与都督应对。迁徙者的选择各异，有人加入武装，也有人试图离开战场，军政记载对后者留下的信息尤其少。", "ming 525", "resettle levy", [hu]),
]
readings[hu][1].insert(4, (
    "从城中官署辨认寺院的地位", "杨衒之写永宁寺时，将它放在宫门、太尉府、御史台和里坊之间。读者可以沿御道理解日常朝会空间如何与礼佛空间相邻。这样的地理关系比文学化的远望描写更适合用来理解都城规划。寺塔也留在了北魏灭亡后的城市记忆里。", "temple", "temple_build", ["ns_yang_xuanzhi"],
))
readings[zhuang][1][3:3] = [
    ("渡河也要依靠船只与乡导", "《魏书》说尔朱军到河边时没有现成船只，曾考虑北还。当地人献小船并为向导，才使一部分部队先渡。元颢控制洛阳带来帝都名号，守城方仍须截断渡口、阻止援军和粮仗汇合。史书记下船与乡导的作用，可与它将胜利归于统帅的笔法对读。", "rong zhuang", "v207_m03", [hao, rong]),
    ("朝廷任命与西部军府", "530年关中也在交战，尔朱天光等击败万俟丑奴，擒获萧宝夤并送洛阳。孝庄帝可以在京师处置俘虏、宣告平定，却仍要依靠统兵者落实命令。洛阳与晋阳的分工之外，西部军府也在战争中积累部队和地方联系，为后来各地重新结盟提供了条件。", "zhuang", "guanzhong", [rong]),
]
readings[zhuang][1].append((
    "元子攸死后，北魏名号仍被使用", "尔朱氏反攻并未立即结束北魏。朝廷名号与元氏宗室仍可用来发布官爵和号令，但哪个宗室能够居于帝位，愈发取决于掌兵者的选择。理解孝庄帝短暂的在位，可以从这里分辨帝位能赋予的权威与驾驭各军所需的条件。", "zhuang rong", "palace", [rong],
))
readings[ming][1].insert(1, (
    "同一位皇帝经历了三种理政格局", "元诩初立由胡太后主持政务，520年以后由元义与刘腾掌握宫廷通道，525年太后恢复摄政。这三段都沿用元诩的帝号。同一份本纪可以连续纪年，奏报由谁筛选、官员向谁请示却屡有变化。把纪年和理政格局对照，才能判断一道诏令背后可能有哪些参与者。", "ming hu 525", "regency return", [hu],
))
readings[zhuang][1][-1] = (
    "元子攸死后，北魏名号仍被使用", "尔朱氏反攻并未立即结束北魏。朝廷名号与元氏宗室仍可用来发布官爵和号令，但哪个宗室能够居于帝位，愈发取决于掌兵者的选择。理解孝庄帝短暂的在位，可以从这里分辨帝位能赋予的权威与驾驭各军所需的条件。他遭擒后被押往晋阳，结局也反映了军府掌握人身控制后，洛阳朝廷可用的手段何其有限。", "zhuang rong", "palace", [rong],
)
readings[rong][1].append((
    "军府怎样吸纳新的将领和人口", "秀容旧部给尔朱荣提供最初的兵马。随着朝廷不断授予征讨任务，他可以吸收新募义勇，又能在战后选用降众首领。一个把征募、军功和任官连在一起的军府，由此扩展到晋阳之外。传记列举许多军号和官爵，理解其影响还要看他是否实际掌握部队与供给。", "rong", "mingle v53ns_m08", [zhuang],
))

for article in data["articles"]:
    pid = article["person"]
    if pid not in readings:
        continue
    dek, chapters = readings[pid]
    article["dek"] = dek
    article["sections"] = [
        dict(id=f"{pid}_v210_{offset}", title=title, text=body, sources=refs(keys),
             kind="史实与解读", events=[event_ids.get(e, e) for e in links.split()], people=people)
        for offset, (title, body, keys, links, people) in enumerate(chapters, 1)
    ]
    article["sources"] = list(dict.fromkeys(s for chapter in article["sections"] for s in chapter["sources"]))
    person = next(p for p in data["people"] if p["id"] == pid)
    person["summary"] = dek
    person["sources"] = list(dict.fromkeys(article["sources"] + person["sources"]))

articles = {a["person"]: a for a in data["articles"]}
for pid in (zhuang, rong):
    articles[pid]["sections"][2 if pid == zhuang else 3]["events"] = ["v207_m02", "v207_m03"]

relationships = {
    (ming, hu): ("生母，两度临朝", "亲子，北魏孝明帝", "515—528年", "ming hu", "regency return succession"),
    (zhuang, rong): ("拥立者与晋阳统兵者", "所拥立的孝庄帝", "528—530年", "zhuang rong", "succession v53ns_p16 palace"),
    (hu, rong): ("以追究帝死为名举兵的军将", "被废黜并杀害的临朝者", "528年", "hu rong", "succession v53ns_p16"),
}
for association in data["associations"]:
    key = (association["from"], association["to"])
    if key not in relationships:
        continue
    role, inverse, period, keys, links = relationships[key]
    association.update(role=role, inverse=inverse, period=period,
                       sources=refs(keys), events=[event_ids[e] for e in links.split()])

for context in data["reignContexts"]:
    pid = context.get("person")
    if pid not in (ming, zhuang):
        continue
    linked = [event_ids[key] for key, year, _, _, _, _, _, people, _ in events
              if pid in people and any(p["start"] <= year <= p["end"] for p in context["periods"])]
    context["events"] = list(dict.fromkeys(context["events"] + linked))

data["version"] = 184
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
