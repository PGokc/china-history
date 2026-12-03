#!/usr/bin/env python3
"""Document law, waterways and local administration in 850–851."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (267, 268)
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
    return key[1:] if key.startswith("@") else "v294_" + key


refs = dict(earlier="v292_xuan", manifesto="v291_ann", qin="v293_chron", fields="v293_ann")
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八下·大中四、五年", "https://zh.wikisource.org/wiki/舊唐書/卷18下#大中四年", "载流人期满放还、申案刻石、刘瑑进法书、财务交代与 851 年地方政务。"),
    ("chron", "《资治通鉴》卷二百四十九·大中四、五年", "https://zh.wikisource.org/wiki/資治通鑑/卷249", "载党项招抚、沙州防御使、裴休盐铁转运、孙樵论修寺与州县寺舍调整。"),
    ("compare", "四库本《旧唐书》卷十八下·考证", "https://zh.wikisource.org/wiki/舊唐書_(四庫全書本)/卷018下", "可核魏扶卒、罢相异文，以及幽州张直方、周綝、张允伸继任的不同记法。"),
    ("liu", "《旧唐书》卷一百七十七·刘瑑", "https://zh.wikisource.org/wiki/舊唐書/卷177#劉瑑", "载刘瑑编制敕、分门、议刑轻重及入相履历，条数与宣宗本纪记法不同。"),
    ("ling", "《旧唐书》卷一百七十二·令狐绹", "https://zh.wikisource.org/wiki/舊唐書/卷172#子_綯", "可查令狐绹由湖州刺史入翰林、入相、后来出任藩镇的履历。"),
    ("ling_new", "《新唐书》卷一百六十六·令狐绹", "https://zh.wikisource.org/wiki/新唐書/卷166", "补录令狐绹宣宗朝问政和懿宗朝淮南任职。"),
    ("cui", "《旧唐书》卷一百七十六·崔龟从、魏謩", "https://zh.wikisource.org/wiki/舊唐書/卷176", "载二人礼官与史官经历，崔氏续《唐历》卷数与本纪异。"),
    ("zhang", "《旧唐书》卷一百八十·张允伸", "https://zh.wikisource.org/wiki/舊唐書/卷180#張允伸", "载卢龙衙将继任、授旌节、地方积储及其子接任。"),
    ("bai", "《旧唐书》卷一百六十六·白敏中", "https://zh.wikisource.org/wiki/舊唐書/卷166", "载白敏中在武宗朝入翰林、宣宗朝入相及出镇邠宁。"),
    ("pei", "《旧唐书》卷一百七十七·裴休", "https://zh.wikisource.org/wiki/舊唐書/卷177#裴休", "载漕运十条、茶税二十条、县令兼董漕事及运费，运量口径和《通鉴》不同。"),
    ("sun", "孙樵《复佛寺奏》", "https://zh.wikisource.org/wiki/復佛寺奏", "见孙樵以户数、兵饷与工役批评修寺，其数字属于奏议推算。"),
    ("gazette", "孙樵《读开元杂报》", "https://zh.wikisource.org/wiki/讀開元雜報", "作者自记大中五年写成，述在襄汉得文书、核对《开元录》及补缺正讹。"),
    ("sun_preface", "《唐孙樵集》自序", "https://zh.wikisource.org/wiki/唐孫樵集_(四部叢刊本)/序", "孙樵自述大中九年及第，并记后来职方郎中等经历。"),
    ("stele", "故宫博物院·圭峰定慧禅师碑", "https://www.dpm.org.cn/collection/impres/234182.html", "著录明拓本及图版。原碑大中九年立，裴休撰并书，柳公权篆额，邵建初刻字。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


xuan, wu, ma, bai, pei, wei, weibo, ling_f, zhong, gui, wan = (
    "t_xuanzong_late", "t_wuzong", "t_mazhi_tang", "t_baiminzhong", "t_peixiu_tang", "t_weimo_tang",
    "t_weibo_tang", "t_linghuchu", "t_zhangzhongwu", "t_zhangyichao", "t_wanshou_princess",
)
liu, sun, ling, cui, zhang = (
    "t_liuzhuan_tang", "t_sunqiao_tang", "t_linghutao_tang", "t_cuiguicong_tang", "t_zhangyunshen",
)
profiles = [
    (liu, "刘瑑", "刑部侍郎，编纂大中法书", "开成初中进士，历中书舍人、刑部侍郎。宣宗朝分门汇编历年制敕，评定条文轻重，后出守宣武、河东并任宰相。", None, "liu chron ann", "刘瑑怎样把历年制敕编成可用的法书"),
    (sun, "孙樵", "晚唐古文作者，留有论复寺与读旧报之文", "自称关东人。大中五年论修寺劳费并记读开元旧文书，自序称大中九年进士及第。僖宗时曾任职方郎中。", None, "sun gazette sun_preface chron", "孙樵怎样用旧文书谈晚唐民力"),
    (ling, "令狐绹", "由翰林入相，曾为宣宗答问官员名籍", "令狐楚之子，太和年间进士。由湖州刺史召入翰林，大中四年拜相。宣宗去世后外任，懿宗朝曾镇淮南。", ling_f, "ling ling_new chron ann", "令狐绹从史馆到宣宗的宰相班列"),
    (cui, "崔龟从", "通礼学，曾掌财计并续修《唐历》", "清河人，历太常博士、史馆修撰和户部侍郎。大中时入相，监修国史，主持续修柳芳《唐历》。", None, "cui ann chron", "崔龟从的礼议、官本钱与修史"),
    (zhang, "张允伸", "从卢龙牙将到幽州节度使", "范阳人。在张仲武等节度使时任军职，周綝卒后由军中推为留后，获唐廷旌节。后来在卢龙任职约二十年。", None, "zhang ann chron compare", "张允伸如何从军中留后成为卢龙节度使"),
]
for pid, name, call, summary, parent, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=parent, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=sources(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=sources(keys))

law, petitions, exile, boats, animals, border, temple, news, history, accounts, stele, lulong = [
    eid("obj_" + key) for key in ("law", "petitions", "exile", "boats", "animals", "border", "temple",
                                 "news", "history", "accounts", "stele", "lulong")
]
guides = [
    (law, "刘瑑的《大中刑法统类》怎样编成", "二千一百六十五条与二千八百六十五条", [xuan, liu, ma], "doc.text", "ann liu", [
        ("先分律与历年制敕", "州县断案除了用律，还会查后来颁过的制敕。刘瑑选择仍可用的制敕，分门比较轻重，以便审案人查找。大中五年四月所上是汇编奏报，可以从本纪看到他的工作范围。"),
        ("两种条数为什么要保留", "《旧唐书》宣宗本纪记二百二十四年、六百四十六门、二千一百六十五条；刘瑑本传记二百四十四年、六百四十六门、二千八百六十五条。类别数相同，历年和条数互异，两处各按原载记。"),
        ("怎样与州县案牍相接", "大中四年有写明案情、减少牵强援引的敕令，又命在州府刻申案条目。早期《唐律疏议》、后来历年敕汇编与州府申案格式各有用途，可以沿文书种类分别了解。"),
    ]),
    (petitions, "唐代州县判案怎样写成案牍", "十一件申案条目、实写罪状和御史复勘", [xuan, liu, wei], "doc.text", "ann liu fields", [
        ("粉壁文字为何改刻石", "太和年间刑部曾把申报刑案的十一件条目下到州府，书于录事参军食堂粉壁。大理卿刘蒙认为壁字日久漫灭，州县案书多违漏，850年奏请改刻石，使吏员在会食处随时查看。"),
        ("写罪状时须直指何事", "同年四月朝廷要求书罪定刑应明确所犯事由，禁止用含混文辞曲折援引法条。刑部还复核盗赃量刑所依旧敕。现有敕诏可见规则争议，刑案监司能否照做仍须看具体案卷。"),
        ("上诉案件又由谁复核", "八月御史台考虑直接派御史的劳费，改请由观察使幕中有宪衔的判官查办，并规定有查冤成绩者可被举荐。吴湘案的三司复审可供对看，但属于另外一起案件。"),
    ]),
    (exile, "边州配流的期限如何改变", "天德十年减三载、秦原等处七年", [xuan, liu], "doc.text", "ann chron fields", [
        ("为什么正月赦书写到天德", "天德先有十年期，追尊祖先后的赦书减三载，官府按轮换次第放人。赦书一面许流人归，一面要求戍边的人手能够交替。"),
        ("新收州关如何分办", "同诏对秦、原、威、武等州关给出七年期限，愿留居者亦听。850年十一月再对成、维、扶三州已经配去的人照行七年放还。两个地区在不同诏条中办理。"),
        ("和前一年的边地安置怎样相接", "849年三州七关接收后，诏文曾以近边州关为部分配流人的安置地。次年规定留居、替换和期限。适用的对象须依敕文与个人流配案簿确定。"),
    ]),
    (boats, "从江淮到渭仓，粮船损失怎样算", "裴休漕运十条、县令督运和巡院经费", [xuan, pei, "t_liuyan"], "doc.text", "ann chron pei", [
        ("先分出发的粮和入仓的粮", "本传称此前江淮岁运不逾四十万石，运抵渭河仓只有三四成，河道沉船与经手侵盗都被列为问题。编年在近似记载中用斛。启运、沿途损耗和实际入仓数应分开。"),
        ("县令、漕吏和巡院各有职责", "裴休使沿途县令兼督漕事，按成绩奖劝。调配傭钱，防巡院侵占经费，并制定十条漕法，同时另有二十条茶税办法。两类文书分别处理官粮运输与专卖征管。"),
        ("读一百二十万斛要看口径", "史书载渭仓到米一百二十万斛。《旧唐书》将这一说法放在裴休领使三年处，编年概括为每年到仓数。传世文字并无逐年可核账册，宜保留两种表述。"),
    ]),
    (animals, "三年禁杀牛，祭祀用什么替代", "大中五年正月敕的对象与期限", [xuan, pei, cui], "doc.text", "ann earlier", [
        ("生效时间写在敕里", "旧纪大中五年正月条载自当年正月一日始，两京、各州府三年内禁杀牛。三年有明确的起算点，但现存条文没有逐地执法报告。"),
        ("礼仪的例外怎样处置", "郊庙享祀原有用牛者，敕明令以其他牲畜替代。该条同时触及祭祀礼料和牲畜使用。动物范围、替代对象与地方裁量均应依敕文，不能将后世所有耕牛禁令并为一事。"),
        ("牛和农事还有一处关系", "前两年边地营田诏曾准给耕牛与良种。与禁杀规定并读，可看到牲畜既可用于礼料，也关系田地生产和军粮供给。"),
    ]),
    (border, "党项招抚诏怎样谈税赋和闲田", "平夏安置、南山请降和边将责任", [xuan, bai, liu], "doc.text", "ann chron bai", [
        ("宣慰与战事怎样分开", "850年边地用兵久无功，遣刘瑑宣慰。次年宣宗所见是部分边将侵夺羊马、妄杀引发反叛，命李福领夏绥，并以白敏中统诸军。编年将军费、军将问责与民户生计相连。"),
        ("敕文如何说闲田和申诉", "大中五年春夏，敕称南山出山者遭饥寒，拟由银、夏闲田安置，受抑者可投牒至本镇。灵、夏、邠、鄜四道百姓有三年给复，附近各道量免。这里说的是朝廷提出的安置办法。"),
        ("后来怎样结束这轮用兵", "八月白敏中奏南山党项请降，朝廷赦许安业。秋冬罢其统兵差遣，仍领邠宁。朝廷自己承认边将可能构成激化原因，敕里要求再次失当时先究边将之责。"),
    ]),
    (temple, "宣宗怎样限制州县再修新寺", "孙樵奏议、七月缓修与十月限额", [xuan, wu, sun, pei], "doc.text", "earlier chron sun manifesto", [
        ("复寺几年后为什么再起议论", "宣宗初先增京寺额，847年许可一定条件下修复州府旧寺。至851年夏，孙樵以营造费、僧粮和兵饷争抢民力为由上书，请限制复寺与度僧。其十七万僧与养僧户数是论证中的计算。"),
        ("七月先要求节省", "中书门下认为地方逢迎可能生事扰民，请长吏节省物力，所度僧人须选有行业者，乡村佛舍等到停兵再议。朝廷准奏，原已复寺和拟新建的项目仍有不同处理。"),
        ("十月区分州府、远县与乡村", "边事渐息后，准州府已有工程办完，离州府远的大县得设一寺，乡村不得再置佛舍。地方寺院可按地点和工程状态理解，也可以同847年复修敕对读。"),
    ]),
    (news, "孙樵怎样校读《开元杂报》", "襄汉所见纸幅、补十三条与正十一讹", [xuan, sun, ling], "doc.text", "gazette sun_preface", [
        ("襄汉发现的是无首尾条记", "孙樵自记在襄汉得到数十幅文书，按日列事，没有首尾。开耕籍田、官员习射、东封等内容与他熟悉的晚唐政事看起来不同，先后询问来人再查书。"),
        ("和《开元录》逐条对看", "有人解释这些是开元政事，可能曾分条向外传布。孙樵拿《开元录》复核，称补缺十三处、正讹十一处。纸幅原件和孙樵看见的校本未能凭这一传文重新拼全。"),
        ("851年记文怎样看文书传播", "他落款在大中五年，还写入京后常见按日写授官、出游的条报。两种文书是作者比较古今政治的材料，制作方式和刊发制度仍不可从叙述推成完整近代报纸。"),
    ]),
    (history, "续《唐历》和《统史》各写什么", "崔龟从、姚康与传世史籍记载", [xuan, cui, wei, ling], "doc.text", "ann chron cui", [
        ("《唐历》接续前人史书", "大中五年七月，旧纪崔龟从续柳芳《唐历》二十二卷上。本传则说续成三十卷，同在大中五年七月。这个卷数差异留在文字中，不能据其一反算所收篇数。"),
        ("《统史》的范围到了哪一年", "十一月旧纪记姚康上《帝王政纂》十卷，又撰《统史》三百卷，上溯开辟、下至隋，按编年收政策、财计及兵事。它和续唐纪年有不同的范围与题目。"),
        ("卷数与用途各须查证", "在宣宗朝，实录重用旧本、史官整理编年史、个人编大型政事通史都发生过。纪传留下上书及卷数，残存目录与写本若能补见，仍应分开核对。"),
    ]),
    (accounts, "刺史交割怎样牵涉公费与差役", "公廨支给、挪借官物与京畿影占", [xuan, cui, ling, weibo], "doc.text", "ann cui fields", [
        ("哪些钱物可以按旧例支给", "刺史离任须向接理州事官交清公事，任到所需什物、退任资送可按地方公廨旧例办理。诏禁强派官吏和民户，在无公廨经费之处也不强办资送。"),
        ("官物为什么不能自行借用", "850年刑部奏称主管有监临职务，私贷官物以及把己物以不当方式纳官，依相应官赃例处理。各道之前已有交代上报钱物的制度，新敕把个人挪借责任另加明示。"),
        ("军籍谁来查", "851年韦博说京畿富户借被军中护占以免府县差役，命按既有敕文约束诸军。州县交割和军府占役都关系谁负担地方经费、谁可免役，从两组文书可以分别读。"),
    ]),
    (stele, "故宫藏《圭峰定慧禅师碑》明拓", "裴休撰书、柳公权篆额与邵建初刊刻", [xuan, pei, "t_liugongquan"], "doc.text", "stele pei", [
        ("分辨原碑和藏本", "原碑立于855年，即大中九年，今在陕西草堂寺。故宫博物院著录的是明代拓本，一册二十七开，尺寸29.0×30.0厘米。年代、尺寸和收藏信息各有所指。"),
        ("三人留下什么痕迹", "裴休作碑文并书正文，柳公权写篆额，邵建初刊刻。馆方依拓本结衔中“同中书”的“同”字未损而辨拓本先后，又保存题跋供对看。"),
        ("漕运官也留下佛门文字", "裴休在851年领盐铁转运，后入相。碑铭记圭峰宗密，反映裴休参与佛教书写的一面。漕运制度与宗密碑文各有史料依据，通过人物档案可以接续阅读。"),
    ]),
    (lulong, "卢龙节度使如何从军推到唐廷授职", "周綝、张允伸和《旧唐书》校勘", [xuan, zhong, zhang], "doc.text", "ann chron zhang compare", [
        ("周綝之后的军推", "张仲武去世后，张直方一度领卢龙，随后周綝被推为留后。850年周綝去世，军人请张允伸接掌。四库本的考证还保留另一种略去周綝的记法。"),
        ("留后和旌节相隔数月", "编年九月记朝廷认可张允伸为留后，十一月授节度使。《旧唐书》本传另说周綝病时已表请，冬受旌节。地方推任、代管和唐廷颁令各可分开查看。"),
        ("新任领的是怎样的军镇", "张允伸是范阳人，曾在卢龙内任军职，长期领镇。军中有参与推举的牙将，朝廷还通过官爵和旌节确认接任。后来张氏家属的接掌留后另有记载。"),
    ]),
]
for oid, title, subtitle, people, symbol, keys, sections in guides:
    note = "故宫博物院藏品页可查看明拓本图版。" if oid == stele else ""
    put("objects", oid, title=title, subtitle=subtitle, people=people, symbol=symbol, image=None,
        dynasties=["tang"], body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note=note, hasReadingSections=True, sources=sources(keys))

def event(key, year, month, category, title, body, impact, keys, roles, *objects):
    identifier = eid(key)
    era = {850: "大中四年", 851: "大中五年", 855: "大中九年"}[year]
    roles = {xuan: "在位时事", **roles}
    put("events", identifier, year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=list(objects), sources=sources(keys))
    extend(tables["reignContexts"][xuan], "events", [identifier])

event("exile_term", 850, "正月", "社会", "天德流人减三年，秦原等新收州关定七年",
      "追尊顺宗、宪宗后颁赦。天德流人原十年，按例减三载，依次替换放归。秦、原、威、武等州关的旧配人员限七年，愿住者可留下。",
      "期限与戍地轮替写在同一赦令。十一月成、维、扶三州另有援例放还之诏。", "ann chron fields", {}, exile)
event("leave_pay", 850, "正月", "经济", "州县官请假较久，由代判者分领课料",
      "正月赦书定州县官请工假，短期可由诸厅判官权代，逾月照勾当例，课料按每贯刻二百文给现任案官。",
      "可见接手案务需要有署理人和另给课料。诏文着眼于办公的接续。", "ann", {}, accounts)
event("offences_defined", 850, "正月", "社会", "赦书另规定故意杀人未遂的量刑",
      "同月赦书涉及故意杀人而仅伤未死，或一度以为已死又醒转等事，按敕并同已杀人条办理。",
      "条文针对认定为故意杀人的特定情形。地方仍需先查行为、意图和伤害经过。", "ann", {liu: "当时为刑部大臣"}, law, petitions)
event("qin_in_fengxiang", 850, "二月", "政治", "新收的秦州划归凤翔",
      "《资治通鉴》在上年接收秦州以后，另记大中四年二月以秦州隶凤翔。",
      "接收和管辖调整各有时间。此前清水亦曾临时隶凤翔，后续制度可以逐年追看。", "chron qin", {}, exile, "v293_obj_passes")
event("public_loan", 850, "三月", "经济", "刑部奏私贷官物依官赃条办理",
      "监临、主守或专知别当经手官物，若私自贷、使，或违法把自己的财物中纳官库等，按相应入己赃例办，遇赦也不一概免除。",
      "财物所有权、经手者职掌和案件是否在原赦之限，须分别判断。", "ann", {liu: "大中初在刑部任事"}, accounts)
event("written_verdict", 850, "四月", "社会", "朝廷敕州县书罪定刑须写明所犯",
      "旧纪敕语批评法司在同一律文两端巧作解释以致构罪，命以后书罪定刑直指事实，不得曲折援引旧条。",
      "地方申报有什么栏目，同年另请刻石提醒。两项办法一项针对表述，一项针对格式。", "ann", {liu: "时任法司官员"}, petitions)
event("stolen_value", 850, "四月", "政治", "刑部复核盗赃量刑所引旧敕",
      "刑部因当年正月敕复检会昌旧条。会昌敕载窃盗赃到一贯文处死，刑部请采用建中旧敕所记满三疋，未充者量情处置，宣宗准奏。",
      "一贯文和三疋分别见于不同旧敕，涉及币、帛量刑口径。两者不能脱离当时估价直接换算。", "ann", {liu: "时任刑部侍郎"}, law, petitions)
event("ma_belt", 850, "四月", "政治", "编年记马植因宝带事罢相",
      "编年说宣宗认出马植所佩为原赐中尉马元贽的宝带，随后御史台讯马植属吏。旧纪在上年四月另有马植离相分司的记法。",
      "史书所列罢相月次和后续迁贬有异。礼物、私人往来和正式处分各见不同叙述。", "chron fields ann", {ma: "编年记遭调查并离相"}, history)
event("wei_fu_variant", 850, "六至十月", "政治", "魏扶离相在旧纪与编年有异文",
      "《资治通鉴》六月书魏扶去世，《旧唐书》宣宗纪十月说罢知政事。四库校记也指出两书记事不能直接合并。",
      "魏扶此前有贡举、户部和入相的记录，可以确定其任职。这里分别保留去世和罢政的出处。", "ann chron compare", {}, history, accounts)
event("cui_chancellor", 850, "六月", "政治", "编年记崔龟从由判度支入相",
      "魏扶事之后，编年说以户部尚书、判度支崔龟从同平章事。本传写于大中四年，旧纪又在大中二年十一月出现带相衔的记录。",
      "任职与确切月次可按来源保留。此前他奏过场院官本钱，后来兼修国史。", "ann chron cui", {cui: "从财计使职到中书"}, accounts, history)
event("case_stone", 850, "七月", "社会", "刘蒙奏把十一件申案条目刻在州府",
      "太和时刑部下给州府的申案条目原书于录事参军食堂墙面，岁久模糊。大理卿刘蒙奏请改刻石于会食处。",
      "刑案上报需要按既定栏目填写。据本纪可查诏准刻石，条目全文与实物尚须另寻。", "ann", {liu: "同时代刑部大臣"}, petitions, law)
event("hearing_petitions", 850, "八月", "社会", "百姓诣御史台诉事，改议由地方判官查办",
      "御史台说频繁派御史下州县不便，三司院人手也不足，请观察使幕中带宪衔判官受命推劾。",
      "能多次查明冤滞者，台官缺员时可举用。这里讨论负责调查者，与裁定、执行不是同一环节。", "ann", {}, petitions)
event("yanzi_store", 850, "八月", "经济", "白敏中判延资库",
      "据编年，曾改名自备边库的延资库委白敏中掌理。前一年更名日期与这次授职分别有记录。",
      "同一时段诸军供馈未已。库务有人管领，实际入出数尚不能由任官条补足。", "chron qin bai", {bai: "受命判延资库"}, accounts, border)
event("lulong_request", 850, "八至九月", "军事", "周綝去世，卢龙请以张允伸为留后",
      "编年记周綝去世，军中请推押牙张允伸，九月朝廷准请。本纪把二事并写于九月。",
      "周綝与前任张直方更替另有校勘异文。此时称留后，十一月才见节度使任命。", "ann chron zhang compare", {zhang: "由军中请求知留后"}, lulong)
event("frontier_cost", 850, "秋", "军事", "孔温裕奏论党项用兵久而军馈不止",
      "编年说朝廷征发诸道兵，久久无功，军馈接续。右补阙孔温裕上疏力陈，后贬柳州司马。",
      "850年已有朝臣指出军费压力。次年招抚敕又将征战、税赋与民户安置放在一起处理。", "chron", {}, border)
event("ling_chancellor", 850, "十至十一月", "政治", "令狐绹由户部、翰林履历入相",
      "编年十月记翰林承旨、兵部侍郎令狐绹同平章事，旧纪十一月列由户部侍郎判事转兵部、拜相。",
      "任命前的官名和月次两书略有不同。《旧唐书》本传保存先任户部、后转兵部的叙法。", "ann chron ling", {ling: "入宰相班列", cui: "在中书同列"}, history, accounts)
event("exile_extended", 850, "十一月", "社会", "成、维、扶三州流人也依七年放还",
      "本纪载成、维、扶建置既定，已经配到当地的流人，依秦、原、威、武流例七年后放还。",
      "旧制、新设地区和具体适用人员各有所指。维州重收较早，流配年限另有本次敕。", "ann qin", {}, exile, "v293_obj_weizhou")
event("liu_delegated", 850, "十一月", "政治", "刘瑑奉命前往京西行营宣慰",
      "编年载以翰林学士刘瑑为京西招讨党项行营宣慰使，向行营传宣朝命。",
      "宣慰差遣与次年进刑法书涉及不同职责。刘瑑本传可查其中枢和外任履历。", "chron liu", {liu: "奉命宣慰京西行营"}, border, law)
event("yunshen_commission", 850, "十一月", "军事", "张允伸从卢龙留后转为节度使",
      "编年记唐廷授卢龙留后张允伸节度使，旧书本传也记当冬赐旌节。",
      "留后先接管军务，朝廷另授旌节确认方镇任命。张允伸随后长期驻卢龙。", "chron zhang compare", {zhang: "获授节度使"}, lulong)
event("joint_commands", 850, "十二月", "军事", "凤翔、河东节度使兼领招讨差遣",
      "编年十二月列凤翔节度使李业与河东节度使李拭兼招讨党项使。本纪河东此前所授作李拭，编年转录字形有异。",
      "两个方镇兼新差遣之后，第二年才另命白敏中统领多路，任命次序可以核对。", "chron ann", {bai: "翌年受统军差遣"}, border)
event("ban_cattle", 851, "正月1日", "经济", "两京与州府自正月一日起三年禁杀牛",
      "旧纪敕自当年正月一日起，限三年不得杀牛；郊庙享礼原有用牛者，改用其他牲畜。",
      "诏把动物用途、礼祀替代和年限一并列出。与河陇营田给耕牛之诏可互看。", "ann fields", {}, animals)
event("sha_report", 851, "二月", "政治", "天德军奏沙州来使，张议潮授防御使",
      "编年二月记天德军转奏张议潮遣使，唐廷在这一阶段先授沙州防御使。旧纪另在八月记十一州户口来献。",
      "848年沙州易手、851年二月官授防御使、秋季献图籍、十一月设归义军各有顺序。", "chron ann fields", {gui: "遣使至天德，受沙州防御使职"}, "v293_obj_shazhou")
event("pei_transit", 851, "二月", "经济", "裴休掌盐铁转运，调查江淮漕粮损耗",
      "本纪和编年都记二月命裴休掌盐铁转运。编年与本传都叙此前水路运输发生沉舟和侵盗。裴休命僚佐调查，后奏十条漕法。",
      "任命可系于二月，逐段调查和办法实施须按本传读。二月是受命时间，整套办法的施行过程另见传文。", "ann chron pei", {pei: "领盐铁转运兼治漕运"}, boats, "v255_obj_grain_letter")
event("li_fu", 851, "二月", "政治", "李福赴夏绥，宣宗申戒边将",
      "编年载宣宗认为部分边将贪图羊马，欺夺、妄杀，引起党项不满，因而以李福为夏绥节度使。",
      "朝廷另称后续边帅临行会受戒勉。边帅的得失由朝廷重新议论，民户又另有减赋安置措施。", "chron ann", {bai: "稍后也领边地军务"}, border)
event("bai_goes", 851, "三至五月", "军事", "白敏中出掌邠宁，兼党项行营都统",
      "编年三月记白敏中领党项行营都统及两路供军，旧纪五月列其离中书改领邠宁与招讨。白敏中请自选廷臣入幕。",
      "授职月次依书保留。领兵、治镇和供军同时委于一人，随后又有具体的安置、免赋敕。", "chron ann bai", {bai: "出邠宁领招讨、制置及供军"}, border)
event("legal_book_induction", 851, "四月", "文化", "刘瑑进《大中刑法统类》",
      "刑部侍郎刘瑑选取可用的历年制敕，分门比较刑罚轻重，奏请行用。宣宗本纪记六百四十六门、二千一百六十五条。",
      "刘瑑本传记二千八百六十五条。两条材料的条数与起讫年数各有异文，仍可见法书由制敕分类而来。", "ann liu", {liu: "分门议刑并进书"}, law, "v43t_tanglaw")
event("border_land", 851, "四月", "社会", "招抚党项诏准授银夏闲田、受屈可申",
      "在白敏中奏军情后，下诏说部分南山出山者迫于饥寒，拟于银、夏境内授以闲田，受抑可向本镇投牒。",
      "诏把生计、可诉条件和边将约束同列。实际授给哪户多少田，不能从诏书直接推定。", "chron ann bai", {bai: "前有边情奏报"}, border)
event("border_tax", 851, "四月", "经济", "灵夏邠鄜四道依诏给复三年",
      "同一招抚敕规定灵、夏、邠、鄜四道百姓给复三年，邻道量免租税。因军功、死伤另有褒赏和赈恤。",
      "四道、邻道的待遇不同，可同看849年新收三州七关田租的五年规定。", "chron ann", {bai: "出镇期间有分区给复敕"}, border, "v293_obj_settlement")
event("khan_request", 851, "五月", "政治", "论恐热到长安求河渭节度使，宣宗未授",
      "《资治通鉴》说论恐热来朝，朝廷遣李景让到礼宾院询问所求，随后召见、赐物并遣归。",
      "接见、赐物和任命是不同朝廷程序。此前三州七关受降与当时吐蕃内部争战均有关系。", "chron qin", {}, "v293_obj_passes")
event("sun_objection", 851, "六月", "文化", "孙樵上奏论寺院营造与民力",
      "孙樵将营寺所需物力、常年军费与编户负担相较，请停止尚未完成的营造及增加度僧。他自序说大中九年才及第。",
      "奏中所列僧数和推计户数为论证所用。同年七月、十月朝廷实颁限制，可另查内容。", "chron sun sun_preface", {sun: "上《复佛寺奏》", wu: "曾颁会昌并省敕"}, temple)
event("temple_pause", 851, "七月", "文化", "中书门下请节省复寺费用，乡村佛舍暂缓",
      "中书门下报复寺中有人奔走求进，恐费地方财力，长吏须节省。新增度僧重行实；乡村佛舍待边兵事息再议。",
      "七月先缓，在十月才分州府未完工程、远县以及乡村条件。", "chron sun earlier", {sun: "六月先有奏议"}, temple)
event("tang_calendar", 851, "七月", "文化", "崔龟从上续修柳芳《唐历》",
      "本纪七月记崔龟从续《唐历》二十二卷上呈，本传作三十卷，亦系大中五年七月。掌监修国史的职事在官方任官中出现。",
      "续编对象、上呈日期可核，卷数保留异文。十一月另有姚康不同范围的著述。", "ann cui", {cui: "续修《唐历》并进书"}, history)
event("princess_docs", 851, "八月", "社会", "公主邑司除征封外不得擅牒府县",
      "宣宗敕公主邑司除征封事项外，不得直接向府县行牒。缘公事须先上宗正寺，交宗正寺酌情办理。",
      "制书说明皇族家务官和州县之间的文书路径，可与万寿公主婚礼诏中的家礼要求分别理解。", "ann", {wan: "同一时期的皇女，适用通行规制"}, accounts, "v293_obj_wedding")
event("nanshan_submission", 851, "八月", "军事", "白敏中奏南山党项请降，朝廷赦许安业",
      "编年记白敏中报南山党项请降，战事已久、国用有耗，朝廷赦许安居。",
      "安业敕、春季授闲田敕以及后来解除统军职务分见不同月。", "chron bai", {bai: "报南山请降"}, border)
event("handover_cost", 851, "九月", "经济", "刺史离任须交割州事，资送不得摊派",
      "刺史交割公事于接治州事官后才能离任。任到所需什物和离任资送依公廨旧例，无公廨经费者不强办。",
      "不得令官吏、百姓承担额外派敛，违者依入己赃例。州府账册和实物也须随文移交。", "ann fields", {cui: "此前曾判度支"}, accounts)
event("temple_final", 851, "十月", "文化", "州府旧寺准完工，远县得一寺，乡村不再增设",
      "中书门下奏边事已息，未完的州府寺院可继续建完，远离州府的大县可置一寺，乡村不得再造佛舍。宣宗从奏。",
      "这一年从忧费、缓修走到分地域定限。与847年准旧寺复修的条件合起来看，地方寺院有不同办理程序。", "chron earlier sun", {sun: "先前奏请节制修寺"}, temple)
event("weimo_taizi", 851, "五至十月", "政治", "魏謩拜相，向宣宗陈请预立太子",
      "旧纪五月列魏謩入相，编年十月记以户部侍郎同平章事并仍判户部，并载入谢时提出立储。",
      "这次奏陈留下讨论，太子当时没有立定。可同宣宗末年的继位事件和魏氏本传对读。", "ann chron cui", {wei: "入相并谈储副"}, history)
event("military_privilege", 851, "十月", "社会", "韦博请约束京畿诸军护占民户",
      "京兆尹韦博奏富户常被军府护占而逃避地方差役，请依会昌敕约束军府将民户纳入军中。诏从之。",
      "御史台、京兆和军府对人的管辖会交叠。诏文所准为确定征役归属的一项办法。", "ann manifesto", {weibo: "就诸军护占上奏"}, accounts)
event("bai_command_ends", 851, "十至十一月", "政治", "党项事缓，白敏中去行营统军职",
      "编年说免除白敏中统兵差遣，仍以司空、同平章事充邠宁节度使。",
      "解统军与卸地方镇任不同。此前供军、给复以及边地安置的记录仍须各自循年比照。", "chron bai", {bai: "撤行营统军、仍领邠宁"}, border)
event("yao_histories", 851, "十一月", "文化", "姚康献《帝王政纂》，本纪并载所撰《统史》",
      "太子詹事姚康上《帝王政纂》十卷，又撰《统史》三百卷，自开辟至隋。旧纪说书中按年编入财计、军政、释道等事。",
      "本条能确认官书著录的书名、卷数和例举内容，不能凭篇名恢复全书条目。", "ann", {cui: "同年另进续修《唐历》"}, history)
event("ceremonial_title", 851, "十一月", "文化", "国子祭酒请求删文宣王庙额上的大周字样",
      "旧纪说国子祭酒冯审奏，庙额原为睿宗题写，武周时改题大周，今请除两字，朝廷准奏。",
      "庙额可随政权名称而改。主持国学的祭酒对题额、礼制及来历提出具体问题。", "ann", {}, history)
event("hunan_famine", 851, "岁末", "社会", "宣宗本纪记湖南大饥",
      "《旧唐书》大中五年岁末记湖南大饥，条文没有列逐州受灾人数或仓廪发放规模。",
      "饥荒规模和赈情暂依原书所能确认者叙述，次年又有常平、义仓救灾各类贫富户的敕令。", "ann", {}, accounts)
event("news_reading", 851, "", "文化", "孙樵写《读开元杂报》，记校勘旧文书",
      "孙樵得襄汉无首尾的按日条事，借《开元录》核验，记补缺十三、正讹十一。传文署大中五年。",
      "传世的是孙樵的阅读记录，旧纸幅具体形制和发行范围仍未知。可注意其对当时条报的对照。", "gazette sun_preface", {sun: "写下读报与校读经过"}, news)
event("zongmi_stele", 855, "", "文化", "裴休撰书圭峰定慧禅师碑",
      "故宫博物院藏拓本著录原碑刻于大中九年，裴休撰并书，柳公权篆额，邵建初镌刻。原石今在陕西草堂寺。",
      "可从故宫文物页看明拓图版。原碑、后世拓本及题跋各有时间。", "stele pei", {pei: "撰文并书", "t_liugongquan": "篆额"}, stele)

chapters = {
    liu: [
        ("先在中书处理什么文书", "刘瑑是彭城人，开成初中进士。会昌末历尚书郎、知制诰，转中书舍人，宣宗初入刑部。制诰从中书草拟，经发布而成为各处所据的朝命。刘瑑前后所任职务，可分别看到制作文书和从已下诏令中选取可行条项两个环节。旧纪记他奏报的统计截止在大中五年四月十三日前，亦显示取舍有特定时间界线。", "liu ann", "written_verdict legal_book_induction", [wu, xuan]),
        ("京西行营宣慰是什么差遣", "大中四年十一月，编年以翰林学士刘瑑为京西招讨党项行营宣慰使。任命说明他出行传宣朝命；文献没有把他写成为下一年负责全部兵力、供军的都统。宣慰和白敏中所领的招讨制置，分别是大中朝应对边事的两次安排。", "chron liu bai", "liu_delegated bai_goes", [xuan, bai]),
        ("为什么要分门评轻重", "历年制敕数量渐多，同类罪事的处理也可能增改。刘瑑选可用的敕，分门排列再评轻重，请作法司用书。刑部同一时期重查盗赃旧敕，能见后文书与早期规定会有差异，以及整理手边法书为何有意义。", "ann liu", "stolen_value legal_book_induction", [ma, xuan]),
        ("旧纪和本传留下几组数", "《旧唐书》本纪说一共二百二十四年、六百四十六门、二千一百六十五条，本传说二百四十四年、六百四十六门、二千八百六十五条。刘瑑本传书名作《大中统类》，本纪作《大中刑法统类》。在可核材料里，编于大中、分六百四十六门及奏行目的各有明确依据。", "ann liu", "legal_book_induction", [xuan, ling]),
        ("州县案卷如何使用这些规定", "大理卿刘蒙请刻申案的十一项条目，次年前后又见刘瑑法书。前者把录事参军等需核的内容固定下来，后者给断案时查考多年敕书的办法。刻石与进法书分出自不同官员、不同年份，两者均留下颁行的材料。", "ann liu", "case_stone hearing_petitions legal_book_induction", [xuan, wei]),
        ("由刑部转任河南、河东", "《旧唐书》本传记刘瑑后来任河南尹、宣武节度使，再到河东，之后为户部侍郎判度支并入相。税役、地方判案与户部任职分处仕途不同阶段。能确认的是职务与迁转，本传和宰相表关于最后病退及去世前后的表述仍应各自查证。", "liu ann", "legal_book_induction handover_cost", [xuan, cui]),
    ],
    sun: [
        ("先从自序认一认孙樵", "孙樵以关东人自称，古籍又以可之、隐之为其字。自序把进士及第系大中九年，虽编年在大中五年的奏议称他进士，此时未必已经及第。保留举子称谓和自述登第年，可以把855年的科名和此前有年月的文章分开读。", "sun_preface chron gazette", "sun_objection news_reading", [xuan, ling]),
        ("为什么在襄汉得到数十幅旧文书", "《读开元杂报》说他在襄汉得到一批没有首尾的按日记录，起初以为是近日朝政。将文书给从长安来者看，才比较出近事与文字所述的籍田、习射、巡幸诸礼不合。私人如何得到旧书、如何核对，是孙樵自己叙述的阅读过程。", "gazette", "news_reading", [xuan, ling]),
        ("从开元录核到补和改", "孙樵根据《开元录》查证，记自己补缺十三、正讹十一。传文中没有整份旧杂报原样，也没有现代报推定的刊期和机构。可以依文章了解同一作者怎样对照两个时代的条事，另从自序查他的生平与作品编次。书中有一段对晚唐条报的描写，常见授官与游幸，文书性质须察它与当时解送人状的关系。", "gazette sun_preface", "news_reading tang_calendar", [cui, xuan]),
        ("复寺奏的数字是怎样来的", "《复佛寺奏》把编户、军费与僧团生活放在一起，列十七万僧和每僧所需若干民户，推算增寺会加重役费。十七万见奏语，武宗敕记的人数口径不同；其论证本身和国家实际查籍结果应分列，不能直接合并。", "sun chron manifesto", "sun_objection temple_pause", [wu, xuan]),
        ("奏议和正式限制要分别读", "大中五年，孙樵请求节制度僧与造寺。后来中书门下又从地方营造、长吏节费、僧人行实提出自己的施政条款。秋冬两条敕处理乡村与远县的寺舍，反映朝廷按具体处所调整，结果并非一份上书所能概括。", "sun chron earlier", "sun_objection temple_pause temple_final", [xuan, pei]),
        ("后来在职方任上的文学名声", "孙樵自序还能读到僖宗行在的任官经历，当时以职方郎中等职衔见于诏语，自序也记自己整理的文章卷数。自序还记僖宗褒扬李潼之行、司空图之风和孙樵之文。其晚年自叙、851年读旧报的校勘和复寺上书彼此可参，留下了晚唐写作者怎样记录和向朝廷发言的实例。", "sun_preface gazette sun", "news_reading sun_objection", [xuan, "t_xizong"]),
    ],
    ling: [
        ("从令狐楚家进入史馆", "令狐绹字子直，父令狐楚曾掌制诰并任宰相。绹在太和四年中进士，初为弘文馆校书郎，历拾遗、补阙、史馆修撰。家族的文职履历和他通过考试、除授得到官位是两条能分开查证的线，前者在父传中较详细。《新唐书》还说他的兄长令狐绪历任三州刺史，因弟在相位曾辞当地人立碑颂政的请求。", "ling ling_new", "ling_chancellor", [ling_f, xuan]),
        ("湖州之后回到长安", "会昌五年出为湖州刺史。宣宗即位后逐步召回，先为考功郎中，继知制诰、任翰林学士。旧纪与编年对召用的月次有出入。大中初谈五品以上官员名籍时，令狐绹已进入君前问答的记载，可从《具员御览》看其职掌。编年也写宣宗问及令狐楚当年主持宪宗山陵礼的情节，作为皇帝再用其子的缘由之一。", "ling chron fields", "ling_chancellor @v293_court_catalog", [xuan, cui]),
        ("为何两书把入相分在两个月", "旧纪大中四年十一月列令狐绹从户部侍郎、判户部事转兵部侍郎并拜相。编年十月写其翰林承旨与兵部职。传文依先掌户部、后兵部与政事堂排列，官位连续清楚，时日仍留本纪和编年各说。", "ann chron ling", "ling_chancellor cui_chancellor", [xuan, cui]),
        ("政事堂之外还有礼院", "本传说令狐绹入相时仍带尚书省官，朝官本在少府监会集。白敏中与崔龟从曾任太常博士，议改集于太常礼院，崔龟从特书其事于墙。此场景保留了唐廷怎样处理拜相礼节与官署空间。此事写在令狐绹传，崔龟从朝前在太常官署的礼议有自己的本传作旁证，两传各从一个参与者着笔。", "ling cui", "ling_chancellor tang_calendar", [bai, cui]),
        ("大中后期的人事与储议", "令狐绹居相日久，同列先后有魏謩、裴休。魏謩的立储主张见编年，令狐绹在宣宗末年所历任官见本传，不能把同僚并列当成他们赞同同一项决定。大中末的立储与拥立问题，还须查懿宗即位附近的诏令和奏议。", "ann chron ling_new cui", "weimo_taizi pei_transit", [wei, pei, xuan]),
        ("罢相后仍有地方军职", "令狐绹离中枢后先赴河中，懿宗朝再历宣武、淮南。两唐书关于淮南军政还叙至庞勋由桂州北归，远晚于850年的翰林拜相。这段较长的外任让人看到中枢宰相转任地方军府的另一路履历。", "ling ling_new", "ling_chancellor lulong_request", [xuan, "t_yizong"]),
    ],
    cui: [
        ("礼官的出身与考第", "崔龟从字玄告，清河人，元和十二年中进士，后来登贤良方正与书判拔萃，初任右拾遗，太和初改太常博士。时代的礼官可以由谏职转入，考第和官名的记录还反映朝廷重视礼书沿革与文书裁定两方面。", "cui", "cui_chancellor tang_calendar", [xuan, ling]),
        ("敬宗庙祝词为什么要改", "崔龟从见祭敬宗室祝文用孝弟，认为孝字用在祖祢祭告，兄弟另有合礼称谓。又议九宫坛祭格，可以沿历代礼制查询大祠中祠。前一事早于宣宗朝对穆宗庙祝的改议，同一问题在多代礼官中都可见。他援引经书及晋代礼议，先辨词义，再把两类亲属关系列到不同祝辞。", "cui earlier", "@v292_sacrificial_address tang_calendar", [xuan, "t_jingzong"]),
        ("度支经手的官本钱", "大中二年他以判度支身份奏场院官领本钱后的隐盗与欠负处置，主张征足，不能假赦求免。官本钱在地方怎样被分配，经手人和监管人是什么职名，需要同州府钱物、账簿交割的奏疏读在一起。", "ann fields cui", "@v293_public_capital public_loan handover_cost", [xuan, pei]),
        ("大中初入相的异文", "编年大中四年六月记崔龟从由户部尚书、判度支进相，本传也系四年，宣宗本纪却曾在大中二年十一月记带相衔。可以把判度支职任、列相日期和续修国史分别查证，不强以某一年为唯一履历。", "ann chron cui", "cui_chancellor ling_chancellor", [xuan, ling]),
        ("续《唐历》有两个卷数", "大中五年七月进续书，旧纪记二十二卷，本传记三十卷。书名、续柳芳这一工作对象和上奏年月较明确，不同材料的卷数无法只凭这一处异文判谁正确。此前担任史馆修撰及后来监修国史的记录可以和这项成果合读。本传在续书之前记他曾任司勋郎中和中书舍人：史官可以从掌朝廷文书的诸司转入。", "ann cui", "tang_calendar yao_histories", [xuan, wei]),
        ("到宣武任以后", "编年和本纪在置归义军之后都记崔龟从出镇宣武，本传对出相年次有异。身兼平章事的方镇官和留在中书处理政事的实际差事有所不同。礼学、度支和史书工作至此另接一段地方任职，编年记移镇仍带平章事，显示名衔可以延续，实掌事务却已在方镇。", "ann chron cui", "tang_calendar @v293_guiyi", [xuan, gui]),
    ],
    zhang: [
        ("范阳出身的军府牙将", "张允伸字逢昌，范阳人。由卢龙军中任职起，本传所载与数名节度使任期相连。编年在推为留后之前称其押牙兼马步都知兵马使，说明他已经在军府掌差。本传还列其曾祖做过檀州刺史，祖父任纳降军使。张氏数代在幽州军门任事，军府的家庭履历可由此略见。本传列三代职任，编年较着重军中怎样表请，取材各有侧重。", "zhang chron", "lulong_request yunshen_commission", [zhong, xuan]),
        ("张仲武身后的连续更替", "849年张仲武卒，军中先推张直方，随后直方离去，周綝摄理。四库考证指出《新唐书》叙述还可能略去周綝。认识张允伸怎样接掌，须沿军中人推举、请求朝命及前人离任几件事顺序看。", "ann compare chron fields", "lulong_request @v293_lulong_leaves", [zhong, xuan]),
        ("领留后与正式授节", "大中四年周綝卒，编年写卢龙表请张允伸知留后，九月得到许可。十一月朝廷任节度使。本传还记冬赐旌节。军府请人接任、朝廷准暂领和颁命后的正式职名，不能提前算成同一份任命。", "ann chron zhang", "lulong_request yunshen_commission", [xuan, zhong]),
        ("在卢龙任上看到什么", "本传写张允伸在幽州任职间务于安靖、积累资储，也记他随朝廷命令进官爵。官书称许其治绩，可以确定他比前几任持镇长久，本传又记徐州用兵时张允伸请以弟允皋助军，未被准许，另进助军米盐。这笔供给只见奏报与诏褒，地方开支与库存仍须独立簿籍。此处把表扬与任职信息分开。", "zhang", "yunshen_commission handover_cost", [xuan, zhong]),
        ("同一军镇后来的家属安排", "张允伸晚年，史书记其子张简会承接军务，继后又有本军将士另推的情形。卢龙一家的长时间掌镇，未使朝廷颁命和士卒意向成为同一层。把他早年所受推举和身后接任并看，能看清地方权力的变化。", "zhang ann", "lulong_request yunshen_commission", [xuan, "t_yizong"]),
        ("传记如何计年", "张允伸从大中四年受命到懿宗朝末病殁，前后约二十年。具体年数会随从留后、赐节或正式任命起算而不同。现存资料适合把关键纪年和职称并列，而不以方镇连续存在为理由忽略中间各人的不同经历。", "zhang chron compare", "lulong_request yunshen_commission", [xuan, "t_yizong"]),
    ],
    pei: [
        ("任盐铁使以后先查哪几笔数", "大中五年二月受命以后，裴休使属员查运粮船沉损、沿途经手侵盗和傭钱不到船工等问题。县令兼督漕事，巡院按规定不能侵取。十条漕法针对转运，所奏茶税二十条另属一类。两套制度同由使职上奏。", "ann pei chron", "pei_transit", [xuan, "t_liuyan"]),
        ("一件明拓本怎样保存他的笔迹", "裴休在大中九年为圭峰宗密作碑文并书正文，柳公权写额、邵建初刊石。故宫现藏明拓，原石在陕西草堂寺。看藏品时要区别立石的唐代时间与明代拓印时间，也可读图版所附著录和题跋。", "pei stele", "zongmi_stele", [xuan, "t_liugongquan"]),
    ],
    wei: [
        ("大中入相时为什么谈太子", "魏謩在户部、御史台都任过官。本纪大中五年五月记录入相，编年十月另载任命并写魏謩入谢时陈请立储。皇帝当时未授太子。文宗朝他曾以起居舍人守记注，如今以相臣兼判户部陈事，两项行为依各自职务发生。", "ann chron cui", "weimo_taizi ling_chancellor", [xuan, ling]),
    ],
    bai: [
        ("大中五年出镇邠宁", "此前白敏中已在中枢掌延资库。大中五年奉命领党项行营，兼两路供军及地方节度，奏请由廷臣入幕。编年在三月记此，旧纪五月列他离中书后的职务。其任命牵涉职掌扩大与离开中枢两个变化。", "chron ann bai", "yanzi_store bai_goes", [xuan, cui, liu]),
        ("行营、民户生计和以后撤职", "招抚敕拟给南山党项银夏闲田，许受抑者赴镇申诉，另给灵夏邠鄜给复三年。白敏中八月报南山请降，朝廷赦许安业，秋冬解除其行营统兵，但未同时卸下邠宁节度。数项命令要按月顺次查验。", "chron ann bai", "border_land border_tax nanshan_submission bai_command_ends", [xuan, liu]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v294_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=sources(keys)))
    extend(article, "sources", [ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (xuan, liu, "编成大中法书的刑部侍郎", "接受法书并任刘瑑入相的皇帝", "刘瑑此前曾奉命宣慰京西。", "ann chron liu"),
    (xuan, sun, "就地方修寺成本上奏的孙樵", "孙樵递陈复寺奏时的皇帝", "孙樵以僧粮与兵饷比拟编户负担。", "sun chron"),
    (xuan, ling, "从翰林入相的近臣", "在位时领中书、判过户部的皇帝", "曾答问官籍，拜相月次两书记法不一。", "chron ann ling"),
    (xuan, cui, "判过度支并进续《唐历》的宰相", "崔龟从进书时在位的皇帝", "曾任太常博士并监修国史。", "cui ann chron"),
    (xuan, zhang, "获授旌节的卢龙节度使", "准军中所请并授节度使的皇帝", "先知留后，冬另授职。", "chron zhang"),
    (xuan, pei, "领盐铁转运并重整漕运的裴休", "任裴休主盐铁转运的皇帝", "从本传能看出官舟、仓和漕费问题。", "pei ann chron"),
    (xuan, wei, "兼判户部并奏请立储的宰相", "魏謩入谢时面陈立储的皇帝", "本纪与编年关于授相月次不同。", "cui ann chron"),
    (ling, cui, "曾同列政事堂的崔龟从", "入相时同到太常礼院聚会的令狐绹", "令狐绹本传载崔龟从书其事入壁。", "ling cui"),
    (zhong, zhang, "曾在卢龙任职的后继节度使", "此前镇卢龙的节度使", "二人之间另有张直方与周綝。", "ann chron zhang"),
]
period = "大中四、五年"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append({"from": a, "to": b, "role": role, "inverse": inverse, "period": period,
                                 "note": note, "sources": sources(keys)})
if not any(row["from"] == ling and row["to"] == ling_f and row["kind"] == "father" for row in data["familyLinks"]):
    data["familyLinks"].append({"from": ling, "to": ling_f, "kind": "father", "note": "《旧唐书》令狐楚传下附子令狐绹。",
                                "sources": sources("ling ling_new")})

ctx = tables["reignContexts"][xuan]
extend(ctx, "people", [row[0] for row in profiles] + [pei, wei])
extend(ctx, "sources", sources("ann chron liu pei sun"))
for event_id, objects, keys in [
    ("v91t_dazhong_finance", [boats, accounts, animals], "ann pei chron"),
    ("v91t_dazhong_recovery", [temple, law, history], "ann sun chron"),
    ("v292_temple_provinces", [temple], "chron sun"),
    ("v293_ledger", [accounts], "ann"),
    ("v293_land_relief", [exile, animals], "ann chron"),
    ("v293_lulong_leaves", [lulong], "chron compare"),
    ("v293_court_catalog", [history], "ling"),
]:
    extend(tables["events"][event_id], "objects", objects)
    extend(tables["events"][event_id], "sources", sources(keys))

data["version"] = 268
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
