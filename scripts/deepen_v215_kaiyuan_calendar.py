#!/usr/bin/env python3
"""Connect the Kaiyuan calendar transition, court turnover and Hexi recovery."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (214, 215)


def index(key, field="id"):
    return {row[field]: row for row in data[key]}


def store(records, key, identifier, **fields):
    if identifier not in records:
        records[identifier] = {"person" if key == "articles" else "id": identifier}
        data[key].append(records[identifier])
    records[identifier].update(fields)


def unique(values):
    return list(dict.fromkeys(values))


refs = dict(xuan="v43t_jts8", zhang="v240_zhang", yu="v240_yu",
            yi="v240_yi", astro="v240_astro")


def evidence(keys):
    return [refs[key] for key in keys.split()]


sources = index("sources")
for key, title, url, note in [
    ("t213", "《资治通鉴》卷二百一十三", "https://zh.wikisource.org/wiki/資治通鑑/卷213",
     "载开元十四至十七年河西战事、宰辅任免及新历奏进。"),
    ("calendar", "《新唐书》卷二十七上·历志", "https://zh.wikisource.org/wiki/新唐書/卷027上",
     "区分一行留稿、张说奏进和开元十七年颁于有司，并保留历议。"),
    ("ministers", "《旧唐书》卷九十八·源乾曜、李元纮、杜暹传",
     "https://zh.wikisource.org/wiki/舊唐書/卷98", "载三人的历官、边务、府县治理及同朝任免。"),
    ("xiao", "《旧唐书》卷九十九·萧嵩传", "https://zh.wikisource.org/wiki/舊唐書/卷99",
     "可核萧嵩接任河西、延揽幕僚、推荐张守珪及其后入相。"),
    ("hex", "《旧唐书》卷一百零三·王君㚟、张守珪传",
     "https://zh.wikisource.org/wiki/舊唐書/卷103", "保存瓜州、常乐战事和张守珪重建州城与渠堰的叙述。"),
    ("survey", "甘肃文旅｜锁阳城塔尔寺遗址考古",
     "https://www.gswbj.gov.cn/a/2021/06/02/9417.html", "列出城址、寺址、古垦区古渠和墓群，介绍考古工作。"),
    ("canal", "国务院｜第七批全国重点文物保护单位名单",
     "https://www.gov.cn/guoqing/2014-07/21/dqpqgzdwwbhdwmd.pdf#page=119",
     "古渠道遗址单列为唐代遗存，并归入锁阳城遗址。"),
]:
    refs[key] = f"v241_{key}"
    store(sources, "sources", refs[key], title=title, url=url, note=note)

xuan, zhang, yu, yi = "t_xuanzong", "t_zhangshuo", "t_yuwenrong", "t_yixing"
yuan, du, xiao, guard = "t_yuanqianyao", "t_duxian", "t_xiaosong", "t_zhangshougui"
cal, city = "v241_obj_dayan", "v241_obj_suoyang"
people = index("people")
for pid, name, call, summary, note, keys in [
    (yuan, "源乾曜", "开元中前期宰相，曾治京兆",
     "从王府与台省差遣进入中枢，曾治理京兆，支持讨论流户籍帐。朝廷更换多位宰相期间，他长期任职。",
     "源为姓。列传对其清谨与在相位时的作为有不同评价。", "ministers t213 xuan"),
    (du, "杜暹", "从安西入相的开元官员",
     "曾赴西域覆核军务，后来任安西副大都护兼碛西节度使。726年入相，729年因同李元纮议事不合而离开中枢。",
     "暹读 xiān。安西任职和赴西域查案是不同阶段。", "ministers t213 xuan"),
    (xiao, "萧嵩", "接任河西军务并入相",
     "瓜州失守、王君㚟遇害后接掌河西，留用幕僚并荐张守珪主持州城重建。此后入中枢议政，仍一度领河西。",
     "遥领军职和驻在当地领兵可以同时由不同官员承担。", "xiao t213 xuan"),
    (guard, "张守珪", "领军重建瓜州，后掌幽州军务",
     "先在北庭军中历练，瓜州陷落后奉命重筑州城、收合流散居民并恢复水道。后来转任东北，因隐报败绩等事被贬。",
     "珪读 guī。城头设乐与渠堰修复有史传叙述，现存遗迹不足以证实每一细节。", "hex xiao t213 survey"),
]:
    store(people, "people", pid, name=name, call=call, summary=summary, note=note,
          parent=None, kind="人物", dynasty="tang", era="唐玄宗开元年间",
          temple="", reign="", sources=evidence(keys))

events = index("events")
rows = [
    ("dismiss", 726, "十四年四月", "政治", "张说因弹劾罢中书令",
     "崔隐甫、宇文融等弹劾张说，玄宗令源乾曜等审讯。玄宗听取高力士复命后，最终罢张说中书令，其余官爵当时照旧。",
     "次年另有致仕命令。张说去掉执政职务后仍参与文史事务，数年间官职屡有调整。",
     {xuan:"命审张说并罢其中书令", zhang:"受劾后罢中书令", yu:"参与弹劾", yuan:"参与审讯"}, "t213 zhang", []),
    ("water", 726, "十四年七月至八月", "社会", "河南、河北多地大水，魏州报黄河泛滥",
     "七月编年史记河南、河北遭遇大水，居民罹难。八月魏州又向朝廷报告黄河泛滥。",
     "史书记的是区域灾情和具体州的报告，两条记载口径有别。这里的河南、河北是当时对黄河两侧区域的称呼。",
     {xuan:"在位时接到地方灾情"}, "t213 xuan", []),
    ("du", 726, "十四年九月", "政治", "安西副大都护杜暹入相",
     "杜暹时任安西副大都护、碛西节度使，朝廷召他担任同中书门下平章事，参与中枢议政。",
     "本纪重在任命，列传还记他先前赴西域查案及再赴安西的经过。理解其履历需分开差遣和正式职任。",
     {xuan:"召杜暹参与议政", du:"由安西军政职任入相"}, "t213 ministers xuan", []),
    ("blackwater", 726, "十四年", "政治", "黑水靺鞨请置官，渤海起兵相争",
     "黑水靺鞨遣使入唐。唐廷在当地置州并设长史，渤海王大武艺认为往来路线涉及本境，交涉又未先通报渤海，命弟大门艺出兵。大门艺反对，随后奔唐。",
     "黑水使节、渤海出兵和唐廷如何处置大门艺，是不同环节。都督府等名目在本纪、列传与编年史的写法有别，不能直接等同内地州县。",
     {xuan:"接受黑水使节并处置大门艺来奔"}, "t213 xuan", []),
    ("retire", 727, "十五年二月", "政治", "张说致仕，崔隐甫与宇文融离开台职",
     "张说罢中书令后，崔隐甫和宇文融继续上奏，朝官出现结党攻讦。玄宗命张说致仕，崔隐甫免官侍母，宇文融出任魏州刺史。",
     "处分同时涉及弹劾者与被弹劾者。张说次年继续承担集贤院和新历事务，宇文融也再被起用。",
     {xuan:"下诏调整三人职任", zhang:"奉命致仕", yu:"外任魏州"}, "t213 zhang yu", []),
    ("tax", 727, "十五年二月", "经济", "检括以后新到的逃户按白丁例纳租庸",
     "朝廷规定，在劝农使查核和编定之后才迁来的人户，依白丁例交当年租、庸，有征役时可优先差遣。",
     "适用对象是查核以后又迁来的人户。可以和开元十二年归首、纳税和免役的条款对照，观察政策对象如何变化。",
     {xuan:"在位时定新到人户租庸规则", yu:"此前主持检括"}, "t213 yu", []),
    ("silkworm", 727, "十五年五月", "社会", "玄宗令宫中育蚕，夏至向近臣颁丝",
     "编年史记玄宗命宫中妃嫔等育蚕，夏至赐丝给近臣。史书记下活动的主要参与者和颁赐时节。",
     "宫中的实践涉及传统的女功观念和礼俗。史料未留下生产账册，无法据一次赐丝估算宫廷产量或地方蚕桑规模。",
     {xuan:"命宫中育蚕并于夏至赐丝"}, "t213 xuan", []),
    ("guazhou", 727, "十五年九月", "军事", "吐蕃攻陷瓜州，常乐仍守",
     "悉诺逻恭禄、烛龙莽布支等攻陷瓜州，俘获刺史田元献与河西节度使王君㚟之父。吐蕃分兵围常乐，县令贾师顺组织守城，未被攻克。",
     "瓜州州城和常乐县城是两处据点。同一场进攻中两地结局不同，现代遗址也须分别辨认。",
     {xuan:"在位时河西遭到进攻"}, "t213 hex xiao survey", [city]),
    ("horses", 727, "十五年九月", "经济", "唐廷准突厥在西受降城互市马匹",
     "毗伽可汗的使者入唐，并转呈吐蕃邀其出兵的书信。唐廷准在西受降城互市，以绢帛买入马匹，供军旅与监牧。",
     "这是朝廷准许的边市。史书关于用绢数目的概括不能代替逐年成交记录，也不能由此推知民间贸易总量。",
     {xuan:"允许边市买马"}, "t213 xuan", []),
    ("hex", 727, "十五年冬", "军事", "王君㚟死于伏击后，萧嵩接掌河西",
     "护输为被流放的回纥承宗复仇，在甘州南巩笔驿伏击王君㚟。玄宗随后调萧嵩掌河西军务，萧嵩延揽裴宽，并继续用牛仙客处理幕府事务。",
     "瓜州失守是吐蕃进攻所致，王君㚟遇害有另一背景。两件事接连发生，都影响河西的军政交接。",
     {xuan:"改派萧嵩掌河西", xiao:"接任并整顿军府"}, "t213 hex xiao", []),
    ("restore", 727, "十五年冬起", "社会", "张守珪召集流散居民，重筑瓜州并修渠",
     "张守珪奉荐出任瓜州刺史，着手修城。史书还记他收合流散居民、恢复州署和水道。《旧唐书》将渠堰修复放在当地依靠雪水灌田的背景下。",
     "城墙、居民生计和灌溉须分别重建。锁阳城现存古渠可帮助理解绿洲农业，具体渠段的营建年代仍需考古证据。",
     {xuan:"在位时改命守珪治瓜州", guard:"负责筑城、安集与恢复水道", xiao:"推荐张守珪"}, "t213 hex xiao survey", [city]),
    ("draft", 727, "十五年", "文化", "一行去世，张说等奉诏整理新历稿",
     "《新唐书·历志》记一行在开元十五年草成而卒。玄宗命张说与历官陈玄景等整理历术、略例和历议。",
     "稿本、奉诏整理与颁行有各自的纪年。历术保存推算步骤，历议还说明编订者如何讨论旧法。",
     {xuan:"命续整历稿", yi:"留下推历稿本", zhang:"与历官整理新历"}, "calendar yi", [cal]),
    ("old_canal", 727, "十五年正月", "经济", "新汴口壅塞，朝廷动员六州疏旧渠",
     "此前刘宗器提出封旧汴口、从荥泽引河入汴。新渠壅塞后，朝廷遣范安及征发河南府及怀、郑、汴、滑、卫等地人力疏通旧渠。",
     "改汴口与疏旧渠是先后两项工程。编年史记疏浚工期较短，长远成效仍需另据漕运记载。",
     {xuan:"在位时命疏旧渠"}, "t213", []),
    ("lands", 728, "十六年正月", "经济", "宇文融兼领河南北沟渠堤堰事务",
     "朝廷任宇文融兼管河南、河北的沟渠堤堰。宇文融提出利用文献所记九河故道开稻田，并以转用陆运费用经营，为官府取利。",
     "提议、派人兴役和收取收益须分别核对。《通鉴》说工程多未告成，不能把奏议中的收益计作已经入库。",
     {xuan:"派宇文融领沟渠堤堰事务", yu:"任使并提出开稻田"}, "t213 yu", []),
    ("submitted", 728, "十六年八月", "文化", "张说奏进《开元大衍历》",
     "张说等整理完成后奏进新历。《资治通鉴》在这一年八月记奏进及施行，《新唐书·历志》另列次年颁给有司。",
     "奏进和颁给主管官署分别记载，可以对读两书。新历的颁布仍有整稿、官署执行等环节。",
     {xuan:"受奏新历", zhang:"整理后奏进"}, "t213 calendar", [cal]),
    ("counter", 728, "十六年秋", "军事", "瓜州再受进攻，河西与陇右分道应战",
     "吐蕃再攻瓜州，张守珪出兵击退攻势。同时河西与陇右军在渴波谷作战，萧嵩又遣杜宾客在祁连城下应敌。",
     "瓜州守军、河西和陇右各军有不同战场。它们有共同的西北局势，却发生在不同地点和月份。",
     {xuan:"在位时河陇诸军应战", xiao:"统领河西并遣援军", guard:"在瓜州击退来军"}, "t213 xiao hex", []),
    ("charge", 729, "十七年三月", "军事", "信安王李祎攻取石堡城",
     "河西、陇右将领讨论攻城时，多担心地险路远。朔方方面的信安王李祎进兵攻克石堡城，唐廷将其改称振武军。",
     "开元十七年的一次攻克，有别于天宝年间石堡城反复易手和哥舒翰再取。战报所称拓地范围要结合后续据守理解。",
     {xuan:"命与河西陇右同议并改城名"}, "t213 xuan", []),
    ("publish", 729, "十七年", "文化", "《大衍历》自开元十七年颁于有司",
     "《新唐书·历志》将开元十七年记为新历颁给主管机构的起点。它承接一行等人的改历工作和张说奏进的定稿。",
     "历法供官府推算月首、节气与交食，历志还保存了后来不同推算法的复核。729年是采用节点，观测与比较此后仍在继续。",
     {xuan:"在位时颁新历", zhang:"此前奉诏整理并奏进"}, "calendar t213", [cal]),
    ("cabinet", 729, "十七年六月", "政治", "杜暹、李元纮罢相，萧嵩兼中书令",
     "杜暹与李元纮议事不合，先后上奏。玄宗罢两人知政事，撤源乾曜兼任的侍中，任宇文融、裴光庭同平章事，萧嵩兼中书令并遥领河西。",
     "源乾曜仍任左丞相。萧嵩早在728年已受命参与议政，729年是职任再调整。",
     {xuan:"更换中枢职任", du:"离朝任地方官", yuan:"卸侍中，仍任左丞相", yu:"获任同平章事", xiao:"兼中书令遥领河西"}, "t213 ministers xiao", []),
    ("metals", 729, "十七年八月", "经济", "唐廷为遏私铸限制铜、铅、锡交易",
     "因私铸钱币，朝廷限制民间私卖铜、铅、锡及以铜制器，令采得这些金属者由官府收买。",
     "这次从原料和铜器着手，可以与宋璟任内查括恶钱、规定交易用钱对照。不同措施针对铸造与流通的不同环节。",
     {xuan:"在位时颁金属交易限制"}, "t213 xuan", []),
    ("yu_exit", 729, "十七年九月", "政治", "宇文融入相数月后外贬汝州",
     "宇文融使御史李寅弹劾信安王李祎。李祎预先向玄宗说明；弹劾奏入后，玄宗贬宇文融为汝州刺史。",
     "《通鉴》还记朝廷随后议及经费不足。罢相的直接经过、财政争论与宇文融后来再被追查的案件有不同背景。",
     {xuan:"贬宇文融任汝州刺史", yu:"失去相位"}, "t213 yu", []),
]
rows += [
    ("yutian", 725, "十三年", "政治", "杜暹处置于阗王尉迟眺，另立君长",
     "《旧唐书·杜暹传》称于阗王尉迟眺暗中联络突厥等方面。杜暹发兵捕杀尉迟眺及其党众，另立当地君长。",
     "这件事主要由唐朝官员列传保存，书中把行动说成平叛，难以据此还原于阗方面的全部动机。",
     {xuan:"在位时安西方面另立于阗君长", du:"下令处置尉迟眺"}, "ministers", []),
    ("xiao_enter", 728, "十六年十一月", "政治", "萧嵩以河西节度副大使入相",
     "河西诸军与吐蕃交战后，玄宗任萧嵩为兵部尚书、同平章事。萧嵩此前在河西任节度副大使。",
     "这次取得参与政事的资格。次年兼中书令是另一道任命，史书记他后来在中枢遥领河西节度。",
     {xuan:"任萧嵩同平章事", xiao:"由边镇进入宰辅班列"}, "t213 xiao", []),
    ("rotation", 728, "十六年十二月", "军事", "长征兵分五番轮流归家",
     "唐廷下敕，认为长期征戍无明确归期，安排长征兵分五番，每年放一番归家休息，五年授勋。",
     "长征兵的轮换涉及边防常驻和军人回家时间。它和此前宫廷彍骑、长从宿卫的差遣对象不同。",
     {xuan:"下令安排长征兵归休"}, "t213 xuan", []),
    ("ranks", 728, "十六年", "经济", "户籍三年一定，编户分九等",
     "《资治通鉴》在本年记户籍三岁一定，户分九等。户籍与赋役安排有关，官府所见来自地方按期申报。",
     "分等和三年定籍记的是制度周期。新到逃户是否按年纳租庸，还应同前一年另行颁布的条款对读。",
     {xuan:"在位时规定定籍周期"}, "t213", []),
    ("exam", 729, "十七年三月", "文化", "杨玚奏议明经贴试与科第名额",
     "国子祭酒杨玚认为明经、进士名额受限，而通过吏职进身的人数较多。他又批评明经贴试只取生僻字句，主张考常见经文。玄宗认可他的意见。",
     "贴试以遮住经文一部分、令考生补答来测经学。奏疏记的是比较与建议，尚不能由此认定取士名额随后扩大到某个具体数字。",
     {xuan:"认可杨玚关于考试的奏议"}, "t213", []),
    ("inspect", 729, "十七年五月", "政治", "复置十道与两京畿按察使",
     "朝廷恢复十道以及京、都两畿按察使。按察差遣使中枢能够派官跨州查访。",
     "十道与两京周边合列。称按察使反映的是当时的差遣制度，和后来各道常设的观察、节度职任不能直接互换。",
     {xuan:"在位时恢复按察使"}, "t213 xuan", []),
]
order = """
yutian dismiss water du blackwater old_canal retire tax silkworm guazhou horses
hex restore draft lands counter submitted xiao_enter rotation ranks charge exam
inspect cabinet metals yu_exit publish
""".split()
by_key = {row[0]: row for row in rows}
assert len(order) == len(by_key) == len(rows) and set(order) == set(by_key)
for key, year, date, category, title, body, impact, roles, keys, objects in (by_key[key] for key in order):
    store(events, "events", f"v241_{key}", sortYear=year, year=f"开元{date}（{year}）", title=title, body=body,
          impact=impact, kind="历史事件", category=category, people=list(roles),
          peopleRoles=roles, sources=evidence(keys), objects=objects)

objects = index("objects")
store(objects, "objects", cal, title="《开元大衍历》", subtitle="传于历志的唐代历法",
      body="一部历怎样定稿\n\n一行受命改历，于727年去世。张说和陈玄景等整理遗稿，728年奏进，《新唐书》记自729年颁于有司。稿成、上奏和制度执行都有各自的时间。\n\n历志里有什么\n\n改历要推算月首、节气与日月交食。史书记其成果分历术、略例、历议，既有计算办法，也有对旧法的讨论。日食是否发生、在何处可见，以及计算时点是否符合记录，都需要以观测检验。\n\n从哪儿读到它\n\n《新唐书·历志》收录历议及术文，并记后来曾用观测簿比较不同历法的推算。展读此处所见为传世记载，可与天文志中的游仪、日影和报时装置互相参照。",
      note="历法正文与编订经过主要据传世历志。", people=[yi, zhang, xuan],
      sources=evidence("calendar t213 yi astro"), dynasties=["tang"], symbol="doc.text")
store(objects, "objects", city, title="锁阳城遗址与古渠系", subtitle="瓜州绿洲内的城防、聚落和灌溉遗存",
      body="从城墙看到城外\n\n遗址位于今甘肃酒泉瓜州县，保存城址、塔尔寺遗址、古垦区与古渠系、墓群。城垣能说明防御格局；城外渠道和垦区则提示城市赖以维持的水与土地。\n\n为什么要把渠和城一起读\n\n《旧唐书》说瓜州一带少雨，田地利用雪水灌溉。战事后张守珪既修州城，也恢复遭破坏的渠堰。古渠遗存使这件事有可观察的地理背景，无法据此将现存每段水渠归给某次修筑。\n\n两个城名各有来历\n\n瓜州州城与史书所记常乐县城为不同据点。锁阳城可同常乐一带的遗址对读，但不同遗存与文献称呼的对应仍须查各自年代及位置。考古调查能把城址、墓群和渠系放到同一地理范围内，史书则提供某次战乱之后复业的时间线索。",
      note="古渠道遗址归入全国重点文物保护单位锁阳城遗址。", people=[guard, xiao],
      sources=evidence("survey canal hex xiao"), dynasties=["tang"], symbol="building.columns")

chapters = {
    yuan: [
        ("地方差遣与初次入相", "源乾曜由进士入仕，曾任谏议大夫、梁州都督。开元之初，王府吏员犯法，朝廷择人整饬王府属官，他经姜皎举荐出任邠王府长史。开元四年一度参政，很快罢去政事。履历中有王府、州郡与中枢几个不同的办事场所。", "ministers", "dismiss", [xuan]),
        ("皇帝东行时的京兆", "玄宗赴东都，源乾曜以京兆尹留守长安。《旧唐书》用禁中白鹰走失一案刻画他怎样承担地方责任：鹰已死亡，官吏怕被追究，他愿自行请罪。这个故事体现传记对治理风格的评价，京兆尹和留守的职任则说明两京制度如何运作。", "ministers", "dismiss", [xuan]),
        ("京官为何让两子外任", "开元八年复入中枢后，源乾曜见权势之家多求京职，上疏请让自己的两个儿子去地方。朝廷同意，又让一家三人同任京官者依任职资序作调整。官员争取京职，牵涉生活、人际和仕进机会；诏令针对的是近亲集中在京官的情形。", "ministers", "cabinet", [xuan]),
        ("检括户口与地方申报", "监察御史宇文融指出人户逃移和旧籍失实，源乾曜支持将此议交有司讨论。此后朝廷既查客户，又命州县就地安集。支持启动查核并不能说明他主持各地操作；差遣设置、开垦、申报和虚报争议还须读宇文融等人的记载。", "t213 yu ministers", "@v240_register @v240_permit tax", [yu, xuan]),
        ("在张说案中参与审讯", "张说遭崔隐甫等弹劾后，玄宗命源乾曜等同在御史台审理。参与奉诏审讯与发动弹劾是不同角色。最后所下处分罢张说中书令，隔年才又命致仕。源乾曜在两次处分期间仍在中枢。", "t213 zhang ministers", "dismiss retire", [zhang, yu]),
        ("卸侍中后仍任左丞相", "729年中枢调整，源乾曜卸去兼任的侍中，暂仍保有左丞相，后转任太子少傅。《旧唐书》称他清谨，也批评他在张说、李元纮等当政时少作决断。比照谁提议、谁会审以及谁执掌官署，能看到同为宰辅而分量不同。卸兼衔后仍保有左丞相名号，尤其说明官阶、实际议政与礼遇分别有各自的变化。", "ministers t213", "cabinet", [du, xuan]),
    ],
    du: [
        ("由县尉转入法司", "杜暹由明经入仕，任过婺州参军和郑县县尉。地方官任满时，州吏赠纸，《旧唐书》记他只收一小部分。后来任大理评事。传记以这些事标举清慎，地方司法和中央法司的任命则可帮助理解他后来为何受命赴边查案。", "ministers", "du", [xuan]),
        ("先巡碛西，再奉诏原路返回", "716年，杜暹以监察御史赴碛西覆核屯务。安西副都护郭虔瓘等相互上奏时，杜暹已经回到凉州，又奉诏返回查明争议。屯田核查和官员争议是两件差遣。这段往返见于列传，说明西域军府的奏报仍要经中枢审查。", "ministers", "du", [xuan]),
        ("带着中枢官衔赴任安西", "张孝嵩调任太原，杜暹随后奉命赴安西，兼领副大都护。他此前以御史出差，此番则承担驻防和辖内军政。安西都护府所管地域与军镇广阔，写到某一地方的行动时仍须辨认具体州镇及参与者。", "ministers t213", "yutian du", [xuan]),
        ("于阗政权发生更替", "《旧唐书》称于阗王尉迟眺与外部势力谋议，杜暹出兵捕杀尉迟眺及其党众，又另立君长。它展示了安西驻军如何介入地方王位。现有叙述主要出自唐官员的传记，唐廷如何定性和当地各方如何行动仍须分开阅读。", "ministers", "yutian", []),
        ("从安西回到政事堂", "726年玄宗命杜暹由安西入相。三年后杜暹与李元纮议事多有分歧，双方先后上奏，玄宗同时罢两人知政事。源乾曜也卸去兼衔。列传可核任免结果，现有记载不足以还原这段时间每项政务上的争执。", "ministers t213", "du cabinet", [yuan, xuan]),
        ("罢相以后再做地方与留守", "杜暹先出任荆州长史，又历魏州与太原。732年玄宗北巡后，任他为户部尚书，后来又令他留守京师。列传称他调当番卫士修宫城并亲自巡检。对修营所用人力，本纪与赞许诏书所能提供的细节各有范围。玄宗的敕书称工程没有过分劳民，这是朝廷对官员的评价。参与修营的卫士是否因此改换了平日的任务，仍需从实际差遣理解。", "ministers", "cabinet", [xuan]),
    ],
    xiao: [
        ("从台省到边镇", "萧嵩从地方参军、县尉做起，曾任御史与中书舍人，后任宋州刺史、尚书左丞及兵部侍郎。这样的经历横跨监察、制诰、州政与兵部。其接掌河西以前已经任事多年，可以结合边镇危机理解玄宗为何在这个时候调他。面临的是两种紧迫事务，一是让州城重新可守，二是维持军府的日常调度。", "xiao t213", "hex", [xuan]),
        ("河西军府如何交接", "瓜州失守，同年王君㚟在另一次伏击中遇害。萧嵩到任后引裴宽任判官，又继续用熟悉河西军政的牛仙客。幕职官随新旧节度使交接而调整，也有人留任；边帅任命不能替代熟悉仓粮、公文与当地军情的人员。", "xiao hex t213", "guazhou hex", [xuan]),
        ("推荐张守珪重建瓜州", "萧嵩荐建康军使张守珪出任瓜州刺史。筑城、重新收拢流散人口和恢复水道由当地办理。河西指挥机关设在凉州，瓜州州城是另一个地点。两人各有差遣，读清这一层才能明白从任命到重建经过了哪些环节。", "xiao hex survey", "guazhou restore", [guard]),
        ("河西与陇右军各自应战", "728年吐蕃再次攻瓜州，张守珪出兵迎敌。河西、陇右两路在别处作战，萧嵩又遣杜宾客率军在祁连城下迎战。列传和编年史各有纪功侧重，谷名写法也有出入。把各军与各地点对上，才能避免把数次战事读成一次决战。", "xiao t213 hex", "counter", [guard]),
        ("入相后遥领河西", "728年玄宗授萧嵩兵部尚书、同平章事，729年再任中书令。列传记他在中枢仍带河西节度职任，属于遥领。需要区分参决朝政、保有军职与谁在现场办理幕府事务，三者往往由不同人员承担。", "xiao t213", "xiao_enter cabinet", [xuan, du]),
        ("从荐韩休到一同失去相位", "裴光庭死后，玄宗问谁可继任。萧嵩荐韩休，奏议时却多次与韩休意见不合。最终两人均罢知政事。列传描绘两人的处事风格，朝廷任免可另用编年次序核对。萧嵩此前参与河西应急的经验，到了中枢还须面对其他宰相的议政权。", "xiao t213", "cabinet", [xuan]),
    ],
    guard: [
        ("北庭军中的边务历练", "张守珪早年从郭虔瓘在北庭作战。《旧唐书》记他曾从间道入京上书，提出蒲昌、轮台方向的用兵办法。作战记录与他后来在瓜州主持防守的背景相连；北庭、河西和幽州仍是三个不同地区。", "hex", "restore", []),
        ("新到任时州城尚未修成", "瓜州失守后，萧嵩荐张守珪为刺史。他带领余众筑城，施工刚开始便又遇到攻势。两部史书都记他在城头设酒作乐，来军疑有准备而退。这是传世叙事所记的守城办法，考古城垣可以说明选址与构筑，无法核验宴饮经过。", "hex xiao t213", "guazhou restore", [xiao]),
        ("在少雨地方恢复水道", "列传记瓜州少雨，用雪水灌田。战后渠堰受损，史传把修堰与山水带来木材相连。修复用材与祈祷的叙事可分开看。锁阳城古渠与垦区能说明水利和聚落的联系，现存某段水道何时营建要根据考古分期。", "hex survey canal", "restore", [xiao]),
        ("反复防守与州城升格", "州城重建和收集流散人员后，唐廷以瓜州为都督府，命张守珪为都督。728年瓜州再遭进攻，编年史记守珪出兵击退来军。同时陇右、祁连城等另有战斗。可分别对照州城的军政任命和具体战报。", "hex t213", "restore counter", [xiao, xuan]),
        ("由西北转向东北", "张守珪后任幽州长史，承担东北军务。列传在这一部分转而谈契丹、奚和幽州一带的将领。河西的战功可以解释升迁，却不足以用同一套因果解释两处边境的争端。阅读到幽州，需重新辨认军镇、辖属和往来人群。", "hex", "counter", [xuan]),
        ("隐报败绩与奉使查案", "幽州任内，下属冒称上命强令部队出兵，战事先胜后败，列传记张守珪事后隐匿败情，并贿赂奉命查问的牛仙童。事情败露后朝廷以旧功减其罪，贬括州刺史。战报、查核和最后处分需要分别依据文献。监察使者接受贿赂，使首次调查追错责任；后来查出使者受赂，原来的战报与供词也随之失去可信度。", "hex xiao", "counter", [xuan, xiao]),
    ],
    xuan: [
        ("从御史台弹劾到中枢换人", "张说726年遭弹劾，罢去中书令，杜暹等先后参与政事。729年杜暹、李元纮同罢，源乾曜卸去侍中，萧嵩兼中书令。张说退居后仍奉命整理文书和新历。从官职变化可以看出议政资格、书院职事和边方遥领各有安排。", "t213 ministers xiao", "dismiss retire du xiao_enter cabinet", [zhang, yuan, du, xiao]),
        ("瓜州战后为什么连渠堰也要修", "727年瓜州被攻陷，常乐仍守。萧嵩接掌河西后荐张守珪重建瓜州。州城之外，流散居民能否回来和耕田能否得水同样关系到恢复。古渠遗址提供地理背景，修复经过仍须对照史传。", "t213 hex survey", "guazhou hex restore counter", [xiao, guard]),
        ("新历从测候走到官署", "一行去世后，张说、陈玄景等把历稿编成历术、略例和历议。《通鉴》记728年进新历及施行，《新唐书》记自729年颁于有司。可以沿观测、整稿、奏进和颁布几个节点核查。", "calendar yi t213", "draft submitted publish", [yi, zhang]),
    ],
    yu: [
        ("从查客户到管沟渠堤堰", "出任魏州刺史之后，宇文融被召领财政及河南、河北沟渠堤堰等事务。他提出据九河故道营田，把一部分运费转用于经营。编年史记频繁兴工却多未成功。判断财政计划的成效，需区分设差遣、支出人力和收入入库三件事。", "t213 yu", "retire tax lands ranks", [xuan]),
        ("百日相位与财政争论", "729年六月宇文融进入宰辅，九月因弹劾信安王李祎一事外贬。玄宗仍问朝臣如何弥补国用不足。人物任免和政策争论在同年并行，不能仅用国库后来吃紧来倒推先前的各项筹款措施已经成功。", "yu t213", "cabinet yu_exit", [xuan, xiao]),
    ],
    zhang: [
        ("罢中书令后仍整理新历", "张说于726年罢中书令，翌年一度致仕。728年仍兼集贤院学士，又奉命与历官陈玄景等整理一行稿本。当年奏进的新历有历术、略例和历议。《新唐书》记颁于有司从729年开始，张说退出宰辅与继续主持文史分别有记录。", "zhang t213 calendar", "dismiss retire draft submitted publish", [xuan, yi, yuan]),
    ],
}
articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        store(articles, "articles", pid, title=people[pid]["name"], dek=people[pid]["summary"],
              sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [section for section in article["sections"] if "_v241_" not in section["id"]]
    for number, (title, body, keys, links, figures) in enumerate(parts, 1):
        article["sections"].append(dict(
            id=f"{pid}_v241_{number}", title=title, text=body, kind="史实与解读", people=figures,
            events=[link[1:] if link.startswith("@") else f"v241_{link}" for link in links.split()],
            sources=evidence(keys),
        ))
    article["sources"] = unique(article["sources"] + [
        source for section in article["sections"] for source in section["sources"]
    ])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

section = next(section for section in articles[yi]["sections"] if section["id"] == f"{yi}_v240_5")
section.update(text="一行于727年草成后去世。玄宗令张说和历官陈玄景等整理遗稿，分成历术、略例与历议，728年由张说奏进。《资治通鉴》在奏进后记施行，《新唐书·历志》把颁于有司的起点系在729年。后来有人质疑推算法，朝廷又以观测簿比对数种历法。历书的编订、颁行和检验各有凭据。",
               events=[f"v241_{key}" for key in ("draft", "submitted", "publish")],
               sources=evidence("calendar t213 yi"), people=[xuan, zhang])
articles[yi]["sources"] = unique(articles[yi]["sources"] + section["sources"])
people[yi]["sources"] = unique(people[yi]["sources"] + section["sources"])
events["v240_cal_start"]["objects"] = unique(events["v240_cal_start"]["objects"] + [cal])

associations = [
    (xuan, yuan, "主持京兆并长任宰辅", "任其留守京师并参与政事", "源乾曜参与张说案的会审，729年卸任侍中。", "ministers t213"),
    (xuan, du, "任安西副大都护后入相", "召杜暹由安西入中枢", "杜暹于726年入相，729年罢知政事。", "ministers t213"),
    (xuan, xiao, "入相并遥领河西节度", "调萧嵩掌河西并擢任宰辅", "萧嵩于728年入相，次年兼中书令。", "xiao t213"),
    (xuan, guard, "主持重建瓜州的地方军政官", "升其为瓜州都督的皇帝", "瓜州重建之后改为都督府，玄宗任张守珪为都督。", "hex t213"),
    (xiao, guard, "所荐瓜州刺史", "推荐其主持瓜州恢复的河西节帅", "张守珪受命筑城、收合流散居民并恢复渠堰。", "xiao hex"),
]
period = "玄宗开元中期"
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
for origin, target, role, inverse, note, keys in associations:
    data["associations"].append({"from": origin, "to": target, "role": role,
                                 "inverse": inverse, "note": note, "period": period,
                                 "sources": evidence(keys)})

context = index("reignContexts", "person")[xuan]
context["people"] = unique(context["people"] + [yuan, du, xiao, guard])
context["events"] = unique(context["events"] + [f"v241_{key}" for key in order])
context["sources"] = unique(context["sources"] + evidence("t213 calendar ministers xiao hex"))
profile = index("dynastyProfiles")["tang"]
section = next(section for section in profile["sections"] if section["id"] == "tang-government")
addition = "开元中期，张说离开中枢以后仍参与整理一行留下的历稿。历稿草成、奏进与颁给有司有不同纪年。同期河西换帅，萧嵩荐张守珪去恢复瓜州。重筑州城之外，还要安置流散居民、修复渠堰。可以同读历志、边将的列传和锁阳城古渠遗址，了解制度怎样落实到办事机构与地方。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + evidence("t213 calendar hex survey"))
profile["sources"] = unique(profile["sources"] + section["sources"])
data["version"] = 215
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
