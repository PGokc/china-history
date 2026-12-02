#!/usr/bin/env python3
"""Connect mid-Tianbao appointments, households, court cases and frontier campaigns."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (218, 219)


def index(key, field="id"):
    return {row[field]: row for row in data[key]}


def unique(values):
    return list(dict.fromkeys(values))


records = {key: index(key) for key in ("sources", "people", "events", "objects")}
records["articles"] = index("articles", "person")


def put(table, identifier, **fields):
    if identifier not in records[table]:
        records[table][identifier] = {"person" if table == "articles" else "id": identifier}
        data[table].append(records[table][identifier])
    records[table][identifier].update(fields)


refs = dict(t215="v244_t215", xuan="v43t_jts9", linfu="v243_linfu", wei="v244_wei",
            wang="v244_wang", t213="v241_t213", su="v43t_jts10",
            nanzhao="v244_nanzhao", an="v43t_jts200a", uyghur="v226_uyghur",
            consort="v243_consort")
for key, title, url, note in [
    ("gao", "《旧唐书》卷一百〇四·高仙芝传", "https://zh.wikisource.org/wiki/舊唐書/卷104",
     "载高仙芝的安西履历、小勃律出兵与其后的任职。"),
    ("yang", "《旧唐书》卷一百〇五·杨慎矜、王鉷传", "https://zh.wikisource.org/wiki/舊唐書/卷105",
     "可查太府出纳、户口色役、铸钱差遣与案件。"),
    ("huaqing", "陕西省地方志｜《陕西省志·建设志》华清宫",
     "https://dfz.shaanxi.gov.cn/zslm/fzzlk/xbsxsz/szdylpdf/201404/P020240923623109161543.pdf#page=114",
     "记华清宫建设沿革、汤池遗址发现和出土建筑构件。"),
    ("dunhuang", "厦门大学民间历史文献研究中心｜刘永华《唐中后期敦煌的家庭变迁和社邑》",
     "https://crlhd.xmu.edu.cn/info/1037/4763.htm", "利用龙勒乡都乡里籍考察敦煌家庭结构。"),
    ("format", "中国社会科学院｜黄正建《从古文书学视角看经济文书研究》",
     "https://www.cass.cn/xueshuchengguo/wenzhexuebulishixuebu/201703/t20170306_3440896.shtml",
     "举天宝六载龙勒乡都乡里籍为例说明户籍的书写格式。"),
]:
    refs[key] = f"v245_{key}"
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


xuan, su, mao, consort = "t_xuanzong", "t_suzong", "t_li_mao", "t_yang_guifei"
linfu, wei, wang, an = "t_lilinfu", "t_weijian", "t_wangzhongsi", "t_anlushan"
gao, huang, yang = "t_gaoxianzhi", "t_huangfuweiming", "t_yangshenjing"
palace, registry = "v245_obj_huaqing", "v245_obj_longle"

for pid, name, call, summary, note, keys in [
    (gao, "高仙芝", "从安西军中升任四镇节度使",
     "早年在安西从军，夫蒙灵察荐用。747年率军攻连云堡和小勃律，奏捷的程序引发与上司的争执。",
     "小勃律之役与后来怛罗斯之战相隔四年。", "gao t215"),
    (huang, "皇甫惟明", "曾使吐蕃，后领河西、陇右军务",
     "730年从忠王属官奉使吐蕃，后来任陇右节度使，天宝五载兼河西。因与韦坚交往受审、被贬，次年在贬所被赐死。",
     "军职、使节与储位案件在不同年份。", "t213 t215 wei"),
    (yang, "杨慎矜", "从太府出纳进入御史台",
     "曾核看诸州交纳的布帛，办理出纳与铸钱。参与审韦坚案，后因受告发被审并赐死。",
     "慎矜读 shèn jīn。与曾任右相的杨国忠为不同人物。", "yang t215"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="开元后期至天宝中期", temple="", reign="", sources=evidence(keys))

rows = [
 ("hongji",743,"天宝二年四月","军事","皇甫惟明自西平出兵，攻破洪济城",
  "陇右节度使皇甫惟明由西平出兵。《资治通鉴》记唐军进至洪济城并攻下该城。",
  "这次在陇右领兵与开元十八年作为使者赴吐蕃相隔十余年，承办的职事也不同。", {xuan:"在位时陇右出兵",huang:"由西平出兵"}, "t215", []),
 ("fanyang",744,"天宝三载三月","军事","安禄山兼领范阳、平卢",
  "玄宗以平卢节度使安禄山兼领范阳。原范阳节度使裴宽转任户部尚书。",
  "742年安禄山始领平卢，此次才兼范阳。后来兼河东属于另一道任命。", {xuan:"任命节度使",an:"兼领范阳"}, "t215 an", []),
 ("pirates",744,"天宝三载二月至四月","军事","台州、明州遭海上劫掠，裴敦复出兵",
  "吴令光等从海上抄掠台、明两州，玄宗命河南尹裴敦复率兵应对。四月史书记其被擒。",
  "编年史将袭扰与平定分月记载。事件涉及沿海居民和海路，现有简记不足以重建完整的海上经营网络。", {xuan:"命裴敦复出兵"}, "t215", []),
 ("uyghur",744,"天宝三载秋","政治","骨力裴罗建立回纥汗权，唐册怀仁可汗",
  "拔悉密攻杀乌苏米施后，回纥、葛逻禄又与拔悉密交战。回纥首领骨力裴罗自立可汗，唐廷给予怀仁可汗之号。",
  "各部联盟和斗争是草原汗权易手的一部分，唐廷册命是其对外交涉中的一道手续。", {xuan:"册骨力裴罗为怀仁可汗",wang:"奉命应对突厥内部变动"}, "t215 uyghur", []),
 ("cast",744,"天宝三载九月","经济","杨慎矜领诸道铸钱使",
  "杨慎矜此前经手太府出纳，本年再任御史中丞，并领诸道铸钱使。",
  "监察官与铸钱使可由同一人兼任。这条任命可以确认主管差遣，不能据此估算每道铸钱数。", {xuan:"任铸钱使",yang:"领铸钱差遣"}, "t215 yang", []),
 ("ding",744,"天宝三载十二月","社会","唐廷改户籍年龄分段，二十三成丁",
  "朝廷规定十八岁为中、二十三岁成丁。中与丁是登记所用年龄分类，关系到官府怎样统计人户和安排赋役。",
  "年龄分类与每户实际承担数量之间还有课免等规则。可与天宝年间敦煌籍帐对照。", {xuan:"在位时调整年龄分类"}, "t215 format", [registry]),
 ("baimei",745,"天宝四载正月","军事","回纥击败白眉可汗，后突厥政权告终",
  "怀仁可汗一方击败并杀白眉可汗。史书又记毗伽可敦率部众归唐。",
  "744年的回纥建号与745年的后突厥余部失败各有记载。各支部众并未因此消失。", {xuan:"在位时接纳部分归降部众"}, "t215 uyghur", []),
 ("marriage",745,"天宝四载三月","政治","唐廷封静乐、宜芳公主，分别许婚契丹与奚首领",
  "唐廷以独孤氏为静乐公主，嫁契丹李怀节；以杨氏为宜芳公主，嫁奚首领李延宠。",
  "两位女性获封后分别出嫁。两项婚姻涉及不同政治群体，不能归成一桩婚事。", {xuan:"册封并安排婚聘"}, "t215", []),
 ("yang_consort",745,"天宝四载七月至八月","政治","寿王另册韦妃，杨太真受册为贵妃",
  "七月唐廷册韦昭训女为寿王妃；八月册杨太真为贵妃。编年史在此前的叙述中已记杨氏原为寿王妃，后来以太真为号。",
  "分开记道号、寿王再婚与册贵妃。册命纪年能核对，宫闱对话和动机应按史籍来源阅读。", {xuan:"下册命",mao:"另册韦氏为妃",consort:"由杨太真册为贵妃"}, "t215 consort", []),
 ("tax",745,"天宝四载冬","经济","戍卒死亡未除籍，王鉷按原籍追租庸",
  "王鉷领户口色役差遣。编年史记，一些戍卒死后未申报除籍，征收时便把簿上有人、实地无人当作逃避课役，按籍追租庸。",
  "这段记载把役期和应征户联系起来。名籍缺漏可能使家属承受额外征收，个别年数不能当作统一规则。", {xuan:"在位时王鉷领户口色役"}, "t215 yang", []),
 ("arrest",746,"天宝五载正月","政治","韦坚与皇甫惟明受审后外贬",
  "韦坚与皇甫惟明在景龙观相见，杨慎矜等查问。李林甫指二人欲奉太子，玄宗下制另以干进、离间等责之，分别外贬。",
  "当时的谋立说是指控，诏令所列责任各有措辞。会面、审讯、外贬和次年追命分别有记载。", {xuan:"下制外贬",wei:"由漕运大臣转为被审者",huang:"由边镇被贬播川",yang:"参与查问",linfu:"指二人欲奉太子"}, "t215 wei linfu", []),
 ("four",746,"天宝五载春","军事","王忠嗣领河西、陇右，兼知朔方、河东",
  "在皇甫惟明外贬后，王忠嗣受命掌河西与陇右，兼知朔方、河东事务。编年史又记他建议从原领诸镇调马充实新任地。",
  "四镇同时由一人受命有明确时段，次年王忠嗣请辞部分兼衔。调马与任命是两类军政事务。", {xuan:"授任边镇",wang:"兼掌四镇"}, "t215 wang", []),
 ("cabinet",746,"天宝五载四月","政治","李适之罢政事，陈希烈入相",
  "韦坚等受贬后，左相李适之请去政务，改任太子少保。陈希烈随后以门下侍郎同平章事，李林甫继续任右相。",
  "宰辅任免和案件有关联，但请去政务、后续外贬以及身亡均有不同日期。", {xuan:"调整宰辅",linfu:"继续任右相"}, "t215 linfu", []),
 ("divorce",746,"天宝五载七月","政治","韦氏诸兄申诉，太子请与韦妃离婚",
  "韦兰、韦芝为韦坚申诉并牵及太子。太子李亨上表请与韦妃离婚，玄宗再贬韦坚，波及多名亲属和官员。",
  "帝位继承、太子家门与相关官员的处分应分别看。史书没有记李亨因此被废。", {xuan:"再处分韦坚等",su:"请与韦妃离婚",wei:"再受贬谪"}, "t215 wei su", []),
 ("du",746,"天宝五载十二月","政治","杜有邻、柳勣案牵及太子良娣",
  "柳勣告杜有邻牵连东宫。李林甫令吉温等审问，杜有邻、柳勣等被处死。太子也将杜良娣出为庶人。",
  "尽管同样涉及东宫家属，这次的告发者、被审者和时间都与韦坚案不同。", {xuan:"在位期间案件办结",su:"出杜良娣",linfu:"令吉温等审问"}, "t215 linfu", []),
 ("sentences",747,"天宝六载正月","政治","朝廷遣御史赴贬所追命韦坚等",
  "开年李林甫奏遣御史前往贬所，给皇甫惟明、韦坚兄弟等赐死。编年史还记宜春太守李适之闻讯后自尽。",
  "《通鉴》把遣御史追命系在天宝六载开年。《旧唐书》将相关追杀接在五载政事下，具体执行日不宜强定。", {xuan:"在位时御史赴贬所",linfu:"奏遣御史",wei:"在贬谪后遭追命",huang:"在贬谪后遭追命"}, "t215 wei", []),
 ("boatmen",747,"天宝六载起","社会","追查韦坚旧案，船夫与运粮经手人员受牵连",
  "李林甫仍遣人沿河和江淮州县追查韦坚旧事。编年史记运输经手者、船夫被拘禁，追索欠负又延及邻里。",
  "漕运先前为京师供粮；案后同一网络也成为追查范围。史载波及人群，缺少可用来核算总人数的名册。", {xuan:"在位期间追查旧案",linfu:"继续派人查办",wei:"旧职涉及沿河漕运"}, "t215 wei", []),
 ("reduction",747,"天宝六载正月","经济","南郊礼后下诏免本载田租",
  "玄宗合祭天地于南郊后颁赦，《资治通鉴》同条记免百姓本载田租。",
  "田租免除有年度限定。租、庸、调和地方可能追征的旧欠不宜合成同一项。", {xuan:"下诏免本载田租"}, "t215", []),
 ("longle",747,"天宝六载","社会","敦煌龙勒乡都乡里籍留下家庭记录",
  "天宝六载敦煌郡敦煌县龙勒乡都乡里籍列有各户登记，记同户亲属，也保留部分先前的迁转记录。",
  "籍帐有较完整的登记，可看到一户的成员组合与登记变化。仍应避免用存下的一里推算全国所有家庭。", {xuan:"在位时敦煌地方造籍"}, "dunhuang format", [registry]),
 ("xiaobolu",747,"天宝六载七月至九月","军事","高仙芝攻连云堡，继而取小勃律",
  "高仙芝奉命由安西出兵，数路会于连云堡。唐军经山地继续前进，控制小勃律国王与吐蕃公主，斫断吐蕃援路上的桥，随后回师。",
  "连云堡作战、进入小勃律、回程奏捷依次发生。史书记具体行程，个别地名的今地仍需专门考订。", {xuan:"命安西出兵",gao:"主持出兵与回师"}, "t215 gao", []),
 ("huaqing",747,"天宝六载十月","文化","骊山温泉宫改称华清宫",
  "玄宗到骊山温泉，改温泉宫为华清宫。今临潼所见汤池和砖瓦构件为唐代行宫遗存提供了实物线索。",
  "这年有改名记载。现存遗址、后代重修建筑和现代展陈各有年代，须对照考古材料分辨。", {xuan:"下令改名"}, "t215 huaqing", [palace]),
 ("shibao",747,"天宝六载冬","军事","董延光攻石堡未克，王忠嗣被召审",
  "王忠嗣认为强攻石堡城成本过大。玄宗命董延光攻城并令王忠嗣给兵，董延光未克而归，指责王忠嗣阻挠。",
  "军中争论涉及兵力、赏格和攻城成败。后续关于奉立太子的告发，属于另一类指控。", {xuan:"命助兵并召王忠嗣",wang:"反对强攻，奉命分兵"}, "t215 wang", []),
 ("wang_case",747,"天宝六载十一月","政治","王忠嗣案交三司，最终贬汉阳",
  "三司奉命审王忠嗣。玄宗不信他与太子在宫外合谋，仍责军务。哥舒翰在朝为之申说，王忠嗣由拟死改贬汉阳太守。",
  "应区别皇帝否定的东宫指控、司法机关拟罪和最终处分。河西、陇右随后分由他人接掌。", {xuan:"在位时裁定改贬",wang:"由拟死改贬汉阳",su:"被指控牵及，玄宗未采信"}, "t215 wang", []),
 ("yang_case",747,"天宝六载冬","政治","杨慎矜遭告发并被审，兄弟同受处分",
  "杨慎矜被指私藏谶书、意图恢复隋室。玄宗命刑部、大理等同审；编年史记审讯与取证争议，杨慎矜及其兄弟后来奉命自尽。",
  "出身隋室后裔与谋反指控是两件事。传世案件叙述可核处分和参与者，难以为告发内容提供独立证明。", {xuan:"下令合审",yang:"被告发并处分",linfu:"推动追查"}, "t215 yang", []),
]
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", f"v245_{key}", title=title, year=f"{date}（{year}）", sortYear=year, kind="历史事件",
        category=category, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        sources=evidence(keys), objects=objects)

put("objects", palace, title="唐华清宫汤池遗址", subtitle="骊山行宫内留下的唐代汤池",
    body="先看遗址再看宫名\n\n华清宫位于骊山一带。《资治通鉴》记玄宗时温泉宫于747年改名华清宫。地方志记1982年发现唐代汤池遗址。宫名的纪年和池体的考古记录分别有出处。\n\n汤池怎样利用地形\n\n汤池、水道和建筑构件是观察温泉如何进入行宫的材料。砖瓦还可帮助辨认周围的建筑活动。今天游客所见的游览空间也经历过后世整理，阅读遗址时可先分清位置与年代。\n\n从行宫看帝王出行\n\n本纪记玄宗多次到骊山。行宫同时需要供应、交通和官员往来。出土的汤池能说明行宫设施，史家所叙宫中私事仍须另查出处。",
    note="唐代遗址与后世建筑、现代展示应分别辨认。", people=[xuan,consort],
    sources=evidence("huaqing t215 xuan"), dynasties=["tang"], symbol="building.columns")
put("objects", registry, title="天宝六载敦煌龙勒乡都乡里籍", subtitle="从敦煌籍帐看一里的家庭与户籍格式",
    body="从郡县乡里读到一户\n\n这件敦煌籍帐的题名有郡、县、乡、里。读正文时，可以沿户主和同户亲属逐户辨认，研究者据此观察住在同一户的人是怎样组合的。\n\n记当下也保留旧信息\n\n刘永华举例指出，同一籍帐也可保存先前的家庭变动，如亡者、亲属关系、承接资格等痕迹。户籍属于行政抄录，用语需要对照同时期的书写格式。\n\n同西州籍对照\n\n西州南平乡籍由散存残纸缀合。龙勒乡籍的家户材料相对完整。两处地方文书都能补充分年奏报，各自保存的范围、格式、地名和年代不同。",
    note="据敦煌经济文书的书式研究与家庭史考释。", people=[],
    sources=evidence("dunhuang format"), dynasties=["tang"], symbol="doc.text")

chapters = {
    gao: [
        ("由普通军职进入安西军府", "高仙芝出身高丽家族，父亲曾在河西、安西等军中任职。《旧唐书》记高仙芝早年随父赴安西，后来得到夫蒙灵察荐用。史籍所列副都护、都知兵马使和四镇节度副使，是他受命出兵以前的任职线索。", "gao t215", "xiaobolu", [xuan]),
        ("小勃律为什么进入朝廷视野", "史书记吐蕃以公主嫁小勃律王，双方关系日趋紧密，唐朝认为由此影响周边朝贡道路。此前几次试图用兵没有取得预期结果，玄宗随后命高仙芝出征。这里应分开看当地王室的婚姻选择和唐朝官书记述出兵理由的方式。", "gao t215", "xiaobolu", [xuan]),
        ("从安西到连云堡", "编年史记部队自安西启程，历时百余日，分成三路在连云堡会合。李嗣业参与攻堡，边令诚随军。史籍保留了地点、日期与相对行程，若要找出各古地名今天的位置，还须对照地理研究。", "gao t215", "xiaobolu", []),
        ("过山岭和争夺援路", "攻下连云堡后，唐军沿险路继续前进。小勃律王及吐蕃公主起初躲避，后被唐军控制。史书记唐军毁一处联通吐蕃方向的桥，援兵到达时已无法通行。攻堡和阻断增援先后发生，参与者也并不全是同一批人。", "gao t215", "xiaobolu", []),
        ("谁可以向朝廷奏捷", "返程时高仙芝先遣人上报，夫蒙灵察不满他未先向自己报告。边令诚又向朝廷说明高仙芝的战功和处境。胜报如何上达与战场上的行动一样会影响升迁，这次争执留下了军府节帅、下属和随军使者三方面的职责线索。", "gao t215", "xiaobolu", [xuan]),
        ("从战事到新的官职", "《旧唐书》记高仙芝后来代夫蒙灵察领四镇，不同版本对获授的时点有需互校之处。小勃律之役的行军、回程奏捷和正式更换节帅应分开读。高仙芝后来又在怛罗斯等地用兵，不能沿用本次胜负概括他的全部安西履历。", "gao t215", "xiaobolu", []),
    ],
    huang: [
        ("从忠王友到奉使", "皇甫惟明早年任忠王友，属于亲王府属官。开元十八年，他进言说河西、陇右因连年用兵疲敝，建议派人赴吐蕃。玄宗命他与张元方同往，既与赞普相见，也探望金城公主。这一阶段他的职事主要是劝议与奉使。", "t213 t215", "@v242_envoy", [xuan,su]),
        ("出使与边境交涉的分工", "皇甫惟明回程时有吐蕃大臣随同入唐，双方恢复了使节往来。后续准赤岭互市、金城公主请立碑及李佺赴赤岭各有时间。奉使促成联络，不能据此说皇甫惟明主持了后来所有的贸易和议界安排。", "t213 t215", "@v242_envoy @v242_market @v242_boundary", ["t_jincheng_princess"]),
        ("从使节转为领兵的官员", "到了天宝初年，皇甫惟明任陇右节度使。《资治通鉴》记天宝元年奏破吐蕃军，次年自西平出兵攻破洪济城。前一年奏破大岭等军，次年改从西平出发，两次记录所指地点和时间各异。早年的通和建议与后来奉命守边、出兵处于不同朝局。", "t215", "hongji four", [xuan]),
        ("兼领河西后旋遭外贬", "天宝五载正月，玄宗命皇甫惟明以陇右节度使兼领河西。同月他在景龙观见韦坚，杨慎矜等参与审问。李林甫怀疑二人要共立太子。玄宗下诏责皇甫惟明离间君臣，贬为播川太守。兼镇与外贬同月发生，各自有独立任命。", "t215 wei linfu", "arrest", [wei,yang,linfu]),
        ("太子关系如何进入案件", "皇甫惟明原是忠王属官，韦坚又是太子韦妃的哥哥，两条关系在史家解释案件时经常相连。事发时李亨仍在储位，后来请与韦妃离婚；没有可核的独立证据把两人的一次会面和所称合谋直接等同。", "t215 wei su", "arrest divorce", [su,wei]),
        ("被贬以后另有追命", "《通鉴》在天宝六载正月记李林甫奏遣御史到贬所赐死皇甫惟明、韦坚兄弟等。传记与编年材料纪事有差别，宜分清最初被贬的诏书、后来遣使的时间，以及个人死亡日期的考证。东宫并未在这一案后更换太子。", "t215 wei su", "sentences", [linfu,wei]),
    ],
    yang: [
        ("在太府核看各州上缴财物", "杨慎矜任过汝阳令，后来接触太府出纳。《旧唐书》记有些州上缴的布帛受潮、破损或等级较低，杨慎矜令地方另征折估钱，再购买较轻便的货物。这项办法提高了财物可用性，也给州县带来了持续征调。", "yang", "@v244_shenjing", [xuan]),
        ("与兄弟各办出纳", "杨慎矜之父杨崇礼久任太府。父亲退职后，杨慎矜、杨慎余和杨慎名各有差遣，其中杨慎名曾管含嘉仓出纳。亲属履历相近，办事地点和账目却属于不同机构。看见同姓的人参与仓储，仍要核对谁在何处承担职务。", "yang", "@v242_warehouses @v244_shenjing", []),
        ("监察官兼有铸钱差遣", "杨慎矜曾推辞御史中丞职任，后来再任御史中丞，并兼领诸道铸钱使。监察与钱事属于不同职掌，却能随着差遣集中在一人。任命能说明朝廷让谁主管铸钱，单靠这一条记录无法推出铜料来源和各地铸成的钱数。", "yang t215", "@v244_shenjing cast", [xuan]),
        ("从经办财政到参与查案", "韦坚与皇甫惟明在景龙观会面，杨慎矜受命关注两人往来，后与御史及京兆法曹参与审问。《通鉴》分别记他们被指结谋、玄宗下诏贬官以及后来追命。杨慎矜的查问差遣应和他日常经手的出纳分开看。", "yang t215 wei", "arrest sentences", [wei,huang,linfu]),
        ("谶书说如何进入案卷", "747年杨慎矜被告发私藏谶书，告发者借其祖先为隋皇室一支，声称他图谋恢复旧统。玄宗命多机关共同审讯。传世史籍记有对证词和取证经过的争执，家世能够核对，谋反说需要另外的证据。", "yang t215", "yang_case", [xuan,linfu]),
        ("被审者与审案者都在变动", "参与韦坚案后不到两年，杨慎矜自己也被查问并受处分，其兄弟亦被牵连。在这一系列案件中，官员任职、共同审讯的机关和家属处分都有明确的线索。史家也记录官场恩怨；它可以帮助理解谁提出告发，仍不能代替案件本身的证据。", "yang t215", "arrest yang_case", [wei,linfu]),
    ],
    xuan: [
        ("户籍上的年龄与追征", "744年朝廷更定户籍的年龄分类，次年又有王鉷按未除的戍卒籍追租庸的记载。敦煌龙勒乡都乡里簿籍保存了一些家户成员和先前变动。年龄条款、地方实录和怎样征收是三类材料。", "t215 format dunhuang", "ding tax longle", [yang]),
        ("天宝中期数次牵及东宫的案件", "韦坚和皇甫惟明先被审、外贬，次年再遭追命。杜有邻案另牵连太子良娣，王忠嗣也曾被告欲奉太子，玄宗不信其说。应把不同案由、日期和处分列在一起比较，指控须按当时的说法来读。", "t215 wei su", "arrest divorce du sentences wang_case", [huang,wei,su,wang]),
    ],
    wei: [
        ("从漕运任事到贬所追命", "746年，韦坚被指与皇甫惟明欲奉太子，先外贬，随后受更重处分。次年《通鉴》记遣御史赴贬所赐死。船夫和漕粮经手者日后又卷入追查，说明官员失势可以牵及此前的运输网络。", "t215 wei", "arrest divorce sentences boatmen", [huang,su,linfu]),
    ],
    su: [
        ("太子家属先后受到处分", "天宝五载韦妃兄长韦坚被审，李亨上表请离婚。年末杜有邻案又牵及杜良娣，太子将她出为庶人。两案的告发者、审讯对象和处置不同。李亨继续任太子。", "t215 su wei", "arrest divorce du", [wei,huang]),
    ],
    wang: [
        ("兼四镇之后因石堡之议受审", "746年王忠嗣领河西、陇右，兼知朔方、河东。翌年董延光攻石堡未克，指他阻挠；又有奉太子之说。玄宗不信他同太子合谋，仍令三司审军务。哥舒翰申说后，王忠嗣被贬汉阳。", "t215 wang", "four shibao wang_case", [xuan,su]),
    ],
    mao: [
        ("寿王妃名位在天宝四载的变动", "杨氏原为寿王妃，后取道号太真。天宝四载七月韦昭训女受册为寿王妃，八月杨太真另册为贵妃。编年史保留两道册命的先后。传记里围绕私生活的解释要同公开册命分别阅读。", "t215 consort", "yang_consort", [consort,xuan]),
    ],
    an: [
        ("从平卢到兼掌范阳", "安禄山已领平卢节度，744年玄宗再命他兼领范阳，前任范阳节度使裴宽调入户部。两镇兼衔与他后来领河东的任命仍有间隔。读到天宝后期的三镇时，可以顺着这几次诏命核查。", "t215 an", "@v244_pinglu fanyang", [xuan]),
    ],
}

for pid, parts in chapters.items():
    if pid not in records["articles"]:
        person = records["people"][pid]
        put("articles", pid, title=person["name"], dek=person["summary"], sections=[], sources=[])
    article = records["articles"][pid]
    article["sections"] = [row for row in article["sections"] if "_v245_" not in row["id"]]
    for number, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(
            id=f"{pid}_v245_{number}", title=title, text=body, kind="史实与解读",
            people=people, sources=evidence(keys), events=[
                link[1:] if link.startswith("@") else f"v245_{link}" for link in links.split()
            ],
        ))
    article["sources"] = unique(article["sources"] + [
        source for row in article["sections"] for source in row["sources"]
    ])
    person = records["people"][pid]
    person["sources"] = unique(person["sources"] + article["sources"])


relations = [
    (xuan, gao, "奉命由安西出兵的将领", "任其为行营节度使的皇帝",
     "天宝六载高仙芝率军向小勃律出兵。", "gao t215"),
    (xuan, huang, "先出使吐蕃、后领河西陇右的将领", "派遣其出使及任边职的皇帝",
     "开元十八年出使，天宝五载兼河西后遭贬。", "t213 t215"),
    (xuan, yang, "兼领太府出纳与诸道铸钱的官员", "任其领铸钱差遣的皇帝",
     "天宝三载领诸道铸钱使。", "yang t215"),
]
period = "开元后期至天宝中期"
pairs = {(origin, target) for origin, target, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
for origin, target, role, inverse, note, keys in relations:
    data["associations"].append({"from": origin, "to": target, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})
context = index("reignContexts", "person")[xuan]
context["people"] = unique(context["people"] + [gao, huang, yang])
context["events"] = unique(context["events"] + [f"v245_{row[0]}" for row in rows])
context["sources"] = unique(context["sources"] + evidence("t215 yang gao huaqing format"))
previous = records["events"]["v242_envoy"]
previous["people"] = unique(previous["people"] + [huang])
previous["peopleRoles"][huang] = "奉命出使并与吐蕃使节同归"

profile = index("dynastyProfiles")["tang"]
for section_id, addition, keys in [
    ("tang-government", "天宝中期，家户登记、边镇征役和运粮都有具体经手者。敦煌龙勒乡籍保留了同户成员关系。韦坚案之后，追查延及漕运船工和沿途州县。可从地方簿籍和编年记载各自了解制度怎样落到人户。", "dunhuang format t215"),
    ("tang-world", "744年回纥建立汗权，唐廷册怀仁可汗，次年后突厥白眉可汗败亡。同一时期安西仍因小勃律与吐蕃交涉用兵。北方草原、西域与陇右各有参与者和地点，不能只从单一军镇概括。", "t215 uyghur gao"),
]:
    section = next(row for row in profile["sections"] if row["id"] == section_id)
    if addition not in section["text"]:
        section["text"] += "\n\n" + addition
    section["sources"] = unique(section["sources"] + evidence(keys))
    profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 219
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
