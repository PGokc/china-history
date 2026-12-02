#!/usr/bin/env python3
"""Trace the relief of Fengtian, amnesty and return to Changan."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (237, 238)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "people", "events", "objects", "articles", "reignContexts")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        field = "person" if table == "articles" else "id"
        row = {field: identifier}
        data[table].append(row)
        tables[table][identifier] = row
    tables[table][identifier].update(fields)
    return tables[table][identifier]


def extend(row, field, values):
    row[field] = list(dict.fromkeys(row.get(field, []) + values))


def eid(key):
    return key[1:] if key.startswith("@") else "v264_" + key


refs = dict(de="v43t_jts12", t228="v263_t228", t229="v263_t229", hun="v263_hun",
            lu="v263_lu", zhi="v263_zhi", wang="v263_wang", ci="v260_ci", huaixi="v262_huaixi",
            calendar="v263_calendar")
for key, title, url, note in [
    ("t230", "《资治通鉴》卷二百三十", "https://zh.wikisource.org/zh-hans/資治通鑑/卷230",
     "载兴元初年李怀光与李晟的分军，德宗移驻梁州和关中诸军部署。"),
    ("t231", "《资治通鉴》卷二百三十一", "https://zh.wikisource.org/zh-hans/資治通鑑/卷231",
     "载贝州之战、李晟收复京城、朱泚败走，以及德宗还京与河中交涉。"),
    ("sheng", "《旧唐书》卷一百三十三·李晟传", "https://zh.wikisource.org/zh-hans/舊唐書/卷133",
     "载从军、统领神策军、回关中、收复并安定长安等经历。"),
    ("huai", "《旧唐书》卷一百二十一·李怀光传", "https://zh.wikisource.org/zh-hans/舊唐書/卷121#李怀光",
     "载朔方军经历、援奉天、与朝廷决裂并据河中。"),
    ("bao", "《旧唐书》卷一百三十二·李抱真传", "https://zh.wikisource.org/zh-hans/舊唐書/卷132#李抱真",
     "载泽潞备兵、与诸军讨魏博以及同王武俊合兵拒朱滔。"),
    ("han", "《旧唐书》卷一百四十四·韩游瑰等传", "https://zh.wikisource.org/zh-hans/舊唐書/卷144",
     "同卷记韩游瑰、戴休颜、尚可孤和李元谅等关中诸军将领。"),
    ("jiang", "《旧唐书》卷一百三十八·姜公辅传", "https://zh.wikisource.org/zh-hans/舊唐書/卷138#姜公辅",
     "载姜公辅的应举与任官、随驾奉天、入相及唐安公主葬礼争议。"),
    ("jiang_new", "《新唐书》卷一百五十二·姜公辅传", "https://zh.wikisource.org/zh-hans/新唐書/卷152#姜公辅",
     "称姜公辅为爱州日南人，记其随德宗至奉天和后来去相。"),
    ("amnesty", "陆贽《奉天改元大赦制》", "https://zh.wikisource.org/zh-hans/奉天改元大赦制",
     "《全唐文》所收制文，列皇帝引咎、各镇处置、罢征与将士奖赏。"),
    ("treasury", "陆贽《奉天请罢琼林大盈二库状》", "https://zh.wikisource.org/wiki/奉天請罷瓊林大盈二庫狀",
     "奉天解围后，陆贽针对行宫别列二库名称，就财物应归有司和应先赏将士提出意见。"),
    ("dispatch", "于公异《收复京城奏捷露布》", "https://zh.wikisource.org/wiki/收復京城奏捷露布",
     "《全唐文》收录的奏捷文书，可与李晟本传和《通鉴》所记交战、留守、还京对读。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


de, hun, lu, zhi, ci, xi = "t_dezong", "t_hunjian", "t_luqi", "t_luzhi", "t_zhuci", "t_lixilie"
tao, wang, yue, na, ma = "t_zhutao", "t_wangwujun", "t_tianyue", "t_lina", "t_masui"
mian, hanhuang, guo, li, zhang = "t_limian", "t_hanhuang", "t_guoziyi", "t_libi", "t_zhangxiaozhong"
sheng, huai, bao, han, jiang = "t_lisheng", "t_lihuaiguang", "t_libaozhen", "t_hanyougui", "t_jianggongfu"

new = [
    (sheng, "李晟", "由神策行营将领到主持收复长安",
     "代宗末年由边军入宿卫，建中时参与临洺与河北战事。泾原兵变后回关中，移军东渭桥，784年与各路唐军收复长安。",
     "晟读 shèng。他在东渭桥整军和攻入宫苑，与浑瑊等在咸阳的作战同属收复过程。", "sheng t229 t230 t231"),
    (huai, "李怀光", "朔方军帅，先解奉天之围，后与唐廷决裂",
     "曾从郭子仪在朔方军任职，德宗朝领邠宁、朔方等军。783年在醴泉破朱泚兵，次年夺邻军兵马，继而退据河中。",
     "解围、拒绝再进兵和退据河中分属几个阶段。河中即以蒲州为中心一带。", "huai t229 t230 t231"),
    (bao, "李抱真", "领昭义军，先破魏博，后与王武俊拒朱滔",
     "曾在泽潞主持地方军务，任昭义节度使后参加临洺与洹水战事。兴元元年与王武俊合兵，于贝州附近击退朱滔。",
     "李抱真与李抱玉为同族，《旧唐书》分立两传。", "bao t229 t231"),
    (han, "韩游瑰", "邠宁军将领，守奉天，后领邠宁",
     "泾原兵变后率兵赴奉天，与浑瑊共同守城。李怀光与唐廷决裂时拒绝响应，回邠州接掌军务，参与收复关中。",
     "瑰读 guī。《旧唐书》用韩游瑰；部分地方文献有异写。", "han t228 t230 t231"),
    (jiang, "姜公辅", "由翰林学士入相，参与奉天和梁州行在政务",
     "进士出身。783年随德宗出奔，主张及早布置奉天守备。入相后因唐安公主治丧议与德宗争论，后来去相。",
     "《旧唐书》未明载籍贯，《新唐书》记为爱州日南人。唐代爱州在今越南北中部。", "jiang jiang_new t228 t230"),
]
for pid, name, call, summary, note, keys in new:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="唐德宗建中至兴元年间", temple="", reign="", sources=evidence(keys))

amnesty, treasury, dispatch = (eid(k) for k in ("obj_amnesty", "obj_treasury", "obj_dispatch"))
for oid, title, subtitle, people, body, note, keys in [
    (amnesty, "《奉天改元大赦制》", "一份诏令怎样停战、罢税和争取军镇", [de, zhi, wang, yue, na, ci],
     "皇帝承认了什么\n\n德宗在奉天改元时，承认朝廷用兵、远距离调粮及征发使许多家庭离散、田地荒芜。他又下令奏报不再使用加上的尊号。制书以皇帝口吻颁下，陆贽本传与编年史记他参与议定改元、用语和赦书事条。\n\n哪些人可以归顺\n\n诏令表示对李希烈、田悦、王武俊、李纳及所管将吏仍按旧例处置。朱滔如能归顺，也可重新接纳。朱泚本人不在赦列，但被其裹挟的人如能在唐军到长安前归还原军原籍，可以从赦。\n\n军镇作了哪些选择\n\n田悦、王武俊、李纳陆续撤去王号、向朝廷请命。李希烈却自称楚帝；朱滔仍继续南下。赦文规定停罢间架、除陌等征项，也承诺奖励奉天及收京将士。它提供了和解条件，落实仍取决于各方行动。",
     "据《全唐文》所收制文，并参照《资治通鉴》兴元元年正月条。", "amnesty t229 de zhi"),
    (treasury, "陆贽《奉天请罢琼林大盈二库状》", "解围以后，贡物应该先给谁", [de, zhi, hun],
     "两个库与此前的争论\n\n琼林、大盈是宫中内库的名称。泾原军在长安起事时就提到库中金帛。陆贽认为，地方所献与正常财赋分开收贮，会让军人与百姓觉得朝廷把可用财物留给宫中。\n\n陆贽看到了什么\n\n奉天解围，诸道贡物陆续抵达。陆贽在行宫看到两库榜名，担心城中将士的伤病与奖赏尚未料理，珍物却先单独收存，于是请求撤掉两库，让财物交由有司办理。《通鉴》记德宗随即命人撤去库榜。\n\n一份奏议的两种证据\n\n它既记有将士受冻挨饿与贡物继至，也在向君主论证分配的次序。可同攻围、运输和实际赏赐的记载互参。",
     "据《全唐文》卷四百六十九所收奏状及《旧唐书·陆贽传》。", "treasury zhi t229 t228"),
    (dispatch, "于公异《收复京城奏捷露布》", "报捷时为什么要说明宫禁、宗庙与陵园", [sheng, de, hun],
     "露布是什么\n\n这里的露布是向行在报告胜利的军政文书。编年史记李晟使掌书记于公异作文，向梁州报告长安已经收复。\n\n奏文怎样描述恢复秩序\n\n文书强调宫禁肃清、拜谒陵园、宗庙陈设仍在。叙述的重点是向离京的皇帝报告都城及礼制中心已恢复指挥。\n\n与哪几件事对读\n\n可与五月入城和城中安抚、六月报捷、七月德宗返京三个节点比较。报捷文赞述功劳，军队如何分工、居民如何经历战斗，还需读编年和诸将传记。",
     "收复、报捷和还京是分开的时间点。", "dispatch t231 sheng"),
]:
    put("objects", oid, title=title, subtitle=subtitle, image=None, symbol="doc.text",
        people=people, dynasties=["tang"], body=body, note=note, sources=evidence(keys))

rows = [
    ("cloud_ladder", 783, "建中四年十一月15日（783）", "军事", "朱泚攻奉天东北，浑瑊等守住城防",
     "朱泚以攻具逼奉天东北角。浑瑊与侯仲庄等参与布防，军士在饥寒中交战。攻具陷住并被焚，围军一度退却。",
     "守住这次攻势后，城仍受围。李怀光在醴泉取胜是随后迫使围军撤离的关键。", {hun:"率军守城", ci:"进攻奉天", han:"参与布防", de:"在城中组织守备和赏募"}, "t229 de hun han calendar", []),
    ("fengtian_relief", 783, "建中四年十一月20日（783）", "军事", "李怀光破朱泚于醴泉，奉天解围",
     "李怀光率援兵赶到醴泉。部将张韶先将援军消息送进奉天。援军击败围军后，朱泚撤回长安。",
     "奉天解围与收复长安相隔数月。李怀光此时仍奉唐廷调度，朱泚退出奉天后仍据都城。", {huai:"在醴泉击败朱泚方面军队", hun:"守奉天待援", ci:"撤回长安", de:"在奉天获知援兵抵达"}, "t229 de huai hun calendar", []),
    ("jinshang_road", 783, "建中四年十一月（783）", "经济", "金商运路打通，奉天得到诸道贡赋",
     "奉天围解后，侍御史万俟著开通经金州、商州的运路。编年史记随后诸道贡赋陆续到达。",
     "物资到了行在还要在军用、赏军和宫中开支之间分配。陆贽见行宫另列二库，建议贡物归有司办理。", {de:"奉天解围后获诸道供给", zhi:"解围后请撤行宫二库"}, "t229 zhi treasury", [treasury]),
    ("refused_audience", 783, "建中四年十一月（783）", "政治", "德宗令李怀光径屯便桥，未在奉天召见",
     "解围后，卢杞建议让李怀光立即与李晟等谋取长安，德宗命其径赴便桥。李怀光认为自己解围有功，却近在咫尺未能面见德宗，心有不满。",
     "见与不见成为君臣关系变化的一项因素。此后还有军队给养、主帅权限及是否进兵等争执。", {huai:"解围后奉诏赴便桥", lu:"建议径赴前线", de:"令其赴便桥", sheng:"原定与李怀光协力取长安"}, "t229 de huai lu", []),
    ("bao_funds", 783, "建中四年十一月（783）", "经济", "长安被据，盐铁财物在江淮被截留",
     "盐铁使包佶原要把钱帛送京。淮南节度使陈少游截取钱帛及护送兵，包佶渡江至上元后，余部又被韩滉收去。",
     "京城失守使原有输纳路径失效，各地节度使也在加强自身储备。行在需要另外维持金商、武关等方向的运输。", {hanhuang:"收去包佶渡江后所余人手"}, "t229", []),
    ("lu_removed", 784, "建中四年十二月19日（784）", "政治", "李怀光上表指责，卢杞等三人被贬",
     "解围后李怀光屡疏指责用人和征敛。德宗贬卢杞为新州司马，白志贞、赵赞也分别被贬。",
     "李怀光仍未按期进取长安。此事发生在建中年号岁末，公元纪年已是784年。", {huai:"上表指责卢杞等", lu:"被贬为新州司马", de:"下令贬三人"}, "t229 de lu huai calendar", []),
    ("bian_lost", 784, "建中四年十二月27日（784）", "军事", "李希烈取汴州，李勉退往宋州",
     "李希烈攻汴州，史书载攻方征发民众输土木，筑垒围城。李勉久守未获外援，撤往宋州。李希烈占汴州。",
     "汴州关系东南转输。此时德宗仍在奉天，朝廷要同时应对朱泚据长安与李希烈扩张。", {xi:"攻取汴州", mian:"撤往宋州", de:"接到李勉请罪奏报"}, "t229 de huaixi calendar", []),
    ("@v43t_xingyuan", 784, "兴元元年正月1日（784）", "政治", "德宗在奉天改元赦天下",
     "德宗改元兴元，诏书承认用兵和征敛之失，开列将士奖赏、停罢若干临时征取及对各镇的处置。陆贽参与讨论赦书。",
     "诏书对朱泚本人及其所部有所区别，田悦、王武俊、李纳随后撤去王号。长安此时尚未收复。", {de:"在奉天颁赦改元", zhi:"参与拟议赦书", ci:"本人不在赦列"}, "amnesty t229 de zhi", [amnesty]),
    ("stop_extra", 784, "兴元元年正月1日（784）", "经济", "改元诏书停罢间架、除陌等征取",
     "赦令宣布停止间架税、除陌钱，并停罢竹、木、茶、漆与榷铁等类征取。",
     "此处记录的是制书明列的罢征项目。夏秋两税仍是另有规定的财赋制度，各地执行还要查具体材料。", {de:"在赦令中下罢征命令", zhi:"参与讨论赦书事条"}, "amnesty t229 de", [amnesty, "v263_obj_levies", "v262_obj_two_tax"]),
    ("remove_signs", 784, "兴元元年正月（784）", "经济", "陆贽请罢行宫二库，德宗下令撤榜",
     "诸道贡献送抵行宫后，有人将其收存在廊庑下，榜题琼林、大盈。陆贽上奏，认为应先奖赏困守奉天的将士。德宗命撤掉榜名。",
     "军粮供应、军功赏赐和宫中储藏都从有限财力中支取。奏议提出分配办法，编年史明确记下撤榜这一步。", {zhi:"就贡物和军赏上奏", de:"命去二库榜名"}, "t229 treasury zhi", [treasury]),
    ("king_titles", 784, "兴元元年正月（784）", "政治", "田悦、王武俊、李纳撤去王号",
     "三人见赦令后撤去王号，上表谢罪。唐廷确认或改变军镇职任，如授王武俊节制恒、冀、深、赵，授李纳为平卢节度使。",
     "撤号与授节可以同时看到。朱滔并未立即停止用兵，三镇的选择不同于李希烈继续扩张。", {wang:"撤赵王号，获任节度使", yue:"撤魏王号", na:"撤齐王号，获任平卢节度使", de:"按归顺情况另行授官", bao:"在军镇交涉中与王武俊接通"}, "t229 de wang bao", [amnesty]),
    ("chu", 784, "兴元元年正月（784）", "政治", "李希烈在汴州称楚帝",
     "《通鉴》记李希烈见赦后仍图扩张，称帝，国号大楚，改元武成，置百官。被拘的颜真卿拒绝为他解释即位仪节。",
     "此前称建兴王在建中岁末，称帝则在兴元初。可分别阅读两时的名号和所据州镇。", {xi:"称楚帝", "t_yanzhenqing":"被扣留，拒说明即位礼"}, "t229 de huaixi", []),
    ("east_bridge", 784, "兴元元年二月（784）", "军事", "陆贽协商分军，李晟移驻东渭桥",
     "李怀光与李晟合军后仍未举兵攻长安。两军对粮赐、节制和下一步行动意见不一。陆贽往营宣慰，再报请允李晟移兵东渭桥。",
     "军队分营使李晟暂时不受李怀光牵制。陆贽同时建议把李建徽、阳惠元两军调开，德宗起初暂缓。", {sheng:"移军东渭桥", huai:"掌大军，允李晟别行", zhi:"往返军营与行在协调", de:"准李晟移镇"}, "t230 de sheng huai zhi", []),
    ("li_split", 784, "兴元元年二月（784）", "军事", "李怀光夺两军，韩游瑰拒作内应",
     "李怀光夺李建徽、阳惠元军，阳惠元被追杀。李怀光先后致书奉天的韩游瑰要求响应，韩游瑰将书密奏德宗。",
     "李怀光虽受朔方等军旧部拥护，各将并不采取同一步调。奉天和邠宁的守军走向开始分化。", {huai:"夺两部兵马并要求韩游瑰响应", han:"将来书密奏德宗", de:"得知李怀光布置"}, "t230 de huai han", []),
    ("leave_fengtian", 784, "兴元元年二月26日（784）", "军事", "德宗离开奉天，命戴休颜守城",
     "李怀光派赵升鸾入奉天谋作内应。赵升鸾向浑瑊陈报，浑瑊与德宗商议移驻梁州。德宗离城，戴休颜留守。",
     "这是德宗第二次离开行在避兵。前一次从长安抵奉天，此次由奉天沿山路南行。", {de:"由奉天向梁州转移", hun:"将赵升鸾来报上闻", huai:"遣人入奉天谋内应"}, "t230 de huai hun calendar", []),
    ("grain_weibei", 784, "兴元元年二月至三月（784）", "经济", "东渭桥存粮用尽，李晟征集渭北刍粟",
     "编年史记东渭桥原有仓粟，此时此前所积已用于李怀光军。留在关中的李晟临时任命人员，督收渭北各县粮草，补充军中给养。",
     "行在南迁后，仍在关中作战的部队面对断粮。粮运和地方征收之间的衔接，直接关系军队能否留驻。", {sheng:"派员向渭北诸县督收军粮", huai:"所部先前领用东渭桥仓粟"}, "t230 sheng", []),
    ("tian_xu", 784, "兴元元年三月（784）", "政治", "田绪杀田悦，魏博再次更换主帅",
     "田悦撤去王号后接待朝廷使者孔巢父。田承嗣子田绪杀田悦及其亲属，一度掩饰杀人经过，随后获军中承认并请求主持军务。",
     "归顺消息刚传入魏博，军府内部又变。朱滔与昭义、恒冀两方均试图争取田绪。", {yue:"被田绪杀害", wang:"事后同李抱真商援魏博", bao:"与王武俊力图援魏", tao:"加紧向魏州施压"}, "t230 de wang bao", []),
    ("bin_jun", 784, "兴元元年三月（784）", "军事", "韩游瑰在邠州接掌军务",
     "韩游瑰自奉天返邠州。李怀光要求邠州将士和在当地的家属到泾阳会合。韩游瑰等杀支持出军的留后张昕，接下军府。",
     "李怀光依靠旧部，也要安排军眷随行。邠州没有随军转移，随后成为唐廷在关中的支点。", {han:"接掌邠州军府", huai:"要求邠州出兵并移军眷"}, "t230 de han", []),
    ("hezhong", 784, "兴元元年三月（784）", "军事", "李怀光离开关中，东退河中",
     "李怀光部众不愿听令进攻李晟。朱泚对李怀光的态度也转趋强硬。李怀光撤走，所部沿途抢掠，部分将领与士卒投奔李晟。",
     "李怀光退据河中后仍控制一定兵力。关中叛军的合力减弱，唐廷却仍要处理河中局势。", {huai:"自咸阳一带撤往河中", sheng:"接纳离开李怀光的部分官兵", ci:"对李怀光由联络转为要求臣从"}, "t230 de huai sheng", []),
    ("tangan", 784, "兴元元年三月（784）", "社会", "唐安公主在城固去世，行在议丧葬",
     "德宗长女唐安公主随行南迁，至城固去世。德宗想暂建砖塔安置，姜公辅主张行在从俭，待还京再归葬。陆贽为姜公辅进言辩护。",
     "争论涉及流亡途中怎样办皇室丧事、军费如何支用以及宰相应否进谏。姜公辅其后去相。", {de:"处理长女丧事", jiang:"进言从俭备归葬", zhi:"为其进谏理由作答"}, "t230 jiang jiang_new", []),
    ("liangzhou", 784, "兴元元年三月（784）", "社会", "德宗抵梁州，当地军民供应吃紧",
     "车驾经城固到梁州。编年史记山南户口和财赋早已减少，又要供应车驾与扈从，粮用更紧。严震劝德宗留在山南，以便声援关中。",
     "梁州是实际驻地，此时地名为梁州，其后以兴元为府名。留驻还是再入蜀牵涉行在供给，也牵涉与关中战场的距离。", {de:"驻跸梁州并议去留", zhi:"随行入山南", sheng:"留关中谋收长安"}, "t230 de", []),
    ("supply_rice", 784, "兴元元年五月（784）", "经济", "韩滉运米至渭桥，关中米价回落",
     "关中缺粮时，韩滉从东南运米供应李晟军。《通鉴》记护送船队抵渭桥后，关中米价显著回落。同月江淮缯帛也抵行在，德宗命先给将士。",
     "相邻月份内，关中军队既从渭北诸县征粮，也接到东南运来的粮料。史书记下价格变化，具体各地的量价仍须按地方材料查考。", {hanhuang:"组织运米赴关中", sheng:"军队获供粮", de:"命到行在的缯帛先给将士"}, "t231", []),
    ("beizhou", 784, "兴元元年五月（784）", "军事", "李抱真、王武俊在贝州附近击退朱滔",
     "先前援魏博时同盟的朱滔、王武俊已经分开。李抱真与王武俊合兵，朱滔及其回纥援兵战败。朱滔退往德州，返回幽州。",
     "此战与关中收复都发生在兴元元年五月。河北诸镇的变化自有战线与交涉，和长安的攻守不能合为一处。", {bao:"率昭义军与王武俊会师", wang:"率恒冀军迎战朱滔", tao:"退向德州，再返幽州"}, "t231 de bao wang", []),
    ("recover", 784, "兴元元年五月28日（784）", "军事", "李晟等收复长安，朱泚西走",
     "李晟率军入苑，攻入宫禁。骆元光、尚可孤等分道合力。朱泚与姚令言出逃。浑瑊、韩游瑰、戴休颜等同日取咸阳。",
     "唐军控制长安后仍要维持居民安定、追击朱泚，并等待梁州行在安排还京。", {sheng:"率军收复长安", ci:"退出长安", hun:"同日参与收复咸阳", han:"参与收复咸阳", de:"仍在梁州行在"}, "t231 de sheng han calendar", [dispatch]),
    ("city_order", 784, "兴元元年五月28日以后（784）", "社会", "唐军入城后分驻，官府安抚坊市居民",
     "李晟命诸军暂勿与城内家人通信，令京兆官员安慰居民。入城后各军分处驻守，并处罚擅取人马者。",
     "收复后的军纪涉及谁先接触坊市、谁可取用城内人财。史书以部分坊里次日才知官军入城说明当时的秩序。", {sheng:"约束各军，命官府安抚居民", de:"行在等待收京报告"}, "t231 sheng", [dispatch]),
    ("dispatch_sent", 784, "兴元元年六月4日（784）", "文化", "于公异撰露布，向梁州报告收京",
     "李晟命掌书记于公异向在梁州的德宗报告收复长安。奏文强调宫禁、宗庙、陵园的情况。",
     "战报既传递消息，也向君主说明京城的礼制与政务能否恢复。可把露布的表述与入城、安民和还京的记载对照。", {sheng:"命于公异撰奏捷文书", de:"在梁州收到收京军报"}, "t231 sheng dispatch calendar", [dispatch]),
    ("zhu_death", 784, "兴元元年六月（784）", "政治", "朱泚西逃至彭原，遭部下杀害",
     "朱泚出长安后向泾州等处撤退，沿途部众散去。泾州不纳，姚令言被杀，朱泚转向北方，在彭原一带遭部下杀害。",
     "都城失守与朱泚死亡并非同日。败兵、地方守军和本人也各有去向。", {ci:"自长安撤退后遭杀", sheng:"收京后派兵追击"}, "t231 de ci", []),
    ("return", 784, "兴元元年七月13日（784）", "政治", "德宗由梁州经凤翔回到长安",
     "德宗先离汉中，经凤翔至长安。浑瑊、韩游瑰、戴休颜等扈从，李晟、骆元光、尚可孤等出迎。",
     "五月收复长安，六月露布报捷，七月才还都。还都后河中军事和军镇关系仍待处理。", {de:"回到长安", sheng:"率军奉迎", hun:"扈从还都", han:"扈从还都"}, "t231 de sheng calendar", [dispatch]),
    ("libi", 784, "兴元元年七月（784）", "政治", "李泌由杭州召还，入朝备顾问",
     "德宗在梁州时召杭州刺史李泌入行在。还京后，李泌获任左散骑常侍，参与河中及安西、北庭事务的议论。",
     "李泌此时的角色是战后参与中枢议政，收复长安一役主要由李晟、浑瑊等军执行。", {li:"奉召，后任左散骑常侍", de:"召李泌参与朝议"}, "t231", []),
    ("kong", 784, "兴元元年七月18日（784）", "政治", "孔巢父宣慰河中，被李怀光部众杀害",
     "李怀光曾遣子向朝廷谢罪。德宗派孔巢父与中使赴河中宣诏。宣诏未完，李怀光左右起事，杀二使，李怀光未予阻止。",
     "长安恢复后，河中仍有独立兵权，招抚未能结束双方对峙。使臣之死将军权问题再度推向战争。", {de:"遣使晓谕李怀光", huai:"部众杀使，继续据守河中"}, "t231 de huai calendar", []),
]
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", eid(key), title=title, year=date, sortYear=year, kind="历史事件",
        category=category, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=objects)
for key in ("lu_removed", "bian_lost"):
    tables["events"][eid(key)]["lunarYear"] = 783

titles = {
    sheng: "李晟从东渭桥到收复长安",
    huai: "李怀光从奉天解围到据守河中",
    bao: "李抱真与昭义的两次合兵",
    han: "韩游瑰从奉天守城到接掌邠宁",
    jiang: "姜公辅在两处行在的进言",
}
chapters = {
    sheng: [
        ("从西北边军进入神策军", "李晟早年在西北从军，曾在凤翔、泾原方面参加战事，后来进入宿卫。德宗即位后，神策军分出部队支援地方军镇，他由此赴四川，又在建中年间参与河北作战。神策军既承担宫禁宿卫，也有长期外出作战的将领，李晟的履历显示两种任务如何交接。", "sheng t228 t229", "@v262_linming @v263_qieshan", [de, ma]),
        ("从河北回关中", "临洺解围时，李晟与李抱真、马燧合兵。后来他又北上会张孝忠。长安告急后，他由北面返回，在东渭桥一带收合军士，先与李怀光近营，准备攻长安。史籍所称神策军在京师未及时应召，与李晟所部当时在外作战，需要按军籍和实际部署分别理解。", "sheng t229 t230", "@v262_linming east_bridge", [bao, zhang, huai]),
        ("陆贽如何协调分营", "李怀光与李晟合军后未能同意何时进兵，朔方等军与神策军所得给养也不相同。李晟担心受制，奏请移驻东渭桥。陆贽往返两处，说服朝廷在李怀光表示不阻拦时准其移军。出兵能否协同，牵涉统领关系和各军实际能够领到的粮饷。", "sheng t230 zhi", "east_bridge li_split", [huai, zhi, de]),
        ("留关中先要解决军粮", "德宗离奉天后，李晟继续留军关中。东渭桥存粮已多为李怀光军所领，李晟派人督收渭北各县刍粟。随后邠宁、奉天和蓝田等处军队可以协力，河中原军也有人转归李晟。几路军的驻地、军粮和接应在收京前逐步接通。", "t230 sheng han", "leave_fengtian grain_weibei hezhong supply_rice", [huai, han, de, hanhuang]),
        ("收京以后先安坊市", "李晟率军由苑中方向进，骆元光、尚可孤等各部共同出战，朱泚西逃。唐军入城后分驻，李晟令京兆官安抚居民，约束将士不得擅取。战前将领曾讨论如何减少坊里遭扰，入城后纪律是否落实，影响居民怎样面对新的军队。", "sheng t231", "recover city_order", [ci, hun, han]),
        ("谁报捷，谁将迎驾", "掌书记于公异代军府撰露布，向仍在梁州的德宗报捷，说明宫禁、宗庙和陵园的情况。其后李晟留长安安顿诸军和官署，德宗返京时才出迎。五月作战、六月报捷、七月还都之间的时差，显示夺回都城和朝廷恢复日常政务各有条件。", "t231 dispatch sheng", "recover dispatch_sent return", [de, hun, han]),
    ],
    huai: [
        ("郭子仪旧部领朔方兵", "李怀光早年在朔方军任职，受郭子仪提拔。德宗即位后调整郭子仪原有兼领使职，李怀光分领相关军务。平日的牙将和军府守将逐渐成为朔方各处独当一面的将领。日后李怀光既能从河北调军入关，也会受到这些旧部自行决定去留的牵制。", "huai t229 t230", "@v261_shuo_split @v263_qieshan", [guo, de, hun]),
        ("从河北回师解奉天围", "建中三年李怀光曾赴魏州方向作战。长安兵变后，朝廷告急，他率兵西返。军中先派张韶把援兵消息送进奉天，李怀光随后在醴泉打败朱泚军。围困解除后朱泚退回长安。这里的军功是救奉天，与次年各路收京应分开记。", "huai t229", "@v263_qieshan fengtian_relief", [de, hun, ci]),
        ("解围以后为何不入见", "德宗听从卢杞建议，令李怀光径赴便桥，同诸军谋取长安。李怀光认为解围之后应当见到皇帝，未能面陈，深感被排斥。他多次上表指斥卢杞等人，德宗终于贬卢杞、白志贞和赵赞。贬官以后，李怀光的军队仍停留未进。", "huai t229 lu", "refused_audience lu_removed", [de, lu, sheng]),
        ("合营又为何分开", "李怀光与李晟合营后，对攻城时机和神策军待遇争论不休。陆贽往营协调，报告李怀光曾同意李晟分军，朝廷准奏。李怀光随后夺取李建徽和阳惠元所部。两军分开与邻军被夺虽属同一局势，各自的决策与后果并不相同。", "huai t230 zhi", "east_bridge li_split", [sheng, zhi, de]),
        ("拒从、倒戈与退河中", "李怀光想让韩游瑰在奉天响应，韩游瑰反将来书报告德宗。其后一些部众拒绝攻李晟，邠州又改由韩游瑰领军。李怀光转向河中，一部分将士途中离去。军府已经分裂，原来奉调入援的兵并未全部跟他留在河中。", "huai t230 han", "li_split leave_fengtian bin_jun hezhong", [han, sheng, hun]),
        ("还都之后还有谈判", "李怀光退据河中后曾遣子向朝廷谢罪。德宗遣孔巢父等宣告新的安排。李怀光左右担忧主帅失权，杀害使臣，李怀光没有阻止。李晟收京解决了长安的占领，仍留下河中对峙和朔方士卒怎么处置的问题。", "huai t231 de", "hezhong recover return kong", [de, sheng]),
    ],
    bao: [
        ("泽潞军府里的李抱真", "李抱真本出安氏，与李抱玉同族。旧史记他曾在地方军务中选择乡里壮丁，令其平时务农，定期练习，再集合作战。这些办法牵涉兵额、农时和军粮。后来身为昭义节度使，他所能率领的正是泽潞等地集结起来的军队。", "bao", "@v262_xing_siege @v262_linming", [de, ma]),
        ("临洺被围，昭义求援", "田悦派军围邢州和临洺，又分兵试图挡住昭义援路。李抱真向朝廷告急，马燧领河东军赴援，李晟率神策军前来。数道合兵破田悦，邢州也解围。读此战应把被围地方、近地守军、从外地调来的各支援兵分开。", "bao sheng t229", "@v262_xing_siege @v262_linming", [ma, sheng, yue]),
        ("从同战到各守不同地方", "临洺之后魏博依淄青、成德援兵继续应战。唐军由洹水攻近魏州，马燧、李抱真对驻兵和照顾本镇有所分歧，朝廷和李晟等曾参与调和。既要协同围魏，也要确保昭义所属和附近诸州不被攻破，两方面会争夺有限兵力。", "bao t229", "@v263_huanshui @v263_qieshan", [ma, sheng, yue]),
        ("赦令怎样打开交涉", "德宗在奉天宣布赦令，田悦与王武俊等撤去王号。李抱真与王武俊随后协商共同抵挡朱滔。原先昭义军围魏博时，王武俊曾救田悦。兴元初年双方都因朱滔南下重新计算利害，朝廷承认军职提供了合作的条件。", "bao t229 t230", "@v43t_xingyuan king_titles tian_xu", [wang, yue, tao, de]),
        ("两支军在贝州会合", "朱滔有回纥援兵，李抱真与王武俊各率军抵近贝州，合兵击退朱滔。朱滔退向德州，回幽州。昭义和恒冀在作战中分别领军，能在同一战场配合。朱滔、魏博和淄青并没有因为早年同盟而在兴元元年采取同一行动。", "bao t231 wang", "beizhou", [wang, tao, yue]),
        ("归顺之辞与军镇的实际选择", "编年史引李抱真后来入朝所说，赦书在河北曾使部分军士感激。这是将领对诏书作用的回顾。田悦遇害、田绪的选择以及昭义同恒冀合兵也改变了局势。要说明赦令为何有效，应把诏书的承诺同军镇遇到的实际处境一起读。", "bao t229 t230 t231", "king_titles tian_xu beizhou", [de, yue, wang]),
    ],
    han: [
        ("在邠宁军中任事", "韩游瑰在边镇从军，历任朔方、邠宁方面军职。郭子仪旧部后来分领不同军镇，韩游瑰则能直接带邠宁兵赴奉天。读主帅和所属将领的传记，可以看出朝廷借由旧有军事关系迅速调兵，也要面对各地守将是否愿意响应。", "han huai t228", "@v261_shuo_split @v263_feng_guard", [guo, huai, de]),
        ("援军为何入奉天合守", "朱泚军向奉天推进时，韩游瑰率邠宁方面部队接近醴泉。他与同行将领对先在外挡敌还是进奉天有不同主张，最后把军队带入城。朱泚军随后逼近，韩游瑰与浑瑊等守住城门，邠宁援军从此参加城内防御。", "han hun t228", "@v263_feng_guard cloud_ladder", [hun, ci, de]),
        ("奉天最困难的时候", "围城后期朱泚集中兵力攻城东北，韩游瑰参与守备，浑瑊等在城中率军抵御。守军同时要应付粮械和伤病。守住一次攻势仍未解除封锁，随后李怀光在醴泉破围军，才使朱泚不能继续在奉天城外久驻。", "han hun t229", "cloud_ladder fengtian_relief", [hun, huai, ci]),
        ("两封来书交给谁", "兴元元年，李怀光在关中夺取两军后，派人送信韩游瑰，想让他在奉天响应。韩游瑰两次将来信密奏德宗，并提出分授有关守将军务。旧日的军府关系仍能使李怀光发出命令，实际是否遵从，要看握兵将领的判断。", "han huai t230", "li_split leave_fengtian", [huai, de, hun]),
        ("从奉天返回邠州", "德宗南迁时，韩游瑰回邠州。李怀光要求城中兵马和军眷会泾阳，留后张昕想应命。韩游瑰同高固等先出兵杀张昕，掌军府，未杀当时留在邠州的李怀光之子。邠州因此保有本镇军队，也为随后关中诸军协同留下力量。", "han t230", "bin_jun hezhong", [huai, sheng, de]),
        ("收复咸阳，再护送还都", "唐廷正式命韩游瑰领邠宁。李晟率军进长安的同一天，韩游瑰与浑瑊、戴休颜等取咸阳，后来又随车驾还都。奉天城防、邠宁交接和咸阳战事是他在危机期间的三项经历，各有军队、地点和时序。", "han t230 t231", "bin_jun recover return", [hun, sheng, de]),
    ],
    jiang: [
        ("从应举到进入翰林", "姜公辅登进士第后任校书郎，又因制策成绩入谏官、翰林。《旧唐书》没有明确记载他的籍贯，《新唐书》称其为爱州日南人。两书记述都说他曾以奉养老母为由，求兼京兆府的官职。这类经历可见官员的家计也会影响任职请求。", "jiang jiang_new", "@v43t_jingyuan", [de, zhi]),
        ("出长安时来不及处置朱泚", "德宗因泾原兵变仓促出宫。姜公辅追随并提醒，朱泚曾任泾原主帅，在京留居，乱军若迎他就会成为大患。他建议把朱泚带离长安，德宗已无暇执行。随后姚令言等到晋昌里迎朱泚入宫，建议所指的风险由此发生。", "jiang jiang_new t228", "@v43t_jingyuan @v263_zhu_welcome", [ci, de]),
        ("奉天该让援军驻在哪里", "到奉天后，卢杞认为朱泚不会反，德宗曾让援军先驻离城有距离处。姜公辅以随驾的兵少为由，建议援军入城协守。德宗改变安排。如何对待长安新起的力量，直接影响城里能否及早集中兵力。姜公辅随后以谏议大夫入相。", "jiang t228 lu", "@v263_feng_guard cloud_ladder", [lu, hun, de]),
        ("随驾到城固，进言丧葬", "李怀光与唐廷决裂，德宗离奉天向梁州。唐安公主到城固去世。姜公辅建议沿途从俭，待将来归葬，认为仍需照应军士。德宗认为暂造砖塔安置所费不多，因这番进言而不悦。行在之中，家事、政务和军用都可能一起进入议论。", "jiang t230", "leave_fengtian tangan liangzhou", [de, zhi, huai]),
        ("陆贽为什么替他辩护", "德宗认为姜公辅意在指其过失，而非讨论一项治丧安排。陆贽答称谏官和宰相本应说明事情是否妥当，工程不大也可以讨论。关于皇帝先前是否已经打算换人，《旧唐书》另记德宗自述。治丧争议与整个任免经过需要放在一起理解。", "jiang jiang_new zhi", "tangan", [de, zhi]),
        ("行在进言的边界", "姜公辅后来离开相位，任太子左庶子。奉天守军还未集中时，他的意见曾被接受；到了山南，其意见触及皇室丧礼和权责，遭到否定。正史所留下的对话让人看到君臣对进谏职责的不同理解，也能在任免时间中找到这些争论的后果。", "jiang jiang_new t228 t230", "@v263_feng_guard tangan liangzhou", [de, zhi, lu]),
    ],
    de: [
        ("奉天诏令让哪些人重新选择", "陆贽参与议改元与赦书，制文承认征发之失，停间架、除陌等项，向不同军镇开出重新归顺的条件。田悦、王武俊、李纳撤王号，朱滔仍南下，李希烈称帝。读诏书时可以同时核对谁接到诏、如何表态、朝廷之后实际授了什么职位。", "t229 de amnesty", "lu_removed @v43t_xingyuan stop_extra king_titles chu", [zhi, yue, wang, na, xi]),
        ("还京以前为何仍要住在梁州", "离开奉天后，德宗驻梁州，既需要山南提供军粮，也要继续协调关中诸军。李晟留东渭桥等处作战，收京后遣人报捷。德宗经凤翔回京，其后还要与李怀光控制的河中交涉。可以沿车驾、军队和文书三条路径看这一阶段。", "t230 t231 de", "leave_fengtian liangzhou recover dispatch_sent return kong", [sheng, huai, hun, zhi]),
    ],
    hun: [
        ("守下东北隅，到后来还都", "奉天围困后期，浑瑊同侯仲庄等组织守城，朱泚军撤时还有外援作战。兴元元年李怀光反，浑瑊随德宗转移，随后继续参与唐军作战，李晟攻取长安当日与韩游瑰等取咸阳。之后浑瑊随车驾还京。", "hun t229 t230 t231", "cloud_ladder fengtian_relief leave_fengtian recover return", [huai, sheng, han, de]),
    ],
    zhi: [
        ("从二库奏状到改元制文", "得知奉天围解后，陆贽主张撤去行宫二库，把地方贡献交有司，再议如何奖赏将士。后来他又参与改元赦书，要求皇帝明言用兵、征税之失，配合实际停征和招抚条款。奏议是给君主的建议，颁下的制文则是给州县和军镇的命令。", "treasury amnesty t229 zhi", "jinshang_road @v43t_xingyuan stop_extra remove_signs", [de, huai, hun]),
        ("在李怀光和李晟军营之间", "陆贽为德宗到李怀光营讨论粮赐，趁机询问李晟是否可离营。德宗准许李晟移军后，陆贽劝再调开李建徽和阳惠元两军。朝廷没有立即答应，随后发生夺兵。这里看到的是奏议如何改变部分决定，又有哪些意见未及施行。", "t230 zhi", "east_bridge li_split", [de, sheng, huai]),
    ],
    ci: [
        ("从奉天退回长安后的结局", "朱泚撤离奉天后仍据长安，继续用金帛招徕兵将。兴元元年李晟等攻入，朱泚与姚令言西走。泾州不接纳败军，朱泚在彭原附近为部下所杀。改元大赦制明定不赦朱泚本人，但对其部属仍列有归顺条件。", "t229 t231 ci amnesty", "fengtian_relief @v43t_xingyuan recover zhu_death", [sheng, de, huai]),
    ],
    lu: [
        ("从建议径赴便桥到被贬", "李怀光破围军后，卢杞建议唐廷让他立即进取长安。李怀光未得面见德宗，之后一再上表指斥卢杞等。建中岁末，卢杞与白志贞、赵赞同时被贬。这次更换朝臣发生在改元前，随后还有军中分兵以及德宗再避兵南行。", "lu huai t229 t230", "fengtian_relief refused_audience lu_removed leave_fengtian", [huai, de, zhi]),
    ],
}
for pid, sections in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=titles[pid], dek=person["summary"], sections=[], sources=[])
    article = tables["articles"][pid]
    prefix = f"{pid}_v264_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for number, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{number}", title=title, text=body,
                                        kind="史实与解读", people=people,
                                        events=[eid(link) for link in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for part in article["sections"] for source in part["sources"]])
    extend(person, "sources", article["sources"])

for key, pid, role, sources in [
    ("v261_shuo_split", huai, "接掌郭子仪原兼部分军务", "huai"),
    ("v262_linming", sheng, "率神策军参战", "sheng"),
    ("v262_linming", bao, "领昭义军与河东等军协力", "bao"),
    ("v263_huanshui", bao, "领昭义军与河东等合击", "bao"),
    ("v263_qieshan", huai, "率援军与马燧会合并出战", "huai"),
    ("v43t_jingyuan", jiang, "随驾，途中进言应处置朱泚", "jiang"),
    ("v263_feng_guard", han, "率邠宁援兵入城，与浑瑊合守", "han"),
]:
    row = tables["events"][key]
    extend(row, "people", [pid])
    row["peopleRoles"][pid] = role
    extend(row, "sources", evidence(sources))

broad = tables["events"]["v60t_m05"]
broad.update(body="长安兵变后，德宗出奔奉天并组织守御。李怀光使奉天解围后与朝廷决裂，德宗又移驻梁州。李晟等收复长安，数月后德宗还都。可循各处战事、赦令和奏捷文书读具体经过。")
extend(broad, "people", [sheng, huai, han])
broad["peopleRoles"].update({sheng:"率军收复长安", huai:"解奉天围，后据河中", han:"参与奉天守御与收复咸阳"})
extend(broad, "sources", evidence("t230 t231 amnesty dispatch"))
broad["objects"] = [amnesty, dispatch]

for pid, section, events in [
    (de, "v43t_dezong_s4", "fengtian_relief @v43t_xingyuan recover return"),
    (de, "v43t_dezong_s5", "jinshang_road stop_extra king_titles kong"),
    (li, "v60-t_libi-s1", "return libi"),
]:
    part = next((row for row in tables["articles"][pid]["sections"] if row["id"] == section), None)
    if part is not None:
        extend(part, "events", [eid(link) for link in events.split()])

period = "建中末至兴元"
relations = [
    (de, sheng, "留关中并率军收京的神策将领", "任其副元帅并在还京时受其迎驾的皇帝", "兴元元年李晟留守关中，五月率军收复长安。", "sheng t230 t231"),
    (de, huai, "先解奉天之围、后据河中的朔方军帅", "未在奉天召见他、后遣使宣慰河中的皇帝", "解围后调李怀光屯便桥，兴元年间双方决裂。", "huai t229 t230 t231"),
    (de, bao, "同王武俊击退朱滔的昭义主帅", "任其昭义节度并加同平章事的皇帝", "由合兵围魏博到后来在贝州附近拒朱滔，均领昭义。", "bao t229 t231"),
    (de, han, "助守奉天、接掌邠宁的将领", "听取奉天军情并授其邠宁职任的皇帝", "韩游瑰密奏李怀光来书，后领邠宁。", "han t230"),
    (de, jiang, "随驾并曾进言奉天守备、唐安丧葬的宰相", "在奉天擢为宰相的皇帝", "姜公辅入相后随车驾入山南，就丧礼进谏。", "jiang jiang_new t230"),
    (sheng, huai, "先合营、后各自行动的朔方军帅", "原与他合营、后移驻东渭桥的神策军帅", "两人原须同谋攻取长安，李晟后另屯东渭桥。", "sheng huai t230"),
    (bao, wang, "共同进军贝州的恒冀主帅", "合兵击朱滔的昭义节度使", "赦令后两军会于贝州附近，击退朱滔。", "bao wang t231"),
    (hun, han, "入奉天共同守城的邠宁将领", "共同主持城防的奉天将领", "两人参与奉天守城，后又共同收复咸阳。", "hun han t228 t231"),
    (jiang, zhi, "在唐安治丧争议中为其进谏辩护的学士", "进言唐安公主丧事从俭的宰相", "姜公辅谏后，陆贽面对德宗说明宰相献替的职责。", "jiang zhi"),
]
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

ctx = tables["reignContexts"][de]
extend(ctx, "events", [eid(key) for key, *_ in rows])
extend(ctx, "people", [sheng, huai, bao, han, jiang])
extend(ctx, "sources", evidence("t229 t230 t231 amnesty treasury dispatch sheng huai bao han jiang jiang_new"))

data["version"] = 238
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
