#!/usr/bin/env python3
"""Connect mid-Dali fiscal policy, southern recovery and material culture."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (232, 233)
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
    return key[1:] if key.startswith("@") else "v259_" + key


refs = dict(t="v256_next", lulong="v258_lulong", yuan="v255_yuan")
for key, title, url, note in [
    ("local", "《新唐书》卷一百四十三·元结、王翃传", "https://zh.wikisource.org/wiki/新唐書/卷143",
     "两传记道州减免、容管寄治、地方协作与军府收复。"),
    ("wang", "《旧唐书》卷一百五十七·王翃传", "https://zh.wikisource.org/wiki/舊唐書/卷157#王翃",
     "载王翃领容管、收复容州与转任河中、京兆等地的经历。"),
    ("li", "《旧唐书》卷一百三十一·李勉传", "https://zh.wikisource.org/wiki/舊唐書/卷131#李勉",
     "载李勉随肃宗至灵武、主政岭南、与王翃合兵及广州市舶见闻。"),
    ("han", "《旧唐书》卷一百二十九·韩滉传", "https://zh.wikisource.org/wiki/舊唐書/卷129#韓滉",
     "载韩滉掌度支、江南防务、转运以及性情和能画。"),
    ("li_jian", "《新唐书》卷一百四十六·李栖筠传", "https://zh.wikisource.org/wiki/新唐書/卷146#李棲筠",
     "记李栖筠任地方及监察职务，与元载等人的朝中往还。"),
    ("tax", "《文苑英华》｜京兆减税制等诏敕", "https://zh.wikisource.org/wiki/文苑英華_(四庫全書本)/全覽15",
     "保存京兆按夏麦、秋税及田等定额的诏文，也存荒田和徭役规定。"),
    ("rates", "《旧唐书》卷四十八·食货上", "https://zh.wikisource.org/wiki/舊唐書/卷48",
     "记769年按户等计税钱，次年京兆地税分夏、秋与田地等第。"),
    ("poems", "《全唐诗》卷二百四十一·元结道州诗", "https://zh.wikisource.org/wiki/御定全唐詩_(四庫全書本)/卷241",
     "留存《舂陵行》《贼退示官吏》诗序与正文，可看到作者任道州刺史时所陈困境。"),
    ("du_response", "《杜诗详注》卷十九·《同元使君舂陵行》", "https://zh.wikisource.org/wiki/杜詩詳註_(四庫全書本)/卷19",
     "杜甫诗前的序列举他读到的两首道州诗，并说明作答的缘由。"),
    ("inscription", "元结《大唐中兴颂》并序", "https://zh.wikisource.org/wiki/大唐中興頌（並序）",
     "《全唐文》卷三百八十收录颂及序，可与原刻、后世拓本对读。"),
    ("wuxi_museum", "中国国家博物馆｜永州摩崖石刻拓片展", "https://www.chnmuseum.cn/portals/0/web/zt/202109mhzxs/",
     "以拓片介绍永州石刻，列明《大唐中兴颂》的年代、撰文者和书者。"),
    ("wuxi_rub", "故宫博物院｜宋拓唐《大唐中兴颂》", "https://www.dpm.org.cn/collection/impres/228473.html",
     "记录771年六月祁阳浯溪原刻，以及馆藏宋拓的装裱、纸墨和图像。"),
    ("wuxi_photo", "松照庵｜《大唐中兴颂》摩崖实景", "https://commons.wikimedia.org/wiki/File:大曆六年（771）大唐中興頌.jpg",
     "2025年摄于浯溪，按 CC BY-SA 4.0 授权。App 内所用图像经缩放。"),
    ("cc", "Creative Commons｜CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
     "浯溪摩崖实景及缩放版本所用许可。"),
    ("ox_museum", "故宫博物院｜韩滉《五牛图》卷", "https://www.dpm.org.cn/collection/paint/234599.html",
     "列馆藏号新00087179、画心尺寸、纸质与历代题跋。"),
    ("ox_study", "故宫博物院｜《兴托春犁》", "https://www.dpm.org.cn/explode/others/255256.html",
     "馆方研究介绍画面、纸质鉴定及作品保存。"),
    ("ox_photo", "Wikimedia Commons｜《五牛图》画心图像", "https://commons.wikimedia.org/wiki/File:Wuniutu.jpg",
     "公有领域作品的二维翻拍，图中可见五牛的姿态和部分后世题跋、印鉴。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


da, yuan, yz, guo = "t_daizong", "t_yuanzai", "t_yanzhenqing", "t_guoziyi"
du, zhu, han, yuanjie, wang, limian = "t_dufu", "t_zhuxicai", "t_hanhuang", "t_yuanjie", "t_wanghong", "t_limian"
wuxi, oxen, poems, tax_text = (eid(key) for key in ("obj_wuxi", "obj_oxen", "obj_daozhou", "obj_tax"))

new_people = [
    (yuanjie, "元结", "任道州刺史与容管经略使，撰《大唐中兴颂》",
     "安史之乱中曾参与防守和军务。任道州刺史时请求减免征调，作诗记战后居民处境。后来任容管经略使，并与颜真卿合作，将《大唐中兴颂》刻于浯溪。",
     "诗序、列传与石刻各记录不同侧面。道州户口数字见于诗序和传记。", "local t poems inscription wuxi_rub"),
    (wang, "王翃", "招募部众、联络邻州，恢复容管治所",
     "代宗朝任容管经略使，起初寄治藤州一带。募集兵力并取得李勉等支持后夺回容州。后来转任河中、京兆等处。",
     "翃读 hóng。列传从军府角度记录战事，当地各群体经历仍需更多材料。", "local wang t"),
    (limian, "李勉", "任广州刺史、岭南节度使，后镇永平",
     "肃宗时在灵武任职，曾经办京兆与外州事务。赴广州后与容管王翃协同用兵。史书还记录其任内海舶抵广州的情况。",
     "旧史所列海舶数量可观察任内变化，难以据此重建广州港逐年贸易规模。", "li t"),
    (han, "韩滉", "掌度支、后领两浙，传有《五牛图》",
     "大历六年任户部侍郎、判度支，整顿财赋簿书与仓库出纳。德宗朝镇守东南并经办物资转输。故宫收藏其名下的《五牛图》卷。",
     "滉读 huàng。故宫将《五牛图》著录为唐韩滉作，画心无作者署款。", "han t ox_museum ox_study"),
]
for pid, name, call, summary, note, keys in new_people:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="唐肃宗至德宗朝", temple="", reign="", sources=evidence(keys))

rows = [
    ("daozhou", 763, "广德元年起（763）", "社会", "元结在道州为受损居民请免征调",
     "元结出任道州刺史，诗序称经过战乱，旧有户口锐减，官府短时又收到各使大批催征文书。列传记他上奏为当地百姓请求减免，并为流散归来者安排田舍。",
     "诗序呈现地方官怎样向上陈述灾情，列传记录朝廷许可与后续措施。户数属于传世记载，难作精确的当地人口统计。",
     {yuanjie:"任道州刺史并上奏请免", da:"批准部分减免请求"}, "local poems", [poems]),
    ("household_money", 769, "大历四年正月（769）", "经济", "朝廷按九等户定年度税钱",
     "史书记朝廷按户等规定每年缴纳的税钱，上上户四千文，下下户五百文。另对在任官员按品秩比照户等计征。",
     "这里规定的是按户征收的钱，次年京兆地税有按亩收谷的定额。两个表一个看户等，一个看田亩与季节。",
     {da:"在位时按户等定税钱"}, "rates", []),
    ("tax_rate", 770, "大历五年三月（770）", "经济", "京兆地税分别核定夏秋税额",
     "史书所录京兆税额分夏、秋及田等。夏税上田每亩六升、下田四升，秋税上田五升、下田三升。重新开垦的荒田两季均按每亩二升。",
     "这些是京兆府的谷物地税额。青苗钱以钱计算，德宗朝两税法又另有规定。令文留下标准，实征结果仍须其他账簿核对。",
     {da:"在位时核定京兆府不同田等的夏秋税额"}, "tax rates", [tax_text]),
    ("southern_policy", 771, "大历六年春（771）", "军事", "王翃联络义州、藤州，取回容州",
     "梁崇牵等据容州后，几任容管经略使暂在藤、梧一带治事。王翃到任后出资募人，又赴广州请求李勉支持，联合义州、藤州进攻，夺回容州并擒梁崇牵。",
     "容管是岭南分区的军政机构。治所失守后仍可寄治，重返容州则动用了地方招募、邻州协作和岭南节度的支持。",
     {wang:"以容管经略使主持收复容州", limian:"应王翃请求向诸州移牒", yuanjie:"前任经略使，任内曾寄治藤梧"}, "t local wang", []),
    ("lingnan", 771, "大历六年三月（771）", "军事", "李勉遣将与容管合兵，岭南战事趋缓",
     "番禺冯崇道、桂州朱济时等先前据险，战事持续多年。李勉遣李观率兵，与王翃方面合力进讨。《通鉴》在三月记这一轮战事平息。",
     "容州、番禺、桂州有不同战事，不能从编年史的平定措辞推断岭南此后长期安定。数年内仍有新的军镇冲突。",
     {limian:"派李观率兵协同", wang:"与岭南所派军队配合"}, "t local li wang", []),
    ("guangzhou_trade", 772, "大历年间（769—773）", "经济", "李勉任广州刺史，史书记来舶增多",
     "《旧唐书》说李勉治广州，减少对到港海舶的逐船检阅，并记其任内后期来舶比先前增加。",
     "这一叙述把港口管理与船舶来往联系起来。史传数字缺少逐年港簿，来往的货量、船员和航线仍需其他材料辨析。",
     {limian:"领广州和岭南军政，史传述其任内港务"}, "li t", []),
    ("hebei_drought", 771, "大历六年春（771）", "社会", "河北遇旱，编年史记米价上涨",
     "《通鉴》记河北旱，米价一斗到了千钱。前一年也有京畿饥荒与米价记录，地点和年份各异。",
     "这类简短记录可以定位旱灾与市场压力。史书未列一地一价，不能判断数值适用于河北所有州县。",
     {da:"在位时河北遇旱，米价见于编年史"}, "t", []),
    ("li_baoyu", 771, "大历六年二月（771）", "军事", "李抱玉请分管山南与陇右防务",
     "兼领数路军务的李抱玉上奏，指出边防从河陇延伸到扶、文，吐蕃若从两路进兵，自己难以同时救援。他请另任官员领山南，自己专备陇右，朝廷准许。",
     "奏疏谈的是军令传达、地域跨度和兵力分配。兼任使职覆盖很长的边线，也可能造成援兵来不及抵达的困难。",
     {da:"准许调整山南及陇右的职责"}, "t", []),
    ("yang_yang", 771, "大历六年四月（771）", "政治", "杨子琳入朝，朝廷赐名杨猷",
     "杨子琳曾威胁成都，又率部进据夔州，后来任澧州刺史。771年四月到长安朝见，代宗接见并赐名猷。",
     "杨子琳、杨猷是同一个人。成都之变、峡州任职和入朝赐名可以依次理解，赐名发生在这些军镇争斗之后。",
     {da:"接见并赐名杨猷"}, "t", []),
    ("wuxi", 771, "大历六年六月（771）", "文化", "《大唐中兴颂》刻于祁阳浯溪",
     "元结撰文，颜真卿楷书。作品回顾安史之乱与收复两京，刻在今湖南祁阳浯溪石壁。今存摩崖，历代又有拓本流传。",
     "撰文、书写、刻石与拓印是不同工序。771年是浯溪摩崖的刻石年代，可从原刻现场、传世文字和宋拓互相参读。",
     {yuanjie:"撰写颂文", yz:"以楷书书写颂文"}, "inscription wuxi_museum wuxi_rub", [wuxi]),
    ("different_decree", 771, "大历六年七月（771）", "政治", "元载请免有关特敕任官的官署核验",
     "元载上奏说，若属皇帝另下敕令任命的文武六品以下官员，请吏部、兵部不要再作核验。代宗同意。",
     "这涉及特敕授官的复核程序。吏、兵二部能否对派官提出异议，会影响中枢举荐与常规铨选之间的关系。",
     {yuan:"就特敕授官提出免核验建议", da:"批准元载建议"}, "t yuan", []),
    ("inspector", 771, "大历六年八月（771）", "政治", "代宗任命李栖筠为御史大夫",
     "《通鉴》记代宗由宫中发制书，任李栖筠为御史大夫，宰相事先不知。御史大夫主管御史机构，可就官员违失提出纠举。",
     "七月元载争取部分任命免官署核验，八月皇帝另任负责监察的官员。两事涉及不同环节，可用来理解代宗后期处理用人与纠察的方式。",
     {da:"由宫中发制任命", yuan:"编年史称宰相事先不知"}, "t li_jian", []),
    ("han_duzhi", 771, "大历六年（771）", "经济", "韩滉掌度支，整顿财赋出纳",
     "韩滉任户部侍郎、判度支。《旧唐书》记他查核账簿及各地缴运，对官吏失职追责很严。后来仓库蓄积增加。",
     "史料同时记有丰收及一段较有利的供给条件。仓储变化与规则、产量和军费都有关系。列传也记严格查核引起怨言。",
     {han:"以户部侍郎判度支", da:"在位时任用韩滉经办度支"}, "t han", []),
    ("huihe_winter", 772, "大历七年正月（772）", "社会", "回纥使团部分人员擅出馆舍，长安闭宫门",
     "《通鉴》记有回纥使团成员擅离鸿胪寺并掠夺人口，与出面制止的官员冲突，骑兵进至金光、朱雀门。宫门闭，代宗遣使晓谕，事态平息。",
     "鸿胪寺经办使团接待，城门与官署则涉及京城秩序。同年七月，史书还记另一次使团成员夺马的事件。",
     {da:"派中使晓谕来使"}, "t", []),
    ("zhuxicai_end", 772, "大历七年秋（772）", "军事", "朱希彩被杀，卢龙军推朱泚代领",
     "孔目官乘军中不满杀朱希彩。《通鉴》称其为李怀瑗，《旧唐书》作李瑗。朱泚在城北驻军，弟弟朱滔掌牙兵并使人推举朱泚，朱泚先权知留后。",
     "768年朱希彩取得军权，四年后军府又一次从内部更换主帅。孔目官杀人、朱滔促成拥立、朱泚取得留后职任是连续的三步。",
     {zhu:"在卢龙军变中被杀"}, "t lulong", []),
    ("zhuci_confirm", 772, "大历七年十月（772）", "政治", "唐廷正式授朱泚卢龙节度使",
     "朱希彩死后，朱泚先由当地推为留后，派使报朝。十月朝廷授朱泚幽州、卢龙节度使。",
     "部众拥立和朝廷正式委任分属两步。后来朱泚入朝、朱滔留在卢龙，又有新的职任转移。",
     {da:"正式委任朱泚"}, "t lulong", []),
    ("yongping", 772, "大历七年十二月（772—773）", "政治", "朝廷在滑州置永平军",
     "大历七年十二月，唐廷在滑州设永平军。次年节度使令狐彰去世前封记仓库，并向朝廷推荐刘晏或李勉接任，朝廷随后任李勉。",
     "永平军的设置和新帅接任有先后。此后令狐彰子拒受拥立，与同一时期卢龙军中推动换帅形成对照。",
     {da:"在位时设置永平军", limian:"次年受命领永平军"}, "t li", []),
]

for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", eid(key), title=title, year=date, sortYear=year, kind="历史事件", category=category,
        body=body, impact=impact, people=list(roles), peopleRoles=roles, sources=evidence(keys), objects=objects)

for oid, title, subtitle, image, symbol, people, body, note, keys in [
    (wuxi, "《大唐中兴颂》摩崖石刻", "从祁阳浯溪原刻读元结与颜真卿",
     "heritage_t_wuxi_zhongxing", "building.columns", [yuanjie, yz],
     "771年刻在哪里\n\n作品刻在湖南祁阳浯溪的临江石壁。照片中能看见主刻面及邻近的题刻。石壁历经风雨，部分字迹已浅，辨读完整文字还可参看《全唐文》所收篇章。\n\n谁写文，谁书字\n\n元结用颂体回顾危局和两京恢复。颜真卿以楷书把文章转为可以刻石的字样。两京于757年一度收复，洛阳随后再失再得，安史之乱延至763年结束。颂文重在纪功，仍可和代宗初年各地征调、粮价记载并读。\n\n原刻以后怎样流传\n\n拓片能将崖面字迹转到纸上。故宫博物院所藏宋拓提供较早的传写面貌，中国国家博物馆也曾展出永州摩崖拓片。不同时间、不同底本的拓本，可结合藏品目录辨认。",
     "照片为松照庵2025年拍摄，已缩放，原图与缩放版均按 CC BY-SA 4.0 授权。故宫出处另附宋拓图像。",
     "wuxi_museum wuxi_rub inscription wuxi_photo cc"),
    (oxen, "韩滉《五牛图》卷", "观察五牛姿态与唐代纸本设色",
     "heritage_t_five_oxen", "paintbrush", [han],
     "怎样看画心\n\n从画面一边看到另一边，五头牛有站立、转头，也有低头靠近草木的姿态，中间一头正面而立。弯角、筋肉和足部由简洁的线条勾出。App 展示的是画心，后续题跋和装裱可看馆藏页面。\n\n颜色和纸\n\n故宫所藏画心纵20.8厘米、横139.8厘米，著录为麻纸设色。传世唐画使用纸本的实例较少，故宫研究曾结合纸料、画风和历代著录判断其年代。\n\n从画面到作者\n\n画心无作者署款。馆藏著录为唐韩滉作，画卷还留有赵孟頫等后世题记和鉴藏印。了解韩滉的度支经历后再读此画，可以从另一类材料看到他的身份与作品，画面所见也保留为艺术描写。",
     "故宫博物院藏，新00087179。图像为公有领域作品的二维翻拍。",
     "ox_museum ox_study ox_photo han"),
    (poems, "元结《舂陵行》《贼退示官吏》", "两篇诗序怎样记录道州征调",
     None, "book.closed", [yuanjie, du],
     "为什么从序读起\n\n元结在序里交代了道州旧户、战后留下的人家，以及短时间内收到的大量催征文书。写诗的刺史也负责执行相关命令，序中把他如何在按期催征与维持地方生计之间取舍说了出来。\n\n第二首的对照\n\n《贼退示官吏》一面写前次焚掠之重，一面反问在战后仍然追加征调的官员。两首作品都带有向朝廷陈情和影响官吏的用意。杜甫后来有诗回应元结道州二作。\n\n还能核对什么\n\n《新唐书》元结传记不同阶段的减免请求和安置居民。诗中数字是作者的叙述，可另以列传了解官员处理经过，具体征额和每户损失则未见连续账目。",
     "两首诗及序见《全唐诗》卷二百四十一。", "poems local du_response"),
    (tax_text, "京兆府夏秋地税诏", "从田等与季节看代宗朝怎样收地税",
     None, "doc.text", [da],
     "先认单位\n\n诏文分别列出上、下两等田每亩交纳的谷物，并对开耕荒田另定较低标准。标准中的升是计粮体积的单位。京兆府是长安及近畿的行政区。\n\n两季怎样分开\n\n正史所记大历五年京兆税额，夏季上田六升、下田四升，秋季上田五升、下田三升，复垦荒田两季每亩均为二升。这是查到的规定，可用来比较季节和田等。百姓最终缴纳多少，还要看州县登记和减免执行。\n\n与其他税对读\n\n大历初另有什一税及青苗钱。两税法在德宗建中元年施行，适用范围和计税规则另有一套。名称里都见到夏秋时，先核对年份、地区与纳税标的。",
     "数值据《旧唐书·食货志》，减税条文可对照《文苑英华》。", "tax rates"),
]:
    put("objects", oid, title=title, subtitle=subtitle, image=image, symbol=symbol, people=people,
        dynasties=["tang"], body=body, note=note, sources=evidence(keys))

titles = {yuanjie:"元结在道州与浯溪", wang:"王翃与容州治所", limian:"李勉在岭南与永平", han:"韩滉的仓簿与画卷"}
chapters = {
    yuanjie: [
        ("从读书应举到投入战时军务", "元结字次山，早年向元德秀求学，天宝年间中进士。安史之乱中，苏源明向肃宗推荐他。元结给朝廷写《时议》，讨论法令、徭役以及地方受困的情形。此后他又承担募兵、防守，在荆南等幕府任事，接触军队粮饷与将士家属的安置。军事与文书都是他后来治理地方时积累的经验。", "local", "daozhou", []),
        ("道州刺史接到催征文书之后", "元结到道州时，当地先前遭到攻掠，居民和储粮都受损。他在《舂陵行》序中说自己短时间收到各使催征文书，交纳迟缓可能获罪。《新唐书》保存他请免所欠租税和采购杂物的叙述，又记他为回归者营屋、给田。诗中数字有陈情语境，减免请求与田舍措施可另据本传核对。", "local poems", "daozhou", [da]),
        ("杜甫为什么读这两首诗", "元结另写《贼退示官吏》，用受过兵灾的州县质问官吏还要怎样征求。杜甫在《同元使君舂陵行》序中列出读过的两篇，并由此写到羁旅中的疾病和自己对地方治理的期待。两人把征调、逃亡和安置写进诗里，读者既能看到诗人对地方官的期待，也能看到地方官遇到的具体差遣。", "poems du_response", "daozhou @v257_kuizhou", [du]),
        ("容管经略使为何借地方治事", "元结由道州调任容管经略使，本传记他亲往告谕各地首领，安抚多州。《通鉴》又把他列在曾寄治藤梧的前任之中。两条记载可以同时成立，县州间有地方协商与安定措施，容管的正式治所却还受战事影响。后来王翃募兵并联络义州、藤州，才攻下容州。", "local t", "southern_policy", [wang]),
        ("写成颂文怎样成为浯溪石刻", "元结写《大唐中兴颂》回顾安史之乱与两京收复。颜真卿以楷书书写，祁阳浯溪于771年六月完成摩崖刻石。若与元结在道州的诗并看，颂文重在纪念王朝重新取得都城，诗序记录州县征调仍然繁重。今天仍可以对照浯溪实景、古籍正文、故宫所藏宋拓，分别看地点、文字和拓印。", "inscription wuxi_rub wuxi_museum poems", "wuxi daozhou", [yz]),
    ],
    wang: [
        ("从军卫和州郡走到岭南", "王翃字宏肱，早年任宿卫类职务，也在辰州、郎州任官。传记记他参与处置襄州康楚元事件。到岭南任容管经略使时，军府与州县行政已有各自经验。容管仍有经略使的任命，治所却因梁崇牵等占据而难以返回，王翃所领的机构在藤州一带暂时办公。", "local wang t", "southern_policy", [yuanjie]),
        ("募兵与取得广州方面支持", "王翃先用私人财物招聚部众，据本传也向有功者许以职任。随后到广州请岭南节度使李勉出兵，李勉认为直接发大军困难。王翃改请先向诸州移文以声援。这个转折说明广州方面提供了协调与名义支持，王翃仍须在容管附近招募人员、动员邻州实际参加。", "local t", "southern_policy", [limian]),
        ("义州和藤州怎样加入", "王翃与义州、藤州官员约定一同出兵，随后夺回容州，擒梁崇牵。史书另记他分兵转向其他州地。地方文书、州官之间的协作与战时招募都参与其中。正史从经略使一方叙述胜败和所获人数，容州百姓怎样回到原处、重新耕作或迁居，则没有同样连续的记载。", "local wang t", "southern_policy lingnan", [limian, yuanjie]),
        ("回到军府仍有别处需要应对", "容州恢复后，岭南的番禺、桂州等地还有不同的冲突，本传和编年史都记李勉部与王翃配合。几年后广州又有哥舒晃起事。王翃在容州需要兼顾派兵支援与本地留防。将这些记载分开，既能看见某次收复具体改变了什么，也能避免把一次胜利当作区域长期稳定的证据。", "local t li", "southern_policy lingnan", [limian]),
        ("后来在河中、京兆经办什么", "离开岭南后，王翃曾在河中留理军府，后来任京兆尹。唐德宗时，奉命赴外地的泾原军在长安附近因供食发生怨怒，继而兵变，《新唐书》把当时京兆供应一事与他的任职并叙。他后来也在福建与东都任职。不同岗位都触及供给、军府纪律和州县协作，具体表现还须按每一处的事例衡量。", "wang local", "southern_policy @v60t_m05", ["t_dezong"]),
    ],
    limian: [
        ("肃宗行在的监察官", "李勉字玄卿，是唐宗室支系出身，安史之乱中到灵武随肃宗，担任监察御史。《旧唐书》记他曾纠举武将管崇嗣在朝堂失礼，也曾为一批被迫留任叛军辖地的俘囚请求宽免。这些记载分别涉及行在礼制和甄别附逆，呈现了当时地方官、俘囚和军功将领怎样被朝廷重新处置。", "li", "@v248_enthrone", ["t_suzong"]),
        ("京兆尹与国子监的接待开支", "李勉在代宗朝任京兆尹，鱼朝恩此时又主管国子监。传记说前任曾以府中供饷接待鱼朝恩，李勉则主张在国子监由主管接待，在京兆官署才由本府供设。这里既有礼节争议，也有接待人手和物资由哪一机构承担的问题。可与常衮针对国子监用人的奏议对读。", "li t", "@v257_academy", ["t_yuchaoen", "t_changgun", da]),
        ("在广州怎样支持容管", "李勉领岭南节度时，容州失守已久，王翃到广州请他直接出兵。李勉认为条件不足，最后同意向诸州移文声援。其后面对番禺和桂州冲突，又遣李观与王翃合兵。两次支持的形式不同，第一次有州际调度和文书，后来有部将带兵参与。", "t li local", "southern_policy lingnan", [wang]),
        ("史传如何记录到港海舶", "《旧唐书》把李勉任内接待来舶时减少检阅与后期到港船只增多并写，又说他离任时查家人所存南货。前一条涉及港务，后一条用来写个人操守。两条材料都出自人物列传，船数可以作为港口活跃的线索，不能据以推算整段大历年间的货量或朝廷税收。", "li", "guangzhou_trade", []),
        ("岭南之后为何转到滑州", "令狐彰临终向朝廷推荐刘晏或李勉接任，朝廷后来用李勉领永平军。令狐彰之子又拒绝被军士推为继任者，和幽州先由军中推帅的情形有所不同。到德宗朝，李勉还参与处置汴宋军政并入相。广州、滑州和中枢的职责各不相同，任命顺序能帮助串联其一生。", "li t", "yongping zhuci_confirm", [da, "t_liuyan"]),
    ],
    han: [
        ("从熟悉簿书到经办军兴财赋", "韩滉字太冲，是韩休之子。早年曾任地方、幕府和御史等职，后来在吏部负责考察文书。《旧唐书》着重写他查核簿书的能力，也记他对鱼朝恩为北军士卒求免刑提出异议。771年以户部侍郎判度支，熟悉账籍的经历由地方用人延至中央财赋。", "han t", "han_duzhi @v258_northern_prison", [da, "t_yuchaoen"]),
        ("仓库出纳为什么需要定规则", "长期用兵使各处摊派、钱粮出纳多有临时做法。韩滉掌度支后，细查账簿，按规则追究缴运差错。传记说仓库蓄积逐渐增加，也记这一时段多有丰收及较好的边防环境。同一篇传记还保留严查导致的怨言。核算规则、物产和军费一起变化，理解蓄积增长要把这些因素放回当时。", "han t", "han_duzhi @v258_fiscal_reorg hebei_drought", ["t_yuanzai"]),
        ("两浙防务与往关中运送物资", "德宗朝，韩滉领两浙并加强江南防守，传记记曾造船、修城垒，也记役使较重、地方处置严苛。关中兵乱、饥馑期间，江南及两浙输送钱粮、布帛。后来他和元琇就运钱费用、粮运分工发生争议。地方驻军的供给、京师筹粮与居民承受的劳役，分别可以从这些记录追踪。", "han", "han_duzhi @v60t_m05", ["t_dezong"]),
        ("画面与画外有何不同的证据", "《旧唐书》称韩滉善丹青。北京故宫的《五牛图》画心无作者署款，馆方著录为唐韩滉作。中间一头牛正面立着，旁边几头则各有转头、低首等不同姿态，色墨施在纸上。观看时可以先辨牛的身体转折和用笔，再看宋元以后的印记与题跋怎样随卷保存。", "han ox_museum ox_study", "han_duzhi", []),
        ("官职和画作怎样放在一起读", "书画可和仕历相互提示，但每类材料有自己的年代。故宫所刊研究讨论传世卷的纸质、画风与著录，史传与编年史则能核实大历六年出任度支。画里五头牛的形象是艺术选择，具体作画年月缺少署款。两类证据并读，可以了解同一位官员如何因不同经历留下不同的历史记录。", "han t ox_museum ox_study", "han_duzhi tax_rate", [da]),
    ],
    da: [
        ("度支、京兆税与监察", "代宗朝在京兆分夏、秋核定谷物地税，另有按户等计钱的规定。韩滉随后整顿度支账簿与仓库出纳。中枢同时有另一条线索，元载先请特敕任官免核验，代宗随后直接任命李栖筠主管纠察。用人、财赋与监管分别有不同官署和记录，按年份并读才能分辨这些调整。", "rates han t li_jian", "household_money tax_rate han_duzhi different_decree inspector", [han,yuan]),
    ],
    yz: [
        ("为元结写下浯溪摩崖", "大历六年，元结撰文、颜真卿以楷书书写的《大唐中兴颂》在祁阳浯溪刻成。与《祭侄文稿》书写亲族死难相比，摩崖面向后来经过浯溪的读者，以公开刻石记录战事和王朝恢复。今天能对照现场原刻、古籍所载文字及故宫宋拓，阅读三种不同的保存形式。", "wuxi_rub wuxi_museum inscription", "wuxi", [yuanjie, da]),
    ],
    du: [
        ("读元结怎样写道州百姓", "杜甫在《同元使君舂陵行》序中交代自己读到元结的两首道州诗，随后写诗相应。元结从刺史的角度写战后催征与百姓流散，杜甫则由诗中的事想到地方官如何承担责任。两篇诗序使读者能确认彼此作品的关系，再从任官传记了解道州请求减免的背景。", "poems du_response local", "daozhou @v257_kuizhou", [yuanjie]),
    ],
    zhu: [
        ("旧部再次决定新主帅", "大历七年，朱希彩被孔目官杀死。《通鉴》与《旧唐书》对这个官员姓名各有写法。随后朱滔推动当地军人拥立朱泚，朱泚先知留后，到十月才获得正式节度任命。与768年朱希彩先掌军后获官相较，两次都发生了军中先定人选、朝廷随后授职的过程。", "t lulong", "zhuxicai_end zhuci_confirm", [da]),
    ],
}

for pid, sections in chapters.items():
    person = tables["people"][pid]
    if pid not in tables["articles"]:
        put("articles", pid, title=titles[pid], dek=person["summary"], sections=[], sources=[])
    article = tables["articles"][pid]
    prefix = f"{pid}_v259_"
    article["sections"] = [section for section in article["sections"] if not section["id"].startswith(prefix)]
    for number, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{number}", title=title, text=body,
                                        kind="史实与解读", people=people,
                                        events=[eid(link) for link in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for section in article["sections"] for source in section["sources"]])
    extend(person, "sources", article["sources"])

relations = [
    (da, yuanjie, "为道州居民请求减免的地方官", "批准道州部分减免请求的皇帝", "元结以道州刺史身份就战后征敛奏请朝廷。", "t local"),
    (da, wang, "收复容州的容管经略使", "在位时容管恢复治所的皇帝", "王翃募集部众并联络义州、藤州攻取容州。", "t local wang"),
    (da, limian, "先主岭南、后领永平的唐宗室官员", "任他主掌岭南与永平军务的皇帝", "李勉在代宗朝由广州与岭南调至永平。", "t li"),
    (da, han, "负责度支与账簿核验的官员", "任他以户部侍郎判度支的皇帝", "771年委韩滉掌度支。", "t han"),
    (wang, limian, "应容管请求联络各州并派将合兵的节度使", "为收复容州前来请求支援的经略使", "李勉先应王翃请求发文，后遣将协助。", "t local li"),
    (yuanjie, yz, "为浯溪摩崖书写颂文的官员", "《大唐中兴颂》的撰文者", "元结撰文，颜真卿楷书，771年刻于祁阳浯溪。", "wuxi_rub wuxi_museum inscription"),
    (yuanjie, du, "读到两篇道州诗后曾以诗回应的诗人", "《舂陵行》和《贼退示官吏》的作者", "杜甫序中点名元结及两篇道州诗。", "poems du_response"),
]
period = "广德至大历年间"
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

ctx = tables["reignContexts"][da]
extend(ctx, "events", [eid(row[0]) for row in rows])
extend(ctx, "people", [yuanjie, wang, limian, han])
extend(ctx, "sources", evidence("t local li han tax rates wuxi_rub"))

data["version"] = 233
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
