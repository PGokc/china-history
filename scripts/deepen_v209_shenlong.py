#!/usr/bin/env python3
"""Connect late Zhou governance and the 705 restoration with documentary and archaeological evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (208, 209)

wu, rui, zhong = "t_wuzetian", "t_ruizong", "t_zhongzong"
taiping, di = "t_taiping", "t_direnjie"
jian, chang, yong, guo = "t_zhangjianzhi", "t_zhangchangzong", "t_lixianhui", "t_guoyuanzhen"
tablet, stele, lines, beiting = "v43t_gold_tablet", "v235_obj_shengxian", "v235_obj_yongtai_lines", "v235_obj_beiting"
refs = dict(t206="v234_t206", annals="v43t_jts6", heirs="v43t_jts7", di="v233_di", gold="v234_song")

def index(key, field="id"):
    return {row[field]: row for row in data[key]}

def put(key, records, identifier, **fields):
    if identifier not in records:
        records[identifier] = {("person" if key == "articles" else "id"): identifier}
        data[key].append(records[identifier])
    records[identifier].update(fields)

def unique(values):
    return list(dict.fromkeys(values))

def evidence(keys):
    return [refs[key] for key in keys.split()]

sources = index("sources")
for key,title,url,note in [
    ("t207","《资治通鉴》卷二百七·唐纪二十三","https://zh.wikisource.org/wiki/資治通鑑/卷207","记武举、凉州差遣、造像罢役与神龙政变诸日。"),
    ("jian","《旧唐书》卷九十一·张柬之传","https://zh.wikisource.org/wiki/舊唐書/卷91#張柬之","载张柬之任地方官、入相、参与复唐与后来的贬徙。"),
    ("chang","《旧唐书》卷七十八·张行成传附张易之、张昌宗","https://zh.wikisource.org/wiki/舊唐書/卷78","同卷可核兄弟关系、官职和神龙政变前后记事。"),
    ("guo","《旧唐书》卷九十七·郭元振传","https://zh.wikisource.org/wiki/舊唐書/卷97#郭元振","记交涉、凉州屯田与边军治理。"),
    ("beiting","国家民委｜北庭故城遗址与北庭都护府","https://www.neac.gov.cn/seac/c103391/202211/1159634.shtml","记七〇二年设府，介绍吉木萨尔故城发掘及多时期遗存。"),
    ("tanghuiyao","《唐会要》卷七十三·北庭都护府","https://zh.wikisource.org/wiki/唐會要/卷073","记庭州沿革及长安二年设置北庭都护府。"),
    ("stele","中国国家博物馆｜升仙太子庙碑拓本","https://www.chnmuseum.cn/zp/zpml/gjwxbt/202008/t20200824_247154.shtml","馆藏拓本展示碑额飞白书与行草正文。"),
    ("lines","中国国家博物馆｜永泰公主阴线仕女画拓片","https://www.chnmuseum.cn/zp/zpml/gjwxbt/201912/t20191210_179244.shtml","说明石椁线刻的内容、出土地点及公主身世。"),
    ("epitaph","陕西师范大学｜永泰公主墓志","https://lishiwenhua.snnu.edu.cn/info/1733/10697.htm","提供墓志图与转录，记身份、卒年与归葬。"),
]:
    refs[key]=f"v235_{key}"
    put("sources", sources, refs[key], title=title, url=url, note=note)

people=index("people")
for pid,name,call,summary,note,parent,keys in [
    (jian,"张柬之","武周末任相，参与神龙政变","在武周任地方官并入相，705年与崔玄暐等迎李显监国，之后封爵又遭贬徙。","复唐功臣的任免出现在政变之后，须沿各次诏命追查。",None,"jian annals heirs t207"),
    (chang,"张昌宗","武周晚期内廷供奉，张易之之弟","受武则天任用，曾在控鹤监内供奉。与魏元忠等发生政治争议，705年在神龙政变中被杀。","旧史常将兄弟合写，控鹤监的主要官职与个人案情仍可分别查读。",None,"chang annals t206 t207"),
    (yong,"李仙蕙","李显之女，身后追封永泰公主","生前封永泰郡主，701年去世，后来改葬乾陵。墓志和史书对于其死亡经过留下不同线索。","永泰公主是追封称号。",zhong,"lines epitaph t207 heirs"),
    (guo,"郭元振","名震，字元振", "曾出使吐蕃，武周晚年任凉州都督，整治边地供给并令甘州兴办屯田。","任命、屯田措施和史书中的粮价数字可分别核对。",None,"guo t206 t207"),
]:
    put("people",people,pid,name=name,call=call,summary=summary,note=note,parent=parent,
        kind="人物",dynasty="tang",era="武周晚年至唐中宗时期",temple="",reign="",sources=evidence(keys))

rows=[
    ("control",699,"圣历二年", "政治","朝廷设控鹤监，张易之任监",
     "武则天设置控鹤监的官员，以张易之为监，张昌宗等为内供奉。参加者中也有文士。旧史又记此机构后来改名。",
     "内廷供奉和朝廷宰相的职权需要分别核查。员半千曾上疏主张撤去该机构。",
     {wu:"设官署并任人供奉",chang:"任内供奉"},"t206 annals chang",[]),
    ("goushan",699,"圣历二年二月", "文化","武则天过缑氏，谒升仙太子庙",
     "史书记武则天赴嵩山途中经过缑氏并谒庙。圣历二年立起的升仙太子庙碑记周灵王太子晋的升仙故事。",
     "谒庙、撰文与立碑可分别查读。699年碑刻与696年嵩山封禅各有日期。",
     {wu:"谒升仙太子庙并作碑文"},"t206 annals stele",[stele]),
    ("oath",699,"圣历二年", "政治","武则天命李武两家在明堂立誓",
     "武则天命皇太子李显、相王李旦、太平公主与武氏亲王等为誓，告天地于明堂。《通鉴》记誓文铭于铁券，藏在史馆。",
     "公开立誓发生在李显受立以后。家族名位、誓约和后来几方的政治关系可分别查考。",
     {wu:"命几方立誓",zhong:"以皇太子身份参与",rui:"以相王身份参与",taiping:"参加誓约"},"t206 annals",["v232_obj_mingtang"]),
    ("gold",700,"久视元年七月", "文化","胡超奉命在嵩山投武则天金简",
     "金简铭文署大周国主武曌，由使臣胡超奏告。铭文纪年为庚子年七月，所求与道教祈禳有关。",
     "金简说明仪式的名义、年月和代行者。696年嵩岳封禅以及699年缑氏立碑与这次投简各有记录。",
     {wu:"铭文所署的祈愿者"},"gold",[tablet]),
    ("yongtai",701,"大足元年九月", "社会","李仙蕙去世，后追封永泰公主",
     "李仙蕙生前封永泰郡主，701年去世。史书记她与兄长李重润、丈夫武延基的死亡同宫中议论张易之兄弟有关。李显复位后，她获追封并改葬乾陵。",
     "墓志留下卒年、身世与改葬资料。正史对案件经过及三人死法的叙述与墓志用语不同，难以确定李仙蕙的直接死因。",
     {wu:"在位时发生此案",zhong:"李仙蕙之父，复位后追封其女",yong:"生前为郡主，卒后追封公主",chang:"宫中议论所涉及的内廷供奉"},"t207 heirs epitaph lines chang",[lines]),
    ("liangzhou",701,"长安元年冬", "经济","郭元振任凉州都督，令甘州办屯田",
     "郭元振任凉州都督兼陇右军职，令甘州刺史李汉通兴办屯田。《通鉴》把此事与积贮军粮、凉州粮价变化相连。",
     "屯田把部分军粮供应安排在边州。史书给出的谷价与储备数字属于特定时地的记载。",
     {wu:"任郭元振掌凉州及陇右军务",guo:"令甘州兴办屯田"},"t207 guo",[]),
    ("military_exam",702,"长安二年正月", "文化","朝廷初设武举",
     "《通鉴》记长安二年正月初设武举。以考试选拔具备军事技能的人，成为取士的一项办法。",
     "690年洛城殿策试贡士与702年设武举各有纪年。武职仍可通过任官、军功等多种途径获得。",
     {wu:"在位时设武举"},"t207 annals",[]),
    ("beiting",702,"长安二年", "军事","武周在庭州设置北庭都护府",
     "朝廷在庭州设置北庭都护府，府治所对应的遗址位于今新疆吉木萨尔。安西都护府此前已在龟兹设治。",
     "庭州早已设城，702年是设府的纪年。北庭与安西的驻地及管辖变动须按不同阶段阅读。",
     {wu:"设北庭都护府"},"tanghuiyao beiting",[beiting]),
    ("wei_case",703,"长安三年秋", "政治","魏元忠因张昌宗告发被贬",
     "张昌宗指称魏元忠和高戬有不利于武则天的议论。朝廷召集对质，张说在庭上拒绝证实相关指控。魏元忠最终被贬。",
     "任官争执、告发与对质均见于史书。源材料未保存完整案卷，不能靠单句对话重建全部经过。",
     {wu:"下令对质并处分",chang:"告发魏元忠"},"t207 chang annals",[]),
    ("local_office",704,"长安四年三月", "社会","朝廷选京官外任州刺史",
     "李峤、唐休璟等提出京官重内任、轻外职，建议选熟悉政务的官员出任地方刺史。朝廷选韦嗣立、杨再思等检校刺史。",
     "地方办事成效因人而异。《通鉴》记少数人政绩得到称许，不能由选任诏令推定各州治理都已改善。",
     {wu:"在位时调整选任州刺史的方法"},"t207",[]),
    ("statue",704,"长安四年", "经济","白司马坂造像征资，朝廷听谏罢役",
     "朝廷向僧尼征资，在白司马坂拟建大像。李峤、张廷珪建议将有限财力用于赈济和减轻劳役。武则天下令停办。",
     "奏议记录了造像用度与救饥、民役之间的取舍，其中关于能够济助多少户是按设定金额推算。",
     {wu:"在位时启动营建，后听谏停役"},"t207",[]),
    ("jianzhi",704,"长安四年十月", "政治","张柬之进入中央议政机构",
     "张柬之由地方任职转入朝廷议政，史书载其任同凤阁鸾台平章事。次年宫廷权力交接时，他已在宰相位置。",
     "推荐他入朝与次年参与政变是两段经历。旧史关于荐举的叙述应同任命日期对读。",
     {wu:"在位时任张柬之入相",jian:"由地方经历转入朝廷议政"},"jian t207 annals",[]),
    ("coup",705,"神龙元年正月", "政治","张柬之等发动神龙政变",
     "张柬之、崔玄暐、敬晖、桓彦范、袁恕己等领兵进入宫禁，杀张易之、张昌宗。次日朝廷命皇太子李显监国。",
     "宫变、监国、传位、即位及恢复唐国号先后发生。正月的宫变开启政权交接，二月另有复唐诏令。",
     {wu:"宫变发生时仍在位",zhong:"宫变后奉命监国",jian:"参与策划和发动政变",chang:"在宫变中被杀",rui:"当时参与处置朝廷局势",taiping:"中宗本纪记其事后因功加号"},"t207 heirs jian chang",[]),
    ("enthrone",705,"神龙元年正月", "政治","武则天传位，李显再即皇帝位",
     "朝廷先命李显监国，随后武则天传位，李显在通天宫即位。武则天后来移居上阳宫。",
     "这是李显第二次即位。698年受立为太子与这次复位相隔数年。",
     {wu:"传位后移居上阳宫",zhong:"在通天宫重新即位",jian:"参与交接后受封赏"},"t207 annals heirs jian",[]),
    ("restore",705,"神龙元年二月", "政治","朝廷恢复唐国号，神都复称东都",
     "中宗颁诏恢复国号为唐，并令宗庙、部分官署称谓与礼制依旧。神都重新称东都。",
     "二月复唐诏在正月宫变和中宗即位之后。地方执行及个别官员的进退还有各自记录。",
     {zhong:"颁诏恢复唐国号",wu:"此时已移居上阳宫"},"t207 heirs annals",[]),
]
events=index("events")
ids={"coup":"v43t_shenlong"}
for key,year,date,category,title,body,impact,roles,keys,related in rows:
    eid=ids.setdefault(key,f"v235_{key}")
    put("events",events,eid,sortYear=year,year=f"{date}（{year}）",title=title,body=body,impact=impact,
        kind="历史事件",category=category,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=related)

objects=index("objects")
for oid,title,subtitle,body,note,figures,keys in [
    (stele,"升仙太子庙碑拓本","国博藏拓本所见的飞白碑额与行草正文",
     "碑额与正文\n\n碑额可见飞白字的露白笔画，正文行草相间。碑额、正文与题名所在位置不同，可以分层辨读。碑文以周灵王之子太子晋的升仙故事为主题。\n\n原石和纸上所见\n\n这件馆藏是碑拓，原碑立在缑氏山。拓片保留刻字的轮廓和布局。699年武则天谒庙以及同年立碑可以从不同记录核查。\n\n和金简比对\n\n碑文面向庙宇来访者，次年嵩山投金简又有单独的祈愿对象与代行者。两种文字的用处可以从书写载体和署名一起观察。",
     "此条所列国博藏品为碑拓。","t_wuzetian","stele t206 gold"),
    (lines,"永泰公主阴线仕女画拓片","从纸本拓片阅读乾陵陪葬墓石椁线刻",
     "从石刻转到纸上\n\n国博所藏为永泰公主墓石椁仕女刻画的拓片。阴线刻是把衣纹和轮廓刻入石面，拓印可以让这些凹线在纸上更清晰地呈现。\n\n用衣纹和人物位置读画\n\n仕女的立姿、衣袖和持物为墓葬图像提供观察线索。画面是葬仪空间中的人物表现，具体人物难以落实为李仙蕙生前身边的人。\n\n图像以外还有墓志\n\n墓志提供公主身份、卒年和改葬信息，正史叙述宫廷事件。图像、墓志和本纪各有用途。线刻不能说明她的直接死因。",
     "线刻依附石椁。馆藏拓片可用来核对线条与人物排列。",yong,"lines epitaph t207"),
    (beiting,"北庭故城遗址","吉木萨尔的庭州与北庭府治",
     "从城门辨认遗址\n\n北庭故城位于新疆吉木萨尔。考古工作涉及内城、外城多处城门与佛寺遗存。城墙和门址提供城市空间的证据。\n\n府治与更早的城\n\n702年在庭州置北庭都护府，沿用了原有城址。今日看到的遗存经过不同时期的积累，不能把每一段墙体都归入设府当年。\n\n从北庭看安西\n\n北庭和位于龟兹的安西都护府处在不同地点。读设府年代、治所和后续调整时，可以把朝廷任官、地方城址及政区沿革各自列出。",
     "此处为北庭府治相关遗存。具体城墙和建筑的年代应随考古层位判断。","t_wuzetian","beiting tanghuiyao"),
]:
    put("objects",objects,oid,title=title,subtitle=subtitle,body=body,note=note,
        people=[figures],sources=evidence(keys),dynasties=["tang"],symbol="building.columns" if oid==beiting else "doc.text")
objects[tablet]["sources"]=unique(evidence("gold")+objects[tablet]["sources"])
objects[tablet]["note"]="铭文可核对署名、纪年和胡超代行。所求除罪属于当时道教祈禳用语。"

chapters = {
    jian: [
        ("襄阳人怎样进入朝廷", "张柬之是襄州襄阳人。《旧唐书》记他早年入太学，后来中进士，任清源县丞。武则天朝召试贤良时，他年已六十余，被擢为监察御史。这次选拔与他初入仕途相隔多年。读到武周晚年七十余岁的宰相，可以回看此前县职和监察官两段履历。", "jian", "jianzhi", [wu]),
        ("对和亲提出异议后出守", "武周同突厥商议和亲时，张柬之曾反对以武氏亲王出婚。《旧唐书》把奏议及出任合州刺史相连，朝廷后来仍派武延秀出使。诏命、张柬之的主张以及默啜扣留武延秀的结果各有记载，奏议里的判断是当时的一方意见。", "jian t206", "@v234_marriage", [wu, "t_mochuo"]),
        ("长安四年十月入相", "列传记狄仁杰曾推荐张柬之，姚元之也在武周后期举荐过他。《资治通鉴》把张柬之参与议政的任命列在长安四年十月。荐举可以发生在任命前数年，曾经得到推荐也不等于立即进到宰相班列。他入相后数月才有宫廷政变。", "jian t207 di", "jianzhi", [di, "t_yaochong", wu]),
        ("神龙正月的宫廷交接", "武则天患病时，张柬之与崔玄暐、敬晖、桓彦范、袁恕己等联合行动，张易之与张昌宗被杀。《通鉴》也留下田归道拒绝随同的记载。参与者有宰相、宿卫官和太子一方的人，具体官员的响应各异，不能笼统归作整个朝廷一致行动。", "jian t207 heirs", "coup", [chang, wu, zhong]),
        ("李显即位与二月复唐", "行动次日李显监国，武则天随后传位，李显再即帝位。二月还有恢复唐国号及官署旧称等诏命。《旧唐书》在中宗本纪中也将这些事分开编排。人物传写张柬之的功劳，本纪提供交接各日的朝廷手续，两处材料可以互相参照。", "t207 heirs jian", "coup enthrone restore", [wu, zhong]),
        ("功臣封爵以后", "中宗即位后，张柬之先受封汉阳郡公，后来进封汉阳郡王。宫变带来的封赏并未决定他的仕途终点。旧史随后记他离开中央、被贬且死于迁徙所至之地。按先后看，短时间内政治地位发生了数次变化，不能把生平结束在复唐当年。", "jian heirs", "restore", [zhong]),
    ],
    chang: [
        ("张易之的弟弟进入内廷", "张昌宗是张易之之弟。《旧唐书》将兄弟合写，也分别列出他们入宫及任官的经历。朝廷往来中，张昌宗的名位与在武则天身边供奉有关。辨认史书里常说的二张，先要分清哪一人主管官署、哪一人受到具体指控。", "chang t206", "control", [wu]),
        ("控鹤监与奉宸府", "控鹤监设置后，张易之任监，张昌宗等任内供奉。其后有改称奉宸府的记录。机构人员中有供奉者和文士，员半千曾上疏反对这一安排。不同阶段的官称和每人的差遣宜跟随年月核对，不能用机构曾经的名称统称所有职务。", "chang annals t206 t207", "control", [wu]),
        ("皇室为二张请求封爵", "《通鉴》记长安年间太子、相王和太平公主曾请求封赏二张，朝廷并未依所请授予王号，张昌宗另获国公爵。此前李武诸人在明堂已奉命立誓。两件事都留下宫廷名位的记录，但请爵文字没有交代每位参与者心中的打算。", "t206 t207 chang", "oath", [zhong, rui, taiping]),
        ("魏元忠与高戬被告发", "张昌宗指称魏元忠和高戬有不利于武则天的议论。对质时张说拒绝佐证，魏元忠仍被贬。《通鉴》记录指控、对质及处分的先后。对质没有为指控提供所期待的证言，因此史书所录的指控应以有人提出诉称来读。", "t207 chang", "wei_case", [wu]),
        ("买田争议怎样处置", "武周末年，张昌宗兄弟还卷入强买人田的争议。史书写有司推按，又记皇帝对不同情节作出处理。现存材料主要保留官员就这件事的议论及最终处置，关于原有田主、价款和土地用途的细节，并不足以拼出一份完整的契约。", "t207 chang", "wei_case", [wu]),
        ("兄弟同时死于神龙政变", "神龙元年正月，张柬之等发动政变，张易之与张昌宗均被杀。此后李显先监国，武则天传位，二月有复唐制书。二张的结局是政变中的一件事，皇位交接和官制名号变化则从随后数日和次月的诏令才能读清。", "t207 chang heirs", "coup enthrone restore", [jian, zhong, wu]),
    ],
    yong: [
        ("从墓志认出李仙蕙", "永泰公主墓志记姓名李仙蕙，也记她是中宗之女。她生前封永泰郡主，所嫁为武延基。今天常用的公主称号来自李显复位后的追赠。把碑志中的后称与生前册封分开，就能理解为什么关于同一个人的资料同时出现两种称谓。", "epitaph lines heirs", "yongtai", [zhong]),
        ("李武之间有实际婚姻", "李仙蕙出自李显家，丈夫武延基出自武氏。武则天下令李显、李旦、太平公主和武氏诸王在明堂立誓，可见朝廷另外举行过公开的协调仪式。两家的婚姻关系虽能由墓志核对，婚礼与立誓各有依据，不能由其中之一推定另一事的结果。", "epitaph t206 lines", "oath yongtai", [wu, zhong]),
        ("三人去世怎么记载", "701年，李仙蕙去世。李重润、武延基的死亡也见于同一时期的史书。《通鉴》把三人的遭遇与议论张易之兄弟相连，墓志另载李仙蕙的卒日。编年书和墓志着眼不同，比较它们可以厘清记载的范围，还不足以落实她本人的直接死因。", "t207 epitaph heirs", "yongtai", [zhong, chang]),
        ("永泰公主为何归葬乾陵", "李显再即位后追封李仙蕙为永泰公主。墓志记神龙年间归葬于乾陵，这处陵寝的随葬空间与她初卒时的礼遇相隔数年。追赠、改葬和墓志采用的称谓可相互印证，理解这些安排也要联系中宗复位后朝廷的诏命。", "epitaph heirs lines", "yongtai enthrone", [zhong]),
        ("国博收藏的是石刻拓片", "墓内石椁留下用阴线刻出的仕女图像，中国国家博物馆收藏相关拓片。纸上可观察衣袖轮廓、人物的站姿与排列。刻画和拓印属于不同环节，看习俗与葬仪可以用这件图像资料，确认人物姓名仍须回到有文字的墓志。", "lines epitaph", "yongtai", []),
        ("把线刻、墓志和编年书对读", "线刻为乾陵陪葬墓提供图像，墓志保存身世与归葬时间，编年史把三人的遭遇放回武周末年的宫廷。三类材料留下的信息不同。就李仙蕙而言，可以确认身份、卒年与后来的改葬，关于701年宫中处置的细节仍有疑问。", "lines epitaph t207", "yongtai", [zhong, chang]),
    ],
    guo: [
        ("郭震为什么又叫郭元振", "郭震字元振，唐人常以字称呼他。《旧唐书》立郭元振传，记其登进士第后任通泉县尉。早年行事有轶闻式记载，后续使节差遣、任官和军事职责则可同编年史互校。人物姓名和字号可以用同一份传记核对，不必分作两人。", "guo", "liangzhou", []),
        ("安西四镇的驻兵交涉", "郭元振曾奉武周之命往吐蕃交涉。传记记录吐蕃一方要求撤去安西驻兵，郭元振从边境驻防与各方关系出发作答。此前重新取得安西四镇和之后驻军谈判各有纪年。读他的使节经历，可以借四镇地名还原问题所在。", "guo", "@v43t_four_garrisons", [wu]),
        ("赞婆来归与河陇差遣", "吐蕃内部失势的赞婆后来到武周一方，《通鉴》记郭元振受命前往迎接。迎接降附者可以由使节经办，之后还涉及人员和驻地安置。与安西撤兵谈判相比，这次差遣面对的是不同情势，前后材料不能并成同一次出使。", "t206 guo", "liangzhou", [wu]),
        ("甘州屯田服务凉州军需", "郭元振任凉州都督兼陇右军职后，令甘州刺史李汉通办屯田。耕种、储粮和边军消费各有地点，甘州投入生产，凉州可从邻近地区补充军粮。《通鉴》还记当地谷价和储备变化，这是史书对该处效果的记录，不能推广为全国粮价。", "t207 guo", "liangzhou", [wu]),
        ("分辨北庭、安西和凉州", "郭元振所任凉州在河西，庭州的北庭都护府与龟兹的安西都护府在更西。武周末年几个地方都见于边务记载，差遣和地理各不一样。北庭故城的内外城遗存还涉及多个年代，府治设置的纪年无法用来给整座遗址统一断代。", "beiting tanghuiyao t207 guo", "beiting liangzhou", [wu]),
        ("地方任职怎样留下具体措施", "郭元振的履历既有使节交涉，也有地方军政。把年、地、官衔和措施合着读，能从任命落到李汉通屯田这样的具体分工。史书褒奖边地政绩时常写百姓与士卒的反应，留存的数字与个别人户的感受仍有不同的证据层次。", "guo t207", "liangzhou", [wu]),
    ],
    wu: [
        ("嵩山封祀、缑氏立碑与投简", "696年封禅、699年升仙太子庙碑和700年金简各有纪年。缑氏碑拓可看飞白字额，金简可读武曌署名与代行者胡超。两件遗珍与山岳礼仪相邻，铭文内容和彼此用途可以分开阅读。", "t206 stele gold", "goushan gold", []),
        ("正月交接与二月复唐", "武周末年，李显已在储位，李旦仍为相王。705年正月宫变后，李显先监国，武则天随后传位，李显在通天宫即位。二月复唐诏另外调整国号和官署称谓。", "t207 heirs annals", "oath coup enthrone restore", [zhong, rui, jian, chang]),
    ],
    zhong: [
        ("由皇太子监国到第二次即位", "698年九月李显受立为太子，699年奉命参与明堂立誓。702年前后朝廷封赏与人事仍以武则天诏命为凭。705年正月，编年书分记宫变、监国、传位和第二次即位，二月另记回复唐号。", "t206 t207 heirs", "oath coup enthrone restore", [wu, jian, rui]),
        ("复位后追封永泰公主", "女儿李仙蕙去世时，李显尚为皇太子。复位以后，她由永泰郡主追封为永泰公主并改葬乾陵。国博藏有石椁仕女线刻拓片，墓志则提供她的世系、称号和归葬资料。", "heirs epitaph lines", "yongtai enthrone", [yong]),
    ],
}

articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v235_" not in part["id"]]
    for number, (title, body, keys, related, figures) in enumerate(parts, 1):
        links = [event[1:] if event.startswith("@") else ids[event] for event in related.split()]
        article["sections"].append(dict(id=f"{pid}_v235_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=links, sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "武周晚年"
associations = [
    (wu,jian,"任用的宰相","在其治下入相","张柬之在武周入相，后参与神龙政变。","jian t207"),
    (wu,chang,"内廷供奉","任用自己的武周皇帝","张昌宗长期供奉内廷。","chang t206 t207"),
    (wu,yong,"永泰郡主","在其生前在位的祖母","父亲李显在武周受立为太子。","epitaph t207 heirs"),
    (wu,guo,"凉州都督","委任自己镇守凉州的皇帝","郭元振任职后令甘州兴办屯田。","guo t207"),
    (zhong,jian,"参与迎立的宰相","神龙政变后监国并再即位的太子","宫变、监国与再即位见于不同日期。","jian t207 heirs"),
    (zhong,yong,"追封为永泰公主的女儿","复位后追封自己的父亲","中宗复位后追赠其女为永泰公主。","epitaph heirs"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)
if not any(row["from"] == yong and row["to"] == zhong and row["kind"] == "father" for row in data["familyLinks"]):
    data["familyLinks"].append({"from":yong,"to":zhong,"kind":"father","sources":evidence("epitaph heirs"),
                                "note":"永泰公主墓志所记父女关系。"})
contexts = index("reignContexts", "person")
for pid, event_ids, figures, keys in [
    (wu, list(ids.values()), [jian, chang, yong, guo], "t206 t207 stele gold epitaph guo"),
    (zhong, [ids["coup"], ids["enthrone"], ids["restore"]], [jian, yong], "t207 heirs jian epitaph"),
]:
    context = contexts[pid]
    context["events"] = unique(context["events"] + event_ids)
    context["people"] = unique(context["people"] + figures)
    context["sources"] = unique(context["sources"] + evidence(keys))
profile = index("dynastyProfiles")["tang"]
section = next(row for row in profile["sections"] if row["id"] == "tang-wuzhou")
addition = "李显立储后，武则天令李、武诸人在明堂立誓。武周也在这一时期整治河西军粮、设置北庭都护府，并在缑氏留下碑刻。705年正月宫变后，李显先监国，再次即位。二月诏书恢复唐国号和相关官署旧称。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + evidence("t207 heirs stele guo beiting"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 209
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
