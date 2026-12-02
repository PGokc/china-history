#!/usr/bin/env python3
"""Connect the Tang court's 641–644 diplomacy, frontier choices and succession."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (197, 198)

tai, zhi, cheng, li_tai = "t_taizong", "t_gaozong", "t_lichengqian", "t_litai"
empress, zhang, fang, wei = "t_changsun_empress", "t_zhangsunwuji", "t_fangxuanling", "t_weizheng"
wen, yan, song, lu = "t_wencheng_princess", "t_yanliben", "t_songtsengampo", "t_ludongzan"
simo, yinan, jieli = "t_ashinasimo", "t_yinan", "t_jieliqaghan"
hou, du, shi, ling = "t_houjunji", "t_duruhui", "t_gaoshilian", "t_linghudefen"
map_book, painting = "v224_obj_kuodizhi", "v60_obj_bunian"

new_sources = {
    "t196": ("《资治通鉴》卷一百九十六·唐纪十二", "https://zh.wikisource.org/wiki/資治通鑑/卷196", "641—643年初的唐蕃婚使、诺真水战事、《括地志》进呈与储位纷争。"),
    "t197": ("《资治通鉴》卷一百九十七·唐纪十三", "https://zh.wikisource.org/wiki/資治通鑑/卷197", "643—645年初的东宫审案、立晋王、薛延陀婚议与焉耆战事。"),
    "tib_annals": ("古藏文文献在线｜《吐蕃大事纪年》Pt_1288", "https://otdo.aa-ken.jp/tibetan/archives?p=Pt_1288", "敦煌古藏文写本释读，第11至12行记禄东赞迎文成公主入吐蕃。卷首残缺。"),
    "tibet": ("《旧唐书》卷一九六上·吐蕃传", "https://zh.wikisource.org/wiki/舊唐書/卷196上", "载赞普与禄东赞的使聘、迎亲、继承与唐朝吊祭。"),
    "yinan": ("《旧唐书》卷一九九下·铁勒", "https://zh.wikisource.org/wiki/舊唐書/卷199下#鐵勒", "载薛延陀真珠毗伽可汗夷男的受册、与思摩的冲突及遣使婚议。"),
    "tai_bio": ("《旧唐书》卷七十六·濮王泰传", "https://zh.wikisource.org/wiki/舊唐書/卷76#濮王泰", "可核对魏王府编书人员、月给争论、迁封与出居。"),
    "map_edition": ("中央研究院数位典藏｜《括地志辑校》", "https://ascdc.digitalarchives.tw/collection_8435104.html", "著录贺次君辑校本，所录宜春宫条可见遗文同时记录方位与古迹。"),
    "map_study": ("萧锦华《论隋唐时代的两部地理总志》", "https://www.cuhk.edu.hk/ics/journal/articles/v37p045.pdf", "以遗文和征引研究《括地志》的编纂、进呈、序略与体例。"),
    "gallery": ("故宫名画记｜《步辇图》卷", "https://minghuaji.dpm.org.cn/paint/detail?id=4b24c04a7a544661a1d523b98f74fdd3&topicType=14", "院方图像著录及对阎立本与凌烟阁功臣像的介绍。"),
}
sources = {key: f"v224_{key}" for key in new_sources}
data["sources"] = [record for record in data["sources"] if record["id"] not in sources.values()]
data["sources"].extend(
    dict(id=sources[key], title=title, url=url, note=note)
    for key, (title, url, note) in new_sources.items()
)
sources.update(t193="v221_t193", t195="v223_t195", turk="v221_turk", cheng="v222_cheng",
               annals="v43t_jts3", zhi="v43t_jts4", empress="v60_jts51", wei="v43t_jts71",
               hou="v223_hou", shi="v43t_jts65", museum="v60_dpm_bunian", painting_study="v60_dpm_bunian_debate")

def refs(keys):
    return [sources[key] for key in keys.split()]

def unique(items):
    return list(dict.fromkeys(items))

people = {person["id"]: person for person in data["people"]}
for pid, name, call, era, summary, note, parent, evidence in [
    (li_tai, "李泰", "魏王，后封濮王", "武德至永徽", "唐太宗与长孙皇后所生，曾主持编撰《括地志》。643年储位变动后降封并离京。", "魏王与濮王是先后封号；李泰没有受立为皇太子。", tai, "tai_bio empress t196 t197"),
    (song, "松赞干布", "吐蕃赞普", "七世纪前半", "唐史称弃宗弄赞，曾与唐在松州交兵，后遣禄东赞求婚，641年迎娶文成公主。", "汉文官修史的译名、宫廷礼节与评价须结合成书背景理解。", None, "tibet t195 t196"),
    (lu, "禄东赞", "吐蕃大臣", "贞观至唐高宗时期", "奉松赞干布之命出使唐朝。松赞干布去世后，参与主持年幼赞普时期的吐蕃政务。", "汉文史书多见其使聘与军政活动。后世求婚故事不可据为廷见实录。", None, "tibet t195 t196 museum"),
    (simo, "阿史那思摩", "又称李思摩", "武德至贞观", "突厥阿史那氏，曾随颉利被俘。唐后来册立其为可汗，641年率部渡河，后部众南返。", "册立、渡黄河与撤回唐境是不同阶段。", None, "turk t193 t196"),
    (yinan, "夷男", "真珠毗伽可汗", "贞观时期", "受诸部拥立，又获唐册命。其部与思摩在漠南冲突，并与唐交涉公主婚事。", "册封、交战与婚议先后发生。", None, "yinan t193 t196 t197"),
]:
    if pid not in people:
        people[pid] = dict(id=pid)
        data["people"].append(people[pid])
    people[pid].update(name=name, call=call, era=era, temple="", reign="", kind="人物",
                       summary=summary, note=note, parent=parent, dynasty="tang", sources=refs(evidence))

rows = [
    ("v60t_m01", 640, "贞观十四年闰十月（640）", "军事", "禄东赞奉命到唐请婚",
     "松州交兵后，唐蕃仍有使节往来。按《资治通鉴》，松赞干布在贞观十四年派禄东赞献金与珍玩，请求联姻，唐太宗同意。",
     "使者请婚、朝廷准婚、公主启程分别见于史籍。《步辇图》传统上与接见禄东赞相联系，画卷的年代与归属仍有鉴定分歧。",
     {tai: "同意唐蕃联姻", song: "遣使请婚", lu: "奉命出使", wen: "婚议涉及的唐宗室女", yan: "与后世传世画卷相联系"}, "t195 t196 tibet museum painting_study"),
    ("v43t_wencheng", 641, "贞观十五年正月（641）", "政治", "文成公主入吐蕃",
     "唐命礼部尚书江夏王李道宗持节护送文成公主。吐蕃赞普松赞干布率部迎接，《旧唐书》吐蕃传记会迎于河源。",
     "唐史记使者、护送与迎接三个角色，公主的本名、确切父母和随行物品明细仍缺直接记录。婚盟延续了使聘往来。",
     {tai: "命李道宗持节护送", wen: "启程赴吐蕃", song: "亲迎公主的赞普"}, "t196 tibet annals tib_annals"),
    ("simo_cross", 641, "贞观十五年正月（641）", "社会", "思摩率部渡河，建牙定襄",
     "唐册立阿史那思摩为可汗后，原安置在唐边州的部分突厥部众奉命北迁，641年越过黄河，在故定襄城设牙帐。思摩请求遇薛延陀进攻时允许部众退入长城。",
     "思摩获册在先，部众越河在后；新住地的安全取决于部众选择、漠南形势和唐的援助。",
     {tai: "准其危急时入长城", simo: "率部渡河并建牙"}, "t196 turk"),
    ("nuozhen", 641, "贞观十五年十二月（641年系年）", "军事", "李世勣在诺真水击败薛延陀军",
     "夷男遣其子大度设率军南下，思摩所部退入长城。唐发多路援军，李世勣所部在诺真水击败大度设。",
     "此战与思摩部众迁徙紧密相关。它暂时缓解漠南压力，史书所报兵力与战果数字须另作辨析。",
     {tai: "遣军应援", yinan: "遣大度设率军南下", simo: "遇袭后率部退入长城"}, "t196 yinan turk"),
    ("kuodizhi", 642, "贞观十六年正月（642年系年）", "文化", "魏王李泰进呈《括地志》",
     "李泰采纳王府司马苏勖的建议，延请萧德言、顾胤等撰写地理总志。《通鉴》把进呈系于贞观十六年正月，《旧唐书》李泰传将成书、上表合记在前一年。",
     "原书大部散佚，后世从《史记正义》等书的引文中辑出遗文。阅读今本时可用其中的古地名记录，但须辨明是从哪部文献辑回的。",
     {tai: "收书于秘阁", li_tai: "主持王府修撰"}, "t196 tai_bio map_edition map_study"),
    ("register", 642, "贞观十六年正月（642）", "经济", "下敕核查无籍流动人口",
     "贞观十六年，唐廷下敕清查没有登记在地方户籍中的流动人口，给出到次年年末的办理期限。",
     "户籍关系到州县核定人口与赋役。诏令可以确认办理要求，从人口迁入到正式登记及之后负担，仍要查地方的具体材料。",
     {tai: "下令清查无籍户口"}, "t196"),
    ("diary", 642, "贞观十六年四月（642）", "文化", "太宗询问能否查阅起居注",
     "太宗询问掌记起居注的褚遂良，能否看他所记的君主言行。褚遂良以史官应当记下善恶为由，没有答应；刘洎也指出，君主的举措会被人们记住。",
     "这场问答涉及当时起居记录的用途与谁可以阅读。起居注又与后来整理成册的实录有不同编纂环节。",
     {tai: "询问起居注可否取阅"}, "t196"),
    ("wei_death", 643, "贞观十七年正月（643）", "社会", "魏徵去世，裴氏辞谢部分葬仪",
     "魏徵病卒后，太宗命陪葬昭陵，并赐羽葆鼓吹。其妻裴氏认为这不合魏徵平日俭素之志，辞去所赐仪仗，用布车载柩。",
     "同一场丧礼同时保留了朝廷赐葬与遗属选择的记录。陪葬地能说明礼遇，实际仪仗仍要依家属的处置来看。",
     {tai: "赐陪葬并撰写碑文", wei: "去世并陪葬昭陵"}, "t196 wei"),
    ("gallery", 643, "贞观十七年二月（643）", "文化", "凌烟阁绘二十四功臣像",
     "太宗命将长孙无忌、杜如晦、魏徵、房玄龄、高士廉、李靖等二十四位功臣绘像于凌烟阁。名录既有在世者，也有已故者。",
     "朝廷以题名和绘像纪念功臣。二月入选的侯君集同年又卷入东宫案，两个时间点说明表彰与后来处置可以先后发生。",
     {tai: "下令绘像", zhang: "列名功臣", du: "入选的已故功臣", wei: "入选的已故功臣",
      fang: "列名功臣", shi: "列名功臣", hou: "列名后卷入东宫案", yan: "传统记载中的绘像者"}, "t196 gallery hou"),
    ("hearing", 643, "贞观十七年四月（643）", "政治", "李承乾案发，朝廷命多名官员会审",
     "齐王李祐案牵及纥干承基。承基在狱中告发太子李承乾，太宗命长孙无忌、房玄龄等与有关官署共同审问。",
     "东宫案的审理在另一桩宗室案件之后开始。后修史书对宫廷谈话、个人动机有不同叙事，较可核对的是告发、参鞫与处分顺序。",
     {tai: "命多人参鞫", cheng: "被告发的皇太子", zhang: "参与审理", fang: "参与审理", hou: "被查问的涉案官员"}, "t196 t197 cheng hou"),
    ("depose", 643, "贞观十七年四月（643）", "政治", "承乾被废，东宫与涉案人员受处分",
     "李承乾被废为庶人，随后迁黔州。侯君集、杜荷等被处死，东宫属官也有免职、赦免等不同处置；多次进谏的于志宁获褒勉。",
     "太子、同案者和负责辅导的属官各受不同处置。李承乾此前曾参与监国，监国职务与这次审案是不同经历。",
     {tai: "下诏废太子", cheng: "被废为庶人", hou: "处死的涉案大臣", ling: "免职的东宫属官"}, "t197 cheng hou"),
    ("appoint_zhi", 643, "贞观十七年四月（643）", "政治", "晋王李治受立为皇太子",
     "李承乾被废后，太宗曾考虑魏王李泰。长孙无忌主张立晋王，褚遂良就魏王受宠与兄弟处境提出异议。随后太宗下诏立李治，李泰数日后被降封为东莱郡王。",
     "李治的立储在643年，即位在649年。李泰一度得到立储口头允诺，正式受立的是李治。",
     {tai: "下诏立晋王", li_tai: "未入东宫，后降为东莱郡王", zhi: "受立为皇太子", zhang: "支持立晋王"},
     "t197 cheng tai_bio zhi"),
    ("alliance", 643, "贞观十七年闰六月（643）", "政治", "薛延陀来纳聘财，唐最终取消婚议",
     "唐此前以新兴公主婚约交涉契苾何力归还。夷男遣使纳聘，向诸部征集大量牲畜，运输过沙碛时有损耗并误期。唐最终撤回接使安排，取消婚议。",
     "请婚、纳聘与成婚各有程序。文成公主的婚姻已经举行；新兴公主与夷男的婚议止于交涉。",
     {tai: "撤销婚议", yinan: "遣使纳聘的可汗"}, "t196 t197 yinan"),
    ("yanqi", 644, "贞观十八年八月至冬（644）", "军事", "郭孝恪攻焉耆，唐与西突厥再争其归属",
     "安西都护郭孝恪出兵攻入焉耆，执国王突骑支，留栗婆准摄国事。唐军离开后，西突厥方面派兵来援并先后干预立王。",
     "焉耆在640年曾与唐合势取高昌，数年后选择有所变化。攻下城邑和维持政权归属各有难题。",
     {tai: "令安西都护出兵"}, "t197 t195"),
]
event_ids = {key: key if key.startswith(("v43t_", "v60t_")) else f"v224_{key}" for key, *_ in rows}
events = {event["id"]: event for event in data["events"]}
for key, year, label, category, title, body, impact, roles, evidence in rows:
    eid = event_ids[key]
    if eid not in events:
        events[eid] = dict(id=eid, kind="历史事件")
        data["events"].append(events[eid])
    events[eid].update(title=title, year=label, sortYear=year, category=category, body=body,
                       impact=impact, people=list(roles), peopleRoles=roles, sources=refs(evidence))
events["v60t_m01"]["objects"] = [painting]
events["v43t_wencheng"]["objects"] = [painting]
events[event_ids["kuodizhi"]]["objects"] = [map_book]
events[event_ids["wei_death"]]["objects"] = ["v61_obj_zhaoling_necrop"]
for eid, pid, role, evidence in [
    ("v221_xueyantuo", yinan, "受诸部推戴、获唐册命", "yinan"),
    ("v222_settlement", simo, "受唐任命统领部分颉利旧部", "turk"),
    ("v223_songzhou", song, "派兵进攻松州的赞普", "tibet"),
]:
    event = events[eid]
    event["people"] = unique(event["people"] + [pid])
    event["peopleRoles"][pid] = role
    event["sources"] = unique(event["sources"] + refs(evidence))

readings = {
    tai: [
        ("松州交兵之后，唐蕃如何议婚", "638年唐与吐蕃在松州交兵；吐蕃撤军后求婚交涉继续。640年末禄东赞到唐请婚，次年唐派李道宗持节护送文成公主。史书给使者、护送者和亲迎的赞普安排了不同角色。传世《步辇图》可帮助观察使聘如何被表现，但图像定年和作者归属仍有不同意见。", "t195 t196 tibet museum painting_study", "@v223_songzhou v60t_m01 v43t_wencheng", [wen, song, lu]),
        ("两次迁徙之间，薛延陀与思摩交兵", "638年唐册封夷男两子，随后又安置思摩为可汗。641年思摩率部越河建牙，薛延陀率军南下，思摩退入长城。唐军在诺真水获胜，几年后思摩所领部众仍要求南返。把各部的行止纳入同一时间线，才能看到任命一位可汗与维持其部众两个目标之间的距离。", "t196 yinan turk", "simo_cross nuozhen alliance", [simo, yinan]),
        ("东宫案与新太子受册之间", "643年齐王李祐案牵出对李承乾的告发。太宗命高级官员和中书、门下、大理等参鞫，然后废承乾。太宗原曾考虑李泰，最后在长孙无忌、褚遂良等介入后下诏立晋王李治。李泰后来降封。史书保留了戏剧性的宫中对话，案发、废储、立储的时间则可按诏令和编年核对。", "t196 t197 cheng tai_bio zhi", "hearing depose appoint_zhi", [cheng, li_tai, zhi, zhang]),
    ],
    zhi: [
        ("643年以晋王入东宫，649年才即位", "李治是唐太宗与长孙皇后所生。643年李承乾被废后，太宗曾考虑魏王李泰，长孙无忌主张立晋王。李治受立后，朝廷安排长孙无忌、房玄龄、萧瑀等担任太子师保，又设属官参与辅导。这个过程改变的是皇太子人选，李治到649年才继承皇位。", "zhi empress t197", "hearing depose appoint_zhi", [tai, empress, cheng, li_tai, zhang]),
    ],
    wei: [
        ("临终赐葬，家属仍有自己的安排", "643年魏徵病卒，朝廷赐羽葆鼓吹，命陪葬昭陵。裴氏认为这不合魏徵日常俭素之志，辞去仪仗，以布车载柩。太宗又撰文书石。传记一面记朝廷以什么形式哀荣，一面记遗属怎样遵从死者平日意愿，两个层面的选择都留下了史料。", "wei t196", "wei_death gallery", [tai]),
    ],
    li_tai: [
        ("由诸王改封为魏王", "李泰字惠褒，是唐太宗与长孙皇后所生。列传记他早年先后有宜都王、卫王、越王等封号，636年改魏王。王爵变化不等于每次都到外地实际管事，有些都督职务是遥领。太宗另许他在王府置文学馆，他由此有条件召集文士编书。朝廷之外，诸王府也是当时文人获得任用和协作撰述的场所。", "tai_bio empress", "kuodizhi appoint_zhi", [tai, empress, cheng]),
        ("王府学士如何写出《括地志》", "魏王府司马苏勖建议李泰仿古人引宾客著书，李泰延请萧德言、顾胤、蒋亚卿、谢偃等参与。《通鉴》记642年正月进呈，《旧唐书》本传把成书并上表写在前一年。今天读到的是残文和后人辑校本。追踪这部书要分别看撰写、进呈、藏入秘阁以及后来被其他书引用的过程。", "t196 tai_bio map_edition map_study", "kuodizhi", [tai, cheng]),
        ("迁居与月给如何引发议论", "李泰所领月给一度超过太子，褚遂良认为嫡储与诸王的待遇应照礼制区别，以减轻竞争。太宗也曾命李泰迁居靠近东宫的武德殿，魏徵劝止。津贴和宫殿本来可以是生活安排，在储位已有猜疑时，朝臣也会据此判断皇帝对各王和既立太子的态度。", "t196 tai_bio", "kuodizhi hearing", [tai, cheng, wei]),
        ("口头允诺之后，李治正式受立", "李承乾被废后，太宗一度向李泰表示有意立他。长孙无忌主张立李治，褚遂良质疑兄弟争位会使几方都无安全。最后晋王李治正式受立，李泰解除原有职务，降为东莱郡王，部分王府官员也被调离。口头允诺、正式诏令和降封都应放回当月先后辨认。", "t197 tai_bio cheng", "depose appoint_zhi", [tai, cheng, zhi, zhang]),
        ("离开京师后仍有封号变化", "李泰后改封顺阳王，迁居均州郧乡，贞观二十一年进封濮王。李治即位后又允许为他开府置官属，待遇有所增益。李泰后来卒于郧乡。濮王是他离开京师以后才有的封号，读早年文化活动仍宜用当时称呼魏王。传记保存的赠官与谥号也属于他身后的处置。", "tai_bio zhi", "appoint_zhi", [tai, zhi]),
    ],
    song: [
        ("唐史的弃宗弄赞就是松赞干布", "汉文史籍以弃宗弄赞等译名记吐蕃赞普松赞干布。阅读宜把统治者称号、名字的不同音译和使者所用礼节分清。贞观八年唐廷已接到吐蕃使者，双方互遣人员。此后地图上相邻的青海、松州与高原通道逐渐出现在唐蕃关系的文书里。唐派出的使者冯德遐到达后，吐蕃又遣使随他入唐。", "tibet t195", "@v223_songzhou v60t_m01", [tai, lu]),
        ("交涉与松州战事", "吐蕃最初求婚未成，先对吐谷浑用兵，又进抵松州。唐派军应战，吐蕃随后退兵。唐朝史书把求婚、边境战争与事后的遣使连在一起；关于先前交涉为何受阻，编年史还转述了使者的说法。这些叙述可用于核对先后，至于决策者起兵的全部动机，不宜只取唐方留下的言辞。", "t195 tibet", "@v223_songzhou v60t_m01", [tai, lu, hou]),
        ("派禄东赞请婚，亲迎文成公主", "640年禄东赞赴唐请婚。641年文成公主启程，唐史写赞普到河源迎候，并叙述他与奉命护送的李道宗相见。迎接是两方礼仪和人员交接的一环。正史留下了会迎的大致区域，未留下随队人员名录或逐站行程，后来的路线记忆须结合其自身成书年代。", "t195 t196 tibet", "v60t_m01 v43t_wencheng", [wen, lu, tai]),
        ("婚后仍有国与国的使者往来", "唐太宗从辽东还军后，吐蕃又遣禄东赞到唐。太宗去世后，史书记吐蕃继续遣使，高宗也授松赞干布唐朝封号。公主婚后仍留在吐蕃，遣使、馈赠和册封则由双方政治机构办理。沿事件去读，可以分清婚盟维系的使聘与后续每一次交涉的具体目的。", "tibet", "v43t_wencheng @v43t_taizong_goguryeo", [wen, lu, tai, zhi]),
        ("赞普去世后，幼主与大臣分担事务", "《旧唐书》在永徽元年记松赞干布去世，唐遣使吊祭。其子先卒，孙辈继为赞普，当时仍年幼，史书称政务多委托禄东赞。先前与唐交涉婚事的使者此时在本国主持政务。从王位传承和大臣任事两个层面看，可见吐蕃外交并非仅由一人的婚姻关系维持。", "tibet", "v60t_m01 v43t_wencheng", [wen, lu, zhi]),
    ],
    lu: [
        ("赴长安请婚，之前已有松州交兵", "禄东赞是松赞干布任用的吐蕃大臣。按《资治通鉴》，640年末他奉赞普之命赴唐，以馈赠请求两家联姻。双方在638年已在松州交兵，此后使节交涉继续。禄东赞在这次奉命出使时承担的是谈判任务，公主启程又要由另一道命令和礼仪办理。", "t195 t196 tibet", "@v223_songzhou v60t_m01", [tai, song]),
        ("唐朝所授官名和吐蕃使臣身份", "贞观十五年唐廷授禄东赞右卫大将军。《旧唐书》把任官和拟婚放在一次会见之后记叙，还写到他向太宗作答。这些官号见于唐史，说明唐廷向来使表示礼遇。他在吐蕃的职务和政治权力则要从赞普对其委任、归国后实际任事来了解。敦煌古藏文写本也记禄东赞迎文成公主，能和汉文材料对读。", "t196 tibet tib_annals", "v60t_m01 v43t_wencheng", [tai, song, wen]),
        ("《步辇图》记录的是怎样的题材", "传阎立本《步辇图》常被解读为唐太宗接见禄东赞。画中人物的服色、姿势和所处位置，为后人理解画家如何安排会见场面提供线索。鉴定研究对现存画卷是否原迹、是否摹本有不同意见，画面也没有表现文成公主到达吐蕃的过程。对会见的描述仍可与两部史书核对。", "museum painting_study gallery t196", "v60t_m01", [tai, wen, yan]),
        ("迎亲之后，又以使者身份参与往来", "《旧唐书》记唐太宗结束辽东远征以后，吐蕃又让禄东赞赴唐奉表。贺表用两朝姻亲的措辞表明来使身份，内容也有颂祝和外交礼仪。若把这次使聘与早年的请婚放在一起，可以看见同一个人先商谈婚盟，后来又在新的场合利用既有关系沟通。", "tibet", "v60t_m01 @v43t_taizong_goguryeo", [tai, song]),
        ("继任赞普年幼时主持政务", "松赞干布去世后，孙辈继位。《旧唐书》称新赞普年幼，国事多委禄东赞。史书还记后来的吐蕃与吐谷浑发生战争，唐也收到双方申诉。在他早年赴唐的故事之外，这些记录让人看到他作为吐蕃大臣处理继承与区域政治的一面。唐蕃往来也从使聘扩展到边地争论。", "tibet", "v43t_wencheng @v222_tuyuhun_succession", [song, zhi]),
    ],
    simo: [
        ("从颉利族人到唐边州将领", "阿史那思摩是颉利的族人，武德年间曾到唐朝。629至630年唐与东突厥交战，思摩随颉利被俘。太宗随后任命他为唐将，让他在黄河以南统领部分旧部。对于降附部众，这是一种保留组织的安置。对思摩个人而言，原来的部族地位和唐授官爵逐渐结合。", "turk t193", "@v43t_eastturk @v222_settlement", [tai, jieli]),
        ("受策与渡河的日期不同", "后来唐廷令李孝恭持诏册立思摩，命他率部渡黄河，尝试在漠南重新建立汗庭。一些部众惧怕薛延陀，起初不愿出塞。到641年正月，《通鉴》才记他们越河，在故定襄城建牙。决定由谁统领和数万人如何迁移是两道过程，不能只凭一纸册书判断行动已经完成。", "turk t196", "simo_cross", [tai, yinan]),
        ("诺真水战事从一次边境求援开始", "薛延陀在641年遣大度设南下，思摩退入长城，派使者向唐求援。唐分路调军，李世勣在诺真水击败薛延陀。把迁徙者放在战事里看，双方所争涉及漠南能否作为思摩部众的居住空间，而不仅是几个首领彼此争胜。", "t196 yinan turk", "simo_cross nuozhen", [tai, yinan]),
        ("部众南回，思摩再次入朝", "《旧唐书》记思摩难以安抚部众，他们后来陆续向南渡河，请在胜、夏二州之间分处，唐廷允许。思摩则轻骑入朝，仍受任为将。个人又进入唐廷，部众重新安排住地，两个去向须分别辨认。胜、夏是史书用来标识所请安置地的州名，不能从后世行政区名直接套回。传世材料对于逐户迁移原因与人数都不足，能够看清的仍是向南这一轮迁徙。", "turk", "simo_cross nuozhen", [tai, yinan]),
        ("随军辽东，身后陪葬昭陵", "思摩后来从太宗征辽东，在军中负伤，身后获赠官并陪葬昭陵。《旧唐书》说其墓以白道山为象。军职、墓地与漠南记忆都出现在这一人的履历里。将陪葬礼遇与早先部众南返并读，可以看出荣衔并不能替代对整个部落处境的了解。", "turk", "@v43t_taizong_goguryeo @v61t_m01", [tai]),
    ],
    yinan: [
        ("一部分部落离开颉利，拥立夷男", "夷男是薛延陀首领乙失钵的孙辈。东突厥颉利势衰时，不少部众转而归附薛延陀，推举夷男。唐廷遣乔师望授册，称真珠毗伽可汗。草原诸部的推举与唐发出的册书先后相接，夷男的部众基础不能从唐廷的册命一事推出来。", "yinan t193", "@v221_xueyantuo", [tai, jieli]),
        ("东突厥瓦解后，薛延陀势力向东重新展开", "630年颉利败后，薛延陀移其汗庭，重组草原中部的势力。史书记夷男分两子主南北部，唐廷在638年又分别授以小可汗名号，希望降低权力集中带来的压力。内部的授职分部和唐对各首领的名号安排彼此影响，不能只从一条边界线理解各部关系。", "yinan t195", "@v221_xueyantuo @v43t_eastturk", [tai, jieli]),
        ("思摩北迁后，与薛延陀发生冲突", "641年，思摩率突厥部众渡河建牙。薛延陀随后遣夷男之子大度设南下，思摩退入长城。唐军援助思摩，李世勣所部在诺真水获胜。唐曾册命夷男，此时却出兵支持思摩，这两件事说明朝廷与草原各部的关系会因迁徙与争地重新调整。", "t196 yinan turk", "simo_cross nuozhen", [tai, simo]),
        ("纳聘要由许多部落共同承担", "唐以新兴公主婚约交涉契苾何力归还。夷男随后遣使纳聘，并从诸部征集大量牲畜。牲畜要过长途沙碛，水草不足，损耗与误期随之发生。唐最终取消婚议。读这次交涉时，公主是否成婚、使团是否到达和牲畜是否按期交付是三个可以分别核对的问题。婚约取消后，唐与薛延陀仍继续通过使者交涉漠南事务。", "t196 t197 yinan", "alliance", [tai, simo]),
        ("夷男去世后的继承", "《旧唐书》在贞观十九年辽东相关记载之后写到夷男去世。其子之间发生冲突，拔灼自立，薛延陀随后面对内部离散与邻部、唐军的压力。夷男主持时的分部与对唐交涉并未自动决定后继的稳定。太宗朝末年会重新处理这些部众的归属，须另按年代阅读。", "yinan", "alliance @v43t_taizong_goguryeo", [tai, simo]),
    ],
}

articles = {article["person"]: article for article in data["articles"]}
for pid, entries in readings.items():
    if pid not in articles:
        articles[pid] = dict(person=pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
        data["articles"].append(articles[pid])
    article = articles[pid]
    additions = [
        dict(id=f"{pid}_v224_{index}", title=title, text=body, kind="史实与解读", sources=refs(evidence),
             people=related, events=[key[1:] if key.startswith("@") else event_ids[key] for key in linked.split()])
        for index, (title, body, evidence, linked, related) in enumerate(entries, 1)
    ]
    article["sections"] = [section for section in article["sections"] if "_v224_" not in section["id"]] + additions

wen_chapters = [
    ("公主的封号可以确认，家世记载有限",
     "唐史记太宗以文成公主和亲。她出于唐宗室，具体本名、生年与父母所存材料不足，不能直接从封号判定为太宗亲生女儿。这个限度并不妨碍梳理出使护送及会迎。读者可以分别核对哪些名字来自朝廷记载，哪些身份细节是晚出传统根据公主的地位补写的。", "t196 tibet", ["v43t_wencheng"], [tai, song]),
    ("先有松州交兵，后来再派使请婚",
     "638年吐蕃进抵松州，遭唐军应对后撤兵。贞观十四年末，松赞干布遣禄东赞带馈赠到唐提出联姻，太宗同意。这一段有数年的使聘与边境竞争。外交场合的献礼有明载；史书没有保存使者的完整奏辞，也不能把后世流传的试婚故事逐条对应到当时。", "t195 tibet", ["v223_songzhou", "v60t_m01"], [tai, song, lu]),
    ("641年持节护送，赞普在河源会迎",
     "唐廷命礼部尚书、江夏王李道宗持节护送。按《旧唐书》吐蕃传，松赞干布率部到河源迎接。持节表明李道宗奉朝廷之命，赞普亲迎也有礼仪与政治意义。现有正史材料可以说明主要参与者及大致会迎区域，无法逐站复原队伍行经的路线、停留时间与随行者名册。", "t196 tibet annals", ["v43t_wencheng"], [tai, song]),
    ("使臣入画，公主启程另见史书",
     "故宫博物院所藏传阎立本《步辇图》以唐太宗接见禄东赞为题材。画卷里的人物组织和仪仗可供观察，现存作品是旧迹还是后世摹本，鉴定界有不同意见。它所呈现的是使者会见，不是文成公主的个人像，也没有把她从唐到吐蕃的过程画出来。相关图像宜和记送亲、会迎的史料对照。", "museum painting_study gallery t196", ["v60t_m01", "v43t_wencheng"], [tai, lu, yan]),
    ("从婚后交往到高宗遣使吊祭",
     "婚盟之后，吐蕃继续遣使赴唐。松赞干布去世后，禄东赞在继任赞普年幼时主持政务。《旧唐书》在高宗永隆元年（680）记文成公主去世，并记高宗遣使吊祭。把这几次出使接起来看，可以辨认公主身后的礼仪与早年的议亲属于不同事件。后世关于携经书、工艺或造像的详细传说，各有流传背景，不能用这些清单推定641年全部物品。", "tibet t196", ["v60t_m01", "v43t_wencheng"], [song, lu, zhi]),
]
wen_original = [chapter for chapter in articles[wen]["sections"] if chapter["id"].startswith("v60-")]
for chapter, (title, body, evidence, linked, related) in zip(wen_original, wen_chapters, strict=True):
    chapter.update(title=title, text=body, sources=refs(evidence), people=related, events=linked)
articles[wen]["sections"] = wen_original + [dict(
    id=f"{wen}_v224_6", title="敦煌古藏文写本中的迎亲记载", kind="史实与解读",
    text="敦煌所出古藏文《吐蕃大事纪年》残卷，馆藏编号为 Pt_1288 的部分在第十一至十二行记禄东赞迎文成公主入吐蕃。此处可与汉文列传所记唐廷派李道宗持节护送并读。两个记事角度分别留下迎方与送方角色，可以互相补充。该写本卷首残缺，不能从缺文推定公主的家世或全部行程。",
    sources=refs("tib_annals t196 tibet"), people=[lu, song, tai], events=["v60t_m01", "v43t_wencheng"],
)]
for pid, section_id, linked in [
    (cheng, "t_lichengqian_v222_4", ["hearing", "depose"]),
    (cheng, "t_lichengqian_v222_5", ["depose", "appoint_zhi"]),
    (hou, "t_houjunji_v223_5", ["gallery", "hearing", "depose"]),
]:
    chapter = next(section for section in articles[pid]["sections"] if section["id"] == section_id)
    chapter["events"] = unique(chapter["events"] + [event_ids[key] for key in linked])
    chapter["sources"] = unique(chapter["sources"] + refs("t197"))
for pid in set(readings) | {wen, cheng, hou}:
    article = articles[pid]
    article["sources"] = unique(source for chapter in article["sections"] for source in chapter["sources"])
    people[pid]["sources"] = unique(article["sources"] + people[pid]["sources"])

period = "贞观中后期"
relationships = [
    (tai, zhi, "贞观十七年新立的皇太子", "下诏立其为太子的父亲", "643年由晋王入东宫，649年即位。", "zhi t197"),
    (tai, li_tai, "主持编书的皇子", "父亲", "与长孙皇后所生，642年进呈《括地志》，东宫案后降爵。", "tai_bio t196 t197"),
    (tai, song, "与唐使聘和交兵的吐蕃赞普", "与吐蕃议婚的唐帝", "松州交兵后，双方继续遣使，641年迎娶文成公主。", "tibet t195 t196"),
    (tai, lu, "奉命请婚的吐蕃使臣", "接见使者的唐帝", "640年末入唐请婚，唐授右卫大将军。", "tibet t195 t196"),
    (tai, simo, "获唐册命的突厥可汗", "授其名号并派军支援的唐帝", "641年思摩率部渡黄河，到故定襄建牙。", "turk t196"),
    (tai, yinan, "从受册到交兵的薛延陀首领", "曾使人册立他的唐帝", "641年诺真水交兵，643年两方婚议取消。", "yinan t196 t197"),
    (song, lu, "遣往唐朝的使臣", "派他出使的赞普", "禄东赞赴唐求婚，赞普去世后又参与主持政务。", "tibet t195"),
    (simo, yinan, "争夺漠南控制权的可汗", "移居漠南的突厥可汗", "思摩越河建牙后，双方部众在641年发生冲突。", "t196 yinan"),
]
pairs = {(origin, target) for origin, target, *_ in relationships}
data["associations"] = [link for link in data["associations"]
                        if not (link["period"] == period and (link["from"], link["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=refs(evidence), **{"from": origin, "to": target})
    for origin, target, role, inverse, note, evidence in relationships
)
links = [
    (li_tai, tai, "father", "唐太宗第四子。", "tai_bio"),
    (li_tai, empress, "mother", "长孙皇后所生。", "empress"),
    (zhi, empress, "mother", "长孙皇后所生。", "zhi empress"),
    (wen, song, "spouse", "贞观十五年成婚。", "tibet t196"),
]
link_ids = {(origin, target, kind) for origin, target, kind, *_ in links}
data["familyLinks"] = [link for link in data["familyLinks"] if (link["from"], link["to"], link["kind"]) not in link_ids]
data["familyLinks"].extend(
    dict(kind=kind, note=note, sources=refs(evidence), **{"from": origin, "to": target})
    for origin, target, kind, note, evidence in links
)

context = next(context for context in data["reignContexts"] if context["person"] == tai)
context["events"] = unique(context["events"] + list(event_ids.values()))
context["people"] = unique(context["people"] + [li_tai, song, lu, simo, yinan, zhi, cheng])
context["sources"] = unique(context["sources"] + refs("t196 t197 tai_bio tibet yinan"))

profile = next(item for item in data["dynastyProfiles"] if item["id"] == "tang")
for section_id, addition, evidence in [
    ("tang-world", "从638年松州交兵，到640年末禄东赞请婚，再到641年文成公主入吐蕃，可以顺着史料看见战争和使聘交错发生。同一时期，阿史那思摩部北迁并向唐求援，薛延陀与唐虽曾交战，也曾互遣使团商议婚事。", "t195 t196 t197 tibet"),
    ("tang-government", "642年李泰主持编纂的《括地志》进呈。次年东宫案发，太宗废李承乾、另立李治，魏王李泰随后降封。王府延揽学士和师保议论留下文化与制度线索，皇位次序之外还可追看储君如何被选定。", "t196 t197 tai_bio"),
]:
    section = next(item for item in profile["sections"] if item["id"] == section_id)
    if addition not in section["text"]:
        section["text"] += "\n\n" + addition
    section["sources"] = unique(section.get("sources", []) + refs(evidence))
    profile["sources"] = unique(profile["sources"] + section["sources"])

bunian = next(obj for obj in data["objects"] if obj["id"] == painting)
bunian.update(
    body="故宫博物院藏《步辇图》卷，传统上归于阎立本。画中太宗坐步辇，会见吐蕃使臣禄东赞，人物相对位置、衣饰与仪仗形成会见的秩序。唐史把禄东赞请婚与文成公主启程分记，画卷所画为使者入见的题材。\n\n现存卷是否唐代原迹或北宋摹本，鉴定意见有分歧。就算能够核定画作年代，历史画所呈现的人物仪容与典礼空间也仍经过画家安排。看图时可先辨出步辇旁的随从，再看使臣与其他入见人物如何分列。",
    people=unique(bunian["people"] + [lu, song]),
    sources=unique(bunian["sources"] + refs("gallery t195 t196")),
)
artifact = dict(
    id=map_book, title="《括地志》辑佚", subtitle="魏王府地理总志的传世片段",
    symbol="book.closed", dynasties=["tang"], people=[li_tai, tai],
    body="贞观年间李泰与王府所延学士纂修《括地志》，记州县建置、古地名及山川、古迹。原书大部散佚，今见不少文字是由《史记正义》等书所引转存。贺次君辑校本所录宜春宫等条，可用来比较唐人怎样用州县和里程定位秦汉旧迹。",
    note="辑本是从后出著作回收遗文，原书卷帙和相邻条目的上下文多已失去。阅读一条地名时，可结合引用处上下文和其他地志判断其时代。",
    sources=refs("t196 tai_bio map_edition map_study"),
)
data["objects"] = [obj for obj in data["objects"] if obj["id"] != map_book] + [artifact]
data["version"] = 198
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
