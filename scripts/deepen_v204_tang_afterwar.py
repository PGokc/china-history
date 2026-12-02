#!/usr/bin/env python3
"""Connect the consequences of war, succession and imperial patronage in 669–676."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (203, 204)

gao, wu, hong, xian = "t_gaozong", "t_wuzetian", "t_lihong", "t_li_xian_zhanghuai"
kim, liu = "t_kimbeopmin", "t_liurengui"
xue, an, renwen = "t_xuerengui", "t_anseung", "t_kiminmun"
cave, mural = "v230_obj_lushena", "v230_obj_guest_mural"
refs = dict(t201="v229_t201", gaoben="v43t_jts5", wuben="v43t_jts6", sons="v228_sons",
            east="v229_east", silla6="v229_silla6", liu="v229_liu", tibet="v224_tibet", unesco="v53ns_longmen")

def index(key, field="id"):
    return {row[field]: row for row in data[key]}

def put(key, rows, identifier, **fields):
    if identifier not in rows:
        rows[identifier] = {("person" if key == "articles" else "id"): identifier}
        data[key].append(rows[identifier])
    rows[identifier].update(fields)

def unique(items):
    return list(dict.fromkeys(items))

def evidence(keys):
    return [refs[key] for key in keys.split()]

sources = index("sources")
for key, title, url, note in [
    ("t202", "《资治通鉴》卷二百二·唐纪十八", "https://zh.wikisource.org/wiki/資治通鑑/卷202", "可对照唐罗用兵、上元改号、武后奏议、李弘去世及两府迁治。"),
    ("silla44", "《三国史记》卷四十四·金仁问传", "https://zh.wikisource.org/wiki/三國史記/卷44", "从新罗列传看金仁问入唐宿卫、渡海征百济、受封又折返。"),
    ("silla7", "《三国史记》卷七·新罗本纪 文武王下", "https://zh.wikisource.org/wiki/三國史記/卷07", "载文武王复书、安胜受封、七重城、买肖城与伎伐浦等新罗方面的记载。"),
    ("xue", "《旧唐书》卷八十三·薛仁贵传", "https://zh.wikisource.org/wiki/舊唐書/卷83", "载薛仁贵从辽东军、任安东都护、大非川失利与复任。"),
    ("cave", "故宫博物院｜龙门造像题记与拓片研究", "https://www.dpm.org.cn/Uploads/File/2023/03/21/u6419115098b3d.pdf#page=15", "收录调露年间题记拓片，可核对造像毕功、奉先寺设置和开元重刻。"),
    ("mural", "陕西历史博物馆｜客使图", "https://www.sxhm.com/collections/detail/468.html", "说明章怀太子墓道东壁壁画的位置、人物排列和衣冠细节。"),
    ("mural_study", "宁夏文物考古研究所｜章怀太子墓壁画《客使图》补考", "https://www.nxkg.org.cn/silukaogu/786.html", "赵超讨论墓葬年代、墓志与客使题材的几种解释。"),
]:
    refs[key] = f"v230_{key}"
    put("sources", sources, refs[key], title=title, url=url, note=note)

people = index("people")
for pid, name, call, summary, note, parent, keys in [
    (xue, "薛仁贵", "名礼，字仁贵", "参与唐太宗、高宗两朝辽东用兵，曾守平壤，后在大非川兵败，免死除名。", "唐史与新罗史对其在半岛的事迹各有侧重，小说中的故事另有流传。", None, "xue t201 gaoben silla7"),
    (an, "安胜", "高句丽遗民所拥立的首领", "平壤失守后被牟岑等奉为君，投新罗后安置在金马渚，后受封报德王。", "新罗册书称其属于王室，史籍对其与高句丽王族的关系记载不一。", None, "silla6 silla7 t202"),
    (renwen, "金仁问", "新罗文武王之弟，曾在唐宿卫", "多次往来唐与新罗，668年率新罗军协同攻平壤；唐廷一度命他取代兄长，命令后来取消。", "唐廷所授新罗王号与他在新罗实际掌权是两回事。", None, "silla6 silla7 east t202"),
    (xian, "李贤", "唐高宗之子，章怀太子", "历封潞王、沛王、雍王，675年接替已故兄长李弘成为太子，后来被废。", "曾奉诏监国，未登基。章怀是唐睿宗时追赠太子所加的谥。", gao, "sons t202 gaoben mural"),
]:
    put("people", people, pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="唐高宗时期", temple="", reign="", sources=evidence(keys))

rows = [
    ("resettle", 669, "总章二年五月", "社会", "唐强迁部分高句丽民户",
     "平壤失守后，唐廷将高句丽数万户迁往江淮以南及山南等地，由莱、营二州分批遣送。《通鉴》另记把一些贫弱者留在安东。",
     "《通鉴》记三万八千二百户，《旧唐书》本纪记二万八千二百户。两数有出入，单位均为户；不能据此推算确切迁徙人口。",
     {gao:"下诏迁户", xue:"时任安东都护"}, "t201 gaoben east", []),
    ("schools", 670, "咸亨元年五月", "文化", "唐诏州县营治孔庙与学馆",
     "高宗下诏，州县的孔子庙堂、学馆有破坏或尚未营造的，由主管官员加以整治。诏文同时提到生徒学习场所和祭祀礼仪。",
     "庙堂和学馆关系到地方的儒学教学与祭祀。诏书可以确认朝廷要求，不能据此确定各州县同年都建成了。",
     {gao:"下令州县营治"}, "gaoben", []),
    ("dufeichuan", 670, "咸亨元年秋", "军事", "唐军在大非川败于吐蕃",
     "薛仁贵、阿史那道真及郭待封奉命西征。唐军在大非川败于吐蕃论钦陵所部，主将回朝后免死除名。吐谷浑故地仍受吐蕃控制。",
     "唐史把兵败与军中失和、后续运输受阻相联系，所载兵力和伤亡数字难以独立核准。可分别追踪战败与吐谷浑部众此后的安置。",
     {gao:"遣军西征并处置败将", xue:"领军西征，战败后被除名"}, "gaoben xue t201 tibet", []),
    ("an_seung", 670, "咸亨元年", "政治", "新罗接纳安胜并安置于金马渚",
     "高句丽平壤陷落后，牟岑等奉安胜为君。《三国史记》记安胜所部投向新罗，文武王将其安置于金马渚，并册封为高句丽王。",
     "册封由新罗颁行，安胜的据点也由新罗安排。平壤政权已在668年覆亡。不同传本称他为安胜或安舜，对王族世系的叙述亦有出入。",
     {kim:"安置安胜一支并颁册", an:"由遗民拥立，进入新罗支援体系"}, "silla6 t201 east", []),
    ("letter", 671, "咸亨二年七月", "政治", "文武王致书薛仁贵辩说战后归属",
     "《三国史记》保存薛仁贵致新罗的书信及文武王复书。文武王回顾共同攻百济、高句丽时新罗出兵运粮的经历，并称唐太宗曾允诺给新罗土地。",
     "复书是一方在争端中的陈述。它说明新罗怎样理解先前的联盟和承诺，地图边界和承诺是否兑现仍须结合此后的军政记载。",
     {kim:"在复书中申述新罗主张", xue:"代表唐方致书交涉"}, "silla7 t202", []),
    ("tuyuhun", 672, "咸亨三年", "社会", "吐谷浑部众徙灵州，唐置安乐州",
     "唐先将内附的吐谷浑部众迁到鄯州浩亹水南。史书说他们担心吐蕃压力，当地也难安置，继而迁往灵州。唐以所迁部落置安乐州，命可汗诺曷钵为刺史。",
     "安乐州设在迁居地。吐谷浑旧地在青海一带，另归吐蕃控制。可汗受新州官职与收复故土是两项不同的问题。",
     {gao:"在位时置安乐州"}, "t201 t202 tibet", []),
    ("patronage", 672, "咸亨三年四月", "文化", "武皇后出资助造龙门大卢舍那像龛",
     "龙门像龛题记追录武皇后在这一年出资助造，工程归于唐高宗营建。题记还记督造人员及与石工有关的人名。",
     "出资年月是造像过程中的一个节点。原有题记和开元年间重刻可互校，不能据出资日断定全部工程当天才开工。",
     {wu:"出资资助造像", gao:"题记所载营建者"}, "cave unesco", [cave]),
    ("king_order", 674, "咸亨五年春", "政治", "唐削金法敏官爵，命金仁问代为新罗王",
     "新罗接纳高句丽遗民，又占据部分百济故地。高宗派刘仁轨等攻新罗，削新罗王金法敏官爵，令当时在唐的金仁问赴新罗接任。",
     "金仁问途中奉命折返，金法敏后来恢复唐授官爵。新罗本国的君位仍由金法敏掌握。",
     {gao:"下令削爵及改授王号", kim:"遭唐削爵，仍在新罗统治", renwen:"一度受命赴新罗替代兄长", liu:"受命领军"}, "t202 silla7 gaoben", []),
    ("titles", 674, "上元元年八月", "政治", "高宗称天皇，武皇后称天后",
     "朝廷改元上元，又重新尊称部分先帝、先后。高宗称天皇，武皇后称天后。",
     "称号的改变发生在唐朝。武氏仍居皇后名位；改国号为周及即皇帝位发生在690年。",
     {gao:"改号天皇", wu:"改号天后"}, "gaoben wuben t202", []),
    ("bodeok", 674, "上元元年九月", "政治", "新罗再封安胜为报德王",
     "文武王先在670年封安胜为高句丽王，四年后又封他为报德王。两次封号都见于新罗本纪。",
     "新罗编史者也讨论过报德究竟是封号或地名。册封显示新罗与这支遗民首领维持联系，不能由此确定其实际辖境。",
     {kim:"在位时再次给安胜封号", an:"从新罗获得报德王号"}, "silla6 silla7", []),
    ("proposals", 674, "上元元年十二月", "经济", "武天后建言薄赋徭、省力役",
     "武天后所上十二事包括劝农桑、减轻赋役、宽免三辅及减少耗费民力的工程，也涉及习《老子》、丧服和官员俸禄。",
     "《通鉴》记诏书褒纳，史籍保存的是建议与朝廷回应。各地少缴了多少、哪些工程确曾裁减，需要别的地方材料。",
     {wu:"上表十二事", gao:"以诏书褒纳奏议"}, "wuben t202", []),
    ("chiljung", 675, "上元二年二月", "军事", "刘仁轨在七重城击败新罗军",
     "唐将刘仁轨在七重城击败新罗兵，随后还师。唐改命李谨行任安东镇抚大使，另理对新罗的军事行动。",
     "七重城这次交战在唐、新罗记载中均见。新罗后来遣使，高宗恢复金法敏的唐授官爵，交战并未随即停止。",
     {liu:"率唐军在七重城作战", kim:"在位期间遣使赴唐", renwen:"未到新罗即奉命折返"}, "gaoben t202 silla7", []),
    ("silkworm", 675, "上元二年三月", "文化", "武天后在邙山之阳祭先蚕",
     "《资治通鉴》记武天后在邙山南面举行先蚕祭祀，百官与参加朝集的使者陪位。",
     "先蚕祭与蚕桑礼仪有关。上年建言中的劝农桑属于政务奏议，祭先蚕属于礼仪，两者各有纪年。",
     {wu:"主持先蚕祭祀"}, "t202", []),
    ("hong_death", 675, "上元二年四月", "政治", "皇太子李弘卒于合璧宫",
     "李弘在合璧宫去世，高宗追谥孝敬皇帝。高宗诏文说他积年患病，《资治通鉴》还记录时人怀疑天后下毒。",
     "死所、追谥及其后改立太子可核对；患病记载与时人猜疑须分读。现存材料不足以证明下毒。李弘没有正式即位。",
     {gao:"颁发身后追谥", hong:"在皇太子任内去世", wu:"时人传言涉及天后"}, "sons gaoben t202", []),
    ("xian_heir", 675, "上元二年六月", "政治", "雍王李贤受立为皇太子",
     "李弘去世后，高宗另立雍王李贤为储。李贤随后曾奉命监国。676年高宗下诏褒奖他办理政务和审理刑狱。",
     "李贤后来获谥章怀，生前未登基。李弘之死与李贤受立相隔两个月，分别可查。",
     {gao:"下诏册立雍王", xian:"由雍王受立为皇太子"}, "sons gaoben t202", [mural]),
    ("maeso", 675, "上元二年秋", "军事", "唐、新罗在买肖城一带交战",
     "《三国史记》于九月记李谨行驻买肖城，新罗军击走唐军并获马匹。唐系编年记李谨行一方三战皆捷，随后记新罗使者入唐。",
     "两方史书的叙述次序与战果归属不同，也未必指同一次交手。保留各自记载，数字不合并为一份战报。",
     {kim:"新罗史在文武王纪年记此战", gao:"在位期间命李谨行经略海东"}, "t202 silla7", []),
    ("finish_cave", 675, "上元二年十二月", "文化", "龙门大卢舍那像龛毕功",
     "题记把大卢舍那像龛完工系于上元二年十二月。调露元年又有在大像南设奉先寺的命令，开元十年另有重刻题记。",
     "造像完工、设寺和重刻是三件事。今常以奉先寺指这座大龛，查纪年时可对照题记分别阅读。",
     {gao:"在位期间像龛毕功", wu:"此前曾出资支持造像"}, "cave unesco", [cave]),
    ("move_seats", 676, "上元三年二月", "政治", "安东都护府与熊津都督府分别移治",
     "唐把安东都护府从平壤迁到辽东故城，又把熊津都督府移到建安故城。《通鉴》另记把先迁徐、兖等州的部分百济户口重新安置到建安。",
     "此事发生在当年十一月改元仪凤以前。安东、熊津是两个机构，辽东、建安是两个驻地。移治与户口迁转共同改变战后秩序。",
     {gao:"下令迁移两处官署"}, "t202 gaoben east", []),
    ("gibeolpo", 676, "仪凤元年冬", "军事", "新罗史记伎伐浦水战",
     "《三国史记》记新罗沙飡施得率舟师在伎伐浦与薛仁贵交战，初战不利，随后又有一系列交战，新罗史称最终取胜。",
     "此段战事细节主要来自新罗本纪，唐方本传缺少相应的逐战记录。二月已经发生的两府移治应独立按日期阅读。",
     {kim:"在位时命将防守", xue:"新罗本纪所记唐方将领"}, "silla7 xue t202", []),
]
events = index("events")
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", events, f"v230_{key}", sortYear=year, year=f"{date}（{year}）", category=category,
        kind="历史事件", title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=objects)

objects = index("objects")
put("objects", objects, cave, title="龙门石窟大卢舍那像龛", subtitle="从造像题记辨认宫廷出资与完工年代",
    symbol="building.columns", people=[gao, wu], dynasties=["tang"],
    body="沿崖壁观看\n\n像龛位于洛阳龙门西山。中央卢舍那佛与两侧的弟子、菩萨、天王、力士构成一组露天造像。大像与诸像的尺度、位置和姿态，给观看者建立了清楚的主从次序。龙门石窟在北魏至唐长期营造，不能用这一大龛的年代笼统标记整个遗址。\n\n题记怎样标明工程\n\n石刻把造像营建归于高宗，记672年武皇后出资、675年十二月毕功。679年又有在大像南置奉先寺的记载。原刻经历风化，开元十年（722）另有重刻。题记并列宫廷、僧人、监造者与工匠，提供了工程参与者的线索。\n\n佛像的面容\n\n把卢舍那面容说成武则天的肖像是一种流行解释。题记所能核查的是皇后参与赞助，尚不足以确定佛像按其真实面貌雕成。",
    note="此条用于对读像龛、出资、完工、设寺与题记重刻的年代。", sources=evidence("cave unesco"))
put("objects", objects, mural, title="章怀太子墓东壁《客使图》", subtitle="墓道礼仪图像与李贤身后纪念",
    symbol="paintbrush.pointed", people=[xian], dynasties=["tang"],
    body="先看人物位置\n\n陕西历史博物馆所藏壁画原在章怀太子墓墓道东壁。画面六人前后站列，前三人持笏、穿朝服，馆方辨为鸿胪寺官员。其余三人与前列人物在服饰和形态上有别。\n\n一幅画的几种读法\n\n根据所绘服饰、位置和墓葬礼仪，有学者将场景解释为接待来宾，也有人联系葬礼中的吊唁。人物的具体身份仍有争论，不能由冠服就断定来自哪个政权。\n\n把画与太子的生平分开\n\n李贤675年受立，后被废、死于巴州，神龙初归葬乾陵一带，睿宗时获追赠。壁画属于身后墓葬的绘饰，能够研究葬仪、服饰和人物图像，画中所描绘的情形不足以证明他在世时亲自接见过画中来客。",
    note="陈列所见为墓道东壁画，读图时可同时参考博物馆编目和礼制研究。", sources=evidence("mural mural_study sons"))

def add_roles(eid, roles, keys):
    event = events[eid]
    event["people"] = unique(event["people"] + list(roles))
    event["peopleRoles"].update(roles)
    event["sources"] = unique(event["sources"] + evidence(keys))

add_roles("v43t_taizong_goguryeo", {xue: "以士卒身份随太宗征辽"}, "xue")
add_roles("v43t_goguryeo_fall", {renwen: "率新罗军与李勣所部会合", xue: "参与高宗朝辽东战事"}, "silla44 xue")
add_roles("v229_andong", {xue: "战后检校安东都护"}, "xue")

chapters = {
    xue: [
        ("从辽东军中起家", "薛仁贵名礼，仁贵是字。《旧唐书》记他在贞观年间应募赴辽东，战后获任游击将军并入宫宿卫。本传的战场描写带有突出个人勇武的写法，升任的官职和随军的年代可以与太宗朝纪传对读。", "xue", "@v43t_taizong_goguryeo", [gao, "t_taizong"]),
        ("再次东征时面对不同局势", "太宗撤离高句丽后，平壤仍在高句丽王廷手中。高宗再征时，渊男生与高句丽掌权者反目，派人向唐求援。《通鉴》记薛仁贵在金山一带作战，随后与渊男生所部合军。地方军政关系的变化，可以从双方会合读到。", "xue t201 east", "@v229_namsaeng @v43t_goguryeo_fall", ["t_yeonnamsaeng", "t_lishiji"]),
        ("安东的职务", "平壤陷落后，薛仁贵受命检校安东都护，驻守平壤。朝廷在原有地方城邑设官，任用部分当地首领，也在次年强迁数万户。迁徙户数在编年与本纪不一。这是唐廷的命令及其辖下发生的社会变动，无法由一位将领的本传还原每户经历。", "xue gaoben t201 east", "@v229_andong resettle", [gao]),
        ("大非川与归责", "670年唐廷遣薛仁贵、阿史那道真、郭待封西征，输送军粮和辎重受阻，在大非川败于论钦陵所部。唐史强调主副将失和，战后却是三人都经查问、免死除名。传记中对人物的褒贬和能够核实的处分，可以分别阅读。", "xue t201 gaoben tibet", "dufeichuan tuyuhun", [gao]),
        ("给新罗写信的将领", "《三国史记》保存薛仁贵致书与文武王复书。唐方责问新罗的军事行动，新罗则叙述出兵、运粮的经过和自己对百济故地的主张。书信说明争端怎样被当事者解释，其中对前约的复述仍是外交立场。", "silla7 t202", "letter king_order", [kim]),
        ("伎伐浦记载的边界", "新罗本纪把676年冬的伎伐浦水战系于将领施得与薛仁贵，称新罗初败，随后又取胜。薛仁贵唐史本传没有逐一叙述这些交手，所记官职也有间断。因此可以并列本纪与列传各自记录的内容，避免把一方报捷当成双方一致的结果。", "silla7 xue", "gibeolpo move_seats", [kim]),
    ],
    an: [
        ("平壤陷落后仍有人组织抵抗", "668年唐、新罗攻入平壤，高藏被俘。旧政权的军队与居民并未同时散尽。有人被迁往唐内地，有人留在当地，也有人重新聚集。新罗本纪记牟岑召集遗民、奉安胜为君，他的活动由这一支人群的选择进入史料。", "silla6 t201 east", "@v43t_goguryeo_fall resettle an_seung", [kim]),
        ("安胜的王族身份有几种说法", "新罗册文把安胜称为高句丽的王族正嗣。《资治通鉴》另记牟岑拥立高藏外孙安舜，并叙两人随后发生冲突。诸书记载连姓名和亲属关系都不能完全相合，现据新罗本纪称安胜，也保留其他说法；没有给他补定一位父亲。", "silla6 t201", "an_seung", [kim]),
        ("金马渚是新罗安排的居地", "安胜方面使者向新罗说明，希望恢复高句丽的宗庙祭祀，并为新罗屏障。文武王安排他们在金马渚居住，给予粮食和物品。册书中的称王与实际居地应一起看：他们在新罗境内另有据点，平壤仍由唐所置安东都护府驻守。", "silla6 t201", "an_seung @v229_andong", [kim, xue]),
        ("高句丽王与报德王", "《三国史记》先记670年册安胜为高句丽王。到文武王十四年即674年，又记封他为报德王。修史者还特意留下疑问，所谓报德究竟是封号还是地名。可以确认两条册封各有日期，新封号的含义仍有解释空间。", "silla6 silla7", "an_seung bodeok", [kim]),
        ("收纳遗民成为两国争端", "唐系编年把新罗接纳高句丽遗民与占据百济故地并列，解释高宗何以发兵并另授新罗王号。文武王的复书则着重陈述此前承担的军事和馈运。安胜的处境因此牵涉两国对旧盟约、土地和人口的不同要求。", "t202 silla7", "letter king_order", [kim, renwen]),
        ("内徙与南奔是不同去向", "安胜一支进入新罗，另一些高句丽民户则被唐廷强迁江淮以南或山南等地。还有贫弱者被留在安东。官府记录和外交册文各自关注不同人群，留下的数字与身份并不齐全。将它们并读，可以看见平壤失守后的几种不同处境。", "silla6 t201 east", "resettle an_seung move_seats", [kim, gao]),
    ],
    renwen: [
        ("往来两国的王子", "金仁问是金春秋的第二子、金法敏之弟。新罗本传记他奉命至长安宿卫，受唐官，又曾回新罗任地方官。宿卫既是他在唐任职的方式，也提供了直接交涉的机会。本传记他七次入唐，不能把这些往返当作连续的一次外任。", "silla44 east", "@v229_baekje_fall king_order", [kim, gao]),
        ("渡海之前与唐廷议路", "新罗本传记唐高宗向金仁问问进军百济的路径。金仁问后来获得随苏定方渡海的差遣，两人在德物岛与新罗方面接应。读这一段可同苏定方列传和新罗本纪对照，看到唐廷任命、海路接应与新罗军的行动。", "silla44 east", "@v229_baekje_fall", [gao, "t_sudingfang"]),
        ("平壤方向曾经送粮", "660年百济王都陷落后，两国仍在半岛北部调兵。金仁问本传记他与留镇的刘仁愿调粮支援围攻平壤的唐军，苏定方仍因大雪等因素撤围。粮食抵达过部分军中，未能改变整场围城的结局。", "silla44 silla6 east", "@v229_siege @v229_withdraw", [kim, "t_sudingfang"]),
        ("668年实际负责带哪些人", "金法敏向北推进后，令金仁问等先行带兵与李勣会合。新罗本纪随后记围攻平壤及新罗评赏军功。金仁问同时有唐授职衔和新罗本国的官位，沿两种纪年可以查到他在军中与两朝宫廷的不同职务。", "silla6 silla44 t201", "@v43t_goguryeo_fall @v229_andong", [kim, "t_lishiji"]),
        ("受新罗王号以后又折返", "674年，唐高宗削金法敏官爵，准备改派金仁问为新罗王。新罗遣使后，唐恢复金法敏官爵，金仁问未至新罗即折返，改封临海郡公。《三国史记》和《通鉴》均有这一过程的记录。唐诏中的王号没有成为新罗王位的交接。", "silla7 silla44 t202", "king_order chiljung", [kim, gao, liu]),
        ("会盟与战争之间仍有人往来", "金仁问曾参与熊津交涉，也在唐罗再度交战时一度被卷入换王命令。使臣出使、让步复爵和各军继续交手可以出现在同一年。后来他仍在唐任军职，病逝于唐都。新罗本传记唐廷遣使护送棺柩，新罗又给他追赠本国官号。从两边的处置仍可看出他与两国的关系。", "silla6 silla7 silla44 t202", "@v229_oath king_order chiljung maeso", [kim, liu]),
    ],
    xian: [
        ("从潞王到雍王", "李贤是唐高宗第六子，史书记他幼时先封潞王，后来转封沛王、雍王，曾改名李德，674年又恢复李贤之名。早年职衔多次迁转，应分别核对册封和实际任事。他进入东宫是在兄长李弘去世之后。", "sons t202 gaoben", "xian_heir hong_death", [gao, hong]),
        ("675年六月受立", "四月李弘卒于合璧宫，朝廷追谥孝敬皇帝。六月，雍王李贤才受立为皇太子。前一位太子的追谥与后一位太子的册立都有明确记载；按帝序阅读时，两人都未正式即皇帝位。", "sons gaoben t202", "hong_death xian_heir", [gao, hong]),
        ("监国如何留下记录", "李贤受立后曾奉命监国。676年高宗手敕称许他留意政务、审理刑狱，赏赐物品。敕文反映朝廷对太子任事的期望，也记录过一次具体奖赏。李弘在663年每五日于光顺门听奏，则属于另一位太子的履历。", "sons gaoben", "xian_heir @v229_taizi", [gao, hong]),
        ("东宫共同整理《后汉书》", "李贤召集张大安、刘讷言等学者，为范晔《后汉书》作注并表奏，朝廷下令将书存入秘阁。署于太子名下的注释由多人参与。范晔正文和唐人注释出于不同时期，今本应留心区分。传内列出的作者有太子左庶子、太子洗马，也有地方官和学士，便于看出这次注书怎样组织。", "sons", "xian_heir", [gao]),
        ("被废、外迁与身后追赠", "传记记朝廷在东宫查案后于680年废李贤为庶人，后来将他迁至巴州。高宗去世后，丘神勣到巴州，李贤被迫自杀。神龙初朝廷将其归葬乾陵，睿宗时恢复太子身后名号，谥章怀。传记中关于身世的宫中传言缺乏确证。", "sons t202", "xian_heir", [gao, wu]),
        ("从墓道看身后的礼仪", "陕西历史博物馆藏《客使图》原在章怀太子墓道东壁。画中有持笏的朝服人物和另外三位宾客形象。学界就人物身份、使节接待或丧礼场景有不同解读。它告诉读者李贤身后墓葬怎样布置礼仪图像，画中的人尚不能逐一落实为某次会见中的使节。", "mural mural_study sons", "xian_heir", [gao, wu]),
    ],
    gao: [
        ("从驻平壤到两府移治", "668年安东都护府初设在平壤，次年已有高句丽民户被强制迁往内地。唐、新罗交兵后，676年二月唐廷把安东移到辽东故城，又把熊津移到建安故城，并重新安置先前迁出的部分百济户。王都陷落、迁户和迁治各有日期，反映战后秩序一直在变化。", "t201 t202 gaoben", "@v229_andong resettle move_seats", [kim, xue]),
        ("东有新罗，西有吐蕃", "大非川失利后，吐谷浑内迁部众几度改变住地，最终以其部落置安乐州；几乎同时，安胜和他的追随者投奔新罗。两个边疆的局势各有成因，把各地迁居记载并读，可以看到军事结局怎样改变部众的住地和官府的安排。", "t201 t202 tibet silla6", "dufeichuan tuyuhun an_seung", [an, xue]),
    ],
    wu: [
        ("奏议里的赋役与母丧", "674年改号天后之后，武氏上呈十二事。建议涉及三辅给复、省工役、读《老子》、父在为母服齐衰三年及官员俸禄。诏书褒纳的记载可以核查，不能据此确定每条在各地落实了多少。", "wuben t202", "titles proposals silkworm", [gao]),
        ("题记里的助造者", "龙门石窟的大卢舍那像龛是高宗朝规模很大的造像工程。碑记留下武皇后672年助资与675年工程完毕等线索，还列参与营建者。她在供养题记中有明确角色，关于佛像照其容貌雕出的说法则缺少同等的证据。", "cave unesco", "patronage finish_cave", [gao]),
    ],
    hong: [
        ("合璧宫去世及恭陵", "《旧唐书》所录高宗诏书称李弘久病，解释追谥孝敬皇帝；《通鉴》又载时人怀疑天后下毒。两条材料的文体和用意不同，疑言不能当作证实死因的记录。李弘去世之后葬恭陵，李贤另受立为太子。", "sons gaoben t202", "hong_death xian_heir", [gao, wu, xian]),
    ],
    kim: [
        ("盟约各自怎样解释", "文武王答薛仁贵书时，回顾新罗曾助运粮、出兵、解围，并主张先前就战后土地已有承诺。《三国史记》保存这一份新罗说法。到674年唐削其官爵，双方争执由书记所见的旧盟解释发展到公开用兵与改授王号。", "silla7 t202", "letter king_order chiljung maeso", [gao, xue, renwen]),
    ],
    liu: [
        ("从熊津会盟到攻七重城", "刘仁轨曾组织唐、新罗在百济境内的协同行动，又参与熊津盟约。674年唐高宗派他出兵新罗，次年在七重城击败新罗军后返回。金法敏官爵随后复旧，双方仍有交手；旧盟约的参与者有了完全不同的差遣。", "liu silla7 t202", "@v229_oath king_order chiljung", [gao, kim, renwen]),
    ],
}

articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v230_" not in part["id"]]
    for number, (title, body, keys, related, figures) in enumerate(parts, 1):
        links = [event[1:] if event.startswith("@") else f"v230_{event}" for event in related.split()]
        article["sections"].append(dict(id=f"{pid}_v230_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=links, sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "总章至仪凤初"
associations = [
    (gao, xue, "先任安东都护、后遣西征的将领", "先后任其守平壤和对吐蕃用兵的唐帝", "平壤陷落后任安东，670年在大非川战败免死除名。", "xue gaoben t201"),
    (gao, an, "获新罗安置的高句丽遗民首领", "在位时与接纳遗民的新罗交战的唐帝", "唐的编年将新罗收纳遗民列为交战原因之一。", "t202 silla6 silla7"),
    (gao, renwen, "一度受命替代金法敏的新罗王子", "改授王号又恢复其兄官爵的唐帝", "674年授王号，次年金仁问中途折返。", "t202 silla7 silla44"),
    (gao, xian, "李弘去世后受立的皇太子", "册立并命其监国的父亲", "675年受立，676年获手诏嘉奖监国。", "sons t202"),
    (hong, xian, "在自己去世后受立的弟弟", "在自己之前担任太子的兄长", "675年四月李弘去世，六月雍王李贤继任皇太子。", "sons t202"),
    (kim, renwen, "长期往返唐与新罗的弟弟", "新罗文武王，金仁问的兄长", "曾共同对高句丽用兵，唐后来一度改授金仁问为新罗王。", "silla44 silla7"),
    (kim, an, "受其安置和册封的高句丽遗民首领", "安置在金马渚并授予王号的新罗王", "新罗于670年和674年两次给安胜封号。", "silla6 silla7"),
    (kim, xue, "曾来书交涉的唐将", "在复书中叙述新罗立场的文武王", "《三国史记》保留双方书信。", "silla7"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)
family = [(xian, gao, "father", "高宗第六子。"), (xian, wu, "mother", "高宗诸子传列为武皇后所生。")]
family_keys = {(origin, target, kind) for origin, target, kind, _ in family}
data["familyLinks"] = [row for row in data["familyLinks"]
                       if (row["from"], row["to"], row["kind"]) not in family_keys]
data["familyLinks"].extend(dict(kind=kind, note=note, sources=evidence("sons"),
                                **{"from": origin, "to": target})
                           for origin, target, kind, note in family)
context = next(row for row in data["reignContexts"] if row["person"] == gao)
context["events"] = unique(context["events"] + [f"v230_{key}" for key, *_ in rows])
context["people"] = unique(context["people"] + [xue, an, renwen, xian])
context["sources"] = unique(context["sources"] + evidence("t202 silla7 silla44 xue cave mural"))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(row for row in profile["sections"] if row["id"] == "tang-world")
addition = "观察唐朝和邻国的关系，也可从战后人的去向来读。669年唐廷强迁高句丽民户，另有遗民随安胜投向新罗。两国围绕百济故地与高句丽遗民发生冲突，安东和熊津的治所又各自改变。西边吐谷浑部众在大非川战后迁往灵州。地图上的府州名称会保留，但人口与实际驻地往往已经变化。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + evidence("t201 t202 silla6 silla7 tibet"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 204
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
