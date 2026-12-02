#!/usr/bin/env python3
"""Connect Zhenguan history writing, court policy and the transition at Gaochang."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (196, 197)

tai, gao, wei, fang = "t_taizong", "t_gaozu", "t_weizheng", "t_fangxuanling"
empress, zhang, cheng, jing = "t_changsun_empress", "t_zhangsunwuji", "t_lichengqian", "t_lijing"
shi, ling, hou, qu = "t_gaoshilian", "t_linghudefen", "t_houjunji", "t_quwentai"
horses, histories = "v223_obj_zhaoling_horses", "v223_obj_five_histories"

new_sources = {
    "t195": ("《资治通鉴》卷一百九十五·唐纪十一", "https://zh.wikisource.org/wiki/資治通鑑/卷195", "贞观十一年至十五年的洛阳水灾、氏族志、松州交兵及高昌设州。"),
    "huiyao": ("《唐会要》卷六十三·修前代史", "https://zh.wikisource.org/wiki/唐會要/卷063#修前代史", "载武德启动、贞观重新分修、五部纪传进呈及高宗朝诸志进呈。"),
    "ling": ("《旧唐书》卷七十三·令狐德棻传", "https://zh.wikisource.org/zh-hans/舊唐書/卷73#令狐德棻", "可核对搜集遗书、武德与贞观两次修史，以及后来监修五代史志。"),
    "hou": ("《旧唐书》卷六十九·侯君集传", "https://zh.wikisource.org/wiki/舊唐書/卷69#侯君集", "列传载西征吐谷浑、任吏部尚书、破高昌及东宫案。"),
    "qu": ("《旧唐书》卷一九八·高昌传", "https://zh.wikisource.org/wiki/舊唐書/卷198#高昌", "载麴氏家世、使者往来、高昌物产、麴文泰去世与智盛出降。"),
    "penn": ("宾夕法尼亚大学博物馆｜飒露紫石刻", "https://collections.penn.museum/collections/object/167942", "馆藏号 C395，记录其出自昭陵、人物拔箭场景及与洛阳战事的联系。"),
    "horses": ("芝加哥大学东亚艺术中心｜昭陵六骏", "https://caea.lib.uchicago.edu/dcadp/zh/sixhorses/", "汇集两地藏品的扫描、石屏空间复原和考古证据，列出现存原作分藏情况。"),
    "arch": ("芝加哥大学东亚艺术中心｜六骏的原始空间形态", "https://caea.lib.uchicago.edu/dcadp/zh/sixhorses/spatialform/", "以座石残件、文献和三维扫描推测石屏的原始安装方式。"),
    "photo": ("飒露紫局部照片｜Patrick20242023", "https://commons.wikimedia.org/wiki/File:宾夕法尼亚大学博物馆唐代昭陵六骏之一飒露紫石刻丘行恭为其拔箭.jpg", "维基共享资源原图，使用缩小图档。"),
    "license": ("飒露紫照片授权｜CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/", "此授权适用于配图照片。"),
    "zhoushu": ("《周书》目录与提要", "https://zh.wikisource.org/wiki/周書", "传世本可核对北周本纪、列传的篇目与全书范围。"),
    "suishu": ("《隋书》目录与提要", "https://zh.wikisource.org/wiki/隋書", "传世本可核对后来编入的礼仪、食货、地理、经籍诸志。"),
}
sources = {key: f"v223_{key}" for key in new_sources}
data["sources"] = [record for record in data["sources"] if record["id"] not in sources.values()]
data["sources"].extend(
    dict(id=sources[key], title=title, url=url, note=note)
    for key, (title, url, note) in new_sources.items()
)
sources.update(t194="v222_t194", annals="v43t_jts2", late="v43t_jts3", fang="v43t_jts66",
               shi="v43t_jts65", wei="v43t_jts71", empress="v60_jts51", law="v43t_jts50",
               commentary="v43t_law_source", jing="v219_jing", cheng="v222_cheng", fiscal="v43t_jts48",
               tuyuhun="v222_tuyuhun", t193="v221_t193")

def refs(keys):
    return [sources[key] for key in keys.split()]

def unique(items):
    return list(dict.fromkeys(items))

people = {person["id"]: person for person in data["people"]}
for pid, name, call, era, summary, note, evidence in [
    (shi, "高士廉", "申国公", "隋末至贞观", "名俭，字士廉。长孙皇后与长孙无忌的舅父，曾主修《氏族志》，后任尚书右仆射。", "其亲属关系和在朝任事分别见于列传。", "shi t195"),
    (ling, "令狐德棻", "史官", "隋末至初唐", "武德时倡议修近代史，贞观时参与编撰《周书》《氏族志》，高宗朝参与监修五代史志。", "参与多项集体撰述，各书分工、原有底本与进呈时间不同。", "ling huiyao t195"),
    (hou, "侯君集", "陈国公", "武德、贞观", "秦王旧部，参与征吐谷浑、领兵攻高昌，也曾任吏部尚书。643年卷入李承乾案被处死。", "军职、选官职务和获罪属于不同阶段。", "hou t194 t195 cheng"),
    (qu, "麴文泰", "高昌王", "唐武德至贞观", "麴伯雅之子，曾入唐朝见。其后与西突厥部分势力结援，唐军逼近时病死。", "高昌位于今吐鲁番一带；唐军受降与设州发生在其子麴智盛继位之后。", "qu t195"),
]:
    if pid not in people:
        people[pid] = dict(id=pid)
        data["people"].append(people[pid])
    people[pid].update(name=name, call=call, era=era, temple="", reign="", kind="人物",
                       summary=summary, note=note, parent=None, dynasty="tang", sources=refs(evidence))

rows = [
    ("histories", 636, "贞观十年正月（636）", "文化", "五部前朝纪传进呈",
     "唐高祖朝曾下诏分修前朝史书，未成。629年唐太宗重新组织，至636年，梁、陈、北齐、北周、隋五部纪传进呈。姚思廉修梁、陈二史，李百药修北齐史，令狐德棻、岑文本等修周史，魏徵参与修隋史与总定。",
     "唐初史官借旧史、文书与亲历者记闻编纂前代史。今本《隋书》里的五代史志至656年才进呈，纪传与志书各有成书时间。",
     {tai: "重启修史并受书", fang: "总监修史", wei: "参与修隋史与总定", ling: "参与分修周史"}, "huiyao ling zhoushu suishu"),
    ("funeral", 636, "贞观十年六月至十一月（636）", "文化", "长孙皇后去世，葬于昭陵",
     "六月长孙皇后去世，谥文德，十一月葬于昭陵。《资治通鉴》载她临终主张因山为坟，器用以瓦木为主。太宗在葬后刻石说明因九嵕山为陵的用意。",
     "636年是文德皇后的安葬时间。此后昭陵还发展出陪葬墓群与陵园纪念设施，六骏石刻的布局须结合遗址与研究辨认。",
     {tai: "主持葬礼并撰文刻石", empress: "葬于昭陵的文德皇后"}, "annals empress t194 arch"),
    ("fold", 636, "贞观十年（636）", "军事", "改称折冲都尉，整编府兵军府",
     "《通鉴》记统军改称折冲都尉，别将改称果毅都尉。军府设在各道，分属诸卫与东宫六率，府兵按安排轮番入卫。史书所列军府在关内较密集。",
     "改官名和定番次关系到朝廷如何调动军户。武器、粮装的准备与宿卫路程会影响服役者的家庭和生产，编年史所载定额宜与地方材料对看。",
     {tai: "在位并调整军府职名"}, "t194"),
    ("v43t_zhenguan_law", 637, "贞观十一年（637）", "政治", "唐廷颁行贞观律令格式",
     "房玄龄等先受命修律、令，并删定武德以来敕格，贞观十一年颁行。史书以谋反案中祖孙、兄弟的部分缘坐改为配役为例，记述部分刑罚从重改轻的经过。",
     "贞观修律是唐代法典演进的一个阶段。传世《唐律疏议》的律文与疏文经历高宗永徽年间编订，阅读时应分清颁行年代。",
     {tai: "命修定并颁行", fang: "主持修定工作"}, "t194 annals law commentary"),
    ("flood", 637, "贞观十一年七月（637）", "社会", "谷水洛水泛溢，余材拨给受灾民户",
     "洛阳大雨，谷水、洛水泛溢入宫，民居与官署受损。太宗下令受损宫室稍加修整到可居即可，余材给城内房屋被毁者；又将明德宫和玄圃院拨给受灾者。",
     "救济除了粮食，也包括建材和可用空间。编年史的死伤数字与诏书措施都可核对出处，但各户如何重建缺少名册和验收记录。",
     {tai: "命限修宫室、拨材给民"}, "t195 annals"),
    ("hereditary", 637, "贞观十一年六月（637）", "政治", "下诏宗室与部分功臣世袭刺史",
     "贞观十一年，太宗先对部分宗室所任刺史下世袭令，后又诏长孙无忌等功臣的刺史职位可由子孙继承，非有重大过失不得罢免。",
     "争议涉及地方官职能否长期由同一家族掌握。爵位、食邑和管理州民的刺史职务在这场讨论中有不同含义。",
     {tai: "下诏世袭部分刺史职位", zhang: "受命的功臣", hou: "受授陈州刺史"}, "t195 hou shi"),
    ("clans", 638, "贞观十二年正月（638）", "社会", "《氏族志》进呈，按新规则排列士族",
     "高士廉等向各地征集谱牒，依据史传校核世系，拟依等第排列。初稿将崔民干列首等，太宗要求改定，最后以皇族为首、外戚次之，降崔民干为第三等。",
     "这场争论涉及婚姻、聘财与家族声望。朝廷试图用当朝品秩改变评价尺度，仍需分别判断各地婚姻与社会交往是否随之改动。",
     {tai: "要求改定等第", shi: "主持校订谱牒", ling: "参与撰次"}, "t195 shi ling"),
    ("songzhou", 638, "贞观十二年八月至九月（638）", "军事", "唐与吐蕃在松州交兵",
     "吐蕃出兵吐谷浑、党项等地，继进松州，松州都督韩威先败。唐遣侯君集统诸军，牛进达所部在松州城下出击。吐蕃撤军并遣使，此后求婚交涉继续。",
     "松州交兵与641年文成公主入吐蕃有时间间隔。战事中的求婚与退兵、其后的使节往来及婚礼，各有不同史事。",
     {tai: "调军应对松州战事", hou: "受命统率各路援军"}, "t195 annals"),
    ("stop", 639, "贞观十三年二月（639）", "政治", "停罢世袭刺史",
     "于志宁、马周等指出州民可能长受不称职的继任者影响。长孙无忌等不愿赴外州，多次辞让。贞观十三年朝廷下诏停止世封刺史。",
     "撤回诏令说明地方治理的实际难题。长孙无忌的辞让也包含个人去留与子孙责任，不能只从朝廷奖赏功臣的一面理解。",
     {tai: "下诏停止世封", zhang: "与其他受封者上表请求取消"}, "t195 shi"),
    ("dispatch", 639, "贞观十三年十二月（639）", "军事", "征召文泰未果，侯君集奉命出兵",
     "唐廷与高昌围绕使者通行、焉耆等问题冲突加剧。太宗再召麴文泰入朝，文泰称疾未至。十二月，唐命侯君集、薛万均等进兵。",
     "出兵命令在639年，攻取城邑和受降在次年。叙述多取自唐方史料，应留意高昌的战略意图主要是经对方转述的。",
     {tai: "召见未果后下令出兵", hou: "受命为行军大总管", qu: "称疾未入朝"}, "t195 qu hou"),
    ("capture", 640, "贞观十四年八月（640）", "军事", "麴文泰病死，麴智盛开城出降",
     "唐军到沙碛边缘后，麴文泰病死，子智盛继立。侯君集先攻田地城，再攻都城。高昌未得到原所期待的西突厥援助，麴智盛开城投降。",
     "兵临、病死、继立和受降是几个相连的步骤。编年史和高昌传所记接收人口数字不同，不宜采用其中一项作为确定统计。",
     {hou: "攻城并受降", qu: "唐军进逼时病死的高昌王", tai: "在位的唐帝"}, "t195 qu hou"),
    ("anxi", 640, "贞观十四年九月（640）", "政治", "置西州、庭州与安西都护府",
     "高昌降后，魏徵建议续立麴氏，认为设州要长期负担驻军和转输。太宗决定以高昌故地置西州、以可汗浮图城置庭州，并设安西都护府于交河城。",
     "同一次战事后，唐没有沿用635年册封吐谷浑可汗的办法。安西初置地点在交河，后来府治迁移与辖区调整须按各自年代阅读。",
     {tai: "决定设州县与都护府", wei: "反对设州并指出驻军费用", hou: "此前主持攻取高昌"}, "t195 qu annals"),
    ("harvest", 640, "贞观十四年冬（640）", "经济", "刘仁轨请待秋收再行校猎",
     "太宗准备到同州校猎，刘仁轨上言时值秋收，百姓仍在田中，若调人修路补桥筹备行猎，将耽误收割。太宗接受了稍后出行的建议。",
     "一次巡猎需要民户抽出劳力，也要在有限的农时内集中办理。此事把地方差役与收割安排放在同一时间表上。",
     {tai: "采纳避开收获期的建议"}, "t195"),
]
event_ids = {key: key if key.startswith("v43t_") else f"v223_{key}" for key, *_ in rows}
events = {event["id"]: event for event in data["events"]}
for key, year, label, category, title, body, impact, roles, evidence in rows:
    eid = event_ids[key]
    if eid not in events:
        events[eid] = dict(id=eid, kind="历史事件")
        data["events"].append(events[eid])
    events[eid].update(title=title, year=label, sortYear=year, category=category, body=body,
                       impact=impact, people=list(roles), peopleRoles=roles, sources=refs(evidence))
events[event_ids["histories"]]["objects"] = [histories]
events["v43t_zhenguan_law"]["objects"] = ["v43t_tanglaw"]
events[event_ids["funeral"]]["objects"] = ["v61_obj_zhaoling_necrop", horses]
events["v61t_m01"]["objects"] = ["v61_obj_zhaoling_necrop", horses]
events["v43t_hulao"]["objects"] = [horses]
for eid, pid, role, evidence in [
    ("v222_tuyuhun_war", hou, "与李道宗领南路军", "hou"),
    ("v222_yanqi", qu, "焉耆提出改道时的高昌王", "qu"),
]:
    event = events[eid]
    event["people"] = unique(event["people"] + [pid])
    event["peopleRoles"][pid] = role
    event["sources"] = unique(event["sources"] + refs(evidence))
commemoration = events["v61t_m01"]
commemoration["people"] = [tai, shi, jing]
commemoration["peopleRoles"] = {tai: "下诏准勋戚陪葬", shi: "死后陪葬昭陵", jing: "死后陪葬昭陵"}
commemoration["sources"] = unique(commemoration["sources"] + refs("t195 shi jing"))

readings = {
    tai: [
        ("从唐初修史诏到五部纪传进呈", "唐高祖下诏分修魏、周、隋、梁、齐、陈诸史，初次工程没有完成。629年太宗重新组织修史，五部纪传于636年进呈。参与者从史官到宰相，有分撰也有总监。高宗朝进呈的五代史志另有成书时间。阅读今天完整的《隋书》，要看篇目属于本纪、列传还是后编的志。", "huiyao ling suishu", "histories", [gao, fang, wei, ling]),
        ("水毁洛阳宫之后，先让民户有材可用", "637年谷水、洛水泛溢，洛阳宫和城中民居受损。朝廷把宫室修理限制在可以居住的程度，富余木石拨给房屋被毁者。洛阳宫既是皇帝居用的空间，也要和民户争用工料。诏书留下灾后分配原则；城中死伤数和实际领材户数仍缺少独立名册。", "t195 annals", "flood @v222_palace", [wei, fang]),
        ("刺史世袭令发出后，又被撤回", "637年，太宗令部分宗室和功臣的刺史职位可以传给子孙。于志宁和马周指出，如继任者年幼或不称职，州民仍由他管辖；长孙无忌等也不愿离开京师赴任，担心世封反给子孙带来祸患。639年太宗收回诏令。这场争论可以和赐爵、授食邑分开读，因为只有刺史之任直接负地方政务。", "t195 shi hou", "hereditary stop", [zhang, shi, hou]),
        ("高昌设州与吐谷浑册封分开读", "635年吐谷浑战后，朝廷册封慕容顺，留军以资声援。640年麴智盛出降后，魏徵也建议续立麴氏，太宗却决定置西州、庭州，并以交河为安西都护府初治。两处经过都留下了军事行动与政治决定的记载，有助于分清朝廷何时保留原有王统、何时改设州县。", "t195 qu tuyuhun t194", "@v222_tuyuhun_succession capture anxi", [wei, hou, qu, "t_murongshun"]),
    ],
    empress: [
        ("文德皇后先葬于昭陵", "长孙皇后贞观十年六月去世，十一月安葬于昭陵。史书所载遗言主张依山为坟，器用以瓦木为主。太宗葬后撰文刻石，说明利用九嵕山及省约随葬的用意。636年的下葬、后来扩展的陪葬制度以及可见的石刻遗存，分别有文献、遗址和实物可读，各自的年代也应分辨。", "t194 annals empress arch", "funeral @v61t_m01", [tai, cheng, zhang]),
    ],
    wei: [
        ("破高昌后，魏徵反对直接设州", "侯君集接受高昌新王麴智盛投降后，魏徵建议保存原有王统。他估算驻军需轮换，衣装和粮食要长期从内地筹给，路途亦会耗损人员。太宗仍决定设州及都护府。魏徵的数字属于事前估计，具体负担还要查驿路、军镇和实有支出记录。", "t195 qu wei", "capture anxi", [tai, hou, qu]),
    ],
    fang: [
        ("房玄龄既总监修史，也参与定律", "629年重启前朝修史，房玄龄与魏徵总领其务，诸史各有执笔者，至636年五部纪传进呈。房玄龄同时参与修订唐律令，次年颁行。修史整理前代文献，定律则供官府断狱行政，两种工程恰好都由宰辅参与，文书的用途却有明显差异。", "huiyao ling fang t194 law", "histories v43t_zhenguan_law", [tai, wei, ling]),
    ],
    shi: [
        ("名俭字士廉，隋末曾任交趾属官", "高俭字士廉，祖父高岳曾在北齐任重职。高士廉在隋任治礼郎，后因与斛斯政交游被贬到朱鸢。隋末交趾太守丘和任用他，唐接收岭南后，高士廉与丘和上表归唐。这段南方经历早于他在长安任吏部尚书，也说明隋唐转换时地方官的归属可以逐步改变。", "shi", "@v219_jiangling", [gao]),
        ("长孙兄妹的舅父也参与玄武门事变", "高士廉的妹妹嫁长孙晟，生长孙无忌和后来的文德皇后。长孙晟去世后，高士廉把妹妹和外甥接到家中。李世民与长孙氏的婚姻使他成为姻亲。他又与长孙无忌同参与武德九年的政变。列传记录了亲属关系与行动，两者都是理解唐初人事网络的线索。", "shi empress", "@v43t_xuanwumen", [tai, zhang, empress]),
        ("在益州疏旧渠，也处理用水不均", "高士廉早年在朝任侍中，后来出任安州都督，转任益州大都督府长史。《旧唐书》说当地临渠好地价值高，富强之家有侵夺现象，高士廉在旧渠之外另疏水道。列传以此记其任事，未提供各水口分配细则。把这段经历放在他的选官工作之前，可见他也做过地方行政。", "shi", "@v221_roads", [tai]),
        ("征集谱牒，太宗却要求改变排序", "高士廉等向各地索取谱牒，并据史传校验世系。《氏族志》初稿把崔民干列第一等，太宗要求依当朝官品重新评定，定皇族为首、外戚次之。此次编辑既是查验家族材料，也是朝廷试图影响婚姻声望的行动。史书保存了官府等第的变化，不能逐家推断婚配也随之改变。", "shi t195 ling", "clans", [tai, ling]),
        ("从受封到陪葬，家属身份与任事并存", "高士廉主持过高祖山陵事务，贞观后期又任尚书右仆射，并一度解任后继续议政。贞观二十一年他去世，朝廷赠官，准陪葬昭陵。太宗在列传中同时谈到旧日君臣和姻亲关系。可由官职、撰书、丧葬几类记录分别理解他的地位。", "shi t195", "clans @v61t_m01", [tai, zhang, empress]),
    ],
    ling: [
        ("在武德朝请求搜集散失遗书", "令狐德棻早年在高祖府任记室，入唐后任起居舍人、秘书丞。隋末战事使典籍散失，他建议以钱帛购求旧书，增补抄写人员。搜书并不等于修史，当时先要把记录重新集中起来，官府才有可能对照前人记载，检出不同版本里的出入。列传还记唐初召人以楷书缮写，显示文献的保存也依赖抄写者和供其工作的人员。", "ling huiyao", "@v221_school histories", [gao]),
        ("两道修史诏之间隔了数年", "令狐德棻向高祖谈到北周、隋代史事散佚，亲历者尚在，应趁此时访求旧闻。武德朝虽已分派撰修人选，久未完成。到629年太宗再诏重启，令狐德棻与岑文本等负责北周史。分派、搜材、成书和进呈各有过程，不能用第一次诏令的日期代替成书时间。", "ling huiyao zhoushu", "histories", [gao, tai]),
        ("《周书》和其他四史各有分工", "636年进呈的书包括梁、陈、北齐、北周、隋纪传。《周书》由令狐德棻等续修旧材，传世本分本纪、列传。它保存了北周朝廷事迹，也经初唐官修者选择编排。研究西魏、北周转折时，可以与其他纪传和墓志对读，辨认撰修者从何处得知某一事件。", "ling huiyao zhoushu", "histories", [wei, fang, tai]),
        ("谱牒校验也有史官参与", "令狐德棻与高士廉等参与《氏族志》。这项工作把各地所进谱牒与史传比对，确认世系并列次第。撰《周书》主要处理前朝君臣的纪传，撰《氏族志》则把材料用于当朝的家族排序。两项工作都要查文献，但《氏族志》所受的当朝婚姻、官阶要求更直接。", "ling shi t195", "histories clans", [shi, tai]),
        ("五代史志归入《隋书》之前", "令狐德棻在高宗朝继续参与监修五代史志。656年诸志进呈，内容包括梁、陈、北齐、北周、隋的制度沿革，后来并入《隋书》。今天从《隋书》读到经籍、地理、食货等志，应知道其中不少条目不限于隋，且这一批文字比贞观十年进呈的纪传晚约二十年。", "ling huiyao suishu", "histories", [tai, "t_gaozong"]),
    ],
    hou: [
        ("秦王旧部也曾主管选官", "侯君集早年在秦王府任职，多次随军，参与玄武门事变。太宗即位后他历任卫将军、兵部尚书，后来又任吏部尚书。列传记他办理选举、考课。理解他在贞观朝的份量，要同时看他的军功与在中央官署办理日常人事事务的经历。", "hou", "@v43t_xuanwumen hereditary", [tai]),
        ("635年领南路军，后来受命救松州", "征吐谷浑时，李靖把军队分作南北两路，侯君集与李道宗领南路。《旧唐书》记这段路有霜雪、水草不足。638年吐蕃进攻松州，侯君集又受命节制唐军；城下出击有牛进达所部参与。区分总管与直接交战的指挥者，才能理解史书为何记录多位将领。", "hou t194 t195", "@v222_tuyuhun_war songzhou", [jing, tai]),
        ("奉命讨高昌，受降的是麴智盛", "639年末，侯君集受命为交河道行军大总管。唐军进逼时麴文泰病死，麴智盛继立。侯君集先取田地城，再进攻高昌都城，麴智盛开城请降。朝廷随后决定设州和都护府。把任命、行军、受降和设州分列，能够辨认哪一步由将领办理，哪一步由朝廷作出。侯君集归来带回新王与部分将吏，这场迁移和当地留兵也有不同去向。", "hou t195 qu", "dispatch capture anxi", [tai, qu]),
        ("立功回朝后，仍因处置被追究", "《旧唐书》记侯君集在高昌擅自配没一些人、私取财物，回朝后有司请追究，侯一度下狱。岑文本上疏后，他获释。军队战胜的记载和战后来到朝廷的指控可以同时成立，了解唐军进城后的行为，还应把掌权者、士卒及受处置者放在同一段叙述里。", "hou qu", "capture anxi", [tai, qu]),
        ("高昌归来数年后，卷入东宫案", "643年侯君集列名凌烟阁功臣，后来又因李承乾案被收审。列传记他的女婿贺兰楚石入朝告发，太宗亲问，侯君集被处死，妻及一子获免而流徙。画像、军职和司法处置各处于不同场合，阅读他的生平时，应把功臣身份和储位冲突中的具体行为分开核对。", "hou cheng late", "capture @v222_regency", [tai, cheng]),
    ],
    qu: [
        ("绿洲城市的田地与交通", "麴文泰是麴伯雅之子，父死后继为高昌王。唐修史书把高昌的都城、交河和田地分开列举，也记录当地谷麦、葡萄和织物。城市分布与绿洲生计使它既能维持王国政务，也成为使者和商旅经过的一站。传中还记本地有文字和官号，高昌能接收来往文书，也能维持自己的官署。官修史里的道路距离与人口数字仍应和考古材料对照。", "qu t195", "@v222_yanqi capture", [tai]),
        ("630年曾到唐朝见", "贞观四年麴文泰到唐朝见，回高昌时获厚赐。与他一道出现在文书中的宇文氏获赐李姓，封常乐公主。若把这次朝见和多年以后唐廷反复召见未果放在一起，会看到双方往来曾有不同阶段，商路与邻国冲突是在随后逐渐加剧的。", "qu t195", "@v222_yanqi dispatch", [tai]),
        ("焉耆另开道路，高昌反对", "焉耆原先来唐多经高昌，632年请求重开沙碛旧道，获唐同意。高昌其后出兵焉耆，又与西突厥部分势力往来。史书还记唐要求归还从突厥流转到高昌的人口。路线、战俘与邻国关系同时成为争端，高昌方面的处境多由唐朝文书留下。", "t195 t194 qu", "@v222_yanqi dispatch", [tai]),
        ("唐军进逼，麴文泰死于受降以前", "唐廷在639年末任命侯君集领军。麴文泰判断越过沙碛、给养和围城会使唐军难以久留。官修记载中的发言不能当作原话；可以确认的是唐军抵达前后文泰病死，麴智盛随后继立并在围城中请降。战争的结果不能倒写成文泰本人向唐投降。", "t195 qu hou", "dispatch capture", [tai, hou]),
        ("麴氏王国结束后，交河成为安西初治", "麴智盛降后，唐廷讨论是否续立麴氏。魏徵主张延续原有王统，太宗选择设西州、庭州和安西都护府。地名继续存在，官府的任命和驻兵关系却有变化。唐方留下的接收数字各书有别，描述此时的绿洲社会仍需结合当地出土文书。", "t195 qu", "capture anxi", [tai, wei, hou]),
    ],
}

articles = {article["person"]: article for article in data["articles"]}
for pid, entries in readings.items():
    if pid not in articles:
        articles[pid] = dict(person=pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
        data["articles"].append(articles[pid])
    article = articles[pid]
    additions = [
        dict(id=f"{pid}_v223_{index}", title=title, text=body, kind="史实与解读", sources=refs(evidence),
             people=related, events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()])
        for index, (title, body, evidence, linked, related) in enumerate(entries, 1)
    ]
    article["sections"] = [section for section in article["sections"] if "_v223_" not in section["id"]] + additions
    article["sources"] = unique(source for section in article["sections"] for source in section["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

period = "贞观中期"
relationships = [
    (tai, shi, "参与定谱与选官的宰辅", "任用他的皇帝", "主持编修《氏族志》，后任尚书右仆射。", "shi t195"),
    (tai, ling, "分修《周书》的史官", "重启修史的皇帝", "参与五部纪传中的北周史，也参加谱牒的校订。", "ling huiyao"),
    (tai, hou, "领兵征高昌的将领", "授他统军之任的皇帝", "先从李靖征吐谷浑，后任交河道行军大总管。", "hou t195"),
    (tai, qu, "从朝见到交兵的高昌王", "与高昌交涉的唐帝", "630年曾入朝，639年再次征召未果，次年文泰病死。", "qu t195"),
    (empress, shi, "舅父", "外甥女", "长孙晟去世后，高士廉接妹妹与外甥到家中居住。", "shi empress"),
    (zhang, shi, "舅父", "外甥", "高士廉的妹妹所生，隋末曾在舅父家居住。", "shi"),
    (hou, qu, "唐军抵境时的高昌王", "奉唐命进军高昌的将领", "麴文泰死后，其子麴智盛出降。", "hou qu t195"),
]
pairs = {(origin, target) for origin, target, *_ in relationships}
data["associations"] = [link for link in data["associations"]
                        if not (link["period"] == period and (link["from"], link["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=refs(evidence), **{"from": origin, "to": target})
    for origin, target, role, inverse, note, evidence in relationships
)
context = next(context for context in data["reignContexts"] if context["person"] == tai)
context["events"] = unique(context["events"] + list(event_ids.values()))
context["people"] = unique(context["people"] + [shi, ling, hou, qu])
context["sources"] = unique(context["sources"] + refs("t195 huiyao shi qu hou"))
profile = next(item for item in data["dynastyProfiles"] if item["id"] == "tang")
for section_id, addition, evidence in [
    ("tang-government", "贞观十年进呈五部前朝纪传，次年颁行修定的律令格式，贞观十二年又颁《氏族志》。修史、定律与校谱所用材料各有不同。宗室及功臣世袭刺史的诏令则在两年后撤回，地方职务能否由子孙接掌，一度是朝中争论。", "t194 t195 huiyao shi"),
    ("tang-world", "632年焉耆请求复开旧道，高昌出兵。此后唐与高昌又因使者通行、邻国和人口遣返发生争议。640年唐军受降后置西州、庭州，安西都护府初治交河。对照635年册封吐谷浑可汗，可以看出地理、驻兵成本和当地政权的去留各有条件。", "t194 t195 qu tuyuhun"),
]:
    section = next(item for item in profile["sections"] if item["id"] == section_id)
    if addition not in section["text"]:
        section["text"] += "\n\n" + addition
    section["sources"] = unique(section.get("sources", []) + refs(evidence))
    profile["sources"] = unique(profile["sources"] + section["sources"])

objects = [
    dict(id=histories, title="贞观官修五代史", subtitle="梁、陈、北齐、北周、隋纪传", symbol="book.closed",
         dynasties=["tang", "sui"], people=[ling, fang, wei, tai],
         body="贞观三年，朝廷重新组织修前代史。贞观十年（636），梁、陈、北齐、北周、隋五部纪传进呈。令狐德棻等分修周史，姚思廉续撰梁、陈二史，李百药修北齐史，房玄龄、魏徵参与总领。可从传世本的本纪、列传看见这项集体分工留下的成果。",
         note="这里的五代指梁、陈、北齐、北周与隋。今本《隋书》的制度志原为另修的五代史志，至高宗显庆元年（656）才进呈，涵盖不止隋朝。阅读旧史时，可以从篇目辨认资料的起止时代。",
         sources=refs("huiyao ling zhoushu suishu")),
    dict(id=horses, title="昭陵六骏", subtitle="唐昭陵战马石刻，图为飒露紫局部", symbol="photo",
         image="tang_zhaoling_saluzi", dynasties=["tang"], people=[tai],
         body="昭陵北侧祭祀空间原置六件战马石刻，纪念李世民早年征战。飒露紫是其中唯一刻有人物的一件，局部可见丘行恭俯身为马拔箭。白蹄乌、特勒骠、青骓、什伐赤四件原作藏西安碑林博物馆，飒露紫与拳毛騧藏宾夕法尼亚大学博物馆。",
         note="出土座石与部分残件为复原陈设提供线索。研究者据此复原独立石屏和台座组合，具体安装和陈设仍有推定成分。配图为 Patrick20242023 摄，使用维基共享资源缩小图，授权 CC BY-SA 4.0。",
         sources=refs("penn horses arch photo license")),
]
data["objects"] = [obj for obj in data["objects"] if obj["id"] not in {horses, histories}] + objects
tomb = next(record for record in data["tombs"] if record["id"] == "v61_tomb_zhaoling")
addition = "636年文德皇后先葬于此，649年太宗入葬。"
if addition not in tomb["body"]:
    tomb["body"] = addition + tomb["body"]
tomb["sources"] = unique(tomb["sources"] + refs("t194 late arch"))

data["version"] = 197
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
