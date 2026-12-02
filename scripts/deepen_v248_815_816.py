#!/usr/bin/env python3
"""Trace the Huaixi war, court decisions, relief, and writing in Jiangzhou."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (247, 248)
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
    return key[1:] if key.startswith("@") else "v274_" + key

refs = dict(chron="v273_b", cai="v273_cai", wei="v273_wei")
for key, title, url, note in [
    ("wu", "《旧唐书》卷一百五十八·武元衡传", "https://zh.wikisource.org/zh-hans/舊唐書/卷158#武元衡",
     "记武元衡在西川、回朝、受委主持淮西事务及遇害经过。"),
    ("ln", "《旧唐书》卷一百六十一·李光进、李光颜与乌重胤", "https://zh.wikisource.org/zh-hans/舊唐書/卷161",
     "记李氏兄弟的官历、李光颜与乌重胤的淮西任事及所在军镇。"),
    ("ly", "《旧唐书》卷一百五十四·吕元膺传", "https://zh.wikisource.org/zh-hans/舊唐書/卷154#呂元膺",
     "可对照编年所载洛阳留守经历和李师道一案。"),
    ("bai", "《旧唐书》卷一百六十六·白居易传", "https://zh.wikisource.org/zh-hans/舊唐書/卷166#白居易",
     "记武元衡遇害后白居易上疏及外贬，保留当时官员的指摘。"),
    ("han", "韩愈《论淮西事宜状》", "https://zh.wikisource.org/wiki/論淮西事宜狀",
     "奏陈外道士卒供给、近边州县征役及处置邻镇等意见。"),
    ("plant", "柳宗元《种树郭橐驼传》", "https://zh.wikisource.org/wiki/種樹郭橐駝傳",
     "原文由种树者的技法写到繁密政令如何过度干预农户生活。"),
    ("liu", "《旧唐书》卷一百六十·刘禹锡、柳宗元传", "https://zh.wikisource.org/zh-hans/舊唐書/卷160",
     "记两人由贬所回京再出地方、任官和写作经历。"),
    ("pipa", "白居易《琵琶行》并序", "https://zh.wikisource.org/wiki/琵琶行",
     "序自记外贬及次年秋的写作缘起，正文有音乐描写与江上送别。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


xian, pei, bai, han, ji = "t_xianzong", "t_peidu", "t_baijuyi", "t_hanyu", "t_wuyuanji"
xing, wang, hong, jifu = "t_tianhongzheng", "t_wangchengzong", "t_hanhong", "t_lijifu"
wu, guang, zhong, yuan = "t_wuyuanheng", "t_liguangyan", "t_wuchongyin", "t_lvyuanying"
liu, yuxi = "t_liuzongyuan", "t_liuyuxi"
grain, geography, weibo = "v267_obj_frontier_grain", "v273_obj_geography", "v273_obj_wei_arrangement"
storage, petition, pipa, inquest = (eid("obj_" + key) for key in ("heyin", "petition", "pipa", "inquest"))
preceding = "v273_heyang_moves"
plant = eid("obj_plant")

profiles = [
    (wu, "武元衡", "从西川节帅回朝，受宪宗委托主持淮西事务",
     "元和初入相，继任西川节度使，813年回朝再入相。李吉甫去世后主持淮西军政，815年六月赴朝途中遇害。",
     "遇害后的京城初审与洛阳所得线索应分阶段阅读。", "wu chron",
     "武元衡从西川理政到长安遇害"),
    (guang, "李光颜", "由河东军成长，在淮西多次与乌重胤协同",
     "家族原姓阿跌，早年随河东军任职，814年调陈州。淮西战事中数次上报战果，也在不同月份于时曲作战。",
     "李光进是其兄，两人官历不同。", "ln chron",
     "李光颜在淮西的战绩、供给与军中关系"),
    (zhong, "乌重胤", "从昭义军将到河阳节帅，任上移治汝州",
     "曾任昭义军将，卢从史被拘后领河阳。814年治所移汝州，次年参与淮西进讨，与李光颜多次共同奏报。",
     "乌为姓，胤读 yìn。列传同时记他后来在横海的任事。", "ln chron",
     "乌重胤怎样从河阳防守进入淮西战局"),
    (yuan, "吕元膺", "任东都留守时查获洛阳变乱线索",
     "曾任御史中丞、鄂岳观察使。815年在洛阳，受告后赶调守军处置留后院事件。此后审讯所得把线索指向李师道。",
     "东都即洛阳。此案的线索与长安早先拘审成德军卒的经过应分别查对。", "chron ly",
     "吕元膺守洛阳，怎样查到长安相案的另一条线索"),
]
for pid, name, call, summary, note, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="唐宪宗元和年间", temple="", reign="", sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=[])

topics = [
    (storage, "河阴转运院与江淮粮运", "江淮赋物为什么要在一处转运院停留", [xian, ji],
     "河阴院存什么\n\n《资治通鉴》记元和十年河阴转运院积存江淮租赋。朝廷收来的粮食、钱帛要过数段水陆道路，有些在站点储放后再发。河阴的库存关系继续转运、收存和调拨，可与德宗朝三门粮运的记录比较。\n\n一次损失怎样影响远处\n\n815年河阴院遭袭，编年记有人员伤亡，钱帛与谷物被焚。地方纳税后，物资未必已经送到最终领用的官府或军队。运输途中出现损失，会增加其他站点的供应压力，也会影响朝廷如何看待战争成本。\n\n哪些数字能够核对\n\n史书记损失，未逐一提供院内实存和赔补的账簿。淮西围攻仍继续，部分官员因局势变化再次请罢兵。要了解朝廷有没有因为缺粮而停战，还要查其后各军供给和调任记录。",
     "据《资治通鉴》元和十年条。河阴的记事与同年长安、襄州等地各次火灾分读。", "chron"),
    (petition, "韩愈《论淮西事宜状》", "调远道兵与补给近境戍军，各有什么代价", [han, ji, xian],
     "士卒从各道来到行营\n\n韩愈写各道分别发少量士卒，路远、转输费用大，外来的部队又与本地地理、人事不熟。他还担心临时分给不同将领会让士卒失去熟悉的指挥关系。奏状把士卒能否得到粮食和集结以后如何编管放到一起考虑。\n\n州县也承担战事开支\n\n奏中写边地反复征役，农户乃至妇女因此不能安于耕织。若遇水旱，居民又更难承担调发。韩愈主张继续征讨，但他的论证保留了战争可能拖长、近边赋役日益加重的问题。\n\n奏议和随后政令怎样对照\n\n他倾向于由近境军队为主、朝廷出资助饷，并劝朝廷安定淄青、成德等的疑惧。随后朝廷也曾分山南东道、让一地专战一地筹饷，却又在816年出兵成德。查奏状要把作者的估计、实际采取的措施和后续战局分开。",
     "原文是韩愈给宪宗的奏状。有关人口、军费与各镇立场的段落属于当时陈策的语境。", "han chron"),
    (pipa, "白居易《琵琶行》并序", "从江州贬谪、渡口送别读到一首写音乐的长诗", [bai],
     "先读序里的两年\n\n序中说白居易在元和十年贬为江州司马，次年秋在湓浦口送客，听到舟中有人弹琵琶。前一年官职变化能从传记核对，送别、问曲和相谈的经过主要见于诗人所写的序与诗。\n\n船上人与长安的联系\n\n序写奏乐者曾在京城学艺，后随经商的丈夫迁转。诗中用习乐、宴席、茶商等线索，把长安、江州与水上行旅联系起来。诗人有自己的观察位置，演奏者的生活经过也由诗人转述。\n\n声音如何进入文字\n\n从紧密错落到短暂凝止，再转急促，长诗靠声音的密疏、强弱和比喻写出听曲过程。诗人把自己出京的遭遇同听来的生活经历并写。可先读原诗的音乐段，再返回看两人各自怎样到了江边。",
     "传本亦题《琵琶引》。人物相逢与身世细节按诗序记述，不当作可以逐项核验的地方档案。", "pipa bai"),
    (plant, "柳宗元《种树郭橐驼传》", "以一则种树故事读懂催耕、督织与民生",
     [liu], "种树者为什么少去动它\n\n主人公说栽植时要使树根舒展、土壤合宜。栽好以后不再反复摇动树干、扒开树皮检查。文章先用养树的具体举动，让读者看见过度照看怎样妨碍树木生长。\n\n由养树写到治民\n\n问话者转而问如何办地方政务。种树者说官府催耕、催收、督养蚕、催织布时往往派吏反复传唤，忙于应付的人连吃饭都不安稳。文章的讽谏来自一个矛盾：官吏想让农事做好，催得太紧却占用了农户干活的时间。\n\n人物与官历怎样分读\n\n《通鉴》在谈柳宗元出任柳州刺史时连载这篇作品。文中人物以作者安排的问答呈现，可以用来看柳宗元怎样论治民，具体事件和创作年月仍应另找证据。",
     "据柳宗元原文及《资治通鉴》元和十年条。该条录文不等同于创作年月。", "plant chron liu"),
    (inquest, "武元衡遇害案的长安初审与东都线索", "把第一次拘审和洛阳后来查得的供述分开读", [wu, pei, yuan, wang, xian],
     "长安最先知道什么\n\n815年武元衡遇害、裴度受伤。朝廷在京城搜捕。有人指成德军进奏院的张晏等涉案，遂拘审；张弘靖质疑供述，朝廷最终仍处决相关人员。这里有被告者的供词，也有同一时期的朝臣异议。\n\n洛阳的线索从哪里来\n\n后来洛阳留后院出现变乱。吕元膺所审人员的供述使案情另有线索。《资治通鉴》把李师道所派人员同前一案联系起来，记吕元膺密报。《旧唐书》把留后院变乱系在七月，《通鉴》编在八月条下。具体时距记载不同，此处采用秋季的范围。\n\n为什么仍要保留两个阶段\n\n史籍所记的供词和处置只能回答各机关当时知道什么、怎样行动。李师道当时仍领淄青，朝廷另在对付淮西和成德，未立即就其案展开全面追究。初审的判决、后来发现的线索及对各镇的军事决定须分别理解。",
     "据《资治通鉴》元和十年六月及其后东都纪事，对照武元衡、吕元膺本传。", "chron wu ly"),
]
for oid, title, subtitle, people, body, note, keys in topics:
    put("objects", oid, title=title, subtitle=subtitle, symbol="doc.text", image=None, people=people,
        dynasties=["tang"], body=body, note=note, sources=evidence(keys))


def event(key, year, when, category, title, body, impact, roles, keys="chron", objects=()):
    count = {815: "十", 816: "十一"}[year]
    civil = f"{year}—{year + 1}" if when == "十二月" else str(year)
    put("events", eid(key), year=f"元和{count}年{when}（{civil}）", sortYear=year,
        kind="历史事件", category=category, title=title, body=body, impact=impact,
        people=list(roles), peopleRoles=roles, sources=evidence(keys), objects=list(objects))
    extend(tables["reignContexts"][xian], "events", [eid(key)])


event("hanhong", 815, "正月", "政治", "朝廷加韩弘司徒，倚宣武牵制淮西",
      "韩弘久镇宣武，先因王锷加衔而对班位有意见。宪宗加韩弘守司徒，此时正需要宣武在淮西邻境的力量。",
      "这道加官先解决朝堂上的班序和将领待遇。秋天命韩弘都统，是后来另一次任命。",
      {xian:"加韩弘守司徒", hong:"获司徒名位", wu:"收到韩弘来书"})
event("liu_prefecture", 815, "三月", "政治", "柳宗元出任柳州刺史，刘禹锡先授播州又改连州",
      "柳宗元、刘禹锡在贬所约十年后奉召还京，继而再出为刺史。刘禹锡起初被命去播州。柳宗元忧其母年高愿请换任，裴度亦以其母老进言，朝廷改命刘禹锡赴连州。",
      "先授播州，后来改连州。柳宗元赴柳州任刺史，而805年他所任是永州司马。",
      {xian:"改命刘禹锡任连州", liu:"任柳州刺史并愿请换任", yuxi:"由播州改授连州", pei:"以刘母年高进谏", wu:"参与对相关任用的朝议"}, "chron liu", [plant])
event("weibo_aid", 815, "春", "军事", "田弘正派田布领兵支援淮西行营",
      "魏博节度使田弘正派儿子田布率魏博军，加入严绶所督的淮西行营。",
      "812年田兴请从朝廷任官，数年后魏博又发军赴淮西。可从地方归附接着读其军镇如何奉调。",
      {xian:"在位时魏博出兵", xing:"遣田布助严绶", ji:"朝廷所讨的淮西主帅"}, "chron wei", [weibo])
event("nandung", 815, "春", "军事", "李光颜先后上报临颍、南顿交战结果",
      "李光颜领忠武军参与征淮西，春间先后奏称在临颍、南顿取胜。两处先后各有战报。",
      "陈州一侧的军务可沿实际战报读，同时需留意后来军中有虚夸胜绩的情况。",
      {xian:"在位时接到战报", guang:"领军并上报结果", ji:"所领淮西军交战"}, "chron ln")
event("heyin", 815, "春", "经济", "河阴转运院遇袭，江淮赋物遭焚",
      "河阴院暂存江淮地区送来的钱帛和谷物。编年记院内遭袭，有人伤亡，所存物资受到重大损失。",
      "转运院同时是中转仓储和过往水陆交通的节点。事件以后有官员请罢兵，宪宗未准。",
      {xian:"获报后未许罢兵", ji:"其镇受围时外地转运院遭袭"}, "chron", [storage, grain])
event("pei_inspects", 815, "五月", "政治", "裴度赴行营宣慰，返朝报告淮西形势",
      "讨淮西诸军进展有限。宪宗遣裴度到行营慰问并察形势。他回朝认为可以继续推进，又特别举出李光颜。",
      "裴度当时奉诏查访军情，其后才在相位处理征讨。前线判断与授官可按时间分开。",
      {xian:"命裴度赴行营", pei:"返朝报告及举荐", guang:"受裴度举荐"}, "chron ln", [petition])
event("campaign_petition", 815, "春夏间", "经济", "韩愈论淮西行营供给与邻境征役",
      "韩愈上奏，认为多道零散发兵会推高运送与供养的成本，也写到战区附近的耕织家庭承担征役。他仍主张继续征讨。",
      "这是一篇主战奏议。它保留了官员对兵源、粮费和民力压力的估计。",
      {xian:"接收奏议", han:"上《论淮西事宜状》", ji:"其所领军镇为奏状所论"}, "han chron", [petition, storage])
event("shiqu_spring", 815, "五月", "军事", "李光颜奏报时曲获胜",
      "五月李光颜报在时曲击退淮西军。秋天他又在时曲作战，史书记结果相反。",
      "同一地名出现在不同月份的战报里，阅读时须对照时间。",
      {xian:"得时曲战报", guang:"上报五月胜绩", ji:"所领淮西军在时曲交锋"}, "chron ln")
event("wuyuanheng_death", 815, "六月", "政治", "武元衡赴朝途中遇害，裴度受伤",
      "武元衡在长安赴朝途中遇害，裴度同日遭袭受伤。唐廷加强宰相出入警卫，另命搜查嫌疑人员。",
      "京师初审指向成德军卒；洛阳后来得到涉及李师道的线索。吴元济的淮西问题也没有因遇袭停止。",
      {xian:"令加强宰相护卫", wu:"赴朝途中遇害", pei:"遇袭受伤"}, "chron wu ly", [inquest])
event("capital_search", 815, "六月", "社会", "长安大索，朝官出入另加警卫",
      "遇袭后京城增加护卫并下令搜捕。编年写当时坊门问验加严，官员在天未亮时不敢照常出门。",
      "朝廷处置改变了坊门出入和赴朝秩序。搜捕范围广，并不能据此推定已认准涉案者。",
      {xian:"在位时下诏加强搜捕", pei:"受伤后由卫兵看护住处", wu:"遇害引发搜捕"}, "chron wu", [inquest])
event("trial_first", 815, "六月", "政治", "朝廷拘审成德进奏院军卒，张弘靖疑其案",
      "长安先拘张晏等成德军卒。御史审得供词，张弘靖屡言可疑，朝廷最后仍处决相关人员。",
      "此条记初审的判断和结果。洛阳另获线索在后，可与本条对照。",
      {xian:"命拘审并下最终处置", wang:"军镇驻京人员受审", wu:"遭遇为此案调查对象"}, "chron wu ly", [inquest])
event("pei_chancellor", 815, "六月", "政治", "裴度伤后入相，朝廷继续讨淮西",
      "裴度伤后在家休养，随后获召任相。有人请求停用裴度，宪宗拒绝，仍委他议淮西。",
      "裴度以后请允许宰相在私第接见士人商议事务，获准。此时主要在朝中任事。",
      {xian:"任裴度为相", pei:"主张不中途罢兵", wu:"遇害后其政务由裴度等接续"}, "chron wu", [inquest, petition])
event("bai_exile", 815, "秋", "文化", "白居易因上疏等缘故出为江州司马",
      "武元衡遇害后，白居易先上书请追查。有人指他以非谏官身份越次上言，后来又有其他指摘。朝廷最终命白居易任江州司马。",
      "遇害月份，《通鉴》与武元衡本传记六月，白居易本传记七月。此条以秋记白居易的贬任，并区分上疏和随后指摘。",
      {xian:"在位时外调白居易", bai:"上疏后外贬江州", wu:"遇害引出白居易上疏"}, "bai chron pipa", [pipa, inquest])
event("luoyang_report", 815, "秋", "社会", "洛阳留后院案发，吕元膺召东都守军",
      "洛阳有隶于淄青军镇的留后院。吕元膺接到告发后召原在外驻守的部队应对，东都居民一度惊惧。",
      "军镇驻东都的机构和地方守军职责不同。留守处置以后，才经审讯接上长安案。",
      {xian:"在位时东都案发", yuan:"受告并召军应对"}, "ly chron", [inquest])
event("luoyang_inquiry", 815, "秋", "政治", "吕元膺从东都案查得李师道相关线索",
      "吕元膺在洛阳审问訾嘉珍、门察等人。《通鉴》记所得线索涉及李师道及武元衡遇害，吕随后密报朝廷。",
      "京城先前处置成德军卒，洛阳后来另有查得。唐廷当时未立即转而全面追究淄青。",
      {xian:"接到东都报告", yuan:"审讯后密报", wu:"案件出现后续线索", wang:"所领成德早期被疑"}, "chron ly wu", [inquest])
event("shiqu_autumn", 815, "秋", "军事", "李光颜再战时曲失利",
      "秋间李光颜同淮西军在时曲再战，编年记他战败。其后他仍与乌重胤等继续参战。",
      "这条战报与五月同地的取胜消息相对照。",
      {xian:"在位时收到战况", guang:"秋间于时曲失利", ji:"所领淮西军参战"}, "chron ln")
event("overall_command", 815, "九月", "政治", "朝廷任韩弘为淮西诸军都统",
      "严绶督军期间进展有限，唐廷改命宣武节度使韩弘为都统。各道军队仍由本部主将领兵。",
      "都统任命解决名义上的统辖安排。次年仍有诸军久无结果的奏报。",
      {xian:"下诏任都统", hong:"获淮西诸军都统任命", guang:"仍领本部作战"}, "chron ln", [petition])
event("xiangyang_division", 815, "十月", "经济", "朝廷分山南东道，唐随邓出兵，襄州诸州筹饷",
      "唐廷分山南东道为两节度。高霞寓领唐、随、邓，主要应对淮西；李逊领襄、复、郢、均、房，调五州之赋供饷。",
      "地近蔡州的官军和承担赋税供给的州县各有任务。下一年战败后，朝廷又调整两处任职。",
      {xian:"决定分置两节度", ji:"其所领淮西为邻境交战一方"}, "chron", [petition, geography])
event("xiaoyin", 815, "十一月", "军事", "李光颜、乌重胤在小殷水交战",
      "编年记李光颜、乌重胤协力在小殷水击退淮西军并取其城。",
      "田弘正领魏博助阵、乌重胤由汝州方向入战，反映各镇在同一行营体系中的不同角色。",
      {xian:"在位时得战报", guang:"与乌重胤同战", zhong:"与李光颜同战", ji:"所领军于当地交锋"}, "chron ln")
event("xiang_store", 815, "十一月", "经济", "襄州寺院军储被焚，京城另移积草防火",
      "编年记襄州佛寺内的军储遭焚。同月朝廷把长安城内积草移到四郊，以防火患。",
      "原文连记两件事，仓储地点与安排需要分别看待。当时军粮、草料关系各地供给。",
      {xian:"在位时襄州储粮毁损及京城移草"}, "chron", [storage, grain])
event("east_recruits", 815, "冬", "社会", "东都获准招募山居猎户参与守卫",
      "吕元膺请招募史书称为山棚的群体，以守东都宫城，唐廷许可。编年此前写部分山居者以狩猎为生，也有人参与协助追捕。",
      "山棚是史籍称呼。受招守卫只是当时一部分人的经历，不能据此概括所有山居居民。",
      {xian:"准东都当地招募", yuan:"奏请招募"}, "chron ly", [inquest])
event("two_fronts", 816, "正月", "政治", "唐廷削王承宗官爵，命六道讨成德",
      "朝廷在淮西仍用兵时，削王承宗官爵，命河东、幽州、义武、横海、魏博、昭义六道进讨成德。张弘靖、韦贯之此前后分别主张不要同时开战。",
      "一边是对淮西的攻防，一边是对成德的再征。反对者担心国力不能兼顾，也举德宗朝往事作对照。",
      {xian:"下诏六道进讨", wang:"被削官爵", xing:"所领魏博奉调"}, "chron wei", [petition])
event("lingyun_spring", 816, "四月", "军事", "李光颜、乌重胤奏报在陵云栅取胜",
      "编年载二将四月于陵云栅交战并报取胜。九月又记二将报攻取该栅。",
      "在某处取胜和掌握同一处营栅，是史书用语不同的两条记录。",
      {xian:"得前线奏报", guang:"同奏战果", zhong:"同奏战果", ji:"所领军在陵云一带交战"}, "chron ln")
event("tiecheng", 816, "六月", "军事", "高霞寓败于铁城，朝廷议更换将领",
      "高霞寓在铁城遭到严重失利。宰臣入见议论，宪宗坚持继续用兵，主张更换不胜任的将领，并补足兵食。",
      "《通鉴》批评当时战报有夸胜、隐败现象。铁城一败使朝廷不得不正面处理指挥与供给问题。",
      {xian:"拒绝因一败尽撤", pei:"支持继续讨淮西", ji:"其军与高霞寓交战"}, "chron", [petition])
event("yuanzi", 816, "七月", "政治", "高霞寓、李逊改任，袁滋镇唐州",
      "铁城战败之后高霞寓称李逊应援不至。朝廷调离两人，另以袁滋接手唐州一线，郑权领山南东道。",
      "前一年一方主战、一方管饷。此次同时调整，将战败责任与两部分怎样应接联系起来。",
      {xian:"任袁滋等接任", ji:"当时仍领淮西"}, "chron", [petition])
event("pipa", 816, "秋", "文化", "白居易在江州作《琵琶行》",
      "白居易《琵琶行》序自述，贬江州后次年秋在湓浦送客，夜闻舟中琵琶，随后作诗。",
      "贬谪和在江州任职有传记可核。相逢经过以及演奏者身世主要来自诗序和诗本身。",
      {xian:"在位时成篇", bai:"作诗并序"}, "pipa bai", [pipa])
event("rao_flood", 816, "九月", "社会", "饶州大水，数千户房舍和生计受到波及",
      "编年记饶州大水，写到漂失四千七百户。原条未列死伤或各县细目。",
      "灾情使用户这个统计单位，不能据此换算遇难人数。饶州与江州同在东南，事件和诗作可从地方生活分别阅读。",
      {xian:"在位时饶州有大水"})
event("lingyun_autumn", 816, "九月", "军事", "李光颜、乌重胤奏拔陵云栅",
      "两将上报攻取陵云栅，随后李光颜再报石、越二栅战果；寿州方面亦报出兵。",
      "四月已记在陵云附近取胜，九月才有明确的攻取记载。",
      {xian:"收到攻取军报", guang:"参与攻取并奏报", zhong:"参与攻取并奏报", ji:"所掌营栅为官军所取"}, "chron ln")
event("war_supplies", 816, "十一月", "经济", "朝廷派使宣慰行营，给金帛并增授武官",
      "宪宗因各军久未平定淮西，派使宣慰并留监军务，给金帛与可用于赏功的告身。对李光颜等先加官，又下切责诏。",
      "赏给和督责同时使用，史书所列参战总数也说明淮西牵动多个地区的供给。",
      {xian:"派使并给赏材", guang:"加官同时受诏责", ji:"为各军围攻一方"}, "chron ln", [petition, grain])
event("yiding", 816, "十二月", "社会", "义武败归后军中骚乱，陈楚到镇收拾",
      "浑镐在成德战场失利，退回定州。军中闻更换帅，有人抢掠浑镐及其家属的衣物。陈楚赴镇后制止骚乱，收还被抢衣物，护送浑镐还朝。",
      "成德另开战事，后果延至官军自己的驻地。军帅更替常同时影响家属和本地秩序。",
      {xian:"命陈楚接任义武", wang:"所领成德军与浑镐交战"}, "chron")

chapters = {
    wu: [
        ("元和初怎样参与朝议", "武元衡登进士第，先后任御史和宰相等职。元和二年与李吉甫同入相。浙西节帅李锜请朝又称病延迟，武元衡主张依已经下达的诏命召他。唐廷随后坚持召命，李锜起兵。这个经历说明节帅能否按约入朝，本身便是政令能否下达的一次检验。", "wu chron", "@v271_jifu_chancellor @v271_gao_leaves", [jifu, xian]),
        ("西川在战后更换了哪一类主帅", "高崇文平蜀后继续领西川，元和初移镇，朝廷选择有朝官经历的武元衡接任。他在西川约束开支并办理州县事务。史书称数年后公私渐有余裕，这是对其治绩的记述。西川接任处在从出兵平定到恢复治理的过程，后来他又从成都回朝辅政。", "wu chron", "@v271_gao_leaves @v271_jifu_chancellor", ["t_gaochongwen", xian, jifu]),
        ("回朝后为何主持淮西事务", "813年武元衡还朝入相。次年李吉甫去世，而淮西吴少阳死后的吊祭与接任已引发冲突，宪宗遂把相关事务交武元衡。王承宗遣人替吴元济请赦，武元衡斥退来使。史书并记成德与武元衡结怨，这一背景后来影响朝廷追查的方向。", "wu chron cai", "@v273_jifu_death @v273_cai_mourning_envoy hanhong", [jifu, wang, ji, xian]),
        ("遇害后长安的日常发生什么变化", "武元衡在赴朝过程中遇害，裴度同日受伤。消息传到朝堂后，朝廷开始加强护卫，京城搜捕也扩大。《通鉴》还写到平时早出赴朝的官员不敢在天未亮时出门。朝臣是否可以照常通行、坊门怎样检查，都是政务之外居民能感到的变化。", "wu chron", "wuyuanheng_death capital_search", [pei, xian]),
        ("第一次拘审为何始终值得追问", "最初朝廷从成德在长安的进奏院拘捕张晏等人。陈中师审得供词，张弘靖认为未必属实，朝廷仍然处决多人。史料保留意见分歧。若按前后叙事阅读，可以看到成德有交涉冲突、后来有供词和判决，却还需要处理东都查来的另一条线索。", "wu ly chron", "trial_first luoyang_inquiry", [wang, yuan, xian]),
        ("东都查得的线索怎样改变理解", "吕元膺查洛阳留后院事件，结果指向李师道所遣人员。据《通鉴》，朝廷收到密报时已另行应对王承宗，尚未就淄青案全面追究。追知武元衡遇害与何方有关、最初受审人员的命运和朝廷最终对各镇的处置，可以分别沿案情与外交来读。", "wu ly chron", "luoyang_inquiry pei_chancellor two_fronts", [yuan, pei, wang, xian]),
    ],
    guang: [
        ("从河东军到陈州", "李光颜与兄李光进出自阿跌氏。两人少年学骑射，李光颜由河东军将成长，先后随军参与多地战事。宪宗时历任代、洺等州刺史，后转陈州，在忠武军任职。兄长的赐姓及任职见于本传，阅读时要用各人名字核对所属军镇与年代。", "ln chron", "@v273_wuyang_dies nandung", [zhong, xian, ji]),
        ("同在时曲为何战报不同", "815年春，李光颜所部先从临颍和南顿报胜，五月又有时曲奏捷。秋天同一带再战失利。一处地名在数月内出现在两次军报中，反映围攻的进展有反复。史书后来批评军中夸大战果、遮掩败绩，具体规模与两方实损仍宜谨慎理解。", "chron ln", "nandung shiqu_spring shiqu_autumn", [ji, xian]),
        ("行营使者看重李光颜什么", "围攻进展有限，宪宗派裴度赴行营宣慰并察实际形势。裴度回奏时特别举李光颜，认为他能担负作战。五月战报与裴度的举荐相继见于编年。官员所奏判断有时促成任用，有时只是获得信任，还要看朝廷后来怎样落实分工。", "chron ln", "pei_inspects shiqu_spring", [pei, xian]),
        ("和乌重胤在同一片战区协同", "乌重胤从河阳向汝州调整驻地后，和李光颜所部在淮西外围多次并力。815年十一月史书将两人并列写于小殷水。次年陵云栅又有两次战报。同一处双方争夺，四月当时胜负和九月官军报占领，应当作为两条信息记录。", "chron ln", "xiaoyin lingyun_spring lingyun_autumn", [zhong, xian, ji]),
        ("都统和本部军将并存", "唐廷改以韩弘为都统后，李光颜仍领原有部队。编年保存韩弘赠礼而李光颜推还的故事，史家用它刻画军中关系。阅读这类记述，可与朝廷的都统任命、各部实际机动和朝廷给赏的诏令分开，看看什么属于组织安排，什么属于对将领举止的评价。", "chron ln", "overall_command xiaoyin war_supplies", [hong, zhong, xian]),
        ("为何加官时也收到责问", "两年用兵之间不断有人上报军功，但朝廷仍未得到最终结果。816年冬，朝廷派使去行营，携赏功用的告身和金帛，又给李光颜等加官并下诏责成。奖赏军人和督责诸将都出现在同一次调整中。李光颜有前线战绩，朝廷仍要求行营完成更大的任务。", "chron ln", "lingyun_autumn war_supplies", [xian, zhong, ji]),
    ],
    zhong: [
        ("从潞州军将走到河阳", "乌重胤早在潞州任牙将。朝廷讨成德时，出兵的昭义节帅卢从史又同王承宗私下往来。乌重胤参与朝廷一方拘卢的行动，此后获任河阳职。由此可见一场征讨还涉及官军内部的约束，地方军官接受中央命令有时会改变原来的军镇职序。", "chron ln", "@v272_lu_detained @v272_wang_restored", [wang, xian]),
        ("河阳治所为什么移到汝州", "魏博归朝以后，李吉甫认为不必照旧用重兵防备魏博。朝廷命乌重胤任汝州刺史，河阳、怀、汝的节度治所移汝州。汝州靠近东都和淮西方向，治所调整也改变他接下来面对的地域。河阳旧职责和淮西作战之间由一项实行政令连接。", "chron ln", "@v273_heyang_moves @v273_wei_registers", [jifu, xing, xian]),
        ("从驻地变动读到小殷水战报", "乌重胤受命移治以后，官军数路向淮西施压。史载他同李光颜在小殷水出战，又在次年同报陵云栅战果。两人来自不同军镇，能够合力办事，说明诏命安排之外还需各自所部在现场相互配合。各次战果见于奏报，须按时间和地点阅读。", "chron ln", "xiaoyin lingyun_spring", [guang, xian, ji]),
        ("陵云栅的战与取为何分两条", "816年四月，两人报在陵云栅获胜，九月又报攻取同一据点。其间其他道路还发生铁城失利、更换主官等事。若只把春季战报概括成全局胜利，便看不出要到秋天才有据点易手的记载，且不同路线的军情走势并不相同。", "chron ln", "lingyun_spring tiecheng lingyun_autumn", [guang, ji, xian]),
        ("军镇周边如何分担供给", "山南东道分置后，唐随邓由高霞寓任事，襄州等五州由李逊经办赋饷。乌重胤则在河阳、汝州一带奉诏。将各处职责标到地域上，有助于看出他只能控制一部分事务，继续作战还依赖朝廷和临近州县筹办运输、赏给和军粮。", "chron ln", "xiangyang_division xiaoyin yuanzi", [guang, ji, xian]),
        ("传记与军报能各回答哪些问题", "本传把乌重胤和李光颜互相照应视为军功，概括几年的任事。编年则把同一人的出战、相近月份的胜负及朝廷部署分别记录。若想认识他为何进入淮西，可先看河阳移治；若想查具体结果，则需按年份检查军报并留意战果可能夸报。", "chron ln", "@v273_heyang_moves lingyun_autumn war_supplies", [guang, jifu, xian]),
    ],
    yuan: [
        ("地方办案与朝中封驳", "吕元膺先后做过地方官和御史。任尚书左丞时，地方上报一名刺史有赃，朝廷准备直接贬官。他以欠缺复核为由封还诏书，请遣人按问。《旧唐书》借这件事说明他怎样看待报告、调查和处分的关系。洛阳的案子后来也经过了由告发到查问的不同步骤。", "ly chron", "luoyang_report luoyang_inquiry", [wu, xian]),
        ("为什么反对让吐突承璀总领军队", "此前讨成德时，吕元膺等认为吐突承璀统率各道，可能使诸将难以接受。宪宗改其使号，但承璀在实际行营仍掌军务。读这一段可以分别看官职称呼与指挥关系。多年后吕元膺在洛阳又须调动当地防务，两次处境均涉及由谁实际统领。", "ly chron", "@v272_battle_commands @v272_tutu_demoted luoyang_report", [wang, xian]),
        ("洛阳留后院和东都留守有何区别", "留后院是淄青军镇在东都的驻地，东都留守吕元膺负责守洛阳并调当地防御力量。815年案发前，有人赴留守官署告发，吕随即调回驻在伊阙一带的守军。看清两种机构及各自管的人，才能明白为何院内事件要由洛阳留守应对。", "ly chron", "luoyang_report luoyang_inquiry", [xian, wu]),
        ("山居者怎样进入洛阳的记载", "前期搜捕中，编年提到山居猎户有人带官军追查，后来吕元膺请求招募山棚守宫城，唐廷答应。山棚是文献里的称呼，不能推到所有居住在洛阳远郊的人群。个别人既可被地方官征募，也可能独立以打猎为生，史籍较少记他们平日的处境。", "ly chron", "luoyang_report east_recruits", [xian, wu]),
        ("怎样把东都口供接到长安旧案", "吕元膺审问东都涉案者，发现武元衡遇害另有线索，便密报朝廷。长安先前已审过成德人员，结论不能直接代替东都后来所得。对照两处的处置可以看清，第一次出现在朝中的是针对成德的怀疑，而东都调查将另一条线索指向淄青节帅李师道。", "ly chron wu", "trial_first luoyang_inquiry", [wu, xian, wang]),
        ("报上去之后为什么没有立刻追究", "吕元膺请求朝廷追究李师道。《通鉴》记朝廷认为事情严重，但正对付淮西和成德，未立即另起兵事。吕能从洛阳下手调查并奏闻，他所能处理的范围与长安能否同时应付数处不同。到816年朝廷又正式讨成德，可与吕元膺报告后的处置并读。", "ly chron", "luoyang_inquiry two_fronts", [xian, wang, ji]),
    ],
    liu: [
        ("从永州司马到柳州刺史", "柳宗元在永州任司马约十年，奉召回京后出任柳州刺史。刘禹锡初授播州刺史，他考虑刘母年高，想请以柳州换播州。裴度随后向宪宗进言，刘禹锡改赴连州。旧贬结束，并不意味着长期回到朝堂；司马与刺史的职责和所在的城市也各有不同。", "chron liu", "@v270_liu_second_exile liu_prefecture", [yuxi, pei, xian]),
    ],
    yuxi: [
        ("播州为何改为连州", "刘禹锡自朗州被召，先授播州刺史。柳宗元欲请换任，裴度也提到老人难随行与母子远别。朝廷改派刘禹锡去连州。前后有两个任命地，可分别检读；家属能否迁居也是官员迁转时会遇到的实际问题。", "chron liu", "@v270_liu_second_exile liu_prefecture", [liu, pei, xian]),
    ],
    bai: [
        ("从上疏请查到江州作诗", "武元衡遇害后，白居易率先上书请求追查。时人称他当时不居谏职而越次言事，还有其他弹议。外贬命令数有变化，最后为江州司马。次年他在《琵琶行》序里回顾这次迁谪，从江上送客写到听曲，把官职变化留下的心情转入诗文。", "pipa bai chron", "wuyuanheng_death bai_exile pipa", [wu, xian]),
    ],
    han: [
        ("奏议里的士卒、粮饷和耕织人家", "《论淮西事宜状》赞成继续征讨，韩愈也指出远道士卒分隶、行营运费和附近州县反复征役的问题。他把战争会不会拖长、哪一地供饷和军士能否维持正常供给看成相连的判断。后来山南东道分置两节度，可对照当时政令实际怎样分派责任。", "han chron", "campaign_petition xiangyang_division tiecheng", [xian, ji]),
    ],
    pei: [
        ("先奉诏察军，再于伤后入相", "裴度815年五月奉诏到淮西行营，回朝看好继续征讨，并举李光颜。六月他遇袭受伤，又在伤后出任宰相。宪宗继续委他参与淮西事务。两次任事的职分不同，此后铁城失利时他又在朝中支持继续用兵。", "chron ln wu", "pei_inspects wuyuanheng_death pei_chancellor tiecheng", [xian, wu, guang]),
    ],
    ji: [
        ("围攻展开后求援与相持", "吴元济遣人向成德和淄青求援，两镇有人替他请赦，唐廷没有答应。河阴案和宰相遇害扩大朝廷压力，淮西多路围攻仍继续。815年至816年各处奏报互有胜负，五月时曲和秋天时曲的记载尤其能说明地名相同而战果未必相同。", "cai chron", "heyin shiqu_spring shiqu_autumn tiecheng", [xian, wang, guang]),
    ],
    xian: [
        ("淮西未收，又命六道讨成德", "武元衡遇害后，宪宗仍令裴度参掌淮西事务。翌年削王承宗官爵，再命六道进讨成德，反对同时用兵的意见未获采用。铁城败报又逼朝廷决定是止战，还是补粮换将。把争议与调任并读，可以看到每次命令的代价和所听取的建议。", "chron han wu", "pei_chancellor two_fronts tiecheng yuanzi", [pei, wu, wang, han]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v274_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=evidence(keys)))
    extend(article, "sources", [source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid], "sources", article["sources"])

period = "元和十至十一年"
relations = [
    (xian, wu, "自西川召回、受委主持淮西事务的宰相", "任他领西川并召回中书的皇帝", "815年武元衡遇害。", "wu chron"),
    (xian, guang, "淮西行营所任用的忠武将帅", "遣裴度宣慰、听取战报的皇帝", "同一地名的战果须按月份分读。", "ln chron"),
    (xian, zhong, "移治汝州后奉命参与征淮西的节帅", "调整河阳治所、接收乌重胤军报的皇帝", "814年移治，其后与李光颜协同。", "ln chron"),
    (xian, yuan, "守洛阳并密报长安案线索的东都留守", "接收东都报告的皇帝", "东都线索与京城初审不同。", "ly chron"),
    (wu, pei, "同日于长安遇袭而存活的官员", "同日遇害的主持淮西事务者", "裴度受伤后起为宰相。", "wu chron"),
    (wu, bai, "遇害后率先上疏请查的官员", "其遇害引出白居易上疏的宰相", "白居易随后去江州任司马。", "bai chron pipa"),
    (guang, zhong, "并力交战的河阳节度使", "与他一同上报战果的忠武节帅", "小殷水与陵云栅均有并列记载。", "ln chron"),
    (pei, guang, "赴行营后举荐的淮西将领", "赴行营察军、还朝举荐他的官员", "815年裴度以宣慰身份出行。", "ln chron"),
    (yuan, wu, "洛阳调查中重新出现其案线索的宰相", "由洛阳查得案件后续线索的留守", "东都案发后密奏朝廷。", "ly wu chron"),
]
pairs = {(start, end) for start, end, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"], row["to"]) not in pairs or row["period"] != period]
for start, end, role, inverse, note, keys in relations:
    data["associations"].append({"from": start, "to": end, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

ctx = tables["reignContexts"][xian]
extend(ctx, "people", [row[0] for row in profiles])
extend(ctx, "sources", list(refs.values()))
for key, pid, role, keys in [
    ("v271_jifu_chancellor", wu, "与李吉甫同入宰相", "wu"),
    ("v271_gao_leaves", wu, "接高崇文领西川", "wu"),
    ("v272_lu_detained", zhong, "参与处置昭义主帅卢从史", "ln"),
    (preceding, zhong, "以汝州刺史兼河阳、怀、汝节度", "ln"),
    ("v272_battle_commands", yuan, "与朝臣议吐突承璀出任统将", "ly"),
]:
    linked = tables["events"][key]
    extend(linked, "people", [pid])
    linked["peopleRoles"][pid] = role
    extend(linked, "sources", evidence(keys))

data["version"] = 248
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
