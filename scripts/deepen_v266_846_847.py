#!/usr/bin/env python3
"""Trace the Huichang succession and the first years of Dazhong."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (265, 266)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "people", "events", "objects", "tombs", "articles", "reignContexts")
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
    return key[1:] if key.startswith("@") else "v292_" + key


refs = dict(diary="v287_diary4", trial="v291_case", coin="v291_mint", previous="v291_ann")
for key, title, url, note in [
    ("wu", "《旧唐书》卷十八上·会昌六年", "https://zh.wikisource.org/wiki/舊唐書/卷18上#會昌六年", "载春旱、钱法、党项事务与武宗去世。"),
    ("xuan", "《旧唐书》卷十八下·宣宗本纪", "https://zh.wikisource.org/wiki/舊唐書/卷18下", "载继位、两京礼制、两街寺额及大中元年的贡举与复寺令。"),
    ("chron", "《资治通鉴》卷二百四十八·会昌六年至大中二年", "https://zh.wikisource.org/wiki/資治通鑑/卷248", "可对校皇太叔监国与即位日、李德裕迁转、旱时议狱及吴湘复审。"),
    ("hou", "《新唐书》卷七十七·后妃下", "https://zh.wikisource.org/wiki/新唐書/卷077", "有孝明郑太后、懿安郭太后和武宗王氏诸传。"),
    ("oldhou", "《旧唐书》卷五十二·后妃下", "https://zh.wikisource.org/wiki/舊唐書/卷52", "载郑氏等后妃事，武宗王氏在此仅列题名，另详武宗本纪。"),
    ("lu", "《旧唐书》卷一百七十六·卢商传", "https://zh.wikisource.org/wiki/舊唐書/卷176#盧商", "载苏州盐法、供军、入相及赴鄂岳任等。"),
    ("ma", "《旧唐书》卷一百七十六·马植传", "https://zh.wikisource.org/wiki/舊唐書/卷176#馬植", "载由饶州入安南、升武陆县为州、从大理卿改掌盐铁及罢相。"),
    ("cui", "《旧唐书》卷一百六十三·崔元式", "https://zh.wikisource.org/wiki/舊唐書/卷163", "载崔元式历任、判度支与入相事。"),
    ("longdong", "故宫博物院院刊·晚唐荣县龙洞摩崖造像", "https://www.dpm.org.cn/journal/366782.html", "李红扬以清拓、旧录和现场龛位对读，讨论李栖元等造像和当地寺院的复修。"),
    ("rubbing", "故宫博物院院刊·荣县龙洞研究全文及图版", "https://img.dpm.org.cn/Uploads/file/2024/10/18/1729243456VJnbduHxj260.pdf#page=11", "见龛像、旧拓及修造活动分期，题记原面有风化。"),
    ("tomb", "陕西师范大学历史文化名城研究中心·唐端陵", "https://lishiwenhua.snnu.edu.cn/info/1372/5281.htm", "记端陵在三原徐木原、陵体以夯土起冢。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


wu, xuan, en, dey, bai, lishi, li, zhao, xiang, zhong, xian, mu = (
    "t_wuzong", "t_xuanzong_late", "t_ennin", "t_lideyu", "t_baiminzhong", "t_lishi_wenzong",
    "t_lishen_tang", "t_zhaoguizhen", "t_wuxiang_jiangdu", "t_liuzhongying", "t_xianzong", "t_muzong",
)
zheng, wang, lu, ma, appeal, zhang = (
    "t_zheng_xiaoming", "t_wang_xianfei_wuzong", "t_lushang_tang", "t_mazhi_tang", "t_wuruna", "t_zhangyong_ennin",
)
profiles = [
    (zheng, "郑氏", "宣宗生母，身后谥孝明皇后", "早年在内廷，生光王李怡。李怡以皇太叔继位，随后尊她为皇太后。身后谥孝明，葬地和庙享是两套礼制。", "hou oldhou xuan chron", "从光王生母到孝明皇后"),
    (wang, "王氏", "武宗朝才人，身后获追赠", "邯郸人，早年入宫，后侍潁王李瀍。武宗即位后为才人。武宗去世后她亦亡，获追赠并陪葬端陵。", "hou oldhou wu tomb", "武宗才人王氏与端陵"),
    (lu, "卢商", "理过苏州盐务、供军和刑狱的宰相", "由幕府、州县入朝，苏州任内改变盐的派售办法，平泽潞时管供军。宣宗初入相，春旱时参与审议系囚。", "lu xuan wu chron", "卢商怎样处理盐务、军粮与旱狱"),
    (ma, "马植", "历安南都护、大理卿与盐铁转运使", "由饶州入安南，奏准升武陆县为州。宣宗初出掌盐铁转运，春旱议狱时反对将受赃官和故杀人者一概释免。", "ma xuan chron", "从安南到盐铁使，读马植"),
    (appeal, "吴汝纳", "吴湘之兄，宣宗朝请求重查江都案", "吴湘在武宗朝判死。吴汝纳入朝申诉，所争涉及原审、御史覆按和颜氏婚案。再审历经御史台与中枢处置。", "trial chron xuan", "吴汝纳怎样推动吴湘案复审"),
    (zhang, "张咏", "在登州管理当地新罗人事务，协助圆仁候船", "圆仁称他为张大使，也记其职事为勾当新罗使同十将。会昌末协助安置圆仁，大中元年虽未能按原计划送行，仍曾上船相见并赠路物。", "diary", "张咏与登州的候船人"),
]
for pid, name, call, summary, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=None, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=sources(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=sources(keys))

handoff, restore, relief, cash, route, longdong, rites, review, exams, grain, tomb_reading = [
    eid("obj_" + key) for key in ("handoff", "restore", "relief", "cash", "route", "longdong", "rites",
                                 "review", "exams", "grain", "duanling")
]
guides = [
    (handoff, "皇太叔怎样接掌军国政事", "光王改名、武宗去世与宣宗即位", [wu, xuan, zheng, dey, bai], "doc.text", "chron wu xuan hou", [
        ("先授皇太叔，后有大行之丧", "三月辛酉，病中武宗名下的诏命以光王李怡为皇太叔，权勾当军国政事，改名忱。至甲子，武宗去世，李德裕摄冢宰。前一日序标明政务交接，后一日序标明帝丧。"),
        ("为何两部书的日次不同", "《资治通鉴》把正式即位列于丁卯，即三月二十六日。《旧唐书》武宗纪先记二十三日崩及即位诏，宣宗纪开头另作柩前即位。这里依编年排事件，同时保留本纪的说法。"),
        ("从皇叔到嗣皇帝", "李忱是宪宗之子、武宗之叔。四月临政并尊其母为皇太后。后来太庙祝文在穆宗室如何称呼，也因兄弟与君统的关系另起礼议，最后定称嗣皇帝。"),
    ]),
    (restore, "宣宗复寺分几步", "京师寺额、祠部给牒与州府修复", [wu, xuan, en, zhao], "doc.text", "xuan chron previous longdong", [
        ("会昌六年先调整京师", "五月的记载先涉及长安左右街。编年说原来两街各留二寺，再各置八寺。《旧唐书》另列一批寺名与改名，青龙寺改护国寺，法云尼寺改唐安寺，恢复名额也包含尼寺。"),
        ("重定僧籍由谁管", "《资治通鉴》把祠部恢复给牒和僧尼重新隶于功德使系在此时。度牒、管理归属和寺院名额是三项行政事项，已有院舍改名也可列入名册。"),
        ("大中元年州府可怎样修复", "闰三月诏涉及会昌五年并废的州府寺宇，有旧名僧能修创者可住持。诏书给出复修条件；荣县龙洞题记所见的开工、题记和告成分属不同月份，可用来读地方进度。"),
    ]),
    (relief, "旱时宽狱如何留下例外", "卢商奏狱、马植复议与两省参议", [wu, xuan, lu, ma], "doc.text", "wu chron xuan", [
        ("会昌末已经怎样做", "会昌六年春少雨，朝廷命检系囚，轻罪从宽，并停曲江上巳宴。宽宥系囚、停宴及军事命令分载，旱情给多个官署同时带来不同要求。"),
        ("卢商与马植各提出什么", "大中元年二月旱，卢商请宽释在系囚。马植指出官吏受财枉法、故意杀人等应另留，若一并免罪则侵害良善。编年叙述显示，因旱行恤仍须辨罪名。"),
        ("谁重新审定", "宣宗命两省五品以上官参议，随后采用保留重情的意见。纪传另载减膳、彻乐、停营缮等事。比较这些措施，可看出朝廷礼节、宫中开支和刑案各有办理程序。"),
    ]),
    (cash, "会昌末钱令如何落地", "官俸用钱、旧钱流通和绫绢验收", [wu, xuan, zhong, lu], "doc.text", "wu xuan coin previous", [
        ("拟改何时通行的旧钱", "武宗本纪会昌六年春先述新钱已铸、拟俟来年正月限旧钱，继又说待新钱渐多，旧钱仍许行用。先后是计划与眼下安排，实际各地执行数量须另有实物和文书。"),
        ("官俸从三月另调", "同篇另记三月一日起给朝官等俸料的钱数安排。俸料怎样支给、百姓市易用什么钱各是一个问题。本纪把两类敕语相邻排载，读者可直接在文中辨认对象。"),
        ("一匹绢也有官府标准", "宣宗朝七月有禁弱薄绫纱绢之令，十二月判度支崔元式请从左藏库验绢，追查州府并毁狭杼。库中收纳和地方生产都受规格影响，绢帛仍见于官府财计记录。"),
    ]),
    (route, "圆仁最后一次出海怎样成行", "登州造船、楚州转船与日本入馆", [en, zhang, wu, xuan], "doc.text", "diary chron", [
        ("大船造好后为什么又南行", "张咏从会昌六年冬筹船，至次年二月完工。大中元年闰三月适逢赴新罗告哀等使者过境，送圆仁出海之议受驳。圆仁改雇船沿岸向密州、楚州求船。"),
        ("在楚州怎样和船队取得联系", "五月二十四日船遭逆风，滞于淮口且粮尽。六月五日到楚州新罗坊，刘慎言助搬衣笼、安置公廨并谋出海。此后还需借沿海船只传信，重返乳山、赤山一线候风。"),
        ("到松浦和在鸿胪馆住下", "日记载八月十五日再披缁服，九月二日自赤山一带出海，十日在日本肥前松浦一带泊岸。十七日到博多湾外一带，十九日方入住鸿胪馆。海路抵达与官馆接待可按日分读。"),
    ]),
    (longdong, "荣县龙洞题记为何写会昌七年", "龛前旧拓、地方施造与大中初年", [wu, xuan], "building.columns", "longdong rubbing xuan diary", [
        ("先看龛位和像", "故宫院刊研究将相邻两处主要龛位分别编号为龙洞十四、十六龛。两处主尊都是倚坐弥勒，旁有弟子与菩萨。碑记原面风化较甚，研究同时用清代拓片、旧录与在地龛位互校。"),
        ("再对读两个纪年", "《李栖元等造弥勒像记》题作会昌七年二月十日，对应大中元年，即847年。圆仁日记也用过会昌七年而随即记改元。题记留下旧号用例，朝廷纪年则以正月改元为准。"),
        ("复修有工程自己的时间", "《天王院记》所记工程会昌六年九月开工，次年五月八日完工，八月三日刻记。院刊另据碑文讨论从废寺赎回水碾、用于院中开支的安排。李栖元等人的弥勒像有自己的二月题记，两条工程线可从刻年分别辨认。"),
    ]),
    (rites, "两京太庙议的是哪些事", "洛阳迎主、长安庙室与祭文", [xuan, lishi, wu, xian, mu], "building.columns", "xuan chron wu", [
        ("东都的神主原来存放在哪", "洛阳旧太庙曾在兵乱中毁坏，后来把神主暂寄太微宫。会昌末太微宫殿宇损坏，留守李石请借废弘敬寺等院宇重设东都太庙。宣宗即位后迎神主入新处。"),
        ("长安的昭穆另议", "宣宗初恢复代宗庙室，敬宗、文宗、武宗皆穆宗之子，依议列为一代，并增两室。东都工程处理现存神主安顿，长安的议题关系庙数和同辈各室如何安置。"),
        ("皇帝在祝文怎样自称", "宣宗与穆宗是兄弟。太常博士闵庆之认为宗庙祭告用弟的称谓不妥，本纪记改称嗣皇帝。另有宪宗功臣配享诏，针对奉祀的人选，和祝文更定是不同事务。"),
    ]),
    (review, "吴湘案怎样从申诉走到重问", "吴汝纳陈诉、覆按与中枢处置", [appeal, xiang, li, dey, zhong, xuan], "doc.text", "trial chron xuan", [
        ("会昌原审涉及两组材料", "淮南原审追究程粮钱和与颜氏成婚两项。御史覆按对颜氏家世与原称身份有异议，武宗朝仍下死刑。《旧唐书》与编年还留下县令、县尉的官名称呼差异。"),
        ("大中元年由谁来提出重问", "吴湘兄吴汝纳上诉，吴湘案又付御史台。编年把受理和对李德裕的处分分列于九月、十二月，本纪关于贬潮州另系七月。申诉、查明材料与官员处置宜分阶段读。"),
        ("复核还没有止于此年", "大中二年又有参与者贬降和李绅身后官告追夺。列传留有吴氏、颜氏家属的处境，也带有史家对当时相争的解释。案情可沿两组材料核读，再看各级书面意见怎样进入结果。"),
    ]),
    (exams, "大中初的复试怎样处理请托疑虑", "魏扶初榜、韦琮覆考、杏园宴集", [xuan, bai, wu], "doc.text", "xuan previous chron", [
        ("魏扶为什么另报三人", "礼部初报取三十三人。封彦卿、崔琢、郑延休三人，主司认可文艺，因父兄居显位没有列入。疑虑从家属任官而来，列传未把三人写为已有请托实证。"),
        ("覆考看试文和什么规则", "翰林学士韦琮重考，朝廷认其文字合乎尺度，准及第，并要求以后依常例发榜，真有请托则按朝典问责。前两年陈商初取后曾有人覆试落第，也可对照不同结案方向。"),
        ("杏园宴可以重新举行", "本纪把恢复杏园宴集也系于二月。发榜是礼部程序，杏园是举子及第后相聚的场所。武宗朝限制曲江亭一带宴聚，宣宗诏后可依旧例在杏园办及第宴。"),
    ]),
    (grain, "从盐销、籴粮到边地借种", "卢商的供军经历与天德、振武安置", [lu, wu, xuan, ma], "doc.text", "lu ma wu xuan", [
        ("怎样估计用盐的户数", "卢商在苏州针对烦苛的盐法，按实在户籍估销量，由官府自售，传记称收入有所增加。此事发生在开成初，和他后来担任盐粮军需职务有先后。"),
        ("军粮运到哪里由谁算", "用兵泽潞时卢商曾判度支并兼供军。会昌六年初又记入奏党项军需，按州估谷。当时军需需要盘点可征购的粮、调运的方向和各州实际负担，细目在官书记载中有限。"),
        ("边地借的是粮和种子", "宣宗初准天德、振武量借粮种给在当地的徒流人，以便种田。借粮安置、战时征籴和盐课由不同机构承担；放在同一时间线，可辨财计与生活措施所面对的人群。"),
    ]),
    (tomb_reading, "武宗身后如何入葬端陵", "八月入葬、夯土陵体与王氏陪葬", [wu, xuan, wang], "building.columns", "chron tomb hou oldhou", [
        ("陵号与地点", "武宗李炎的端陵在今陕西三原县徐木原。陵体以夯土起冢，是关中唐十八陵之一。陵号、陵址与陵体资料可从地方文保调查和本纪互相对照。"),
        ("皇帝去世与入葬相隔数月", "会昌六年三月武宗去世，编年八月才记葬端陵。圆仁日记在七月记听说武宗三月二十三日去世并称山陵已讫，消息在旅途中传播的日期与朝廷的葬日应分读。"),
        ("陪葬记录中的封号", "王氏在武宗生前以才人见载，《新唐书》记宣宗追赠贤妃，并葬在端陵柏城。《旧唐书》武宗纪作德妃，后妃传题名作贤妃，编年则作贵妃。可核的是陪葬关系，宫中对话来自后出的列传。"),
    ]),
]
for oid, title, subtitle, people, symbol, keys, sections in guides:
    put("objects", oid, title=title, subtitle=subtitle, people=people, symbol=symbol, image=None,
        dynasties=["tang"], body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note="", hasReadingSections=True, sources=sources(keys))

put("tombs", eid("duanling"), person=wu, title="唐武宗端陵", area="陕西 · 唐十八陵", location="陕西三原县徐木原",
    status="唐武宗李炎陵。会昌六年八月入葬。", body="陕西师范大学的陵址资料将端陵定位于三原县徐木原，记以夯土起冢。会昌六年三月武宗去世，八月编年书载葬端陵。《新唐书》又记武宗才人王氏追赠贤妃，陪葬端陵柏城。", note="王氏追赠称谓在纪传中有异文，陪葬记录可以互校。", sources=sources("tomb chron hou oldhou"))

def event(key, owner, month, category, title, body, impact, keys, roles, objects=(), year=846):
    identifier = eid(key)
    era = "会昌六年" if year == 846 else "大中元年"
    put("events", identifier, year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=list(objects), sources=sources(keys))
    extend(tables["reignContexts"][owner], "events", [identifier])

event("envoys", wu, "正月", "政治", "南诏、契丹等来使在麟德殿受见",
      "本纪并列南诏、契丹、室韦、渤海及牂柯、昆明等来使，记武宗在麟德殿接见。",
      "同场接见保留了晚唐使节往来的一个切面。参与各方与唐的关系，仍需各查本国与边镇记载。",
      "wu", {wu: "在麟德殿见使"}, [grain])
event("party_grain", wu, "正月", "经济", "卢商奏按州估算党项军需用粮",
      "朝廷筹办征讨党项的军食，卢商奏先看诸州可供应的粮谷，再计算需求。",
      "军粮筹措落到不同州，本传还记卢商在泽潞用兵时兼供军使，可以对看他此前的经验。",
      "wu lu", {wu: "在位时议军食", lu: "奏估州粮"}, [grain])
event("xinhae", wu, "正月至三月", "社会", "圆仁遣丁雄万赴楚州取寄存经卷",
      "登州收到刘慎言来信，说楚州焚过经幡等物，只留下圆仁的部分文书，暂难寄出。二月圆仁安排丁雄万南行，船到三月才发。",
      "禁令影响民间藏书和寄存。圆仁靠送信、雇船及熟识的译语重新归集物件，过程延续数月。",
      "diary previous", {wu: "在位时楚州仍行禁令", en: "请人代为取物", zhang: "协助发船"}, [route])
event("drought_wu", wu, "二月", "社会", "春旱检视系囚，曲江上巳宴停办",
      "本纪记因久不雨下诏，命官员检视狱囚并量决减，曲江上巳宴亦罢。",
      "次年又有同类审狱命令，出入重罪和复议程序则留下更详细的记载。",
      "wu chron", {wu: "因旱下敕"}, [relief])
event("border_command", wu, "二月", "军事", "朝廷调整党项方向的分区差遣",
      "本纪记米暨负责东北面，高承恭负责西南面。另载朝廷命出征官兵勿滥杀。",
      "分区差遣和约束官军的敕旨是在军务压力下提出的两项安排，可同看官报如何区分处置对象。",
      "wu", {wu: "颁分区差遣及约束命令"}, [grain])
event("new_coin", wu, "二月", "经济", "会昌新钱增铸，朝廷拟次年限制旧钱",
      "武宗本纪二月载新钱与旧钱使用的预定期限，又记随铸量增加暂许旧钱行用。",
      "期限属于预案。现存开元钱有不同背文，各州铸量及市上接受程度须依钱币与地方记录另核。",
      "wu coin previous", {wu: "在位时讨论新旧铜钱流通", zhong: "曾管京畿铸钱"}, [cash, "v291_obj_coin"])
event("cash_pay", wu, "三月1日", "经济", "官俸用钱调整从三月一日起算",
      "武宗本纪二月记关于三月一日开始改变部分俸钱支给的敕语，其中载俸料给见钱一半，先给匹段则按时价折估；同时允许旧钱流通。",
      "发俸的办法和市面新旧钱能否通用，各有办理日期与对象。",
      "wu coin", {wu: "颁俸料安排"}, [cash])
event("renames", wu, "三月", "政治", "武宗本纪载改名李炎",
      "《旧唐书》在会昌末记武宗不豫，下诏改御名为炎，早年名瀍。史官又把晚年病情和近道士、服药的经历一同叙述。",
      "改御名与继位人改名相隔很近。两项改名分别属于武宗和后来的宣宗。",
      "wu chron", {wu: "由李瀍改名李炎"}, [handoff])
event("uncle_regent", wu, "三月20日", "政治", "光王为皇太叔，先领军国政事",
      "《资治通鉴》把诏立皇太叔系在辛酉，按同月甲子为二十三日推得辛酉为二十日。光王李怡改名李忱，受命权勾当军国政事。",
      "监国任命先于编年所记武宗甲子去世与宣宗丁卯即位。宣宗本纪的日期与方式另有写法。",
      "chron wu xuan", {wu: "皇太叔诏下时在位", xuan: "由光王改名并领政务"}, [handoff])
event("wuzong_death", wu, "三月23日", "政治", "武宗去世，李德裕摄冢宰",
      "本纪记三月二十三日武宗崩，编年系甲子，记李德裕摄冢宰。圆仁在海边的日记后来得知二十三日这一日期。",
      "病中宣命、武宗去世和正式继位分别见于不同文书。纪传关于死因的归因仍须依史料措辞理解。",
      "wu chron diary", {wu: "去世", dey: "奉命摄冢宰", xuan: "已有皇太叔名号"}, [handoff, tomb_reading])
event("enthronement", xuan, "三月26日", "政治", "编年记宣宗丁卯即位",
      "《资治通鉴》记丁卯李德裕奉册，李忱即皇帝位。依同月甲子为二十三日推得丁卯为二十六日。",
      "《旧唐书》宣宗纪另有柩前即位的叙述。新君此年仍用会昌纪年，次年正月才改元大中。",
      "chron xuan wu", {xuan: "即皇帝位", dey: "奉册", wu: "前任皇帝"}, [handoff])
event("empress_mother", xuan, "四月", "政治", "宣宗临政，尊生母郑氏为皇太后",
      "本纪与编年记四月初尊郑氏为皇太后。郑氏之前由光王邸的王太妃入尊，生子李忱出自宪宗一支。",
      "武宗与宣宗属叔侄，尊郑太后是新君的母子称礼。懿安郭太后属于另一条宫廷称礼线。",
      "xuan chron hou", {xuan: "尊生母", zheng: "受尊为皇太后"}, [handoff, rites])
event("jingnan", xuan, "四月", "政治", "李德裕出镇荆南，暂留平章事称号",
      "宣宗初以李德裕为荆南节度使，仍带同平章事。白敏中继而进入宰相班列。",
      "先离京出镇，随后转东都、解平章事，数次诏令各有职名。",
      "chron xuan", {xuan: "颁任命", dey: "由中枢出镇荆南", bai: "初入宰相班列"}, [handoff, review])
event("daoists", xuan, "四至五月", "文化", "新朝处分赵归真等道士",
      "编年四月记处赵归真等、流轩辕集；《旧唐书》五月又列刘玄靖等人的说法。书中称谓、人数和日月有出入。",
      "同年编年还记宣宗十月向刘玄静受三洞法，文献应分别读，处分名单与其后宗教活动各有出处。",
      "chron xuan wu", {xuan: "即位后处分数人", zhao: "在编年所记名单中"}, [restore])
event("eastern_temple", xuan, "四月", "文化", "李石奏东都太庙修成，朝廷奉神主入庙",
      "洛阳太微宫久寄唐室神主，殿坏后东都留守李石请在废弘敬寺一带设置太庙。宣宗初听李石报成，迎神主入新庙。",
      "陈商曾议两京可各有庙，又另议东都神主该怎样安置。东都太庙事与长安随后增室分属两处。",
      "xuan chron previous", {xuan: "命奉东都神主祔庙", lishi: "由东都上奏"}, [rites])
event("capital_temples", xuan, "五月", "文化", "长安两街增寺，部分旧寺改名",
      "编年称两街各在原留两寺之外再加八所。《旧唐书》列更名，如青龙改护国、法云尼寺改唐安。",
      "可从功德使所报寺名查看新增、沿用和原留寺的改名。州府复修的条件见次年闰三月诏。",
      "xuan chron", {xuan: "颁赦并准增置"}, [restore, longdong])
event("clergy_register", xuan, "五月", "社会", "祠部恢复给牒，僧尼复隶功德使",
      "《资治通鉴》载僧尼仍归功德使，不再隶主客，获度者重新由祠部发牒。",
      "领牒和主管改隶涉及僧籍，和寺院名额、州府营修可依三项制度分别核对。",
      "chron xuan previous", {xuan: "恢复相关职掌"}, [restore])
event("chuzhou_order", xuan, "五月22日", "社会", "圆仁记楚州宣示复寺敕令",
      "日记在五月条下提到州与节度府的寺额、还俗僧的年龄条件，并记楚州五月二十二日宣敕。",
      "圆仁留下东部州府所闻的尺度。《旧唐书》五月详细列的是京师两街寺名，两种材料的地域和性质不同。",
      "diary xuan chron", {en: "据当地消息记下宣敕日", xuan: "在位时颁相关敕令"}, [restore, route])
event("exiles_seed", xuan, "五月", "经济", "天德、振武准量借粮种给徒流人",
      "赦书节文提到在天德、振武的徒流人，可由所在管内按情形借给粮种，使可耕作立业。",
      "徒流安置落到地方供给。赦文留下借给方式，现存条文没有列实际获得者人数。",
      "xuan", {xuan: "准以当地粮种相助"}, [grain])
event("house_count", xuan, "五月", "政治", "州府交代把户口增减列入考核",
      "宣宗初赦文准观察使、刺史举荐有异政者，也规定交代所载户口能增千户可超迁，逃亡达七百户则一定时期不任使。",
      "户口数字进入考课，所计的是交接册籍。实际人口要结合流动和编户登记看。",
      "xuan", {xuan: "调整官员考课和举荐"}, [grain])
event("ancestor_rooms", xuan, "六月", "文化", "长安太庙恢复代宗室，敬文武并列",
      "礼仪使请恢复代宗神主，以敬、文、武三帝列同一代，在庙东增两室，奏准。",
      "三帝同为穆宗之子，各自仍有庙室。编年区分九代与十一室，可与册立和祭祝读在一起。",
      "chron xuan", {xuan: "从礼仪使奏", wu: "神主列同辈三帝一代", mu: "三帝之父"}, [rites])
event("scrolls_return", xuan, "六月29日", "社会", "丁雄万带回寄存图画与书信",
      "圆仁在登州见到从楚州回来的丁雄万。刘慎言书称两部大曼荼罗因敕牒严切已焚，其余图画、文书得带回。",
      "复寺宣诏与此前的焚毁在同一季节的日记中并见。经像有各自的保存和毁损经历。",
      "diary previous", {en: "记收到的图文及损失", zhang: "曾经办南行船只"}, [route, restore])
event("li_shen_death", xuan, "七月", "政治", "李绅卒于淮南节度任",
      "编年载淮南节度使李绅于七月去世。翌年吴汝纳上诉，其身后在大中二年又遭追夺官告。",
      "李绅卒日、吴氏申诉和追夺分别见于不同年份，须循案卷与纪年依次读。",
      "chron trial xuan", {li: "在淮南节度任去世", appeal: "翌年就旧案上诉"}, [review])
event("uighur_change", xuan, "七月", "军事", "乌介可汗死，特勒捻受立",
      "编年记乌介部众遭离散及饥寒而减少，国相逸隐啜杀乌介，立其弟特勒捻。",
      "此部残众继续在北边史料里出现。编年还另记甘州、安西等处其他回鹘支部。",
      "chron", {xuan: "在位时边事"}, [grain])
event("burial", xuan, "八月", "文化", "唐武宗葬端陵，才人王氏陪葬",
      "编年记八月壬申葬武宗于端陵。《新唐书》称王氏追赠贤妃，陪葬在柏城；编年称贵妃，旧书武宗纪称德妃。",
      "唐端陵在陕西三原徐木原。圆仁旅途中的山陵消息与编年葬日有出入，可按各自记录位置理解。",
      "chron wu hou oldhou tomb diary", {xuan: "在位时行山陵礼", wu: "葬端陵", wang: "陪葬端陵"}, [tomb_reading])
event("five_return", xuan, "八月", "政治", "牛僧孺等五位曾任宰相者北迁",
      "《资治通鉴》在端陵葬事后记牛僧孺、李宗闵、崔珙、杨嗣复、李珏改授较近内地的职位。",
      "这是迁任，去向和职名都不同。书中说李宗闵未能离封州便去世，其余人后续又有不同迁转。",
      "chron", {xuan: "准迁五人", "t_niusengru": "由循州改衡州", "t_lizongmin": "改郴州而未至",
                "t_yangsifu": "由潮州改江州", "t_lijue_tang": "由昭州改郴州"}, [handoff])
event("longdong_start", xuan, "九月", "文化", "荣州龙洞修造见于地方碑记",
      "故宫院刊据旧拓和旧录，把荣州刺史资助营建天王院、开龛的起工系于会昌六年九月。",
      "地方营造的开工与告成有自己的时间表，也留下与寺院产业和参与人相关的信息。",
      "longdong rubbing xuan", {xuan: "在位时的地方造像活动"}, [longdong])
event("lu_in", xuan, "五月至秋", "政治", "卢商由东川入朝，参与中枢",
      "《旧唐书》五月载自东川召为兵部侍郎、同平章事；编年九月又记卢商由判度支任中书侍郎同平章事。",
      "两书记在阙任职和授相官时用语、月次不同，可以和本传的累迁顺序交互读。",
      "xuan chron lu", {xuan: "任用卢商", lu: "由东川入朝"}, [grain, relief])
event("luoyang_transfer", xuan, "九至十月", "政治", "李德裕转东都留守，解平章事",
      "编年九月记改李德裕为东都留守并解平章事。宣宗本纪列在十月。",
      "荆南尚带相衔，此次迁洛时解衔。次年还另有分司与贬潮州的任命。",
      "chron xuan", {xuan: "改授留守", dey: "由荆南迁东都"}, [handoff, review])
event("kyrgyz_delay", xuan, "秋", "政治", "黠戛斯册使因国丧暂未派出",
      "编年说计划中的黠戛斯册使因国丧延宕，此后又有人以路远及回鹘局势为由主张缓行，朝廷交百官议。",
      "这年的朝议暂歇；大中元年另有指定册使的记载，不能仅据任命断定已经抵达。",
      "chron xuan", {xuan: "令百官议册使"}, [handoff])
event("letters_release", xuan, "十月2日", "社会", "圆仁收到经朝廷转回的日本文书",
      "圆仁见自扬州来者，才收到日本太政官、延历寺等文书及有关信物。此前函封经淮南呈长安，宣宗阅后命分付原主。",
      "行记保存了跨海函件由扬州送京再转归原主的路径，也说明个人接获的时间常晚于公文流转。",
      "diary", {en: "收到海外文书", xuan: "令转付原主", li: "先前因函封未开而进呈"}, [route])
event("sacrificial_address", xuan, "十至十一月", "文化", "太庙祝文改称嗣皇帝",
      "编年十月记穆、敬、文、武四室祝文改称嗣皇帝；本纪十一月追记闵庆之议，焦点是穆宗室用皇兄的称谓。",
      "这一称谓处理的是宗庙祭告，和四月迎洛阳神主、六月增长安庙室是三项不同事务。",
      "chron xuan", {xuan: "依礼官建议改祝文", mu: "祝文涉及其庙室"}, [rites])
event("silk", xuan, "十二月", "经济", "官库查弱薄绫绢，追溯州府机杼",
      "判度支崔元式请与户部、盐铁合查左藏库，录弱薄绫纱绢疋段，追查来处，并命毁狭小机杼。朝廷准奏。",
      "此案援引七月禁令，保存了从库藏验收到州府制造环节的做法。",
      "xuan cui", {xuan: "从判度支奏"}, [cash])
event("era", xuan, "正月", "政治", "宣宗郊祀赦天下，改元大中",
      "本纪和编年都记次年正月郊礼后改元，干支分别作戊申、甲寅。圆仁日记也说明是正月间改年号。",
      "846年即位与847年改元各有日期。地方旧号仍见于荣县龙洞题记。",
      "xuan chron diary longdong", {xuan: "郊祀、颁赦并改元"}, [handoff, longdong], year=847)
event("county_term", xuan, "正月", "政治", "诏定县令任须满三十六个月",
      "改元敕文谈到县令屡有未满考期即迁，规定以后须满三十六个月，又讨论近臣的地方从政经历。",
      "留任期限涉及乡里迎送和施政延续，是大中初州县铨选的一项调整。",
      "xuan", {xuan: "以改元敕整饬县令任期"}, [exams], year=847)
event("palace_drought", xuan, "二月", "社会", "京师旱，朝廷减膳停乐并止营缮",
      "编年载因旱减省宫中膳食，停止乐舞及营缮，并有出宫女、纵鹰隼等举措。",
      "同时另令卢商等清理在系狱囚。礼仪、宫廷营造和狱政因此出现在同月。",
      "chron", {xuan: "因旱下命", lu: "同月奉命理系囚"}, [relief], year=847)
event("prison_review", xuan, "二月", "社会", "卢商议宽囚，马植请保留重罪例外",
      "宣宗命卢商与封敖疏理京城系囚。马植反对一概免死，指出官吏枉法犯赃与故意杀人仍应论法，朝廷命两省官再议。",
      "谏官张鹭等也参与，最后朝廷采纳依法论罪的意见。因旱查理冤滞仍需复看各案罪名。",
      "chron ma lu", {xuan: "下令清狱及复议", lu: "主持疏理", ma: "主张复核重罪"}, [relief], year=847)
event("exam_847", xuan, "二月", "文化", "魏扶初榜另报三人，韦琮覆考准及第",
      "魏扶先报取三十三人，另列封彦卿、崔琢、郑延休，因父兄位重未取。韦琮奉命覆考后，敕许三人及第。",
      "朝廷要求此后依例放榜，确有请托按官制追究。也恢复及第后杏园宴集。",
      "xuan previous", {xuan: "命覆考并裁定"}, [exams], year=847)
event("longdong_inscription", xuan, "二月10日", "文化", "荣县龙洞弥勒像记题作会昌七年",
      "《李栖元等造弥勒像记》在清拓与旧录中留有会昌七年二月十日的纪年，相当于大中元年。",
      "故宫院刊把题记与相邻龛位、旧拓对读。这个刻年保存了旧号用法，朝廷正月已改用大中。",
      "longdong rubbing xuan diary", {xuan: "题记年份对应其大中元年"}, [longdong], year=847)
event("deyu_adviser", xuan, "二月", "政治", "李德裕改太子少保，分司东都",
      "宣宗将原任东都留守的李德裕改为太子少保、分司东都。同月还命郑亚出桂州。",
      "二月仍在东都分司，后来贬潮州另有诏及案情复核。连续迁转可分开查验。",
      "xuan chron", {xuan: "颁分司命", dey: "名职改而仍居东都"}, [review], year=847)
event("temple_provinces", xuan, "闰三月", "文化", "诏准州府旧寺依条件复修住持",
      "本纪、编年都载大中元年闰三月复寺诏。会昌五年并省的寺院，遇有旧僧能修葺者，可仍住持，所司不得禁止。",
      "诏文涉及修创条件，长安前一年上报的增寺名册可另查。荣县龙洞造像的开工和题刻另有地方纪日。",
      "xuan chron longdong", {xuan: "颁州府营修诏"}, [restore, longdong], year=847)
event("blocked_passage", xuan, "闰三月", "社会", "登州造船已成，圆仁改由近海向南",
      "日记载张咏所筹船于二月完工，闰三月因赴新罗使者提出当地不得差船送客过海，原定渡海搁置。圆仁改雇船走沿海。",
      "官府介入渡海，候船者还得重筹船资。按日记，圆仁先打算从明州寻日本船，之后又调整路线。",
      "diary", {en: "改走密州、楚州方向", zhang: "筹船、送别"}, [route], year=847)
event("fighting_xi", xuan, "五月", "军事", "张仲武在东北出兵击奚",
      "《资治通鉴》记幽州节度使张仲武大破诸奚。后续回鹘纪事还提到原依附奚的部分回鹘人乏粮迁散。",
      "编年记录由幽州出兵及其对周邻群体的后果，军众和普通行旅仍可分读。",
      "chron", {xuan: "在位时的东北边事", "t_zhangzhongwu": "幽州节度使"}, [grain], year=847)
event("river_mouth", xuan, "五月24日", "社会", "逆风阻圆仁船入淮口，行粮告尽",
      "圆仁船途中因风浪数度停泊。五月二十四日到淮口遇逆风，未能入淮，所备行粮吃尽。到六月初才趁潮前行。",
      "沿海旅程依赖潮汐、候风和船粮。日记以逐日记述留下行旅期限难以预定的例子。",
      "diary", {en: "途中因风浪断粮"}, [route], year=847)
event("chuzhou_lodging", xuan, "六月5日", "社会", "圆仁入住楚州新罗坊公廨",
      "刘慎言遣人迎接并搬运衣笼，安排圆仁入住公廨。圆仁在此获知原想追赶的明州船已先走，另借新罗海商消息转向。",
      "公廨、译语与船商让接应连成一线。圆仁后来重新向乳山、赤山找候船地点。",
      "diary", {en: "在新罗坊转求归船"}, [route], year=847)
event("kyrgyz_envoy", xuan, "六月", "政治", "李业受命为黠戛斯册使",
      "宣宗本纪和编年六月任鴻胪卿李业为册使，拟册黠戛斯英武诚明可汗。",
      "前一年曾因国丧缓议。此条可确认派使的任命及拟册称号，到达经过应另查。",
      "xuan chron", {xuan: "授册使"}, [handoff], year=847)
event("ship_reunion", xuan, "七至八月", "社会", "圆仁在乳山会船，登州重见张咏",
      "七月二十日圆仁在乳山长淮浦见金珍等船，次日在登州境张咏上船相看。八月日记还载张咏赠行物。",
      "从楚州求船到登州登船经历多次书信与改雇。八月十五日圆仁又记剃发重披僧衣。",
      "diary", {en: "换船并候渡", zhang: "上船相见并馈行物"}, [route], year=847)
event("palace_relatives", xuan, "八月", "文化", "雍和殿、亲亲楼建成，用于会聚宗室",
      "神策军奏百福殿修成，新殿名雍和、楼名亲亲，营作若干廊舍，供诸王子孙会聚。",
      "编年把雍和殿系于诸王居处十六宅。家族聚会与太庙祝文分别面对在世皇亲和祖先祭祀。",
      "xuan chron", {xuan: "营建后与诸王会聚"}, [rites], year=847)
event("ennin_crossing", xuan, "九月2日", "社会", "圆仁从赤山一带出海东行",
      "九月二日船从赤浦出海，行经新罗西南群岛附近。日记沿途记山形、风向和停泊。",
      "此前自楚州至乳山仍在唐沿岸，真正渡海从赤山附近出发计起。",
      "diary", {en: "从唐出海", zhang: "此前在登州帮助候船"}, [route], year=847)
event("ennin_lands", xuan, "九月10日", "社会", "圆仁在日本肥前松浦一带泊岸",
      "圆仁日记把日本肥前松浦一带的停泊系于九月十日；十七日又移泊博多湾一带。",
      "在肥前泊岸与十九日住进鸿胪馆分别有日记条目，保留海路终段的几个节点。",
      "diary", {en: "记肥前泊岸"}, [route], year=847)
event("ennin_lodges", xuan, "九月19日", "社会", "圆仁在博多入住鸿胪馆",
      "日记称九月十八日船至鸿胪馆前，十九日伴同船诸人入馆，后来又记冬衣和口粮支给。",
      "鸿胪馆是归船进入日本官府接待后的住宿地。十日松浦泊岸在前，十九日入住在后。",
      "diary", {en: "记入馆与接待"}, [route], year=847)
event("wu_petition", xuan, "九月", "政治", "吴汝纳申诉，请召原覆按官对辨",
      "吴汝纳以上一任永宁县尉身份进京替弟吴湘申冤，请召崔元藻等对辨。朝廷下御史台核实。",
      "本纪与编年均有九月上诉。既有当事人家属陈词，又有原覆按官的报告，后续处分另列。",
      "chron trial xuan", {appeal: "上诉并请召崔元藻", xuan: "命御史台查实", xiang: "原案当事人", dey: "被吴汝纳指陈"}, [review], year=847)
event("wu_report", xuan, "十二月", "政治", "御史台报吴湘覆按结果，编年记李德裕贬潮州",
      "编年称御史台录崔元藻所列材料，报告与吴汝纳所述相符，随后李德裕贬潮州司马。宣宗本纪把李德裕贬命另系七月。",
      "御史台的意见见编年十二月；下一年另追问参审诸官，并有李绅身后处分。",
      "chron xuan trial", {xuan: "朝廷问案和颁处分", appeal: "先前上诉", dey: "改贬潮州", xiang: "案情再获核查"}, [review], year=847)
event("posts_restored", xuan, "十二月", "经济", "吏部奏复增州县官三百八十三员",
      "编年记会昌四年所减的州县官内，大中元年复增三百八十三员。",
      "这是此次复增人数，与会昌年间多次裁员奏报的数字和口径分别保留。",
      "chron previous", {xuan: "在位时准复增吏员"}, [cash, "v290_obj_finance"], year=847)

chapters = {
    zheng: [
        ("从丹阳到掖廷", "《新唐书》称郑氏为丹阳人，又载她可能本姓尔朱。她早年在李锜家，李锜败亡后入掖廷，曾在懿安郭氏身边侍奉。郑氏的家世细节由后出的传记保存，原姓异说可以并列，传中关于相者预言生天子的故事属于叙事传统。时任镇海节度使李锜于元和初起兵后败亡，这场变故改变了家中侍人郑氏的处境。", "hou oldhou", "empress_mother", [xian, xuan, "t_guo_yian"]),
        ("光王邸的王太妃", "郑氏的儿子李怡生于元和五年，到长庆元年封光王。后妃传记郑氏在儿子为光王时称王太妃。这两条年月分别来自皇帝本纪和后妃列传。此时宫廷里的郭氏已因穆宗即位得到更高尊号，两支各有亲子与宫中礼位。", "xuan hou", "uncle_regent", [xian, xuan, mu]),
        ("会昌六年的称礼变化", "武宗病重后，以光王为皇太叔，令权领军国政事，李怡改名忱。宣宗三月即位，四月尊郑氏。几道文书分别处理继承、新君听政和母亲的名位。沿本纪与编年分读，可把三月到四月的册立与宫中称礼接起来。", "xuan chron hou", "enthronement empress_mother", [wu, xuan, dey]),
        ("大明宫中的奉养", "后妃传称郑氏不愿另居，宣宗在大明宫奉养，并亲往省候。家族另一支的懿安郭氏也仍在宫廷生活。史家把旧日在郭氏身边的经历和之后两位太后的嫌隙相连，这部分多由传记转述，公开能核的是各人的尊号、奉养和祔葬礼议。郭氏是穆宗生母，也是敬、文、武三宗的祖母。", "hou oldhou xuan", "empress_mother sacrificial_address", [xuan, "t_guo_yian", mu]),
        ("郑光怎样见于外家记录", "《资治通鉴》大中元年记宣宗任命金吾大将军郑光为平卢节度使，称其为郑太后之弟、润州人。外戚关系可以依这条记载核认。郑光另有地方任职和朝廷恩赐的记录，官衔所指向的事务，需要和传中家属礼遇一起读。", "chron hou", "empress_mother palace_relatives", [xuan, bai]),
        ("身后谥号与景陵旁园", "懿宗即位后尊祖母郑氏为太皇太后。后妃传说咸通三年设宴奉养，六年去世，上谥孝明，葬景陵旁园。郑氏经历王太妃、皇太后、太皇太后，再得后谥。她在位号的变化和儿子、孙子相继即位有关，陵葬单列于此。", "hou xuan", "empress_mother sacrificial_address", [xuan, xian, "t_yizong"]),
    ],
    wang: [
        ("邯郸出身与潁王邸", "《新唐书》说王氏是邯郸人，十三岁入宫，善歌舞，穆宗将她赐给当时的潁王。记载没有留下可核的家世、姓名全称或生年。传中年岁与称谓留下从宫中到王邸的大致经历，武宗本纪另可看李瀍早年受封的年代。潁王也写作颍王，王号见于武宗即位前。", "hou oldhou wu", "renames", [wu, mu]),
        ("从王邸到才人", "武宗在开成末承位，王氏后来为才人。传中有她参与劝佐、武宗尤为亲近的叙事，对她在权力交接时具体做了什么，正文所据材料语焉不详。能清楚核对的是入宫早、先在王邸、后有才人名位这一组记载。才人是内廷已有的位号，史书在写到武宗去世时仍如此称呼她。", "hou oldhou wu", "uncle_regent", [wu, xuan]),
        ("传中为何写骑装与围猎", "后妃传写武宗游猎时王氏曾随行，骑装与武宗近似，旁观者难分。此段来自史传，有其叙事用意。它让人看到才人出入游猎场合的一种记录，也给人物的公开活动和后宫品秩提供了两个不同观察角度。这类叙事较少留下围场、时日，人物档案只把它列在本传见闻中。", "hou wu", "renames wuzong_death", [wu, dey]),
        ("立后之议止在哪里", "《新唐书》说武宗有意立王氏为皇后，李德裕以她无子、家世不显为由奏止。立后受皇帝意向、相臣议礼和家世等条件牵动。本传所记是曾有人讨论及未行的结果，王氏在武宗生前仍以才人见载。", "hou chron", "wuzong_death", [wu, dey]),
        ("武宗病重时的宫内记载", "王氏本传写她在武宗病中侍侧，并有个人忧虑的表述。武宗本纪、编年各自记录病重和去世年月，宫内对话则见于传记，缺少她本人留下的文字。三月丧、八月葬可确证，宫内往还应按史家记述的限度理解。", "hou wu chron", "wuzong_death burial", [wu, xuan]),
        ("端陵陪葬与三种封号", "《新唐书》作贤妃，《旧唐书》武宗纪作德妃，后妃传题名作贤妃，《资治通鉴》作贵妃。两种以上材料都保存了陪葬端陵的关系。端陵在今三原徐木原；柏城见于传与编年，至于王氏墓的具体位置，现有资料还不足以细定。", "hou wu oldhou chron tomb", "burial", [wu, xuan]),
    ],
    lu: [
        ("从幕府文书进州县", "卢商字为臣，范阳人。元和四年中进士，又登书判拔萃科。早年在宣歙、西蜀幕府作从事和记室，入朝后任郎官并做过河南县令。科第、幕府文案到县政是他入仕的几个环节，也为后来的户部、度支差遣积累了经验。", "lu", "party_grain", [wu, xuan]),
        ("苏州盐课怎么改", "开成初卢商任苏州刺史。传说地方苦于盐法烦琐及吏人侵渔，他核实户数、量实际所需而售，拿掉不合适的硬额。传记称州中以为便利，岁课上升，并记盐铁使以之上报。具体收入缺逐户数字，借这条可见地方如何承接盐政。本传还说卢商经此受举，改任润州刺史并领浙西团练观察，盐课成绩也影响了他之后的职务。", "lu", "cash_pay exiles_seed", [mu, xuan]),
        ("从泽潞供军到党项粮计", "泽潞用兵时，卢商判度支兼供军，先面对跨太行数镇的运输。会昌六年在中央筹备党项方向军食，他奏选度支郎官赴有粮州郡先计支给。两个地点的记载合起来，让人看到朝廷怎样估算军需并派官核计。为泽潞供军时，传中特别提到运输跨涉周围六七镇，可以看出这项差遣的地域范围。", "lu wu", "party_grain border_command", [wu, dey]),
        ("东川入朝与相位", "卢商平泽潞后出任东川节度使。宣宗代立后召入朝，任兵部侍郎，随后在相府任职，后来兼工部尚书。本纪在五月列任命，编年秋季又以中书侍郎名位记入相，任职的具体时点可按两种官书的排列分别对照。", "lu xuan chron", "lu_in luoyang_transfer", [xuan, dey]),
        ("旱中一项宽囚建议", "大中元年京城旱，宣宗命卢商和御史中丞封敖疏理系囚。卢商的办法趋宽，马植请复核官吏犯赃和故杀，也有谏官后续议论。结果保留重罪依法处置。相臣可以督办检狱，案件处置仍经大理卿及两省议论再裁。", "chron lu ma", "palace_drought prison_review", [xuan, ma]),
        ("外任鄂岳与晚年召还", "本纪记卢商大中初出为鄂岳观察使，本传还记就加检校兵部尚书。大中十三年他以病求代，召为户部尚书，途中卒于汉阴驿。其仕途由州县盐务、军储枢纽至中枢刑政，可以沿这些具体差遣了解晚唐官员的流转。", "lu xuan chron", "lu_in prison_review", [xuan, ma]),
    ],
    ma: [
        ("制策出身与州郡任职", "马植是扶风人，元和十四年登进士第，又中制策。早年曾为寿州团练副使与秘书省校书郎，后来升任饶州刺史。文书与州郡事务为他转入安南积累经历，官位顺序可沿本传查见，科第年月与边地奏报各有条目。", "ma", "county_term", [xian, xuan]),
        ("安南奏改武陆为州", "马植任安南都护期间，向朝廷报告辖内羁縻州首领的情况，提出让武陆升州并任其首领为刺史，得到批准。他又奏报陆州界废珠池复见珍珠。二者分别涉及地方官号与区域物产，主要依据是地方长官向朝廷的陈奏。传文并记他随后转任黔中观察使，意味着安南之任属于他较早的一段边地履历。", "ma", "kyrgyz_delay exiles_seed", [wu, xuan]),
        ("大理卿与因旱理狱", "会昌年间马植由黔中入朝任大理卿。大中元年遇旱，卢商等建议广予宽宥。马植以故杀、官吏犯赃等为例奏请分办，五品以上两省官参与议论。史料保存了奏答双方的主要考虑，也记谏官援引马植意见。对大理卿而言，重罪是否照赦例处置，需要同掌狱中枢与审官反复核议。", "ma chron", "prison_review palace_drought", [lu, xuan]),
        ("改掌盐铁的月次异文", "其本传写宣宗即位后由大理卿迁刑部侍郎，掌诸道盐铁转运，后迁户部侍郎并入相。本纪在会昌末列盐铁、平章事，编年于大中元年宽狱事下仍称他为大理卿。职务大势可以对读，具体授官月份保留纪传差别。", "ma xuan chron", "prison_review lu_in", [bai, xuan]),
        ("白敏中的用人背景", "马植本传把他的升迁和白敏中、李德裕之间的分歧相联系，编年也有近似解释。这样的记述能说明时人如何观察任用，却不能从个别升迁倒推所有政见同异。刑狱奏答保存下来的具体问题仍可独立核读。", "ma chron", "jingnan prison_review", [dey, bai]),
        ("出相之后的州镇差遣", "按本传，白敏中罢相后马植也移太子宾客、分司东都，过数年又出镇忠武，大中末为宣武节度使，卒于汴州任所。其经历串起安南和黔中的地方政务、中央法司、财赋与藩镇，可从各官在不同地点的实际差事理解。", "ma chron", "prison_review luoyang_transfer", [bai, xuan]),
    ],
    appeal: [
        ("吴湘案之前可知的任职", "宣宗本纪和《资治通鉴》都称吴汝纳为前永宁县尉。他后来以此身份到朝廷替吴湘陈冤。现存官书记载多从申诉开始，相关早年仕履有限。《旧唐书》李绅传下有不少案卷和家属处置文字，能把兄弟二人的经历接起来。同一本纪把吴汝纳自陈和翌年御史台所奏的多人罪状分开写下，分别保留陈诉和调查阶段的信息。", "xuan trial chron", "wu_petition", [xiang, li]),
        ("他替弟弟争的是哪些问题", "吴湘在江都任县官，原案牵涉程粮钱、与颜氏成婚及赃额该如何计。御史覆按对颜悦家世、婚案事实及罪刑有异议，朝廷仍在武宗时判死。吴汝纳后来申诉，认为原审及中枢裁断造成冤屈，双方观点各有案文出处。", "trial chron", "@v291_xiang_review wu_petition", [xiang, li, dey]),
        ("为什么要请原覆按官当面核对", "吴汝纳请召崔元藻等对辨，因为他参与过淮南覆按，也有自己的书面意见和访得材料。此前的覆按人曾因处置这个案子迁贬，复召才使两套案词并列判断。宣宗下御史台，正式调查由此继续。", "chron xuan trial", "wu_petition wu_report", [xiang, xuan]),
        ("颜氏家中的处境", "旧书李绅列传还载吴湘妻颜氏及家人因案受牵连、被送离旧居。宣宗朝的复问文书追到淮南、属县以及相关衙吏的供词。从家属行程能看到裁断影响不止于吴湘本人，也能看出本传叙述为何包含许多小人物。三司还曾追问此前的淮南判官及押送家属者，办案与看押各有经手官吏。", "trial xuan", "@v291_wu_xiang_charge wu_petition", [xiang, li]),
        ("御史台覆报怎样落到迁贬", "《资治通鉴》在大中元年十二月记御史台覆报，认为与吴汝纳陈词相合，接着是李德裕贬潮州。宣宗本纪在七月已列贬官、九月再记上诉，所以关于迁贬的月次须保留异文。申冤、覆核、处分的文书都有各自的作用。", "chron xuan trial", "wu_petition wu_report", [dey, xuan]),
        ("再往下读大中二年的问责", "大中二年又对李回、郑亚等有处分，并追夺李绅三任官告。吴汝纳获准申诉使前案进入新的核查程序；此时宰相政治与官员迁转也同时发生。把复核查出的事实、处分诏书和史家对党争的阐释并读，能辨每种文字所能说明的事情。", "xuan chron trial", "wu_report li_shen_death", [xiang, li, dey, xuan]),
    ],
    zhang: [
        ("圆仁称他为张大使", "张咏的名字和职事主要从圆仁《入唐求法巡礼行记》可见。日记称他勾当新罗使同十将，也简称张大使，与登州一带新罗居民、海商及来往渡船有诸多接触。记录从来访者角度写地方人，张咏的家世、其他官历仍缺少可核材料。", "diary", "@v291_ennin_coastal ship_reunion", [en, wu]),
        ("文登等待归船的日常", "圆仁从长安东至登州时已改俗服，住在文登一带候船。张咏相助接洽居住、往来文书，日记也记求过所没有顺利获准的情况。过所是通关文凭，安排候船、请文书与当然能出海之间尚隔官府许可和船期。", "diary previous", "@v291_ennin_coastal blocked_passage", [en, wu]),
        ("寄存经幡怎样取回", "会昌六年初，张咏家人高山带楚州刘慎言书至文登，说明当地搜焚后的寄存物情形。圆仁托丁雄万南行，张咏帮忙经办船事，直至三月才发船，六月才有回信与带回的文书图画。消息、人员和寄存物各有一段水路。", "diary", "xinhae scrolls_return", [en, wu, xuan]),
        ("造好的船为什么仍走不了", "自会昌六年冬至大中元年二月，张咏筹造送船。闰三月，新罗告哀使团经过时此事被驳，日记明确说送出海之议没有成。张咏于是送别，由圆仁另雇沿海船向密州方向走，原有安排遇到跨海公事上的限制。这次雇船先用了十七端布来运衣物，随后换乘往楚州的船，又另商以绢给船资。", "diary", "blocked_passage chuzhou_lodging", [en, xuan]),
        ("在登州重新上船相看", "圆仁返回乳山寻到金珍船后，又在登州境与张咏相见。日记说张咏来船上相看，船上人还在当地办粮，准备出海。八月张咏送行路用之物。准备出海。八月张咏送行路用之物，日记说另有清单。七月候风期间，圆仁还曾托人走陆路寻找金珍的船。可把初次筹船、原案中止、后来另外登船三次接触分别读清。", "diary", "ship_reunion ennin_crossing", [en, xuan]),
        ("消息为什么绕经几处海港", "此前圆仁听说赴明州的日本人已经出发，从楚州又致信通知苏州来的金珍等人，后来在乳山会船，再到赤山候风。张咏与楚州的刘慎言先后接应，日记给出的细节能让人看到晚唐沿海坊市、驿传和商船怎样接续一程。", "diary", "river_mouth chuzhou_lodging ship_reunion ennin_crossing", [en, xuan]),
    ],
    xuan: [
        ("从会昌六年走到大中元年", "光王李怡于会昌六年受命皇太叔、改名忱，武宗去世后即位，仍用会昌纪年到年末。次年正月改元。四月尊生母为太后，五月长安增寺，之后礼院议太庙等事，各有具体月次。先把两年分开，便能沿在位事件读出变化的次序。", "chron xuan hou", "uncle_regent enthronement era empress_mother", [wu, zheng, dey]),
        ("京师复寺和州府复修", "会昌末的并省曾影响僧籍、铜钱、寺舍、田产及养病坊。宣宗的复寺先出现于五月长安两街，次年闰三月又有州府修复条件。荣县龙洞的题记和圆仁日记记录地方的工程与旧号，可与中央敕书放在一处查看。", "xuan longdong diary previous", "capital_temples temple_provinces longdong_inscription", [wu, en, zhang]),
    ],
    en: [
        ("二月造船与闰三月改道", "大中元年张咏所筹船做成，原想从文登送圆仁归国，闰三月此议中止。圆仁改沿密州、楚州，五月遇逆风粮尽，在六月五日靠新罗坊接待渡过一段困难。日记还留了等待回信及改雇船主的细节，从楚州再北上方舆各有经停。", "diary", "blocked_passage river_mouth chuzhou_lodging", [zhang, xuan]),
        ("归船为何有三个九月日期", "圆仁书中九月二日从赤山过海，十日到肥前松浦一带，十八日到鸿胪馆前、十九日入住。中途经新罗西南一带的岛屿候风，抵日之后还记官库给四十四人治冬衣和州府给米。航海、入港和官府接待分得清楚。", "diary", "ennin_crossing ennin_lands ennin_lodges", [zhang, xuan]),
    ],
    dey: [
        ("出镇、分司和潮州之贬", "四月出荆南时李德裕仍带平章事，随后改东都留守并解相衔。大中元年二月又换太子少保分司。吴汝纳在宣宗朝申诉后，编年把御史台覆核和贬潮州写在十二月，宣宗本纪所列月次不同。数次迁转和狱案处分可依文书分读。", "chron xuan trial", "jingnan luoyang_transfer deyu_adviser wu_report", [bai, xuan, appeal]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v292_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=sources(keys)))
    extend(article, "sources", [ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (wu, lu, "按州筹计军粮的度支使", "会昌时用卢商经办军需的皇帝", "武宗本纪记先派郎官赴有粮州郡计支。", "wu lu"),
    (wu, wang, "入潁王邸、后为才人的王氏", "王氏由王邸侍奉至即位的皇帝", "王氏后来陪葬端陵。", "hou wu chron"),
    (wu, zhang, "会昌末协助圆仁候船的登州官员", "圆仁东行候船时在位的皇帝", "日记留下张咏协助取寄存物和通行文书的记载。", "diary"),
    (xuan, zheng, "在大中初受尊的生母", "尊郑氏为皇太后的儿子", "四月辛未听政时尊母为皇太后。", "hou xuan chron"),
    (xuan, wang, "受宣宗追赠、陪葬端陵的武宗才人", "即位后追赠王氏的皇帝", "官书对追赠品秩有异文。", "hou wu chron"),
    (xuan, zhang, "在登州筹船的地方官员", "张咏筹船时在位的皇帝", "圆仁日记记会昌末筹船及大中元年赠路物。", "diary chron"),
    (xuan, en, "大中元年渡海的日本僧", "圆仁渡海归国时在位的皇帝", "圆仁此前在登州收到宣宗朝复寺和转付书状的消息。", "diary xuan"),
    (xuan, lishi, "奏东都太庙修成的留守", "命洛阳太庙迎主的皇帝", "李石兴工始于会昌末。", "xuan previous"),
    (xuan, li, "宣宗初去世的淮南节度使", "李绅去世时在位的皇帝", "次年御史台重新查问吴湘案。", "chron trial"),
    (xuan, lu, "大中初理狱的宰相", "任卢商参与中枢的皇帝", "卢商曾任苏州刺史、东川节度使。", "lu chron xuan"),
    (xuan, ma, "主张按罪情复核的法司大臣", "令两省参议宽狱的皇帝", "马植对一概释免重囚有异议。", "ma chron"),
    (xuan, appeal, "为弟陈冤的前县尉", "受理吴氏陈诉并命复核的皇帝", "由御史台再问原案。", "trial chron xuan"),
    (lu, ma, "对宽狱办法有保留意见的大理卿", "奉诏疏理京城系囚的宰相", "两人的奏议同见编年大中元年。", "chron"),
    (en, zhang, "在登州接应候船的张大使", "离唐前在文登候船的日本僧", "日记载张咏曾造船、复于登州来船相见。", "diary"),
    (appeal, xiang, "被审判的弟弟", "为弟弟申诉的兄长", "吴汝纳的申诉见宣宗本纪。", "xuan trial chron"),
    (dey, appeal, "请求重审吴湘原案的申诉人", "申诉中被指陈的原宰相", "其在潮州的贬命见于相关纪传。", "trial chron xuan"),
]
period = "会昌末至大中初"
pairs = {(left, right) for left, right, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for left, right, role, inverse, note, keys in relations:
    data["associations"].append({"from": left, "to": right, "role": role, "inverse": inverse, "period": period,
                                 "note": note, "sources": sources(keys)})

family = [
    (xuan, zheng, "mother", "本纪载宣宗生母为郑氏，宣宗即位后尊为皇太后。", "xuan hou chron"),
    (zheng, xian, "spouse", "郑氏在宪宗内廷生光王，后来经追谥称孝明皇后。", "xuan hou"),
    (wang, wu, "spouse", "王氏入潁王邸，武宗朝为才人，身后获追赠并陪葬端陵。", "hou wu chron"),
]
existing_links = {(row["from"], row["to"], row["kind"]) for row in data["familyLinks"]}
for left, right, kind, note, keys in family:
    if (left, right, kind) not in existing_links:
        data["familyLinks"].append({"from": left, "to": right, "kind": kind, "note": note, "sources": sources(keys)})

for pid, people in [(wu, [lu, wang, zhang]), (xuan, [zheng, wang, lu, ma, appeal, zhang, en, lishi, li])]:
    ctx = tables["reignContexts"][pid]
    extend(ctx, "people", people)
    extend(ctx, "sources", sources("wu xuan chron diary"))

for key, objects, keys in [
    ("v91t_dazhong_recovery", [restore, rites, longdong], "xuan chron longdong"),
    ("v91t_dazhong_finance", [grain, cash, relief], "xuan chron wu"),
    ("v43t_dazhong_reversal", [handoff, review], "xuan chron trial"),
    ("v291_ennin_coastal", [route], "diary"),
    ("v291_xiang_review", [review], "xuan chron trial"),
    ("v291_care_houses", [restore], "xuan chron"),
    ("v291_exam_recheck", [exams], "xuan previous"),
    ("v291_mint_order", [cash], "wu coin"),
    ("v290_posts_audit", [cash], "chron"),
]:
    old = tables["events"][key]
    extend(old, "objects", objects)
    extend(old, "sources", sources(keys))

data["version"] = 266
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
