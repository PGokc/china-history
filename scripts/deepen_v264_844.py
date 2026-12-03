#!/usr/bin/env python3
"""Document the close of the Zhaoyi war and institutions in 844."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (263, 264)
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
    return key[1:] if key.startswith("@") else "v290_" + key

refs = dict(diary="v287_diary4", he="v289_he", shi="v289_shi", liu="v289_liu", zai="v289_zai", edict="v289_edict")
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八上·会昌四年", "https://zh.wikisource.org/wiki/舊唐書/卷18上#會昌四年", "记太原兵变、讨昭义、财计任免、减官与年末贡举问答。"),
    ("ministers", "《新唐书》卷六十三·宰相表", "https://zh.wikisource.org/wiki/新唐書/卷063", "并列武宗、宣宗朝宰臣任免，与本纪、编年月日可互校。"),
    ("dumu", "《旧唐书》卷一百四十七·杜牧", "https://zh.wikisource.org/wiki/舊唐書/卷147#從郁子_牧", "记杜牧科举、幕府及史馆任职，历守黄、池、睦、湖，著《樊川集》。"),
    ("congratulations", "杜牧《贺中书门下平泽潞启》", "https://www.shidianguji.com/zh/book/NGJ89241199901609772185/chapter/1lm5fq8cxli5m", "《杜樊川集》卷十三存贺启，写上党形势，并用淮西旧事比照。"),
    ("spring", "《资治通鉴》卷二百四十七·会昌四年前半", "https://zh.wikisource.org/wiki/資治通鑑/卷247", "记太原兵变、王宰军务、河湟朝议及柳仲郢核减官员。"),
    ("autumn", "《资治通鉴》卷二百四十八·会昌四年闰月以后", "https://zh.wikisource.org/wiki/資治通鑑/卷248", "详列邢洺磁三州归降、减税归农、战后人事和旧案追问。"),
    ("compare", "《资治通鉴考异》卷二十二·会昌四年", "https://zh.wikisource.org/wiki/資治通鑑考異_(四庫全書本)/卷22", "解释刘濛奉使为何系于春夏，并列《献替记》、新旧《唐书》对裁官数的记法。"),
    ("du", "《旧唐书》卷一百四十七·杜悰", "https://zh.wikisource.org/wiki/舊唐書/卷147#式方子_悰", "记家世、尚岐阳公主、服制之议及先后任职。"),
    ("zhong", "《旧唐书》卷一百六十五·柳仲郢", "https://zh.wikisource.org/wiki/舊唐書/卷165#公綽子_仲郢", "记柳仲郢以州府原报核减官额、谏造台和领京畿铸钱等事。"),
    ("xuan", "《旧唐书》卷一百六十三·崔铉", "https://zh.wikisource.org/wiki/舊唐書/卷163#元略子_鉉", "记荆南、西蜀幕职，武宗及宣宗两朝入相与进《续会要》。"),
    ("yuan", "《新唐书》卷二百一十一·王元逵", "https://zh.wikisource.org/wiki/新唐書/卷211#〈子〉_元逵", "记承领成德、与寿安公主成婚、从征昭义及家中承继。"),
    ("shi_li", "《旧唐书》卷一百七十二·李石", "https://zh.wikisource.org/wiki/舊唐書/卷172#李石", "可对读李石的朝廷任职、外任与河东军变。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wu, dey, zhen, shi, zai, he, lishi, lujun, lishen, en, qiu, mian, lihui, liu, niu, zong, gong = (
    "t_wuzong", "t_lideyu", "t_liuzhen_zhaoyi", "t_shixiong_tang", "t_wangzai_tang", "t_hehongjing",
    "t_lishi_wenzong", "t_lujun_tang", "t_lishen_tang", "t_ennin", "t_qiushiliang", "t_liumian_tang",
    "t_lihui_tang", "t_liucongjian", "t_niusengru", "t_lizongmin", "t_cuigong_tang",
)
du, zhong, yuan, xuan, guo, mu = (
    "t_ducong_tang", "t_liuzhongying", "t_wangyuankui", "t_cuixuan_tang", "t_guoyi_zhaoyi", "t_dumu_tang",
)
taiyuan, three, surrender, relief, finance, temples, examine, after, writing = [
    eid("obj_" + key) for key in ("taiyuan", "three", "surrender", "relief", "finance", "temples", "examine", "after", "writing")
]
profiles = [
    (du, "杜悰", "岐阳公主之夫，会昌四年入相并领财计", "杜佑之孙，历京兆、忠武、淮南等任。会昌四年入相，兼领度支、盐铁转运等使务。", "", "du ann spring autumn", "杜悰如何从地方节帅成为领财计的宰相"),
    (zhong, "柳仲郢", "以吏部郎中核减州县官额", "柳公绰之子，进士出身。文宗时任御史，会昌四年核减官额，后来曾任京兆尹、东川节度使。", "旧书本传、武宗本纪和《资治通鉴》记载的裁官员数有出入。", "zhong ann spring compare", "柳仲郢为何用州府旧报核减官额"),
    (yuan, "王元逵", "成德节度使，受邢州归降", "王廷凑次子，军中推领成德后得到朝廷正式任命，与寿安公主成婚。会昌年间奉命攻昭义并接收邢州。", "", "yuan ann spring autumn", "王元逵继领成德后，如何参与昭义之役"),
    (xuan, "崔铉", "从翰林掌制诰到武宗、宣宗两朝入相", "崔元略之子。由地方使府入朝，曾掌翰林制诰。武宗朝入相的具体月次在编年和本纪中有出入。", "崔元式是其叔父，崔珙曾在武宗初年入相。", "xuan spring ann ministers", "崔铉的翰林任职、入相与《续会要》"),
    (mu, "杜牧", "《樊川集》作者，曾以黄州刺史论昭义", "由进士与制科起家，曾任史馆修撰、地方刺史。会昌年间致书李德裕，昭义战后另有贺启。", "杜悰是其从兄。", "dumu spring congratulations", "杜牧何以既写诗文，也向朝廷议昭义"),
    (guo, "郭谊", "昭义将领，参与推刘稹并在战败时请降", "刘从谏死后参与扶立刘稹。邢、洺、磁三州归降后，郭谊等杀刘稹、致书王宰，后被石雄拘送京师处死。", "关于其生平，可确证的活动集中在昭义继任与战争收尾。", "liu ann autumn", "郭谊为何从拥立刘稹走到杀帅请降"),
]
for pid, name, call, summary, note, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=[])

topics = [
    (taiyuan, "从少发一匹绢到太原兵变", "横水戍卒、太原军府与榆社士卒的家人", [lishi, mian, dey, wu],
     [
         ("出军之前为何有人求缓", "会昌三年岁末，唐廷从河东调军赴榆社。太原军府缺绢，李石用自己所存补给，仍只能按每人一匹发给，少于原来两匹的犒赐。军士想过年后再行，监军仍催出发。"),
         ("杨弁夺军府后，消息怎样到京", "会昌四年正月初一，杨弁率众据军府，李石出走。朝中既收到监军等人报告，也出现对乱军人数和兵甲的不同说法。编年保存了使者夸说军容和李德裕当场质疑的经过。"),
         ("家属为何改变了战局", "编年叙榆社河东兵担心外镇军队进入太原后殃及家人，推监军吕义忠回师，自行夺回太原。正月收城、随后报捷、杨弁等被送到京师处置，是不同节点。"),
     ], "spring ann shi_li"),
    (three, "邢、洺、磁三州为什么相继归降", "税商、军赏和将士家属牵动前线", [yuan, he, zhen, dey],
     [
         ("先看这三州在哪里", "邢、洺、磁是昭义所领太行山东侧的三州。这里的山东指山的东侧。北面的成德与东面的魏博分别受命作战。"),
         ("从商户征取扩大到哪些人", "编年记王协请税商人，实际逐户估价，连日用器具也计入，折成绢价取十分之二。邢州一些富商的子弟在军中，家人被拘引起兵士反对；地方官、将领随后向成德请降。"),
         ("同属昭义，洺州和磁州走了哪两步", "洺州先前给兵士一端布，后说要抵冬赐。王钊开仓给绢和谷粮，后向魏博请降。磁州安玉听闻前两州已降，也向魏博请降。归降的先后及报至长安的月份可分别核对。"),
     ], "autumn ann yuan he"),
    (surrender, "郭谊杀刘稹以后，为何仍被朝廷处死", "请降、入潞、献俘和秋日处决", [guo, zhen, shi, zai, du, dey],
     [
         ("三州相继归降后，潞州出了什么事", "郭谊、王协等在潞州改换军府人事并杀刘稹，遣人将消息送到王宰军中。编年记郭谊期待另获任命。杀刘稹和石雄随后进城分属不同阶段。"),
         ("朝议如何看待请降", "李德裕认为郭谊既参与此前拒命、又杀刘稹求赏，主张处罚。杜悰在编年所记朝议中提出可赦，武宗并未采用。朝廷命石雄赴潞州，多名军将被拘送京。"),
         ("后来史家怎样评价", "司马光把郭谊和淮西董重质并举，认为二人做法应受罚，也认为既接纳归降便不宜再处死，可远徙。这个判断是北宋史家的评议。武宗朝原来的处分载于本纪九月。"),
     ], "autumn ann liu shi"),
    (relief, "昭义战后，哪些赋税和差役得到减免", "五州给复、行军沿线免秋税、土团归农", [wu, lujun, dey, shi],
     [
         ("诏书先分清两类地方", "八月，刘稹首级送到京师后，朝廷诏昭义五州给复一年，免军队所过州县当年秋税。给复是一定时段内的赋役减免。五州给复和沿线免秋税的地域及期限各有规定。"),
         ("加征与土团怎样处置", "诏书同时免除刘从谏以来额外增加的赋敛，并遣临时征集的地方土团回乡务农。由军中回来和重新安排秋季生产，对住户是具体的战后转折。诏书未载各县落实账目。"),
         ("州镇也发生重新组合", "九月的材料记泽州改隶河阳。卢钧赴潞州，编年说他安抚归来的昭义散卒。地方政区、军府领属和村户减免分别影响战后的恢复。卢钧后来还请朝廷缓处被列为同谋的军士，奏请未获准。"),
     ], "autumn ann"),
    (finance, "会昌四年怎样整合财计、核减官额", "度支、盐铁、转运与几套不同的官额数字", [du, zhong, gong, lishen, dey],
     [
         ("三项使务怎样集中", "武宗本纪载朝廷合度支、盐铁、转运为一使，七月杜悰入相后兼领。度支涉及经费，盐铁使管相关收入，转运事关各地物资输送。职位合一可由任命核知，账务是否已完全并为一体仍需其他记录。"),
         ("核额为什么可以查旧档", "柳仲郢本传记吏部有人提议再向天下州府发牒索额，柳仲郢指出各州每冬已有报缺，主张利用既有材料。通过常年呈报整查额外职位，也是在收紧另找途径求官的空间。"),
         ("为什么保留不同数字", "本纪七月记拟减一千一百一十四员，《资治通鉴》六月记柳仲郢奏减一千二百一十四员，旧书本传约记一千二百员。现存考异还保存较大的计数。时间和统计口径都可能影响数字，实际撤任要另据官籍。"),
     ], "ann spring compare zhong du"),
    (temples, "会昌四年的钟声、巡礼与七月供养", "从圆仁日记读寺院生活在毁佛前的变化", [en, wu],
     [
         ("如何看见僧人在城里的行动范围", "圆仁记长安僧尼外出须在钟声之前返寺，不许擅宿别寺。他又在三月条记朝廷限制若干寺院和灵迹的供养与巡礼，列举代州五台山等地。此处依日记记录其可见的管束。"),
         ("七月十五日原来怎样度过", "圆仁写诸寺供养常陈花、蜡与果树形装饰，京城有人巡寺随喜。会昌四年的供具被命移往兴唐观。日记的情绪来自一位住在长安的僧人，能看出节日改变怎样触及街坊民众。"),
         ("迁移供物与大规模废寺分属何时", "会昌四年圆仁还记及坊内佛堂、兰若和石幢受到清理。会昌五年本纪才另载祠部检括、并省各地佛寺和清点金属造像的诏令。可从日记的日常限制读入次年的制度变动。"),
     ], "diary ann"),
    (examine, "会昌末年的进士应看家世还是文章", "贡院主司、宰相复核与寒门应举", [wu, dey, xuan],
     [
         ("榜上人选为何再经讨论", "会昌四年岁末，武宗本纪载王起前些年知贡举，录取之后再呈宰相复核。堂上有人说考试取舍应由主司掌握，也指放榜人数太少。"),
         ("皇帝与宰臣各把重心放在哪里", "武宗希望看真实才艺，也谈到权势妨碍普通人进身。李德裕则提到官宦子弟自小熟悉朝仪仍有实际优势。两人的发言同在一次较长的问答里，各自举例所针对的问题不同。"),
         ("一次廷议留下了什么", "本纪保存的是争论和此前落第个案的追述。取士结果要从各年贡举或复试记录查，会昌五年另有翰林覆试。可由此辨考试程文、官场习得和家庭资源如何进入晚唐的用人议论。"),
     ], "ann spring"),
    (writing, "从杜牧的贺启看晚唐怎样书写战功", "《贺中书门下平泽潞启》中的地理、往事和期待", [mu, dey, du],
     [
         ("在贺启里怎样读上党的位置", "杜牧以京洛、蒲津、太原与河朔几处说明上党为何牵动各镇，又举太行、夷仪等地势。这是贺启中为说明战事分量而写的地理关系，可以和昭义五州的实际领属对读。"),
         ("为什么要引周公和淮西", "贺启将昭义胜事与周公东征、唐宪宗讨淮西比较，用先前耗时衬出这次取胜较快。篇中对兵力和军势的写法服务于祝贺，具体战果仍宜查编年和本纪。"),
         ("从祝贺里看到哪些政治期待", "文末由停战写到河湟、学校和百姓休息。此处是作者对胜利后施政的愿望。武宗朝实际颁下的五州给复、免秋税、遣土团归农，另有相应诏令可循。"),
     ], "congratulations dumu autumn"),
    (after, "昭义战后为何追问牛僧孺和李宗闵", "朝臣旧议、未取得的书信和随后贬谪", [niu, zong, dey, lihui, liu],
     [
         ("旧事在新案中被怎样提起", "李德裕将刘从谏早年入朝又返镇与此次昭义用兵联系起来，奏称牛僧孺和李宗闵应为当年的处理担责。刘从谏入朝的任官史与此时归责各有语境。"),
         ("所查书信有几层来源", "编年说派人到潞州求通信，并未取得书信，后来孔目官称信已焚。御史台问话后还有河南官员转述牛僧孺在闻捷时的反应。可查的是奏报和审问过程，无法以它们复原那些信的全文或确认实际存在。"),
         ("贬谪为何要按时序分读", "十月和十一月记多次处分，牛僧孺最终被贬循州长史，李宗闵长流封州。处置的台阶、尚存证词与执政者的说法可一一对应，便于认识军后追责如何延伸到朝中旧人。"),
     ], "autumn ann"),
]
for oid, title, subtitle, persons, sections, keys in topics:
    body = "\n\n".join(f"{heading}\n\n{paragraph}" for heading, paragraph in sections)
    put("objects", oid, title=title, subtitle=subtitle, people=persons, symbol="doc.text", image=None,
        dynasties=["tang"], body=body, note="", sources=evidence(keys))


def event(key, month, category, title, body, impact, keys, roles=None, objects=(), year=844):
    era = "会昌四年" if year == 844 else "会昌三年"
    civil = f"{year}—{year + 1}" if month.startswith("十二月") else str(year)
    identifier = eid(key)
    roles = roles or {wu: "在位时所记"}
    put("events", identifier, year=f"{era}{month}（{civil}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=list(objects))
    extend(tables["reignContexts"][wu], "events", [identifier])


event("xuan_in", "五月", "政治", "编年记翰林承旨崔铉获武宗用为宰相",
      "《资治通鉴》把崔铉同平章事列在会昌三年五月，称武宗密召学士韦琮草制。",
      "《旧唐书》武宗本纪在会昌四年八月记拜相，列传笼统写会昌末。宰相表也列在843年五月。", "spring ann xuan ministers",
      {xuan: "从翰林任宰相", wu: "下命草制"}, [finance], year=843)
event("dumu_letter", "春夏间", "政治", "黄州刺史杜牧致书李德裕，比较昭义和淮西",
      "武宗朝商议用兵时，杜牧写信谈昭义。编年节录书中对淮西旧战与上党情势的比较。",
      "信件所引有转述的旧将说法。奏议、实际决策与后来杜牧的贺启可分读。", "spring dumu",
      {mu: "以黄州刺史致书", dey: "接收议论", wu: "在位时所记"}, [writing], year=843)
event("yang_mutiny", "正月1日", "军事", "杨弁率军士据太原，李石离城",
      "正旦，横水戍卒出军前的给绢和行期争执扩大。杨弁率众占据太原军府，李石出走汾州。",
      "岁末欠饷、元日夺取军府和此后向刘稹通使是不同阶段。", "spring ann shi_li",
      {lishi: "原河东节度使，出太原", wu: "在位时军府被据"}, [taiyuan])
event("new_year", "正月1日", "文化", "泽潞战事期间，长安再停元会",
      "武宗本纪记当年正旦因泽潞用兵停元会。前一年也因军队在外停过元会。",
      "同日发生太原兵变。前代节礼在战争期间可以因朝令暂时从简。", "ann", objects=[taiyuan])
event("meat_rule", "正月", "社会", "朝廷调整斋日禁屠的时间",
      "本纪记武宗诏限制断屠日，正月、先帝忌日与开元旧敕中的三元日各有安排，其余月份放宽。",
      "告示把传统斋日、宫廷礼制和肉食交易联系起来。圆仁也记停三长月，措辞可与本纪对照。", "ann diary",
      {wu: "颁调整禁屠之敕", en: "日记另记三长月变动"}, [temples])
event("mutiny_envoy", "正月", "政治", "太原使者还朝，廷议追问兵甲与财粮",
      "中使马元实夸说杨弁军兵甲甚多。编年记李德裕以太原兵力、甲械和军饷实况质疑其说。",
      "使者的话是夸张的估计。朝廷最后并未给杨弁节钺。", "spring",
      {dey: "按军饷和兵甲驳使者之说", wu: "在位时决定应对"}, [taiyuan])
event("taiyuan_recovered", "正月", "军事", "榆社河东军随吕义忠收回太原",
      "榆社河东士卒听闻外镇将进兵太原，忧及留在城中的家人，推监军吕义忠回师，擒杨弁。",
      "本纪与编年都把收太原系于正月。吕义忠上报及杨弁被送到京另记。", "ann spring shi_li",
      {wu: "在位时收到军变消息", lishi: "此前出离太原", dey: "参与朝廷应对"}, [taiyuan])
event("taiyuan_transfer", "二至三月", "政治", "崔元式接镇河东，李石离任",
      "朝廷以崔元式领河东。编年同条又记李石任太子少傅、分司。崔元式此前在河中任职。",
      "本纪将崔元式受命系在二月，通行《资治通鉴》置于三月条下。", "ann spring shi_li",
      {wu: "调河东主帅", lishi: "退离河东"}, [taiyuan])
event("yang_execution", "二至三月", "政治", "杨弁等从太原送京处置",
      "太原军府被收复后，杨弁等被押送京师，在狗脊岭处死。",
      "本纪与通行编年对此有二、三月的月次出入，收城则都记在正月。", "ann spring",
      {wu: "在位时所记", lishi: "被逐事件涉及其所领军镇"}, [taiyuan])
event("ennin_letters", "二月", "社会", "圆仁记越州圆载因衣粮不继遣弟子求助",
      "越州来人带来圆载的书信，说衣粮耗尽，遣弟子等往日本求助，也托人递呈入京所需文书。",
      "这封信在圆仁日记中转录，记录旅居僧人的日常开支和入城所需手续。", "diary",
      {en: "记录越州来信", wu: "在位时所记"}, [temples])
event("pilgrim_limits", "三月", "文化", "圆仁记五台山等地供养和巡礼受限",
      "圆仁三月记代州五台山、泗州普光王寺、终南山五台及凤翔法门寺等地供养与巡礼受限制。",
      "日记列举受影响的地点与施主、僧尼。现存记述不能给出每一地的实际执行期限。", "diary",
      {en: "在长安记朝命", wu: "在位时所记"}, [temples])
event("zhao_title", "三月", "文化", "赵归真获道门教授称号",
      "武宗任用道士赵归真。本纪称左右街道门教授先生，编年用右街道门教授先生。",
      "不同书籍对职衔范围有异。皇帝与宰臣有关亲近道士的谈话也保存在编年。", "ann spring diary",
      {wu: "授赵归真称号", dey: "此后有奏谏"}, [temples])
event("shi_west", "三月", "军事", "石雄正式任泽潞西面招讨",
      "本纪记原晋绛行营副招讨石雄改为泽潞西面招讨，汾州刺史李丕为副。",
      "此条是本纪所载的正式调任，与前一年接掌行营的记录相接。", "ann spring shi",
      {shi: "由行营差遣转任西面招讨", wu: "下任命"}, [surrender])
event("hehuang", "春夏间", "政治", "唐廷议河湟诸州，遣刘濛巡边",
      "唐廷因回鹘衰弱和吐蕃内争，议河湟旧地，命刘濛巡察并着手筹备粮食、器械等。",
      "《考异》据李德裕奏状将奉使系于会昌四年春夏，说明具体月日未详。朝廷当时仍在调查与筹备。", "spring compare",
      {wu: "在位时遣巡边使", dey: "时在中枢议边事"})
event("mian_heyang", "春间", "军事", "刘沔从义成调河阳，朝廷调整昭义诸军分工",
      "编年记在调整对昭义的军务时调刘沔任河阳节度，时王宰仍领忠武军参与战事。",
      "一次调镇同时牵动地方差遣和行营任务。王宰随后在四月进攻泽州。", "spring ann zai",
      {mian: "移河阳", zai: "昭义行营将领", wu: "下调任军帅之命"}, [three])
event("zai_ze", "四月", "军事", "王宰率军进攻泽州",
      "本纪与编年均记王宰四月进攻泽州。此前朝廷曾责其进兵迟缓。",
      "编年有李德裕推测王宰顾念亲属与其他将领进度的说法。判断个人动机须当作朝臣奏议中的判断来读。", "ann spring zai",
      {zai: "忠武军主将", dey: "此前奏议催行", zhen: "昭义留后", wu: "在位时所记"}, [surrender])
event("joint_petitions", "六月", "政治", "本纪记谏官日常论事原则上各具署名",
      "朝廷敕谏官各按本人的见解议公事，通常不得连署；论大政仍许联名。",
      "敕文对一般与重大政事有区别。是否违令需要结合后来的具体奏疏判断。", "ann",
      {wu: "发布敕令"}, [examine])
event("qiu_posthumous", "六月", "政治", "朝廷追削仇士良官爵并籍没家产",
      "仇士良去世后一年，本纪记有宫中人报告其旧事，朝廷追削原官与赠官，籍没家产。",
      "书中列其家兵仗数量为搜检所得报告，可与前一年退职、死亡分开阅读。", "ann spring",
      {qiu: "去世后遭追削", wu: "下朝廷处分"})
event("gong_debt", "六月", "经济", "崔珙旧任盐铁转运时的款项遭追问",
      "本纪记崔珙因先前领盐铁使时宋滑院欠钱遭再贬，所载名目为九十万贯。",
      "这是处分所列的款项，尚缺当年的收支明细可核。它同合并财计使务列于本纪相近位置。", "ann",
      {gong: "因原任使务被追责", wu: "在位时有贬命"}, [finance])
event("fiscal_merge", "六月", "经济", "唐廷合度支、盐铁、转运为一使",
      "本纪在六月记武宗命三项财计使务合为一使，七月又记杜悰入相兼领。",
      "敕的对象是总领使务。三类具体财计仍可从经费、收入和运输分别认识。", "ann spring",
      {wu: "下合使之命", du: "随后兼领三项使务"}, [finance])
event("posts_audit", "六月至七月", "经济", "柳仲郢核减官额，史书所载员数有异",
      "吏部郎中柳仲郢建议利用各州冬季既有的官缺报册核减。编年六月记一千二百一十四员，本纪七月记一千一百一十四员。",
      "本传概写约一千二百员，《考异》还列其他数字，现存文本不足以统一为实际撤职人数。", "zhong ann spring compare",
      {zhong: "据官缺旧报核额", dey: "奏令核减", wu: "下核减之诏"}, [finance])
event("festival_offerings", "七月15日", "社会", "圆仁记长安寺院七月供品移往兴唐观",
      "从前七月十五日，长安有人巡寺观供。圆仁记这一年按命把诸寺的供花等移往兴唐观。",
      "这份日记还留下供具、观礼与居民反应，有助于理解节日如何在坊间发生变化。", "diary",
      {en: "记供具转移和见闻", wu: "在位时所记"}, [temples])
event("yangzhou_singers", "七月", "社会", "从扬州选倡女入宫的命令被叫停",
      "编年记唐廷本拟令监军从扬州征选善行酒令的倡女。监军请杜悰同办，并想另选良家女子训练，杜悰拒绝参与。",
      "武宗随后撤回征选之令。编年将这件事与杜悰获相职的朝廷评价相连。", "spring",
      {du: "拒参与监军征选", wu: "命停止采选"}, [finance])
event("du_in", "七月", "政治", "杜悰从淮南入相，兼领财计",
      "杜悰由淮南节度使入朝，同平章事，兼判度支并领盐铁转运等职。",
      "编年、本纪把杜悰入相系在七月，《新唐书》宰相表列在闰七月。李绅外任的记载也有常月与闰月之别。", "spring autumn ann du ministers",
      {du: "入相并兼财计", wu: "授相职", lishen: "随后领淮南"}, [finance])
event("lishen_huainan", "七月及闰七月", "政治", "李绅离中枢赴淮南",
      "杜悰进京后，原居中央的李绅受命赴淮南领军政。编年系于闰月壬戌。",
      "本纪把杜、李两次人事合列在七月。宰相表在闰七月把两人任命合载。", "ann autumn du ministers",
      {lishen: "由中枢赴淮南", du: "自淮南入朝", wu: "批准轮换"}, [finance])
event("grain_ears", "闰七月", "经济", "昭义降将称军中缺粮，妇人搓穗舂谷",
      "《资治通鉴》载高文端归降后说昭义军粮不足，有妇人在战时搓穗、舂谷，以供应军中。",
      "这是降将对朝廷的说明，提供了民众卷入军粮筹集的细节。妇女身份和供粮总量仍无详册。", "autumn",
      {zhen: "原所属军府", dey: "从降将处听取当地情形", wu: "在位时所记"}, [three])
event("household_levy", "闰七月", "经济", "昭义以税商为名，估算编户家产征取",
      "王协提议向商户征税。编年叙各州实际查估编户家产，包括日用器具，按估值折绢取十分之二。",
      "邢州被征户中有军士的家人。额外财赋、征收办法和兵士倒向另一方，可以沿事件对读。", "autumn",
      {zhen: "军府所辖", yuan: "随后受邢州请降", wu: "在位时所记"}, [three, relief])
event("xing_defects", "七月及闰七月", "军事", "邢州闭城改向成德请降",
      "邢州征收家财激起军士反对。编年载裴问与刺史崔嘏协同向成德王元逵请降，高元武也转降。",
      "本纪简写裴问等以城降，所列官职与编年有出入，事在八月合报之前。", "autumn ann yuan",
      {yuan: "接邢州请降", zhen: "失去邢州", wu: "之后接合报"}, [three])
event("ming_defects", "七月及闰七月", "军事", "洺州开仓给军士，随后向魏博请降",
      "编年记洺州军士对以所领布抵冬赐及额外征税不安。王钊开仓给绢与谷，然后闭城向何弘敬请降。",
      "这里同时发生粮仓掌管者改变和领属转移。洺州所归为魏博方面，邢州则向成德归降。", "autumn ann he",
      {he: "受洺州请降", zhen: "失去洺州", wu: "之后接合报"}, [three])
event("ci_defects", "七月及闰七月", "军事", "磁州安玉得知两州已降，继而转归魏博",
      "编年记安玉在磁州听说邢、洺两州已降，随即向魏博何弘敬请降。",
      "三州归降在史书中合报，具体行动及归降对象可以分条辨明。", "autumn ann he",
      {he: "受磁州请降", zhen: "失去磁州", wu: "之后接合报"}, [three])
event("three_report", "八月", "政治", "成德、魏博向长安合报邢洺磁三州归降",
      "编年八月记成德、魏博报三州已降。朝廷曾命卢弘止办三州留后事务，随后改令宣慰三州与成德、魏博。",
      "武宗本纪将归降列入七月。发生、奏到京师和最终接收办法分开看，才能理解新领属。", "autumn ann yuan",
      {yuan: "成德报邢州归降", he: "魏博报洺、磁归降", wu: "收到奏报", dey: "议接收办法"}, [three])
event("guo_kills", "七至八月", "军事", "郭谊等杀刘稹，向王宰军中致书请降",
      "三州归降的消息传入潞州后，郭谊等进一步控制军府，杀刘稹，遣人致书王宰归降。",
      "本纪把事列入七月，编年叙于八月三州报至后。石雄奉命入潞与京师后来处置郭谊各有阶段。", "ann autumn liu",
      {guo: "参与杀刘稹并遣人请降", zhen: "在潞州军府被杀", zai: "接请降文书后奏闻", wu: "此后裁决"}, [surrender, three])
event("guo_debate", "八月", "政治", "朝廷议如何处置杀刘稹后请降的郭谊",
      "李德裕主张追究郭谊参与拒命及杀帅求赏。编年同时载新相杜悰提出可以赦免，武宗最终命出军接收潞州。",
      "谏议与执行应分开读。司马光后来对接纳归降及处死军将有不同评议。", "autumn ann",
      {guo: "为朝议所涉之人", du: "提出可赦", dey: "主张处置", wu: "裁决"}, [surrender])
event("cap_arrival", "八月", "军事", "战后朝廷受献俘，石雄奉命接收潞州",
      "武宗本纪记八月安福门受献俘；编年另叙石雄进潞州、拘郭谊等军将并押送入京。",
      "各书对到京内容、入潞和送俘的次序有差别。安福门受俘、战区交接、九月处分各有记录。", "autumn ann shi",
      {wu: "在长安受俘", shi: "奉命赴潞州", guo: "被拘押", zai: "奏报并送献"}, [surrender])
event("relief_orders", "八月", "经济", "昭义五州给复一年，行军所过州县免当年秋税",
      "编年在刘稹首级送抵长安后记诏，昭义五州给复一年，军行所过州县免当年秋税，刘从谏以来加征部分也减免。",
      "五州给复和沿线免秋税适用范围不同。史书未留各县实际执行的细账。", "autumn",
      {wu: "发布蠲免诏", lujun: "后赴潞州接任"}, [relief])
event("dumu_congratulates", "秋间", "文化", "杜牧作《贺中书门下平泽潞启》",
      "《杜樊川集》保存杜牧致中书门下的贺启，写上党地势，并举周公东征与唐宪宗讨淮西作比较。",
      "贺启体现地方官如何书写战功，文中对战后河湟、学校和百姓休息的说法是期待。", "congratulations dumu autumn",
      {mu: "撰贺启", dey: "时任宰相", wu: "在位时所记"}, [writing, relief])
event("home_farm", "八月", "社会", "昭义战后遣土团归农",
      "同一战后诏书还命解散此次征集的地方土团，让其回乡务农。",
      "土团归农、州县税额减免和职业军人的论功行赏分别办理。", "autumn",
      {wu: "下遣土团归农之令", lujun: "此后安抚散卒"}, [relief])
event("guo_execution", "九月", "政治", "郭谊等抵京后被处死",
      "郭谊等人在石雄接收潞州后被送长安。九月本纪记郭谊、王协等被处死，并录处分文书。",
      "经手请降与处刑相隔一段时日。编年之后的史评出自北宋司马光。", "ann autumn liu",
      {guo: "请降后被处死", shi: "先拘押送京", wu: "下诏处置"}, [surrender])
event("lu_enter", "九月", "政治", "卢钧入潞州任昭义节度，并安抚散卒",
      "卢钧在昭义未平时已有招抚差遣，平定后由襄阳赴潞州专任昭义。编年记散卒赴道归附，卢钧加以安抚。",
      "早期招抚任命与正式到镇是两步。州县归属和军众安置也各有诏令。", "ann autumn",
      {lujun: "到潞州接手昭义", wu: "下任用之诏"}, [relief])
event("leniency", "九月", "社会", "卢钧请宽处昭义被指为同谋的军士",
      "编年记战后有人受命上报曾与刘稹同谋的军士。卢钧担心处分牵连无辜，上奏宽处，未得同意。",
      "归镇散卒获抚恤与另批军士遭追究同时见于编年，战后经历因人而异。", "autumn",
      {lujun: "奏请从宽", wu: "在位时未准", zhen: "旧部成为追究对象"}, [relief, surrender])
event("chengde_withdraw", "九月", "军事", "朝廷命成德退兵，由卢钧招抚复闭之城",
      "编年载部分昭义属城在王元逵处死当地人后再度闭城。唐廷批准成德退军，并命卢钧另遣使安抚。",
      "归降后的地方并非马上安定。接收、处置人员以及再行招抚分别有记录。", "autumn yuan",
      {yuan: "所属成德接退兵之命", lujun: "领昭义并遣使安抚", dey: "奏请停止攻讨", wu: "批准撤军和招安"}, [relief, three])
event("ze_reassign", "九月", "政治", "朝廷改泽州隶河阳节度",
      "《资治通鉴》记战后以泽州隶河阳。武宗本纪并记以河阳三城镇遏使置孟州，将怀、孟、泽纳入河阳节度。",
      "这是战后具体州治的重新配置。前一年的河阳军务和粮饷差遣另有过程。", "ann autumn", objects=[relief])
event("niu_probe", "十月", "政治", "朝廷追问牛僧孺、李宗闵与刘从谏旧事",
      "李德裕援引刘从谏曾入朝而获放还的旧事，遣人向潞州找通信。编年记未得书信，后有关于焚信与闻捷反应的口供和转述。",
      "经过询问与得见原件是两种证据。后来两人的贬谪按月次另记。", "autumn",
      {niu: "被追问早年论政", zong: "被追问早年论政", lihui: "参与御史台询问", dey: "向皇帝提出追问", wu: "在位时所记"}, [after])
event("niu_exiled", "十一月", "政治", "牛僧孺再贬循州，李宗闵长流封州",
      "编年十月已记牛僧孺、李宗闵数次调贬；十一月再贬牛僧孺为循州长史，李宗闵长流封州。",
      "多次处分发生在追问昭义旧事之后。对两人的指控仍缺相关书信原件。", "autumn",
      {niu: "贬循州长史", zong: "流封州", wu: "在位时所记", dey: "此前奏请追问"}, [after])
event("exam", "十二月", "文化", "武宗与宰臣议寒门、子弟及进士取舍",
      "本纪记王起过去主考后又呈榜请宰相复核，宰臣谈到主司权责及放榜人数。武宗说应看实艺，李德裕谈官宦子弟熟悉朝廷职事的优势。",
      "此为岁末朝议，记有不同用人标准。次年翰林覆试另有具体名额和结果。", "ann",
      {wu: "以实艺论取士", dey: "说明子弟熟习朝仪"}, [examine])

chapters = {
    du: [
        ("杜佑之孙与岐阳公主的婚姻",
         "杜悰是杜佑的孙子，父杜式方曾任桂管观察使。杜悰早年凭门荫入仕，元和九年获选为驸马，娶宪宗女岐阳公主。《旧唐书》把这次婚姻置于宫廷在卿士家择婿的叙述里。官府授予驸马都尉等职衔，后来他也在京师与地方长期任事。",
         "du", "du_in", [wu, mu]),
        ("公主去世触发了怎样的礼制议论",
         "杜悰任工部尚书、判度支时遇岐阳公主去世，迟未入谢。李珏向文宗解释当时驸马为公主服斩衰的做法。本传载文宗后来改令行杖期。一次家中丧事因牵涉国亲与朝臣礼制而进入诏书，可分别看杜悰一家的经历和新通制的规定。",
         "du", "du_in fiscal_merge", [wu, dey]),
        ("从京兆尹到地方节度再回财计",
         "杜悰历司农卿、京兆尹以及凤翔、忠武等节度，开成年间又管度支和户部。熟悉地方财用与中央经费是其履历中反复出现的职责。到武宗朝，他曾领淮南。会昌四年在淮南与京师互换官任的人，还有曾经在中央修史和议事的李绅。",
         "du ann spring autumn", "lishen_huainan du_in fiscal_merge", [wu, lishen]),
        ("扬州选人为何由他出面拒办",
         "编年记宫中命淮南监军选择擅长酒令的倡女，监军欲请杜悰同办，还计划选良家女子训练。杜悰认为诏下监军，自己不参与。监军上报后武宗撤命。由此能看到诸道监军和节度使在同一地方同时受朝命时，有时仍有不同责任与意见。",
         "spring", "yangzhou_singers du_in", [wu, lishen]),
        ("同掌财计使务，也参与战后议论",
         "杜悰入相后兼度支、盐铁转运。武宗本纪和编年将入相列在七月，宰相表列闰七月。昭义战后处理郭谊时，编年记录杜悰从供应难继出发谈可赦，李德裕主张追究。两段材料一个载职衔，一个载朝议，可以看到他在战时财计和战后处置中的不同职责。",
         "du ann autumn ministers", "fiscal_merge du_in guo_debate", [wu, guo, dey]),
        ("宣宗朝又在何处任事",
         "武宗晚年杜悰离相位，宣宗朝再在西川等地任职。本传说他在西川任上接纳维州归降，另历中枢和重镇。文宗时维州曾一度交还吐蕃，武宗时又追赠悉怛谋。几朝记载相连，维州何时请求归附、谁接手及早期旧案可分读。",
         "du ministers spring", "@v283_weizhou_reverse @v289_weizhou_review du_in", [wu, dey]),
    ],
    zhong: [
        ("从江夏幕府进入御史台",
         "柳仲郢字谕蒙，是柳公绰之子。元和十三年中进士，先在秘书省任校书郎。牛僧孺在江夏任职时邀他入幕，继而他入御史台。早年与牛僧孺的任用关系和武宗朝李德裕后来赏识他，都是本传明确载下的经历，可以并置阅读。",
         "zhong", "posts_audit niu_probe", [niu, dey]),
        ("文宗朝为何争论一件富平案件",
         "本传记富平一名列籍禁军者杀人，法司议罪，皇帝改为杖配，柳仲郢以监决职责上奏，认为处分偏轻。后又换御史监办，另一位御史也执奏，最终朝廷转令京兆府执行。记载留下几次经办与意见，涉及禁军军籍、御史职责和刑罚裁量。",
         "zhong", "joint_petitions posts_audit", [wu, dey]),
        ("如何用各州旧报核定缺额",
         "会昌三年已有吏部核定应减官额的诏命。次年本传称原拟再发文书向州府要额外官名，柳仲郢以各州每年冬季按例上报官缺，建议从存档核查。对等候补官的人，这意味着州府已有文书会成为查核依据，新增请托途径也可能减少。",
         "zhong ann spring", "@v289_official_cost posts_audit", [wu, dey]),
        ("裁官员数为何有几种写法",
         "本纪写七月吏部拟减一千一百一十四员，编年写六月柳仲郢奏减一千二百一十四员，本传概为一千二百员。《考异》还列《献替记》等更大的计数。几条文献的口径、月份与叙事层级各异，实际减员情况还需要官籍或受影响任官者记载相证。",
         "zhong ann spring compare", "posts_audit fiscal_merge", [wu, dey, du]),
        ("从谏造望仙台到经手京畿铸钱",
         "本传记武宗营望仙台时，柳仲郢连续上疏。后来任京兆尹，又受命办京畿铸钱。佛像铜材被收后，钱工曾提出在模上加新字，柳仲郢不同意。本传还另谈淮南的做法。具体所铸钱物及版别可待会昌五年的材料一并查对。",
         "zhong ann", "zhao_title festival_offerings posts_audit @v43t_huichang_buddhism", [wu, du]),
        ("为何说京畿和地方施政各有所重",
         "宣宗即位后，柳仲郢出郑州，后曾为河南尹、东川节度，另领盐铁转运。本传载有人议其在河南较宽，柳仲郢认为京畿与一般郡邑施政各有侧重。这些地方职位和先前御史、吏部经历相连，留下他面对案件、用人和地方治理的不同做法。",
         "zhong", "posts_audit joint_petitions fiscal_merge", [wu, dey, du]),
    ],
    yuan: [
        ("王廷凑死后，谁掌成德",
         "王元逵是王廷凑的次子。文宗朝王廷凑去世，军中先推元逵掌镇，朝廷继而准其领节度。武宗朝李回向河朔交涉时曾援引这类承继已经朝廷认可的旧例。读昭义继任争执，可以先顺着成德的军中推举、暂领与给节次序看。",
         "yuan ann autumn", "@v285_chengde @v285_chengde_grant @v289_lihui_depart", [he, wu, lihui]),
        ("与寿安公主成婚带来怎样的联系",
         "《新唐书》载王元逵娶绛王李悟之女寿安公主，并列婚聘物品，提到食具、良马等。这一婚姻让成德帅家与唐室成为姻亲。后来讨刘稹制称成德与魏博两帅各有地位，其中还提姻连王室，可与两家的军政职任并读。",
         "yuan edict ann", "@v289_edict three_report", [wu, he, dey]),
        ("会昌三年为什么成德先出军",
         "昭义军争袭节度，李德裕建议先使成德、魏博接受朝廷的差遣。王元逵领北面招讨。列传强调他接诏后即出军，编年另列战报与朝廷的加赏。魏博出军的进度和成德不同，七月李回还奉命宣慰诸镇，让各镇理解朝廷所给条件。",
         "yuan ann spring", "@v289_campaign @v289_lihui_depart @v289_he_moves", [wu, he, lihui]),
        ("邢州为何向成德归降",
         "编年把邢州军士的不满与征收家财联系起来，一些随军人员的父兄也被拘。裴问和崔嘏随后向王元逵请求归降。洺州和磁州改投魏博。地方如何决定归降和成德、魏博何时把消息奏到长安，都有不同时间。",
         "autumn ann yuan", "household_levy xing_defects three_report", [wu, zhen, he]),
        ("接收邢州以后为什么还有遣使",
         "三州归降后，朝廷一度拟置卢弘止为留后，后来改命宣慰。李德裕顾虑成德、魏博若提出占有三州，朝廷会难以回答。至于王元逵个人，史书载战后所得加官、封赏，与邢州最终由哪一方管辖是不同层次的安排。",
         "autumn ann yuan", "three_report lu_enter ze_reassign", [wu, he, dey]),
        ("成德如何又传到下一代",
         "王元逵在宣宗大中年间去世，由子王绍鼎接领成德，之后家族中又有王绍懿、王景崇承接。《新唐书》把军中推领、朝廷任命和寿安公主的家族联系都写入。同一军镇能够继续由一家掌握，其间每次领衔和实际治事仍要看对应年月。王元逵本人去世后的承位记在大中年间，离昭义战后加封已有多年。列传记身后赠太师，谥忠。",
         "yuan", "@v285_chengde_grant three_report @v43t_zhaoyi", [he, wu]),
    ],
    xuan: [
        ("崔铉和崔元略、崔元式",
         "崔铉字台硕，是任过京兆尹、判度支的崔元略之子。崔元式是元略之弟，太原军变后受命调河东。另一个在武宗朝领过盐铁的崔珙在这一时期被追问旧账。分清这几名崔姓官员，才容易看明白京师、河中与太原的人事记录。",
         "xuan ann spring", "xuan_in taiyuan_transfer gong_debt", [wu, gong, lishi]),
        ("怎样从使府掌书记者进入翰林",
         "崔铉进士及第，数次入地方使府，曾任荆南、西蜀掌书记。武宗初入朝，任左拾遗，后掌制诰并受召入翰林。地方掌书与宫中起草诏令都面向文书，但经办的对象不同。他后来以翰林承旨的身份获得入相任命。",
         "xuan ministers spring", "xuan_in du_in", [wu, du]),
        ("两种拜相月次怎样对读",
         "编年与《新唐书》宰相表都在会昌三年五月列崔铉入相。编年另写武宗密召韦琮草制，宰相与枢密事先不知。《旧唐书》武宗本纪在会昌四年八月又有授相职记载。列传笼统说会昌末，可知前后记载存在差别。",
         "spring ann xuan ministers", "xuan_in cap_arrival", [wu, dey]),
        ("他的第一次相职怎样结束",
         "武宗朝崔铉罢相，列传说外为陕虢观察使，并将此事与李德裕不相善联系起来。本纪和宰相表对离职时间和随授职务仍有不同记载。可用后来的就任地方差遣对照中枢除官文字，避免用传记只言片语概括他在朝任事。",
         "xuan ann ministers", "xuan_in du_in niu_probe", [wu, dey, du]),
        ("为何又主持进呈《续会要》",
         "宣宗朝崔铉由外任再入相，大中七年进馆中学士编成的《续会要》四十卷。会要按政事门类汇集制度成例。此前武宗朝重修《宪宗实录》，由李绅等进书四十卷。书名、体例与经手史官各别，可以用两次进书认识晚唐的官修文献。进呈人可代表馆阁，书稿则由参与编纂的学士共同整理。",
         "xuan ministers ann", "@v289_archives_finish xuan_in", [wu, lishen]),
        ("从淮南到江陵",
         "崔铉在宣宗后期出为淮南节度使，咸通初又曾移镇襄州。传记记庞勋事起时他在荆南，参与所在区域的布置，后来卒于江陵。相比于会昌间由翰林入相，这段履历显示晚唐宰臣亦会长期外任，从远处军镇承接朝廷命令。其外任各镇须按日后纪传所载次序读。",
         "xuan ministers", "xuan_in lishen_huainan", [wu, lishen, du]),
    ],
    guo: [
        ("昭义军府为什么需要将领拥立",
         "郭谊是昭义大将，编年称兖州人。刘从谏病重时军府已有布置，死后对外一度秘不发丧。郭谊等参与安排刘稹权领，并向朝使请求沿河朔事体。昭义将吏、朝廷使者和军镇监军各有行动，接掌军务和获得中央任命当时仍是两件事。",
         "liu ann autumn", "@v289_liu_dies @v289_zhen_claim guo_kills", [liu, zhen, wu]),
        ("邢、洺、磁相继归降之后",
         "会昌四年，昭义东部三州先后转降成德、魏博，被征家户中有军士家属，军中此前也曾出现赏赐不满。三州的变化传至潞州，郭谊逐渐掌控军府内局面，和王协等商议杀刘稹以求自保。这里的各州军政变化有自己的过程。",
         "autumn ann", "household_levy three_report guo_kills", [zhen, he, yuan]),
        ("请降书为何到了王宰军中",
         "《资治通鉴》叙郭谊等杀刘稹以后，遣人携表及书到王宰军。王宰将消息报朝廷，同一时期石雄仍在另一面负有招讨职责。请降书先到王宰、中央另命石雄接管潞州，涉及不同军镇与不同阶段，不能笼统只写一将平昭义。",
         "autumn ann shi", "guo_kills guo_debate cap_arrival", [zhen, shi, zai, wu]),
        ("朝廷怎样商议是否宽免",
         "李德裕把郭谊在继任与杀帅两段中的行为联系在一起，主张追究。杜悰在编年所记对话中称可赦。武宗下令石雄入潞，郭谊等被拘送京师。军府以报降求自保的诉求、朝议中的不同意见和最后判处，各在不同记载中留下痕迹。",
         "autumn ann", "guo_debate cap_arrival guo_execution", [wu, du, dey, shi]),
        ("潞州争斗里还有哪些家族",
         "编年在潞州一段同时涉及刘氏宗族、军中将校和过去投奔刘从谏的京城官员亲属，部分人曾与甘露之变后逃亡有关。武宗本纪九月处置文书另有名单。两处名单和叙事顺序有差别，可以确定内斗和事后的朝廷处置都牵涉家属，也使一部分旧案中离京的人再次见于史籍。",
         "autumn ann liu", "@v43t_ganlu guo_kills guo_execution", [liu, zhen, wu]),
        ("司马光后来怎样评郭谊一案",
         "编年叙郭谊等被处死后，司马光以宋代史臣身份另作评语。他认为郭谊负罪，也主张既然接纳其归降，可以远流而不杀。两唐书保留的处分与编年所载朝议是事件材料，司马光所问则是后来如何理解朝廷守信与惩处之间的关系。",
         "autumn ann", "guo_debate guo_execution @v43t_zhaoyi", [du, dey, wu]),
    ],
    mu: [
        ("杜牧从什么样的家庭和科举经历出发",
         "杜牧字牧之，祖父杜佑曾任宰相并撰《通典》，父杜从郁曾任朝官。杜牧与杜悰为从兄弟。杜牧先中进士，又在制科得第，早年职务从校书与使府开始。《旧唐书》把两人的仕途分写在杜佑家族传中，阅读时可以由家世走到各自的任职。",
         "dumu du", "dumu_letter du_in", [du, wu]),
        ("幕府、御史台和史馆有什么不同",
         "他曾在江西、宣州和淮南等地的使府任职，后有监察御史和史馆修撰等官衔。幕府文书、台官监察与修史是不同的事务。后来外任知州时仍向中枢写信谈政，那些书信和文学作品一起保存下来，对理解地区官员怎样参与朝议有帮助。",
         "dumu spring", "dumu_letter xuan_in @v289_archives_finish", [wu, dey, xuan]),
        ("黄州任上怎样比较两次用兵",
         "会昌三年，编年记黄州刺史杜牧致书李德裕。他提到曾听淮西旧将谈起当年战争，也把昭义同早先的淮西局势相比。信里既有旧事的转述，也有本人对当时的判断。史书后来节录了他的说法，至于实际采纳多少，应与诏令和地方行动参看。",
         "dumu spring", "dumu_letter @v289_campaign", [wu, dey, zhen]),
        ("战后祝贺文为何再次写到淮西",
         "《贺中书门下平泽潞启》先用京洛、太原和河朔说明上党位置，再用周公东征和宪宗讨淮西衬托战事收束。文中的地方与旧战在贺辞中各有作用。读史时还可以对照军镇报告，辨认文章为祝贺而采用的语气和计数。",
         "congratulations autumn", "dumu_congratulates cap_arrival", [wu, dey, du]),
        ("胜后文章中的愿望落到哪些民事",
         "贺启末写希望人们在止战后休息，也希望学校和边政得以整顿。编年保存了实际下达的昭义给复、行军沿线免秋税、土团归农诏。文辞表述的期待和州县收到的指令可以并读。这样也能看见诗文作者关心的事与实行政令之间的距离。",
         "congratulations autumn", "dumu_congratulates relief_orders home_farm", [wu, dey, lujun]),
        ("从州县任职返回掌文书",
         "杜牧还曾任池州、睦州和湖州刺史，后来入为考功郎中、知制诰，再迁中书舍人。本传又记他为《孙子》作注，并留文集。不同时间所写文章的对象各异，史迹所录昭义贺启可放回他的任官线索，辨认抒情作品与写给中枢的文书。",
         "dumu congratulations", "dumu_letter dumu_congratulates exam", [du, wu, dey]),
    ],
    en: [
        ("在长安之外，还有谁尝试进京",
         "会昌四年二月，圆仁记越州押衙送来圆载书信。圆载衣粮不足，通过弟子求补给，也设法向朝廷递交入京请求。书信所述的经费缺口、过递文书和联络使者，与圆仁在京登记住处的经历相接，能看出求法行途中不同地方的手续。",
         "diary", "ennin_letters @v289_en_report", [wu, dey]),
        ("从钟声到七月十五日",
         "圆仁记僧人须在钟响之前回寺，不能随意在另一寺停宿。又记七月十五日长安人原有巡寺观供的习惯，花蜡与果树形装饰被移交兴唐观。个人日记提供城中宗教生活的变化，会昌五年的广泛废寺和收铜另有敕令可对看。",
         "diary ann", "pilgrim_limits festival_offerings @v43t_huichang_buddhism", [wu, dey]),
    ],
    lishi: [
        ("太原军府失守前，给绢为何引发争执",
         "李石由荆南改领河东后，军府急调横水戍卒出征榆社。岁末缺绢，他动用私人所存仍只能给一匹。军士请求过完正旦再动身，出军的要求继续催促。杨弁正月初一据城，李石离开太原，几个动作在编年中先后可查。",
         "spring ann shi_li", "@v289_taiyuan_pay yang_mutiny taiyuan_recovered taiyuan_transfer", [wu, dey, mian]),
    ],
    lujun: [
        ("从兼招抚到真正进入潞州",
         "会昌三年朝廷已经把昭义招抚差遣交给卢钧，彼时他仍自襄阳任事。刘稹死、诸将被拘后，卢钧正式到潞州，编年记有昭义散卒归附并受到抚恤。战后另外分给泽州新领属，昭义军府、周围州县与居民各有要办的事情。",
         "autumn ann", "@v289_lu_recruit lu_enter relief_orders leniency ze_reassign", [wu, dey, shi]),
    ],
    wu: [
        ("昭义战事收束之后，朝廷要处理什么",
         "会昌四年元日太原先有军变，朝廷一面处置河东，一面继续要求诸军平定昭义。年底以前已有邢洺磁转降、潞州接手、军费与减税等后续。圆仁同时记录巡礼和寺院节日受限。把朝廷命令、地方报书与日记并列，能读到当年调整如何触及财计、兵户与寺院。",
         "ann spring autumn diary", "yang_mutiny three_report relief_orders fiscal_merge festival_offerings", [lishi, yuan, du, en, dey]),
    ],
    zhen: [
        ("三州接连归降以后，潞州怎样失去控制",
         "编年在昭义收尾时追叙王协主持征收、邢州军士家人遭拘、洺州军粮支领争执和磁州闻讯归降。这些消息传到潞州后，军府矛盾加深，郭谊等人杀刘稹并向王宰请降。本纪和编年编排月次有异，次第仍可分为三州转向、军府内变、石雄受命。",
         "autumn ann liu", "xing_defects three_report guo_kills cap_arrival", [guo, yuan, he, wu]),
    ],
    dey: [
        ("战后如何处置归降军将与沿线百姓",
         "郭谊遣人报王宰后，李德裕在朝议中主张追究，杜悰则说可以宽免。武宗后来遣石雄至潞州接收。同期另发五州给复和行军所经州县免秋税的诏书。对军将、地方土团和州县户籍适用不同处置，可沿当年秋季文书核看。",
         "autumn ann", "guo_debate guo_execution relief_orders home_farm", [wu, guo, du, shi]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v290_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, persons) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=persons, events=[eid(key) for key in events.split()], sources=evidence(keys)))
    extend(article, "sources", [ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (wu, du, "领财计的宰相", "用杜悰入相并领财计的皇帝", "杜悰亦在昭义战后朝廷议事。", "ann du spring autumn"),
    (wu, zhong, "奉诏核减官额的吏部郎中", "命吏部核减官额的皇帝", "裁官数在本纪、编年和列传中有异。", "zhong ann spring"),
    (wu, yuan, "从成德出军并接收邢州的节度使", "命王元逵参与昭义战事的皇帝", "战后另有加官。", "yuan ann autumn"),
    (wu, xuan, "从翰林入相的崔铉", "下诏用崔铉的皇帝", "首次入相的月次有异文。", "xuan spring ann ministers"),
    (wu, guo, "昭义报降后被下诏处置的将领", "裁定接收潞州后追究郭谊的皇帝", "朝议中另有可赦说法。", "autumn ann"),
    (wu, mu, "在其朝为黄州刺史、致书论昭义", "杜牧论昭义、作贺启时在位的皇帝", "杜牧的贺启保存在《杜樊川集》。", "dumu spring congratulations"),
    (zhen, guo, "曾支持其掌镇，后来参与杀刘稹的军将", "曾经受其推举，后来遇害的昭义留后", "杀刘稹后，郭谊经由王宰报降。", "liu ann autumn"),
    (he, yuan, "另一路受降的成德节度帅", "接收洺、磁归降的魏博节度帅", "所受三州归降一度合报。", "yuan he autumn"),
    (du, mu, "从弟，也曾致书谈昭义", "从兄，领淮南后进京入相", "杜佑家族传分写二人。", "du dumu"),
]
period = "会昌三至四年"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append(
        {"from": a, "to": b, "role": role, "inverse": inverse, "period": period, "note": note,
         "sources": evidence(keys)}
    )
ctx = tables["reignContexts"][wu]
extend(ctx, "people", [du, zhong, yuan, xuan, guo, mu])
extend(ctx, "sources", evidence("ann spring autumn ministers"))

for key, objects, keys in [
    ("v289_taiyuan_pay", [taiyuan], "spring ann"),
    ("v289_zhen_claim", [surrender], "autumn"),
    ("v289_lihui_depart", [three], "yuan autumn"),
    ("v289_villages_burn", [relief], "autumn"),
    ("v289_official_cost", [finance], "zhong spring ann"),
    ("v289_lu_recruit", [relief], "autumn ann"),
    ("v285_chengde_grant", [three], "yuan"),
    ("v285_chengde", [three], "yuan"),
    ("v43t_huichang_buddhism", [temples], "diary ann"),
    ("v289_en_report", [temples], "diary"),
]:
    old = tables["events"][key]
    extend(old, "objects", objects)
    extend(old, "sources", evidence(keys))

overview = tables["events"]["v43t_zhaoyi"]
overview.update(body="843年刘从谏死，侄刘稹暂领昭义并请授节，武宗未准。次年邢、洺、磁三州相继向成德、魏博归降，郭谊等杀刘稹，石雄奉命入潞州。",
                impact="战后唐廷令昭义五州给复一年，军行所过州县免当年秋税，并遣土团归农。郭谊处刑、卢钧到任和泽州改隶河阳亦各有记录。")
extend(overview, "people", [yuan, guo, lujun])
overview["peopleRoles"].update({yuan: "从成德受邢州归降", guo: "杀刘稹报降，后来被处死", lujun: "战后到镇接任昭义"})
extend(overview, "objects", [three, surrender, relief])
extend(overview, "sources", evidence("ann spring autumn"))

data["version"] = 264
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
