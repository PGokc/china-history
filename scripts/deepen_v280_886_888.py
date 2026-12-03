#!/usr/bin/env python3
"""Develop the Xingyuan crisis and the transition from Xizong to Zhaozong."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (279, 280)
tables = {
    name: {row["person" if name in ("articles", "reignContexts") else "id"]: row for row in data[name]}
    for name in ("sources", "people", "events", "objects", "articles", "reignContexts", "tombs")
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
    return name[1:] if name.startswith("@") else "v306_" + name


def keys(names):
    return [key(name) for name in names.split()]


for name, title, url, note in [
    ("xingyuan", "《资治通鉴》卷二百五十六·光启二年至三年初", "https://zh.wikisource.org/wiki/資治通鑑/卷256", "记散关至兴元、建贞、河中转向与凤翔驻跸。"),
    ("city", "《资治通鉴》卷二百五十七·光启三年至文德", "https://zh.wikisource.org/wiki/資治通鑑/卷257", "记淮南军乱、广陵围城、王建进西川及僖宗、昭宗交接。"),
    ("old", "《旧唐书》卷十九下·僖宗本纪光启二年至文德", "https://zh.wikisource.org/zh-hans/舊唐書/卷19下#光启二年", "对读建贞改元、关中行驾、太庙修奉、临终与靖陵。"),
    ("successor", "《旧唐书》卷二十上·昭宗本纪文德元年", "https://zh.wikisource.org/zh-hans/舊唐書/卷20上#文德元年", "记寿王监国、柩前即位及听政；可与僖宗本纪和编年参校。"),
    ("jing", "《陕西省志·帝王陵墓志》·靖陵概述", "https://dfz.shaanxi.gov.cn/zslm/zjyd/fzsy/201803/P020240923604647736826.pdf#page=7", "记靖陵1995年发掘、地宫形制和出土石函、哀册玉残片等。"),
    ("county", "《乾县志》·建置沿革及靖陵", "https://dfz.shaanxi.gov.cn/zslm/fzzlk/xbsxsxz/xbsxz/xys_16200/201405/P020240923608886808323.pdf#page=28", "载唐僖宗靖陵位于唐奉天县东北、今乾县南陵村一带。"),
    ("register", "陕西省国土空间规划·咸阳文物保护单位", "https://www.shaanxi.gov.cn/zfxxgk/fdzdgknr/ghxx/gtzygh/202406/P020240622343901996974.pdf#page=102", "将僖宗靖陵列入全国重点文物保护单位唐代帝陵。"),
    ("new", "《新唐书》卷十·昭宗本纪", "https://zh.wikisource.org/wiki/新唐書/卷010#昭宗", "载文德年间的即位异记及十月辛卯安葬僖宗。"),
    ("sun_epitaph", "《故宫学刊》·从宰相孙偓郑氏鸳鸯墓志看唐末乱局", "https://img.dpm.org.cn/Uploads/File/2020/11/12/u5fad151b99472.pdf#page=4", "刊布孙偓夫妇墓志和照片，孙志记奉使两川与山陵财用。"),
    ("calendar", "中国哲学书电子化计划·光启二年历日", "https://ctext.org/date.pl?day=&entityid=5410&if=en&month=&year=2", "对照光启二年岁末在公历887年1月的日期。"),
]:
    put("sources", key(name), title=title, url=url, note=note)

xi, zhao, tian, rong, ke, wen = "t_xizong", "t_zhaozong", "t_tianlingzi", "t_wangchongrong", "t_likeyong", "t_zhuwen"
mei, yun, gong, neng, mao, duo, yan, ru = (
    "t_zhumei", "t_liyun_xiang", "t_yangfugong", "t_durangneng",
    "t_limaozhen", "t_bishiduo", "t_qinyan_huainan", "t_sunru",
)
xingmi, jian, gao, chen, qin, shi, bao = (
    "fd_wu_xingmi", "fd_fs_wangjian", "t_gaopian", "t_chenjingxuan", "t_qinzongquan", "t_shipu", "t_libao_ji",
)
for pid, name, call, summary, refs in [
    (mei, "朱玫", "光启年间的静难节度使", "从沙苑败退后转而追逼僖宗，奉襄王李熅入长安。部将王行瑜倒戈，朱玫败亡。", "xingyuan old"),
    (yun, "李熅", "嗣襄王，建贞年号使用者", "僖宗经散关逃往兴元时，李熅落入朱玫军中。由监国至称帝的日期在编年与旧纪中有异记。", "xingyuan old"),
    (gong, "杨复恭", "接掌神策军的宦官", "光启年间接替田令孜掌禁军，以旧交联络河中、河东；僖宗病重时拥立寿王。", "xingyuan old city successor"),
    (neng, "杜让能", "由翰林随驾进入兴元中枢的宰相", "光启二年由凤翔追随车驾至宝鸡，入兴元后拜相，参与争取河中及处置受襄王官职的朝臣。", "xingyuan old"),
    (mao, "李茂贞", "由扈跸军将转镇凤翔的节帅", "本名宋文通，受赐姓名。先随车驾驻山南，继领武定，再取陇州并接掌凤翔。", "xingyuan city old"),
    (duo, "毕师铎", "由高邮起兵攻入广陵的淮南将领", "以反对吕用之为名进兵，囚高骈并迎宣州秦彦。围城失利后转入蔡军，旋为孙儒所杀。", "city old"),
    (yan, "秦彦", "由宣州赴广陵接掌淮南的军将", "应毕师铎之请渡江，控制广陵，与蔡州秦宗权各有兵众。围城后败走，投蔡军后被杀。", "city old"),
    (ru, "孙儒", "由蔡军将领转据扬州的军帅", "先为秦宗权攻河阳，后随秦宗衡渡淮。杀秦宗衡而自领其众，于文德元年逐杨行密出扬州。", "city xingyuan old"),
]:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=None,
        dynasty="tang", era="晚唐", kind="人物", temple="", reign="", sources=keys(refs))

readings = [
    ("road", "从凤翔到兴元，朝廷怎样过散关", "宝鸡会合、栈道阻断与军粮", "xingyuan old @v305_return", [xi, neng, jian, tian], [
        ("凤翔出发时谁知道行程", "光启元年腊月，僖宗先由长安到凤翔。入光启二年后，田令孜又在夜间奉车驾赴宝鸡，宰相和多数朝臣来不及随行。杜让能追及车驾，孔纬后来奉命返回召集百官。两次离开相隔一个月次，起点分别在京师和凤翔。"),
        ("散关前后的道路为何难走", "朱玫率兵到凤翔后继续追逼。山南西道也一度截断道路、焚毁邮驿，车驾绕行，三月到兴元。留在驿站的襄王李熅落入朱玫军中；从京师撤出的宗庙神主也有在鄠县遭劫失散的记载。人员和礼器遭遇的阻隔各不相同。"),
        ("到了兴元为何还要修栈道", "兴元能接纳行在，向关中调粮和递送诏令仍须经过道路。编年记朝廷分兵戍三泉、屯黑水，命修栈道，并请河中调谷十五万斛。朝廷确曾索粮，王重荣当时拒绝奉诏，材料没有显示这笔谷物交付。"),
    ]),
    ("jianzheng", "建贞改元为什么有两种记法", "凤翔监国、长安封拜与兴元朝廷", "xingyuan old calendar", [yun, mei, xi, gong], [
        ("四月先发生了什么", "《资治通鉴》和《旧唐书》都把朱玫迫凤翔朝官奉李熅监国列在光启二年四月。编年另记受册与还长安。李熅此时可承制授官，僖宗继续在兴元发诏。监国、受册与称帝应按各条记载分读。"),
        ("五月与十月各来自哪部史书", "《旧唐书》僖宗本纪在五月庚辰记李熅称帝、改元建贞。《资治通鉴》把正式即位和改元系在冬十月。两书都记授官与地方反应，二者关于建贞起点的说法在日期上有实质差异。"),
        ("两边的官职为什么可以重叠", "李熅方面在长安派人访谕诸道，并授高骈江淮盐铁等职。兴元也给地方发官命，争取河中、河东。受哪一方官号、贡赋实际送往何处、是否派兵三件事各需查证。高骈的态度也不能代表江淮所有州镇。"),
    ]),
    ("courtfinance", "兴元行在为何等不到河中的粮", "调谷诏书、贡赋路线与河中献绢", "xingyuan old @v305_return", [xi, rong, neng, gong, ke], [
        ("朝廷最后收到了多少谷", "编年载兴元给王重荣加授应接粮料使，命调本镇谷十五万斛。王重荣以田令孜未被诛为由拒绝。十五万斛是诏命数量，不能填作到仓数量。"),
        ("本应给朝廷的贡物去了哪里", "长安与兴元各设官署。编年叙部分道路与地方仍向长安输送贡赋，从官与卫士在兴元缺食。商路、栈道和诸镇站队均会影响实际供应，哪一州各送多少没有完整账册。"),
        ("为什么后来河中送的是绢", "杜让能建议经杨复恭与杨复光旧部的人脉争取河中。刘崇望奉使后，编年记王重荣转而献绢十万匹并请讨朱玫。献绢和前一笔被拒的军谷性质不同，政治支持也要进一步以调兵和诏令兑现。"),
    ]),
    ("reckoning", "朱玫败亡后，兴元怎样处置襄王旧臣", "关中严寒、宗室贺礼之议与次年论罪", "xingyuan old calendar", [mei, yun, gong, neng, rong], [
        ("王行瑜倒戈时长安发生了什么", "王行瑜因追击失利并受到兴元招诱，率兵回长安杀朱玫。旧纪说辛酉，编年较早系甲寅，均列在光启二年十二月，公历为887年1月。两书都写入城士卒掠夺、寒冬中居民受害，具体伤亡数无法从这些描述算出。"),
        ("兴元为何没有立即受贺", "李熅离京后被王重荣杀于河中。刑部拟献首称贺，太常博士殷盈孙以宗室礼法为由反对，主张黜李熅为庶人、就地收葬，贺礼留到朱玫首级送至时再行。朝廷采纳了这项议论。"),
        ("领过官的人是否都被追究", "翌年对萧遘、裴彻、郑昌图分别执行处分。编年又说拟以重法处置众多受官者，杜让能力争，许多人获免。旧纪与编年对萧遘死地有异，一记永乐赐死，一记与其余二人同在岐山。"),
    ]),
    ("temple", "太庙神主失散后，朝廷如何恢复祭祀", "鄠县路劫、临时厅舍与凤翔驻驾", "xingyuan old city", [xi, mao, neng], [
        ("神主为何会在出逃路上", "僖宗再出凤翔后，编年记宗正寺方面奉神主经过鄠县，遭盗而失。神主是祭祀先帝先后的名位所系，迁驾时也需随时护持。旧纪次年礼院奏文汇报太庙、祧庙与别庙的受损，叙述角度与出逃记事不同。"),
        ("重建太庙为何先用少府监", "旧纪记光启三年六月礼院议先修奉神主再还宫。财政和宫室均难恢复，郑延昌请求暂以少府监大厅权作太庙，将既有五间扩为十一间以备室数。编年和旧纪的纪事各有详略，具体建议主要见于旧纪。"),
        ("驻凤翔与回京各发生何时", "僖宗于887年春先至凤翔并停留，同年军队争道演变为李昌符败走陇州。888年才继续回长安并改元文德。修庙奏议表明礼仪需求，未给出完整工程验收时间。"),
    ]),
    ("yangzhou", "广陵围城时，城里的粮从哪里来", "高邮起兵、城外交易、海陵迁民与开仓赈给", "city old", [duo, yan, gao, xingmi, ru], [
        ("开战前广陵已经缺粮吗", "编年在毕师铎由高邮攻城之前就写扬州连年饥荒。宣州军入城后先分守仓库，府中财货有些遭焚、遭抢。财政积存与居民手上的粮食各走不同渠道，围城时也很难用府库财物维持坊市供给。"),
        ("以犀带和锦衾换米能说明什么", "编年写广陵人以金玉、丝织品向张雄军换食，并举犀带换米、锦衾换糠为例。军寨外的个别交换和同书后来记的城内米价属于不同场景，可用来理解短缺，无法据此制成全城统一价表。"),
        ("入城赈粮之后为何还有人口迁徙", "杨行密入城后运西寨米救济。蔡军进逼高邮、海陵时，他又下令把海陵兵民迁进广陵，编年称有大量家庭弃产而行，命令带有强制意味。赈粮和迁民有不同目的；孙儒翌年夺城，恢复过程随之中断。"),
    ]),
    ("shu", "王建怎么从护驾将领变成西川的对手", "三泉、利州、阆州与鹿头关", "xingyuan city old @v305_return", [jian, tian, chen, xi], [
        ("王建何时拥有州职", "光启二年王建随车驾出散关，后戍三泉、遥领壁州刺史。田令孜退出中枢后，杨复恭将王建外调利州。遥领、实际戍守和到别州任官的记录不能混成一次正式就任。"),
        ("他为何先取阆州", "山南西道节帅杨守亮屡召王建。王建拒绝召命，听周庠意见，招募地方武装，沿嘉陵江袭取阆州。顾彦朗以东川军食相馈。阆州兵众和东川支援为进一步与西川对峙提供了条件。"),
        ("鹿头关为什么由迎接变成阻拦", "陈敬瑄请田令孜以旧关系招王建，后来改变主意，令人在鹿头关拦阻。王建进兵汉州、德阳并与东川方面攻成都，未能立即夺城。入蜀勤王、据阆州和争西川是三个不同阶段，夺取成都还在昭宗朝。"),
    ]),
    ("succession", "寿王监国、僖宗去世和昭宗即位", "文德改元与宫廷交接异记", "city old successor new", [xi, zhao, bao, gong], [
        ("僖宗晚年何时再次回京", "光启三年先到凤翔驻留，翌年二月才继续赴长安。编年载己丑入长安、庚寅颁赦改元；《旧唐书》僖宗本纪将改元系于戊子。可确定的是这一年二月回京改元，两个文本给出的日次不同。"),
        ("寿王监国记作三月几日", "《旧唐书》昭宗本纪说三月六日立皇太弟、八日柩前即位，与编年壬寅立太弟、癸卯记僖宗崩的次序可参看。《旧唐书》僖宗本纪却把立太弟与去世同系癸卯。《新唐书》又记柩前即位在乙巳，即三月九日。应按各书分别阅读。"),
        ("皇位为什么没有传给年长的吉王", "编年和昭宗本纪都说群臣看重更年长的吉王李保，杨复恭则力主由寿王接掌。寿王原名杰，继位前后又见敏，后世以李晔称昭宗。两人都是僖宗的弟弟，传位过程须结合禁军和朝官的各自立场。"),
    ]),
    ("caizhou", "从守汴州到争渡口，蔡军怎样改写邻镇关系", "边孝村、泗州通行权与河阳复争", "city xingyuan old successor", [qin, wen, shi, xingmi, ru], [
        ("蔡州主力何时退到州城周围", "秦宗权占许州后继续派军攻宋、汴与河阳。光启三年，朱全忠与郓、兖诸军协力，蔡军在汴州一带败退。旧纪列举多个州的收复，地方反复争夺仍需逐州阅读。"),
        ("谁能从徐州南下进入淮南", "朱全忠获命兼领淮南后遣李璠南下。时溥控制徐、泗通道，拒绝借道，李璠在泗州遇袭而返。朝廷的任命给了官职依据，但能否进镇仍取决于渡口、兵力和当地控制者。"),
        ("退走的蔡军是否仍有战力", "孙儒随秦宗衡渡淮，从蔡州军中分出一支，次年夺扬州。另一方面，朱全忠在文德年间继续讨秦宗权，并分兵介入河阳。各地战争相互牵制，并不随汴州获胜同时结束。"),
    ]),
    ("sun", "孙偓墓志里的两川奉使与山陵财用", "官员家属留下的行事记载", "sun_epitaph city old", [xi, zhao, chen, jian], [
        ("墓志是谁编写的", "《故宫学刊》刊布这方青石墓志，志末署孙偓之子孙璨书。志文追记父亲在唐末的官职和差遣。它给出传世编年未展开的个人履历，也体现家人纪念亡者的立场。"),
        ("两川争斗为什么影响关中", "墓志将西川战乱与贡输断绝相连，记载僖宗准备返京时曾派孙偓出使，所得物资供山陵与昭宗郊礼之用。《资治通鉴》至文德元年仍记两川交战、贡赋中断。两条材料说明朝廷需要争取西南财赋，但贡道开通的持续时间无法由墓志确定。"),
        ("能否用墓志核算山陵开销", "孙偓墓志突出使者功劳，未列各州贡物明细、入库簿或靖陵支出总额。可以用来找出经办人及钱粮去向的线索，具体送达和支用还有赖于独立账册或诏令。"),
    ]),
    ("jade", "靖陵出土的哀册玉残片", "唐僖宗葬制与陵墓发掘证据", "jing county register old new", [xi, zhao], [
        ("官书记载葬在何处", "《旧唐书》僖宗本纪记文德元年十二月下葬，《新唐书》则系于十月辛卯。两书都记葬靖陵。《乾县志》将陵址对应到乾县南陵村一带。陵名可由本纪与地方调查核对，下葬月份仍须注明据哪部史书。"),
        ("玉残片与石函说明什么", "靖陵遭过盗扰，1995年经批准发掘。陕西省志记录墓道、甬道与墓室，还列石函、玉佩和哀册玉残片等。哀册属于葬礼中记录哀悼文字的册书，刻在玉上入葬。留存残片可与本纪和陵址资料对读。"),
        ("发掘所见能还原整套葬礼吗", "目前可以辨认残存的葬用材料及部分地宫结构。盗扰使原始出土组合和完整册文有缺，不宜由若干残件还原全套礼仪，或把省志列出的器物种类都当作完整套件。"),
    ]),
    ("southeast", "泉州、越州与润州怎样换帅", "地方军争、荐官与居民复业", "xingyuan city old min wuyue", ["fd_wy_qianliu", "fd_min_shenzhi"], [
        ("王潮得到泉州后如何处置户口", "王潮与弟王审知随军由淮西入闽，光启二年王潮攻取泉州。福建观察使陈岩表荐王潮为泉州刺史。编年在夺城后记招纳流散居民和调匀赋役，《新五代史》追述地方耆老曾请求留军。两书都保留地方势力与州职的联系，对居民各家负担则没有明细。"),
        ("越州与杭州何时换人", "董昌由杭州向越州推进，先由钱镠领兵。编年把攻克越州明确列在光启二年十一月，董昌和钱镠于次年获授浙东观察使、杭州刺史。战事、实际分守和朝廷任命有几次先后步骤。"),
        ("润州的军饷怎样引起反弹", "周宝在润州给亲军加倍发放口粮，又大修外城和住宅。编年将普通镇军的不满、劳役以及夜袭节度使府相连。周宝走常州后，钱镠后来迎他到杭州。此时两浙军队的变化可与广陵动乱参读，三座城市并未由某一支军直接同时夺取。"),
    ]),
]
for name, title, subtitle, refs, people, sections in readings:
    put("objects", key("obj_" + name), title=title, subtitle=subtitle,
        symbol="text.book.closed" if name != "jade" else "doc.text",
        body="\n\n".join(part for section in sections for part in section), note="",
        people=people, sources=keys(refs), dynasties=["tang"], hasReadingSections=True,
        isTopic=name != "jade")

for name in ("capital", "city_siege", "death", "offices", "salt", "sha", "shu", "guards", "printing"):
    tables["objects"]["v305_obj_" + name]["isTopic"] = True

# A civil-year suffix is present when the record can be placed within one civil year.
events = [
    ("baoji", 886, "光启二年正月8日", "政治", "僖宗夜离凤翔赴宝鸡",
     "光启二年正月戊子，田令孜夜奉车驾往宝鸡。杜让能随后追至，朝廷又遣孔纬召百官。", "这次离开凤翔在前一岁末退出长安之后，行在朝臣分批会合。", "xingyuan old", [tian, neng], "road"),
    ("sanguan", 886, "光启二年正月（编年）", "军事", "朱玫追至散关，车驾改道南行",
     "朱玫自凤翔追逼，守备军一度溃退。石君涉截断山南险要，车驾绕道。王建、晋晖等随军护送。", "散关与栈道直接牵动多支军队，也影响百官、物资与文书往来。", "xingyuan old", [mei, jian, tian], "road shu"),
    ("lost_tablets", 886, "光启二年正月（编年）", "文化", "太庙神主在鄠县路上失散",
     "编年记宗正奉太庙神主至鄠，遭盗而失。同一段还记朝士追车驾时被兵掠去衣装。", "次年修奉太庙时，礼院报告的损失范围更广，可与此番路劫参读。", "xingyuan old", [neng], "temple road"),
    ("yun_caught", 886, "光启二年正月（编年）", "政治", "襄王李熅在遵涂驿落入朱玫军中",
     "编年记李熅有疾，在遵涂驿未能跟上僖宗，朱玫得之并带回凤翔。", "此时李熅仍为嗣襄王，四月被推监国是后续事件。", "xingyuan old", [yun, mei], "jianzheng road"),
    ("xingyuan_arrival", 886, "光启二年三月17日", "政治", "僖宗到兴元，孔纬和杜让能入相",
     "僖宗三月丙申到兴元。两日后朝廷以孔纬、杜让能同平章事，重组行在中枢。", "同月山南有继续守路和修栈道的军政安排，抵达兴元后仍有补给问题。", "xingyuan old", [neng, gong], "road courtfinance"),
    ("grain_order", 886, "光启二年三月（编年）", "经济", "兴元诏调河中谷十五万斛，王重荣拒绝",
     "僖宗给王重荣加应接粮料使，命调其辖区所储谷物十五万斛。王重荣以上书仍未处置田令孜为由拒绝。", "调拨额度和实际入仓数量有别。现存编年明确记载当时没有奉诏。", "xingyuan old", [rong, tian], "courtfinance"),
    ("repair_road", 886, "光启二年三月（编年）", "军事", "三泉与黑水分兵屯驻，修栈道",
     "王建所部戍三泉，晋晖、张造等屯黑水并修栈道，王建同时遥领壁州刺史。", "驻兵、修路和遥领州职同时安排，编年分别记下其地点和差遣。", "xingyuan old", [jian, tian], "road shu"),
    ("east_sichuan", 886, "光启二年三月（编年）", "军事", "东川高仁厚遭西川军攻杀",
     "陈敬瑄疑高仁厚，先击败由遂州方向攻来的郑君立，又调维、茂方面兵攻击高仁厚。", "曾为西川通峡路的高仁厚此时已镇东川。两川军镇之间的矛盾在王建进成都前已经显露。", "xingyuan old", [chen, "t_gaorenhou"], "shu @v305_obj_shu"),
    ("regency", 886, "光启二年四月3日", "政治", "朱玫迫凤翔朝官奉李熅监国",
     "四月壬子，朱玫等逼朝官奉李熅权监军国事。编年随后另记受册、移入长安并派使诸道。", "册立监国先于建贞改元；改元月份在编年与旧纪中有异。", "xingyuan old", [mei, yun], "jianzheng"),
    ("tian_replaced", 886, "光启二年春（记载有异）", "政治", "杨复恭接禁军，田令孜往西川",
     "旧纪系于二月，编年在四月段记田令孜荐杨复恭接掌禁军、自往西川依陈敬瑄。", "田令孜离开行在后仍在西川有势力。朝廷翌年再下贬流诏书。", "xingyuan old", [gong, tian, chen], "road shu courtfinance"),
    ("dual_tax", 886, "光启二年五月（编年）", "经济", "长安与兴元分收贡赋",
     "李熅一方授郑昌图、裴澈财计职，又遥授高骈江淮盐铁转运等职。兴元从官和卫士则因贡赋多送长安而乏食。", "官号和财赋的去向都有政治意义。哪一镇实际履职和送了多少，仍须逐项查证。", "xingyuan old", [yun, gao, gong], "courtfinance jianzheng"),
    ("silk", 886, "光启二年五月（编年）", "经济", "刘崇望出使河中，王重荣献绢",
     "杜让能建议利用河中与杨复光兄弟的旧交。刘崇望传诏后，编年记王重荣献绢十万匹、请讨朱玫。", "献绢见于贡奉记事，与数月前拒调军谷是两条不同记录。", "xingyuan old", [rong, gong, neng], "courtfinance"),
    ("letter", 886, "光启二年五月戊戌（编年）", "政治", "李克用拒接襄王诏书",
     "李熅使者到晋阳时带去僖宗已崩的说法。编年载李克用听从盖寓建议，焚诏书、拘使者，转而号召诸镇讨朱玫。", "兴元此后收到李克用的上表，山南从官对河东去向的疑惧才有所缓解。", "xingyuan old", [yun, mei, ke], "jianzheng courtfinance"),
    ("joint", 886, "光启二年六月（编年）", "军事", "兴元命杨守亮出金州，联河中和河东",
     "朝廷以杨守亮为金商节度、京畿制置使，从金州出兵，并商请王重荣、李克用协同。", "此前争盐的双方关系再次改组，接下来围绕兴州、凤州和大唐峰多次交兵。", "xingyuan old", [gong, rong, ke, mei], "road courtfinance"),
    ("xuzhou_cai", 886, "光启二年七月（编年）", "军事", "秦宗权攻陷许州，鹿晏弘败亡",
     "已据蔡州的秦宗权进攻许州，攻破州城并杀鹿晏弘。", "早年与王建同出忠武八都的鹿晏弘由兴元辗转至许州，这条线在蔡军扩张中终止。", "xingyuan old", [qin, jian], "caizhou @v305_obj_guards"),
    ("quanzhou", 886, "光启二年八月段（编年）", "社会", "王潮据泉州后招集离散居民",
     "王潮夺泉州，向福建观察使陈岩纳款，陈岩为他请授泉州刺史。编年另记王潮招怀离散、调匀赋役。", "泉州的地方恢复与军政归属相连，早于王氏取得福州，也早于闽国建立。", "xingyuan min", [], "southeast"),
    ("datan", 886, "光启二年九月（编年）", "军事", "保銮军守大唐峰，兴元一方复取兴州",
     "朱玫部攻大唐峰遭李鋋等击退，满存又击败邠军并夺回兴州。", "朱玫虽驻长安，仍未切断兴元与其东北方向据点的联系。", "xingyuan old", [mao, mei], "road reckoning"),
    ("jianzheng_date", 886, "光启二年（五月或十月）", "文化", "李熅称帝改元建贞，史书记月不同",
     "《旧唐书》僖宗本纪将建贞改元记在五月庚辰，《资治通鉴》则记于冬十月。", "四月监国有两书互证，正式称帝与改元的月份仍保留异说。", "xingyuan old", [yun, mei], "jianzheng"),
    ("yuezhou", 886, "光启二年十一月丙戌（编年）", "军事", "钱镠攻下越州，刘汉宏走台州",
     "董昌命钱镠进攻浙东。钱镠所部越曹娥一带后进据越州，刘汉宏南走台州。", "随后董昌徙越州，以钱镠知杭州事。次年正式任命与实际占领的日期不同。", "xingyuan old wuyue", ["fd_wy_qianliu"], "southeast"),
    ("reversal", 887, "光启二年十二月（甲寅或辛酉）", "军事", "王行瑜自凤州回长安，杀朱玫",
     "编年把王行瑜返京、杀朱玫记在甲寅，旧纪作辛酉。两日均属光启二年腊月，公历在887年1月。", "朱玫所部瓦解。襄王赴河中、行在议礼和次年处置朝官还有后续。", "xingyuan old calendar", [mei, yun, gong], "reckoning jianzheng"),
    ("winter_civilians", 887, "光启二年十二月（朱玫败亡时）", "社会", "长安遭冬日劫掠，居民受冻",
     "王行瑜所部入长安后，编年与旧纪均写军队劫掠，许多居民在严寒中无衣御寒。", "这次灾害接在前两年修葺恢复之后。两书没有提供可核的家庭名单或总人数。", "xingyuan old calendar", [mei, yun], "reckoning @v305_obj_capital"),
    ("yun_death", 887, "光启二年十二月（朱玫败亡后）", "政治", "李熅脱离长安，死于河中",
     "朱玫被杀后，裴澈、郑昌图等奉李熅赴河中。王重荣佯称迎接，拘而杀之，并向兴元送其首级。", "李熅本人的处置与后来对各朝官的追究各有决定。", "xingyuan old calendar", [yun, rong, mei], "reckoning jianzheng"),
    ("yun_ritual", 887, "光启二年十二月（崩解后）", "文化", "殷盈孙议罢襄王献首贺礼",
     "刑部拟在兴元城南门献李熅首称贺。殷盈孙援宗室礼法反对，朝廷采纳，待朱玫首级送到后另行贺礼。", "两案在礼仪上分别处置，宗室身份改变了同为败亡者的礼遇。", "xingyuan old calendar", [yun, mei, rong], "reckoning temple"),
    ("new_commands", 887, "光启三年正月", "政治", "王行瑜领静难，李茂贞领武定",
     "朱玫政权败亡后，朝廷授王行瑜静难节度，李茂贞领武定，又调整山南西道及东川节帅。", "李茂贞此时尚未领凤翔，转任在陇州战事结束之后。", "xingyuan old", [mao, gong], "reckoning temple"),
    ("court_trials", 887, "光启三年三月（编年）", "政治", "朝廷处置襄王旧臣，杜让能争取宽免",
     "朝廷处置萧遘、裴澈、郑昌图。编年记法司拟严惩受李熅官号者，杜让能力争，许多人得免。", "关于萧遘死在永乐还是岐山，各书记载不同；严惩主要官员并未扩大到全部授官者。", "xingyuan old", [yun, neng], "reckoning"),
    ("fengxiang_sojourn", 887, "光启三年三月10日", "政治", "僖宗抵凤翔后暂驻",
     "三月甲申，兴元行驾到凤翔。李昌符以宫室尚未修复为由，请先驻凤翔。", "这次行程只到凤翔，次年才复入长安。", "xingyuan old", [mao], "temple succession"),
    ("runzhou_mutiny", 887, "光启三年二月或三月", "社会", "润州兵变逐周宝，薛朗被推留后",
     "编年载镇海军不满亲军厚给和工程劳役，刘浩等攻府，周宝走常州。旧纪记在二月，编年系三月。", "军中给养分配、筑城服役和继任争夺共同塑造浙西局势。", "xingyuan old wuyue", ["fd_wy_qianliu"], "southeast yangzhou"),
    ("gaoyou", 887, "光启三年四月2日（编年）", "军事", "毕师铎从高邮起兵，讨吕用之",
     "高骈派毕师铎驻高邮防蔡军。毕师铎因忧惧吕用之而与郑汉章等联兵，乙巳被推为行营使。", "军队原本对外设防，因军府内争转而向广陵进攻。", "city old", [duo, gao, yan], "yangzhou"),
    ("warehouses", 887, "光启三年四月（编年）", "经济", "宣州援军在广陵城内分守仓库",
     "毕师铎入城后，其援军秦稠部先分守官宅和仓库。府内另有建筑、积储受焚掠。", "仓库先受军事控制，城内交易与粮食供给随之受战事限制。", "city old", [duo, yan, gao], "yangzhou"),
    ("bian_win", 887, "光启三年五月壬午（旧纪）", "军事", "汴、郓、兖诸军在边孝村击退蔡军",
     "秦宗权亲率兵来应秦贤。旧纪记宣武、天平、泰宁军并进，在边孝村击败蔡军，秦宗权退走。", "恢复若干州城后，蔡军仍有力量遣兵渡淮，汴州战果与淮南并非同一战局。", "city old", [qin, wen], "caizhou"),
    ("temple_plan", 887, "光启三年六月14日（旧纪）", "文化", "礼院请修太庙，拟暂借少府监厅",
     "旧纪记六月丙辰太常礼院奏报神主与诸庙毁失，郑延昌请用少府监大厅扩为十一间权供祭祀。", "这是财政困难之下的礼仪和营建方案，旧纪未在这条记事中给出竣工日。", "old xingyuan", [xi], "temple"),
    ("fengxiang_battle", 887, "光启三年六月（旧纪）", "军事", "凤翔军争道后交战，李昌符退入陇州",
     "杨守立与李昌符所部争道，交涉未止，随即在城中交兵。李昌符败走，朝廷遣李茂贞攻陇州。", "临时驻地的通行和警卫争端演变为军镇更替。", "city old", [mao, gong], "temple"),
    ("longzhou", 887, "光启三年七月或八月", "政治", "陇州易手后，李茂贞接掌凤翔",
     "陇州刺史以城降李茂贞，李昌符被杀。旧纪把陇州消息系在七月，编年在八月记奏报与授节。", "进兵、充任节度使和先前领武定军各有时间。", "city old", [mao], "temple"),
    ("grain_market", 887, "光启三年八月（编年）", "经济", "广陵居民携丝织品和金玉出城换粮",
     "编年举犀带换米、锦衾换糠的交易为例，买卖发生在广陵人与张雄军之间。", "外营成交的个案能说明粮食短缺，无法据此计算全城长期价格。", "city old", [duo, yan, xingmi], "yangzhou"),
    ("gao_killed", 887, "光启三年九月4日（编年）", "政治", "秦彦命部将杀被囚的高骈",
     "围城数战失利后，编年载秦彦命刘匡时杀高骈及部分亲族。旧纪概括为高骈被牙将毕师铎所杀。", "毕师铎先参与囚禁高骈，秦彦后来主持广陵军府。责任叙述应注明所据。", "city old", [gao, yan, duo, xingmi], "yangzhou"),
    ("relief", 887, "光启三年十月或十一月", "社会", "杨行密入广陵，运西寨米赈济",
     "编年在十月记秦彦、毕师铎出城，杨行密入城后运西寨米救济。旧纪在十一月段记溃围。", "赈给发生在围城和饥荒之后。蔡军继续逼近，城市未能长期安定。", "city old", [xingmi, yan, duo], "yangzhou"),
    ("hailing", 887, "光启三年十一月（编年）", "社会", "海陵兵民被令迁往广陵",
     "孙儒攻高邮后，杨行密担心海陵难守，下令辖兵和民户迁往府城，违命者受严厉威胁。", "编年记许多家庭弃产并携老幼迁移，具体户数缺少同代户籍核验。", "city old", [xingmi, ru], "yangzhou"),
    ("passage", 887, "光启三年闰月（编年）", "军事", "时溥拒借道，李璠赴淮南受阻",
     "唐廷命朱全忠兼领淮南，朱遣李璠入镇。时溥拒绝借道，派兵在泗州袭击李璠。", "朝廷任命未转换成对扬州的实际管理，徐、汴之间因此生怨。", "city old", [shi, wen, xingmi], "caizhou yangzhou"),
    ("lutou", 887, "光启三年岁末（史书系月有异）", "军事", "王建破鹿头关，与东川军攻成都",
     "陈敬瑄先借田令孜招王建，后遣人阻于鹿头关。王建破关进兵，得到东川方面接应，攻成都不克，退驻汉州。", "随后朝廷试图调停，两川交战延续到昭宗即位后。", "city old", [jian, chen, tian], "shu sun"),
    ("sun_break", 888, "文德元年正月甲寅（编年）", "军事", "孙儒杀秦彦、毕师铎等",
     "逃出广陵的秦彦、毕师铎等先入蔡军。孙儒接掌蔡军的一部，次年正月将几人杀死。", "淮南局势由高骈部将内斗转为孙儒与杨行密争城。", "city old", [yan, duo, ru], "yangzhou caizhou"),
    ("wende", 888, "文德元年二月（记载有异）", "文化", "僖宗再入长安，颁赦改元文德",
     "编年在二月己丑记返抵长安、庚寅赦改元；僖宗旧纪将改元系戊子。", "888年还京和885年的还京大赦相隔近三年，传统纪年也随之再次更换。", "city old", [neng, gong], "succession temple"),
    ("crown", 888, "文德元年三月6—7日（异记）", "政治", "寿王李杰受立为皇太弟",
     "《旧唐书》昭宗纪记三月六日宣诏立皇太弟，编年作相应的壬寅；僖宗旧纪系立太弟于次日癸卯。", "群臣曾倾向吉王。杨复恭主张立寿王；监国命令的日期应保留异记。", "city old successor", [zhao, bao, gong], "succession"),
    ("death", 888, "文德元年三月7日", "政治", "僖宗崩，韦昭度摄冢宰",
     "三月癸卯僖宗去世，旧纪称武德殿，编年作灵符殿，并记韦昭度摄冢宰。", "二书所系日期相合，殿名不同。继承人正式即位另见昭宗本纪。", "city old successor", [zhao, gong], "succession jade"),
    ("enthronement", 888, "文德元年三月8—9日（异记）", "政治", "寿王在柩前即位，是为唐昭宗",
     "《旧唐书》昭宗本纪记三月八日柩前即位，随后己丑见群臣并听政。《新唐书》记即位日为乙巳，即三月九日。", "监国、即位、开始听政有各自记载，仍沿用文德年号。", "city successor new", [zhao, bao, gong], "succession"),
    ("yangzhou_falls", 888, "文德元年四月1日或15日", "军事", "孙儒攻入扬州，杨行密退走",
     "编年及昭宗旧纪在四月壬午记孙儒取扬州，《新唐书》作戊辰。编年记杨行密退向庐州；昭宗旧纪概括为退据宣州。", "从首次撤退到再立据点仍有后续过程，不能把两个地点理解成同一天。", "city successor new", [ru, xingmi], "yangzhou caizhou"),
    ("two_sichuans", 888, "文德元年五月段（编年）", "经济", "两川争战之际贡赋中断",
     "编年记王建与陈敬瑄相攻，贡赋中断。孙偓墓志也把奉使两川与山陵、郊祀财用联系起来。", "墓志记录了经办者家人对差遣的叙述，用以补充编年；各次调拨数量仍待簿书佐证。", "city sun_epitaph successor", [jian, chen, tian], "shu sun jade"),
    ("burial", 888, "文德元年（十月或十二月）", "文化", "僖宗葬靖陵，下葬月次有异记",
     "《新唐书》记文德元年十月辛卯安葬，《旧唐书》记其年十二月。两书的陵名均为靖陵。", "这里按文德元年归列，古代年末可能跨到下一公历年。陵址与发掘遗存可另据陕西地方志核验。", "new old jing county register", [xi, zhao], "jade sun"),
]
# Describe the role in the specific event rather than displaying a generic person tag.
event_roles = {
    "baoji": {tian: "夜奉车驾出城", neng: "追至宝鸡"},
    "sanguan": {mei: "领兵追驾", jian: "率军护送", tian: "随车驾入散关"},
    "lost_tablets": {neng: "随驾官员"},
    "yun_caught": {yun: "留在驿站", mei: "带襄王返凤翔"},
    "xingyuan_arrival": {neng: "抵兴元后拜相", gong: "行在枢密使"},
    "grain_order": {rong: "拒绝调谷", tian: "河中要求处置"},
    "repair_road": {jian: "戍三泉、遥领壁州", tian: "原领从驾军"},
    "east_sichuan": {chen: "遣西川军进攻", "t_gaorenhou": "东川节帅"},
    "regency": {mei: "推襄王监国", yun: "受册监国"},
    "tian_replaced": {gong: "接掌神策军", tian: "赴西川任监军", chen: "接纳田令孜"},
    "dual_tax": {yun: "长安封授诸职", gao: "受江淮盐铁差遣", gong: "随兴元朝廷"},
    "silk": {rong: "献绢并请讨朱玫", gong: "托使者转达意向", neng: "建议遣使"},
    "letter": {yun: "向河东派使", mei: "另致书河东", ke: "拒受建贞一方诏命"},
    "joint": {gong: "参与行在谋划", rong: "联兵讨朱玫", ke: "上表请协力", mei: "邠州方面主帅"},
    "xuzhou_cai": {qin: "进军许州", jian: "鹿晏弘旧同僚"},
    "datan": {mao: "领兵拒邠州军", mei: "发部将进攻"},
    "jianzheng_date": {yun: "改元建贞", mei: "拥立并掌兵"},
    "yuezhou": {"fd_wy_qianliu": "领兵攻越州"},
    "reversal": {mei: "被部将所杀", yun: "随后离开长安", gong: "从兴元招谕"},
    "winter_civilians": {mei: "时为长安实际掌兵者", yun: "事后出奔河中"},
    "yun_death": {yun: "死于河中", rong: "拘执襄王", mei: "此前被部将所杀"},
    "yun_ritual": {yun: "宗室礼议所涉", mei: "贺礼另择其报捷时行", rong: "派使赴兴元"},
    "new_commands": {mao: "改领武定", gong: "行在禁军首脑"},
    "court_trials": {yun: "旧部受审", neng: "争取宽免"},
    "fengxiang_sojourn": {mao: "时领武定"},
    "runzhou_mutiny": {"fd_wy_qianliu": "后来接纳周宝"},
    "gaoyou": {duo: "屯高邮并起兵", gao: "遣兵防守", yan: "后来由宣州来援"},
    "warehouses": {duo: "接管城防", yan: "宣州援军主帅", gao: "在广陵受拘"},
    "bian_win": {qin: "来援秦贤", wen: "联合郓、兖军"},
    "fengxiang_battle": {mao: "奉命攻陇州", gong: "时主行在禁军"},
    "longzhou": {mao: "受降并领凤翔"},
    "grain_market": {duo: "广陵守军将领", yan: "城内军府主帅", xingmi: "在城外围攻"},
    "gao_killed": {gao: "死于囚禁期间", yan: "编年记其下令", duo: "此前拘押高骈", xingmi: "闻讯后为高骈举哀"},
    "relief": {xingmi: "入广陵并赈粮", yan: "退离广陵", duo: "随秦彦退兵"},
    "hailing": {xingmi: "下令迁海陵兵民", ru: "攻高邮"},
    "passage": {shi: "拒绝借道", wen: "遣李璠进镇", xingmi: "仍据扬州"},
    "lutou": {jian: "破关西进", chen: "拒其入西川", tian: "先致书召入"},
    "sun_break": {yan: "在蔡军营中遇害", duo: "被孙儒处死", ru: "处置秦、毕部众"},
    "wende": {neng: "随行在返京", gong: "返京后进封"},
    "crown": {zhao: "受立皇太弟", bao: "群臣属望的人选", gong: "请立寿王"},
    "death": {zhao: "继承人", gong: "刚参与立储"},
    "enthronement": {zhao: "在柩前即位", bao: "较年长的皇弟", gong: "支持寿王即位"},
    "yangzhou_falls": {ru: "攻据扬州", xingmi: "退出扬州"},
    "two_sichuans": {jian: "与西川交战", chen: "扼守西川", tian: "依陈敬瑄留成都"},
    "burial": {xi: "靖陵墓主"},
}

xi_context = tables["reignContexts"][xi]
zhao_context = tables["reignContexts"][zhao]
for name, year, date, category, title, body, impact, refs, people, related in events:
    context = zhao_context if name in {"enthronement", "yangzhou_falls", "two_sichuans", "burial"} else xi_context
    people = list(dict.fromkeys([context["person"], *people]))
    entry = put("events", key(name), kind="历史事件", year=f"{date}（{year}）", sortYear=year,
                category=category, title=title, body=body, impact=impact, people=people,
                peopleRoles={context["person"]: "在位皇帝", **event_roles.get(name, {})},
                sources=keys(refs),
                objects=[key(item if item.startswith("@") else "obj_" + item) for item in related.split()])
    if date.startswith("光启二年十二月"):
        entry["lunarYear"] = 886
    extend(context, "events", [entry["id"]])
    if name in {"crown", "death", "enthronement", "burial"}:
        extend(xi_context, "events", [entry["id"]])
        extend(zhao_context, "events", [entry["id"]])

biographies = {
    mei: ("朱玫为何由勤王转向另立", [
        ("沙苑败退后的选择", "光启元年岁末，朱玫同禁军、凤翔军在沙苑对河中和河东作战，兵败后退回地方。新年里王重荣、李克用谴责田令孜，凤翔和静难方面也改与两镇往还。朱玫曾为朝廷出兵，后又反对田令孜随驾，其立场在这一节内多次变化。", "xingyuan old calendar", "@v305_sha_salt baoji", [tian, rong, ke]),
        ("萧遘召军时的任务", "萧遘在凤翔闻车驾夜出，传召朱玫前来迎驾。朱玫抵达后进兵宝鸡、散关，山南道路又被截断。编年叙事中，萧遘后来拒绝参与废立，说迎还僖宗才是本意。两阶段可以从行动先后分辨，人物对白仍须按编年叙述理解。", "xingyuan old", "sanguan yun_caught", [xi, tian, yun]),
        ("立襄王以后如何掌管赋税", "朱玫迫从官在凤翔奉李熅监国，随即入长安，并自领不同军政职务。编年载他掌盐铁、转运，令裴澈、郑昌图分理度支、户部。两京政令并行时，实际由谁支取贡赋比官署是否有同样官名更重要。", "xingyuan old", "regency dual_tax jianzheng_date", [yun, gao, gong]),
        ("兴元怎样瓦解旧盟友", "王重荣原与诸军同声反对田令孜，此时因使者往来转为支持兴元。李克用也拒绝李熅方面诏命。朱玫遣王行瑜攻山南，其部在凤州和大唐峰一带与兴元军交锋，并未俘获僖宗，北方的支持也日渐不足。", "xingyuan old", "silk letter datan", [rong, ke, gong]),
        ("败亡为何留下两条日次", "王行瑜在兴元招诱与军中疑惧之下折返，返京杀朱玫。《资治通鉴》系甲寅，《旧唐书》系辛酉，均在公历887年1月。京师遭纵兵劫掠；僖宗次年春才到凤翔，再下一年回京，朱玫被杀并未立即恢复京师日常。", "xingyuan old calendar", "reversal winter_civilians fengxiang_sojourn", [yun, rong, xi]),
    ]),
    yun: ("李熅从驿站到建贞朝廷", [
        ("出现在遵涂驿的嗣襄王", "编年称李熅出自肃宗一系。僖宗奔兴元时，李熅因病未能连续赶路，在遵涂驿落入朱玫军中。作为已承袭王号的宗室，他可以被推到名位中心；从这里开始，他身边的军队和官署已由朱玫方面决定。", "xingyuan old", "yun_caught sanguan", [xi, mei]),
        ("监国和称帝有哪些证据", "两书均把凤翔监国系于四月壬子，编年另记受册入长安。接着以建贞纪年的正式称帝，《旧唐书》放在五月庚辰，《资治通鉴》放在冬十月。这个分歧关系到如何阅读诏书，不能用四月受册覆盖。", "xingyuan old", "regency jianzheng_date", [mei, xi]),
        ("诏使怎样争取军镇", "朱玫方面将盐铁、转运等官号授给高骈等节帅，还派使者去河北、江淮。传给李克用的诏书称僖宗已死，兴元政务记录与此相反。李克用拒诏，诸将也没有因为授职便全数归附。", "xingyuan old", "dual_tax letter", [gao, ke, gong]),
        ("在河中为何未获迎奉", "王行瑜杀朱玫后，李熅与官员出长安投河中。王重荣先答应迎奉，接着拘而杀之。生前长安曾向河中授命，如今河中转而向兴元报功。军事归属已经易势，单看前一纸官命无法解释最终结局。", "xingyuan old calendar", "silk yun_death reversal", [rong, mei, gong]),
        ("死后为什么另议宗室礼", "太常博士殷盈孙援宗室礼法请求罢去献首庆贺之礼，令当地收葬。朝廷采纳意见，改待朱玫首至再贺。次年处理萧遘等人以及受职朝士，是另一项司法程序。礼院奏文用词可见兴元方面的政治评价。", "xingyuan old", "yun_ritual court_trials", [xi, neng, mei]),
    ]),
    gong: ("杨复恭怎样在兴元接掌禁军", [
        ("前任发布的命令还有效吗", "僖宗去凤翔后，杨复恭重新知枢密事。田令孜又奉车驾赴山南，并因列镇抵触退出禁军中枢。两部书对交接月份不同，田令孜举荐杨复恭和赴西川依陈敬瑄的方向一致。", "xingyuan old", "baoji tian_replaced", [tian, xi, chen]),
        ("河中旧交怎样转化为支持", "杜让能提出利用杨复光与王重荣合兵讨黄巢的旧交，令使者宣谕，也转达杨复恭意思。《新唐书》称杨复恭是杨复光从兄；编年在奏对中略称兄。由河中拒调谷到报献绢、出兵，仍分属几件事。", "xingyuan old yang_bio", "grain_order silk joint", [neng, rong, "t_yangfuguang"]),
        ("朝廷如何争取王行瑜", "杨复恭传出可凭朱玫首级受静难节度的招谕。王行瑜在凤州一带失利后回军长安并杀朱玫，次年朝廷正式承认其差遣。招降、获得首级以及授予节度属于三个连续动作。", "xingyuan old", "reversal new_commands", [mei, yun, xi]),
        ("寿王由何处进入中枢", "僖宗病重，群臣对吉王有期待，杨复恭独请寿王监国。编年载右军中尉刘季述遣兵由六王宅迎寿王，朝臣随后赴少阳院见之。可由这些地点看见禁军在执行诏命和宫内交接中的角色。", "city old successor", "crown death enthronement", [xi, zhao, bao]),
        ("同一官职的人事并非一条直线", "光启年间杨复恭起复掌密命，随后接禁军，并安排旧部外任及从驾将领的差遣。田令孜此后仍在西川活动；王建由禁军转到州镇也没有离开地方政局。中枢更换主事者后，旧有人事联系仍继续影响决策。", "xingyuan city yang_bio", "tian_replaced repair_road lutou", [tian, jian, mao]),
    ]),
    neng: ("杜让能在兴元如何维持朝廷运转", [
        ("为何能在宝鸡先见到僖宗", "杜让能原是翰林学士承旨，夜间在禁中值守，听说田令孜出城，赶到宝鸡。编年和本传都叙其步行与途中得马。萧遘等多未同行，孔纬后奉命回召，这一差别改变了兴元行在最早能联系哪些官员。", "xingyuan old du_bio", "baoji xingyuan_arrival", [xi, tian]),
        ("入相以后面对怎样的粮荒", "到达兴元后，杜让能和孔纬拜相。部分地方贡赋改送长安，兴元的从官和卫士乏食。朝廷试调河中军谷遭拒，杜让能转而建议派使劝说，利用杨复光参与收复长安时形成的关系。", "xingyuan old", "grain_order dual_tax silk", [gong, rong, xi]),
        ("河中转向时有哪些可证结果", "刘崇望将诏命和杨复恭意见带到河中。编年记王重荣后来献绢、请讨朱玫，同年的联合出兵命令又有杨守亮与河东的安排。杜让能是建言者，具体馈送与调兵另有分工。", "xingyuan old du_bio", "silk joint letter", [gong, rong, ke]),
        ("长安旧官怎样区分处置", "李熅败亡，朝中讨论受过建贞官命者是否同罪。杜让能力争，使大批人员获免。萧遘、裴澈、郑昌图等主要人物仍被处决，萧遘被处死的地点也有本纪与编年异文，不能把所有案件视作一案。", "xingyuan old du_bio", "court_trials yun_death", [yun, mei, xi]),
        ("接下来的朝廷为何仍很脆弱", "僖宗在凤翔停驻时已有修复太庙与临时厅舍的议论，次年返京后又因病匆促更易君主。杜让能从兴元入相到昭宗初继续任事，其后与李茂贞的关系需放在新一阶段的关中军争中理解。", "old city successor du_bio", "fengxiang_sojourn temple_plan crown", [mao, zhao, xi]),
    ]),
    mao: ("李茂贞怎样从护驾军将进入凤翔", [
        ("宋文通与李茂贞是不是一人", "编年在光启二年记李茂贞原姓宋名文通，因军功受赐姓名。他出现在僖宗扈从各军之中。赐名和地方军职分别有诏命，姓名首字与帝室相同也不表明他出自唐宗室。", "xingyuan old", "sanguan datan", [xi, gong]),
        ("大唐峰一战连着哪里", "朱玫指挥王行瑜进攻山南，兴州和凤州的通道关系到兴元安全。朝廷令李茂贞等拒敌，保銮军另有李鋋、陈佩等人。守护关口是多人多部的行动，随后取回凤州、兴州也各有军报。", "xingyuan old", "joint datan reversal", [mei, xi, gong]),
        ("先领武定，随后才领凤翔", "光启三年正月，李茂贞任武定节度，行在此时还在兴元。车驾春天到凤翔后暂留。六月杨守立、李昌符所部争道演为交战，李昌符败走陇州，朝廷命李茂贞进讨。", "xingyuan city old", "new_commands fengxiang_sojourn fengxiang_battle", [xi, gong]),
        ("何以一城投降有两个时间", "旧纪七月记陇州刺史以城降和李昌符败亡，编年在八月载奏报，随后有凤翔授节。奏到的月次和城内行动各有观察点，不宜仅因文献详略不同就任意指定某一天。", "city old", "longzhou fengxiang_battle", [xi, neng]),
        ("新任节度使面对怎样的关中", "李茂贞在凤翔掌军时，僖宗尚未正式回长安，宗庙和宫室的重建仍受国力制约。待888年僖宗去世，昭宗继位。李茂贞由护送朝廷的军将握有京西重镇，双方关系在新君朝有进一步发展。", "city old successor", "temple_plan wende enthronement", [xi, zhao, neng]),
    ]),
    duo: ("毕师铎从高邮起兵到广陵失守", [
        ("原先为何出驻高邮", "光启三年高骈闻蔡军可能进犯淮南，派牙将毕师铎屯高邮。编年追叙他原属黄巢军、降高骈后始终惧祸。这里的旧部身份、朝廷追讨蔡军和高骈部内部猜疑同时作用于这次差遣。", "city old", "gaoyou bian_win", [gao, qin, ru]),
        ("起兵怎样卷入当地居民", "毕师铎与郑汉章等私下结盟，在高邮被推为行营使，用反对吕用之的公开理由召军。编年记部众中另有被驱的居民。开始动员时即有军人、亲属网络和普通家庭参与，不能把围城过程只理解为几名军将间的私人争执。", "city old", "gaoyou warehouses", [gao, yan, xingmi]),
        ("秦彦为何得以接掌军府", "毕师铎进广陵后，宣州援军先分守官宅和府仓。编年保留一名劝止秦彦渡江的说客意见，担心军权交人后地方再起攻斗。毕师铎没有收回约请，转由秦彦主持，两军之间仍有各自控制的城防和粮库。", "city old", "warehouses grain_market", [yan, gao]),
        ("谁下令杀高骈", "毕师铎先囚高骈。《资治通鉴》记九月秦彦遣刘匡时杀高骈，《旧唐书》僖宗本纪概括为高骈被牙将毕师铎所杀。事件有共同时间范围，但将拘禁、出令与行刑分读，可以看清责任记录的不同细节。", "city old", "gao_killed grain_market", [gao, yan, xingmi]),
        ("出城投蔡军之后", "随着围城粮尽，毕师铎、秦彦离开广陵，随后加入秦宗衡军。孙儒杀秦宗衡自领其众，又在次年正月处死两人。围绕高骈一方的军府冲突至此结束，但杨行密和孙儒争夺扬州仍在继续。", "city old successor", "relief sun_break yangzhou_falls", [yan, ru, xingmi]),
    ]),
    yan: ("秦彦从宣州入广陵的得失", [
        ("秦彦为何来到广陵", "毕师铎从高邮进兵，争夺广陵时曾求助宣州。秦彦是宣州观察使，应其所求派兵过江。秦宗权出兵自蔡州，经另一条方向逼淮南，秦彦与秦宗权同姓而各有兵源。", "city old", "gaoyou warehouses", [duo, qin, gao]),
        ("府中仓储为何是争点", "毕师铎入广陵后，宣州军先守节度使宅及仓库。于是军府中不同将领谁发命、谁能供饷，成了形势关键。有劝说者主张仍奉高骈，终未实施。广陵随后需应对外军围攻，市面存粮继续下降。", "city old", "warehouses grain_market", [duo, gao, xingmi]),
        ("被囚的节帅如何遇害", "编年叙秦彦、毕师铎出兵多次失利，对高骈旧部在城内尚有影响心存戒惧。编年据此叙秦彦令刘匡时杀高骈和高氏亲族，旧纪更简略。旧传所见的术士、巫尼说辞只说明军府当事人的行动解释。", "city old", "gao_killed relief", [gao, duo, xingmi]),
        ("广陵何以最终弃守", "封锁中的广陵军数战不利，居民以财物换粮。编年叙城防被趁夜打开，秦彦和毕师铎从另一城门出走，杨行密入城运米急赈。旧纪对这一段的系月不同，救济与下一场军事争夺仍前后可辨。", "city old", "grain_market relief", [duo, xingmi]),
        ("借蔡军复取扬州是否成功", "秦彦出城后曾欲趋宣州，随后会合蔡军。孙儒控制这支军队后逐步夺其旧部，文德元年杀秦彦、毕师铎。孙儒稍后才逐杨行密出城，秦彦本人未能再次据有广陵。", "city old successor", "relief sun_break yangzhou_falls", [duo, ru, qin]),
    ]),
    ru: ("孙儒由蔡州军将到占据扬州", [
        ("蔡州军从哪里来", "编年将孙儒和刘建锋等放在忠武方面屯蔡州、迎敌黄巢的背景下叙述，后来这些军将归秦宗权。光启二年孙儒进郑州、河阳，各地撤退或易帅的时日不同。蔡州军事网络连接河南与江淮，不能只从扬州末期倒推。", "xingyuan city old", "xuzhou_cai bian_win", [qin, wen]),
        ("为何同秦宗衡渡淮", "杨行密入广陵后，秦宗权遣弟秦宗衡争扬州，孙儒为副。军队抵达后据城外旧寨，收取部分尚未进城的辎重。秦彦、毕师铎也投这一军，原本不同的部队和旧军府人员在此短暂合流。", "city old", "relief hailing", [qin, yan, duo]),
        ("指挥权为何不再归蔡州", "秦宗权因汴州压力召秦宗衡回蔡，孙儒拒归并杀秦宗衡，部将有的转投杨行密。各路行动因粮食和援军变化分开；他后来拥有独立军队，已不能按此前的副将身份解释每一件事。", "city old", "bian_win hailing sun_break", [qin, xingmi, wen]),
        ("高邮和海陵怎样受影响", "孙儒军缺食，遂攻高邮，编年载当地遭残杀。对面杨行密担心孙军继续趋海陵，下令兵民迁回广陵，许多家庭弃置房产。对这一过程的理解要兼顾军需、城市救济和强制迁徙。", "city old", "hailing relief", [xingmi, duo]),
        ("夺城以后谁继续从外地抵抗", "文德元年春孙儒杀秦彦、毕师铎，四月袭取扬州。杨行密撤离，编年记先退向庐州。其后杨在其他州重建兵力，淮南统治仍摇摆；孙儒获胜的时间可以校核，地方安定则还要看后续战争。", "city successor", "sun_break yangzhou_falls", [xingmi, yan, duo]),
    ]),
}

put("sources", key("yang_bio"), title="《新唐书》卷二百零八·杨复恭", url="https://zh.wikisource.org/zh-hans/新唐書/卷208",
    note="记杨复恭与杨复光亲属关系、兴元再任枢密及昭宗初年宫廷交接。")
put("sources", key("du_bio"), title="《新唐书》卷九十六·杜让能", url="https://zh.wikisource.org/zh-hans/新唐書/卷096",
    note="记追随车驾、兴元拜相、建议招安河中与追究受职者时的劝救。")

put("sources", key("mao_bio"), title="《旧五代史》卷一百三十二·李茂贞",
    url="https://zh.wikisource.org/zh-hans/舊五代史_(四庫全書本)/卷132",
    note="述早年奉天博野军、郑畋凤翔抗齐和后来的岐镇。个别年号安排应与唐纪参校。")

for name, title, url, note in [
    ("min", "《新五代史》卷六十八·王审知", "https://zh.wikisource.org/wiki/新五代史/卷68", "追记王潮兄弟南迁、攻取泉州并受陈岩表荐。"),
    ("wuyue", "《新五代史》卷六十七·钱镠", "https://zh.wikisource.org/wiki/新五代史/卷67", "追记杭州与越州之争、润州兵变及钱镠接周宝入杭州。"),
]:
    put("sources", key(name), title=title, url=url, note=note)

more_chapters = {
    mei: [
        ("地方军队为何能号令京官", "静难军有本镇的兵马和供给，又可藉找到宗室来要求朝臣作册。编年特别区分萧遘推辞起草与郑昌图实际撰写。官员是否到场、写下册文、领取职名、实际赴职均有不同含义。长安政权倒台后，朝廷追究这些人的行为，也发生辨明被迫与主动参与的争论。", "xingyuan old", "regency court_trials", [yun, neng]),
    ],
    yun: [
        ("没有调兵，接受官号算怎样的支持", "《旧唐书》列出未接受长安官命的数镇。编年则概述应命者甚多，并具体写高骈上笺。数目的口径不清，也很难把接受头衔和愿意输送钱粮或应命出兵画上等号。对照朱玫征调静难军、王重荣先拒粮后请战、李克用拘使三事，可见当事人的选择变化远多于名单显示。连同朝廷试图调粮的诏令一起读，也可以看见两地都在向原本的同一批军镇争取资源。", "xingyuan old", "dual_tax grain_order letter joint", [rong, ke, gao]),
    ],
    gong: [
        ("田令孜旧部为何被调往不同州", "编年记杨复恭令王建、晋晖、张造、李师泰分别领利、集、万、忠诸州，把随驾军将调离行在。王建后来因与杨守亮相疑自据阆州，说明命一人出任远州和既有军众是否继续听令是两回事。从光启三年的不同记事还能看到官员所据地与官衔不总能互换。", "xingyuan city yang_bio", "tian_replaced new_commands lutou", [jian, tian, chen]),
        ("监国以后何时才正式听政", "监国时朝臣赴少阳院见寿王，去世后另行即位。昭宗本纪又把首次听政系在己丑。这几次活动处在不同殿院和文书程序中。杨复恭的力请有正史记载，个别宫门传闻和其私人动机缺少可以独立核验的材料。", "city old successor yang_bio", "crown death enthronement", [xi, zhao]),
    ],
    neng: [
        ("山南行在怎样联络前线", "山南不只有天子所在一府。扼守黑水、三泉的军将负责部分驿路，留后管理地方，金商军沿东面策应。朝廷另派刘崇望向河中递诏，兼顾调粮误期与藩镇疑惧。杜让能发出建议需要借军镇和信使落实，通过这些不同岗位才能读懂行在宰相的职责。", "xingyuan old du_bio", "repair_road grain_order joint", [gong, rong, jian]),
        ("后来谁掌太庙修奉", "旧纪把暂借少府监厅的工程建议归于郑延昌，礼院先报告毁损。杜让能同期以相职参与朝廷政务，但具体修奉并非每位宰相共同主持。读行在官职时，将谁参与讨论、谁经办、何处施作逐一分开，才能看清政务怎样恢复。", "old city", "temple_plan fengxiang_sojourn", [xi, mao]),
    ],
    mao: [
        ("博野兵怎样转为随驾之军", "《旧五代史》记宋文通原隶博野军，随众宿卫奉天。黄巢进长安之际，郑畋在凤翔募兵，他因此带本军参战并入神策。后出的五代纪传用晚年地位回顾早期战功，个别年号与唐朝编年不齐，关于接凤翔应以发生于光启三年的当朝纪事互证。", "mao_bio xingyuan city old", "datan fengxiang_battle longzhou", [xi, gong]),
        ("从受命攻城到占据一镇", "战后朝廷授其凤翔陇右节度，有清楚的任命对象与地点；召军进攻陇州时则另有扈驾官称。进入军镇之后，他才可以差军和筹措辖地供给。在长安尚需修复、宫中力图重整禁军的环境下，凤翔与朝廷的兵力及钱粮来源差别很大，这比单看受赐姓名更能解释后来的互动。", "city old mao_bio", "longzhou temple_plan wende", [xi, zhao, neng]),
    ],
    duo: [
        ("毕师铎破城当时为何没恢复市面", "攻城一方以清除吕用之为政治口号。入城后的劫掠却延续数日，编年记毕师铎随后设静街使禁止抢掠。仓库、军用财货和居民口粮的恢复各有困难，多路军队分守使府、仓廪和诸门，并不保证后来买卖或配给能顺利接续。", "city old", "warehouses grain_market relief", [yan, gao, xingmi]),
        ("高邮最早筹粮的人去了哪里", "高邮的张神剑早先留兵在本镇，说可支前军粮饷。孙儒进攻高邮后，张神剑率残部入扬州，后来为杨行密所杀。这个经历显示围城所依托的近郊军镇和供粮者也会经历多次结盟、退走和城破。", "city", "gaoyou hailing", [ru, xingmi]),
    ],
    yan: [
        ("广陵为何仍向外部武装求援", "围城时秦彦遣人授张雄官告以争取支持。张雄的部队屯在江边，既能提供交易市场，又能选择是否投入战斗。编年写张雄军收到金玉后不肯立即助战，后又转助杨行密。城中授官比不上能否通粮和出兵，江上船队也没有完全受淮南军府节制。", "city old", "grain_market relief", [duo, xingmi]),
        ("军府和城中坊市各发生了什么", "破城以后杨行密先从西寨运米，另命高氏族人改葬高骈等，并整顿原军府官员。记载显示接管涉及民生、丧葬和行政，不只一次出城败战。对留在广陵的居民来说，救济之后很快又遇孙儒攻近县，局势多次改变。", "city old", "gao_killed relief hailing", [gao, xingmi, ru]),
    ],
    ru: [
        ("夺扬州之前何以要争高邮", "孙儒在广陵城外夺一部分杨军未及搬入城的辎重，又因城外食少，转进附近州县，高邮因此成为攻击目标。这些沿运河和支线的节点能补给人马，并允许从城外侧推进，丢掉近县也会使守城一方难以补充日常所需。", "city old", "relief hailing", [xingmi, yan]),
        ("史书用留后和节度使有何区别", "孙儒袭入扬州后自称节度使，杨行密此前则曾自称留后并接受另一道朝命。朱全忠送李璠赴淮南又遭徐州阻挡。用同一条时序对照自称、正式授命和实际进镇，可以看出三者有时同时出现，却落在不同的人身上。", "city old successor", "passage yangzhou_falls", [xingmi, wen, shi]),
    ],
}

for pid, sections in more_chapters.items():
    biographies[pid][1].extend(sections)

def article_sections(pid, sections):
    return [
        dict(id=f"{pid}_v306_{index}", title=heading, text=body, kind="史实与解读",
             sources=keys(refs), events=keys(events), people=people)
        for index, (heading, body, refs, events, people) in enumerate(sections, 1)
    ]


for pid, (title, sections) in biographies.items():
    rows = article_sections(pid, sections)
    sources = list(dict.fromkeys(ref for row in rows for ref in row["sources"]))
    put("articles", pid, title=title, dek=tables["people"][pid]["summary"], sections=rows, sources=sources)
    extend(tables["people"][pid], "sources", sources)
    extend(xi_context, "people", [pid])
extend(zhao_context, "people", [gong, neng, mao, ru, xingmi, jian, chen])

for pid, sections in {
    xi: [
        ("兴元与长安并立时如何获得粮饷", "光启二年出凤翔到兴元后，僖宗面对襄王占长安和贡赋不达。河中最初拒调粮谷，杜让能另请派使劝说，王重荣转献绢并参与讨朱玫。由收复长安到失去长安及重新聚合藩镇，先后发生多次转折。", "xingyuan old", "xingyuan_arrival grain_order silk reversal", [neng, rong, yun, gong]),
        ("凤翔留驻与第二次回京", "朱玫败亡后，僖宗过了一年才入京，中途留凤翔，遇李昌符与扈从争道、李茂贞进兵陇州。太庙修奉一度需要借用官厅。888年二月回京改元，三月僖宗去世，殿名有武德殿、灵符殿两种记载。", "city old successor", "fengxiang_sojourn temple_plan wende death", [mao, zhao, neng]),
        ("由立储异记到靖陵遗存", "继承之议中，群臣看重吉王，杨复恭推寿王。关于立皇太弟的日期，两本本纪有异。安葬靖陵可互证，月份却各记十月和十二月。乾县陵址已有发掘，玉哀册残片和墓门结构等可与传世文书对读。", "city old new successor jing county", "crown enthronement burial", [bao, zhao, gong]),
    ],
    zhao: [
        ("寿王如何在文德元年继位", "僖宗病重时，杨复恭请立寿王。昭宗本纪明确记三月六日立为皇太弟、八日柩前即位，僖宗旧纪则将立太弟记在三月七日，与去世同天。继位后仍用文德纪年，即位后另有听政和葬礼的安排。", "city old successor", "crown death enthronement", [xi, bao, gong]),
    ],
    gao: [
        ("光启年间的淮南为何失控", "高骈接受李熅方面封拜，但淮南军府由吕用之等掌实权，来年毕师铎由高邮起兵，又让宣州秦彦渡江。高骈先遭囚禁，继而被杀。淮南危局延续至杨行密入城及孙儒来攻，其影响延伸到更多居民。", "xingyuan city old", "dual_tax gaoyou gao_killed relief", [yun, duo, yan, xingmi]),
    ],
    xingmi: [
        ("入广陵后的赈粮和退却", "887年杨行密围广陵，得城后运西寨存粮救济居民。蔡军攻高邮之际，又迁徙海陵兵民，许多家庭弃田舍而去。翌年孙儒袭取广陵，杨行密听从袁袭建议退向庐州，后来另由地方据点恢复军势。", "city old successor", "relief hailing passage yangzhou_falls", [gao, yan, ru]),
    ],
    jian: [
        ("从三泉守栈道到鹿头关前", "王建从驾入散关，曾驻三泉并遥领壁州。此后由利州袭取阆州，接受顾彦朗方面军食。田令孜原奉陈敬瑄意招他前来，西川又关闭鹿头关，王建进攻到成都附近未能即刻取城。两川遂成昭宗初年的难题。", "xingyuan city old", "repair_road tian_replaced lutou two_sichuans", [xi, tian, chen]),
    ],
    chen: [
        ("西川贡道因两川开战而受阻", "高仁厚在东川被陈敬瑄调兵攻杀后，顾彦朗另镇东川，与据阆州的王建往还。陈敬瑄先托田令孜招王建，后悔而拒，使鹿头关转成战场。交战持续时，编年又记贡赋断绝，使朝廷的财用更加紧张。", "xingyuan city old sun_epitaph", "east_sichuan lutou two_sichuans", [jian, tian, xi]),
    ],
    tian: [
        ("退出兴元后回到西川", "沙苑败后田令孜先奉驾赴宝鸡、兴元，此后居西川并依靠陈敬瑄。朝廷在次年下诏削官流配，他仍留成都。此后他凭与王建的旧关系代西川出面，也未能阻止陈敬瑄变更命令后两边动兵。", "xingyuan city old", "baoji tian_replaced lutou", [xi, jian, gong, chen]),
    ],
}.items():
    article = tables["articles"][pid]
    rows = article_sections(pid, sections)
    ids = {row["id"] for row in rows}
    article["sections"] = [row for row in article["sections"] if row["id"] not in ids] + rows
    refs = [ref for row in rows for ref in row["sources"]]
    extend(article, "sources", refs)
    extend(tables["people"][pid], "sources", refs)

put("tombs", key("jingling_tomb"), person=xi, title="靖陵", area="陕西 · 唐十八陵",
    location="陕西省咸阳市乾县南陵村一带",
    status="唐僖宗李儇陵。文德元年下葬的月次有十月、十二月两说。",
    body="《旧唐书》记文德元年十二月葬僖宗于靖陵，《新唐书》系于十月辛卯。陕西地方志将陵址定位在乾县南陵村一带。靖陵纳入全国重点文物保护单位唐代帝陵。\n\n陵墓曾多次受盗扰，1995年经批准发掘。地宫可辨墓道、甬道和墓室，见石函、玉佩和哀册玉残片。已发掘器物可以核对部分葬仪物证，从残存组合仍无法复原原有陈设全貌。",
    note="安葬月次可与新、旧本纪并读；发掘所见以陕西省志为据。", sources=keys("old new county jing register"))

period = "光启二年至文德元年"
data["associations"] = [row for row in data["associations"] if row["period"] != period]
for left, right, role, inverse, note, refs in [
    (xi, mei, "先引军追车驾、后另立宗室的静难节帅", "光启年间驻兴元的在位皇帝", "朱玫开始以迎驾为名出兵，随后另立李熅。", "xingyuan old"),
    (xi, yun, "曾被另立的嗣襄王", "襄王改元时仍在兴元发诏的在位皇帝", "并立政局中，两地各自授官、争取诸镇。", "xingyuan old"),
    (mei, yun, "由朱玫奉为监国的宗室", "推举襄王并主掌军政的静难节帅", "受册、改元分别记载。", "xingyuan old"),
    (xi, gong, "接掌神策军并参与立储的宦官", "复任杨复恭、临终立皇太弟的皇帝", "光启年间禁军交接和文德继位是前后两段。", "xingyuan old city successor"),
    (xi, neng, "追随车驾至宝鸡、在兴元入相的大臣", "在兴元任用杜让能的皇帝", "杜让能后参与联络河中和宽减受职朝臣。", "xingyuan old du_bio"),
    (xi, mao, "扈从行在、后受命攻陇州统凤翔的军将", "由山南返凤翔期间任用李茂贞的皇帝", "出守大唐峰、任武定和接凤翔各有日期。", "xingyuan city old"),
    (gao, duo, "受命屯高邮后起兵囚禁高骈的部将", "先遣毕师铎防蔡军、后被其拘禁的上司", "先出防守，后逢兵变。", "city old"),
    (duo, yan, "渡江助毕师铎并入主淮南的宣州节帅", "攻入广陵后迎秦彦入镇的淮南军将", "两人后来同投蔡军，又同为孙儒所杀。", "city old"),
    (xingmi, ru, "争夺广陵并在888年夺城的蔡军将领", "在广陵与孙儒争战、城失后转退的军帅", "孙儒接管蔡军和夺广陵各有时间。", "city successor"),
    (xi, duo, "在僖宗末年起兵入广陵的淮南将领", "淮南军变时在关中的皇帝", "毕师铎、高骈与秦彦争夺军府控制。", "city old"),
    (xi, yan, "由宣州进入广陵的军镇主帅", "秦彦控制广陵期间在位的皇帝", "广陵局势牵动江淮贡运。", "city old"),
    (xi, ru, "光启时从蔡州军渡淮的将领", "孙儒开始争淮南时在位的皇帝", "孙儒夺扬州发生于昭宗继位以后。", "city xingyuan old"),
    (zhao, neng, "昭宗即位初继续任事的宰相", "杜让能在文德年间由前朝转事的皇帝", "其后关中用兵又改变两人处境。", "city successor du_bio"),
    (zhao, mao, "继位初已经镇凤翔的军帅", "李茂贞掌凤翔初继位的皇帝", "任命李茂贞领凤翔的原诏在僖宗朝。", "city successor mao_bio"),
    (zhao, ru, "文德元年夺扬州的军帅", "孙儒据扬州时已即位的皇帝", "孙儒由蔡军自立，攻扬州后自称节度。", "city successor"),
    (zhao, xingmi, "在扬州失守后另谋据点的淮南将领", "杨行密初退庐州时在位的皇帝", "杨行密据广陵、退出和后来的复取分处数年。", "city successor"),
    (zhao, jian, "两川战事中请求遣大臣出镇的军将", "接到王建请讨陈敬瑄奏报的皇帝", "朝廷派韦昭度赴西川发生于昭宗继位后。", "city successor"),
    (zhao, chen, "昭宗诏另任而拒交西川的原节度使", "在西川争战中试图换帅的在位皇帝", "诏陈敬瑄任龙武统军与实际交权不在同一时点。", "city successor"),
    (gong, zhao, "在僖宗病重时被杨复恭推举的寿王", "主张立寿王为皇太弟的神策军首脑", "宫中交接另有刘季述与群臣参与。", "city successor yang_bio"),
]:
    data["associations"].append({"from": left, "to": right, "role": role, "inverse": inverse,
                                  "note": note, "period": period, "sources": keys(refs)})

for event, readings_to_link in [
    ("v305_fengxiang_again", "road temple"),
    ("v305_sha_salt", "road courtfinance"),
    ("v305_fivedu", "shu"),
    ("v305_hou_zizhou", "shu"),
]:
    if event in tables["events"]:
        extend(tables["events"][event], "objects", keys(" ".join("obj_" + item for item in readings_to_link.split())))

extend(xi_context, "sources", keys("xingyuan city old new successor jing sun_epitaph"))
extend(zhao_context, "sources", keys("city old new successor"))
tang = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section_id = "tang-xingyuan-jianzhen-and-wende"
tang["sections"] = [row for row in tang["sections"] if row["id"] != section_id]
tang["sections"].append(dict(
    id=section_id, title="兴元行在、广陵围城与文德交接",
    text="886年春，僖宗自凤翔出宝鸡，经散关曲折到兴元。朱玫则奉嗣襄王李熅监国并占长安。两处各自授官、争取藩镇，兴元甚至一度无足够军粮。建贞改元的月份有五月、十月两记。朱玫败亡时，长安又遭严冬劫掠；朝廷次年到凤翔暂驻，商议借官署恢复太庙。\n\n与此同时，淮南从高邮军变发展为广陵长期围城。府仓被军队控制，居民出城以财物换粮，城陷后杨行密又从军寨运米急赈。蔡军推进高邮、海陵时，军令迫使一些居民迁城。西川与东川也因王建赴召受阻、攻成都而交战，朝廷收到的两川贡赋因此中断。\n\n888年僖宗回长安，赦改元文德，不久去世。寿王先以皇弟身份受命监国，继而即位；吉王一度也是群臣属望的继承人。靖陵和出土哀册残片留下安葬线索，传世本纪对下葬月次则各有记法。广陵再易手、两川战事延续，是昭宗刚即位便要面对的地方局势。",
    sources=keys("xingyuan city old new successor calendar jing county sun_epitaph"),
    readings=keys("obj_road obj_jianzheng obj_courtfinance obj_reckoning obj_temple obj_yangzhou "
                  "obj_shu obj_succession obj_caizhou obj_southeast obj_sun obj_jade"),
))
extend(tang, "sources", tang["sections"][-1]["sources"])
data["version"] = 280
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
