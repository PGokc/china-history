#!/usr/bin/env python3
"""Trace early Huichang diplomacy, migrations and domestic government."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (261, 262)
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
    return key[1:] if key.startswith("@") else "v288_" + key

refs = dict(early="v287_ann", yang="v287_yang", jue="v287_jue", chen="v286_chen",
            shi="v285_shi", dey="v283_dey", diary="v287_diary2", zong="v284_zong", relief="v286_ann")
for key,title,url,note in [
    ("ann","《旧唐书》卷十八上·开成五年至会昌二年","https://zh.wikisource.org/wiki/舊唐書/卷18上#開成五年",
     "记武宗初年任免、复税茶、州县官俸和对回鹘遣使。"),
    ("chron","《资治通鉴》卷二百四十六·武宗初年","https://zh.wikisource.org/wiki/資治通鑑/卷246",
     "记回鹘离散、塞下购粮、各部交涉和会昌初政。"),
    ("hui","《旧唐书》卷一百九十五·回纥传","https://zh.wikisource.org/wiki/舊唐書/卷195",
     "记乌介、太和公主、回鹘各部去向及安置。"),
    ("hui_new","《新唐书》卷二百一十七下·回鹘","https://zh.wikisource.org/wiki/新唐書/卷217下",
     "可对看南移、归附、赐名和册使停行。"),
    ("princess","《新唐书》卷八十三·宪宗诸女","https://zh.wikisource.org/wiki/新唐書/卷83",
     "记太和公主和亲及会昌三年归朝、改封。"),
    ("letter","李德裕《赐回鹘可汗书》","https://www.shidianguji.com/book/SK2274/chapter/1k05dv9kzhd7q",
     "《会昌一品集》收录奉命起草的书信，保存不借城及请求转移驻地的辞令。"),
    ("offer","李德裕《赐回鹘嗢没斯特勒等诏书》","https://www.shidianguji.com/book/SK2274/chapter/1m12vj7s4p35a",
     "记给嗢没斯等的诏辞，和对可汗的书信收信人不同。"),
    ("zhang","《旧唐书》卷一百八十·张仲武传","https://zh.wikisource.org/wiki/舊唐書/卷180#張仲武",
     "辨陈行泰、张绛与张仲武，载卢龙换帅和后续边事。"),
    ("mian","《旧唐书》卷一百六十一·刘沔传","https://zh.wikisource.org/wiki/舊唐書/卷161#劉沔",
     "载刘沔在天德、振武与河东职历。"),
    ("gong","《旧唐书》卷一百七十七·崔珙传","https://zh.wikisource.org/wiki/舊唐書/卷177#崔珙",
     "载京兆分水灌田、领盐铁及后来出入。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wu, wen, dey, ch, prin, yang, jue, qiu, niu, shen, en, liu, tan, pen, shi = (
    "t_wuzong","t_wenzong","t_lideyu","t_chenyixing","t_taihe_princess","t_yangsifu","t_lijue_tang",
    "t_qiushiliang","t_niusengru","t_lishen_tang","t_ennin","t_liucongjian","t_zhengtan_tang","t_liugongquan","t_lishi_wenzong")
uke, wenmo, mian, zhang, gong = "t_ujie_khagan","t_wenmosi","t_liumian_tang","t_zhangzhongwu","t_cuigong_tang"
roads, food, cross, troops, two, pay, archive, society = [eid("obj_" + x) for x in
                                                        ("roads","food","letters","lulong","trial","pay","archives","villages")]
profiles = [
    (uke,"乌介可汗","回鹘牙帐崩溃后，由部分回鹘部众拥立",
     "会昌元年在漠南一带获拥立，带同太和公主靠近唐朝北边，多次遣使议粮、借城与册命，后与唐军交战。","chron hui hui_new ann","回鹘牙帐崩溃之后，乌介面对了什么"),
    (wenmo,"嗢没斯","回鹘特勒，归附唐朝后名李思忠",
     "回鹘诸部分散后先抵天德求粮，后归附唐廷。会昌二年受任归义军使，传世史书对归附人数及赐名月次有异。","chron hui ann offer","从天德塞下到归义军，嗢没斯如何被接纳"),
    (mian,"刘沔","由振武调镇河东，主理北边事务",
     "武宗初在振武任事，会昌二年调河东。曾上奏边境情势，与幽州、天德等镇分掌应对回鹘的事务。","mian chron ann hui","刘沔从振武到河东的边镇履历"),
    (zhang,"张仲武","蓟北雄武军使，后任幽州卢龙节度使",
     "卢龙连续更换主帅时上表求讨张绛，获朝廷支持。此后掌幽州并奉命在东面负责回鹘事务。","zhang chron ann","卢龙三次换帅，张仲武怎样得到朝廷任命"),
    (gong,"崔珙","任京兆尹时请分水灌田，武宗初入相",
     "历广州、徐州及京兆官职。开成旱时曾请将部分入宫用水分给贫民灌田，武宗初领盐铁转运并入相。","gong ann chron","从京畿灌田到领盐铁，崔珙如何任事"),
]
for pid,name,call,summary,keys,title in profiles:
    put("people",pid,name=name,call=call,summary=summary,note="赐名李思忠，史书亦有霡没斯等写法。" if pid==wenmo else "",
        parent=None,dynasty="tang",era="晚唐",kind="人物",temple="",reign="",sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (roads,"回鹘牙帐瓦解后，人们去了哪里","西行、南下与塞边聚集各有不同去向",[uke,wenmo,prin,wu,mian],
     "一座牙帐失守之后\n\n840年，黠戛斯攻破回鹘牙帐。此前已有内争、疫病和大雪，牲畜大量死亡。编年记数支部众走向葛逻禄、吐蕃、安西等地，也有人趋唐北边求谷。史书把迁徙写成多支各行，人数因所计群体而异。\n\n何时在唐塞外求食\n\n嗢没斯等人的队伍先到天德一带，有人与当地部落交易谷物。次年乌介另获拥立，带领的群体和先前来附者有冲突。唐廷对于不同来使询问的粮、城与降附分别答复。\n\n边地居民如何承受震荡\n\n会昌二年的记载写雁门、云朔一带居民和一些吐谷浑、党项群体避乱离家。传记里以胜负为主的数字，不能替代每一户的迁徙和损失清册。","chron ann hui hui_new"),
    (food,"天德、振武的粮食交涉","请赈、获准议粮、以马价籴粮和赐归附者物资",[wu,dey,ch,uke,wenmo],
     "赈粮先有奏请，再有裁定\n\n会昌元年闰九月，编年记李德裕建议运粮三万斛，朝议同意先拨二万斛。武宗本纪用二万石记对回鹘的赈粟。存世文书用斛、石表记粮额，难据这两处倒推每一笔实际抵达数量。\n\n请求粮食和请求驻城为何分别处理\n\n乌介一方请粮、牛羊，也请借边城驻居。唐廷派使慰问而拒借城。会昌二年另有用马价在振武籴粮三千石的答复。这里的籴指买粮，与直接拨赈须分。\n\n归附以后还有一笔给赐\n\n嗢没斯等归附后，编年另载给其部粮米和布帛。有关接纳、到京、编置归义军与赐名的时间仍应沿各书逐条看。","chron ann letter offer"),
    (cross,"太和公主传出的消息与唐廷回书","遣使访问、请求册命与北边城郭的归属",[prin,uke,wu,dey,wenmo],
     "谁能把公主消息带到朝廷\n\n黠戛斯破牙后曾拟送公主南归，乌介截下护送者，并带公主南行。李德裕又建议遣使探明公主所在，托嗢没斯转达消息。公主另遣使上表，说乌介已立，请唐廷派使。\n\n书信如何区分公主与可汗\n\n唐廷对乌介的书中说可赈给、可接公主入朝，拒借振武驻城。另有给嗢没斯的诏书。奉命起草的回书是唐朝方面的措辞。它可以说明各项答复和对往事的援引，难据此还原来使的全部想法。\n\n为何尚未能回到长安\n\n会昌二年册使因边情未继续前往，公主仍在境外。冬天唐廷给她冬衣并寄书。到会昌三年她才归朝，公主传本另载迎谒与改封。","princess chron hui ann letter offer"),
    (troops,"卢龙换帅与张仲武的任命","军中推立、亲王遥领与节度使实际治事",[wu,dey,zhang,mian],
     "从史元忠到陈行泰、张绛\n\n史元忠失位后，军中推陈行泰主留务。陈行泰又败，张绛要求军镇符节。纪传对部分人名字和月次有异，张仲武本传将张绛与时为雄武军使的张仲武分别叙述。\n\n是谁主持幽州镇务\n\n朝廷先以撫王遥领，以张仲武知留后，后令掌节度。亲王名义领衔与军中的实际主持者，可从诏命和列传核见。\n\n从换帅到回鹘东面事务\n\n会昌二年那颉啜东行，卢龙军与之交战，史书并记随后人口分隶诸道。读边地战报宜区分军功叙述和被迁人群遭遇。","ann chron zhang hui"),
    (two,"杨嗣复、李珏为何在新朝先罢相后被贬","两朝交接后的追责、廷议与最终处分",[wu,yang,jue,dey,ch,gong,qiu],
     "开成五年，先有离相和出任地方\n\n武宗受册后，杨嗣复先罢相，后领湖南；李珏由宰相改官，后任桂管。章陵葬礼与新朝人事接替相距不远，史书将议储前因和后来的处分分阶段保存。\n\n会昌元年，朝臣为什么请求缓处\n\n刘弘逸、薛季稜之死的系年两书不一。编年在会昌元年三月记武宗追加追责，遣使欲杀杨、李，李德裕等上奏力争。大臣以往事说明先核问和留人复议的重要。\n\n结果能确认到哪一步\n\n二人的死命被撤回，仍遭贬处。李珏、杨嗣复曾拥何人、是否有密书等说法，来自当事人追问与正史追述，可与原时立储记载对看。两书对李珏贬所官名也有异文。","ann chron yang jue"),
    (pay,"边远州县官为什么要预借俸钱","地方官员赴任借债、薪俸延发与户部补贴",[wu,gong,shen],
     "加给的钱为何未到州县官手里\n\n会昌二年中书追述，河东、凤翔等道原有一笔在常俸之外的课料钱。户部零碎给付，地方又可能挪作别用，赴远任官拿不到应有钱物。\n\n入职前可怎样周转\n\n奏请户部及时发给实物，由观察判官专管月给，年终申户部计账。又允许新任者连状相保、预借两个月的加给，以后从应领部分扣还。\n\n借钱与廉政如何被联系\n\n文书说有人入京参加铨选时便欠债，赴任要先还京债，希望减少这一负担后更能向官员责以清廉。它反映朝廷解释问题的思路，不能推出此后债务或挪用已经消失。","ann"),
    (archive,"《宪宗实录》为何重修，又怎样取材","旧本留存、宰相时政记和密疏能否入史",[wu,dey,ch],
     "旧本和新本为何须同时进呈\n\n陈夷行在文宗朝参与修《宪宗实录》。会昌元年武宗诏史官重修，又令勿改坏旧本，待新本完成一同进呈。旧本、重修本的关系在诏令中明确。\n\n朝廷又怎样安排日常记录\n\n中书先奏宰相按月修时政记送史馆；岁末提交实录书写办法，强调公开听闻和可查诏案，认为传闻和来自家藏的密疏不宜据入官史。\n\n谁受这套规则影响\n\n《旧唐书》记史臣批评李德裕欲删父亲李吉甫的负面事迹。诏令是可核的书写规则，编者的解释须同当时政治处境与改修动机一起对读。","ann chen"),
    (society,"灌田、桑树与京城节宴","会昌前后水利、城里劳役和农桑管束",[wu,wen,gong],
     "谁来用浐水灌田\n\n开成二年京畿旱，京兆尹崔珙曾请把原流入宫中的浐水拨部分给贫民灌田，朝廷准奏。列传写到分水比例，田块和实际灌溉范围仍未留详册。\n\n桑树进入市场发生了什么\n\n会昌二年诏说先前已有劝课种桑，州县却有砍桑当柴卖的情形，故令地方禁断。记载一边是养蚕树木的长远用途，一边是城市柴薪市场所需。\n\n宫廷宴会怎样影响坊市\n\n本纪另记给钱预备素食宴会，由京兆府供帐，不调用坊市乐人。敕令留有钱数和临时供役来源，可借此看见一场节宴牵涉哪些人。","gong ann"),
]
for oid,title,subtitle,people,body,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note="",sources=evidence(keys))


def event(key,year,month,category,title,body,impact,keys,roles=None,objects=(),ruler=wu):
    date = {837:"开成二年",840:"开成五年",841:"会昌元年",842:"会昌二年"}[year]
    civil = f"{year}—{year+1}" if month.startswith("十二月") else str(year)
    identifier=eid(key)
    roles=roles or {ruler:"在位时所记"}
    put("events",identifier,year=f"{date}{month}（{civil}）",sortYear=year,kind="历史事件",
        category=category,title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,
        sources=evidence(keys),objects=list(objects))
    extend(tables["reignContexts"][ruler],"events",[identifier])


event("chang_an_water",837,"年内","经济","崔珙请分浐水灌溉京畿贫民田",
      "京畿旱，崔珙请将原供宫中的浐水减去十分之九，用以灌溉贫民田，文宗准其奏。",
      "措施载于崔珙本传，针对拟分入内的水量，实际灌溉面积无详载。","gong",{wen:"准奏分水",gong:"以京兆尹奏请"},[society],wen)
event("gong_in",840,"春夏间","政治","崔珙入相，兼领盐铁转运",
      "武宗即位后任崔珙同平章事，兼盐铁转运。此前崔珙曾任京兆尹。",
      "本纪与编年对月份记载有出入，先后任职与使务则可核。","ann chron gong",{wu:"任崔珙入相",gong:"受相职兼盐铁"},[two])
event("yang_jue_out",840,"秋间","政治","杨嗣复、李珏先后离中枢，改任地方",
      "杨嗣复先罢相，后领湖南；李珏也离相职，后任桂管。本纪将两人出任地方合记于八月。",
      "首次罢相、出任观察使及会昌元年处分有各自史条。","ann chron yang jue",{wu:"调原宰相离朝",yang:"出湖南",jue:"出桂管"},[two])
event("dey_in",840,"九月","政治","李德裕自淮南归朝再入相",
      "李德裕到京后获同平章事，李绅随后接淮南职务。",
      "编年记先到京、再拜相。本纪和编年在兼衔表述上各有记录。","ann chron dey",{wu:"任李德裕入相",dey:"由淮南归任宰相",shen:"接领淮南"},[two])
event("hui_break",840,"年内","军事","黠戛斯攻破回鹘牙帐，部众分散",
      "回鹘在内争、疫病和牲畜损失之后又被黠戛斯攻破，一些部众西行，另有数支至唐北边。",
      "编年把牙帐失守和诸部各行合叙，部落名单与行程范围不宜概作单线迁移。","chron hui hui_new",
      {wu:"在位时回鹘牙帐失守",wenmo:"率一支趋唐边地",prin:"此后牵涉归唐交涉"},[roads,cross])
event("trade_food",840,"秋冬间","社会","嗢没斯等部赴天德塞下求谷",
      "编年记回鹘诸支到天德一带后，与沿边部落交易谷食，也有人请求归附。",
      "买谷、求援和次年乌介获拥立分时发生。","chron hui offer",{wu:"在位时边塞来报告",wenmo:"率部至天德求援"},[roads,food])
event("mian_guard",840,"十月","军事","天德奏回鹘部众近塞，刘沔奉命戒备",
      "边将温德彝奏回鹘部众逼近西城。朝廷命振武节度使刘沔戒备，次年初边情有退却之报。",
      "近塞报告与正式归附相隔时日，可沿当年的文书分别读。","chron mian",{wu:"命振武戒备",mian:"时领振武军务"},[roads])
event("tea_renewed",840,"十一月","经济","朝廷准江淮以南恢复税茶",
      "盐铁转运使请江淮以南恢复税茶，武宗本纪载准奏。",
      "开成年间停过一轮新榷，开成五年恢复的条目称税茶，细则和实收仍待其他材料。","ann",objects=["v285_obj_tea"])
event("weibo_interim",840,"冬间","军事","何进滔去世，魏博推其子留后",
      "编年十月记前帅之死，十二月记朝廷认可留后。本纪十一月合记军中所推，作何重霸。",
      "军中暂领到次年正式给节度，有先后阶段。","ann chron")
event("huichang_era",841,"正月","政治","武宗行郊礼，大赦改元会昌",
      "武宗在开成五年受册后的次年正月，行郊礼毕宣布大赦，改元会昌。",
      "开成五年已完成受册，改元另在此年。两书所系日干支有异。","ann chron",objects=["v287_obj_handoff"])
event("uke_elected",841,"二月","政治","漠南一带部分回鹘部众拥立乌介可汗",
      "编年记近原牙帐的部分部众拥立乌介，随后南保错子山。",
      "拥立发生在牙帐失守以后。此前趋天德的嗢没斯一支并不同路。","chron hui hui_new",{wu:"在位时收到边报",uke:"获部分部众拥立",wenmo:"早已至唐塞一带"},[roads,cross])
event("two_councillors",841,"三月","政治","李德裕等劝阻处死杨嗣复、李珏",
      "编年记武宗欲遣使就地方处死二人，李德裕与崔珙、崔郸、陈夷行等力争，诏追回使者。",
      "死命撤回，二人仍遭贬处。李珏的最终贬所与两位知枢密者的卒时两书记载不同。","chron ann yang jue",
      {wu:"改准追还使者",dey:"与同僚力谏",gong:"与同僚力谏",ch:"与同僚力谏",yang:"免死加贬",jue:"免死加贬"},[two])
event("xiang_locust",841,"三月","社会","山南东道奏蝗害庄稼",
      "本纪记山南东道蝗害田稼。",
      "此为会昌元年当地灾情。同年七月关东蝗情及襄、郢、江左水灾另有条目。","ann",objects=["v287_obj_famine"])
event("ancestral_proposal",841,"三月","文化","李德裕等奏请宪宗庙百代不迁，议未行",
      "数名宰相请尊宪宗有中兴之功，留其庙于太庙世代祭祀，本纪记议最终未行。",
      "此议不同于次月重修《宪宗实录》的史书诏令。","ann",{wu:"听取宰臣奏请",dey:"联名奏请",ch:"联名奏请"},[archive])
event("remake_records",841,"四月","文化","诏重修《宪宗实录》，命保存旧本",
      "史官奉诏重撰《宪宗实录》，旧本文字暂不得改动，待重修完毕一同进呈。",
      "文宗朝曾进修本。会昌重修同时保留旧本，岁末另有取材规则。","ann chen",{wu:"诏重修与保留旧本",dey:"史书将议修与其相联系",ch:"前朝参与修实录"},[archive])
event("remonstrants",841,"五月","政治","诏升左右谏议大夫与御史中丞品秩",
      "中书请升两省谏议官并分左右，同时提高御史中丞品秩，朝廷从之。",
      "奏中援引隋制和《六典》。官阶、编制与实际能否进谏仍需分别看。","ann")
event("weibo_granted",841,"六月","军事","魏博留后受正式节度任命",
      "武宗纪记何重霸由留后授天雄军节度使，并赐名重顺。",
      "编年前年已有重顺写法。暂掌留务与正式授节须区分。","ann chron")
event("monthly_records",841,"六月","文化","中书请宰相每月修时政记送史馆",
      "本纪载中书援引姚璹旧例，宰相每月修时政记，送史馆备采。",
      "时政记与起居注各有官员负责，另可参看文宗朝史官执笔和索阅之争。","ann",objects=[archive,"v287_obj_chronicle"])
event("prosecution_rules",841,"六月","政治","诏上疏纠劾者原则上请付御史台核问",
      "中书诏告，纠举过失通常交御史台核查，事关军国须密者另论，诬告亦要追究。",
      "这是奏告程序的条文，可与当年先议复核、后作处分的廷议并读。","ann chron",objects=[two])
event("floods_east",841,"七月","社会","关东蝗害，襄郢与江左水灾",
      "本纪在七月分记关东蝗害伤稼和襄、郢、江左大水。",
      "并列属同月入史。不同州县受灾和后续赈给有不同记录。","ann",objects=["v287_obj_famine",society])
event("border_hold",841,"八至九月","军事","唐廷令天德勿先出兵，边镇加紧守备",
      "田牟请出兵，李德裕主张暂慰抚回鹘，陈夷行等倾向出兵。唐廷先令天德约束军士，河东、振武严备。",
      "边镇的守御、是否准许主动出兵和给粮分别有诏令。","chron ann",
      {wu:"令守备并约束边将",dey:"请暂慰抚",ch:"在议事中主张出兵",wenmo:"田牟所奏涉及其部"},[food,roads])
event("prin_search",841,"十一月","政治","唐廷遣苗缜访问太和公主消息",
      "李德裕建议遣通事舍人苗缜，托嗢没斯转达诏问，以知太和公主处境。",
      "此次任务是探访与转达，次年另有派苗缜持册的命令。","chron hui princess",
      {wu:"命遣使探访",dey:"建议访问公主",prin:"为问讯对象",wenmo:"拟请转达"},[cross])
event("lulong_first",841,"九月","军事","卢龙军乱，陈行泰被推主留务",
      "史元忠失去帅位，陈行泰暂掌卢龙。武宗纪记军中上章请节，朝廷未许。",
      "编年记史元忠被杀，本纪前句作逐帅。暂掌与授节分开。","ann chron zhang",objects=[troops])
event("relief_grain",841,"闰九月","经济","回鹘赈粮先议三万斛，朝廷准拨二万斛",
      "编年记李德裕先请运三万斛，闰月廷议后武宗准以谷二万斛赈给。",
      "三万斛是建议，二万斛是朝议批准额度。本纪另以石记其赈粟。","chron ann",
      {wu:"裁定赈粮额",dey:"提出初议",ch:"在议中对给粮有异议",uke:"当时部众亦有求援"},[food])
event("lulong_second",841,"秋冬间","军事","陈行泰败亡，张绛控制卢龙部分镇务",
      "陈行泰败后张绛被推，另请求符节。张仲武本传记他另遣军吏陈奏。",
      "本纪部分段落和张仲武本传用名不一，列传区分张绛与张仲武。","ann chron zhang",
      {wu:"接军镇奏报",zhang:"时为雄武军使，另上表"},[troops])
event("han_river",841,"秋冬间","社会","汉水泛溢，襄州民居受损",
      "编年述汉水溢而损民居，又写朝廷归责于时任山南东道节度使牛僧孺，随后调职。",
      "水灾报告和政务问责相连，不能单由任免判断堤工责任。","chron",
      {wu:"在位时收到灾情及任免议",niu:"时任山南东道节度使",dey:"史载参与问责"},[society])
event("prin_envoy",841,"十一月","政治","太和公主遣使报告乌介已立，请行册命",
      "武宗纪载公主遣使上奏，说明乌介称可汗，并请降使宣慰。",
      "公主的上表和唐廷实际册使行程分记；获准宣慰并不代表册礼完成。","ann chron princess",
      {wu:"听取公主来使",prin:"遣使上表",uke:"在表中为所请册命者"},[cross])
event("castle_denied",841,"十二月","政治","唐遣使赈慰回鹘，拒绝借振武城",
      "编年记王会等受命慰问回鹘，另有赈米和回书。回书拒借振武城，允许太和公主入觐。",
      "武宗纪他处另载请求天德城。地点与时间随交涉而变，回书所称振武可在文集中核对。","chron letter ann",
      {wu:"遣使并答复请借城",uke:"请驻城",prin:"拟召入朝",dey:"制集中存奉命起草回书"},[cross,food])
event("archive_rules",841,"十二月","文化","中书奏实录取材规则，密疏不入书",
      "奏议主张朝廷共知的言事及有案可证者才入实录，密疏和传闻应另行处理。朝廷准奏。",
      "规则与史家关于删修动机的解释同见本纪，应分读。","ann",{wu:"同意取材规则",dey:"本纪记改修议与其相联"},[archive])
event("lulong_appointed",842,"正月","政治","张仲武获朝廷委任，主持卢龙镇务",
      "编年正月以张仲武为卢龙节度；本纪此际记亲王名义领衔、军将知留后，列传再记实际授节。",
      "实际主持、遥领和正式持节不宜混作同一项任命，本纪用名也与列传有出入。","ann chron zhang",
      {wu:"下达卢龙任命",zhang:"受命主持镇务",dey:"此前议准任用"},[troops])
event("wage_advance",842,"二月","经济","边远州县新任官可预借两月加给俸钱",
      "中书说旧有加给常未及时发放，令户部按时支给，又准赴任人员联保预借两月、从后来应支处扣除。",
      "本纪保留数额口径、付给方法和核账要求，跨年执行规模没有在此条详载。","ann",objects=[pay])
event("shen_in",842,"二月","政治","李绅由淮南入相，兼判度支",
      "编年系李绅入朝、任同平章事并判度支于会昌二年二月。",
      "武宗纪会昌元年二月也载入相。这里依编年系年，并标出本纪异载。","chron ann",
      {wu:"命李绅入相",shen:"受相职并判度支",dey:"时在相位"},[pay])
event("border_inspect",842,"正至三月","军事","李拭巡边，归报刘沔可任河东军务",
      "李拭出巡天德、振武一带，归报刘沔具任事能力。河东帅苻澈有疾，刘沔随后调任。",
      "巡边奏报和三月更任各有条件，不宜把巡边使与节度使分工混为一职。","chron ann mian",
      {wu:"派使并命更任",mian:"获荐后调河东"},[roads])
event("mian_hedong",842,"三月","军事","刘沔由振武改领河东，李忠顺补振武",
      "刘沔接苻澈任，兼太原尹等职。编年另载以李忠顺继其振武差遣。",
      "太原中枢与天德、振武诸处属不同任地，北边事由各镇分担。","ann chron mian",
      {wu:"调任两镇",mian:"由振武出掌河东"})
event("envoy_halted",842,"三月","政治","唐命苗缜持册赴边，乌介册礼未行",
      "朝廷遣苗缜拟册命乌介，先令驻河东候事。编年记此后侵扰增加，苗缜最终未成行。",
      "武宗纪记遣册使，编年补记使者停步。遣使与完成礼仪分开。","ann chron hui_new",
      {wu:"命遣册使",uke:"拟受册而仪式未行",prin:"此前曾请行册命"},[cross])
event("mulberry",842,"四月","经济","朝廷禁砍桑树作柴出售",
      "朝廷指已有种桑之诏，州县仍有人砍桑，在市场作薪蒸出售，遂令严禁。",
      "禁令涉及桑蚕所需树木与柴薪售卖，市场实际规模未见统计。","ann",objects=[society])
event("divided_rumour",842,"四月","社会","禁军衣粮将减的说法流传，武宗出面释疑",
      "受尊号前有人向仇士良传言，赦书将减禁军衣粮与草料。李德裕上陈，武宗说明赦文无此条。",
      "传言与实颁赦条有别，事发在尊号受册前的一轮政治紧张中。","ann chron",
      {wu:"向军中释疑",dey:"入奏辨明",qiu:"听取传言并反应"})
event("wenmo_submits",842,"四至五月","政治","嗢没斯率部归附，唐廷遣使慰劳",
      "编年四月记嗢没斯率部来降，五月又记遣使抚慰。本纪将边军来奏接记五月。",
      "两书对来降的人数有异，受降与随后入朝编军应分开核。","ann chron offer",
      {wu:"遣使慰劳",wenmo:"率部归附"},[food,roads])
event("credit_food",842,"五月","经济","唐答乌介可用马价在振武买粮",
      "乌介求粮、牛羊和送还嗢没斯等。编年保存唐廷答复，同意用马价籴粮三千石，不交出已受降的首领。",
      "这是以马价买粮的许可。上年赈谷及嗢没斯部获赐另属不同安排。","chron letter",
      {wu:"作回书答复",uke:"遣使求物资与人员",wenmo:"为乌介所索，仍受唐接纳"},[food,cross])
event("qingyang_feast",842,"五月","社会","庆阳节备素食宴，敕不追集坊市乐人",
      "武宗纪载庆阳节相关敕令，拨钱备素食并由京兆供帐，令不用临时征招坊市乐人。",
      "节宴安排涉及京兆衙门、官员醵钱和坊市从业者，可分别查其承担。","ann",objects=[society])
event("nai_battle",842,"五月","军事","张仲武遣军抵御那颉啜东进",
      "那颉啜部由振武、大同一带转向幽州。张仲武遣军交战，战后有部分人群收降并分隶诸道。",
      "史书人数口径不同，收降、被俘、伤亡及人口安置不能合并统计。","chron hui zhang",
      {wu:"在位时卢龙报战果",zhang:"遣军抵御",uke:"史书记其后来处置那颉啜"},[troops,roads])
event("wenmo_army",842,"六月","军事","嗢没斯入朝，其部编为归义军",
      "朝廷将嗢没斯所部编为归义军，授其军使。此前已接受归附，并给部分物资。",
      "设军系六月。两书还把赐姓名李思忠分系六月或八月。","ann chron hui",
      {wu:"命设归义军",wenmo:"入朝任归义军使"},[food,roads])
event("tan_dies",842,"五月","文化","太子太师致仕的郑覃去世",
      "武宗纪记郑覃于会昌二年五月卒，时已致仕。",
      "郑覃在开成二年进《石壁九经》，去世距石经完成已有数年。","ann",
      {wu:"在位时郑覃去世",tan:"致仕后去世"},["v43t_kaicheng_object"])
event("families_flee",842,"八月","社会","云朔北川遭掠，沿边居民及部众避入山中",
      "编年记乌介所部入大同川，掠夺牲畜并逼近云州。吐谷浑、党项一些部众携家入山躲避。",
      "记载集中在边地奏报。居民迁徙、财产损失及最终归居情况缺少逐户可核数据。","ann chron hui",
      {wu:"在位时发生边患",uke:"率其部南来",mian:"受命应对北边军务",prin:"当时仍未归朝"},[roads])
event("wenmo_name",842,"六至八月","政治","朝廷赐嗢没斯姓名李思忠",
      "武宗纪将赐名和授归义军使同载六月，编年将赐姓命名接记八月，并列其弟等。",
      "嗢没斯与李思忠是同一人。异文关系日期，入朝及归义军设置另有记载。","ann chron hui_new",
      {wu:"下命赐姓及名",wenmo:"获赐姓名李思忠"},[roads,food])
event("three_areas",842,"八至九月","军事","唐命河东、卢龙和李思忠分掌北边事务",
      "刘沔、张仲武与李思忠分担不同方向的军务。朝臣曾议立即进兵还是待来春，诏令陆续调整。",
      "本纪、编年在事务称衔和集中记载月份上不同，以八至九月并记。","ann chron hui",
      {wu:"下命分掌",dey:"请令公卿集议",mian:"掌河东方向",zhang:"掌东面",wenmo:"领西南面差遣"},[troops,roads])
event("courier_new",842,"十月","政治","黠戛斯使抵天德，询护送太和公主的人下落",
      "编年载黠戛斯再派使者，说明先前接到太和公主、遣人护送后音讯不通。",
      "这是使节转述其部一方的经历，与公主实际尚在乌介部中的记录可对照。","chron hui",
      {wu:"在位时收到边军来使消息",prin:"来使询问其音讯",uke:"当时公主仍在其部中"},[cross])
event("winter_coat",842,"十一月","社会","武宗遣使给太和公主冬衣并赐书",
      "编年记唐廷给公主冬衣，命李德裕撰书，并重提和亲以及回鹘与唐边地的纷争。",
      "赠冬衣、遣书与公主归唐相距数月。赐书是唐廷一方的话，公主的个人处境另依列传。","chron princess",
      {wu:"遣使送冬衣",dey:"奉命撰书",prin:"收受冬衣与赐书"},[cross])
event("hunt_warning",842,"十至十一月","社会","谏官劝武宗减少出城校猎",
      "高少逸、郑朗上言，频繁出猎妨碍日常政务，且当时边上正在用兵。武宗表示愿听谏官进言。",
      "本纪十月、编年十一月载论谏。记的是当时答复，实际行猎频次要看逐日记事。","ann chron",
      {wu:"听取高少逸等意见"})
event("tibet_envoy",842,"十至十二月","政治","吐蕃遣使告达磨赞普之丧，唐派吊祭使",
      "论普热至唐告丧，朝廷遣李璟吊祭。",
      "本纪系十月，编年系十二月，收到告丧和赞普去世并非同一时候。","ann chron")
event("lulong_retainer",841,"十月","政治","张仲武遣吴仲舒入朝，获命知卢龙留后",
      "编年称吴仲舒至京，陈述幽州情况。李德裕请朝廷准张仲武请求，命其知留后。",
      "本传将此人与被推掌镇的张绛分写。留后与会昌二年的镇帅任命也有先后。","chron zhang",
      {wu:"授留后",zhang:"遣军吏上表",dey:"议准任用"},[troops])
event("wenmo_supplies",842,"五月","经济","唐遣张贾安抚嗢没斯部，并赐粮米布帛",
      "编年记张贾奉命慰抚，赐嗢没斯所部米五千斛、绢三千匹。",
      "文书所记物资当时给归附的部众。乌介一方后来获准用马价籴粮，是另一次答复。","chron hui",
      {wu:"命给所部米绢",wenmo:"其部获赐"},[food])
event("return_prices",842,"夏秋间","经济","唐廷付回鹘此前尚欠的马价",
      "编年与本纪均载有人以拖欠马价解释回鹘诸部迟于离边，朝廷下令给付。",
      "史书仍记录之后的边地争端。给付马价与赈粮、以马价在振武购粮相关，具体转付账目并未保存。","chron ann",
      {wu:"下令给付马价",uke:"该项交涉涉及其部"},[food])
event("families_taiyuan",842,"夏秋间","社会","嗢没斯请置家太原，诏令存抚其家",
      "编年记嗢没斯请在太原安置家属，并表示愿与兄弟参加边防。朝廷令刘沔存抚其家。",
      "家属在何处安置和首领在何处领兵是不同问题。登记到户人数无详载。","chron",
      {wu:"命存抚家属",wenmo:"请置家太原",mian:"奉命照应"},[roads])
event("liu_offer",842,"十一月","军事","昭义刘从谏请出兵助边，朝廷未准",
      "编年记刘从谏上言请出兵应对回鹘，朝廷不许。",
      "请兵与实际出兵不同。次年昭义有本镇继任争议。","chron",
      {wu:"未准出兵",liu:"提出出兵请求"},[troops])

chapters = {
    uke: [
        ("回鹘牙帐失守以前发生了什么",
         "开成末，回鹘汗位更换，部分将相各领部众。编年把内争与风雪、疫病和牲畜损失连叙，随后记黠戛斯攻破牙帐。不同部众在以后各向西、向南或留在近边。回鹘是诸部与军政中心相连的政治体，牙帐失守改变了人们的去处，不能据一场变局把所有人的遭遇概括为同一种。","chron hui hui_new","hui_break trade_food uke_elected",[wu,wenmo,prin]),
        ("错子山一带的拥立怎样入史",
         "《资治通鉴》记会昌元年二月，原在牙帐附近的一些部众拥立乌介为可汗，随后南移。诸部还有其他首领。李德裕后来在朝议中强调，嗢没斯等较早已至唐塞，随后才有乌介获拥立。这一时序是唐臣反对把所有趋唐者视为叛部的理由之一。史书没有留下完整的拥立仪程。","chron hui hui_new","trade_food uke_elected border_hold",[wu,wenmo,dey]),
        ("太和公主为什么又在乌介部中",
         "两部记载都写黠戛斯试图派人送太和公主回唐，乌介截下护送者，将公主留在自己的部众中并南行。公主另遣使到朝廷，说可汗已立，请求降使。唐廷的回书将公主入朝与借城驻居分开回应。公主的使者、乌介的使者与黠戛斯的来人各在不同时间提供消息。","chron hui princess ann","prin_search prin_envoy castle_denied",[wu,prin,dey]),
        ("请借城和求粮分别得到什么答复",
         "史书不同段落记乌介请借天德或振武，又请给粮食、牛羊。李德裕奉命起草的回书拒借城。唐廷同时遣使问候并议给粮。到会昌二年，另有用马价在振武买粮的答复。询问、批准、给付与物资运输分别有文书，较难从某一段使臣往返推定每次粮食足额到达。","chron ann letter","castle_denied credit_food return_prices",[wu,prin,dey,wenmo]),
        ("唐廷曾派册使为何礼仪未成",
         "武宗纪说会昌二年三月遣使册命乌介，编年则补交代苗缜先在河东等候。书中说后来边情变化，苗缜没有继续前往。公主此前也曾上表请唐派使。乌介在回鹘部众中的实际地位与唐是否举行承认礼仪，是两层记载。把此前使者访问公主的任务分开读，更易判断史料的指向。","ann chron hui_new","prin_envoy prin_search envoy_halted",[wu,prin,mian]),
        ("抵近云州以后人群如何分离",
         "会昌二年秋，史书称乌介部抵近大同与云州，沿边牧民与其他居民受到影响。一些吐谷浑、党项家庭携家避入山中，另有回鹘首领归附唐廷。这些人各有来处和遭遇。公主会昌三年始归朝，乌介随后流离，边地局势此后还有变化，不能用一处交战日期概括各部去向。","chron hui princess","families_flee three_areas winter_coat",[wu,prin,wenmo,mian]),
    ],
    wenmo: [
        ("嗢没斯为何先到天德一带",
         "回鹘诸部离散时，嗢没斯率一支趋塞，和一些同行部众在天德附近求粮。史书记述当地以买卖取得谷物，也记归附意向。这个阶段早于南边乌介另立可汗。后来朝官拿到塞的时间和拥立日期作比较，讨论应该视此部为来依还是应当出兵驱逐。迁移和政治身份的改变并非在同一天。","chron hui offer","hui_break trade_food uke_elected",[wu,uke,dey]),
        ("唐朝给不同收信人写了什么",
         "《会昌一品集》保存向嗢没斯等降诏的文字，也有给乌介可汗的书信。前者答到天德边军所递章表并谈安抚，后者回答借城与驻止问题。对同一个局势，发往不同群体的文书可以有不同措辞和许诺。阅读时先识别收信人，再把各项粮食和人员安排放回对应的时刻。","offer letter chron","border_hold castle_denied credit_food",[wu,uke,dey]),
        ("归附、安抚和入朝为何要分开",
         "编年四月写嗢没斯率众来降，五月又记遣张贾慰抚并颁给米绢。本纪五月记军中请降奏，六月记到京。两书人数也略有差别，记述所涉阶段未必相同。从初请降到在朝觐见，路途和负责官署都另有安排，不宜拿某一处到京的数反算沿途家庭的总数。","ann chron hui","wenmo_submits wenmo_supplies wenmo_army",[wu,uke,mian]),
        ("李思忠与嗢没斯是怎样连起来的",
         "本纪六月将赐姓名李思忠与授归义军使合记，编年六月记编军、八月另载赐姓命名。两书记月并不一样，嗢没斯与李思忠为同一人的对应明确。家属、其他首领和其部军士还有不同安排；同赐李姓的人也是分别受名，不能从官号推算他们来自同一支系。","ann chron hui_new","wenmo_army wenmo_name",[wu,uke,mian]),
        ("安置家人和承担军务有何关系",
         "会昌二年嗢没斯请置家于太原，并说愿同诸弟扞边。朝廷命河东的刘沔照应其家庭。后来李思忠又获北边军务，史书列其差遣与刘沔、张仲武不同。可以沿着奏请、获准安置及随后的军职分别查，家属并非必然跟随每一次军队调动。","chron ann","families_taiyuan wenmo_name three_areas",[wu,mian,zhang]),
        ("乌介要求交还嗢没斯时唐如何回应",
         "乌介来使除粮食、牛羊外，还请求送还嗢没斯等人。编年保留的唐廷答复解释，嗢没斯早于乌介受立而至唐塞，朝廷既已受降，愿依原诺继续接纳。对粮另提出以马价籴买。可沿这次回书看见同一批使者提出多项要求，人的安置与物资交换受到的答复不同。","chron ann letter","credit_food return_prices wenmo_submits",[wu,uke,dey]),
    ],
    mian: [
        ("为什么刘沔早在西北任事",
         "刘沔原在许州军中，早年随李光颜参与淮西之役。战后进入宿卫，又辗转任盐州刺史、天德军防御使等职。旧书将早年军中经历与后来出镇连续叙述。许州、京师和西北各有职务，读其仕历可以看到他的差遣如何从一军的属将逐步变为主持一地军务。","mian chron","mian_guard mian_hedong",[wu,dey]),
        ("振武时怎样接到北方消息",
         "开成五年，天德军使温德彝报告一些回鹘部众接近边城，朝廷命时在振武的刘沔戒备。会昌正月编年又记刘沔上报一时退却。朝廷收到的文书多从各镇上达，军镇职务与回鹘诸部的迁移并列可查；它们需要用先后不同的报文拼接。","mian chron","trade_food mian_guard border_hold",[wu,wenmo,uke]),
        ("河东为什么换任刘沔",
         "会昌二年，李拭奉命巡边，归来建议刘沔承担更多责任。河东节度使苻澈此时有疾，刘沔接任，李忠顺继掌振武。太原为河东帅府。两项任命都有地名，确定职责所涉范围，要同时区分军镇驻地、所兼官职与当时的边事任务。","chron ann mian","border_inspect mian_hedong",[wu,zhang]),
        ("家属安置为什么也交给节度使",
         "刘沔到河东后，归附的嗢没斯请把家属安置于太原。朝廷命刘沔存抚。有家属需要供给居处，降附者也有军中差遣，两种安置有各自所需。史籍以归义军设置、将领赐名和家属奏请分开写，既能据此认识边务超出交战本身，也要留意并无完整户数簿册。","chron mian ann","families_taiyuan wenmo_army three_areas",[wu,wenmo]),
        ("云朔报告和三路分掌如何相接",
         "会昌二年云朔附近遭袭，边地一些家庭逃入山中。朝廷后来命刘沔、张仲武和李思忠分掌军务。本纪和编年各有月次与使称，能共同指出河东、幽州等镇在交涉转紧后的分工。刘沔的迁任在三月，集中申定任务在秋季，前后相隔数月。","ann chron hui mian","mian_hedong families_flee three_areas",[wu,zhang,wenmo,uke]),
        ("公主归朝的后续为何要单看",
         "太和公主在会昌二年仍处于乌介部中，武宗遣使赐书和冬衣。到次年，刘沔所部与石雄另有迎公主至唐境的记载，公主随后入京。宫廷礼仪与边地接应各有日期。把这些后续接回刘沔早年在天德、振武的任职，可以看到同一任人安排如何逐渐承担更广的事务。","mian ann princess chron","mian_hedong winter_coat",[wu,prin,uke]),
    ],
    zhang: [
        ("军镇里为何会见到读《左氏春秋》的人",
         "《旧唐书》说张仲武为范阳人，少时读《左氏春秋》，后来任雄武军使。旧书又保存他派人向朝廷陈述家世、军中资历的材料。传记怎样用读书和履职解释他的任用，属于作者和使者的叙述。可以依据同时几条诏令，再把他的职务和卢龙换帅放到一条年表上看。","zhang chron ann","lulong_first lulong_retainer",[wu,dey]),
        ("史元忠失位后为什么未立即授节",
         "会昌元年卢龙军乱，原帅史元忠失位，陈行泰曾以军中推举请求符节。朝廷没有立即任命。随后军中又发生变化，张绛主事，再请求授节。史书对史元忠当日下落的叙写不同，暂掌留务、朝廷不允和后来的实际换帅可以从两书交叉确认。","ann chron zhang","lulong_first lulong_second",[wu,dey]),
        ("张绛和张仲武在列传里分属何人",
         "张仲武本传把暂主镇务的张绛与原在雄武军的张仲武分写。编年还写张仲武派吴仲舒入朝，说明地方情况。李德裕以呈请方式不同，主张批准其任用。此后朝廷采用亲王遥领和武将知留后等安排。读本纪遇到用名出入时，可以用列传和编年共同确定两人。","ann chron zhang","lulong_second lulong_retainer lulong_appointed",[wu,dey]),
        ("为何可以先称留后再领节度",
         "获朝廷同意知留后以后，张仲武才陆续取得掌节度的职责。本纪在会昌二年年初又记抚王的名义衔和军将实际掌事。亲王是否在军镇主持平日军务，与其得到的官称并不相同。张仲武的持续任职要顺着知留后、正式给节与以后分掌东面事务分别查。","ann chron zhang","lulong_retainer lulong_appointed three_areas",[wu,dey,mian]),
        ("卢龙在回鹘诸部东行时做了什么",
         "编年称会昌二年那颉啜部分东行，卢龙军受张仲武命与之交战。史书还叙战后一些人被分配往诸道。收降、俘获和伤亡的统计方式不同，不能按不同书中的人数加总。张仲武此后掌东面边事，和河东刘沔及李思忠的差遣各有目标。","chron hui zhang","nai_battle three_areas",[wu,mian,wenmo,uke]),
        ("为什么要留意纪功文字的用意",
         "张仲武传记其请立纪功铭，朝廷命李德裕撰文。纪功文字着意表述君臣功劳，编年还记录使臣、别部与地方安置。阅读同一战事可以从铭文看当时如何叙功，再从借城回书、军政任命、地方报告去了解不同角色的关切，免得只沿一种叙事认识边地生活。","zhang chron letter","nai_battle castle_denied three_areas",[wu,dey,uke]),
    ],
    gong: [
        ("从书判和地方官开始",
         "崔珙由书判拔萃出仕，曾经参与使府文书，后历任泗州刺史和太府卿。本传还记在文宗朝任广州刺史，旋改武宁节度。广州港口和徐州军镇各有治理要求，相关履历便于读到同一官员的差遣如何跨过地方任所，再进入后来当京兆尹与宰相的经历。","gong ann","chang_an_water gong_in",[wen,wu]),
        ("浐水分给田地时有怎样的请求",
         "开成二年京畿旱。京兆尹崔珙奏请将原供内廷的一部分浐水拨给贫民田。本传说原来流入宫内的水量拟减十分之九，文宗同意。这个比例指的是特定用途的调拨，并非全河水量。奏报留下谁提出和何人批准，至今仍难据此计算全部地块实际得到的水。","gong relief","chang_an_water @v286_drought_markets",[wen,wu]),
        ("李石遭袭怎样牵涉京兆府",
         "开成三年初李石入朝途中遇袭，朝廷令搜捕。崔珙时任京兆尹，本传记其因捕盗无获被罚俸。编年着重记遇袭和当日京城不安，人物传记还保存辖地官受到的处分。综看两者，能分清朝廷对治安的处置与关于指使者的叙述，文书性质各有不同。","gong chron shi early","@v287_shi_attacked @v287_shi_jingnan gong_in",[wen,shi,wu]),
        ("武宗初为何又见领盐铁",
         "武宗受册后调整中枢人事。崔珙后来同平章事，仍有盐铁转运差遣。本纪、编年对首次入相的月次各有写法，可稳妥确认他处于武宗初相臣之列。宰相的共同职事和个人所兼盐铁使务要单独记，才有办法辨认他此后在不同朝议中的作用。","gong ann chron","gong_in dey_in tea_renewed",[wu,dey]),
        ("如何与别的宰相一起请求缓处",
         "会昌元年，武宗欲遣使处死杨嗣复、李珏。编年记李德裕、崔珙、崔郸、陈夷行一再上奏，最后撤回使者，二人仍受贬。后续判处的官名有异文。把同列的崔珙与崔郸辨清，可以看出此处为数人共议，不宜仅从二人在其他政务中的分歧推定当场意见。","chron ann gong","gong_in two_councillors",[wu,dey,ch,yang,jue]),
        ("领使之后为何有人核问旧账",
         "旧书崔珙传在后来的罢相下写盐铁旧账被追究，另有地方军政方面的指责。指责、当时调职和哪项数目已经审核实结，应分别有材料。崔珙仍有在宣宗朝获召和出镇的履历。将财务使务的去留与本传所记京畿分水并读，留下比单写升贬更多的经历。","gong","gong_in chang_an_water wage_advance",[wu,wen,dey]),
    ],
    prin: [
        ("牙帐失守后，她怎样使唐廷收到消息",
         "回鹘牙帐失守后，黠戛斯曾试图送公主返唐，途中发生劫杀，公主随后在乌介一部中。李德裕先请托嗢没斯转达问讯。公主自己也遣使上表，说明乌介已被拥立，向唐廷请降使宣慰。几个史料分别保存来使的陈述和唐廷的回答，可顺次读她怎样被卷入军政交涉。","chron hui princess ann","hui_break prin_search prin_envoy castle_denied",[wu,uke,wenmo,dey]),
        ("请册与赐冬衣之间隔了多久",
         "武宗朝先答应派人慰问回鹘，后又命苗缜持册赴河东等候。编年称册使终未继续前往。会昌二年十一月，朝廷另派使送公主冬衣并赐书。唐廷的公文要求依靠她沟通，仍难据此判断她在各次交涉中有多少权力。次年迎她归朝，才有另一次礼仪安排。","chron ann princess letter","prin_envoy envoy_halted winter_coat",[wu,uke,dey]),
    ],
    dey: [
        ("回鹘赈粮为何先商量不同额度",
         "在天德边患来报以后，李德裕主张暂勿主动出兵，并曾请运粮三万斛。廷议同意拨二万斛。随后对乌介另有拒借边城、准以马价籴粮的答复。文集保存其奉命起草的书信，史书保存廷议过程。把二者并读，才能区分宰臣设想和朝廷最终对外措辞。","chron ann letter","border_hold relief_grain castle_denied credit_food",[wu,ch,uke,wenmo]),
    ],
    wu: [
        ("改元会昌后的粮食与边城之议",
         "武宗在开成五年九月授李德裕为相，翌年行礼改元。其时回鹘数支到北边，既有求粮，也有借城和归附等请求。唐廷核问来使、准部分给粮，另依各镇报告调整差遣。直到会昌二年，边地仍有迁民和争议。各道救助、军镇报告与朝廷任免可沿事件向下读。","ann chron hui","dey_in huichang_era relief_grain families_flee",[dey,uke,wenmo,mian]),
    ],
    ch: [
        ("两件会昌政事如何接续前朝任职",
         "陈夷行在太和中参与修宪宗实录，重修朝命下达时已有旧本。武宗朝他重新入相，在回鹘赈粮争论中与李德裕意见不同，也共同参与为前朝宰臣求免死。同一人对不同议题的态度不必相同，宜由每次奏议涉及的任务和人物分别确认。","chen ann chron","two_councillors remake_records relief_grain",[wu,dey,gong]),
    ],
}

for pid,sections in chapters.items():
    article=tables["articles"][pid]
    prefix=f"{pid}_v288_"
    article["sections"]=[row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=evidence(keys)))
    extend(article,"sources",[ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

period="开成末至会昌二年"
relations=[
    (wu,uke,"率部南下求粮、城和册命的回鹘可汗","答复借城、赈谷与册命请求的皇帝","册使奉命出行但未完成礼仪。","ann chron hui"),
    (wu,wenmo,"早至天德、归附后受任归义军使","受降并赐姓名李思忠的皇帝","入朝、编军、赐名的月次可分别读。","ann chron hui_new"),
    (wu,mian,"由振武调河东的节度使","调任刘沔并命分掌北边事务的皇帝","先有巡边归奏，后正式任用。","ann chron mian"),
    (wu,zhang,"先知留后、后掌卢龙的军将","任其掌卢龙并给边事差遣的皇帝","本传区分张绛与张仲武。","ann chron zhang"),
    (wu,gong,"武宗初年领盐铁转运、同平章事","用崔珙任相并掌使务的皇帝","与宰臣共同劝免杨嗣复、李珏死命。","ann chron gong"),
    (wu,prin,"其姑，回鹘崩溃后遣使请册","向边地遣使问候、后来召其入觐的侄帝","两朝政治地位可沿使者行程核对。","princess ann chron"),
    (wu,ch,"会昌初再入相并参加边粮讨论","再用陈夷行入相的皇帝","曾与李德裕对是否拨赈意见不一。","ann chron chen"),
    (wen,gong,"京兆大旱时奏请分水的京兆尹","准分浐水给贫民灌田的皇帝","在武宗时期又任相。","gong"),
]
pairs={(a,b) for a,b,*_ in relations}
data["associations"]=[r for r in data["associations"] if r["period"]!=period or (r["from"],r["to"]) not in pairs]
for a,b,role,inverse,note,keys in relations:
    data["associations"].append({"from":a,"to":b,"role":role,"inverse":inverse,"period":period,"note":note,"sources":evidence(keys)})
    extend(tables["reignContexts"][a],"people",[b])
for pid in (wen,wu):
    extend(tables["reignContexts"][pid],"sources",evidence("ann chron gong"))

for key,objects,keys in [
    ("v277_tai_depart",[cross],"princess hui"),
    ("v277_hui_envoys",[roads],"hui"),
    ("v287_yang_jue_in",[two],"ann chron"),
    ("v287_younger_heir",[two],"ann chron"),
    ("v287_wei_history",[archive],"ann"),
    ("v285_tea_stopped",[], "ann"),
]:
    existing=tables["events"][key]
    extend(existing,"objects",objects)
    extend(existing,"sources",evidence(keys))

profile=tables["people"][prin]
profile["note"]="史籍亦写作太和长公主，归唐后又有定安封号。"
profile["summary"]="宪宗之女，长庆年间和亲回鹘。回鹘牙帐失守后随乌介部众在唐北边，多次遣使传递消息，会昌三年归唐。"
extend(profile,"sources",evidence("princess hui chron"))

data["version"]=262
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
