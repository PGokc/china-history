#!/usr/bin/env python3
"""Trace Baoli petitions, transport, poetry and the succession of Wenzong."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (253, 254)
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
    return key[1:] if key.startswith("@") else "v280_" + key

refs = dict(chron="v279_chron", jing="v279_jing", bo="v276_bo", pei="v275_pei",
            bai="v60_jts166", yuxi="v274_liu", eunuch="v279_eunuch")
for key,title,url,note in [
    ("wei","《旧唐书》卷一百五十九·韦处厚传","https://zh.wikisource.org/wiki/舊唐書/卷159",
     "记韦处厚在翰林任事、为李绅贬调及文宗即位所进意见。"),
    ("liu","《旧唐书》卷一百六十一·刘悟、刘从谏传","https://zh.wikisource.org/wiki/舊唐書/卷161",
     "记刘悟死后军务移交、朝堂异议和刘从谏由留后获授节度。"),
    ("zai","《旧唐书》卷一百八十·朱克融、李载义传","https://zh.wikisource.org/wiki/舊唐書/卷180",
     "载朱氏在卢龙的短期继承、李载义领镇及相关称名。"),
    ("wen","《旧唐书》卷十七上·文宗纪","https://zh.wikisource.org/wiki/舊唐書/卷17上#文宗",
     "记文宗原名涵、更名昂及宝历末受册。"),
    ("reply","《答李德裕丹扆箴诏》","https://zh.wikisource.org/wiki/答李德裕丹扆箴詔",
     "韦处厚代拟敬宗诏答，载于《全唐文》，可与编年所录六篇题旨分读。"),
    ("toast","白居易《醉赠刘二十八使君》","https://zh.wikisource.org/wiki/醉贈劉二十八使君",
     "写席间赠诗，刘禹锡的酬作与此互参。"),
    ("answer","刘禹锡《酬乐天扬州初逢席上见赠》","https://zh.wikisource.org/wiki/酬樂天揚州初逢席上見贈",
     "诗题明记扬州席上见赠，便于厘清赠诗和酬诗的次序。"),
    ("early_poems","《刘宾客文集》外集卷一·翰林白二十二学士见寄诗一百篇因以答贶",
     "https://upload.wikimedia.org/wikipedia/commons/6/66/SSID-12899186_%E5%8A%89%E8%B3%93%E5%AE%A2%E6%96%87%E9%9B%86_%E5%86%8A3.pdf#page=27",
     "文集影印可见白居易任翰林时寄诗，刘禹锡作答，补充扬州见面以前的往来。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


jing, wen, pei, bai, yuxi = "t_jingzong","t_wenzong","t_peidu","t_baijuyi","t_liuyuxi"
deyu, shen, bo, feng, shou = "t_lideyu","t_lishen_tang","t_libo_yuanhe","t_lifengji","t_wangshoucheng"
wangbo, guo, wang, jiang, lwu, zhu = "t_wangbo","t_guo_yian","t_wang_gongxi","t_lijiang","t_liuwu_zq","t_zhukerong"
wei, liu, zai, zhang, ku = "t_weichuhou","t_liucongjian","t_lizaiyi","t_zhangzhongfang","t_cuifa_hu"
advice, east, canal, poems, handoff, justice = (eid("obj_"+k) for k in ("advice","east","canal","poems","handoff","justice"))
materials, audience, court, office = "v279_obj_materials","v279_obj_audience","v279_obj_accession","v279_obj_office"
hebei = "v277_obj_hebei"

profiles = [
    (wei,"韦处厚","翰林学士，议改赦文，宝历末参与拟定即位礼",
     "宝历元年为贬官量移进言。敬宗遇害后，参与商定对外告示与江王的即位仪节，文宗随后任他为相。",
     "量移为对迁谪官员移近或改变贬任的安排。","wei chron wen","韦处厚怎样从改赦文议到拟定即位仪节",None),
    (liu,"刘从谏","刘悟之子，先权领昭义，后获授节度",
     "刘悟去世后，其子刘从谏在军中谋求接掌。朝廷内部对昭义能否承袭有分歧，先授留后，次年正式授节。",
     "刘悟卒月在《通鉴》与本传所系不同，先后交接可互校。","liu chron jing","刘从谏怎样从暂领昭义走到正式受节",lwu),
    (zai,"李载义","卢龙军将，朱氏短期继承后接掌军镇",
     "朱克融在军变中遇害，军中一度推朱延嗣。后来李载义与其弟杀延嗣并暂领军务，朝廷于宝历二年授卢龙节度。",
     "《旧唐书》敬宗纪记本名再义，授节度时赐名载义。","zai chron jing","李载义获授卢龙之前，军中怎样两度换人",None),
    (zhang,"张仲方","宝历年间谏议大夫，就囚狱与竞渡用工进言",
     "曾与李渤等论鄠县崔发被拘一事。朝廷下诏造竞渡船后，又同言官论耗费，船额因此减半。",
     "谏官进言、诏书改动和实际工程量各有证据。","bo chron jing","张仲方在崔发案和竞渡船之议中如何进谏",None),
    (ku,"崔发","鄠县县令，因拘中使而被系御史台",
     "先处置县外争执，事后发现所拘是中使。朝廷拘崔发；赦令发布时他遭内官殴打，经多次进言，后来获释。",
     "县官执法、中使身份及赦令适用时间是几项不同的问题。","chron jing","崔发为什么在大赦时仍被关押",None),
]
for pid,name,call,summary,note,keys,title,parent in profiles:
    put("people",pid,name=name,call=call,summary=summary,note=note,parent=parent,dynasty="tang",
        era="唐敬宗、文宗时期",kind="人物",temple="",reign="",sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (advice,"李德裕《丹扆六箴》与敬宗答诏","迟朝、进献与游幸，六篇箴文各在劝什么",[jing,deyu],
     "六篇各有题目\n\n825年浙西观察使李德裕献六箴。《资治通鉴》列宵衣、正服、罢献、纳诲、辨邪、防微。它们分别谈朝见时刻、服御、珍玩进献、听取劝谏、任用近人和出行风险。\n\n箴文用什么来说理\n\n箴文以往事警劝当朝，时或援引较早君主的故事。史书所录为节文，论旨可循各篇题名核对，再同宝历年间确实出现的朝会、出游、营建记录对照。\n\n皇帝怎样答复\n\n敬宗颁诏答复，承认箴言用意。诏答可证明收到并回应，不足以凭此断定宫廷已全面改行；具体结果要从其后每次安排查。",
     "据《资治通鉴》所录六篇题旨和敬宗答诏。","chron reply jing"),
    (east,"裴度论东都行幸的准备","从一路行宫到洛阳官署，为什么计划没有付诸出行",[jing,pei],
     "准备先到了哪一步\n\n敬宗欲往东都洛阳。裴度本传及编年载，曾命官员察看宫阙和途中行宫。有人直接劝帝不要动身，准备工作仍一度继续。\n\n为何说要把官署也算进去\n\n裴度承认唐设两都原可备巡幸，同时指出宫阙、军营和沿途设施久未整治，不能临时仓促启用。行幸除皇帝住处，还牵涉百官随行、役工、运输与供给。\n\n最终怎样收场\n\n史传说敬宗听取徐加完葺之议后改变主意，未赴东都。此前察看与后来没有动身两件事可同时成立。筹备耗费没有逐项账册，不能把整个拟议工程计成已支出。",
     "据《资治通鉴》宝历二年与《旧唐书》裴度传。","chron pei jing"),
    (canal,"王播奏开扬州漕河","旧漕河水浅时，如何给运粮的船找另一段通道",[jing,wangbo],
     "为什么要开河\n\n宝历二年王播奏报扬州城内旧漕河水浅，船走得慢，影响运粮期限。他提出由古七里港一带开河，经过禅智寺桥接旧官河。\n\n奏报和工程完成有何分别\n\n《旧唐书》敬宗纪记规划长度为十九里，工役经费拟由盐铁使府设法支应，朝廷准奏。这里可知路线、理由和获准经过。工程是否逐段照办、何时通水，还须另查。\n\n与诗人的扬州如何并读\n\n同年通常也被用来系白居易和刘禹锡在扬州唱和。诗歌见席间相赠，官书见粮运和河道。两种材料都写扬州，不宜把诗人的行程限定到奏议提出的这段河道。",
     "据《旧唐书》敬宗纪宝历二年正月。古地名保留史书称法。","jing toast answer"),
    (poems,"扬州席上白居易与刘禹锡唱和","白居易先赠诗，刘禹锡如何用自己的诗来回应",[bai,yuxi],
     "两首诗哪一首为赠、哪一首为酬\n\n白居易写给刘禹锡的是《醉赠刘二十八使君》。刘禹锡作《酬乐天扬州初逢席上见赠》回答。诗题和文集可用来辨认两首作品及当事人。\n\n为什么都提到久经迁转\n\n赠诗写对刘禹锡受贬与虚掷光阴的感慨，酬诗以长期离开旧地和归来所见回应。写到沉舟、病树时，诗人又转向眼前继续生长的景象。诗中的年数和比喻不能当作逐年官历。\n\n“初逢”能够确定到哪里\n\n这次唱和通常系宝历二年。题中的初逢能标示所写席间相逢，不能仅凭一题认定两人此前从未见过。《刘宾客文集》另有篇题写白居易任翰林学士时曾寄一百篇诗，刘禹锡作答。寄诗可以证明两人早有交往，是否更早会面仍应另据材料。",
     "据两首原诗及《刘宾客文集》影印，参照两人官历。","toast answer early_poems bai yuxi"),
    (handoff,"宝历末宫中之变与文宗受册","绛王短暂主持、江王入宫到正式即位各差几步",[jing,wen,wei,shou,guo],
     "敬宗遇害后的最初命令\n\n宝历二年十二月敬宗遇害。编年称刘克明等矫称上意，令绛王李悟暂理军国事务。绛王一度出见百官。该项安排短暂，也没有经过后来的正式册立。\n\n江王为何另受册命\n\n枢密使、神策军中尉等另迎江王李涵入宫。裴度摄冢宰，韦处厚参与议定告示与劝进、册立办法，史书又记以太皇太后名义册命。李涵即位后更名李昂。\n\n三宫称谓怎样变化\n\n文宗尊母萧氏为皇太后，原敬宗生母王氏称宝历太后，郭氏仍为太皇太后。继位、改名和给两宫定新称呼各有记录，改元太和另在后续。",
     "据《资治通鉴》宝历二年末与《旧唐书》敬宗、文宗纪。","chron jing wen wei"),
    (justice,"鄠县崔发案与赦令","县令拘中使、赦日殴囚和最后释放为何要分别判断",[jing,ku,zhang,bo,feng],
     "最初在县内发生什么\n\n崔发以鄠县县令身份处置一起争执，事后认出所拘的人是中使。皇帝命御史台收系崔发。案情涉及地方官执法和内廷使者身份。\n\n为什么赦令公布后仍在议\n\n大赦当日崔发被内官群殴，仍被收押。李渤认为拘中使与殴御囚都应依规则看，两件事发生在大赦前后。张仲方也质疑赦令是否适用于崔发。\n\n最后是谁提出什么理由\n\n李逢吉等承认崔发拘使有不当，也以老母忧病劝皇帝宽宥，崔发随后获释。判责、赦免与为母宽宥是几项不同论由，不能把释放读成最初指控全被撤销。",
     "据《资治通鉴》宝历元年正、二月。","chron jing bo"),
]
for oid,title,subtitle,people,body,note,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note=note,sources=evidence(keys))


def event(key,year,when,category,title,body,impact,roles,keys="chron jing",objects=(),joint=False):
    phase = "宝历元年" if year == 825 else "宝历二年"
    civil = f"{year}—{year+1}" if when == "十二月" else str(year)
    put("events",eid(key),year=f"{phase}{when}（{civil}）",sortYear=year,kind="历史事件",category=category,
        title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=list(objects))
    extend(tables["reignContexts"][jing],"events",[eid(key)])
    if joint:
        extend(tables["reignContexts"][wen],"events",[eid(key)])


event("year",825,"正月","政治","敬宗行郊祀并改元宝历",
      "敬宗在长庆四年即位，次年正月南郊行礼并颁赦，始用宝历年号。",
      "由长庆四年承统读到宝历元年改元，可辨两种纪年下的事序。",
      {jing:"行郊祀、赦天下并改元"},objects=[court])
event("cuifa_jail",825,"正月","社会","鄠令崔发拘中使，被系御史台",
      "鄠县县令崔发听说有人殴打居民，差人拘来询问，随后认出是中使。敬宗命将崔发收系。",
      "地方官处理争执、对方身份获明及交御史台是相接的几个环节。",
      {jing:"命收系崔发",ku:"处置争执后被拘"},objects=[justice])
event("cuifa_beaten",825,"正月","社会","大赦当日崔发遭内官殴打，仍被拘",
      "编年记颁赦当日，崔发与其他囚人站在金鸡下，被内官殴打。随后官府仍将他收回御史台。",
      "赦前事件和赦日的殴囚，是谏官后来区分的两部分。",
      {jing:"命崔发复系御史台",ku:"遭殴并仍被拘"},objects=[justice])
event("wuchang",825,"正月","政治","鄂岳升武昌军，牛僧孺出领",
      "牛僧孺多次求出，朝廷将鄂岳升为武昌军，以其为节度使。",
      "原有观察区名称、升军和相臣出镇发生在同一任命。",
      {jing:"任牛僧孺为武昌节度","t_niusengru":"出领武昌"})
event("salt_again",825,"正月","经济","王播重新兼领盐铁转运，谏议未获采纳",
      "内廷诏命王播兼盐铁转运使，谏官数次进言，敬宗仍予任命。",
      "兼领财计和当年所进财物各有记载。可与前一年王播求复使职并读。",
      {jing:"准王播兼领盐铁",wangbo:"复领盐铁转运"})
event("six",825,"二月","文化","李德裕献《丹扆六箴》，敬宗下诏答复",
      "李德裕以宵衣、正服、罢献、纳诲、辨邪、防微六题规劝。敬宗颁诏答复。",
      "诏答可确认朝廷收到并回应进言，不能据此断定六项政务已改变。",
      {jing:"下诏答复",deyu:"献六箴"},"chron reply jing",[advice,audience])
event("cuifa_freed",825,"二月","政治","李渤、张仲方及宰相进言，崔发获释",
      "李渤论赦前事和赦后殴囚，张仲方就赦令适用进言。后来李逢吉等以其老母忧病求宽，敬宗放崔发归家。",
      "官员先后给出不同理由。释放发生在多次谏议之后。",
      {jing:"准放归家",ku:"获释放",bo:"议赦前后",zhang:"就赦令进言",feng:"以其母忧病进言"},"chron jing bo",[justice])
event("hui_title",825,"三月","文化","唐遣使册回鹘新可汗",
      "朝廷遣于人文册回鹘曷萨特勒。回鹘可汗更替与前朝太和公主和亲是前后不同阶段。",
      "册使确认的是此时的继任者，不能用来替代821年和亲礼。",
      {jing:"派册使"},"chron jing")
event("pardon_move",825,"四月","政治","韦处厚进言，朝廷改赦文，李绅获量移",
      "赦文原未涵盖尚未量移的贬官。韦处厚指出这样会连带阻隔其他人。敬宗令改文，李绅由此移江州长史。",
      "端州之贬与其后量移分属不同命令。修改条款影响的也不只一人。",
      {jing:"命改写赦文",wei:"就受益范围进言",shen:"得从端州移江州"},"chron wei jing",[office,justice])
event("extra_silk",825,"七月","经济","王播进盐铁羡余绢，编年另记常入不足",
      "王播以盐铁使身份进献大量绢帛。编年将羡余接连进奉与常额收入不足并记。",
      "羡余为进献名目，不能由所进数量反推正常收入或真实结余。",
      {jing:"在位时收到进献",wangbo:"进羡余绢"})
event("boat_order",825,"七月","经济","敬宗命造竞渡船，张仲方等谏减船额",
      "诏令造船并把材料运到京师。言官就运费和用度进谏，造船数量由二十减半。",
      "史书所记是原定规模和调减，实际造船支出未见逐项账册。",
      {jing:"下诏后减额",wangbo:"奉诏安排造船",zhang:"就耗费进谏"},objects=[materials])
event("liu_death",825,"秋","政治","刘悟死，昭义军府先议暂领者",
      "刘悟去世后，刘从谏利用其遗表请掌军务，史书记一度未发丧。幕僚贾直言进言后才公布。",
      "刘悟本传记九月卒，编年记八月，故以秋系之。暂理和授节还有后续。",
      {jing:"在位时昭义面临交接",lwu:"在镇去世",liu:"谋接军府"},"chron liu jing",[hebei])
event("wuzhao_case",825,"秋冬间","政治","三司审武昭案，查问涉及宰相的指摘",
      "武昭在谈话中说要加害李逢吉，为人告发。朝廷命三司审讯，编年记有人试图牵连李程，证人茅汇拒绝附会。",
      "武昭受处置可考。不能由审问涉及李程，推定他参与密谋。",
      {jing:"命三司审讯",feng:"受威胁的一方","t_licheng_tang":"在审讯中受到牵扯"},objects=[justice])
event("hot_spring",825,"十一月","社会","敬宗赴骊山温汤，数名言官此前劝阻",
      "敬宗想赴骊山，李绛、张仲方、张权舆等进谏未获采纳。敬宗赴温汤，当日还宫。",
      "谏言所用前代故事与本次出行事实需分别查核。",
      {jing:"赴骊山并于当日还宫",jiang:"此前进言",zhang:"此前进言"},objects=[advice])
event("liu_interim",825,"十二月","政治","廷议昭义继承，刘从谏先获留后",
      "李绛等认为昭义与河朔不同，建议另派主帅。朝廷未采其议，刘从谏先获授留后。",
      "留后明确了当时过渡安排，826年授节度另有命令。",
      {jing:"授留后",liu:"获留后",jiang:"建议另派节帅",feng:"参与朝议",shou:"参与朝议"},"chron liu jing",[hebei])
event("pei_returns",826,"正月","政治","裴度自兴元入朝，敬宗未采信诋毁",
      "裴度入朝前后有人以图谶、宅地附会其意。编年记敬宗不采其说。",
      "谣言与宫廷任命须区分。二月才重新授裴度相衔。",
      {jing:"未采指摘",pei:"自兴元入朝"},"chron jing pei")
event("pond",826,"正月","社会","敬宗纪记征诸军丁夫浚池修殿",
      "朝廷征调军中丁夫入宫浚池、修殿。《旧唐书》敬宗纪记丁夫二万人。",
      "该数字为本纪所载。军士被派作工程与官军作战是不同役使。",
      {jing:"调军人参与宫廷工程"},"jing",[materials,east])
event("canal",826,"正月","经济","王播奏开扬州新河，以缓旧漕河浅阻",
      "王播称扬州城内旧漕河水浅、运粮延误，提出由七里港一带经禅智寺桥接官河，朝廷准奏。",
      "本纪记的是路线、规划和批准。完工与实际运量需另核。",
      {jing:"准开河",wangbo:"奏议路线和工役筹支"},"jing",[canal])
event("pei_back",826,"二月","政治","裴度在京复任同平章事",
      "在正月入朝后，裴度于二月获任司空、同平章事。",
      "824年裴度曾在外镇加相衔，本次是本人入京后授任。",
      {jing:"任裴度入相",pei:"由外入京后受命"},"chron jing pei",[east])
event("henghai",826,"四月","政治","李全略死，李同捷在横海自领留后",
      "李全略去世，其子李同捷原任副大使，父死后自行主持横海，试图得到朝廷承认。",
      "军中实际管领与获授旌节分开。相关交涉延至文宗朝。",
      {jing:"在位时横海自领军府"})
event("east_plan",826,"三月","经济","东都行幸议及修葺宫阙、行宫，后来未行",
      "敬宗欲赴洛阳，先令官员察看宫阙及途中行宫。裴度论及军营、官署等久未整备，建议准备充足再行。三月诏停修缮，召回已派出的卢贞，此行最终未成。",
      "查看、修缮预算和实际出发是不同阶段。",
      {jing:"拟赴东都后停行",pei:"说明宫阙和沿途准备"},"chron jing pei",[east,materials])
event("liu_granted",826,"四月","政治","刘从谏由昭义留后转为节度使",
      "朝廷令原留后刘从谏为昭义节度副大使、知节度事，编年将这一任命简称为授节度使。",
      "去年允其留后，今年才授节度。可同此前朝议另派主帅的意见比较。",
      {jing:"授昭义节度",liu:"由留后获正式官命"},"chron jing liu",[hebei])
event("zhu_family",826,"五月","军事","卢龙军乱，朱克融及其子延龄遇害",
      "幽州军中变乱，朱克融和儿子朱延龄遇害。部众一度推朱延嗣主持。",
      "军中短期另立在前，朝廷对后来领镇者的任命在后。",
      {jing:"在位时卢龙军变",zhu:"在兵变中遇害",zai:"当时在军"},"chron jing zai",[hebei])
event("games",826,"六月","社会","教坊及诸军在宫中演杂戏，史书记有人受伤",
      "内廷召左右军、教坊、内园参与表演。赛事中有人受伤，史书记活动到夜间才结束。",
      "宫廷娱乐有不同人员参加和役使。此条可作为某一次活动记载。",
      {jing:"在宫中观看活动"},objects=[audience,advice])
event("popular_lecture",826,"六月","文化","敬宗赴兴福寺听沙门俗讲",
      "编年记敬宗赴兴福寺观看僧人文溆俗讲。",
      "俗讲可面向更广听众。该条可确定到寺观看，讲词内容未见本条保存。",
      {jing:"赴兴福寺观俗讲"})
event("inner_reserve",826,"六月","经济","敕取左藏金银转内藏，以便给赐",
      "敬宗下令将左藏部分金银移存内藏，编年说用于便利给赐。",
      "库房之间划转与新征财赋不同。实际给谁还需查另外的赏赐记录。",
      {jing:"命移存金银"})
event("zai_interim",826,"夏秋间","军事","李载义在卢龙接掌军务，随后上报",
      "朱延嗣主持军府后，李载义与其弟杀延嗣，延嗣家属多人也遇害。李载义暂理军务，九月奏报。",
      "奏称延嗣之罪属于当事者报告。军中杀人和朝廷任命分别记载。",
      {jing:"在位时收到卢龙奏报",zai:"在军中接掌并上报"},"chron jing zai",[hebei])
event("zai_granted",826,"十月","政治","朝廷授李载义卢龙节度使",
      "李再义暂领卢龙后，唐廷于十月授其节度任命，并赐名载义。",
      "卢龙该年先有朱克融遇害、朱延嗣暂领及李载义接掌，最后才有朝廷诏命。",
      {jing:"正式授节",zai:"由暂理获正式任命"},"chron jing zai",[hebei])
event("yangzhou",826,"冬","文化","白居易与刘禹锡在扬州席上赠诗、酬诗",
      "白居易《醉赠刘二十八使君》写席间感慨，刘禹锡作《酬乐天扬州初逢席上见赠》回应。此次唱和通常系宝历二年冬。",
      "诗题能够确定扬州这次相逢。“初逢”是否指两人生平第一次见面仍有讨论。",
      {jing:"在位时有扬州唱和",bai:"作赠诗",yuxi:"作酬诗"},"toast answer bai yuxi",[poems,canal])
event("jing_dies",826,"十二月","政治","敬宗遇害，刘克明等一度使绛王主持军国事",
      "敬宗在宫中遇害。刘克明等矫称敕意，命翰林草制，以绛王李悟暂理军国事。",
      "敬宗遇害与此后一度发布的命令各有记日。绛王短期出见百官并非完成即位。",
      {jing:"在宫中遇害",wen:"此时仍为江王",shou:"随后参与另迎江王"},"chron jing wen",[handoff],True)
event("jiang_enters",826,"十二月","政治","内廷另迎江王入宫，裴度摄冢宰",
      "王守澄等转而迎江王李涵入宫。原主持军国事的安排随之终止，绛王李悟遇害。裴度随后摄冢宰。",
      "有谁主持过渡与何人最终受册是不同事项。",
      {jing:"去世后宫廷发生交接",wen:"以江王入宫",shou:"参与迎江王",pei:"摄冢宰",wei:"参与商议"},"chron jing wen wei",[handoff],True)
event("wen_ascends",826,"十二月","政治","江王李涵受册即位，更名李昂",
      "江王受册即位，更名李昂。编年记韦处厚参与确定告示、劝进和册立礼。",
      "宝历二年十二月跨公历年。次年改元太和另有诏书。",
      {wen:"受册并更名",wei:"参与拟定仪节",guo:"以太皇太后名义册命",jing:"先于其即位去世"},"chron wen wei",[handoff],True)
event("three_palaces",826,"十二月","文化","文宗尊生母萧氏，王氏称宝历太后",
      "文宗即位后尊生母萧氏为皇太后，原敬宗生母王氏称宝历太后。郭氏仍为太皇太后，三宫所居各有史载。",
      "各称谓对应不同皇亲关系，宝历太后是此次交接之后王氏的称谓。",
      {wen:"尊生母并定宫中名号",wang:"称宝历太后",guo:"位仍为太皇太后"},"chron wen",[handoff,court],True)
event("wei_promoted",826,"十二月","政治","韦处厚由翰林学士入相",
      "文宗受册后，朝廷命韦处厚为中书侍郎、同平章事。",
      "先参与拟定交接仪节，后正式受相职。两件任事分开核对。",
      {wen:"任韦处厚入相",wei:"获授同平章事"},"chron wei wen",[handoff],True)

chapters = {
    wei: [
        ("翰林学士怎样接触内廷政务", "韦处厚在穆宗、敬宗之间已任翰林学士。翰林承接内廷文书，也可能因皇帝询问参与议政。敬宗初年关于授裴度相衔的争论，和敬宗时的改赦文，都能见到他。到宝历末，拟即位文书和主持朝议仍是不同职事，不能因他掌文书便把当夜的禁军调动也归给他。", "wei chron", "@v279_pei_title pardon_move jiang_enters", [pei,jing,wen]),
        ("赦文漏掉的是哪些人", "李绅曾由户部侍郎贬端州司马。宝历元年的赦文只许已经量移的贬官再量移，尚留原处的人反而没有机会。韦处厚以条文的适用范围进言，敬宗下令改写，李绅得移江州。这只是贬调中的一次迁移；李绅先前在朝中的官职和此后恢复任用，还要另按官历追踪。", "wei chron jing", "@v279_li_demoted pardon_move", [jing,shen,feng]),
        ("代拟的答诏能说明什么", "李德裕在浙西作六箴寄入朝中，劝敬宗按时视朝、留意近臣并节制献物。《全唐文》在韦处厚文下存敬宗答诏，口吻为君主答臣，体现翰林草制的职事。诏答允其有过密陈。后来骊山之行仍有数人劝阻未获纳，用这场出行可以检验答诏与具体政务之间的距离。", "chron reply jing", "six hot_spring", [jing,deyu,zhang]),
        ("从一夜处置到正式受册", "敬宗遇害后，绛王李悟一度主持军国事。王守澄等另迎江王入宫，遇到如何向各地发布告示、江王以何种名义即位的问题。韦处厚主张用江王教先告内难已定，再由群臣劝进、太皇太后令册命。先入宫与最终堂上即位相隔数日，这段程序由编年与本纪分日可校。", "chron wei wen", "jing_dies jiang_enters wen_ascends", [wen,guo,shou]),
        ("入相以后还要处理什么问题", "文宗受册后任韦处厚为中书侍郎、同平章事。次年他在延英指出朝议已议定又改变的问题，一度请辞。编年还记裴度和韦处厚奏荐高瑀任忠武节度使；这一案例涉及节度用人的决定如何由中枢提出。即位仪式已完，朝廷如何日常议事及选任地方主帅依然有争议。", "wei chron wen", "wei_promoted wen_ascends", [wen,pei]),
    ],
    liu: [
        ("昭义主帅去世为什么要先核发丧", "刘从谏是刘悟的儿子。宝历元年刘悟死于任所，《旧唐书》本传系于九月，《资治通鉴》系于八月，均在秋天。两书可互证接掌发生在这次丧事之后。刘从谏一度没有立即宣布死讯，贾直言以幕僚身份劝他发丧，镇内所议的接班并不等于朝廷已经正式任命。", "liu chron", "liu_death liu_interim", [lwu,jing]),
        ("李绛为何主张朝廷选人", "昭义军治所在潞州，朝中对于父死子掌的安排有异议。李绛认为这里与长期形成承袭惯例的河朔军镇有别，建议另外选任节帅。另一方担心骤换军帅难顺利推行，李逢吉、王守澄支持使刘从谏继续管领。双方讨论在任命之前，分歧集中于怎样把军中实际权力纳入官命。", "chron liu jing", "liu_death liu_interim", [jiang,feng,shou]),
        ("留后授下来时解决了什么", "宝历元年十二月，朝廷允刘从谏为昭义留后，使他在过渡期间正式管理军务。镇内有人主事的消息和得到这一官命之间隔了数月。把两条时间连起来读，能看见地方先处置丧事，再有中枢就军镇由谁掌管作决定；所授官称也保留进一步任命的空间。", "chron liu jing", "liu_death liu_interim", [jing,lwu,jiang]),
        ("次年官书怎样写他的任命", "宝历二年四月，敬宗本纪记以留后刘从谏为昭义节度副大使、知节度事，加检校工部尚书。编年简记为昭义节度使。两种写法记的是同一道正式授任，详略不同。把这条同留后记载相对照，可以确认身份先有过渡、后有受节，并可避免把前一年朝议日当作授节日。", "chron jing liu", "liu_interim liu_granted", [jing,lwu]),
        ("同一年还有哪些不同的继承路径", "宝历二年的卢龙经历朱克融遇害、朱延嗣暂领和李载义接掌，朝廷最后授李载义。这条与昭义的共同点是地方事实在先、正式任命在后；经过有别：昭义起于前帅去世，卢龙经历先后两次军中易帅。文宗朝又有横海李同捷自领留后的交涉。三镇的官名相近，其处置仍须各读。", "chron jing zai liu", "liu_granted zhu_family zai_granted henghai", [jing,zai,zhu]),
    ],
    zai: [
        ("朱克融遇害之后，军中最先推举谁", "宝历二年五月，幽州军乱，朱克融和子延龄遇害。军中随后推少子延嗣主持，《旧唐书》本纪称为留后。在这次交接中，父子地位都来自镇内的既有军府，朱延嗣能实际任事多久，须用九月的新奏报反查。李载义第一次出现在接掌叙述中是后续阶段。", "zai chron jing", "zhu_family zai_interim", [jing,zhu]),
        ("九月的奏报是怎样一份证据", "史书记朱延嗣任内遭军众不满，李载义与弟弟杀延嗣及其家属。随后李载义暂摄军府，列延嗣的过失上报。朝廷所闻包含胜出一方对事变的陈述；军帅已经换人的结果还可同下一次任命核对。报告的日期、实际动手的日期以及各人所受处分需分别考察。", "chron jing zai", "zhu_family zai_interim", [jing,zhu]),
        ("再义和载义指同一人吗", "《旧唐书》敬宗纪在九月奏报中称李再义，十月记新任节度时又说赐名载义。《资治通鉴》往往直接用后来的载义称他。本传记他为李承乾之后，和帝室散出的支系有关。读同一人任前任后的称名，既可厘清两种书写，也可免把两名分为两个军将。", "jing chron zai", "zai_interim zai_granted", [jing,zhu]),
        ("十月授节，后来为何还能失镇", "敬宗十月授李载义节度副大使、知节度事，编年简称卢龙节度使。文宗时，他参加讨李同捷，并拘送对方前来请援的亲属。到太和五年，卢龙另有军变，李载义被逐，继而入朝。官命确立了当时的职任，后来在镇的权势仍取决于军中各方和朝廷的支持。", "chron zai jing", "zai_granted henghai", [jing,wen]),
        ("两镇授节可以怎样比较", "李载义受命和刘从谏获授昭义，本纪都用节度副大使、知节度事的正式写法。前者从军变后的暂领来，后者从父亡后的留后来。逐条记清人选何时在军中管事、何时获诏，有助于理解敬宗朝如何面对地方已形成的局面，两处各有其先后和朝议。《资治通鉴》分别把昭义和卢龙两地的正式任命系在四月与十月，可据此定位。", "chron jing zai liu", "zai_granted liu_interim liu_granted", [jing,liu]),
    ],
    zhang: [
        ("谏议大夫怎样把县案带入朝议", "鄠县令崔发拘中使后，被收御史台。大赦时内官在囚犯集合处殴打他，朝廷仍拘崔发。张仲方以谏官身份质疑为什么赦令似涵盖天下，却未能使崔发获释。朝中讨论针对赦文如何执行，也触及禁中使者和府县官所处的不同司法位置。", "bo chron", "cuifa_jail cuifa_beaten cuifa_freed", [ku,bo,jing]),
        ("同案的几种说法有何差别", "李渤分辨赦前县令拘中使和赦日内官殴囚的次序，张仲方追问赦令的执行范围。李逢吉等再从崔发老母忧病求宽。这些意见把案情、规则与最后宽宥放在同一场朝议里。崔发最后释放可从编年确定，具体是否处分殴人的内官还需另看有无处置文书。", "bo chron jing", "cuifa_beaten cuifa_freed", [ku,bo,feng]),
        ("二十艘船为什么减成十艘", "敬宗命造竞渡船，并有远途运输用料的安排。张仲方等人质疑所费，编年所记的估算放在转运财计上衡量。皇帝随后减船额一半。原拟船数、言官的费用估算及最后诏改分别来自这次记事；未有完工账目足以给出每船花费。", "chron bo jing", "boat_order extra_silk", [jing,wangbo]),
        ("骊山进谏怎样引用旧事", "宝历元年十一月，敬宗欲赴骊山温汤，李绛、张仲方、张权舆等各进言。与营建竞渡船不同，这次劝谏未能使行程取消，编年记皇帝同日还宫。进谏援引旧事时带有规劝之意，读者仍可抓住两点实况：言官如何争取上达，以及皇帝最终怎样行程。", "chron jing bo", "hot_spring boat_order", [jing,jiang]),
        ("宝历三案怎样并读", "同一个言官在崔发案问赦令，造船议问运输用度，温汤议阻驾。崔发先被拘后获释，船额被下调，温汤之行仍发生。将张仲方的几次发言与各事后文对读，比仅从本传摘一句敢谏更容易看见他的职位能提出什么问题、不同奏议的结果又在哪里分开。张仲方与李渤同时议一事，编年特意记下各自提问，可辨他们怎样从不同角度把案件提到皇帝面前。", "chron jing bo", "cuifa_freed boat_order hot_spring", [ku,jing,jiang]),
    ],
    ku: [
        ("鄠县县令处理的起初是什么事", "崔发任鄠县县令时，听说有人殴打当地居民，令属吏拘来询问。编年记到天黑才知道被拘者为中使。此事开始于县内争执，随后转入关于朝廷使者身份及地方官应如何处置的争论。能查到的是朝廷对崔发的反应，原有争执的完整供案尚未见于本条记载。", "chron jing", "cuifa_jail cuifa_beaten", [jing,bo]),
        ("由鄠县到御史台，牵涉哪些人", "敬宗命崔发收系御史台。其身份由办案的县令转为囚人，处理自己的官署已变。唐代的使者可能带内廷差令，此案也因为相关人员首先被认作普通争执的当事人而有时间差。李渤后来拿这一点与大赦日发生的殴囚相区别，两种责任的时间也不同。", "chron bo", "cuifa_jail cuifa_beaten cuifa_freed", [jing,bo,zhang]),
        ("赦令颁下时为何又有争论", "朝廷行赦时，崔发与其他囚犯一同被带出，史书记录内官群起殴打崔发。事后他再被系押。李渤指出原案发生在颁赦前，殴打囚犯则在赦日。两件事先后牵涉不同当事者，这也是何以不能只按最初拘中使一事概括整个案件。", "chron bo jing", "year cuifa_beaten cuifa_freed", [bo,jing,zhang]),
        ("获释以前有哪些不同说法", "张仲方等质疑赦令推行，李逢吉则以崔发有年老母亲、因其系押忧病为由求宽。皇帝后来释放崔发。他能回家这一结果有编年可查，是否有重新审理、宣告原先拘官有错的程序，则不能据这几句补出。法令适用和个别恩宥可以同时出现在一桩案子的叙事中。", "chron bo jing", "cuifa_freed", [feng,zhang,jing]),
        ("与李绅遇赦量移怎么比较", "同在宝历元年，韦处厚处理贬官赦文的适用时，着眼于原文遗漏尚未迁移的人，修改后的受益者之一是李绅。崔发案讨论的是羁押经历和大赦前后。把两条放在一起可见赦书通过条款和官府执行发生作用。官员被准回家与贬官改任一州，法律后果也各自不同。两次改变都发生在皇帝另有命令之后。", "chron wei jing", "cuifa_freed pardon_move", [jing,wei,shen]),
    ],
    jing: [
        ("东都修缮如何从筹划走到停办", "敬宗欲赴洛阳，卢贞先奉命察看。裴度把营垒、官署、宫阙和行宫一并列入所需准备。三月诏停修东都并召还卢贞。这个处置与骊山温汤形成对照，后者经劝阻仍成行。沿途整办是否完成须按不同工程查考。", "chron jing pei", "hot_spring east_plan", [pei,jiang]),
    ],
    wen: [
        ("从江王李涵到文宗李昂", "李涵原封江王。敬宗遇害后枢密使与神策军中尉等另迎他入宫，经过群臣劝进，继而即位并更名李昂。郭氏仍称太皇太后，敬宗生母王氏改称宝历太后，文宗尊亲生母亲萧氏为皇太后。几项称名变动在宝历二年十二月接连发生。", "chron wen wei", "jiang_enters wen_ascends three_palaces", [jing,wei,wang,guo]),
    ],
    bai: [
        ("扬州宴上的赠诗和回应", "白居易在扬州席间赠刘禹锡一诗，回顾其久经迁转。刘禹锡所作酬诗回写岁月和故友，最后落到舟与树的比喻。两首可由作者、诗题和相答关系互证。题中“初逢”所指的范围仍可讨论，不能据此删去此前已经有的诗书往来。", "toast answer early_poems bai yuxi", "yangzhou", [yuxi,wangbo]),
    ],
    yuxi: [
        ("如何读出酬诗里的回望与转折", "宝历二年冬的扬州席上唱和，是刘禹锡与白居易交往中有诗可读的一次。白诗替他感慨迁谪岁月，刘诗借归来景象过渡到席间借酒振作。诗中说的年数与逐年官历宜分别看。和这一时段漕河奏报并读，可以从诗人与运粮两条线索认识当时的扬州。", "toast answer bai yuxi jing", "yangzhou canal", [bai,wangbo]),
    ],
}

for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v280_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=evidence(keys)))
    extend(article,"sources",[source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

period = "宝历年间"
relations = [
    (jing,wei,"就量移赦文进言的翰林学士","听取他意见改动赦文的皇帝","宝历元年改赦后李绅量移。","chron jing wei"),
    (jing,liu,"由留后转获昭义节度任命的军帅","先授留后、次年授知节度事的皇帝","朝廷此前有另派主帅的意见。","chron jing liu"),
    (jing,zai,"十月获授卢龙节度任命的军将","授职并赐名载义的皇帝","镇内先经历两度变动。","chron jing zai"),
    (jing,zhang,"数次进谏的谏议大夫","听其就造船和崔发案进言的皇帝","曾议赦令及竞渡用度。","chron jing bo"),
    (jing,ku,"由其下令收系、后来获释的鄠县令","命收系、后准其归家的皇帝","一案经历拘中使、赦日复系和求宽。","chron jing bo"),
    (wen,wei,"参与筹定受册仪节、随后入相的翰林学士","受册后任命他为相的皇帝","韦处厚曾议劝进与册命。","chron wen wei"),
    (wen,shou,"参与迎江王入宫的枢密使","受其参与迎入宫中的江王","江王此后正式受册即位。","chron wen eunuch"),
    (wen,guo,"以其名义发布册命的太皇太后","以太皇太后名义受册的孙辈","文宗受册时郭氏已尊为太皇太后。","chron wen wei"),
    (wen,wang,"即位后称宝历太后的敬宗生母","即位后为两宫定尊称的皇帝","王氏由此称宝历太后。","chron wen"),
    (bai,yuxi,"在扬州席上以酬诗回答的诗人","在扬州席上以诗相赠的诗人","赠诗和酬诗各见本人文集。","toast answer"),
    (liu,lwu,"刘从谏接掌军务前任昭义节帅的父亲","在他去世后谋求接掌昭义的儿子","死月异记，继承前后次序明确。","chron liu"),
]
pairs = {(start,end) for start,end,*_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"],row["to"]) not in pairs or row["period"] != period]
for start,end,role,inverse,note,keys in relations:
    data["associations"].append({"from":start,"to":end,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
if not any(row["from"] == liu and row["to"] == lwu and row["kind"] == "father" for row in data["familyLinks"]):
    data["familyLinks"].append({"from":liu,"to":lwu,"kind":"father","sources":evidence("chron liu"),
                                "note":"《旧唐书》在刘悟传后记其子刘从谏接掌昭义。"})
extend(tables["reignContexts"][jing],"people",[wei,liu,zai,zhang,ku])
extend(tables["reignContexts"][wen],"people",[wei,shou,guo,wang])
for ruler in (jing,wen):
    extend(tables["reignContexts"][ruler],"sources",list(refs.values()))
data["version"] = 254
path.write_text(json.dumps(data,ensure_ascii=False,indent=2) + "\n")
