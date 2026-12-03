#!/usr/bin/env python3
"""Develop the fall of Chang’an and the Chengdu court from chronicles, variant dates and archaeology."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (277, 278)
tables = {
    name: {row["person" if name in ("articles", "reignContexts") else "id"]: row for row in data[name]}
    for name in ("sources", "people", "events", "objects", "articles", "reignContexts")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        field = "person" if table in ("articles", "reignContexts") else "id"
        tables[table][identifier] = {field: identifier}
        data[table].append(tables[table][identifier])
    row = tables[table][identifier]
    row.update(fields)
    return row


def extend(row, field, values):
    row[field] = list(dict.fromkeys(row.get(field, []) + list(values)))


def key(name):
    return name[1:] if name.startswith("@") else "v304_" + name


def keys(names):
    return [key(name) for name in names.split()]

for name, title, url, note in [
    ("huai", "《资治通鉴》卷二百五十三·广明元年", "https://zh.wikisource.org/wiki/資治通鑑/卷253", "记度支借财、三川任官、高骈遣还援军、曹全晸退泗上与黄巢渡淮。"),
    ("capital", "《资治通鉴》卷二百五十四·广明末至中和二年", "https://zh.wikisource.org/wiki/資治通鑑/卷254", "记潼关、长安、兴元、成都、凤翔战事及重组行营。"),
    ("retake", "《资治通鉴》卷二百五十五·中和二年五月以后", "https://zh.wikisource.org/wiki/資治通鑑/卷255", "记西川征讨、朱温降唐、李克用受召入援等。"),
    ("old", "《旧唐书》卷十九下·僖宗本纪广明、中和条", "https://zh.wikisource.org/zh-hans/舊唐書/卷19下#广明元年", "可对读广明诏、长安失守和成都行在，以及诸军授官和出战月份的异记。"),
    ("dating", "Franciscus Verellen·The Fall of the Tang 年代记", "https://assets.cambridge.org/97810096/49919/frontmatter/9781009649919_frontmatter.pdf#page=19", "将广明岁末跨公历的长安陷落放在880/881之交，供对照唐历与现代年份。"),
    ("calendar", "中央研究院·两千年中西历转换", "https://sinocal.sinica.edu.tw/", "可核晚唐双重历法。西历按格里历回推，用于区别唐历岁末与公历年份。"),
    ("migration", "Nicolas Tackett·The Destruction of the Medieval Chinese Aristocracy", "https://doi.org/10.2307/j.ctt1dnnb64.1", "利用墓志等材料分析长安失守前后政治精英的流散与长期暴力，不能据此估计平民总损失。"),
    ("cliff", "车帮忠、舒灵扬、龙清红《广元千佛崖摩崖造像题记展示的中华传统文化》", "https://www.thepaper.cn/newsDetail_forward_33335018", "广元地方文史工作者公布513-1号龛、513号窟和512号窟题记位置与释文。"),
    ("cliff_register", "四川省文物管理局等《广元石窟内容总录·千佛崖卷》", "https://ygx.sxu.edu.cn/portals/detail?id=31247&index=data_yg_all", "目录提供联合整理机构和出版信息。各龛题记与造像须分别核对。"),
    ("fan", "英国图书馆国际敦煌项目·中和二年樊赏家历", "https://idp.bl.uk/collection/6A237A6AAD034D59A7D162148DDF53AD/", "编号Or.8210/P.10，莫高窟出土，现存26×8厘米，记成都家历署名及印版材质异议。"),
]:
    put("sources", key(name), title=title, url=url, note=note)

xi, huang, tian, gao = "t_xizong", "t_huangchao", "t_tianlingzi", "t_gaopian"
lu, zheng, duo = "t_luxie_tang", "t_zhengtian_tang", "t_wangduo_tang"
wen, ke, guo = "t_zhuwen", "t_likeyong", "t_liguochang"
fu, rang = "t_yangfuguang", "t_shangrang"
fan, chen, rong, cun, dang, ji = ("t_zhangchengfan", "t_chenjingxuan", "t_wangchongrong",
                                  "t_wangchucun", "t_zhengcongdang", "t_zhouji_zhongwu")
profiles = [
    (fan, "张承范", "广明末奉命率神策弩手往守潼关", "在出发前和到关后两度请援。潼关陷落后脱走，编年记遇到迟至的奉天援兵。"),
    (chen, "陈敬瑄", "广明年间任西川节度使，迎僖宗赴成都", "由神策军转掌西川，提供行在与援兵。西川军赏冲突和邛雅兵事发生于其治下。"),
    (rong, "王重荣", "河中节帅，往来唐齐两方后参与关中反攻", "从领河中留后至与王处存结兵，后来受朱温归降、协同王铎与杨复光召李克用。"),
    (cun, "王处存", "义武节度使，派兵赴兴元护驾并参加反攻", "闻长安陷而入援，参与唐军首次入城与撤出。又受命传谕李克用。"),
    (dang, "郑从谠", "广明年间出镇河东并整顿晋阳防务", "康传圭被杀后受命镇河东。与李克用交涉供给，又参与882年借道入援的安排。"),
    (ji, "周岌", "由许州军变领忠武，后参与讨黄巢的行营", "广明元年逐薛能而领留后。长安陷后曾受齐命，同杨复光结盟后归唐。"),
]
for pid, name, call, summary in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=None,
        dynasty="tang", era="晚唐", kind="人物", temple="", reign="", sources=keys("capital old"))

readings = [
    ("tax", "广明诏减税与向商人借财", "地方逃户、四成减免与京师财政", "book.closed", [xi, gao, lu], "old huai @v303_chron", [
        ("减四成惠及哪些地方", "广明元年改元诏提到广州、荆南、湖南和河中、太原的遭兵地区，前期诸色税赋按十分减四。诏书描述农桑失时和户口逃离。此为地域明确的减征命令，到账与否须有地方簿书才能逐户核实。"),
        ("朝廷为何同时向富户和胡商筹财", "编年又记京师度支提出借富户和胡商资财，旨在补用度之不足，敕拟借其半。高骈奏认为饥寒已使各地蜂起，不应扩及富户和胡商，命令遂止。这里的借筹与地方旧税减免对象不同。"),
        ("粮税命令如何连接几个战区", "广州的商民和荆南的逃户可接读此前破城、焚掠和北返。河东先前曾靠借商钱助军。各处财政选择受兵费、地方收入和移民影响，三份不同的诏、奏和军府记录不能合为一项持续施行的全国税制。"),
    ]),
    ("crossing", "沿淮的拦截为何没有守住", "信州撤援、泗上与许州军变", "book.closed", [huang, gao, lu, ji], "huai capital old", [
        ("援兵为何先回各镇", "880年黄巢在信州遭遇疫病，曾请高骈保奏纳降。编年载高骈表称可平，请遣还诸道援兵。部队北渡后，黄巢中断接洽，高骈令张璘进击，张璘败亡。请降、遣援与双方后来交战须分别排列。"),
        ("曹全晸为何退到泗上", "编年记曹全晸兵少，接战后退泗上等诸军，没有等到高骈援助。与其后许州事并读，沿淮防守既受增援迟到影响，也依赖河南诸军能否到指定地点会合。"),
        ("殷水的聚兵因何瓦解", "徐州兵过许州因供给不足喧噪，忠武将周岌返城，袭杀徐兵、逐薛能。齐克让担心受袭撤军，屯殷水的诸道兵离散。编年接记黄巢渡淮并取丁壮，所称少掠也不等于沿途无人被卷入。"),
    ]),
    ("pass", "潼关守军的粮饷和援兵到了吗", "张承范两次请援与守关日期异记", "book.closed", [fan, tian, xi, huang], "capital old dating", [
        ("在关外报急的人是谁", "齐克让由河南退保潼关，奏称军士缺食和保暖衣物、器械磨损。朝廷选两神策军弩手，命张承范领兵出京。编年还写有人以财物雇贫人代行。选出名额、实际操兵能力和关外原有守军是三件事。"),
        ("沿途哪些地方找得到粮", "张承范出京先请精兵接援。华州州府已空，仓中尚见米，部众带粮三日而行。抵关后两军皆告绝粮；张承范再上表，说从京出来到关上未见新兵和馈饷。所见粮情主要来自官书和他自己的告急文书。"),
        ("什么时候算潼关失守", "旧纪在辛巳记黄巢据潼关。编年同日先叙攻关、夜间焚楼，次日壬午才写守军溃散；奉天援军随后才被退军遇见。两书记述关楼受攻与守军解体的日序不同，宜按记录并列。"),
    ]),
    ("dates", "长安失守为什么会看到880和881", "唐历腊月、公历跨年与大齐建制", "book.closed", [xi, huang, tian, rang], "capital old dating", [
        ("同一件事怎样落在两个年坐标", "编年把潼关与长安失守列在广明元年十二月。广明元年正月在880年，到了这一年的腊月已经跨入公历881年1月。用年号对应年的旧式标注常见880年，按公历月份作现代定位则写881年1月。"),
        ("离宫、入城和称帝有先后", "广明元年十二月5日，僖宗离京，黄巢前锋柴存进入长安。编年又写黄巢后来入宫，壬辰在含元殿称帝，国号大齐、年号金统。攻入首都与建立政权相隔数日。"),
        ("长安的命令如何和行在对读", "大齐赦令涉及唐官留停和重署，尚让等另任官职。同时唐朝随驾人员继续经兴元向成都转移，随后颁授勤王军差遣。在官书里见到任命，仍要查被任者是否入署，地方是否实际听命。"),
    ]),
    ("court", "从金光门到成都府廨", "兴元粮食、行在官员与改元月份", "book.closed", [xi, tian, chen, zheng], "capital old dating", [
        ("出长安之后先到哪里", "编年记田令孜奉僖宗出金光门，取骆谷，至婿水后提前通知三川守臣，先到兴元。途中汉阴令李康用骡运糗粮，称出自张濬建议。黄巢入长安与僖宗到成都不是同一时点。"),
        ("为什么还要从兴元前往成都", "编年把随行人员增多、兴元储备不足与陈敬瑄派兵奉迎相联。新年后先发兴元，经鹿头关、绵州等地，丁丑抵成都住府廨。旧纪春首写车驾在兴元，到七月条又写抵西蜀，安置次序的纪载有异。"),
        ("行在何时开始称中和", "编年以中和元年作整年篇题，七月丁巳才记改元、大赦。旧纪明确写改广明二年为中和元年。六月的广元题记仍用广明二年，因而年首回称中和和当时题刻所书年号可以并读。"),
    ]),
    ("civilians", "长安坊市在反攻中经历了什么", "迎军、争功劫掠、复陷与断粮", "book.closed", [huang, rang, cun, zheng], "capital old migration", [
        ("官军入城时百姓做了什么", "编年在881年四月叙程宗楚、唐弘夫等从各处进城，王处存也率锐卒夜入。有人出迎、递箭或攻击退军，另有少年冒用军号劫掠。旧纪则把王处存入城和失败列于882年二月条。"),
        ("收复为何没持续下去", "编年记入城部队未等各道会齐，有士卒入宅掠夺。黄巢得知守备失序，重新入城，程宗楚、唐弘夫战死。事后城中居民遭报复性屠杀。材料所载死亡比率与人数不可视为完整的户籍统计。"),
        ("围困如何切断城乡的粮食", "到882年，编年记许多避乱者入山筑栅，耕种停顿，长安米价暴涨，并记掳卖避乱居民的极端情形；旧纪也描述城中断粮。两书叙事揭示生活失序，但不同货价和数字不能当作普遍价格。"),
    ]),
    ("rewards", "行在和本地士卒为何争军赏", "成都守卫待遇与邛雅村民遭遇", "book.closed", [chen, tian, xi], "capital retake old", [
        ("都是宿卫，为何领到的赏不同", "编年记成都初迎驾时蜀军得赏，后来贡物多分给从驾诸军。西川黄头军使郭琪在宴会上提出土客军赏年久不均。不同部队职名与待遇可从奏议和事件先后分辨。"),
        ("有关郭琪的故事哪些能落实", "编年接写郭琪起兵、城中坊市被焚、田令孜奉帝保东城、郭琪突围离开。书中另有投毒、解毒以及假报死讯的叙述，缺少同时材料逐项相证。争赏、骚动和军府处置仍值得单独考察。"),
        ("邛雅的兵事后来如何波及村落", "882年阡能等在邛雅间聚众，西川府遣兵。编年记乾溪败后有军人把村民报作俘获，甚至包括农作或绩麻的老弱妇女。与成都军赏冲突连读，可以看到驻军和征讨压力怎样进入家庭。"),
    ]),
    ("commands", "谁在统兵，谁催运租赋", "凤翔会兵、王铎再出与行营粮道", "book.closed", [zheng, duo, gao, rong, fu], "capital retake old @v302_wang_paper", [
        ("凤翔如何先组织邻镇会军", "郑畋得准便宜处置后修城、收编散军并约邻镇。881年春获行营统兵差遣，龙尾陂打退向凤翔进攻的军队。唐军之后曾入长安旋退，关中仍有多个独立营地。"),
        ("都统和催遣纲运是两种任务", "882年正月编年记王铎领诸道行营、崔安潜为副，周岌、王重荣为左右司马；时溥负责催遣纲运租赋防遏，王重盈东面供军，高骈罢都统仍掌盐铁转运。战场指挥和组织粮赋运输需要分别核人。"),
        ("为什么又要商议召李克用", "朱温降唐后，关中各营并未立即取胜。杨复光向王重荣建议以朝旨告郑从谠再召李克用，王铎发墨敕。编年把李克用率兵赴河中列在882年十一月；次年入沙苑、领东北行营是接续阶段。"),
    ]),
    ("switch", "朱温从同州投向河中之后", "同州据守、归降承制与赐名", "book.closed", [wen, huang, rong, duo], "capital retake old", [
        ("同州何时从任命变为实际据有", "882年初黄巢以朱温为同州刺史，令其自取。次月米诚奔河中，朱温遂据同州，随后与王重荣交战。由对手授官、占领州治到控制沿河粮路，所见记录不是同一步。"),
        ("降河中的月份为什么不一致", "编年把朱温降王重荣放在九月丙戌，旧纪置八月庚子段。史书都记原监军严实被杀、胡真与谢瞳参与转归。王铎随后承制授职，并由谢瞳往行在奉表。新旧差遣和月次应注明来源。"),
        ("全忠是何时出现的称呼", "编年在十月另记授朱温右金吾大将军、河中行营招讨副使并赐名全忠。此前仍常写朱温。归唐、王铎以便宜之权授职和朝廷赐名，是记录同一人物的三件事。"),
    ]),
    ("cliff", "广元千佛崖的广明、中和题记", "金牛古道、慰军使团与赴行在", "building.columns", [xi, zheng, chen], "cliff cliff_register capital old calendar", [
        ("为什么在造像旁有军务题记", "千佛崖临嘉陵江与金牛古道，岩壁的文字包括造像、供养和行旅留下的题记。地方文史调查把513-1号龛下所留文字认作田匡祚等慰谕将士归途之记，可知使团经此，并不能由此断定造像开凿于同年。"),
        ("同一天的两则文字分别说什么", "513-1号龛下题记署广明二年六月一日，列田匡祚、赵师容、张齐嵩，记凤翔等道及神策军诸镇慰谕后回赴行在。513号窟内另有吕延宥等题记，也署这一天，所记为从常侍慰谕京西军归来。"),
        ("同一年为何还有中和元年的题刻", "512号窟另见郑畯等于中和元年十二月赴行在经此题名。六月两则记广明二年，七月唐廷改元，所以同在881年却使用不同年号。十二月廿四折合公历已是882年1月。六月所说慰谕收复长安将士是使者的任务记述，也不能据此认定唐廷已经长期控制长安。"),
    ]),
    ("fan", "中和二年成都樊赏家历", "从成都署名到敦煌藏经洞", "book.closed", [xi, chen], "fan @v303_calendar_print @v303_calendar_catalog @v303_calendar_idp", [
        ("一片残纸如何留下作历地点", "莫高窟藏经洞所出的纸本残片如今藏英国图书馆，编号Or.8210/P.10，馆藏登记高26厘米、宽8厘米。题记可辨剑南西川成都府樊赏家及中和二年（882），比乾符四年历日留下更具体的出书者线索。"),
        ("印版确定是木头吗", "馆方将其纳入早期印刷品，并注明学界还提出泥版的解释。残片能看到版面与墨迹，但印版本体没有随纸留存。判断具体用材时需要保留馆方的疑问。"),
        ("一份家历能说明怎样的流通", "成都署名和敦煌发现地显示历日曾跨地区流通，途中经过几站、何时抵达仍不详。唐廷在成都行在改元后不久，地方印历已经使用新年号。宫廷诏令、民间日用和敦煌保存可沿不同材料查读。"),
    ]),
]
for name, title, subtitle, symbol, people, refs, sections in readings:
    put("objects", key("obj_" + name), title=title, subtitle=subtitle, symbol=symbol,
        body="\n\n".join(part for section in sections for part in section), note="",
        people=people, sources=keys(refs),
        dynasties=["tang"], hasReadingSections=True)

# A dated era month stays visible even when its civil year differs.
event_rows = [
    ("tax_order", 880, "广明元年正月", "经济", "广明改元诏减遭兵地区旧赋四成",
     "旧纪载广州、荆南、湖南及河中、太原部分遭兵处失业逃户严重，准将广明以前诸色税赋十分减四。", "诏令划定对象和减额。实际核销、施及各户的程度须另以地方材料确证。", "old huai", {xi: "颁改元及减征诏"}, "tax"),
    ("taiyuan_march", 880, "广明元年二月", "军事", "沙陀逼晋阳，唐廷发东都兵援河东",
     "编年记沙陀入雁门，犯忻、代，二月兵至晋阳附近并陷太谷。唐廷命诸葛爽领东都防御兵救河东。", "这是长安失守以前的一次跨镇调兵，兵力仍被牵在北方。", "huai old", {ke: "当时起兵的沙陀军首领"}, "@v303_obj_daibei"),
    ("kang_dead", 880, "广明元年二月", "社会", "河东追兵至百井哗变，康传圭遇害",
     "康传圭令张彦球追沙陀，军至百井哗变，回晋阳杀康传圭。监军周从寓出面安抚，朝廷遣使慰谕。", "此次军变在追兵返城时发生。此前的河东索赏与后来的整军应分别读。", "huai old", {dang: "事后接掌河东"}, "@v303_obj_daibei commands"),
    ("merchant_loan", 880, "广明元年二月段（编年）", "经济", "度支拟借富户与胡商财物，高骈奏止",
     "度支为补不足请借富户及胡商资财，敕借其半。高骈以各地饥寒、征借可能扩大不稳为由陈奏，编年说遂止。", "京师财政曾考虑向商人筹资；命令停止，不能转写为实际没入财富。", "huai old", {gao: "上奏反对征借", xi: "朝廷下敕时在位者"}, "tax"),
    ("chen_west", 880, "广明元年三月", "政治", "神策将陈敬瑄受命领西川节度",
     "编年记陈敬瑄替代崔安潜，六月才到成都。传述还把田令孜的举荐与未来西行准备相联。", "授西川节镇和实际进府有时差。球赛选帅是编年叙事，具体官职可另查任命。", "huai old @v302_tian_old", {chen: "新任西川节帅", tian: "举荐者及兄弟"}, "court"),
    ("zheng_hedong", 880, "广明元年三月", "政治", "郑从谠受命镇守河东，自辟幕僚",
     "康传圭死后，朝廷令郑从谠出镇，得选副使与判官。编年载张彦球被收用，首乱者受处分。", "河东节镇与中央的联络、府中处置和地方兵权由此重组。", "huai old", {dang: "出镇宰相"}, "commands @v303_obj_daibei"),
    ("gao_command", 880, "广明元年三月段（编年）", "政治", "唐廷以高骈领诸道行营兵马都统",
     "编年记张璘数次击黄巢，卢携奏请高骈领诸道。高骈发檄征军并募兵。", "这次京师托付东南军务，和882年罢其都统仍领盐铁的情况可对读。", "huai capital old", {gao: "领淮南兼都统", lu: "向朝廷荐其统率"}, "crossing commands"),
    ("withdraw", 880, "广明元年五月段（编年）", "军事", "朝廷允高骈奏遣还到淮南的援兵",
     "黄巢在信州遇疫，一度通书请降。高骈奏事将平，请昭义、感化、义武等援兵归去，朝廷允许。", "编年随后记黄巢知援军北渡而绝约。朝廷罢援与最终胜负相反。", "huai old", {gao: "请求遣还诸道援军", huang: "先请降后转战"}, "crossing"),
    ("zhanglin", 880, "广明元年五月段（编年）", "军事", "张璘进击黄巢败亡",
     "援军已北渡后，黄巢停止经高骈议降。高骈令张璘进攻，官军败，张璘死。", "此前镇海、淮南战报中的连胜局面发生逆转。", "huai old", {gao: "令张璘进兵", huang: "交涉破裂后作战"}, "crossing"),
    ("li_exile", 880, "广明元年七月段（编年）", "军事", "李国昌、李克用兵败北入达靼",
     "编年记李可举一方在药儿岭等地击破李克用，李琢等进攻蔚州。李国昌父子及部分宗族离开代北。", "先有878年以来的军镇争夺，后有881及882两次召兵。被召前的北走时间应保留。", "huai old @v303_chron", {ke: "兵败北走", guo: "与其子离开代北"}, "commands @v303_obj_daibei"),
    ("si_retreat", 880, "广明元年九月", "军事", "曹全晸兵退泗上，未获高骈接援",
     "编年记曹以较少兵力交战，后退屯泗上待援。高骈未赴援，黄巢随后击败曹军。", "泗上接战、许州兵变和黄巢渡淮各有先后。", "huai old", {huang: "进击泗上官军", gao: "未接援的淮南帅"}, "crossing"),
    ("xuzhou_stipends", 880, "广明元年九月段（编年）", "社会", "赴殷水的徐州兵在许州因供给喧噪",
     "过许昌的徐州部队宿球场，称供备疏缺，守帅薛能出面慰劳。当地居民恐惧，出发未远的忠武将周岌回军。", "过境征军将粮食和住宿需求带给途中州镇，压力随后扩大为军府冲突。", "huai capital old", {ji: "取消前往殷水、返许州"}, "crossing"),
    ("xuzhou_mutiny", 880, "广明元年九月段（编年）", "政治", "周岌回许州袭杀徐兵，自称忠武留后",
     "编年记周岌返城，袭杀徐卒，逐薛能。乱兵追杀薛能及家人，周岌自称留后。", "军府推领发生在许州，朝廷承认忠武节度另见其后。", "huai capital old", {ji: "回军夺府并领留后"}, "crossing"),
    ("huai_cross", 880, "广明元年九月段（编年）", "军事", "殷水诸军离散，黄巢率军渡淮",
     "齐克让恐受周岌袭击退回兖州，诸道屯殷水者散。编年续写黄巢遂悉众渡淮，沿途征取丁壮。", "不能把渡淮只归为一处擒敌失利。部分居民又在北进时遭征取。", "huai capital old", {huang: "率众由淮南渡北", ji: "其夺府影响诸道会师"}, "crossing"),
    ("hezhong_interim", 880, "广明元年十一月（编年）", "政治", "王重荣逐李都后获河中留后差遣",
     "编年先载河中军乱与坊市受掠，后载以王重荣权知河中留后。旧纪又在次年正月回叙逐帅。", "军府自立、朝廷权知和第二年正式授节须分开。", "capital old", {rong: "权知河中留后"}, "commands switch"),
    ("qi_reports", 880, "广明元年十一月", "经济", "齐克让报潼关外军缺粮缺衣",
     "齐克让退保潼关外，奏称州县残破、守卒冻馁、器械损坏，请速发粮援。", "守关困难早在长安失守前已由将领上报。", "capital old", {fan: "其后领神策弩手驰援"}, "pass"),
    ("luoyang", 880, "广明元年十一月丁卯（编年）", "军事", "黄巢入东都洛阳，留守刘允章迎谒",
     "编年写东都留守刘允章率官员迎见；数日后陕州另有东都已陷的奏报。", "东都失守、奏报抵达及军队继续西进，有各自的时间。", "capital old dating", {huang: "先进入东都"}, "dates"),
    ("archers", 880, "广明元年十一月乙亥（编年）", "军事", "张承范率神策弩手由京师发赴潼关",
     "僖宗临送张承范等，张承范请速发精兵和馈饷；编年叙赴军队列中有以财雇人代役者。", "选兵数是出京时的记录，临战人员与实际运粮需另查。", "capital old", {fan: "奉命守关并请援", tian: "推荐守关人选"}, "pass"),
    ("guancheng", 881, "广明元年十二月2—3日", "军事", "潼关关楼遭焚，守军溃散",
     "编年记辛巳战及关楼夜焚、壬午守军溃散；旧纪辛巳直书黄巢据潼关。张承范撤退时才遇奉天援兵。", "以广明元年腊月纪日，按公历月份已是881年1月。两书对失守节点着墨有异。", "capital old dating", {fan: "守关撤出", huang: "攻关一方"}, "pass dates"),
    ("exit_capital", 881, "广明元年十二月5日", "政治", "僖宗从金光门离开长安",
     "编年载田令孜率神策军奉僖宗及少数宗室、妃嫔西行，许多百官事先不知。旧纪同日也记离京，但具体随行表述略异。", "离京后一度未定驻跸成都，先经骆谷赴兴元。", "capital old dating", {xi: "离京的皇帝", tian: "奉驾西行"}, "dates court"),
    ("vanguard", 881, "广明元年十二月5日", "军事", "黄巢前锋柴存进入长安",
     "编年记金吾将张直方等出迎。尚让宣谕安居，数日后史书又记街市焚掠和杀人。", "进城当日的宣告与后续坊市经历采用阶段化叙述。", "capital old dating", {huang: "所部进入长安", rang: "入城时向居民宣谕"}, "dates civilians"),
    ("qi_reign", 881, "广明元年十二月13日", "文化", "黄巢在含元殿即位，国号大齐、改元金统",
     "编年载黄巢登殿称帝、丹凤门下赦书，并重署官员，尚让为太尉兼中书令。", "史书记甲申入城、壬辰建制，两事分别在唐历十二月初五、十三，公历同属881年1月。", "capital old dating", {huang: "建大齐并改元", rang: "获授太尉兼中书令"}, "dates"),
    ("xingyuan", 881, "广明元年十二月18日", "政治", "僖宗至兴元，诏诸道发兵收复京师",
     "编年叙车驾经骆谷、婿水至兴元，是时已有向三川预报准备的命令。", "这是向蜀转移的第一段。兴元行在随后另作赴成都的决定。", "capital old dating", {xi: "到兴元后颁诏", chen: "预先收到准备命令"}, "court"),
    ("xingyuan_food", 881, "广明元年十二月段（编年）", "经济", "汉阴令李康以骡运糗粮供行在",
     "编年言路中无供顿，汉阴令以骡输送干粮，又称由张濬建议。张濬事后受召入朝。", "此处可见行驾移动的现实补给需求，以及地方运输如何救济随行人员。", "capital old", {xi: "途中受供粮", tian: "奉驾同行"}, "court"),
    ("office_lists", 881, "广明元年十二月20日（编年）", "社会", "大齐令官员投名，长安官员遭搜捕",
     "编年记投名者可复官，又记未能随驾、藏匿坊间的唐臣遭杀，张直方一度收留逃人，后也遇害。", "官员登记、藏匿和城中遇害留下不同记述，族群整体损失仍须另考墓志及幸存者。", "capital old migration", {huang: "发恢复官名之令", xi: "离京的唐朝皇帝"}, "dates civilians"),
    ("chengdu", 881, "广明二年正月丁丑（编年）", "政治", "僖宗抵成都，以西川府廨为行在",
     "编年记正月离兴元，经鹿头关、绵州至成都。旧纪在七月段连记至西蜀及改元。", "新居行政中心和使用新年号的时间分开。", "capital old cliff", {xi: "至成都的皇帝", chen: "奉迎并提供府廨", tian: "支持再赴成都"}, "court cliff"),
    ("hezhong_resist", 881, "广明岁末至二年初（编年）", "经济", "河中拒齐方征发，与易定兵约合",
     "王重荣初向黄巢降，齐方催调人财累至，编年载其转而拒绝，接战后获粮械船，遂与王处存结盟。", "此转变牵涉属地的征兵与输财压力。缴获数字视为战事记录。", "capital old", {rong: "由通齐转拒其征调", cun: "与河中军结盟", wen: "从同州方向出战者"}, "commands switch"),
    ("fengxiang", 881, "广明二年春（编年）", "政治", "郑畋整凤翔城防，组织邻镇勤王",
     "编年载郑畋以便宜权修城壕、训士卒、招散军，三月领都统并得以墨敕授功。", "凤翔在奏报难通时以就地结盟、临时授官动员仍可用的军力。", "capital old", {zheng: "修城与约诸镇的凤翔节度"}, "commands court"),
    ("dengzhou", 881, "广明二年三月（编年）", "军事", "朱温率齐军攻取邓州",
     "编年载朱温以东南面行营都虞候引兵陷邓州，执刺史赵戎，并以此控扼荆襄。", "一年后朱温改由同州投河中，身份和战区从此段起均有变化。", "capital old", {wen: "齐军领兵者"}, "switch"),
    ("longwei", 881, "广明二年三月（编年）", "军事", "郑畋部于龙尾陂击退进攻凤翔的齐军",
     "编年记尚让、王播领兵来攻，郑畋与唐弘夫等守御。旧纪参战姓名叙作林言和尚让。", "几部史书均记凤翔保守成功，军报斩获和参战将名须分出处。", "capital old", {zheng: "领军御敌", rang: "齐方领兵者"}, "commands cliff"),
    ("first_return", 881, "广明二年四月壬午（编年）", "军事", "唐军一度进入长安，未能守住",
     "编年记程宗楚、唐弘夫与王处存军进城，部伍失整，黄巢军折返反攻。旧纪将类似经过置于中和二年二月。", "保留编年和旧纪月份差异，避免误以为本次入城已结束京城争夺。", "capital old migration", {cun: "先率锐卒入城后收余军", huang: "退至霸上再进城"}, "civilians cliff"),
    ("reprise", 881, "广明二年四月丁亥（编年）", "社会", "黄巢重入长安，坊市居民遭报复",
     "编年称居民曾出迎官军或递箭，黄巢军重入后纵兵屠杀，史书称洗城。旧纪叙同类报复但月次不同。", "参与出迎者、被迫承受劫掠者和逃出城市者经历不一，存世资料不能点验伤亡总数。", "capital old migration", {huang: "重新进入长安的军方首领", cun: "第一轮反攻的援将"}, "civilians"),
    ("li_first_return", 881, "广明二年春夏", "军事", "李克用应召而来，又与河东军冲突",
     "编年先写陈景思一方请召李克用，后写其抵汾东，郑从谠闭城并支给钱粮；李克用纵兵剽掠后北返并据忻、代。", "881年召兵与次年绕开太原赴河中是两次入援协调。", "capital old", {ke: "应第一次征召后退据代州", dang: "闭城防备并给军粮"}, "commands @v303_obj_daibei"),
    ("zhou_return", 881, "广明二年五月段（编年）", "政治", "周岌听杨复光劝说，转而协助唐军",
     "周岌曾受齐命。编年和杨复光旧传记两人宴会约盟、随后杀齐方使者。杨复光又联合蔡州军重编八都。", "军镇的表态和实际发兵可以随战争转变，宴会对白属于史书记述。", "capital old @v303_fu_bio", {ji: "忠武节镇重新选择归属", fu: "监忠武并组织八都", wen: "其后在邓州被击退的齐将"}, "commands switch"),
    ("cliff_june", 881, "广明二年六月1日", "文化", "千佛崖留下两则慰军归途题记",
     "地方文史释读513-1号龛下田匡祚等慰谕凤翔与神策诸镇，及513号窟吕延宥等京西慰军题记，两处均书广明二年六月一日。", "可核成员和使团行经蜀道，文字留在龛壁不等于今见诸像的开凿日期。", "cliff cliff_register capital", {xi: "成都行在时在位者", zheng: "凤翔方面的唐军统帅"}, "cliff"),
    ("zhonghe", 881, "中和元年七月丁巳", "文化", "成都行在改广明二年为中和元年",
     "编年记七月丁巳改元赦天下，旧纪记在成都府廨御政。广元上半年的题刻仍写广明二年。", "可用石刻辨认改元前后称谓，理解现代编年为何回称全年为中和元年。", "capital old cliff", {xi: "颁改元诏"}, "court cliff"),
    ("guoqi", 881, "中和元年七月（编年）", "社会", "蜀军郭琪争取土客同赏，随后成都军变",
     "编年记贡物多给从驾诸军，郭琪请求与蜀军均赏。其后坊市受焚，田令孜奉僖宗暂保东城。", "史籍中的投毒、解毒和假报死讯带有个人叙事色彩，可核查的军赏争议与兵乱应单列。", "capital old", {tian: "主持行在军赏", chen: "遣西川府兵处置", xi: "避入东城"}, "rewards"),
    ("fengxiang_pay", 881, "中和元年十月", "经济", "凤翔军粮赏不足，李昌言回军接留务",
     "编年记仓库渐空、馈运不继，李昌言引兵还府；郑畋交留务西赴。十一月朝廷另授李昌言节度差遣。", "从守城协作转为军府人事变动，军赏供应是记载中的关键背景。", "capital old", {zheng: "交留务后离开凤翔"}, "commands"),
    ("cliff_dec", 882, "中和元年十二月24日（题记）", "文化", "郑畯等赴行在，经千佛崖题记同游",
     "地方文史调查释读512号窟主尊旁刻有谏议大夫郑畯等人准诏过赴行在，十二月二十四日同游。", "这组题名与六月的慰军使团不同。这是中和元年岁末，按公历已入882年1月。", "cliff cliff_register old calendar", {xi: "在成都设行在"}, "cliff"),
    ("duo_commands", 882, "中和二年正月（编年）", "政治", "王铎再领诸道行营，高骈罢都统仍掌转运",
     "编年记王铎兼中书令领都都统、崔安潜为副，并择左右司马和各面都统。旧纪将再任提前叙在中和元年七月段。", "选取编年月份同时列出旧纪异记。军权与转运使职分属不同职责。", "capital old @v302_wang_paper", {duo: "再领行营", gao: "罢都统、留盐铁转运", rong: "行营司马", ji: "行营司马"}, "commands"),
    ("supply_roles", 882, "中和二年正月辛未（编年）", "经济", "时溥催遣纲运租赋，王重盈负责东面供军",
     "重组行营时，编年列时溥催遣纲运租赋防遏使、王重盈东面都供军使。王重盈是河中节帅王重荣的兄长。", "粮赋从州镇到营地由不同官员承担。此后关中饥荒表明任命无法直接证明送达与供应充足。", "capital old", {duo: "统诸道行营", rong: "领河中军，与供军使为兄弟"}, "commands civilians"),
    ("fan_calendar", 882, "中和二年（历日所记）", "文化", "成都樊赏家历记中和二年",
     "敦煌出土的藏品Or.8210/P.10残片存成都樊赏家的题记及中和二年年款。英国图书馆的目录保留木版与泥版说法。", "署名、用历年份、保存地和印版用材各有各自的证据层次。", "fan @v303_calendar_print @v303_calendar_catalog",
     {xi: "当时唐廷在成都"}, "fan @v303_obj_calendar"),
    ("tongzhou", 882, "中和二年二月（编年）", "军事", "米诚出奔河中，朱温遂据同州",
     "正月黄巢命朱温自取同州，二月原刺史米诚出奔，朱温控制同州，随后与河中军交锋。", "齐方授官在先，实际占领在后；此地后来又随朱温转归唐军。", "capital retake old", {wen: "齐方所任并据州", rong: "在河中应对其进攻"}, "switch"),
    ("chengdu_search", 882, "中和二年三月段（编年）", "社会", "西川巡查与诱降引发邛雅地方武装",
     "编年由寻事人查访叙至资阳镇谢弘让冤死，又连载邛州牙官阡能不信招降起兵，强驱当地居民。", "官方巡查、误捕与乡县卷入武装涉及多种行为，现存文字主要来自后世编年整理。", "capital retake old", {chen: "领西川军府并下令进讨"}, "rewards"),
    ("closure", 882, "中和二年春（编年）", "经济", "关中围困加深，耕作中断和长安米贵并见",
     "编年叙诸营分屯并逼近都城，居民遁入深山筑栅。旧纪与编年均记京师食尽、居民被掳卖等极端情况。", "军粮组织与民众生计并读。不同米价、俘口数无法在当年簿册中逐一核实。", "capital old migration", {huang: "仍控制长安", duo: "其所部屯京畿"}, "civilians commands"),
    ("qianxi", 882, "中和二年六月（编年）", "社会", "乾溪战败后，西川军抓村民报作俘虏",
     "编年载杨行迁等在乾溪失败，后有军队把正在种田和绩麻的村民抓走，送府作战报俘虏。", "战报功劳和地方平民遭遇是同一战事的两个层面。不宜把被抓者统写为叛军。", "retake capital", {chen: "收受俘报的西川节帅"}, "rewards"),
    ("wen_defects", 882, "中和二年九月丙戌（编年）", "政治", "朱温举同州降王重荣，谢瞳奉表赴行在",
     "编年记朱温杀监军严实后投河中，王铎承制授职；旧纪把归降事叙在八月段并列另一套授职名。", "编年九月、旧纪八月段的差异应保留，不能用后来的朱全忠名提前覆盖。", "retake old", {wen: "举州归唐", rong: "接受归降", duo: "承制授新职"}, "switch commands"),
    ("wen_name", 882, "中和二年十月（编年）", "政治", "唐廷授朱温行营副职，赐名全忠",
     "编年记授右金吾大将军、河中行营招讨副使，赐名全忠。", "赐名发生于同州归降之后，供读人物称谓和官职演变。", "retake old", {wen: "受赐名者", rong: "河中军方主将"}, "switch"),
    ("ke_second", 882, "中和二年十一月", "军事", "李克用奉墨敕率诸部赴河中",
     "编年称杨复光等请召李克用，王铎以墨敕告郑从谠。李克用率军由岚、石赴河中，编年特记未领全军入太原。", "重新召军与883年进屯沙苑、领东北面行营是不同事件。", "retake old", {ke: "此次应召赴河中", dang: "河东节帅、受告协调者", rong: "商议召兵的一方", fu: "提议再召", duo: "发墨敕"}, "commands"),
]

context = tables["reignContexts"][xi]
for name, year, date, category, title, body, impact, refs, people, related in event_rows:
    roles = {xi: "在位皇帝", **people}
    lunar_year = year - 1 if date.startswith(("广明元年十二月", "中和元年十二月")) else year
    entry = put("events", key(name), kind="历史事件", year=f"{date}（{year}）", sortYear=year,
                category=category, title=title, body=body, impact=impact, people=list(roles),
                peopleRoles=roles, sources=keys(refs),
                objects=[key(item if item.startswith("@") else "obj_" + item) for item in related.split()])
    if lunar_year != year:
        entry["lunarYear"] = lunar_year
    extend(context, "events", [entry["id"]])

biographies = {
    fan: ("张承范出京守关时怎样请粮请援", [
        ("为何从神策调他到潼关", "广明元年末，齐克让由中原退至关外，奏报州县残破，守军无资粮，器械也已损耗。田令孜请发两神策军守关，并荐张承范、王师会、赵珂。朝廷分别令三人领先锋与守关制置、粮料和寨栅差遣。几人的职责有别，不能只由一个都指挥使头衔解释关上所有事务。", "capital old", "qi_reports archers", [tian, xi]),
        ("纸面征出的弩手如何组成", "编年称出发时选弩手约二千八百，又说原在军籍的部分富家子弟以财物另雇替身。官书的批评与出发名额不是逐人清册；不过能与张承范所见关外饥兵相照，说明两支队伍皆未经充分保障。张承范离行时已言应早发精兵接援。", "capital old", "archers qi_reports", [tian, xi]),
        ("为何华州粮食只能短时救急", "张承范军抵华州，编年记原刺史徙官、军民入山，库中空，而仓中尚存米，他的兵携短期口粮赴关。州城还有存粮与继续供应边关是两层；途中人走、行政机构疏散，意味着本来可依靠的征调链条开始断裂。", "capital old", "archers guancheng", [xi, huang]),
        ("他的第二份告急说了什么", "抵达潼关后，他说自离京六日未得新增甲兵，也未闻馈饷。齐克让军外营已因饥馁焚弃，援军未接防。他再请迅速征兵，反对皇帝轻离。记述反映守军对援兵时点的陈述，和廷议中预期的黄巢人数不可同看成现场点验。", "capital old", "qi_reports guancheng", [xi, huang]),
        ("关破之后才遇到哪路兵", "编年在唐历十二月初二写关楼遭焚，次日写夹攻后守军溃败。王师会死，张承范变服率余军脱走，至野狐泉遇奉天援兵。旧纪则初二先记敌已据潼关。援军到达这一地点与成功进入关城助守不是一个结果，可据此检验战前承诺。", "capital old dating", "guancheng exit_capital", [xi, huang]),
        ("关守末段该系哪一年", "张承范十一月领军离开长安，这一段在公历880年。一个月后的辛巳、壬午攻关与撤走已是公历881年1月，唐书仍载广明元年腊月。用两套时间读他的行军，便不致把前后两月误成相隔整整一年。", "capital old dating", "archers guancheng vanguard", [xi, huang]),
    ]),
    chen: ("陈敬瑄如何迎驾成都并支应行在", [
        ("从神策军到西川府有何间隔", "编年叙陈敬瑄原凭田令孜关系入神策，广明元年三月由左金吾大将军转西川节度，至六月抵成都。田氏与陈氏兄弟关系见旧传和编年。击球争镇的轶事可以与官书对照，任官、到任和提前备行在则须依各自文书。", "huai old @v302_tian_old", "chen_west chengdu", [xi, tian]),
        ("从兴元请赴成都要解决什么", "僖宗至兴元后从兵渐多，州府储备不足。编年记陈敬瑄率先发步骑奉迎并请车驾转到成都，田令孜也赞成。皇帝经鹿头关和绵州入府廨后，文书起草、百官会集与各道贡物改在蜀中办理，对西川的府库与守卫提出新的需求。", "capital old", "xingyuan xingyuan_food chengdu", [xi, tian]),
        ("在成都时能否派军出川", "编年在881年三月记陈敬瑄奏遣黄头军使李鋋进讨，稍后再出神机营一部加强关中兵力。蜀地府兵同时守护行在和参加外部作战，调动并非只有护送皇帝一项。凤翔会师仍受其他方镇是否出兵影响，不能用单一节镇的出兵代表全部。", "capital old", "fengxiang longwei", [zheng, xi]),
        ("谁决定从驾军与蜀军的赏", "编年写僖宗初至曾赏蜀军，后四方贡物多发给从驾诸军。郭琪以同为宿卫而悬殊为由向田令孜提出异议，随后城中焚掠，陈敬瑄派府军进讨。这个冲突说明蜀中府军和从驾军如何共处，比传述中的投毒细节更容易放回制度背景。", "capital old", "guoqi chengdu", [xi, tian]),
        ("西川巡查为何激成地方武装", "882年编年叙陈敬瑄置寻事人访州县，部属处置谢弘让引起冤惧，正欲自首的阡能听闻后再起兵。阡能强驱村民相随，官军也以误捕平民冒作俘获的方式交差。官府能否区分县民、军人和已归降者，决定受害是否继续扩大。", "capital retake old", "chengdu_search qianxi", [xi, tian]),
        ("行在史还可以从蜀道上读", "陈敬瑄护送和支粮主要见诸史书，广元千佛崖留下的则是奉命慰军者及赴行在官员的题名。它可确认另一批人走过川北道路，日期又见改元前后。两条线索合读能观察行在如何对外联络，并非只在一座府廨内运转。", "cliff cliff_register capital", "chengdu cliff_june zhonghe cliff_dec", [xi, zheng]),
    ]),
    rong: ("王重荣如何将河中接入关中行营", [
        ("军府推立时何官何年", "广明元年十一月，编年先记都虞候王重荣发难、坊市受抄掠，次记朝廷使之权知留后。旧纪次年正月又载逐李都自称留后一段。军事接管、权领地方与正式授节并非一条公文的同义词，须先区分各书时间和当事人得到的称号。", "capital old", "hezhong_interim", [xi, cun]),
        ("为什么先与齐军交接而后抗拒", "黄巢入关时王重荣一度请降。编年明确写齐方征调人财不断、吏民难以应付，他后转为拒绝。朱温与黄鄴合兵进攻，王重荣败其军并获粮械船只，再联络义武王处存。征发与水运直接牵涉军府所能动员的物资。", "capital old", "guancheng hezhong_resist", [wen, huang, cun]),
        ("兄弟在关中分别做什么", "王铎再任都统之后，编年列王重荣与忠武周岌分任左右司马；兄长王重盈为东面都供军使。两人分别可从诸道行营任命和供军差遣辨认，不能以同姓同镇或后续河中盐利问题混作同一个人的职务。", "capital old @v302_wang_paper", "duo_commands supply_roles", [duo, ji]),
        ("同州来降怎样得到朝廷确认", "朱温此前领齐军据同州，和河中交战。882年编年在九月写杀监军、举州降王重荣，旧纪作八月段。王重荣接受其降，王铎承制授职，谢瞳另持表到行在。地方军事接纳并不等于皇帝已经赐名或下达最终职名。", "retake old", "tongzhou wen_defects wen_name", [wen, duo]),
        ("召回李克用是谁提出和执行", "编年记河中方面忧黄巢兵力尚强，杨复光建议王铎召李克用，王徽也赞成。王铎发墨敕并通知河东节帅，李克用在882年十一月由岚石方向赴河中。王重荣既主持当地军务，也须通过行营和唐廷与先前敌对的北方军队重新协调。", "retake old", "duo_commands ke_second", [duo, fu, ke, dang]),
        ("两次联兵如何体现河中的地位", "初次是河中遇齐军后与王处存连营渭北，后来是河中接纳同州并成为北军转赴关中的中继。两次合作发生在不同年月，依托横跨黄河的交通和各节镇粮兵。长安最终收复的战报不应抹去此前出兵、运粮和纳降的过程。", "capital retake old", "hezhong_resist wen_defects ke_second", [cun, wen, ke]),
    ]),
    cun: ("王处存入援与长安第一次反攻", [
        ("长安失守后怎样赶去兴元", "编年说王处存为义武节度使，闻长安失守即率军赴援，并遣一支部队从间道至兴元卫护车驾。他率本镇入援和另派护驾兵不属同一路军令；认识义武本镇的兵源，也不能由一条称颂其忠心的叙事推出所有方镇同日起兵。", "capital old", "vanguard xingyuan", [xi, chen]),
        ("河中为何会成为联合驻军的一方", "王重荣拒绝齐军征发后击破朱温等部并邀王处存结盟，军队驻于渭北。在其后的关中行动中，渭桥、沙苑和其他营地分别由不同部队防守。河中与义武联手并无共同放弃自身节镇的意思，营地更换亦随战事而变。", "capital old", "hezhong_resist duo_commands", [rong, wen]),
        ("入城时哪些人走在前面", "编年叙程宗楚自延秋门先入，唐弘夫继至，王处存率另一支部队夜入。旧纪则把事件列在882年二月并突出王处存。不同材料在月次、兵数和主将叙法上都不同；先入的几支军队后来也没能维持统一的城防。", "capital old", "first_return reprise", [huang, zheng]),
        ("为何一次入城又退回营中", "入城士卒中有人散入宅舍取财，后续兵尚未齐集，黄巢利用空隙由霸上折返。编年记王处存收余众还营。坊市中曾出迎、供箭及利用旗号掠人者各有处境，城外军能进城和居民能安居绝非同一结果。", "capital old migration", "first_return reprise", [huang, rang]),
        ("对李克用的传话是哪一年", "中和二年，李克用虽累表求降，仍与河东在忻代一带冲突。编年写朝廷因王处存与其家有婚姻关系，令他转谕暂归朔州等待命令。后来王铎另用墨敕召其赴河中，前一种调停不能直接当成后一次行营任命。", "retake old", "li_first_return ke_second", [ke, dang, duo]),
        ("军府分面为何还需要多道同办", "王铎再任都统后，编年把王处存与李孝昌、拓跋思恭列为几面的行营都统。这与先前直接带兵守渭桥的点状部署不同。各路还要召募、调粮与接口令，王处存跨省入援的经历正好串起士兵离镇、护驾、会营及进城几段任务。", "capital old @v302_wang_paper", "duo_commands supply_roles first_return", [duo, rong, xi]),
    ]),
    dang: ("郑从谠怎样在晋阳应对内乱与外军", [
        ("一个节度缺为什么交给宰相", "广明元年二月康传圭追沙陀失利，军变回晋阳并杀主帅。编年在次月列郑从谠以宰相出任河东节度。朝廷准其自择幕僚，也使河东在军乱后仍能同中央运作官员任免。所谓小朝廷是当时对幕府用人的说法，不能当作另建政权。", "huai old", "kang_dead zheng_hedong", [xi, ke]),
        ("张彦球为什么又获任用", "张彦球曾领追军到百井。编年称郑从谠不把首乱归于张氏，处分主谋后仍使他掌兵。任用与追责两事分开，有助理解晋阳如何尝试结束反复逐帅。史家称颂其知人着眼于结果，处置所遇到的压力仍要结合前任遇害再读。", "huai old", "kang_dead zheng_hedong", [xi, ke]),
        ("李克用第一次来援为何闭城", "由达靼获召回后，李克用持调兵之意求河东顿递。郑从谠闭城防备又发钱米，编年随后记沙陀部掠居民，河东求振武军支援。给付粮钱、许可入城与接纳外军不是同一动作；城中军民安全也是节帅当时必须处理的事务。", "capital old", "li_exile li_first_return", [ke, guo]),
        ("岚州一案何以牵涉发官告身", "编年记朝廷疑岚州刺史汤群暗通沙陀，改任怀州。郑从谠遣人送告身，汤群杀来使而据城，张彦球奉命讨之。官员差遣由诏授到地方受命有实际风险，与河中执行墨敕召军的另一件事不能合读成同一公文。", "retake old", "zheng_hedong ke_second", [xi, ke]),
        ("第二次召兵时如何避开先前矛盾", "882年王铎听议，以墨敕召李克用并谕郑从谠，北军走岚、石赴河中，编年记全军未入太原，李克用另至晋阳城下与郑氏告别。881年正面相持与882年绕行后的协调是两阶段，河东态度可以从路线和供给分别核实。", "retake capital old", "li_first_return ke_second", [ke, duo, rong]),
        ("统治河东何以连到军费", "晋阳经历过追军哗变、居民受扰、筹钱给兵，外援到境还要请求粮料。郑从谠在府中所面对的是此前军府积累的供给和指挥难题。比对878年借商人钱助军与881年发河东钱米，可见出钱单位和受给者并不相同。", "huai capital @v303_chron", "@v303_jin_loans zheng_hedong li_first_return", [xi, ke, guo]),
    ]),
    ji: ("周岌怎样由许州兵变进入诸道行营", [
        ("过境徐兵为什么在许昌暂留", "广明元年，徐州兵本奉诏赴殷水，经过许州时被薛能安置在球场。编年载士卒因供备不足喧噪，薛能一度出面慰谕。居民的恐惧和士兵对给养的不满分别有记录。领本镇队伍出发未远的周岌闻讯返回，接着发生另一次行动。", "huai old", "xuzhou_stipends si_retreat", [gao, lu]),
        ("从留后到受命节度如何区分", "周岌入许州袭杀徐军，逐原任薛能。编年先写其自称留后，后在黄巢攻入河南数州之际记唐廷正式任周岌忠武节度。与此同时齐克让回军，诸道殷水之聚无法维持。进入既有军府和获朝廷承认是不同节点。", "huai capital old", "xuzhou_mutiny huai_cross", [xi, huang]),
        ("为什么又见忠武接受齐命", "长安不守后，编年与杨复光旧传都叙周岌一度对齐低头。此前他领忠武的唐朝差遣、此刻对新政权的表态、随后的反攻立场依次改变。史书安排的宴会对话有人物互相说服之意，是否真正出兵仍要从后来的军队编组核查。", "capital old @v303_fu_bio", "vanguard zhou_return", [fu, huang]),
        ("八都是由谁编入行营的", "杨复光以忠武军联络据蔡州的秦宗权，后将所得兵马分编八都，遣部将各领一都，进击邓州，并曾与朱温交锋。周岌是当时决定忠武去向的节帅，杨复光掌管的是组织、招谕与带兵，不应用一个官名概括两人的分工。", "capital old @v303_fu_bio", "dengzhou zhou_return", [fu, wen, huang]),
        ("赴京反攻又有何新差遣", "中和二年唐廷重新组织诸道行营，编年列周岌与王重荣为都统的左右司马，王铎为都统。此后忠武军还见于武功驻营。许州的武力控制可以带来参与联军的资格，但何镇出多少兵、听谁指挥仍需按各营军报判断。", "capital old @v302_wang_paper", "duo_commands supply_roles closure", [duo, rong]),
        ("粮饷问题为何贯穿几次选择", "周岌回军起事与过境供给、当地军民对外军不满相连。加入行营之后，又见时溥催租赋纲运、各镇分区供军。两回安排中管理粮食的决策者并不相同；将它们并读，可见一支地方军如何从夺府后的生存问题转入多镇联合攻防。", "huai capital old", "xuzhou_stipends xuzhou_mutiny supply_roles", [duo, rong, fu]),
    ]),
}
for pid, (title, sections) in biographies.items():
    rows = [dict(id=f"{pid}_v304_{index}", title=heading, text=body, kind="史实与解读",
                 events=keys(events), sources=keys(refs), people=people)
            for index, (heading, body, refs, events, people) in enumerate(sections, 1)]
    sources = list(dict.fromkeys(ref for row in rows for ref in row["sources"]))
    put("articles", pid, title=title, dek=tables["people"][pid]["summary"], sections=rows, sources=sources)
    extend(tables["people"][pid], "sources", sources)
    extend(context, "people", [pid])

updates = [
    (xi, "从募弩手到长安失守", "齐克让先报关外饥寒。张承范领弩手赴守，告急后援兵仍迟来。编年十二月甲申记僖宗出金光门，前锋柴存同日入城。唐历仍为广明元年，而公历已是881年初。僖宗随后经骆谷、兴元入蜀，不能把当天离京直接写成抵成都。", "capital old dating", "qi_reports guancheng exit_capital xingyuan", [fan, huang, tian]),
    (xi, "成都怎样成为行在", "编年以兴元储不足与陈敬瑄引兵迎接为赴成都的背景。抵成都时以府廨为临时治所，数月后七月才改中和。广元崖壁六月慰军题记仍称广明二年，年底又见中和元年，和史书按年回称中和有不同用途。", "capital old cliff calendar", "chengdu cliff_june zhonghe cliff_dec", [chen, tian, zheng]),
    (huang, "渡淮、入长安与建齐分在三段", "信州交涉中止后张璘败亡，后来曹全晸退屯泗上，许州乱又使殷水官军离散。黄巢渡淮，经东都与潼关继续西进。长安一役前锋先入，随后黄巢入宫、登殿、下赦改金统，城内官民所遇变动各有记录。", "huai capital old dating", "withdraw huai_cross vanguard qi_reign", [gao, rang, ji]),
    (huang, "长安反复争夺如何影响坊民", "唐军一度进入长安，编年写有人接应，又写入城官军中有劫掠，黄巢折回之后纵兵报复。次年官书继续记兵围之下耕作停顿、米价暴涨和人口流散。入城宣谕和其后城里能够维持的生产生活须沿时间观察。", "capital old migration", "first_return reprise closure", [cun, rang, duo]),
    (gao, "请遣援军与后来被罢都统", "广明元年编年记高骈在黄巢请降后上奏遣还诸道兵。张璘败死，曹全晸亦未得淮南接援，黄巢北渡。僖宗在成都屡趣高骈发军，驻屯与实际出兵用诏奏分别查考。中和二年王铎再督军，高骈改为只领盐铁转运。", "huai capital old @v302_wang_paper", "withdraw zhanglin si_retreat duo_commands", [lu, duo, huang]),
    (zheng, "凤翔守军兴起也受粮赏所限", "广明末，僖宗准郑畋在京西便宜行事，郑畋完城、招散卒并约诸镇，次年以凤翔为抵抗龙尾陂来军的据点。中和元年末凤翔府库虚竭，李昌言回兵，郑畋交留务西行。前后军权变化连接着募集、补给和实际驻军。", "capital old cliff", "fengxiang longwei cliff_june fengxiang_pay", [xi, chen, cun]),
    (ke, "两次应召之间为什么仍有冲突", "880年李克用同父亲兵败离开代北。881年第一次获召，曾向河东求军粮和赏给，接着纵兵剽掠并转回代州。882年再有王铎墨敕，绕太原赴河中。次年的关中战事应从这一次协调另起，不能把初召写成已参加最终收复。", "huai capital retake old", "li_exile li_first_return ke_second", [guo, dang, duo, fu]),
    (wen, "由邓州到同州，接着改名全忠", "朱温起初领齐方军职攻陷邓州，次年据同州，多次与河中相争。编年九月叙向王重荣归降，旧纪列在八月段，王铎随后承制任官。正式赐名全忠则在编年十月。两次职官以及新名号的生效应随年、月分读。", "capital retake old", "dengzhou tongzhou wen_defects wen_name", [huang, rong, duo]),
    (duo, "重新督军时谁负责粮秣", "中和二年初编年记王铎再为都统，高骈只掌盐铁转运。时溥催发纲运，王重盈供给东面行营，周岌、王重荣分别为左右司马。诸道是否有粮可供还要从军营、县乡与运输记录查读，即使已经有供军官也不表示城中饥荒终止。", "capital retake old @v302_wang_paper", "duo_commands supply_roles closure", [gao, ji, rong]),
    (fu, "由说忠武归唐到再请沙陀赴河中", "长安失守时周岌一度接受齐命，杨复光与之议定归唐，又往蔡州联络秦宗权，重编忠武八都。882年秋冬，他与王重荣商议请调李克用，王铎以墨敕召军。说服地方节帅、统辖八都与借力沙陀，是分别见于编年和旧传的差遣。", "capital retake old @v303_fu_bio", "zhou_return duo_commands ke_second", [ji, rong, ke]),
    (tian, "出金光门与成都军赏", "广明末田令孜奉僖宗由金光门出，及兴元，又赞成陈敬瑄迎驾成都。行在后来把四方贡物常发给从驾诸军，而蜀军同宿卫却少得，编年叙郭琪发言以及此后城中骚动。宫禁、地方军与随驾军在同城兼处，不同来源的赏给牵涉实际供给。", "capital old @v302_tian_old", "exit_capital chengdu guoqi", [xi, chen]),
]
for pid, title, body, refs, events, people in updates:
    article = tables["articles"][pid]
    identifier = f"{pid}_v304_{events.split()[0]}"
    article["sections"] = [row for row in article["sections"] if row["id"] != identifier]
    article["sections"].append(dict(id=identifier, title=title, text=body, kind="史实与解读",
                                    sources=keys(refs), events=keys(events), people=people))
    extend(article, "sources", keys(refs))
    extend(tables["people"][pid], "sources", keys(refs))

period = "广明至中和二年"
data["associations"] = [row for row in data["associations"] if row["period"] != period]
for a, b, role, inverse, note, refs in [
    (xi, fan, "奉命赴潼关守御的神策将", "亲阅守关将士、命张承范出兵的皇帝", "张承范离京与到关后皆报粮援短缺。", "capital old"),
    (xi, chen, "在成都府廨迎驾的西川节度使", "从兴元来成都的僖宗", "广明元年任西川，次年驻行在。", "capital old cliff"),
    (xi, rong, "率河中军与诸道反攻的节帅", "河中军受行营差遣时的在位皇帝", "军中留后与正式授节分在不同年月。", "capital old"),
    (xi, cun, "遣义武兵赴兴元护驾的节度使", "长安失守后驻兴元的皇帝", "王处存后来参与首次入城，又退营。", "capital old"),
    (xi, dang, "晋阳军变后受命镇河东的宰相", "允许郑从谠自择幕僚的皇帝", "先整军，后两次与李克用军协调。", "huai capital retake"),
    (xi, ji, "在许州接任并领忠武出兵的节镇将领", "先授忠武节度、后授行营差遣的皇帝", "忠武一度受齐命，后经杨复光劝说复归。", "huai capital old"),
    (chen, tian, "陈敬瑄的兄弟、举荐其出镇的神策中尉", "田令孜的兄弟、领西川并迎驾的节帅", "旧传和编年分别记亲缘、举荐与迎驾。", "huai capital @v302_tian_old"),
    (rong, wen, "原据同州、后来转降河中的将领", "先交战、后接受朱温归降的河中节帅", "军中归降、行营承制与赐名有先后。", "capital retake old"),
    (dang, ke, "先与河东冲突、后绕太原赴河中的军将", "在河东主持设防和援兵协调的节帅", "881年与882年分别处理来兵。", "capital retake old"),
    (ji, fu, "曾劝周岌归唐并重编八都的监军", "转告唐廷、与杨复光合作的忠武节帅", "初降齐与后来合作是两个阶段。", "capital old @v303_fu_bio"),
]:
    data["associations"].append(dict(**{"from": a, "to": b}, role=role, inverse=inverse,
                                     note=note, period=period, sources=keys(refs)))

legacy = tables["events"]["v43t_huangchao_changan"]
legacy.update(year="广明元年十二月至广明二年正月（881）", sortYear=881, lunarYear=880,
              body="广明元年十二月甲申，僖宗出长安、黄巢前锋柴存入城，按公历已是881年1月。壬辰黄巢在含元殿即位，国号大齐。僖宗先经骆谷赴兴元，编年次年正月记转至成都。",
              impact="入城、改元和转移行在有不同日期。若见880年的说法，可先看是否沿用广明元年对应年。")
extend(legacy, "sources", keys("capital old dating"))
for identifier, extra in [
    ("v43t_huangchao_changan", "dates pass court"),
    ("v51t_changan_damage", "civilians"),
    ("v303_guangzhou_people", "tax"),
    ("v303_jingmen", "crossing"),
    ("v303_huainan", "commands"),
    ("v303_calendar", "fan"),
]:
    extend(tables["events"][identifier], "objects", keys(" ".join("obj_" + name for name in extra.split())))

extend(context, "sources", keys("huai capital retake old cliff fan"))
tang = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section_id = "tang-guangming-changan-and-chengdu"
tang["sections"] = [row for row in tang["sections"] if row["id"] != section_id]
tang["sections"].append(dict(
    id=section_id, title="从长安失守到成都行在",
    text="广明元年的诏令先记遭兵地区减税，也有度支拟向富户、胡商借资而止的经过。高骈遣还淮南援军，殷水各镇又因许州军变离散，黄巢继而渡淮。等到齐克让报告潼关军粮不足，守关张承范已经很难得到预定的援兵。\n\n唐历广明元年腊月已经跨到公历881年1月。僖宗出长安，黄巢前锋同日入城；之后才有大齐称帝、唐廷暂驻兴元与成都。唐军第一次入城未能稳守，坊民遇到掠夺、报复和粮食断绝。凤翔、河中和忠武各镇结兵，有督将也有催运官。\n\n广元千佛崖的广明二年六月、改元后中和元年十二月题记，分别留下出川慰军和赴行在的路程线索。敦煌收藏的中和二年成都樊赏家历，则显示成都所署的日用印本曾流通到河西。通过石刻与纸上的年号，可以把同一时代军政、交通和日常用书接在一起。",
    sources=keys("huai capital retake old dating migration cliff fan"),
    readings=keys("obj_dates obj_pass obj_court obj_cliff obj_fan obj_tax obj_crossing obj_civilians obj_rewards obj_commands obj_switch"),
))
extend(tang, "sources", tang["sections"][-1]["sources"])
data["version"] = 278
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
