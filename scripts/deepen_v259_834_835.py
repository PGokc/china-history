#!/usr/bin/env python3
"""Connect the Taihe 8–9 court crisis, public life and reversals of policy."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (258, 259)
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
    return key[1:] if key.startswith("@") else "v285_" + key

refs = dict(wen="v283_wen",ya="v283_ya",zong="v284_zong",dey="v283_dey",lu="v282_lu",
            yang="v283_yang",eunuch="v279_eunuch",prior="v282_chron")
for key,title,url,note in [
    ("chron","《资治通鉴》卷二百四十五·太和八、九年","https://zh.wikisource.org/wiki/資治通鑑/卷245",
     "可逐日对照甘露之变、朝廷罢榷茶及十二月坊市惊扰。"),
    ("xun","《旧唐书》卷一百六十九·李训传","https://zh.wikisource.org/wiki/舊唐書/卷169#李訓",
     "记李仲言改名、入侍讲与甘露之变。"),
    ("zhu","《旧唐书》卷一百六十九·郑注传","https://zh.wikisource.org/wiki/舊唐書/卷169#鄭注",
     "载郑注在军府与宫中任事、茶法建议及凤翔结局。"),
    ("jia","《旧唐书》卷一百六十九·贾餗传","https://zh.wikisource.org/wiki/舊唐書/卷169#賈餗",
     "记贾餗典贡举、出任京兆与最终被杀。"),
    ("shu","《旧唐书》卷一百六十九·舒元舆传","https://zh.wikisource.org/wiki/舊唐書/卷169#舒元輿",
     "记舒元舆登第、任监察官、进礼议及入相。"),
    ("shi","《旧唐书》卷一百七十二·李石传","https://zh.wikisource.org/wiki/舊唐書/卷172#李石",
     "记甘露事后入相、主持度支和处置京城惊扰。"),
    ("poem","杜甫《哀江头》","https://zh.wikisource.org/wiki/哀江頭",
     "曲江诗篇，后世史书记文宗诵读此诗所写曲江旧景。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wen, dey, zong, yang, tan, ya, lu, shou, qiu, bai, yu, du, yan, liu = (
    "t_wenzong","t_lideyu","t_lizongmin","t_yangzhicheng","t_zhengtan_tang","t_wangya_tang",
    "t_lusui","t_wangshoucheng","t_qiushiliang","t_baijuyi","t_liuyuxi","t_dufu","t_wangyanwei","t_liucongjian")
xun,zhu,jia,shu,shi = "t_lixun_wenzong","t_zhengzhu","t_jiasu","t_shuyuanyu","t_lishi_wenzong"
court, capital, tea, exam, qujiang, relief = [eid("obj_"+key) for key in ("ganlu","capital","tea","exam","qujiang","relief")]
profiles = [
    (xun,"李训","原名李仲言，由《易》学侍讲入相，甘露事败后被杀",
     "太和八年任翰林侍讲，改名李训，九年与舒元舆同日入相。参与文宗处置内官，甘露之变失败后离宫，随后被杀。",
     "早期官职、改名、入相和事败须按月分读。","xun chron wen","李仲言如何成为宰相李训，又如何失势"),
    (zhu,"郑注","自军府入宫，历任侍讲及凤翔节度使",
     "最初因医术在军府任事，后与王守澄交结而进用。太和九年曾参与茶法议论，受任凤翔节度，甘露之变后死于凤翔。",
     "民间对药物的传言不可作医案或罪证。","zhu chron wen","郑注怎样由军府宾佐走到凤翔节度"),
    (jia,"贾餗","典贡举、任京兆尹后入相，甘露事后被杀",
     "既中进士又中制科，曾参与考策和主持礼部贡举。太和九年获授浙西、未赴即入相，甘露事后被杀。",
     "餗读 sù。遇害并不能单独证明事前参与密议。","jia chron wen","贾餗从主持贡举到甘露事后遇害"),
    (shu,"舒元舆","曾任监察御史，参与审案，太和九年入相",
     "进士出身，早年曾上奏调整九宫祭礼。太和九年参与杨虞卿案，先任御史中丞，九月入相，甘露之变后被杀。",
     "祭礼奏议、任官和宫中事变分别有据。","shu chron wen","舒元舆从礼议与监察走到宰相任内"),
    (shi,"李石","在甘露之变后入相，仍兼度支",
     "长期在地方军府任事，转任京兆、度支。宫变后与郑覃相继入相，参与恢复朝务并劝止扩大追捕。",
     "入相、兼掌财计和安定京城分别有记载。","shi chron wen","李石在甘露之变后怎样恢复朝务"),
]
for pid,name,call,summary,note,keys,title in profiles:
    put("people",pid,name=name,call=call,summary=summary,note=note,parent=None,dynasty="tang",
        era="唐文宗时期",kind="人物",temple="",reign="",sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (court,"甘露之变与事后的审讯","从朝会上报祥瑞到禁军控制宫廷，怎样读涉案和遇害的区别",[wen,xun,zhu,ya,jia,shu,qiu],
     "事变怎样记日\n\n太和九年十一月，韩约在朝会上报左金吾处所谓甘露。朝中随后发生冲突，文宗被内官拥入禁中，神策军出动。《旧唐书》文宗纪合记事变及多人被杀，人物列传和编年再分写追捕与处置。\n\n王涯的手书能证明什么\n\n王涯列传说手书供状是在受酷讯后形成，编年也这样叙述。王涯、贾餗、舒元舆等遇害，不宜用一纸供状推定所有先后被捕者都事前参与。史家对各人的责任另有不同评论。\n\n岔开的地点与时间\n\n李训在京事败，郑注当时领凤翔。京师搜捕和凤翔处置分见不同叙事地点。许多官吏、家属和坊市居民牵连其中，不能只用宰相名单概括后果。",
     "据《旧唐书》文宗纪、李训等传和《资治通鉴》太和九年。","wen chron xun zhu ya jia shu"),
    (capital,"甘露事变后朝务与长安坊市","宫中事变如何影响官署、街市与普通居民",[shi,tan,wen,qiu],
     "变后朝务由谁承接\n\n编年记文宗先命令狐楚、郑覃暂参机务，随后任郑覃、李石为相。此前在中书会聚而遇害的官员，其职务与事务要另外有人接续。\n\n十二月为何再起传言\n\n巡边使者入京时街面又有传言，官吏与居民惊散，编年另外记李石等未离中书。此事是事变后的又一次惊扰。此前宫门、官署及市中的死伤与劫掠，其范围不止朝臣。\n\n安抚诏书管到哪些人\n\n十二月诏限制继续追捕，对部分附从官吏及他人妄告作处理。可以确认朝廷开始设限，个案仍应依具体处分阅读。",
     "据《旧唐书》文宗纪、李石传与《资治通鉴》。","wen shi chron"),
    (tea,"太和九年茶法一改一罢","秋天加强榷茶，年底为何又停新法",[wen,zhu,ya,shi],
     "九月先议什么\n\n编年记王涯奏改江淮、岭南茶法并增税。郑注传又将新法建议和茶园经营牵涉的管制相联系。奏议、使职任命与各地执行不一定同日。\n\n十月加榷茶使\n\n本纪和编年记王涯兼榷茶使，官书对税与专卖叙述不尽相同。唐在此前已有茶税等记录；这里涉及太和九年的新一轮强化，不能说唐代此前从未向茶征税。\n\n十二月罢的是什么\n\n令狐楚以榷茶不便提出停罢，诏从之。可以确认这套新办法受到收回，地方仍有哪些旧有收入与规制，要查其他文书。",
     "据《旧唐书》文宗纪、郑注传及《资治通鉴》。","wen chron zhu ya"),
    (exam,"停诗赋之后，贡院为何恢复试诗赋","太和七年改考，经义与诗赋怎样在次年再调整",[wen,dey,jia],
     "上一年规定到了哪里\n\n册太子同日诏规定进士先帖经、略问大义，编年又记李德裕建议试论议并停诗赋。\n\n次年有两道不同命令\n\n太和八年本纪记因旱暂罢诸色选举。编年另记贡院奏进士复试诗赋，朝廷准行。前者关乎当时因灾停止选举，后者关乎试场采用哪些内容。\n\n能查到的是哪一层\n\n朝廷同意恢复考试项目，可以确认规定调整。至于每届具体考题和受取影响，应从榜次与试文查，不能只读两条诏令就概括所有试场。",
     "据《旧唐书》文宗纪及《资治通鉴》太和七、八年。","wen prior chron"),
    (qujiang,"杜甫《哀江头》与文宗曲江营造","一首诗里的旧曲江怎样出现在几十年后的营建叙事中",[du,wen,zhu],
     "先读诗中的曲江\n\n《哀江头》写诗人经过曲江，见昔日宫殿景色沉寂，从眼前牵起对旧日的追忆。诗产生于天宝之乱以后，与太和年间相隔数十年。\n\n文宗如何读旧诗\n\n文宗纪及郑注传写文宗读杜诗想到曲江旧日台殿，另记郑注劝兴土功。前者是史书保存的读诗与营建联系，后者是朝中提出修治和调工时所用缘由。\n\n从开工到停修\n\n本纪、编年有浚池、造紫云楼及题额，也有太和九年底罢修曲江亭馆。不同条目各指工程之一环，不能把诗中所写当作太和实际空间的平面图。",
     "据杜甫原诗、《旧唐书》文宗纪及郑注传、编年。","poem wen zhu chron"),
    (relief,"太和末年的灾情奏报、赈粮和暂罢选举","各州报损到中央拨给之间，有哪些能确认的环节",[wen,yan],
     "跨年上报怎样定时\n\n太和八年正月，本纪记扬、楚等七州报告上年水损田亩。十一月滁州奏报春夏山洪。事件发生时间与报入朝廷的时间可分别查。\n\n同一年的旱灾又怎样处理\n\n京师遇旱，有疏决系囚和暂罢部分选举的记载。是当时朝廷的应对，不能直接凭此推断民户已得到粮食。\n\n赈粮另有明确记载\n\n太和九年岁饥，本纪列魏博及其他数镇获赐的粮种和数目。拨付额不等同于灾民名册，实发与如何分到各户另需材料。",
     "据《旧唐书》文宗纪太和八、九年。","wen"),
]
for oid,title,subtitle,people,body,note,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note=note,sources=evidence(keys))


def event(key,year,month,category,title,body,impact,roles=None,keys="wen chron",objects=()):
    roles = roles or {wen:"在位时所记"}
    phase = "八" if year == 834 else "九"
    civil = f"{year}—{year+1}" if month.endswith("十二月") else str(year)
    put("events",eid(key),year=f"太和{phase}年{month}（{civil}）",sortYear=year,kind="历史事件",category=category,
        title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=list(objects))
    extend(tables["reignContexts"][wen],"events",[eid(key)])

event("flood_report",834,"正月","社会","扬、楚等七州报告上年水损田亩",
      "本纪在当年正月补记七州上年水灾，载合计受损田亩。",
      "水灾发生与正月上报不在同一时期，人数和每州田亩未逐条列出。",keys="wen",objects=[relief])
event("taimiao_move",834,"正月","文化","朝廷修太庙，先迁神主于便殿",
      "文宗纪记朝廷命庾承宣摄太尉告九室，将神主暂移便殿，随后修奉。",
      "启告、暂移、施工和五月复正殿是不同礼程。",keys="wen")
event("tax_arrears",834,"二月","经济","文宗诏放逋赋，并分别处置系囚、流人",
      "本纪记文宗病势缓和后颁诏处理逋赋与刑责。",
      "逋赋是拖欠的赋税，减免范围与当年新征赋额不是同一事项。",keys="wen",objects=[relief])
event("mint",834,"二月","经济","蔚州飞狐镇置铸钱院",
      "本纪记飞狐镇设置铸钱院。",
      "机构设置有据，开炉时间、钱数和流通去向未列于本条。",keys="wen")
event("taimiao_back",834,"五月","文化","太庙维修告毕，神主复于正殿",
      "太庙修奉完毕，本纪记令狐楚摄太尉告神主，奉回正殿。",
      "可与正月迁神主的记事对读，不能由结果合并两次礼仪。",keys="wen")
event("selection_stop",834,"八月","社会","因旱暂罢诸色选举",
      "本纪将当年暂停选举系于八月，说明因岁旱。",
      "因灾暂停是本年一时措施。稍后恢复诗赋是考试内容调整。",
      {wen:"因旱下诏停选举"},"wen",[relief,exam])
event("zhu_recalled",834,"九月","政治","朝廷召郑注至京，文宗纪载进药方",
      "编年记召郑注至京，文宗纪记郑注被召对、进药方一卷。",
      "方书进呈和皇帝身体状况各有叙述，无法凭此确认具体方药和疗效。",
      {wen:"召见郑注",zhu:"受召并进药方"},"wen chron zhu",[court])
event("zong_recalled",834,"九至十月","政治","李宗闵由兴元召还，再任宰相",
      "编年先记召还，后记授同平章事。本纪将相职任命接记九月。",
      "召还、任相、李德裕去留各有条目，月次不同据两书标示。",
      {wen:"召还并任相",zong:"由兴元归朝"},"wen chron zong")
event("xun_lectures",834,"九至十月","文化","李仲言获授《易》学官及翰林侍讲",
      "本纪记以助教李仲言为《周易》博士并充侍讲。编年将侍讲任命列在十月，还记群臣争论。",
      "入翰林前后任职有月次异文，李仲言后来才改名李训。",
      {wen:"任其入翰林",xun:"获《易》学及侍讲职",dey:"此前反对任用"},"wen chron xun",[court])
event("exam_back",834,"秋冬间","文化","贡院奏请恢复进士试诗赋",
      "《资治通鉴》在太和八年秋冬记贡院奏复试诗赋，朝廷答允。",
      "接续上年停诗赋规定可见政策调整。准奏与每场实际题目仍需分读。",
      {wen:"朝廷准贡院所请"},"chron",[exam,eid("@v284_obj_school")])
event("yang_out",834,"九至十月","军事","幽州军逐杨志诚，推史元忠主留务",
      "本纪将幽州兵变接在九月，编年系十月。杨志诚及监军被逐，史元忠暂理军务。",
      "军中的选择在前，十二月朝命与次年正式授节在后。",
      {wen:"在位时接获幽州军情",yang:"被逐离军府"},"wen chron yang",[eid("@v283_obj_lulong")])
event("chuzhou_report",834,"十一月","社会","滁州秋冬报春夏连雨与山洪",
      "本纪十一月录滁州奏，说清流等县四月至六月连雨，多户遭洪水。",
      "奏报月与灾情月不同，史书所载户数不直接等于遇难人数。",keys="wen",objects=[relief])
event("dey_zhenhai",834,"十一月","政治","李德裕出领镇海，不再带同平章事",
      "李德裕在此前改授兴元、又留为兵部尚书之后，十一月任镇海节度使。",
      "连续调任要核所授和是否赴任。编年明确写此后不再带相衔。",
      {wen:"改命镇海节度",dey:"出镇不带相衔",zong:"编年载参与任免议论"},"wen chron dey zong")
event("xun_name",834,"十一月","政治","李仲言上请改名为李训",
      "本纪和编年都载李仲言改名为训。",
      "改名前的李仲言与太和九年的李训实为一人。",
      {wen:"准其改名",xun:"由仲言改名为训"},"wen chron xun",[court])
event("chengde",834,"十一月","军事","成德王庭凑去世，军中推王元逵暂领",
      "编年记王庭凑卒，其子王元逵在军中获推为留后。",
      "暂领发生在当年。下一年正月正式授节，另有诏令。",keys="chron")
event("lulong_deputy",834,"十二月","政治","朝廷命亲王领卢龙，史元忠获留后",
      "本纪记通王领卢龙，史元忠获授留后。此前军中已推史元忠主事。",
      "亲王所领名位、史元忠留后与翌年亲授节度先后可核。",objects=[eid("@v283_obj_lulong")])
event("chengde_grant",835,"正月","政治","王元逵由暂领获授成德节度",
      "王庭凑死后，王元逵在军中暂理，次年正月文宗正式授成德军节度。",
      "地方接掌与朝廷授节分属两个年次。")
event("qujiang_start",835,"正至二月","经济","朝廷调军士浚曲江等池，议亭馆用地",
      "编年在正月记发神策军浚曲江、昆明池，本纪二月记修淘曲江并议亭馆闲地。",
      "是有关调工和营造的记载。各书所列月份及工程范围宜分别阅读。",
      {wen:"发诏调工",zhu:"史书记此前曾劝兴土功"},"wen chron zhu",[qujiang])
event("lulong_grant",835,"二至三月","军事","史元忠获授卢龙节度使",
      "文宗纪将授史元忠卢龙节度系二月，编年系三月。史元忠此前已在卢龙军中暂领并任留后。",
      "军中推举、留后朝命与正式授节是三个阶段。",objects=[eid("@v283_obj_lulong")])
event("grain_grants",835,"二月","社会","岁饥，朝廷分赐魏博等镇粮食",
      "本纪记当年岁饥、河北尤其严重。魏博得粟，另有数镇得糙米。",
      "文书所记是不同粮种的拨给额度，地方是否足额交给民户另需材料。",keys="wen",objects=[relief])
event("lu_out",835,"四月","政治","路随出任镇海节度使，离中枢",
      "路随此前为相，太和九年四月授镇海节度，仍带同平章事称号。",
      "是否同平章事还要结合在京或出镇。在外带衔有别于当时中书任事。",
      {wen:"命路随出镇",lu:"离开中书"},"wen chron lu")
event("jia_in",835,"四月","政治","贾餗授浙西未赴，改入中书为相",
      "京兆尹贾餗获授浙西观察使，尚未赴镇，朝廷又改任中书侍郎、同平章事。",
      "诏命所载与实际赴任须分读。两次官命可见职位转换。",
      {wen:"两次调整官职",jia:"未赴浙西而入相"},"wen chron jia",[court])
event("dey_exile",835,"四月","政治","李德裕先改宾客分司，再贬袁州长史",
      "文宗纪记李德裕离镇海改太子宾客分司，随后贬袁州长史。",
      "先分司与后外贬分别有诏。贬诏所列指责不能直接当成独立核定的事实。",
      {wen:"连续颁布两次任免",dey:"自镇海被调回并遭贬"},"wen chron dey")
event("qiu_left",835,"五月","军事","仇士良获任左神策军中尉",
      "编年在五月记仇士良任左神策中尉，并叙此任命与王守澄权势变化。",
      "左军中尉的任命和右军职任分属不同编制。",
      {wen:"授左神策中尉",qiu:"获任左神策中尉",shou:"原掌右军职事"},"chron eunuch",[court])
event("west_market_fire",835,"六月","社会","长安西市失火",
      "文宗纪在太和九年六月记西市火。",
      "本条只记时间和地点，无法据此统计市场损害或停业日数。",keys="wen")
event("rumor",835,"六月","社会","京师传言引出杨虞卿案",
      "编年称京中出现关于郑注用药的骇人传言，又记杨虞卿卷入追究。文宗纪保留其亲属称冤。",
      "书中明记是传言。它可以说明京中恐慌，不该当作真实药方或犯罪事实。",
      {wen:"命有关官署追问",zhu:"被传言涉及"},"wen chron zhu",[capital])
event("zong_demoted",835,"六月","政治","李宗闵就杨虞卿案进言，贬明州",
      "文宗纪和编年记李宗闵为杨虞卿奏救，遭文宗斥责并贬明州刺史。",
      "六月初贬、七月再贬及后来远谪分属不同处分。",
      {wen:"下诏贬李宗闵",zong:"因求情等事被贬"},"wen chron zong")
event("shu_censor",835,"七月","政治","舒元舆在审杨虞卿案后任御史中丞",
      "编年记舒元舆参与讯问杨虞卿案，随后升御史中丞。",
      "办案与新官命先后可核。具体指控仍应读作案中所称。",
      {wen:"在位时任舒元舆监察官",shu:"参与讯问后升御史中丞"},"chron shu",[court])
event("temples",835,"七月","社会","朝廷令僧尼试经并限制私度",
      "编年记一度要求各地试僧尼诵经，且限制私度及置寺，十月又记在郑注建议下罢沙汰。",
      "前后两项命令有各自范围。本年处置与后来会昌法难的诏令不同。",keys="chron")
event("party_edict",835,"九月","政治","朝廷诏对二李亲旧及门生的部分牵连止问",
      "文宗纪录诏，李宗闵、李德裕亲旧及门生等，已处分者之外，一概不问。",
      "限制后续追究与取消已经执行的贬命是两回事。",
      {wen:"颁止问诏",zong:"诏书所及的一方",dey:"诏书所及的一方"},"wen chron")
event("tea_proposal",835,"九月","经济","王涯奏改江淮、岭南茶法",
      "编年记盐铁使王涯请求调整江淮和岭南茶法并加税。",
      "先见奏改与增税，后见榷茶使任命。不能把两条都作为已经全面实行的证据。",
      {wen:"在位时收到茶法奏议",ya:"以盐铁使提出茶法变更"},"chron ya zhu",[tea])
event("zhu_fengxiang",835,"九月","政治","郑注获授凤翔节度使",
      "郑注由工部尚书、翰林侍讲出为凤翔节度使。李固言同月另赴山南西道。",
      "凤翔授任和实际赴镇日期不同，甘露之变当日郑注不在京师。",
      {wen:"授凤翔节度",zhu:"获任外镇"},"wen chron zhu",[court])
event("shou_title",835,"九月","军事","右军中尉王守澄改授神策观军容使",
      "本纪记改授左右神策观军容使等职，编年解释为保留尊号而改变实权。",
      "官称变动可据任命确认，对实权的影响须与左右中尉任命合读。",
      {wen:"改授王守澄职名",shou:"由右军中尉改衔"},"wen chron eunuch",[court])
event("xun_shu_in",835,"九月","政治","李训、舒元舆同日入相",
      "本纪记李训任礼部侍郎、舒元舆持本官，二人同日授同平章事。",
      "同任宰相可确认。甘露事中的各人角色仍须根据事件与列传分别看。",
      {wen:"任两人入相",xun:"由侍讲等职入相",shu:"由监察职入相"},"wen chron xun shu",[court])
event("tea_commission",835,"十月","经济","王涯兼任榷茶使",
      "本纪与编年均在十月叙王涯新领榷茶，郑注本传也载他曾提出相关意见。",
      "兼使是名位，茶园和商贸实际受何影响须查各地材料。",
      {wen:"命榷茶使",ya:"受命兼榷茶使",zhu:"列传所记提出茶法建议者"},"wen chron zhu ya",[tea])
event("shou_dies",835,"十月","政治","王守澄奉诏赐死",
      "编年及本纪记王守澄离右军中尉后，太和九年十月奉诏赐死。",
      "在甘露之变以前发生。起因和与文宗宫中密议的关系来自史传。",
      {wen:"下令处置王守澄",shou:"死于太和九年十月",xun:"史传载参与议处",zhu:"史传载参与议处"},"wen chron eunuch",[court])
event("@v43t_ganlu",835,"十一月","政治","甘露之变",
      "韩约上报所谓甘露，朝会继而发生冲突，文宗被内官带入禁中。神策军随后出动搜捕，官吏、家属和市民受到波及。",
      "所谓祥瑞属当日奏报。事变当天、随后处决和十二月的京城惊扰各有记录。",
      {wen:"在朝中事变时被拥入禁中",xun:"参与推动宫中行动",qiu:"率神策军应对",ya:"事后被捕",jia:"事后被捕",shu:"事后被捕"},"wen chron xun ya jia",[court,capital])
event("ya_statement",835,"十一月","政治","王涯在拘讯中写供状，朝廷次日示群臣",
      "编年、王涯传均记王涯遭严讯后写供状。次日王涯手书被呈给文宗并向部分官员出示。",
      "史书交代供状形成于受讯中，不能仅以手书推定事前知情。",
      {wen:"在次日见到供状",ya:"拘讯中被令书写供状",qiu:"呈供状入朝",tan:"应命在朝中阅视"},"wen chron ya",[court])
event("xun_ends",835,"十一月","政治","李训事败出逃，王涯等随后被处死",
      "李训离京后被捕并被杀。编年又分日记王涯、贾餗、舒元舆等被处决，许多家属亦受连累。",
      "本纪合叙与编年分日各有写法。遇害、供状与事前参与的证据需分开。",
      {wen:"在位时事后发生处决",xun:"事败后被杀",ya:"遭处死",jia:"遭处死",shu:"遭处死"},"wen chron xun jia shu",[court,capital])
event("zhu_dies",835,"十一月","政治","郑注在凤翔被杀，幕府多名官员受牵连",
      "甘露事发时郑注已赴凤翔。史书另记凤翔处置，后有其幕府多人遭处分的奏报。",
      "地点与京城不同。不能把京师的处决名单理解为郑注当日在长安被捕。",
      {wen:"在位时凤翔有关处置",zhu:"死于凤翔"},"wen chron zhu",[court])
event("new_council",835,"十一月","政治","郑覃、李石相继入相，李石仍判度支",
      "朝廷先使部分官员参理机务，郑覃、李石随后入相。李石兼判度支。",
      "临时参理、正式入相和在任的财计职务分属不同安排。",
      {wen:"命郑覃、李石任相",tan:"受命入相",shi:"入相兼判度支"},"wen chron shi",[capital])
event("tea_stopped",835,"十二月","经济","令狐楚奏停新榷茶，文宗准奏",
      "本纪载令狐楚认为榷茶不便于民，提出停罢，文宗从之。",
      "被停的是这一轮新榷。唐此前的茶税等办法不能据此概括为全免。",
      {wen:"批准停榷茶",ya:"此前曾兼新榷茶使"},"wen chron",[tea])
event("capital_unease",835,"十二月","社会","巡边使回京，坊市因传言再度惊扰",
      "田全操等回京后，市中传言引起官民惊散。编年记李石等留在中书处理，街市至晚渐安。",
      "这是事变后一次恐慌，发生在十二月。与十一月朝会的冲突是两件事。",
      {wen:"在位时京师又惊扰",shi:"同郑覃留中书应对",tan:"留中书"},"wen chron shi",[capital])
event("qujiang_stop",835,"十二月","经济","朝廷停修曲江亭馆",
      "编年记太和九年底下敕罢修曲江亭馆。",
      "只载停止有关工程，不据此推定此前池、楼、亭均未建成。",
      {wen:"停修曲江亭馆"},"chron",[qujiang])
event("search_limits",835,"十二月","社会","朝廷诏限制扩大追捕，并禁妄告",
      "编年记除已被处置及指名收捕者，其他不再问，部分受胁官吏也获宽免，并明令禁妄告。",
      "安抚范围有条文，具体个案是否免处分还须另查。",
      {wen:"颁诏限制后续追究",shi:"此前曾劝宽缓",tan:"此前曾劝停止扩及亲属"},"chron shi",[capital,court])

chapters = {
    xun: [
        ("史书里的李仲言和李训是同一人",
         "《旧唐书》将他的早期仕历写在李仲言名下，叙及早年被贬及此后的起复。太和八年，他先以这个名字获得讲《易》的职务，同年秋冬间改名为训。把名字和日期连起来看，可以将关于侍讲人选的争论接到次年的宰相任免。翻阅编年和本纪时，两名并出不代表有两名讲官获得相同的任用。", "xun chron wen", "xun_lectures xun_name", [wen,dey]),
        ("侍讲为什么引起朝臣争论",
         "《易》学和讲读是李仲言得到任用时的名义。编年在此以前交代郑注和王守澄如何促成他接近皇帝，又写李德裕曾反对任用。翰林侍讲可以接近君主，任命仍须经过外朝官制，与他后来成为宰相的制命相隔约一年。熟悉《易》学、能在宫中进言和取得中书职位是仕历中不同的节点。", "xun chron dey", "xun_lectures zhu_recalled", [wen,zhu,shou,dey]),
        ("从太和八年的改名到九年的入相",
         "太和九年夏天杨虞卿因京师传言获罪，李宗闵受牵连出贬，八年还任后不到一年又离开中枢。同年九月，李训和舒元舆在同一天成为宰相。这段任免把两人的仕历交会在一起。李训由翰林讲官通向中书，舒元舆则从参与案件审理到御史中丞，再进入宰相班次。", "xun shu chron", "zong_demoted shu_censor xun_shu_in", [wen,shu,zong]),
        ("王守澄的去位在朝会事变之前",
         "王守澄曾是郑注和李仲言进入宫中的重要引介者。太和九年先发生神策军中尉的变动，王守澄秋天由中尉改授观军容使，十月奉诏赐死。十一月的甘露之变又是另一次事件。把这些写在一条年表中，才能看出旧日的依附关系怎样改变，以及朝廷名义上的调职和实际军权如何交错。", "xun zhu chron eunuch", "qiu_left shou_title shou_dies @v43t_ganlu", [wen,shou,qiu,zhu]),
        ("事败以后，李训和郑注分处两地",
         "史书记文宗在朝中冲突时被内官带入禁中，李训逃离长安，后被捕并遭杀。郑注当时已经受任凤翔，相关处置从凤翔另传到京师。列传合写两人多年交往与最后的失败，编年则在相邻日次写不同地点的消息，阅读个人结局时，可以依次核对任职地、事发地和收到奏报的时间。", "xun zhu chron wen", "zhu_fengxiang @v43t_ganlu xun_ends zhu_dies", [wen,zhu,qiu]),
        ("参与事变和遭到事后追究如何区分",
         "李训传与编年都把李训放在谋划的核心。王涯等人的遭遇须看各自传记与事后追捕，王涯手书是在严讯后形成。中书官署、被捕者的家属与京城居民也受波及。按人分读可以保留不同证据的强弱，按时间分读则能把十一月的搜捕和十二月因另一轮传言发生的街市惊散接起来。", "xun ya jia shu chron", "@v43t_ganlu ya_statement capital_unease", [wen,ya,jia,shu]),
    ],
    zhu: [
        ("郑注如何从地方军府接近长安",
         "《旧唐书》从郑注以医术在军中游走写起，记他先获军帅延纳，继而与监军王守澄相结，后来得以进见。地方军府、监军和内廷形成一条可以查到名字的任用路径。官书夹有对其性格和早年行迹的评价，若要了解这一经历，宜把军府任职、与内官的往来和对评价的采信分开阅读。", "zhu chron eunuch", "zhu_recalled @v283_song_accused", [wen,shou]),
        ("从宋申锡案到文宗召见",
         "太和五年，王守澄将豆卢著的告发奏入。宋申锡传和编年为宋申锡辨诬，并写到郑注参与构陷。太和八年文宗又召郑注到京，文宗纪记他进药方一卷。两件事分隔数年，前者有关告发及朝廷处分，后者有关召见和进方。卷中方药内容与疗效难以由这一句话核清。", "zhu wen chron prior", "@v283_song_accused zhu_recalled", [wen,shou]),
        ("曲江浚池怎样进入朝廷议程",
         "文宗读杜甫曲江旧诗的故事见于史书，郑注传又将他与兴修提议相联系。太和九年另有调军士浚池、议亭馆用地等记事，年底还有停修敕令。诗写的是早年的曲江，传记所讲是文宗对旧境的理解，敕令所记是陆续作出的用地和工程决定。由此可沿着同一地名读两段相隔几十年的历史。", "zhu chron wen poem", "qujiang_start qujiang_stop", [wen,du]),
        ("茶法议论如何落到使职任命",
         "太和九年九月，编年记王涯请求改江淮、岭南茶法。郑注本传另把新茶法的议论与他相联，十月担任榷茶使的是王涯。十二月令狐楚以不便于民奏停，文宗准奏。这三处可用来确认建议、任命、撤回的次序，产区如何办理及商民究竟承担多少，则需要地方账目和其他文书。", "zhu ya wen chron", "tea_proposal tea_commission tea_stopped", [wen,ya]),
        ("京师一度流传的药物说法如何看",
         "杨虞卿案以前，编年记长安流传与郑注进药有关的传言。传言扩散、牵涉到谁而生案件、朝廷给谁定罪，是不同层面的事实。我们能从史书追踪的是传言如何酿成官场风波，以及舒元舆为何在当年接触此案。传言中的制药说法没有独立证据，患者病况也不能用这一说法倒推。", "zhu shu wen chron", "rumor shu_censor zong_demoted", [wen,shu,zong]),
        ("郑注最后的任地为什么重要",
         "九月郑注获凤翔节度使任命，十一月的宫中事变发生时他已经赴任。凤翔处置在编年和列传中自有线索；幕府多名官员随后受牵连，也见另行奏报。把郑注的结局和长安中书官员的处置分开，既便于理解两地消息的往返，也能看出一个地方军府的官员怎样被卷进朝廷的变局。", "zhu wen chron", "zhu_fengxiang @v43t_ganlu zhu_dies", [wen,xun,ya]),
    ],
    jia: [
        ("进士和制策在贾餗身上如何相接",
         "贾餗的餗读作素。《旧唐书》记他取得进士科第，后来又登制策甲科。两条经历可在同一人传记中查到。太和二年文宗亲试制科时，贾餗已在考官名单中，与冯宿、庞严同列。由自己应考到为朝廷考策，间隔数年，也经过不同任命。亲试、考官评阅、录取与授官各是考试史上的一环。", "jia wen prior", "@v281_exam_held", [wen,"t_liufen_tang"]),
        ("太和初年的制策如何认识贾餗的职掌",
         "文宗当年策问州县官吏、仓储和学校等事，刘蕡以宫内外权力和军令为重点作答。旧本纪给出了考策官名单，编年与刘蕡传则保留他作答以后引起的议论。由名单可以确认贾餗参与考策，他个人如何批阅每条对策没有留下逐项可核的记录。读不同人物的传记，能看到同一场考试的不同位置。", "jia wen prior", "@v281_exam_held", [wen,"t_liufen_tang"]),
        ("主持礼部贡举是什么经历",
         "贾餗本传记太和四年权知礼部贡举，次年正拜礼部侍郎。这段履历在入相以前。礼部贡举和文宗在殿上亲自策问的制科有各自的录取办法。到了太和七、八年，进士诗赋和经义取舍还有调整。比较这几条记事时，先认清何科、何年、何人主管，才能追问具体试文和实际录取。", "jia prior chron", "@v281_exam_held @v284_exam_change exam_back", [wen,dey]),
        ("浙西任命和入相为何挨在一起",
         "太和九年前，贾餗已任京兆尹。四月他获得出任浙西的命令，尚未赴镇，即改授同平章事。本纪与编年都可查这段连续任命。出镇诏书在先，入相在后，实际赴任另需证据。把贾餗与当月已经外任镇海的路随并读，就能看见同月人事调整中的两种去向。", "jia chron wen lu", "jia_in lu_out", [wen,lu]),
        ("甘露事变中能确认贾餗哪些事",
         "十一月朝会冲突后，贾餗一度离开，史书又记他投神策军，继而与同遭拘捕的朝臣一起被处置。王涯的手书在严讯中形成。贾餗自己的去向和遭遇，可以依本传和编年相互核对。要判断他是否事前参与密议，还要另查具体言行，遇害的记载本身只确定最后的处置。", "jia ya chron", "@v43t_ganlu ya_statement xun_ends", [wen,ya,shu]),
        ("两类史家判断各应放在何处",
         "后世论者既有为贾餗等所受处置鸣不平，也有史家从宰相职责出发，批评他们未能约束事态。一类说法关乎是否有罪及惩罚是否公允，一类关乎当时高官可以怎样行动。把这两类评论附在可以排出的年月之后阅读，才能保留贾餗历任考官、京兆尹与宰相的实际履历，理解评价是怎样建立在履历和事件之上的。", "jia ya chron", "jia_in @v43t_ganlu xun_ends", [wen,ya,xun]),
    ],
    shu: [
        ("进士出身之后走上监察官职",
         "《旧唐书》记舒元舆少时从学，元和间登进士第，曾入军府任职，后来成为监察御史。军府幕职让人处在地方节帅的属官体系中，御史则承担纠察、奏报等职务。本传保留他在这些官位上的行迹。到了太和九年，他从原有的监察资历走向更高的台职，随后出现在中书宰相班中。", "shu chron", "shu_censor xun_shu_in", [wen,xun]),
        ("九宫祭礼奏议所见的朝廷仪式",
         "舒元舆早年曾奏论九宫坛祭礼，主张改正祭时尊卑与礼节的安排。读这段传记，需要区分奏议提出的问题、朝廷是否答复与后来典制最终如何改变。同在文宗朝，太庙修奉前后也各见使臣启告、暂移和奉还神主等程序，可帮助读者理解为什么仪式会分成多次奏请和行礼。", "shu wen", "taimiao_move taimiao_back", [wen,tan]),
        ("杨虞卿案与舒元舆的新职",
         "太和九年六月长安传言发酵，牵出京兆尹杨虞卿，李宗闵为案进言后也遭出贬。舒元舆随后参与审理，编年又记他出任御史中丞。时间顺序可以查清，传言内容和案中当事人是否犯有被指的罪仍须分别求证。把舒元舆接案与官职变化接起来，能看见他在哪一环节进入了中枢视野。", "shu zong chron", "rumor zong_demoted shu_censor", [wen,zhu,zong]),
        ("为何与李训在同一天入相",
         "太和九年九月，李训与舒元舆同日获得同平章事。后者在任命前有对案情的审理和御史职务，李训的仕历则有翰林侍讲和改名。入相制命可以确定二人的职位相同，谁在其他议事环节扮演何种角色，应依据具体事情和史书的陈述再判断。此后至十一月事变，二人的任相时间都很短。", "shu xun wen chron", "xun_lectures shu_censor xun_shu_in", [wen,xun]),
        ("事变和捕杀为何须逐项看",
         "本纪和列传都记舒元舆在事变后遇害，编年还分记李训出逃与在京官员的拘捕和处置。王涯供状另有形成经过，应在王涯本传中看。舒元舆是新任宰相，且曾参与杨虞卿案。以这些可以核对的任职与言行了解他，胜过从一张同时被处置的名单给每个人推定一样的动机和责任。", "shu xun ya wen chron", "@v43t_ganlu ya_statement xun_ends", [wen,ya,jia,xun]),
        ("前后两批宰相如何在记载中衔接",
         "十一月中书经历搜捕与杀戮，事后朝廷安排部分大臣暂理机务，另任郑覃、李石为宰相。舒元舆九月入相、十一月遇害，是这段急剧变动的一部分。往下继续读安抚诏令，可以看到史书还记官署停顿、坊市惊散和扩大追捕的后果，理解宰相任免为何会与京城官民的处境出现在同一卷编年中。", "shu shi wen chron", "xun_shu_in new_council search_limits", [wen,shi,tan]),
    ],
    shi: [
        ("李石为什么熟悉军府与钱粮",
         "《旧唐书》称李石字中玉，元和年间登进士第，后曾随李听历事数镇。从地方幕府进入朝廷以后，他任过给事中、京兆尹等职。太和九年再由京兆进入掌财计的职位。这些经历提供了理解他后来兼判度支的背景。遇见史书并列的数项官名，可以逐一分清地方职务、在京差遣和朝会中的宰相身份。", "shi chron wen", "new_council", [wen,tan]),
        ("甘露之变后宰相如何重新补任",
         "事变以后，宰相和中书其他官员有人被捕、遇害，日常朝务必须有人承接。本纪和编年先后记令狐楚、郑覃暂参机务，以及郑覃、李石成为宰相。李石兼判度支。短期的参议安排与后来正式授相有各自的命令，李石并未因入相结束财计责任。这也是阅读后续安定官署与核理政务的起点。", "shi chron wen", "@v43t_ganlu xun_ends new_council", [wen,tan,ya]),
        ("新相面对的追捕范围",
         "宫变后的处置扩及官员家属，有传言使一些人继续受到威胁。李石本传和编年记新相进言，希望停止扩大范围；十二月又有安抚诏，除已受处置和指定追捕者外，余人不再问，另对部分受胁者和妄告作出安排。把进言和诏书放在相邻位置，可以分清劝谏主张与朝廷正式施行的条文。", "shi chron", "new_council search_limits", [wen,tan]),
        ("十二月街市为何又有人奔散",
         "巡边使者返抵京城后，编年记有传言引发惊扰，一些官吏和居民散去。李石等没有离开中书，坊市至晚渐安。事件发生在十一月甘露之变之后，记录写到官署、街市与人员分别怎样反应。李石传和编年的叙述可以互补，坊市的恢复也为读者提供了观察政局影响如何越过宫城的一处线索。", "shi chron wen", "@v43t_ganlu capital_unease search_limits", [wen,tan,qiu]),
        ("兼度支意味着哪些责任",
         "度支掌国家财政收支中的核计和支拨。李石传在他入相时仍记判度支，故不能把宫廷人事报道当成一份单纯的班次名录。此时的王涯茶法由令狐楚提议停止，李石兼度支与朝廷停榷茶发生在同一阶段，史书仍分别归给不同的人与命令。将财计和盐铁榷茶分线阅读有助于辨清职责。", "shi chron wen", "tea_commission new_council tea_stopped", [wen,ya,tan]),
        ("从受命入相到城中逐步安定",
         "《旧唐书》李石传以个人履职为中心，编年以政局每一阶段为中心。把兼度支、入相、留守中书与宽限追捕的记载连起来，可以了解变后朝廷如何继续处理政务，也能看出证据的边界。街市某日晚间渐安，是史书对一次惊扰结局的描述，京师居民的长期损失和当时权力配置还应结合别的记载来读。", "shi chron wen", "new_council capital_unease search_limits", [wen,tan,qiu]),
    ],
    ya: [
        ("王涯的手书为何要和茶法分开读",
         "太和九年的几笔记载都涉及王涯。九月奏改茶法，十月兼榷茶使，十一月被拘讯后作手书。本传和编年都注明手书是在遭受酷讯后形成。其上所陈和已经可核的任官、奏议是不同性质的材料。年底令狐楚奏请停止新法，还要到另一个月次核对。", "ya wen chron", "tea_proposal tea_commission ya_statement tea_stopped", [wen,zhu,qiu]),
    ],
    wen: [
        ("太和九年冬天的三条线索",
         "一条线索是十一月朝会冲突、追捕与事后朝官任免；一条是九月提出新茶法、十月置使和十二月停罢；另一条是十二月坊市另有一场惊扰及朝廷设限追捕。虽然编年将它们紧接着记录，各条的当事人、史料性质和后果都可以顺着相关条目再查。", "wen chron shi ya", "@v43t_ganlu new_council tea_stopped capital_unease", [shi,ya,qiu,tan]),
    ],
}

for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v285_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

period = "太和八至九年"
relations = [
    (xun,"以《易》学入侍讲，后任宰相","授侍讲及宰相职的皇帝","太和八年改名，九年与舒元舆同日入相。","xun chron wen"),
    (zhu,"召见后授以凤翔节度的朝臣","召见及委派其出镇的皇帝","郑注任凤翔时长安发生甘露之变。","zhu chron wen"),
    (jia,"由京兆尹入相的考策官","曾任其考制策及宰相的皇帝","获授浙西，未赴任即调入中书。","jia chron wen"),
    (shu,"由御史中丞入相的监察官","委任审案及入相的皇帝","太和九年九月与李训同日入相。","shu chron wen"),
    (shi,"事变后任相并仍判度支","在甘露事变后任命其为宰相的皇帝","留中书应对坊市惊扰，参与劝止株连。","shi chron wen"),
]
related = {pid for pid, *_ in relations}
data["associations"] = [
    row for row in data["associations"]
    if row["period"] != period or row["from"] != wen or row["to"] not in related
]
for pid, role, inverse, note, keys in relations:
    data["associations"].append({"from":wen, "to":pid, "role":role, "inverse":inverse, "period":period,
                                 "note":note, "sources":evidence(keys)})
extend(tables["reignContexts"][wen], "people", [pid for pid, *_ in relations])
extend(tables["reignContexts"][wen], "sources", list(refs.values()))

for key, pid, role, keys in [
    ("v281_exam_held", jia, "受命考制策", "jia wen"),
    ("v283_song_accused", zhu, "史传载参与构陷", "zhu"),
]:
    record = tables["events"][key]
    extend(record, "people", [pid])
    record["peopleRoles"][pid] = role
    extend(record, "sources", evidence(keys))

for key, guides in [
    ("v91t_shence_ganlu", [court, capital]),
    ("v284_exam_change", [exam]),
    ("v277_tea_rise", [tea]),
]:
    extend(tables["events"][key], "objects", guides)
extend(tables["events"]["v43t_ganlu"], "sources", ["v43t_jts17b"])
extend(tables["objects"][tea], "sources", tables["events"]["v277_tea_rise"]["sources"])

data["version"] = 259
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
