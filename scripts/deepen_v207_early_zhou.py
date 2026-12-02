#!/usr/bin/env python3
"""Connect early Zhou appointments, justice, military administration and material evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (206, 207)

wu, rui, di = "t_wuzetian", "t_ruizong", "t_direnjie"
wang, lai, li = "t_wangxiaojie", "t_laijunchen", "t_lizhaode"
wcs, xue, lou = "t_wuchengsi", "t_xuehuaiyi", "t_loushide"
record, cave = "v233_obj_yutian_record", "v233_obj_laolong_inscriptions"
refs = dict(t204="v232_t204", annals="v43t_jts6", heirs="v43t_jts7",
            wuclan="v232_wuclan", hall="v232_hall", unesco="v53ns_longmen")

def index(key, field="id"):
    return {row[field]: row for row in data[key]}

def put(key, records, identifier, **fields):
    if identifier not in records:
        records[identifier] = {("person" if key == "articles" else "id"): identifier}
        data[key].append(records[identifier])
    records[identifier].update(fields)

def unique(items):
    return list(dict.fromkeys(items))

def evidence(keys):
    return [refs[key] for key in keys.split()]

sources = index("sources")
for key, title, url, note in [
    ("t205", "《资治通鉴》卷二百五·唐纪二十一", "https://zh.wikisource.org/wiki/資治通鑑/卷205", "记狄仁杰案、安西四镇、李昭德进退及明堂火灾。"),
    ("wang", "《旧唐书》卷九十三·王孝杰传", "https://zh.wikisource.org/wiki/舊唐書/卷93", "载被俘与归周、安西用兵及后来被免官、复任。"),
    ("di", "《旧唐书》卷八十九·狄仁杰传", "https://zh.wikisource.org/wiki/舊唐書/卷89", "记狄仁杰先后任官、遭来俊臣构告、彭泽外任及复入朝廷。"),
    ("lai", "《旧唐书》卷一八六上·酷吏传", "https://zh.wikisource.org/wiki/舊唐書/卷186上", "记来俊臣、周兴等任职及案件，列传评价与案件事实需对读。"),
    ("li", "《旧唐书》卷八十七·李昭德传", "https://zh.wikisource.org/wiki/舊唐書/卷87", "记李昭德入相、神都工程及与武承嗣等的政争。"),
    ("western", "周伟洲｜《中国边疆史地研究》安西四镇考", "https://iqh.ruc.edu.cn/old/zglsdlyj/lsdl_lzjj/xqzmddlyj/30a946fdd4324fc28a90b2c625e1d092.htm", "比较不同纪年所列四镇名单、都护府驻地与军事建置。"),
    ("record", "中国人民大学博物馆｜校藏西域汉文文书研究", "https://museum.ruc.edu.cn/docs/2024-07/cab839bfa02f4c04aaaae7c9237e13ce.pdf#page=3", "孟宪实释读 GXW0106 的叠层、纪年和地名。"),
    ("cave", "《古代美术史研究》｜龙门石窟业道造像研究", "https://ygx.sxu.edu.cn/db/%E6%9C%9F%E5%88%8A/20260417/793%E9%BE%99%E9%97%A8%E7%9F%B3%E7%AA%9F%E2%80%9C%E4%B8%9A%E9%81%93%E2%80%9D%E9%80%A0%E5%83%8F%E4%B8%8E%E4%BD%9B%E6%95%99%E4%B8%AD%E5%9B%BD%E5%8C%96.pdf#page=3", "研究以老龙洞第669窟部分小龛题刻中的新字、称谓和造像形制辅助断代。"),
]:
    refs[key] = f"v233_{key}"
    put("sources", sources, refs[key], title=title, url=url, note=note)

people = index("people")
for pid, name, call, summary, note, keys in [
    (wang, "王孝杰", "武周将领，曾任武威军总管", "早年青海战败后被俘，归来后任将。692年与阿史那忠节复取安西四镇。", "同一人在青海、安西和契丹诸战中所受任务不同。", "wang t205 annals"),
    (lai, "来俊臣", "武周推事官员", "借告密和奉敕办案进入朝廷，审问周兴，并经手任知古、狄仁杰等案。697年被处死。", "列传中的轶事须与任官、案件处置及申辩记录分别对照。", "lai t204 t205"),
    (li, "李昭德", "曾任凤阁侍郎、检校内史", "武周初入相，参与神都营建与政务，建议解除武承嗣相职，后来遭贬。", "主持工程和参与相议是不同差遣。", "li t205 annals"),
]:
    put("people", people, pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="武周时期", temple="", reign="", sources=evidence(keys))

rows = [
    ("exam", 690, "载初元年二月", "文化", "武太后在洛城殿策试贡士",
     "《通鉴》记武太后在洛城殿向贡士策问，并把这次活动视作贡士殿试的开端。",
     "这是一次可查的宫中策试，发生在改国号以前。后世殿试成为固定制度还有发展过程。",
     {wu:"在殿中策试贡士", rui:"当时仍在唐帝位"}, "t204 annals", []),
    ("zhou_xing", 691, "天授二年正月至二月", "政治", "周兴被审，后获免死流徙",
     "周兴被告与丘神勣通谋，武则天命来俊臣审问。周兴本应处死，得免死流岭南，在途中被杀。",
     "《通鉴》保存了与此有关的轶事。可按编年查审问、流徙与途中身亡的先后。",
     {wu:"遣来俊臣审问并免周兴死罪", lai:"奉命审问周兴"}, "t204 lai", []),
    ("households", 691, "天授二年七月", "社会", "关内部分民户迁往洛阳",
     "《旧唐书》记朝廷从关内雍、同等州迁户以充实洛阳。洛阳当时称神都，迁户改变了两京之间的人口配置。",
     "记载以户计，量级出自史官叙述。具体迁入坊里和各户生计无法由这一条诏令复原。",
     {wu:"下令迁户入神都"}, "t204 annals", ["v228_obj_dingding"]),
    ("di_office", 691, "天授二年九月", "政治", "狄仁杰由洛州司马入相",
     "《旧唐书》记狄仁杰由洛州司马拜地官侍郎、同凤阁鸾台平章事，进入中央议政机构。",
     "这次任相早于他遭来俊臣构告。狄仁杰日后又被召回朝廷，应沿年份辨认几次进退。",
     {wu:"任狄仁杰为地官侍郎等职", di:"由洛州入相"}, "annals di", []),
    ("di_case", 692, "天授三年正月", "政治", "狄仁杰等被控谋反，复核后免死",
     "来俊臣指控任知古、狄仁杰等人谋反。案件经重新查问后，狄仁杰等免死。狄仁杰被贬为彭泽令，其他涉案人各有不同处置。",
     "狱中供词、家属呈递的申诉和最终处分分别见于记载。传记中的狱中情节需要与处分记录分读。",
     {wu:"复查案件并命外任等处分", di:"经复核免死，贬彭泽令", lai:"任推事官并经手此案"}, "t205 lai di annals", []),
    ("li_office", 692, "长寿元年秋", "政治", "武承嗣罢知政事，李昭德入相",
     "李昭德向武则天提出，武承嗣兼具亲王与宰相身份，权力过重。其后武承嗣改授特进并罢知政事，李昭德任凤阁侍郎并参议朝政。",
     "武承嗣仍有亲王爵位。官职、参与议政的任命与储位各有不同的法律政治含义。",
     {wu:"调整宰相任职", li:"提出意见并进入政事机构", wcs:"保留魏王爵，退出政事机构"}, "t205 li wuclan annals", []),
    ("four", 692, "长寿元年十月", "军事", "王孝杰等复取安西四镇",
     "周廷采纳西州都督唐休璟等的建议，派王孝杰与阿史那忠节作战，复取龟兹、于阗、疏勒、碎叶四镇，在龟兹设置安西都护府并派兵驻守。",
     "四镇名单随时期变化。这里采用692年编年所列的龟兹、于阗、疏勒、碎叶。后世所见含焉耆的组合须另按纪年查阅。",
     {wu:"遣军并恢复在龟兹的安西都护府", wang:"与阿史那忠节领军"}, "t205 wang annals western", [record]),
    ("rui_case", 693, "长寿二年", "政治", "皇嗣李旦遭告，武则天命停审",
     "有人告皇嗣李旦有异谋，来俊臣奉命查问其左右。《通鉴》记太常工人安金藏为皇嗣辩白，武则天随后命停止查问。",
     "李旦在这一时期保留皇嗣称号，亲近官员能否见他仍受限制。案中指控与最终停查均有记录。",
     {wu:"命查问，后来停止追查", rui:"以皇嗣身份遭告发", lai:"奉命查问皇嗣左右"}, "t205 heirs lai", []),
    ("copper", 694, "延载元年", "经济", "神都铸天枢，征集铜铁及民间农器",
     "武三思等请铸天枢，姚璹督办。《通鉴》记购置铜铁不足，又征集民间农具补足。",
     "这项大型工程牵涉材料采购和征取。史书未留下足以计算实际征收总量的完整簿册。",
     {wu:"在位时营造天枢"}, "t205 annals", []),
    ("li_demoted", 694, "延载元年秋", "政治", "李昭德被贬为南宾县尉",
     "李昭德在担任宰相、参与洛阳营建后遭章奏指斥，武则天下令将他外贬。其后他仍有新的任免。",
     "旧史记秋季处分。与697年他和来俊臣同日被杀的结局相隔数年。",
     {wu:"下令外贬李昭德", li:"从中枢贬为南宾县尉"}, "t205 li annals", []),
    ("fire", 695, "证圣元年正月", "文化", "天堂起火，明堂受灾",
     "洛阳宫城天堂起火，火势殃及明堂，朝廷下令重建。关于起火原因，《通鉴》叙事与其所载对外解释不同。",
     "688年第一座明堂建成，695年火灾，696年重建明堂完成。现存基址可以帮助理解建筑的位置和结构。",
     {wu:"火灾后下令重建", xue:"在史书关于火灾和重建的叙述中出现"}, "t205 annals hall wuclan", ["v232_obj_mingtang"]),
    ("tianshu", 695, "证圣元年四月", "文化", "神都天枢建成",
     "天枢立在端门外。旧史记柱体、顶饰及颂德铭题，并称武三思作颂、武则天题榜。",
     "天枢是独立的纪功工程。明堂与天堂在宫城另有建筑位置和营建过程。",
     {wu:"题写天枢榜名"}, "t205 annals", []),
    ("defeat", 696, "万岁登封元年三月", "军事", "王孝杰、娄师德在素罗汗山战败",
     "王孝杰、娄师德与吐蕃论钦陵等交战失利。王孝杰被免为庶人，娄师德贬任原州员外司马。",
     "此役与692年复取四镇相隔数年。两次战事的地点、对手与处置均须分别阅读。",
     {wu:"下令处分败将", wang:"在战败后被免官", lou:"在战败后被贬"}, "t205 wang annals", []),
    ("rebuild", 696, "万岁通天元年三月", "文化", "重建明堂完工，改称通天宫",
     "大火后重建的明堂完工，名通天宫，改元万岁通天。史书还记上部装饰后来发生变化。",
     "这里所说的是重建后的一座明堂。万象神宫是先期宫城明堂的称号，两个名称对应不同营建阶段。",
     {wu:"在位时完成明堂重建"}, "t205 annals hall", ["v232_obj_mingtang"]),
]
events = index("events")
ids = {"four": "v43t_four_garrisons"}
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    eid = ids.setdefault(key, f"v233_{key}")
    put("events", events, eid, sortYear=year, year=f"{date}（{year}）", title=title,
        body=body, impact=impact, kind="历史事件", category=category, people=list(roles),
        peopleRoles=roles, sources=evidence(keys), objects=objects)

objects = index("objects")
put("objects", objects, record, title="于阗汉文文书《事目历》", subtitle="叠层纸文上的武周纪年与于阗地名",
    symbol="doc.text", people=[], dynasties=["tang"],
    body="先看文书怎样保存\n\n中国人民大学所藏 GXW0106 含两层相叠的文字。研究在第二层辨出延载二年腊月，并识读坎城等地名。纪年和地名一起提供断代、辨地的线索。\n\n官府名号与当地文书\n\n于阗是692年编年所列安西四镇之一。这件约695年的文书来自另一类材料，可用于阅读战事之后的地区行政与用字。文书上可辨认的日期有助于讨论武周年号如何见于西域。\n\n从残片能读到多少\n\n叠层文字与残缺使不少字难以识读。读者可以按馆藏编号对照研究者的释读，分别留意抄写的原文和研究者推断的年代、地点。",
    note="其编号为 GXW0106。残片的纪年晚于692年复取四镇。", sources=evidence("record t205 western"))
put("objects", objects, cave, title="龙门老龙洞龛题", subtitle="第669窟小龛所见的武周新字",
    symbol="building.columns", people=[], dynasties=["tang"],
    body="小龛与较大的洞窟\n\n老龙洞是龙门石窟第669窟。研究者记录第12、164号下方龛题刻中的武周新字，将其作为判断这些龛雕凿年代的线索之一。一个洞窟可包含先后不同时段追加的龛像。\n\n从图像旁边辨读文字\n\n题刻、龛形及像的姿态提供不同信息。题记若留有捐施人、官号或纪年，须同字形和相关历史记录核对。书写用字与造像风格的流传周期也可能不一。\n\n从宫廷命令走向具体实物\n\n史籍记武太后临朝期间颁新字。石刻显示部分新字进入洛阳宗教造像，仍需按单龛证据判断雕成年代。",
    note="此条针对第669窟部分小龛，年代范围不及整个洞窟。", sources=evidence("cave t204 unesco"))
chars = events["v232_characters"]
chars["objects"] = unique(chars["objects"] + [cave])
chars["sources"] = unique(chars["sources"] + evidence("cave"))

chapters = {
    wang: [
        ("从青海兵败到被俘", "高宗时，王孝杰随刘审礼在青海与吐蕃交战，唐军失利，两人被俘。刘审礼后来病卒，王孝杰却得以生还。《通鉴》所记吐蕃赞普如何待他有传记叙事色彩，归来后再次领军及具体任命可另用本纪核对。", "wang t205", "@v231_qinghai four", [wu]),
        ("西州都督先有奏议", "692年，西州都督唐休璟主张再取龟兹、于阗、疏勒、碎叶，周廷遣王孝杰、阿史那忠节出兵。建议出自地方官，派兵由中央决定，战后又改置安西都护府。几道程序各有责任人，不能都归于领军将领个人。", "wang t205 annals western", "four", [wu]),
        ("哪四个地方叫安西四镇", "《通鉴》把692年的四镇记为龟兹、于阗、疏勒、碎叶，安西都护府设置在龟兹。不同朝段出现过含焉耆的名单。看到四镇一词，应先看年份和所用文献，避免把另一期驻守范围套到王孝杰此役。", "t205 western annals", "four", [wu]),
        ("驻军之后仍要处理政事", "在龟兹设官和派兵驻守只是战后行政安排的一部分。于阗的汉文残片留下约695年的纪年和坎城等地名，提供观察地方书写的另一种材料。它有自己的成文时间和用途，无法由纸上字迹还原王孝杰的行军。将文书与编年按证据类型并读，可以同时辨认地方行政语言和中央对驻军的安排。", "record t205 western", "four", [wu]),
        ("从武威军总管到参与议政", "战后王孝杰仍在西北领军，694年受任夏官尚书、同凤阁鸾台三品。夏官尚书是武周官名，同凤阁鸾台三品是参与政事的任命。他的军职与相职可以同时出现，读纪年时需要把两种职责各自识别。", "wang annals t205", "four defeat", [wu, li]),
        ("素罗汗山失利后又有任命", "696年，他和娄师德在素罗汗山败于吐蕃，朝廷免其官职。后来又奉命出兵契丹。传记记其在后一场战事中身亡。西域胜利、吐蕃战败和契丹战场的结局发生在不同年份，不能只以一种胜负概括其军中经历。", "wang t205 annals", "four defeat", [lou, wu]),
    ],
    lai: [
        ("奉命推事的官员", "来俊臣属于武周初期因告密和办理案件而升迁的人。《旧唐书》把他列入酷吏传。这个分类包含修史者的评价。具体任职、受谁差遣和涉哪些案件，需要分别从本纪、列传与编年记录中核查。", "lai t204 t205", "zhou_xing di_case", [wu, di]),
        ("周兴的指控与处分", "691年武则天命来俊臣审问周兴，案由涉及丘神勣。《通鉴》还附有常被转述的审狱轶事。可以按日期核对审讯、免死、流徙和周兴在途中被杀。史书的戏剧化对话与公开处分未必具有同一证据分量。", "t204 lai", "zhou_xing", [wu]),
        ("狄仁杰等案牵涉多人", "被告包括任知古、狄仁杰及其他官员。史书记录了审讯中取得的供词，也记后来出现的申诉。武则天重新查问后，被告免死并分别贬谪外任或流放。把初次认罪和后来复核放在同一条时间线上，才能理解案情变化。", "t205 di lai annals", "di_case", [wu, di]),
        ("案件如何被重新打开", "《通鉴》与狄仁杰本传都记亲属取得狱中申诉并上呈。古籍也有他人当面质疑审讯程序的叙述。诉状、供词、推事官上报和皇帝裁定属于几个不同的文书环节。现存材料无法逐份补齐相关案卷。任知古被贬江夏，狄仁杰被贬彭泽，两人的结局也应分别追查。", "t205 di lai", "di_case", [wu, di]),
        ("查问皇嗣李旦身边的人", "有人告皇嗣另有图谋时，来俊臣奉命查问李旦身边的人。《通鉴》记太常工人安金藏出面辩白，武则天后来令停查。皇嗣有宫廷名位，平常接触朝臣却受到限制。这是理解案中当事人处境的另一条线索。", "t205 lai heirs", "rui_case", [rui, wu]),
        ("与李昭德同日获罪", "来俊臣后来被处死。史书同时记李昭德被杀，二人案件与此前担任的差遣有不同背景。同日处死可以据纪年核查，并不意味着两人同案承担相同责任。判断列传如何褒贬，须先看他们在此前政治与狱案中的不同角色。", "lai li annals", "li_demoted @v43t_lai_executed", [wu, li]),
    ],
    li: [
        ("在神都任职的宰臣", "李昭德先在夏官等官署任职，692年任凤阁侍郎并参加政事。《旧唐书》与《通鉴》记录其官职先后。称他为宰相可以说明参与中央议政的身份，也要以实际官称、是否知政事以及其他差遣来查各阶段的职权。", "li t205 annals", "li_office", [wu, wcs]),
        ("提出亲王兼任宰相的问题", "李昭德向武则天提出武承嗣既是皇室近亲和亲王，又参与朝廷最高决策。武承嗣随后退出相职，仍有魏王爵。异议针对授予哪些实权，和主张剥夺家族身份或在同一年另立太子是不同的事情。", "li t205 annals wuclan", "li_office rui_case", [wu, wcs, rui]),
        ("城门与桥梁也在他的履历里", "列传记李昭德参与修门与治桥。洛河冲刷会影响桥基与城市交通，史书将调整安置和修护办法记入他的政绩。《通鉴》另记神都外城营建。城墙、门址与桥梁需要按各自工程记录阅读，不能一概归给某次修筑。在洛阳遗址读到桥与城门时，还要留意早先隋代和唐初的营建层次。", "li t205", "li_office tianshu", [wu]),
        ("面对呈进所谓祥瑞的人", "编年记李昭德曾质疑呈进刻纹石块的人，列传也记他对其他祥瑞奏报提出不同看法。朝廷收到的呈报可以知道当时哪些主张获人利用。至于材料本身怎样取得、为何刻划，仍要回到记录中所列的人和行政流程。", "li t205", "@v232_stone li_office", [wcs, wu]),
        ("从主持政务到外贬", "694年李昭德遭章奏指责，朝廷贬为南宾县尉。此前他参与神都工程和数年朝政，并曾对推事官的做法提出异议。正式外贬有明确记载，但不同文献给出的性格评价和对他被贬的解释并不全相同。", "li t205 annals", "li_office li_demoted", [wu, lai]),
        ("两次处分与身后评价", "外贬后李昭德尚有新的任免。697年他与来俊臣同日被处死，旧史分别叙写二人的案件。后人对李昭德的议论多涉及他同武承嗣的争执、神都工程或对审讯的异议。阅读时可先以官职变动和案情为线索，再看人物评价。", "li lai annals", "li_demoted @v43t_lai_executed", [wu, lai, wcs]),
    ],
    di: [
        ("692年的供词、申诉和处分", "狄仁杰与任知古等遭来俊臣告发。史书留下了被告承认反罪、亲属帮助申诉和武则天重新查问的记载。案件复核后，他免死但贬为彭泽令。承罪与最终处分有不同记录，后一结果也不能与他后来再入朝任相合在一个年份。", "di lai t205 annals", "di_office di_case", [wu, lai]),
    ],
    wu: [
        ("神都迁户与地方文书", "天授二年朝廷从关内迁户入神都。数年后，于阗汉文残片留下武周年号和当地地名。两种材料分别记录人口政策和实际书写，空间也不同。沿迁户、神都营建和西域设官的事件，可以追问中央命令在不同地方留下了怎样的记录。", "t204 annals t205 record", "households four copper", [wang, li]),
        ("第一座明堂、火灾和通天宫", "688年宫城明堂完工。695年天堂起火并波及明堂，次年重建完成。天枢则是在端门外另立的铜铁纪功建筑，曾涉及征集民间农具。把几项工程按年月和位置分开，才能将遗址、礼仪和有关物料的记载各自对应。", "t205 annals hall", "copper tianshu fire rebuild", [xue, li]),
    ],
    rui: [
        ("皇嗣身边的人何时遭讯问", "693年有人告李旦有异谋。此时李旦为皇嗣，来俊臣审问的是他身边的人。旧史记安金藏辩白之后朝廷停止推问。保有皇嗣称号和能够自由出入、参与政务是不同的事情，应按具体记载辨认。", "t205 heirs lai", "rui_case", [wu, lai]),
    ],
    lou: [
        ("素罗汗山的战后任免", "696年娄师德随王孝杰与吐蕃作战失利，随后贬原州员外司马。早年赴赤岭交涉、后来负责营田以及此次参与西线作战相隔多年。史书对其性情有不少故事，官职与处分可按编年独立核对。", "t205 wang", "defeat", [wu, wang]),
    ],
}
articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v233_" not in part["id"]]
    for number, (title, body, keys, related, figures) in enumerate(parts, 1):
        links = [event[1:] if event.startswith("@") else ids[event] for event in related.split()]
        article["sections"].append(dict(id=f"{pid}_v233_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=links, sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "武周初年至万岁通天"
associations = [
    (wu, wang, "复取四镇的武周将领", "命其出兵四镇的武周皇帝", "692年出任武威军总管，后兼任政职。", "t205 wang annals"),
    (wu, lai, "奉命推事的官员", "派他讯问周兴等人的武周皇帝", "经手周兴、狄仁杰等案，后获罪。", "t204 t205 lai"),
    (wu, li, "入相并参与神都营建的朝臣", "擢其入相又下令外贬的武周皇帝", "692年入相，694年外贬。", "li t205 annals"),
    (lai, di, "被他以谋反告发的官员", "曾办其案的推事官", "狄仁杰等经复核免死，随后分地外放。", "t205 lai di"),
    (li, wcs, "因他奏议退出相职的魏王", "主张解除其相职的朝臣", "武承嗣罢知政事，仍保有王爵。", "li t205 wuclan"),
    (wang, lou, "同在素罗汗山作战的官员", "与其同赴素罗汗山的武周将领", "696年败后两人受到不同处分。", "t205 wang"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)
ctx = next(row for row in data["reignContexts"] if row["person"] == wu)
ctx["events"] = unique(ctx["events"] + [ids[key] for key, *_ in rows if key != "exam"])
ctx["people"] = unique(ctx["people"] + [wang, lai, li])
ctx["sources"] = unique(ctx["sources"] + evidence("t205 wang li lai di western record"))
rui_ctx = next(row for row in data["reignContexts"] if row["person"] == rui)
rui_ctx["events"] = unique(rui_ctx["events"] + [ids["exam"]])
rui_ctx["sources"] = unique(rui_ctx["sources"] + evidence("t204"))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(row for row in profile["sections"] if row["id"] == "tang-wuzhou")
addition = "武周初年可分读神都、法司与西域。关内民户迁入神都，天枢营建又牵涉铜铁征集。狄仁杰等案经过复核，仍有人被贬外任。692年复取四镇后安西治龟兹，于阗所留汉文文书则说明当地材料有自己的年代和用途。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section.get("sources", []) + evidence("annals t204 t205 record western"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 207
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
