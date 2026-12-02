#!/usr/bin/env python3
"""Trace the late Zhenyuan drought and the political succession of 805."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (243, 244)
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
    return key[1:] if key.startswith("@") else "v270_" + key


refs = dict(de="v43t_jts13", succession="v43t_jts14", chron="v269_t236", han="v60_jts160",
            market="v268_coal", prior="v267_t235", east="v266_t233")
for key, title, url, note in [
    ("court", "《旧唐书》卷一百三十五·李实、韦执谊、王叔文及王伾传",
     "https://zh.wikisource.org/wiki/舊唐書/卷135#李實",
     "保存京兆征收、成辅端案及顺宗时翰林与中书的人事。李实传与《通鉴》叙旱灾年份有别。"),
    ("guard", "《旧唐书》卷一百五十九·卫次公传",
     "https://zh.wikisource.org/wiki/舊唐書/卷159#衛次公",
     "记卫次公由幕府、谏官入翰林，参与德宗遗诏及后来知制诰等事。"),
    ("drought", "韩愈《御史台上论天旱人饥状》",
     "https://zh.wikisource.org/zh-hans/御史臺上論天旱人飢狀",
     "韩愈请求延征京畿未缴税钱、草粟的奏状，见《昌黎先生集》卷三十七。"),
    ("record", "韩愈《顺宗实录》卷一、卷二",
     "https://zh.wikisource.org/zh-hans/全唐文/卷0560",
     "载顺宗即位、禁宫市、丹凤楼赦及两王任职。奏疏与实录是不同体裁。"),
    ("record_end", "韩愈《顺宗实录》卷三至五",
     "https://zh.wikisource.org/zh-hans/全唐文/卷0561",
     "可与《旧唐书·顺宗纪》核对册太子、监国、传位与改元的顺序。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


de, shun, xian = "t_dezong", "t_shunzong", "t_xianzong"
han, wang, liu, du = "t_hanyu", "t_wangshuwen", "t_liuzongyuan", "t_duyou"
lu, yang, pei, wei, chang = "t_luzhi", "t_yangcheng", "t_peiyanling", "t_weigao", "t_liuchang"
qi, hanh, wus = "t_liqi", "t_hanhong", "t_wushaocheng"
shi, pi, zhi, ci, yu = "t_lishi_jingzhao", "t_wangpi", "t_weizhiyi", "t_weicigong", "t_liuyuxi"
drought, edicts, records = (eid("obj_" + key) for key in ("drought", "succession", "palace_ban"))
market, six, treasury, grain, well = "v268_obj_market", "v262_obj_luzhi", "v264_obj_treasury", "v267_obj_frontier_grain", "v268_obj_fangqu_well"

profiles = [
    (shi, "李实", "唐宗室嗣道王，兼京兆尹时主持征收",
     "曾在曹王李皋幕中任事，后为司农卿。803年兼京兆尹。正史记关中遇旱时，他仍向德宗说庄稼长势不错，并继续征收。顺宗即位后贬通州长史。",
     "史籍对关中大歉与征收冲突的月份、年份有不同叙述，可同韩愈的奏状并读。", "court chron de succession"),
    (pi, "王伾", "曾任太子侍书，顺宗朝在翰林与内廷之间传达意见",
     "杭州人。以书法入翰林，曾在东宫任侍书。顺宗在病中即位，王伾能进内廷见李忠言、牛昭容，常为王叔文沟通。宪宗接位时贬开州司马。",
     "伾读 pī。正史对其为人有鲜明褒贬，职任、传递渠道与具体政治评价宜分读。", "court chron succession record"),
    (zhi, "韦执谊", "顺宗朝入相，既与王叔文合作也在政务上发生分歧",
     "曾在德宗朝入翰林，顺宗即位后由吏部郎中入相。在中书承办内廷传出的意见，后来反对王叔文对羊士谔等采取重处。宪宗即位后数月贬崖州。",
     "《通鉴》和《旧唐书》对入相干支与崖州贬职的官名有异，此处以月及贬地概述。", "court chron succession"),
    (ci, "卫次公", "翰林学士，德宗病逝时参与拟遗诏",
     "河东人，由进士入仕，曾在严震幕中任事，后入翰林。德宗去世后，他在内廷议论中主张由皇太子承继。顺宗朝又同郑絪等参与拟立太子文书。",
     "次公是其名。其两次拟诏分别关乎皇位继承与皇太子册立。", "guard chron record"),
    (yu, "刘禹锡", "由杜佑幕府入朝，顺宗时参与财赋政务",
     "贞元九年进士，又中宏辞科，曾在杜佑淮南幕府任职，后为监察御史。顺宗时任屯田员外郎，参与度支、盐铁文案。宪宗即位后先贬连州，后贬朗州司马。",
     "早期行政经历同后来诗文并列阅读，可以看清805年调任的先后。", "han court chron"),
]
for pid, name, call, summary, note, keys in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None, kind="人物",
        dynasty="tang", era="唐德宗至宪宗初", temple="", reign="", sources=evidence(keys))

topics = [
    (drought, "韩愈《御史台上论天旱人饥状》", "灾年已缴得起的人交了，缴不起的人怎么办", [han, shi, de],
     "从灾情写到追收\n\n韩愈以监察御史上状。他写京畿夏旱、早霜和收成损失，又说即使部分租赋已有蠲免，仍有人拆屋、卖物，承受追缴。所列收成和困境是劝谏中的观察与陈说。\n\n请缓到蚕麦有收\n\n奏状请暂缓当年还未收上的税钱和草粟，等来年蚕桑、小麦有收获，再让居民支应。范围是尚未征得的应纳项目，读时可辨延期与免除的差别。\n\n南贬缘由有哪些记法\n\n《通鉴》叙此奏后接韩愈贬阳山；《旧唐书·韩愈传》强调他论宫市。李实本传所记关中歉收又系于贞元二十年。因此可确证的是奏状的请求和韩愈受贬，奏疏、灾情与降职的具体因果仍要比较史源。",
     "按《通鉴》系于贞元十九年冬，并附两《旧唐书》相关列传的异文。", "drought chron han court"),
    (edicts, "805年的遗诏、监国制与传位诰", "从奉遗诏即位到成为太上皇，经过哪些文书", [de, shun, xian, ci],
     "正月为德宗拟遗诏\n\n德宗去世后，卫次公、郑絪等奉召起草遗诏。李诵已为太子，早有病患，但他仍出见官员并即位。此时沿用贞元年号。\n\n先立太子，再交军国事\n\n顺宗先立广陵王李淳为太子，改名纯，随后举行册礼。七月又发制，由太子代办军国政事。在这段时间，储君身份与受命听政已有分别。\n\n八月传位与改元\n\n八月先下令传位，次日以太上皇名义颁诰改贞元二十一年为永贞元年，并定正式即位日期。年号改动和典礼隔数日，春夏事件可按当时所用贞元纪年标示。",
     "《旧唐书》本纪录监国与传位文书，《通鉴》可对照参与起草官员和不同日期。", "succession chron guard record_end"),
    (records, "《顺宗实录》所见宫市与丹凤楼大赦", "停宫市、禁额外进奉与停盐铁月进各在管什么", [shun, han, wang],
     "两次提到禁宫市\n\n韩愈《顺宗实录》说顺宗刚即位时已禁宫市，丹凤楼大赦再次申明。宫市涉及采购、估价和运送；史书还记五坊人员借捕鸟侵扰居民，也在此时受禁。\n\n进奉和租欠是另外的账\n\n二月大赦涉及常贡以外的进奉及科征，随后又停盐铁使每月进钱。六月本纪所载欠课利、租赋的豁免包含钱、粮、布等不同项目，需要按各自单位理解。\n\n实录能告诉读者什么\n\n诏令显示朝廷在什么时点改变规则。史书叙及此前市场和民户的遭遇，可以同白居易诗歌相比读。诏令颁布后的地方执行，仍需其他账籍或文书核对。",
     "据《全唐文》所收《顺宗实录》及《旧唐书·顺宗纪》。", "record succession chron"),
]
for oid, title, subtitle, people, body, note, keys in topics:
    put("objects", oid, title=title, subtitle=subtitle, image=None, symbol="doc.text", people=people,
        dynasties=["tang"], body=body, note=note, sources=evidence(keys))

# The reigning emperor is the first person in each role map; context links also include the succession.
rows = [
    ("du_appointed", 803, "贞元十九年二月至三月（803）", "政治", "杜佑由淮南入相，王锷正式接掌淮南",
     "杜佑自淮南入朝，朝廷授同平章事；此前已经任副节度使的王锷继领淮南。",
     "副职先到、前任入朝与正式换任分属几个节点，衔接着贞元十八年派王锷赴镇的命令。", {de:"任杜佑入相、王锷领淮南", du:"交出淮南职务后在朝为相"}, "chron de", []),
    ("temples", 803, "贞元十九年春（803）", "文化", "唐廷改议献祖、懿祖神主与太祖祭位",
     "鸿胪卿王权议将献祖、懿祖神主迁奉德明、兴圣庙，并在禘祫中正太祖东向之位。德宗准议。",
     "迁奉神主和合祭时的朝向，是两项相连的礼制规定。祭位影响朝廷如何在共同礼仪中追述宗族世系。", {de:"依王权所奏调整祭位"}, "chron de", []),
    ("shi_jingzhao", 803, "贞元十九年春（803）", "经济", "司农卿李实兼京兆尹",
     "德宗命原任司农卿的李实兼京兆尹。李实此前在山南东道军府任事，此时主持京畿行政，旧职仍带。",
     "司农卿与京兆尹分属不同官署。兼任后的征收、奏报与地方困境集中见于随后数年的记载。", {de:"命李实兼管京兆", shi:"由司农卿兼任京兆尹"}, "court chron de", [drought]),
    ("pingliang_move", 803, "贞元十九年四月（803）", "军事", "刘昌请迁原州治所至平凉",
     "泾原节度使刘昌上奏，将原州治所移到平凉，朝廷批准。刘昌此前修平凉故城、整备弹筝峡口。",
     "修城和改变州治分属不同决策。州治迁动也改变公文、兵防与当地事务的办理地点。", {de:"批准移州治", chang:"奏请迁治平凉"}, "chron de", ["v265_obj_pingliang"]),
    ("chenxu_succession", 803, "贞元十九年六月（803）", "军事", "陈许军府争继，刘昌裔奉命接掌",
     "上官涗去世，其婿田偁谋让其子领军。王沛将消息报监军，田偁被擒，朝廷授行军司马刘昌裔为节度使。",
     "军府姻亲的安排、监军出面与朝廷授命在这次交接中各有先后。", {de:"以刘昌裔为陈许节度使"}, "chron de", []),
    ("drought_year", 803, "贞元十九年正月至七月（803）", "社会", "雨少延至七月，京畿旱情加剧",
     "《资治通鉴》在贞元十九年记自岁首至秋七月不雨，后记京畿征收与韩愈言饥。奏状另提及夏旱和秋霜。",
     "《旧唐书·李实传》将关中大歉及李实奏报系于贞元二十年。旱情范围和前后两年的收成差异仍需分辨。", {de:"在位时遭遇旱情", shi:"当时兼管京畿", han:"后来以御史身份奏陈旱与饥"}, "chron drought court", [drought, six]),
    ("saltzhou", 803, "贞元十九年闰十月至十一月（803）", "军事", "盐州军变后，刺史得直接奏事",
     "盐州军中起事，暂主州务的崔文先被杀。戍守的神策兵马使李兴干平乱，随后获授盐州刺史并可直接向朝廷奏事。",
     "盐州由此不再归夏州管领。此前重修城防，与随后改变州的隶属关系分属不同阶段。", {de:"任李兴干并准盐州专奏"}, "chron de", [well]),
    ("jail_review", 803, "贞元十九年冬（803—804）", "社会", "监察御史崔薳巡狱触及右神策军",
     "朝廷原规定京城诸使和府县的在押者每季由御史巡问，北军近年多以移文办理。监察御史崔薳进入右神策军，事后遭杖责、流放。",
     "京城狱案是否能由外部官署巡查，受被管押地点与主管军籍的限制。这一冲突可与贞元初府县受理军民争讼对读。", {de:"在位时对御史处杖流"}, "chron de", []),
    ("tax_pressure", 803, "贞元十九至二十年（803—804）", "经济", "李实称庄稼尚好，京兆仍追收租税",
     "史书记德宗向京兆尹问地方情况，李实虽承认有旱，却称庄稼长势良好。部分百姓拆屋、卖麦苗筹钱。以此为题的市井讽谣也见于史传。",
     "韩愈奏状承认一部分赋役已有豁免，仍说未缴者不断受催征。两篇文献保存了不同来源、不同范围的说法。", {de:"就灾情听取李实报告", shi:"报告庄稼长势并继续主征", han:"奏称仍有民户被催征"}, "chron drought court", [drought]),
    ("hanyu_petition", 803, "贞元十九年冬（803—804）", "经济", "韩愈奏请缓征未收税钱与草粟",
     "韩愈说京畿夏旱、秋霜之后，仍有居民为缴税钱拆屋卖物。他请求京兆暂缓征收尚未收上的税钱、草粟，等来年蚕麦有收。",
     "《通鉴》系此奏于贞元十九年冬，并记韩愈贬阳山；《旧唐书·韩愈传》另提论宫市与南贬。", {de:"在位时收到奏状", han:"具报旱饥并请求缓征", shi:"主管京兆征收"}, "drought chron han court", [drought, market]),
    ("tian_de", 804, "贞元二十年正月（804）", "军事", "李景略去世，天德军推任迪简为帅",
     "李景略死后，军士拥立在幕府任判官的任迪简；监军上报，唐廷任其接掌天德军。",
     "军中择人后获朝命，是北边一次较快完成的交接。传记对任迪简得军心的叙述可与实际任命分读。", {de:"任任迪简继领天德军"}, "chron de", [grain]),
    ("zhaoyi_offer", 804, "贞元二十年六月至八月（804）", "军事", "昭义主帅去世，来希皓辞命后卢从史领军",
     "李长荣去世，朝廷令使者从军中将领择帅。来希皓推辞；卢从史出面接事，后正式获授昭义节度使。",
     "来希皓辞命和卢从史受职都发生在使者持诏到场的情况下。此处朝廷授权选择，仍受军将与监军影响。", {de:"命使者就军中择人，后授卢从史节度"}, "chron de", []),
    ("stroke", 804, "贞元二十年九月（804）", "政治", "太子李诵患病失语",
     "《旧唐书》与《通鉴》都在贞元二十年九月记太子患病，不能言语。至翌年正月德宗病重，李诵亦未能入侍。",
     "史书记载可支持失语和病程的大致时点。按现代医学判断疾病类型仍缺临床材料。", {de:"在位末年太子重病", shun:"仍居储位而患病"}, "succession chron", [edicts]),
    ("death", 805, "贞元二十一年正月23日（805）", "政治", "德宗去世，翰林召入拟遗诏",
     "德宗病逝时太子李诵仍有病。郑絪、卫次公等被召到金銮殿拟遗诏，内廷就立嗣一度有议，卫次公主张仍让长子太子承继。",
     "德宗去世、次日宣遗诏及再后举行即位礼，史籍分为不同日期。正月仍沿用贞元年号。", {de:"正月去世", shun:"尚为太子，继承问题受到讨论", ci:"参与拟遗诏并主张立皇太子"}, "succession chron guard record", [edicts]),
    ("shun_succeeds", 805, "贞元二十一年正月26日（805）", "政治", "李诵即位于太极殿",
     "德宗死后，太子李诵带病出见，朝廷宣遗诏。丙申，李诵于太极殿即位，是为顺宗。",
     "即位仪式发生于正月，改称永贞在八月。太子的病情和内外对继承的疑问可随遗诏事件一起看。", {shun:"奉遗诏即位", de:"去世后由长子承继", ci:"此前参与拟德宗遗诏"}, "succession chron record", [edicts]),
    ("hanhong_border", 805, "贞元二十一年二月（805）", "军事", "李师古兵逼滑州，韩弘拒绝借道",
     "德宗死后，义成节度使李元素先将遗诏消息告知邻镇。李师古借此指责李元素，在曹州屯兵并向宣武请求借道。韩弘拒绝，李师古获知顺宗已即位后撤军。",
     "遗诏消息传到不同军镇有时间差。军队能否经过宣武境内，也影响邻镇实际用兵。", {shun:"即位消息传到军镇", "t_hanhong":"拒绝淄青军借道"}, "chron succession", [edicts]),
    ("zhi_chancellor", 805, "贞元二十一年二月（805）", "政治", "韦执谊由吏部郎中入相",
     "顺宗命韦执谊为尚书左丞、同平章事。史书将其任命同王叔文进入内廷、翰林意见转交中书办理联系起来。",
     "《旧唐书》本纪与《通鉴》对此任命的干支有异，此处保留共同支持的二月。王叔文与韦执谊掌不同职务。", {shun:"任韦执谊入相", zhi:"由吏部郎中任宰相", wang:"参与引荐与内廷议事"}, "succession court chron", []),
    ("shi_exile", 805, "贞元二十一年二月（805）", "社会", "京兆尹李实被贬为通州长史",
     "朝廷列举李实在京兆残暴聚敛等罪状，贬为通州长史。《通鉴》及其本传都记京城有人闻讯称快。",
     "罢免地方长官和暂停宫市是同月的不同处置。京城市民反应见于史书叙事，细节须按史源理解。", {shun:"贬李实出京", shi:"由京兆尹贬通州长史"}, "court succession chron", [drought, records]),
    ("palace_ban", 805, "贞元二十一年二月24日（805）", "社会", "丹凤楼大赦重申禁宫市，罢常贡外进奉",
     "顺宗在丹凤楼颁赦，限制常贡以外的进奉。《顺宗实录》称即位之初已禁宫市，至赦令再次明禁；编年史也记同时禁止五坊人员侵扰居民。",
     "宫市涉及京城采购，进奉涉及地方财物，五坊人员另涉市井骚扰。诏令分别切断这些做法的行政依据。", {shun:"颁大赦并申明禁令", han:"所撰《顺宗实录》记禁令的两次申明"}, "record succession chron", [records, market]),
    ("stop_monthly", 805, "贞元二十一年二月25日（805）", "经济", "朝廷另罢盐铁使每月进钱",
     "丹凤楼赦后的次日，朝廷另下令停止盐铁使按月进献钱物。编年史称先前以羡余进钱，而常规收入变少。",
     "它是专指盐铁转运使职定期进献的命令，与前一天限制常贡外进奉的命令相连。", {shun:"下令罢盐铁使月进钱", qi:"当时仍领盐铁转运，稍后改任"}, "record chron succession", [records, treasury]),
    ("palace_release", 805, "贞元二十一年三月（805）", "社会", "宫中放出宫女及教坊女乐，召亲族领归",
     "《旧唐书·顺宗纪》记宫女出至安国寺，掖庭教坊女乐从九仙门出，召其亲族带回。",
     "宫女与教坊女乐是本纪区分的人群。史籍记得释放的地点与人数，离宫后的个人经历仍少有记载。", {shun:"在位时命放宫中人员"}, "succession record", []),
    ("recalls", 805, "贞元二十一年三月（805）", "政治", "朝廷命陆贽、阳城等回京，两人未及闻诏",
     "顺宗朝下诏召陆贽、阳城以及郑馀庆、韩皋赴京。《通鉴》称陆贽和阳城在听到召命以前已经去世。",
     "召回诏令与实际回朝有先后，不能在顺宗朝继续为二人记载新的京官经历。", {shun:"下令召还旧臣", lu:"卒于闻诏之前", yang:"卒于闻诏之前"}, "chron succession", [six]),
    ("fiscal_transfer", 805, "贞元二十一年三月（805）", "经济", "杜佑领度支盐铁，王叔文任副，李锜解使职",
     "杜佑兼领度支及盐铁转运，王叔文随后任副使。李锜卸盐铁转运使职，改领浙西镇海军。",
     "同一次人事调整改变了账目和调拨的主管，也改变了地方军镇的职任。刘禹锡随后参与财赋文案。", {shun:"调整财赋及浙西任命", du:"兼领两使", wang:"受命为副并实际参与决定", qi:"卸转运使职，改领镇海", yu:"在这段时期参与财赋文案"}, "chron succession han court", [treasury, records]),
    ("heir", 805, "贞元二十一年三月至四月（805）", "政治", "立广陵王李淳为太子，改名李纯",
     "顺宗先下立储制，广陵王李淳改名纯；随后在宣政殿行册太子礼。郑絪、卫次公等奉召拟立储文书。",
     "下制和正式册礼有各自日期。李纯此时取得储位，监国及受禅将在几个月后。", {shun:"下立储命并行册礼", xian:"由广陵王立为太子", ci:"参与拟立太子制"}, "succession chron guard record_end", [edicts]),
    ("shence_block", 805, "贞元二十一年五月至六月（805）", "军事", "范希朝奉命领神策京西诸镇，到奉天无人交兵",
     "朝廷以范希朝为神策京西行营节度使，韩泰辅之。神策中尉令边将勿交兵，范希朝到奉天后，原拟归属的将领没有前来。",
     "命令已经发出，京西诸镇实际军权没有按原安排转交。史书所记当事人动机与调兵结果可分开读。", {shun:"在位时发出任命", wang:"参与提出调兵方案", pi:"其同僚面临内廷席位与兵权受限"}, "chron succession court", []),
    ("return_pardon", 805, "贞元二十一年六月（805）", "经济", "诏蠲百姓所欠课利与租赋",
     "《旧唐书·顺宗纪》记朝廷按所欠类别免除百姓旧款，涉及课利、租赋、钱帛等项。",
     "本纪并列贯、石、匹、束等计量。不能把总计当作同一种货币，也不能从批复推知各地已经办完。", {shun:"诏蠲所列欠项"}, "succession chron", [records, drought]),
    ("monitor", 805, "贞元二十一年七月（805）", "政治", "李纯奉制代办军国政事，百官于东朝堂朝见",
     "顺宗积病未愈，下制让皇太子李纯先行处理军国事务。杜黄裳、袁滋同入相，太子在东朝堂见百官。",
     "此时顺宗仍在帝位，由太子代办政务。八月才正式发布传位命令。", {shun:"下令太子代办军国事", xian:"奉制处理政务", zhi:"当时仍为宰相"}, "succession chron record_end", [edicts]),
    ("abdication", 805, "贞元二十一年八月4日（805）", "政治", "顺宗下令传位，自称太上皇",
     "顺宗因积疾颁诏，让皇太子李纯即皇帝位，自称太上皇，并规定太上皇的命令称诰。",
     "这是传位诏令发出之日。次日有改元诰，至八月初九才举行宪宗即位礼。", {shun:"发传位诏，自称太上皇", xian:"奉命受位"}, "succession chron record_end", [edicts]),
    ("era_change", 805, "永贞元年八月5日（805）", "政治", "太上皇诰改贞元二十一年为永贞元年",
     "传位令次日，太上皇移居兴庆宫，颁诰改元永贞，并定八月初九在宣政殿行即位礼。",
     "后世常用永贞概括这一年的政局。为了辨识在时年号，本年春夏条目仍标贞元二十一年。", {shun:"以太上皇名义颁改元诰", xian:"将在宣政殿正式即位"}, "succession chron record_end", [edicts]),
    ("two_wangs", 805, "永贞元年八月6日（805）", "政治", "王伾贬开州、王叔文贬渝州",
     "太上皇移居后的次日，王伾贬开州司马，王叔文贬渝州司户。二人贬地、职名各异。",
     "这项处置在宪宗正式即位礼之前。柳宗元、刘禹锡等人在秋冬才相继被贬。", {xian:"即位礼前已奉命受位", pi:"贬开州司马", wang:"贬渝州司户", shun:"此前已下令传位"}, "succession chron court", [edicts]),
    ("xian_succeeds", 805, "永贞元年八月9日（805）", "政治", "李纯在宣政殿正式即位",
     "传位诏令、太上皇改元诰相继发布后，李纯在宣政殿正式即位，是为宪宗。",
     "805年内德宗、顺宗、宪宗相继在位。辨认正月、七月、八月里的文书和典礼，可以区分两次皇位交接。", {xian:"于宣政殿即位", shun:"居兴庆宫为太上皇"}, "succession chron record_end", [edicts]),
    ("merge_stores", 805, "永贞元年八月（805）", "经济", "宪宗准将裴延龄所分置财物归回正库",
     "度支奏称裴延龄旧置别库所贮财物原从正库划出，请将这些财物并还正库，宪宗同意。",
     "此次处理针对库藏归属。此前以旧欠、常赋及所谓羡余另列账目的争议，可与同一批钱物怎么归账对读。", {xian:"准财物归正库", pei:"此前主持分置别库"}, "chron court", [six, treasury]),
    ("inspect_jianghuai", 805, "永贞元年八月（805）", "经济", "潘孟阳奉命察江淮租赋与榷税",
     "宪宗命度支、盐铁转运副使潘孟阳到江淮宣慰，查看租赋、专卖税课以及地方官吏、百姓疾苦。",
     "使命把征收与当地情况放在同一项问察中，属朝廷指令；具体调查结果需另据史籍。", {xian:"遣潘孟阳前往江淮"}, "chron succession", [records]),
    ("record_diary", 805, "永贞元年九月（805）", "文化", "韦执谊奏令史官编撰《日历》",
     "韦执谊以监修国史的职任奏请由史官编撰《日历》。史官以日期为序记录政务，为后来编史保存逐日线索。",
     "此处《日历》指史馆记录。它与追述一朝政事的《顺宗实录》体裁不同。", {xian:"在位时史馆受命", zhi:"以监修国史奏请修撰"}, "chron succession", [records]),
    ("liu_first_exile", 805, "永贞元年九月（805）", "政治", "柳宗元先贬邵州，刘禹锡先贬连州",
     "韩泰、韩晔、柳宗元、刘禹锡四人在同一次命令中外贬。柳宗元拟任邵州刺史，刘禹锡拟任连州刺史。",
     "此为第一道外贬。此后二人另授永州、朗州司马，生平须分别记录两次命令。", {xian:"宪宗朝第一次贬黜四人", liu:"先贬邵州刺史", yu:"先贬连州刺史"}, "chron han court", []),
    ("chongling", 805, "永贞元年十月至十一月（805）", "文化", "德宗葬崇陵，朝廷议太庙祔主",
     "十月葬德宗于崇陵，定庙号德宗。十一月祔睿真皇后及德宗神主于太庙，同时议高宗神主迁至西夹室。",
     "下葬、定庙号和将神主入庙分别办理。可与德宗末年所议献祖、懿祖祭位对读。", {xian:"在位时办理山陵和入庙礼", de:"下葬后入祀太庙"}, "chron succession", []),
    ("liu_second_exile", 805, "永贞元年十一月（805）", "政治", "柳宗元再贬永州司马，刘禹锡再贬朗州司马",
     "九月首贬后，朝议认为由员外郎外任刺史处分尚轻。十一月两人改贬司马：柳宗元在永州，刘禹锡在朗州。韩泰等也在此次命令中被贬。",
     "首贬州名和再贬任所不同。《旧唐书·刘禹锡传》写他是在赴连州途中收到再贬命令。", {xian:"在位时再降诸人", liu:"再贬永州司马", yu:"再贬朗州司马"}, "chron han court", []),
    ("zhi_exile", 805, "永贞元年十一月（805）", "政治", "韦执谊在两王被贬数月后外贬崖州",
     "王伾、王叔文八月出贬后，韦执谊仍一度为相，至十一月贬往崖州。《通鉴》记他此前曾在部分政务上反对王叔文。",
     "《通鉴》记崖州司马，《旧唐书》韦执谊本传作崖州司户。这里保留一致的地点与先后。", {xian:"在位时贬韦执谊", zhi:"去相位外贬崖州", wang:"此前已经贬往渝州"}, "chron court succession", []),
]
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", eid(key), year=date, sortYear=year, kind="历史事件", category=category, title=title,
        body=body, impact=impact, people=list(roles), peopleRoles=roles, sources=evidence(keys), objects=objects)

titles = {
    shi: "李实如何把旱情报到德宗面前",
    pi: "王伾如何在东宫、翰林和内廷传递消息",
    zhi: "韦执谊从翰林近侍到中书宰相",
    ci: "卫次公两次参与起草继承文书",
    yu: "刘禹锡从杜佑幕府到永贞外贬",
}
chapters = {
    shi: [
        ("由宗室入仕到军府留后", "李实是道王李元庆玄孙，以门荫入仕。曹王李皋在洪州和山南东道任职时曾用他为幕僚。李皋死后，新帅未到，李实一度暂掌军务。《旧唐书》记军士不满衣食待遇而起乱，他离开军镇回京，后来转入司农官署。", "court chron", "shi_jingzhao", [de, han]),
        ("既为司农卿，又兼京兆尹", "贞元十九年，德宗令李实兼京兆尹，司农卿仍是其原职。朝廷置于他手中的既有原职，也有京师与畿县行政。若要了解遇旱时谁报告收成、谁负责收钱收粮，应看京兆职掌。史书记朝廷信任李实，也保留了对其施政的不同评价。", "court chron de", "shi_jingzhao drought_year", [de, han]),
        ("庄稼长势怎样影响征收", "史书记德宗询问疾苦，李实说虽旱而田谷尚好。征收继续时，有百姓拆卸屋材、出售麦苗。李实本传写作贞元二十年，《通鉴》在上年末叙相关负担。韩愈的奏状也说部分租赋曾获豁免，仍有人无力应催，各材料所述范围需要辨别。", "court chron drought", "drought_year tax_pressure", [de, han]),
        ("讽谣与御史奏状走了两条路", "成辅端用讽谣说百姓卖田园、房材，李实以其议论政事上报，成辅端受到重处。韩愈则用奏状向德宗请求缓收未缴税钱与草粟。市井讽言、京兆报告、御史进言是灾情被看见的几种方式。它们的后果也可以分别在史传和文章中查找。", "court chron drought", "tax_pressure hanyu_petition", [de, han]),
        ("顺宗朝如何追究京兆施政", "805年李实被贬通州长史，诏书责其聚敛。史传写有人对贬令表示称快。记载给出朝廷处置，但本地有多少户迫于债税变卖财产，史书并未逐户细列。与同月禁宫市和罢进奉对读，能看到对主管人的处置与改变通行做法各有时间。", "court succession chron", "shi_exile palace_ban", [shun, han]),
        ("缓缴、豁免与罢进奉", "韩愈请求把未缴的部分延到下一年蚕麦之后。顺宗后来发出的诏令涉及禁常贡外进奉，并另有蠲免旧欠。三者各有对象和时间。李实的京兆经历让这些区分具体起来：一户当期应缴什么、是否迟缴、地方又如何安排进献，是几类不同问题。", "drought succession record chron", "hanyu_petition stop_monthly return_pardon", [de, shun, han]),
    ],
    pi: [
        ("由书法进翰林、到东宫任事", "王伾是杭州人，早年为翰林侍书待诏，后来兼侍皇太子书。传记把这段履历和王叔文以棋进东宫并叙。两人同在东宫活动，但前期职名和擅长的事各有区别。李诵尚为太子时，近侍获得的是接近储君的机会，还没有中书宰相的权限。", "court record chron", "stroke shun_succeeds", [shun, wang]),
        ("太子到皇帝，侍从职任随之变化", "顺宗病中即位，王伾由东宫旧人进入新朝的翰林及侍从安排。诏令和史书分别记他授左散骑常侍与翰林职任，日期叙法有出入。先理解他同皇帝及其他宫廷人员原有关系，后来就更容易看懂为什么传递意见的工作会落到他身上。", "court succession chron", "shun_succeeds zhi_chancellor", [shun, wang, zhi]),
        ("进柿林院要经过哪些人", "《旧唐书》与《通鉴》均叙王伾能到柿林院，和李忠言、牛昭容接触，王叔文常在翰林，韦执谊则任宰相。内廷意见可能由这些人物分别传递、讨论与发布。史书带有明显的政争立场，具体官职和出入场所仍是可用于对读的线索。", "court chron record", "zhi_chancellor fiscal_transfer", [wang, zhi, shun]),
        ("为王叔文请复翰林职任", "王叔文由度支盐铁副使升户部侍郎时被去翰林职。王伾曾上疏请求，最后王叔文只获间日入翰林，未保有学士名。官阶升转与宫中通行权限在这次任命中方向不同。书面上的官职和能否持续进入关键议事地点，都是当时争夺的资源。", "court chron", "shence_block fiscal_transfer", [wang, shun]),
        ("失去原有的议事渠道", "王叔文因母丧离职后，史书叙王伾继续请求让他回任，未能得到认可。几个月内太子先册立，再依制代办军政，中书也更换若干宰相。理解王伾处境，应观察这些已经实施的任命，而不能只从传记所录彼此褒贬推出全部因果。", "court chron record_end", "heir shence_block monitor", [wang, shun, xian]),
        ("和王叔文在同日被贬", "太上皇移居、改元之后，王伾和王叔文在同一命令下外贬。王伾赴开州作司马，王叔文贬渝州作司户。二人职位、贬地和后续经历分开。正式即位礼随后才举行，从一连串诏令可以辨明朝廷换位时哪些人先失去职务。", "court succession chron", "era_change two_wangs xian_succeeds", [wang, shun, xian]),
    ],
    zhi: [
        ("进士出身，曾与德宗唱和", "韦执谊进士及第，又应制策，做过右拾遗，二十多岁即入翰林。《旧唐书》记德宗与他唱和诗歌、命他作佛像赞，他因此与东宫及王叔文相识。这里有文学和制诰事务，也有人与宫廷的交往，不能仅凭晚年贬谪解释这段早期官历。", "court chron", "zhi_chancellor", [de, wang]),
        ("任宰相后承办内外事务", "顺宗即位二月，韦执谊由吏部郎中任同平章事，王叔文在翰林和内廷参与议事。传记把朝廷政令的外部承行写到韦执谊，也记两人开始互相信任。由此可看出，讨论政策、编办诏令与正式为相在顺宗时期有不同的人员和渠道。", "court chron succession", "zhi_chancellor fiscal_transfer", [shun, wang]),
        ("商量处置羊士谔时出现分歧", "《通鉴》说羊士谔议论王叔文政事，王要重处，韦执谊反对，最终改为贬官。书中也记韦执谊不同意王叔文处死刘辟，刘辟后来回到西川。韦继任宰相后仍有独立意见；现有例子可用来说明处置上的具体差别。", "court chron", "zhi_chancellor shence_block zhi_exile", [wang, shun]),
        ("立储与监国怎样改变中书", "李纯先册为太子，继而奉制处理军国事。杜黄裳等新入中书。史传称杜黄裳是韦执谊的岳父，二人对何时请太子代政曾有分歧。亲属关系与朝廷职位同时存在，不能据亲属身份推定两人会对监国持同一意见。", "chron succession court", "heir monitor", [shun, xian]),
        ("由每日政事到《日历》", "宪宗即位后，韦执谊仍在相位一段时间。他以监修国史的身份奏请史官编撰《日历》。这里指为编史保留逐日记录，并非给百姓颁发历法。可把史馆日历和韩愈后来撰述的《顺宗实录》相参，理解一朝政事怎样留下不同层次的记录。", "chron succession record", "xian_succeeds record_diary", [xian, han]),
        ("几个月后才离开相位", "王伾、王叔文八月被贬，韦执谊到十一月才贬往崖州。《通鉴》与《旧唐书》本传写的贬官官名不一，对时间和地处崖州的线索可以并读。这个先后显示人事变化有几轮，宪宗新朝的处置不能简化为同一天撤去所有旧人。", "court chron", "two_wangs zhi_exile", [wang, pi, xian]),
    ],
    ci: [
        ("由渭南出入州县和幕府", "卫次公是河东人，年轻时以进士入仕，曾任崇文馆校书郎、渭南尉，也进过严震的幕府。州县行政、幕府文书与后来在翰林参与拟诏是几类经验。他早年并未一直留在内廷；熟悉文章和政务，是史书所见其官历的一条线。", "guard chron", "death", [de, shun]),
        ("先经谏官而进入翰林", "贞元八年，朝廷由地方官署征卫次公为左补阙，随后兼任翰林学士。补阙可以进谏，翰林还要承办公文、拟写朝廷重大文书。经历这些职任，解释了德宗病逝时内廷为何急召他与郑絪等办理遗诏。传记所见并非临时从军中择人。", "guard de chron", "death shun_succeeds", [de, shun]),
        ("在遗诏议论中明确储位", "德宗去世时，李诵病重，内廷有人说继承者未定。卫次公指出李诵是嫡长太子，人心所系；如有不得已，也应循其子广陵王。郑絪等支持，拟遗诏得以进行。史书保存其意见，主要支持他在遗诏形成中的角色，难以列尽当时所有发言。", "guard chron record", "stroke death shun_succeeds", [de, shun, xian]),
        ("宣遗诏与即位礼分别举行", "德宗死后召人拟诏，次日宣遗诏，李诵负病出见，随后于太极殿行即位礼。拟诏者的作用在于参与确认程序和写成文书。李诵正式即位又需别的官员奉行礼仪。分开这些环节，可以理解临时议政怎样进入朝廷可见的仪式。", "guard succession chron record", "death shun_succeeds", [de, shun]),
        ("再拟一份立储文书", "顺宗朝，卫次公又同郑絪、李程、王涯等奉召草立太子制。广陵王由淳更名为纯，随后册立。这一次文书指明的是新储君，和正月遗诏确认在位者有别。以后李纯奉监国制、受传位诏，各环节另有文书和明确时点。", "guard chron succession", "heir monitor abdication", [shun, xian]),
        ("从掌文书到史馆与外任", "卫次公后来知制诰，又曾兼任史馆修撰。他在陕虢任地方官时见有减免钱款的记载，后出任淮南节度。这些履历可与805年拟诏并读：参与重大文书使他留名于朝局，也不能概括他所有任事。地方百姓与河渠财赋仍是另一阶段所涉事务。", "guard succession", "heir record_diary", [de, xian]),
    ],
    yu: [
        ("从科举进杜佑幕府", "刘禹锡字梦得，贞元九年登进士，又登宏辞科。杜佑任淮南节度使时招入幕，刘禹锡负责文书，后来随杜佑入京作监察御史。行政文书和文学修养有交集。这串任职有助于理解他在顺宗朝为何进入财赋文案部门。", "han chron", "du_appointed fiscal_transfer", [du, shun]),
        ("御史后来为什么经手财赋", "顺宗朝王叔文参与度支盐铁，正式主使是杜佑。刘禹锡任屯田员外郎，判度支盐铁案。官署和使职不能简单合在一起，实际办理的事包括审核钱物文案。史书对人员结交尤其着墨，仍可从任命看清谁是正使、谁是副使、谁办文书。", "han court chron", "fiscal_transfer", [du, wang]),
        ("与柳宗元、韦执谊的往来", "《旧唐书》记刘禹锡与韦执谊相善，也同柳宗元参与顺宗朝议事。这些联系在政局更替后成为传记解释外贬的线索。读诸人时宜先核对职位和具体政事，再读史书对群体的评价；同被后人并称，也不能当成每次都以同一身份行动。", "han court chron", "zhi_chancellor fiscal_transfer", [liu, zhi, wang]),
        ("首道贬命写的是连州刺史", "宪宗即位之后，九月先外贬数人。刘禹锡拟任连州刺史，柳宗元拟任邵州刺史。这个命令距二王被贬已有时日，和八月的处置不可合为同日。两人后来著名的贬所，也不是首道诏令中的去处。", "han chron", "two_wangs liu_first_exile", [xian, liu]),
        ("赴任路上改为朗州司马", "《旧唐书》记刘禹锡在赴连州途中再贬。《通鉴》于十一月记他改到朗州为司马，柳宗元则改为永州司马。刺史转为司马改变了职任和任所，史书将它作为进一步处置。沿着先后两条事件，可避免把贬地和任命混作一事。", "han chron", "liu_first_exile liu_second_exile", [xian, liu]),
        ("朗州生活留下怎样的文艺线索", "传记说刘禹锡在朗州长期写作，又曾留意当地祭祀与民间歌唱，写仿楚辞的新辞。材料表现的是传记怎样记其接触当地声音，不能由此把当地流传的歌都归为刘禹锡创作。后来的诗文有自己的创作年月，应与顺宗朝的任命文书分别读。", "han chron", "liu_second_exile", [liu, xian]),
    ],
    shun: [
        ("储位长期受到宫廷事务牵动", "李诵的储位早于即位二十余年。建中兵变后，他曾随德宗幸奉天，《旧唐书》记他在守城时督励禁军。贞元初郜国公主案牵涉太子妃的家人，德宗曾责问太子，经李泌进言后未换立。到贞元末年，太子同侍读讨论宫市，王叔文又劝他顾及储位。守城、受责和议政是他长期居东宫时面对的不同处境。", "succession east chron court", "@v266_east_palace stroke", [de, "t_libi", wang]),
        ("退居兴庆宫以后", "顺宗在传位诏中规定自己称太上皇，另以诰发布命令，后迁兴庆宫。改元诰还立良娣王氏为太上皇后；她是宪宗生母。宪宗正式即位后，朝廷仍为德宗办理山陵。次年正月，顺宗在兴庆宫去世。本纪分别记顺宗、德宗的身后礼仪，不能把同年办理的山陵和太上皇经历混为一事。", "succession chron record_end", "abdication era_change xian_succeeds chongling", [de, xian, ci]),
    ],
    de: [
        ("旱后租税如何进入天子的奏报", "贞元末京畿遇旱，史书记京兆尹李实仍向德宗说庄稼长势良好。韩愈说虽有蠲免，不少未缴户仍遭催征，请待明年蚕麦再收。李实传和《通鉴》系年有别，韩愈贬阳山的叙法也有异，宜分别查奏状的内容、地方报告和受贬经过。", "chron court drought han", "drought_year tax_pressure hanyu_petition", [shi, han]),
        ("在位最后几个月的继承难题", "太子李诵先患病，德宗临终时两边情况一度不通。德宗死后，翰林拟遗诏时有人提出储位尚议，卫次公等主张仍从既定太子。由去世、宣诏和即位三步看，宫中消息和既有储君身份怎样影响一次交接，比只列两位皇帝的年份更具体。", "guard succession chron record", "stroke death shun_succeeds", [ci, shun]),
    ],
    han: [
        ("在旱饥奏状中区分蠲免和缓缴", "韩愈奏称，一部分税已减免，余下未缴人户仍遭催征。他请求缓到来年蚕麦有收获，提出的是延后征收。对于他贬阳山的缘由，《通鉴》将言旱接在贬命前，《旧唐书》本传还强调论宫市。两源叙述不全同，奏状本文则可以直接读到。", "drought han chron court", "hanyu_petition tax_pressure", [shi, de]),
    ],
    wang: [
        ("杜佑主使、王叔文为副的分工", "顺宗时杜佑领度支、盐铁转运，王叔文任副使。刘禹锡参与财赋文案。这种任命把正式主使、副使和具体办案人分开。史书带有很强的政争评价，对这些职任逐个核对，有助于将关于个人意图的判断与史载任命本身分开。", "succession chron court han", "fiscal_transfer", [du, yu, shun]),
        ("军队未交接与本人后来离职", "范希朝奉命赴奉天接掌京西神策行营，原部将领没有前来，韩泰返回报告。王叔文后来因母丧离职，几个月后同王伾相继被外贬。夺取兵权的谋划、命令未能执行与随后新君即位，是时间上相连而权限不同的几件事。", "chron court succession", "shence_block monitor two_wangs", [shun, pi, xian]),
    ],
    liu: [
        ("赴邵州之前，贬地改为永州", "永贞元年九月，柳宗元先贬邵州刺史，刘禹锡先贬连州刺史。十一月朝廷再下命，柳宗元改为永州司马，刘禹锡改朗州司马。后来两人的文章与贬居经验有关。先读任命与迁转的次序，才能确定四个州名分别属于谁、处在何时。", "chron han court", "liu_first_exile liu_second_exile", [yu, xian, wang]),
    ],
}

for pid, sections in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=titles[pid], dek=person["summary"], sections=[], sources=[])
    article = tables["articles"][pid]
    prefix = f"{pid}_v270_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for number, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{number}", title=title, text=body,
                                        kind="史实与解读", people=people,
                                        events=[eid(link) for link in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for part in article["sections"] for source in part["sources"]])
    extend(person, "sources", article["sources"])

shun_article = tables["articles"][shun]
revised_sections = {
    "v43t_shunzong_s1": ("从储位到病中即位",
        "李诵长期居储位，曾随德宗经历奉天之围。贞元二十年九月患病失语。德宗去世后，朝中有人质疑谁能承继，卫次公等主张仍依储位。李诵带病出见，朝廷宣遗诏，于贞元二十一年正月在太极殿举行即位礼。病情影响接见群臣，史书还记百官隔帘奏事。翰林、内侍和中书办理事务的位置不同，王伾能进内院与李忠言等传递意见，韦执谊则在外朝以宰相身份办理政务。理解这条路径，可以看清诏令从议论到奉行要经过哪些人。",
        "guard succession chron record court", "stroke death shun_succeeds zhi_chancellor", [de, ci, xian, pi, zhi]),
    "v43t_shunzong_s2": ("宫市、进奉和租欠怎样分别处理",
        "宫市先受禁，丹凤楼大赦再申禁令并限制额外进奉，盐铁每月进钱在次日另行停止。六月又有按项蠲欠诏。宫市涉及京城采购，常贡和月进关系中央与地方供给，租欠则是百姓要缴的旧款。次序可用实录和本纪核对，地方执行的实况仍须查其他材料。同在二月，朝廷还下令贬京兆尹李实；三月又放出宫女和教坊女乐，命亲族领归。前一事关乎京畿主官，后一事改变宫中相关人员的处境。两项均可核对发令先后，宫人归家以后的生活仍少有记录。",
        "record succession chron court", "shi_exile palace_ban stop_monthly palace_release return_pardon", [han, wang, du, shi]),
    "v43t_shunzong_s3": ("范希朝到了奉天，诸军为何没来",
        "顺宗朝命范希朝统领京西神策诸镇，韩泰辅之。掌管神策军的中尉得讯后命各地将领不交兵。范希朝到奉天，所期诸将没有到来。由人事任命到实际调度，还须看将士仍向谁领命、原有统军者是否交接。同一时期杜佑名义上主管度支和盐铁，王叔文为副使，刘禹锡办财赋文案。军权重新归属的命令未获施行，财计相关任命却有各自的奏报与职名。史书所记这一结果，也可和王叔文在朝廷所掌财计职务对照。",
        "chron succession court", "fiscal_transfer shence_block", [wang, pi, xian]),
    "v43t_shunzong_s4": ("立储、监国和传位各有一道文书",
        "广陵王李淳先立为太子，改名纯，随后举行册礼。七月顺宗让皇太子代办军国政事，帝位当时仍属于顺宗。八月先下传位诏，次日颁诰改称永贞，初九李纯在宣政殿即位。以各文书与仪式核对，可看清先交政务、再传帝位的时点。",
        "succession chron record_end", "heir monitor abdication era_change xian_succeeds", [xian, zhi, ci]),
    "v46-depth": ("传位后分批调任与贬逐",
        "王伾和王叔文八月先被贬，韦执谊仍任相一段时间。九月柳宗元与刘禹锡先贬为外州刺史，十一月又贬司马。韦执谊同在十一月去相位，但史书对他的贬官名存异。把这些命令按月排列，能看出参与顺宗朝政务的人分别在什么时点离开中枢。",
        "court chron han succession", "two_wangs liu_first_exile liu_second_exile zhi_exile", [wang, pi, zhi, liu, yu]),
}

for section in shun_article["sections"]:
    if section["id"] in revised_sections:
        title, body, keys, events, people = revised_sections[section["id"]]
        section.update(title=title, text=body, people=people,
                       events=[eid(link) for link in events.split()], sources=evidence(keys))
extend(shun_article, "sources", [source for section in shun_article["sections"] for source in section["sources"]])
extend(tables["people"][shun], "sources", shun_article["sources"])

overviews = [
    ("v43t_yongzhen", "顺宗朝的宫市、进奉与政务调整",
     "805年正月，李诵在贞元年号下即位。二月大赦重申禁宫市、限制额外进奉，随后罢盐铁月进。朝中又调整财赋任命，京西神策军的交接尝试未能执行。",
     [shun, wang, pi, zhi, du], [records, edicts]),
    ("v43t_shunzong_transfer", "李纯立储、监国与受禅",
     "805年春李纯立为太子，七月奉命代办军国事，八月顺宗传位。传位次日颁诰改元永贞，八月初九李纯在宣政殿正式即位。",
     [shun, xian, wang, ci], [edicts]),
]
for key, title, body, people, items in overviews:
    event = tables["events"][key]
    event.update(title=title, body=body, people=people, objects=items)
    extend(event, "sources", evidence("chron succession record_end"))

period = "贞元末至永贞"
relations = [
    (de, shi, "由司农卿兼为京兆尹的宗室官员", "任其兼京兆尹、听其报灾情的皇帝", "李实贞元十九年起兼京兆尹。", "court chron"),
    (de, ci, "参与拟遗诏的翰林学士", "卫次公奉召为其拟遗诏的皇帝", "805年正月，德宗去世后召翰林写遗诏。", "guard chron"),
    (shun, ci, "先赞成立太子继位、后参与拟立储制的翰林", "卫次公主张承继并在其朝拟诏的皇帝", "分别见德宗遗诏和后来拟立储制。", "guard chron succession"),
    (shun, pi, "由东宫侍书转任翰林的近臣", "王伾由侍书到参与传递意见所奉的皇帝", "王伾曾任太子侍书，后参与内廷联络。", "court record chron"),
    (shun, zhi, "由吏部郎中升同平章事的宰相", "805年授他相位的皇帝", "顺宗朝韦执谊在中书承办相关政务。", "court chron succession"),
    (shun, yu, "任屯田员外郎并办理财赋文案的官员", "刘禹锡参与度支盐铁事务时的皇帝", "《旧唐书》记刘禹锡判度支盐铁案。", "han court"),
    (shun, du, "在新朝领度支、盐铁转运的宰相", "命其主财赋的皇帝", "805年三月杜佑兼领度支与盐铁转运。", "succession chron"),
    (xian, pi, "受位期间被贬开州的东宫旧人", "王伾被贬时受位的新君", "传位诏下后王伾被贬。", "succession court"),
    (xian, zhi, "即位后数月仍在相位、后贬崖州的宰相", "新朝贬他往崖州的皇帝", "十一月韦执谊被贬。", "court chron"),
    (xian, yu, "即位后两度外贬的屯田员外郎", "两度贬逐刘禹锡的皇帝", "先连州刺史，后朗州司马。", "chron han"),
    (xian, wang, "受位之际被贬往渝州的财计官", "王叔文被贬时承继帝位的皇帝", "八月王叔文贬渝州司户。", "court succession chron"),
    (xian, ci, "参与拟立其为太子的翰林学士", "卫次公参与拟立太子制的储君", "广陵王李淳受立太子时更名为纯。", "guard chron"),
    (shun, shi, "在即位之初被贬的京兆尹", "下命贬他任通州长史的皇帝", "贪暴聚敛是贬令事由。", "court chron succession"),
    (wang, pi, "在翰林与内廷之间为其传话的近臣", "王伾为其传话并曾疏请复职的同僚", "两人的早期东宫职掌与805年职任有别。", "court chron"),
    (wang, zhi, "由其引荐并后来有政务争执的宰相", "助其入相、后来意见分裂的翰林与财赋官", "韦执谊反对王叔文重处羊士谔。", "court chron"),
    (du, yu, "原任淮南幕府、后参与财赋文案的幕僚", "曾辟他入淮南幕府的主帅", "其幕府经历在顺宗朝任屯田员外郎之前。", "han court"),
    (liu, yu, "同参与议事、先后受两次贬命的同僚", "同受两次外贬、最后转永州的同僚", "柳宗元改永州，刘禹锡改朗州。", "han chron"),
]
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

for ruler, people, keys in [
    (de, [shi, ci], "chron court drought guard"),
    (shun, [pi, zhi, ci, yu, shi, du], "chron court guard han record record_end"),
    (xian, [pi, zhi, yu, wang, ci], "chron court guard han record_end"),
]:
    ctx = tables["reignContexts"][ruler]
    extend(ctx, "events", [eid(key) for key, _, _, _, _, _, _, roles, _, _ in rows if next(iter(roles)) == ruler])
    extend(ctx, "people", people)
    extend(ctx, "sources", evidence(keys))

for ruler, links in [
    (de, ["shun_succeeds", "chongling"]),
    (shun, ["death", "two_wangs", "xian_succeeds"]),
    (xian, ["heir", "monitor", "abdication", "era_change"]),
]:
    extend(tables["reignContexts"][ruler], "events", [eid(key) for key in links])

data["version"] = 244
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
