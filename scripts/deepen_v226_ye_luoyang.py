#!/usr/bin/env python3
"""Trace the siege of Ye and the changes it brought to armies and households."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (225, 226)
tables = {}
for key in ("sources", "people", "events", "objects", "articles", "reignContexts", "dynastyProfiles"):
    field = "person" if key in ("articles", "reignContexts") else "id"
    tables[key] = {row[field]: row for row in data[key]}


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


refs = dict(start="v250_t220", su="v43t_jts10", an="v43t_jts200a",
            shi="v251_shi", goods="v43t_jts48", qi="v251_qi")
for key, title, url, note in [
    ("t", "《资治通鉴》卷二百二十一", "https://zh.wikisource.org/wiki/資治通鑑/卷221",
     "先记乾元二年相州的围解与换帅，后记史思明再入洛阳、河阳战事及荆襄平乱。"),
    ("li", "《旧唐书》卷一百零九·李嗣业传", "https://zh.wikisource.org/wiki/舊唐書/卷109#李嗣業",
     "载李嗣业的安西经历、参与收复两京及围攻相州。"),
    ("duan", "《旧唐书》卷一百二十八·段秀实传", "https://zh.wikisource.org/wiki/舊唐書/卷128#段秀實",
     "载段秀实、李嗣业在安西及镇西行营的任职和粮饷调度。"),
    ("yu", "《旧唐书》卷一百八十四·鱼朝恩传", "https://zh.wikisource.org/wiki/舊唐書/卷184#魚朝恩",
     "载鱼朝恩由内侍入军、观军容及后来掌神策军的经历。"),
    ("new_yu", "《新唐书》卷二百零七·鱼朝恩传", "https://zh.wikisource.org/wiki/新唐書/卷207#魚朝恩",
     "可比较相州败后鱼朝恩在陕州的军权及后来入京的记载。"),
    ("shihao", "《全唐诗》卷二百一十七·《石壕吏》", "https://zh.wikisource.org/wiki/全唐詩/卷217#石壕吏",
     "收录诗歌全文，注文提到陕县石壕镇。同卷还可查《新安吏》《潼关吏》等篇。"),
]:
    refs[key] = "v252_" + key
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


def event_id(key):
    return key[1:] if key.startswith("@") else "v252_" + key


su, guo, guang, shi = "t_suzong", "t_guoziyi", "t_liguangbi", "t_shisiming"
an, qing, li, yu = "t_anlushan", "t_anqingxu", "t_lisiye", "t_yuchaoen"
qi, xian, du, gao = "t_diwuqi", "t_lixian_qianyuan", "t_dufu", "t_gaoxianzhi"
coin, poem = "v251_obj_qianyuan", "v252_obj_shihao"

for pid, name, call, summary, note, parent, keys in [
    (qing, "安庆绪", "继安禄山掌燕，失洛阳后守邺",
     "安禄山之子。他在燕政权内取代父亲，两京易手后北撤至邺，与范阳的史思明时而交恶、时而求援，最后在邺城解围后被史思明所杀。",
     "邺郡在这段战事中也称相州，唐廷曾将相州改为邺郡，后又复州名。", an, "an start t"),
    (li, "李嗣业", "出身安西边军，战伤卒于相州",
     "由安西军中步卒将领起家，参加收复长安、洛阳。乾元年间率镇西、北庭行营参加相州围攻，负伤后去世。",
     "列传强调他善用陌刀。唐代陌刀的具体形制仍须结合文献和考古材料讨论。", None, "li duan t"),
    (yu, "鱼朝恩", "以内侍观军容，后掌神策",
     "肃宗朝任观军容宣慰处置使，参与相州战事和战后的将帅更换。代宗朝曾在陕州接应帝驾，此后神策军随之进入京师。",
     "相州时的观军容使与数年后掌握京城禁军，是不同阶段的军权。", None, "start t yu new_yu"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="安史之乱前后", temple="", reign="", sources=evidence(keys))

rows = [
    ("uighur", 758, "乾元元年八月（758）", "军事", "回纥再次遣兵，朔方将领统领援军",
     "回纥派骨啜特勒、帝德率骑兵协助唐廷攻安庆绪。肃宗令朔方左武锋使仆固怀恩统领这支援军。",
     "收复两京后的援兵属于新一轮动员。唐军、回纥部队和燕军在河北还有新的交战，各军去向可分时段追索。",
     {su:"命仆固怀恩统领援军",qing:"燕军主要对手"}, "start", []),
    ("command", 758, "乾元元年九月（758）", "政治", "九节度会兵，肃宗以鱼朝恩观军容",
     "肃宗先遣郭子仪等七节度使及平卢兵马使董秦讨安庆绪，又命李光弼、王思礼领部会战。《通鉴》解释说，郭、李均有大功，难分统属，朝廷遂未设元帅，另任鱼朝恩为观军容宣慰处置使。",
     "九节度说的是参战节度使。各道留下自己的指挥系统，跨军进退需要协调。后世史家指出的指挥弊端也要和粮道、久围的困境一起看。",
     {su:"派各镇出师并任鱼朝恩",guo:"领朔方军",guang:"领河东军增援",li:"领镇西、北庭行营",yu:"受命观军容",qing:"防守邺郡"}, "start yu", []),
    ("wei", 758, "乾元元年十月（758）", "军事", "唐军会于卫州，安庆绪退守邺城",
     "郭子仪部从杏园渡黄河，进至卫州。鲁炅等军从别处渡河，李嗣业军也到卫州会师。安庆绪来援，在卫州和愁思冈接连战败，退入邺城固守，遣薛嵩向史思明求援。",
     "各军会攻取胜后，任务从渡河与野战转为长期围城。范阳方面已能决定何时进兵及是否救援。",
     {guo:"率军渡河并击败来援燕军",li:"参与卫州会师",qing:"撤入邺城并求援",shi:"先派部将驻滏阳呼应"}, "start an li", []),
    ("weizhou", 758, "乾元元年冬（758—759）", "军事", "魏州易手，史思明取得南援据点",
     "围攻邺城期间，崔光远先取魏州。史思明分兵南下，乘守将更换夺城，崔光远逃至汴州。《通鉴》还记魏州破城后有大量人员被杀。",
     "魏州提供了史思明后来转向邺城的据点。先夺魏州与再至邺南是两段行动，史籍的伤亡数字宜视作其记录。",
     {shi:"率军取魏州",qing:"在邺城等待援军"}, "start t shi", []),
    ("lisiye", 759, "乾元二年正月（759）", "军事", "李嗣业伤卒，荔非元礼接掌所部",
     "镇西、北庭行营将领李嗣业攻邺中箭，伤重去世。荔非元礼接掌所部，此后继续在怀州任职并用段秀实为节度判官。",
     "这次接任在安阳河北大败以前。将领战死、代理领兵与继续维持驻军供给，分别见于本纪及传记。",
     {li:"攻邺中箭后去世",qing:"守邺城"}, "t li duan su", []),
    ("flood", 759, "乾元二年二月前后（759）", "社会", "围军壅漳水，邺城居民构栈求居",
     "唐军在邺城外筑垒、挖壕，壅漳水灌城。《通鉴》记井泉溢出，居住者搭起木栈，围困日久则城中缺粮。水深也妨碍有意出降的人外出。",
     "围城持续到次年春。工事同时改变城内取水、居住、觅粮和外出的条件，城中的困境可与围军的粮道合读。",
     {qing:"在城中固守",guo:"统所部参加围城"}, "t an", []),
    ("supplies", 759, "乾元二年三月前后（759）", "经济", "江淮与并汾转饷入邺，舟车屡遭截扰",
     "江淮和并、汾的供给由水陆两路运向相州。史思明部侵扰运输与采集，有人冒用唐军标识阻杀转运人员，并在舟车聚集时纵火。怀州方面，段秀实主持向镇西行营运草粮、募兵并买马。",
     "同一战区既有跨地区水陆转运，也有邻近州镇供给。从粮源起运到送达营地，任何一段受阻都可加剧营中缺食。",
     {shi:"部队进扰粮路",li:"其所部由怀州方向获得军用"}, "t duan", []),
    ("@v43t_anye", 759, "乾元二年三月（759）", "军事", "相州战事失利",
     "唐军在安阳河北迎击从魏州而来的史思明部，前部已交锋，郭子仪所领后部尚未列阵，忽起大风，双方一度不辨方向而退。唐军回撤时损失马匹和辎重，各镇多自归驻地。",
     "唐军未能继续围邺。粮道受扰、长期围困与各路缺少统一指挥都见于史载。郭子仪退保河桥，李光弼等仍能整队退回。",
     {su:"派诸节度使会攻",guo:"后阵未列，撤军断桥保东都",guang:"先接战，后来整队退回",
      shi:"率军进解邺围",qing:"在城内待援",yu:"出任观军容处置使"}, "t su yu", []),
    ("flight", 759, "乾元二年三月（759）", "社会", "相州败讯传至洛阳，士民逃入山谷",
     "相州各军溃退的消息传到洛阳后，城中士民四散进入山谷，留守崔圆等部分官吏南奔襄、邓，退兵所过亦有剽掠。郭子仪退保河阳桥，往来人员随后逐渐安定。",
     "这是相州战败引出的避难，史思明此时并未攻入洛阳。乾元二年九月另有一次东都撤守和居民外迁。",
     {guo:"以朔方军守护通往东都的河桥",shi:"其军与唐军交锋后北退"}, "t", []),
    ("end_yan", 759, "乾元二年三月（759）", "政治", "史思明杀安庆绪，接收邺城军府",
     "唐军退去后，安庆绪与史思明没有立即合营。史思明先以书信示好，约安庆绪结盟。安庆绪带少量骑兵到营后被杀，几个弟弟与部分燕臣也遇害。史思明随后进入邺城，接收军士、马匹和府库。",
     "史思明兼并了曾来求援的燕军，留下史朝义守相州，自回范阳。次月称帝发生在夺取军权之后。",
     {qing:"至史思明营中遇害",shi:"杀安庆绪，收其军府"}, "t an shi", []),
    ("shihao", 759, "乾元二年春（759）", "文化", "杜甫《石壕吏》写战后夜间征役",
     "杜甫从洛阳返华州的经历一般系在这一年春。《石壕吏》写旅人投宿石壕村，一户人家在夜间被官吏催征，老妇自述三个儿子的战事遭遇，并请求随吏往河阳。",
     "诗借一家人的话呈现征役与照护如何冲突。它能与正史的败军、避难记载对读，诗中的人物与对话仍须按文学作品理解。",
     {du:"作诗写夜间征役与一家人的离散"}, "shihao t", [poem]),
    ("yan_emperor", 759, "乾元二年四月（759）", "政治", "史思明称燕帝，改元顺天",
     "史思明回范阳后称大燕皇帝，改元顺天，立妻辛氏为皇后，封子史朝义为怀王，任周挚为相，并改范阳为燕京。",
     "他在本年正月于魏州自称大圣燕王。燕王、兼并安庆绪所部、燕帝三阶段相继发生。",
     {shi:"称帝并重新安排朝廷职任",qing:"前一月被杀"}, "t shi", []),
    ("recall", 759, "乾元二年七月（759）", "政治", "肃宗召郭子仪还京，以李光弼主行营",
     "相州败后，鱼朝恩向肃宗指责郭子仪。经朝廷调动，郭子仪还京，李光弼接掌朔方军。唐廷命赵王李系任天下兵马元帅，以李光弼为副并主持诸节度行营。",
     "这一次用亲王领元帅名位，李光弼负责行营，指挥安排和攻邺时发生了变化。朔方部内对于换帅也有抵触。",
     {su:"召回郭子仪并任命新帅",guo:"还京交出军权",guang:"代掌朔方并管行营",yu:"向肃宗指责郭子仪"},
     "t yu su", []),
    ("return", 759, "乾元二年八月（759）", "政治", "回纥更立可汗，宁国公主归唐",
     "娶宁国公主的毘伽阙可汗去世，回纥另立登里可汗。旧史记公主曾拒绝殉葬。回纥后来因她无子而同意归唐，她在本年八月到京师。",
     "公主婚后返回唐廷是朝廷之间的又一次交涉。回纥援军、婚姻和可汗更立各有时间，分开看更能说明两国关系的变化。",
     {su:"宁国公主之父"}, "t start su", []),
    ("xiang", 759, "乾元二年八月至九月（759）", "社会", "襄州军将起事，荆州失守后官吏避乱",
     "襄州将康楚元、张嘉延占据州城，刺史王政逃到荆州。朝廷遣使慰谕并换任刺史，未能使康楚元归顺。张嘉延随后攻入荆州，附近多州官吏闻讯躲入山谷。",
     "河南再起战事时，长江、汉水间也有动乱，两地人事与军需同时受到扰动。荆襄事起于当地军将，史籍未说他们听命于史思明。",
     {su:"遣使慰谕，后任命招讨使"}, "t su", []),
    ("exodus", 759, "乾元二年九月（759）", "社会", "李光弼撤东都官民，转守河阳",
     "汴州失守后，李光弼与留守韦陟等议守。他令东都官员西入关、河南尹带吏民出城避敌，并将油、铁等物资运往河阳。史思明随后进入空城，因戒备河阳驻军，转屯白马寺南。",
     "与三月败讯引发的疏散相比，这次撤出有官署文书和转运安排。守军要兼顾黄河渡桥、通向泽潞的线路及西面的关口。",
     {guang:"部署官民撤出，转守河阳",shi:"继取汴州后进入洛阳"}, "t shi", []),
    ("coin", 759, "乾元二年九月（759）", "经济", "绛州奉诏铸重轮钱，京官冬俸用新钱",
     "《通鉴》在这一月记朝廷命绛州铸加重轮的乾元重宝大钱，一枚按五十计，并命欠俸的京官用新钱领取冬季俸料。此前当十的乾元重宝、开元通宝仍在流通。",
     "《旧唐书·食货志》把第五琦入相与议铸重轮钱叙在一起。《通鉴》另载九月绛州铸钱诏。可分辨倡议、地方开铸命令和薪俸支付。",
     {su:"下令绛州铸钱并给京官俸料",qi:"建议推动重轮大钱"}, "t goods qi", [coin]),
    ("heyang", 759, "乾元二年十月（759）", "军事", "河阳数处接战，李光弼保住渡河据点",
     "史思明部攻河阳，李抱玉守南城，荔非元礼抵挡攻中潬的燕军，李光弼调兵北城并约定以旗传令。燕将周挚败退，史思明随后解除对南城的攻势。",
     "河阳各城、河中的沙洲及连接道路可以相互支应。守住它们使燕军难以把取得洛阳的成果继续向北或向西扩大。",
     {guang:"调度诸城守军并指挥反击",shi:"领燕军攻河阳"}, "t shi", []),
    ("jing", 759, "乾元二年十一月（759）", "经济", "韦伦平荆襄，收回遭夺的租庸钱",
     "商州刺史韦伦兼管荆襄等道租庸，从邓州一带招抚前来归降者，随后进兵擒获康楚元。编年史还记官军收回此前被夺的租庸钱。",
     "韦伦同时承担地方财政和军事任务。租庸钱被夺及收回，说明乱事也使官府收缴和调拨财赋受阻。史籍所载总额宜视作当时的记录。",
     {su:"在位期间平复荆襄"}, "t su", []),
    ("devalue", 759, "乾元二年十一月（759）", "经济", "三种钱并用，物价上涨，第五琦被贬",
     "开元钱、乾元当十钱和重轮当五十钱并行。《通鉴》记私铸增多、谷价上扬和饥饿。朝臣将问题归咎于第五琦，他被贬为忠州长史。",
     "史书将币价扰动和新钱相连。当时还有饥馑和转运受扰，货币政策与粮食供给需结合阅读。各地实际交易折值难由一条诏令还原。",
     {qi:"铸钱政策受指责，被贬出京",su:"在位时第五琦罢相外贬"}, "t goods qi", [coin]),
]

for key, year, date, category, title, body, impact, roles, refs_keys, objects in rows:
    put("events", event_id(key), title=title, year=date, sortYear=year, kind="历史事件",
        category=category, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(refs_keys), objects=objects)

for key, pid, role, refs_keys in [
    ("v249_yan", qing, "参与杀安禄山的谋议，随后在洛阳继位", "an"),
    ("v245_xiaobolu", li, "列传载其率步军先登", "li"),
    ("v250_reassemble", qing, "退邺郡后重新聚集部众", "an"),
    ("v250_luoyang", qing, "从洛阳退向河北", "an"),
    ("v251_accept", qing, "从邺郡遣人向范阳征兵", "an start"),
    ("v250_xiangji", li, "随官军在香积寺北迎战燕军", "li"),
    ("v250_xin", li, "参加陕郡新店战事", "li"),
]:
    event = tables["events"][key]
    extend(event, "people", [pid])
    event.setdefault("peopleRoles", {})[pid] = role
    extend(event, "sources", evidence(refs_keys))

put("objects", poem, title="《石壕吏》", subtitle="从一户人家的夜晚读相州败后的征役",
    image=None, symbol="book.closed", people=[du], dynasties=["tang"],
    body="听见什么\n\n“暮投石壕村，有吏夜捉人。老翁逾墙走，老妇出门看。”诗从借宿者的见闻起笔，只写几句，便交代了投宿的时间和一家人的应对。末尾旅客天明继续赶路，告别时只见老翁。\n\n一家人的分工\n\n老妇说三个儿子戍守邺城，两人新亡。家中还有吃奶的孙儿和照料孩子的人。老妇提出随吏去河阳，为军中做早饭。石壕是投宿的村落，邺是此前的前线，河阳是老妇请求前去服役的地方。三个地名把家里的丧事、眼前的征役和官军新的部署连在一起。\n\n怎样与史书同读\n\n《资治通鉴》从军事和官府角度记邺城围困、唐军溃散及洛阳士民逃避。杜诗让读者留意征役如何牵动家里的老人、妇女和孩子。诗只留下老妇的陈述，官吏的具体问话没有写出。理解田亩、户籍或服役年龄等制度，还要另找政令和地方文书。\n\n与同卷的两首诗并读\n\n《新安吏》中，年轻人被选派从军，送行的亲人在城下哭泣。《潼关吏》则让读者随守关者看山势、工事和道路。《石壕吏》把叙事留在借宿处。三个地点分别照见点兵、设防和家人应对征役的经历。",
    note="所引诗句据《全唐诗》卷二百一十七，转写为简体。诗通常系于759年。", sources=evidence("shihao t"))

family = {"from": qing, "to": an, "kind": "father", "sources": evidence("an"),
          "note": "安庆绪是安禄山之子，曾在燕政权中取代父亲。"}
if not any(row["from"] == qing and row["to"] == an and row["kind"] == "father"
           for row in data["familyLinks"]):
    data["familyLinks"].append(family)

chapters = {
    qing: [
        ("从安氏诸子到燕政权继任者", "安庆绪是安禄山的儿子。安禄山据洛阳、建立燕政权后，父子之间的继承问题牵涉其诸子、近侍和燕廷官员。《旧唐书》记庆绪与严庄、李猪儿合谋，安禄山被杀，庆绪随后掌权。读这段要看宫内怎样完成交接，以及军府人员怎样承认新主。", "an", "@v249_yan", [an]),
        ("退出洛阳之后，仍能在邺集兵", "唐、回纥联军攻入关中并向东推进时，安庆绪舍洛阳北走。最初随从有限，但邺有府库、甲仗和各处退回的燕军，仍可招集人马。《通鉴》还记崔乾祐受命总中外之兵，蔡希德则因内部争斗被杀。看占据的城镇和能调动的人马，才能理解他如何再守邺。", "start an", "@v250_luoyang @v250_reassemble", [guo,shi]),
        ("范阳拒调兵，后又成求援对象", "安庆绪想从史思明处征调部队，但范阳军留在当地，史思明另派人向唐廷请降。758年唐军在卫州取胜，安庆绪又在愁思冈失利，只得退守邺并遣薛嵩求援，希望用位号换取兵力。史思明先派部将驻滏阳，继而屯魏州，唐军对邺的围困因而有了外线对手。", "start an shi", "@v251_accept wei weizhou", [guo,shi]),
        ("城中守备与城外粮路", "城外围军筑垒壅水，城里的人要搭木栈避水，食物渐尽。史思明则从魏州威胁围军，将骑兵与小股袭扰力量投入粮道。城中的安庆绪与城外的史思明分别使用自己的部队。撤去围城的唐军，也把部分存粮遗在营中。此时邺城的归属仍未定下来。", "t", "flood supplies @v43t_anye", [shi,guo]),
        ("从请盟到被夺军府", "解围后，安庆绪曾与身边将领商议固守。他后遣使向史思明表示愿交玺绶，又被书信和盟约引向对方营中。史思明指责他杀父夺位，将他和数名弟弟一并杀掉，并收其士卒、府库与州县。史书保留的席间言词可以说明史思明如何为夺权辩护，军队改隶与四月称帝可分别核查。", "t an shi", "end_yan yan_emperor", [an,shi]),
    ],
    li: [
        ("从募兵入安西到带领步军", "李嗣业是京兆高陵人，天宝初随募兵到安西。《旧唐书》记他在部队习用陌刀时善于持刀冲阵，因此由队头逐步升任。高仙芝出兵勃律时，李嗣业与田珍领持长刀的步军，其后又从军作战立功。《旧唐书》本传将勃律之战记于天宝七载，《通鉴》记高仙芝取小勃律在六载，相关事件采用《通鉴》纪年。", "li", "@v245_xiaobolu", [gao]),
        ("从安西调来接援唐廷", "安史之乱中，唐廷从西北边镇调兵。李嗣业率军向内地赴援，段秀实也在其军供职。《旧唐书》记安西节度使梁宰起初犹豫，李嗣业经段秀实劝说，向梁宰请发兵。驰援并非诏令一到便完成，而要经过军府决定、集合步骑和一路供给。西北部队到朔方后，其任务转成护卫唐廷和参加收复两京。", "li duan", "@v250_xiangji", [su,guo]),
        ("香积寺和新店的前锋", "香积寺北交锋时，官军前部一度动摇。列传记李嗣业持长刀迎战，率步兵重新向前。唐军从长安东进，至陕郡新店又遭燕军阻击。两役均涉及步军、骑兵与侧击力量，李嗣业在编队中的作用可以从其列传读到。功臣传描写冲阵的细节，还可与编年史按两处地点并读。", "li start", "@v250_xiangji @v250_xin", [guo]),
        ("河北行营与怀州留后", "乾元元年，李嗣业率镇西、北庭行营军参与河北会战，至卫州与郭子仪等会合。他在怀州委段秀实主持留后事务。围军日久粮乏时，段秀实经办草粮、招募和购马，物资和人员继续向前方集结。将领和留后的分工提示，行营能否久驻不只取决于阵前兵数。", "start t duan", "command wei supplies", [guo]),
        ("相州箭伤与指挥交接", "759年正月，李嗣业在攻邺时中箭，因伤去世，荔非元礼接掌部众。三月围军在安阳河北退败时，李嗣业已经去世。荔非元礼后来在河阳受李光弼调度，镇西行营仍参与作战。传记中围城伤亡、正式任命和部队后续部署，可以按时间分开读。", "t li duan", "lisiye @v43t_anye heyang", [guang,su]),
    ],
    yu: [
        ("内侍为什么会出现在军前", "鱼朝恩原以内侍任职。安史战事扩大后，唐廷让近侍传诏、督察或慰劳诸军。鱼朝恩得到肃宗信任并参与军务。这类差遣能让皇帝了解军中消息，也会与主将已经拥有的职权相交。相州前他在禁廷和军队间积累的经历，可与战时授予他的使名串联。", "yu new_yu start", "command", [su]),
        ("九节度之上留下怎样的空缺", "相州集结时，郭子仪、李光弼皆为当时功将。肃宗难令二人相统属，未置元帅，却以鱼朝恩为观军容宣慰处置使。各路将领继续指挥本镇军士，鱼朝恩在议战时有实权。759年正月李光弼建议联合朔方军去魏城逼战，鱼朝恩不同意，提议搁置。", "start t yu", "command weizhou", [su,guang,guo]),
        ("兵败以后如何换帅", "安阳河北战后，郭子仪先退保河桥，三月仍受东面数道元帅任命。鱼朝恩后来向肃宗指摘郭子仪的过失。七月郭被召回，朔方交给李光弼，朝廷另以赵王为元帅。任免是败后数月内的人事调整。长官更换后将领和士卒是否依令，还牵涉本军内部的旧关系。", "t yu", "@v43t_anye recall", [guo,guang]),
        ("从陕州到禁军", "鱼朝恩在相州败后转驻陕州，与神策军形成直接关系。代宗在吐蕃进逼长安时出奔陕州，得到驻军接应。还京后这支军队随行，逐渐成为禁军中的重要力量。相州观军容与陕州握有驻军、进京掌禁卫并非同一职任，权势增长要从所掌部队与所在地点来理解。", "yu new_yu", "recall", ["t_daizong"]),
        ("史书如何记载权势终结", "代宗朝，鱼朝恩的身份从主持军务延伸到禁廷和学校。他后来与宰相元载交恶，代宗也逐渐收束其权力。旧、新两部唐书都把结局放在大历五年，对死亡经过的表述有所不同。列传里的评语流露出作者对内侍掌兵与干政的看法，读者可以先按任命、驻军与罢职核对可确认的转折。", "yu new_yu", "", ["t_daizong"]),
    ],
    su: [
        ("没有元帅的相州联军", "收复两京后，肃宗令数道节度出军合攻邺城。郭子仪与李光弼各为一军主将，鱼朝恩以观军容宣慰处置使进入统军体系。围困日久，史思明又截扰供运。三月大败后，朝廷先任郭子仪为数道元帅，七月再调李光弼代掌朔方，另立赵王名位。这些调整与当年洛阳、河阳战局相连。", "start t su", "command supplies @v43t_anye recall", [guo,guang,yu]),
        ("新钱进入俸禄，也进入市场", "第五琦建议铸新钱后，朝廷曾以当十钱赏赐百官、军士。次年绛州受命铸重轮钱时，诏令还用新钱补付京官冬料。旧钱继续在市上流通，几种币值同时计价，私铸与粮价上涨接踵而来。诏令写明国库怎么支付，编年史则给出政策推行后京师与地方的不同反应。", "start t goods", "@v251_copper coin devalue", [qi]),
    ],
    du: [
        ("从洛阳回华州，写石壕一夜", "乾元二年春，杜甫行经陕地的经历常与相州失利后的征发合读。《石壕吏》不直陈一条诏令，只写借宿处进人、离人的一个夜晚。老妇讲到家中三子、两名妇人与一个婴儿，在一句愿备晨炊中把村舍和军营相接。同卷《新安吏》《潼关吏》又写到点兵与关防，视线各有侧重。", "shihao t", "shihao flight @v43t_anye", []),
    ],
    shi: [
        ("先解邺围，再接收安氏军事资源", "占有魏州之后，史思明没有立刻和唐军决战。他先从外围切断部分供运，等到三月来到邺城附近才与围军交锋。唐军退却时，他重新收整所部，转而在盟约中杀掉安庆绪并接收其军。四月称帝后，史思明仍需将这些先前各自驻守的部队编入他新设的燕廷。", "start t shi", "weizhou supplies end_yan yan_emperor", [qing,guo]),
        ("从渡河会汴到东都作战", "秋季史思明从多路渡河，汴州守军战败归降，燕军向西推进。李光弼撤东都军民到别处，亲自到河阳设防。史思明进入洛阳后转屯白马寺南，由那里进攻河阳。河桥和沿线城垒仍受唐军控制，使燕军入洛以后仍面对北面来敌。", "t shi", "exodus heyang", [guang]),
    ],
}

for pid, parts in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=f"{person['name']}：{person['call']}", dek=person["summary"],
            sections=[], sources=[])
    article = tables["articles"][pid]
    prefix = f"{pid}_v252_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body,
                                        kind="史实与解读", people=people, sources=evidence(keys),
                                        events=[event_id(link) for link in links.split()]))
    extend(article, "sources", [source for row in article["sections"] for source in row["sources"]])
    extend(person, "sources", article["sources"])

relations = [
    (su, qing, "相州战事中唐军讨伐的燕主", "调兵围邺的唐帝", "肃宗调各节度使赴河北。安庆绪据邺守城，后被史思明所杀。", "start t an"),
    (su, li, "由西北入援的行营将领", "在位期间调集西北驻军平乱的皇帝", "李嗣业参与收复两京、攻打相州，领镇西、北庭行营。", "li t"),
    (su, yu, "出任观军容使的内侍", "授他观军容使的皇帝", "九节度使围邺期间，鱼朝恩受命为观军容宣慰处置使。", "start t yu"),
    (shi, qing, "先求援、后被他杀害的燕主", "接收其邺城军府的将领", "安庆绪向范阳求援。解围后史思明杀安庆绪，兼并其所部。", "start t an"),
]
period = "乾元年间相州攻守"
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

context = tables["reignContexts"][su]
extend(context, "events", [event_id(row[0]) for row in rows])
extend(context, "people", [qing, li, yu])
extend(context, "sources", evidence("start t li yu shihao"))

profile = tables["dynastyProfiles"]["tang"]
section = next(row for row in profile["sections"] if row["id"] == "tang-transformation")
addition = ("759年相州战事牵涉江淮与并汾的粮路。围军退败后，安庆绪被史思明所杀，唐军也经历换帅与洛阳撤守。"
            "杜甫《石壕吏》让读者从一个村落和一户人家的视角观察同一时期的征役与离散。")
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
extend(section, "sources", evidence("t shihao"))
extend(profile, "sources", section["sources"])

data["version"] = 226
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
