#!/usr/bin/env python3
"""Connect late Tianbao frontier wars, government and provisioning evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (219, 220)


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


refs = dict(xuan="v43t_jts9", t215="v244_t215", an="v43t_jts200a", yang="v60_jts106",
            linfu="v243_linfu", gao="v245_gao", nanzhao="v244_nanzhao", archaeology="v244_archaeology",
            monk="v60_jianzhen_nmc", register="v244_register")
for key, title, url, note in [
    ("t216", "《资治通鉴》卷二百一十六", "https://zh.wikisource.org/wiki/資治通鑑/卷216",
     "记天宝七至十二载的政务、石堡城、南诏与怛罗斯。"),
    ("t217", "《资治通鉴》卷二百一十七", "https://zh.wikisource.org/wiki/資治通鑑/卷217",
     "可核天宝十三载南诏战事、关中水患和神策军设置。"),
    ("stele", "《南诏德化碑》传世释文", "https://zh.wikisource.org/zh-hans/南诏德化碑",
     "保留南诏一方对战争缘起、使节和换盟的表述。"),
    ("library", "云南省图书馆数字平台｜《南诏德化碑》", "https://ynscsp.cn/nd.jsp?id=3461",
     "载立碑于766年及今太和城遗址的位置。"),
    ("horse", "大阪大学学术库｜荒川正晴《随葬物别出土文书一览表》",
     "https://ir.library.osaka-u.ac.jp/repo/ouka/all/79123/arakawa_kaken12571029.pdf#page=61",
     "列阿斯塔那墓葬所出交河郡长行坊马料文书及各件编目。"),
    ("voyage", "中国航海博物馆｜主要航海人物与事件",
     "https://digital.shmmc.com.cn/frqs/780.jhtml", "介绍鉴真最后一次渡海的出航与抵日进程。"),
]:
    refs[key] = f"v246_{key}"
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


xuan, an, yang, linfu = "t_xuanzong", "t_anlushan", "t_yangguozhong", "t_lilinfu"
pi, ge, geshu, feng = "t_piluoge", "t_geluofeng", "t_geshuhan", "t_fengchangqing"
gao, wang, monk = "t_gaoxianzhi", "t_wangzhongsi", "t_jianzhen"
stele, horse = "v246_obj_dehua", "v246_obj_horse"
for pid, name, call, summary, note, parent, keys in [
    (ge, "阁罗凤", "继皮逻阁而立的南诏王",
     "748年继位。与唐地方官关系恶化后交战，继而与吐蕃结盟；766年立德化碑回述战争和外交经过。",
     "亦作阁逻凤。碑文保存南诏王廷的立场。", pi, "nanzhao stele library t216 t217"),
    (geshu, "哥舒翰", "攻取石堡城并先后领河西、陇右",
     "由王忠嗣幕下任事，后掌陇右。749年攻取石堡城，753年经营九曲并兼河西，安史乱起后又受命守潼关。",
     "石堡城是天宝前后多次争夺的城堡。", None, "gao t216 t217"),
    (feng, "封常清", "由安西幕府升任四镇节度使",
     "早年随高仙芝任事。752年底受命掌安西四镇，次年出兵大勃律，后又一度权领北庭与伊西。",
     "大勃律和高仙芝747年所攻小勃律应分别阅读。", None, "gao t216 t217"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="唐玄宗天宝年间", temple="", reign="", sources=evidence(keys))

data["familyLinks"] = [row for row in data["familyLinks"]
                       if (row["from"], row["to"], row["kind"]) != (ge, pi, "father")]
data["familyLinks"].append({"from": ge, "to": pi, "kind": "father",
                            "note": "皮逻阁卒后其子阁罗凤袭位。", "sources": evidence("nanzhao t216")})

rows = [
 ("duzhi",748,"七载六月","经济","杨钊专判度支并兼多项差遣",
  "杨钊升给事中、兼御史中丞，专判度支。度支负责计量财政收支，史书又记他同时领有多项使职。",
  "朝官官衔、使职和实际核理钱谷需要按事务分别辨认。杨钊后来改名杨国忠。",
  {xuan:"委掌度支",yang:"此时名杨钊"}, "t216 yang", []),
 ("ge_succeeds",748,"七载","政治","皮逻阁去世，阁罗凤继位",
  "皮逻阁去世后，其子阁罗凤继位并获唐廷承认。此时太和城已是南诏的治所。",
  "父子继承与唐朝的册封是两种记录。此时的关系和随后双方交战也有先后。",
  {xuan:"在位时承认继位",pi:"其子继承",ge:"继位"}, "t216 nanzhao", ["v244_obj_taihe"]),
 ("store",749,"八载二月","经济","玄宗率百官观看左藏储备",
  "杨钊奏把部分地方仓物变换成便于运送的财货，并以布帛输京。玄宗率百官查看左藏，赏赐帛。",
  "中央所见是已汇集的库藏。一地换出粮食和纳税者实际交付的货物需要另查州县资料。",
  {xuan:"率百官观左藏",yang:"奏以布帛等输京"}, "t216 yang", []),
 ("fish",749,"八载五月","军事","朝廷停止折冲府上下鱼书",
  "此前朝廷调遣府兵，需要地方将敕书、符契等参验。随着府兵难以点补，李林甫奏停折冲府交验调发所用的鱼书。",
  "此诏有具体办理范围。府兵日渐衰落，一些折冲府还保留官吏或名目。",
  {xuan:"在位时停鱼书",linfu:"奏请停止交验"}, "t216", []),
 ("shibao",749,"八载夏","军事","哥舒翰攻取石堡城，唐军伤亡严重",
  "玄宗命哥舒翰会诸镇兵攻石堡城。先前董延光未克，王忠嗣也曾认为强攻成本很高。哥舒翰此次攻下城，唐军伤亡严重。",
  "传记与编年史的兵力数字有差异。本次是749年夺城，之后才改称神武军。",
  {xuan:"令边镇会兵",geshu:"总领攻城"}, "t216 gao", []),
 ("shenwu",749,"八载闰月","政治","石堡城改置神武军",
  "唐军占领石堡城后，朝廷设神武军，纳入边地防务安排。",
  "后来在九曲所置的是神策军。神武、神策名称相近，地点和设置时间不同。",
  {xuan:"在位时设神武军",geshu:"此前攻取石堡"}, "t216 gao", []),
 ("drought",750,"九载春","社会","关中遭旱，朝廷取消华山封禅安排",
  "此前群臣请封西岳，朝廷拟整修道路并设坛。同年春关中旱、岳祠失火，朝廷下令停止。",
  "旱情、岳祠火灾和取消祭礼均有记录。单凭这一条不能估计各县减产程度。",
  {xuan:"停止封西岳"}, "t216", []),
 ("school",750,"九载七月","文化","国子监置广文馆，教诸生习进士业",
  "唐廷在国子监另置广文馆，供学生学习进士科相关内容。",
  "置馆是教学安排，与早先改礼部主试及调整考试题型各有史料。",
  {xuan:"在位时置广文馆"}, "t216", []),
 ("shiguo",750,"九载冬","军事","高仙芝袭石国，俘其国王",
  "安西四镇节度使高仙芝与石国约和后又出兵袭之，俘其王和部分人众。编年史以欺诱和掠夺批评这次行动。",
  "石国后来有人逃出并寻求外援。袭石国是751年怛罗斯交战的重要前史。",
  {xuan:"在位时安西出兵",gao:"率军袭石国"}, "t216 gao", []),
 ("yunnan",750,"九载","军事","阁罗凤与唐地方官决裂，攻入云南治所",
  "唐方史书把阁罗凤出兵与云南太守张虔陀的征求、争执和告发相连。阁罗凤率兵进攻，张虔陀被杀。",
  "此处云南是唐史里的地方治所称呼。战事的缘起可用唐史与南诏后来所立德化碑互读。",
  {xuan:"在位时地方与南诏交兵",ge:"率南诏军出兵"}, "t216 nanzhao stele", [stele]),
 ("three_commands",751,"十载二月","军事","安禄山再兼河东，三镇职任集中",
  "朝廷以安禄山接掌河东。他此前已经领平卢、范阳，河东另有留后等官办理事务。",
  "三镇并领由数次任命逐步形成。节帅的名位和留后在当地掌办的事务各有侧重。",
  {xuan:"准兼领河东",an:"已有平卢、范阳，又兼河东"}, "t216 an", []),
 ("first_nanzhao",751,"十载四月","军事","鲜于仲通兵败西洱河",
  "鲜于仲通分路进兵南诏。唐史记阁罗凤曾遣使求和，未获准许。唐军进至西洱河战败，鲜于仲通脱身。",
  "这是751年之役。不同材料对人数、损失与责任的叙述有各自立场，兵数不宜视为清点名册。",
  {xuan:"在位时剑南军战败",ge:"守南诏并交涉",yang:"史书记其掩饰战败"}, "t216 nanzhao stele", [stele]),
 ("recruiting",751,"十载以后","社会","再征南诏，募兵和征发波及多地家庭",
  "首次战事失败后，朝廷再募两京及河南、河北的兵。编年史记应募者少，部分人被强制送往军所。",
  "战场距离、疾病和粮运都影响行役。赴军人和亲属的经历，可从征发叙述与后来的战事参看。",
  {xuan:"在位时再行募兵",yang:"令御史在各地催发"}, "t216 t217", []),
 ("talas",751,"十载夏秋","军事","高仙芝在怛罗斯与大食军交战失利",
  "石国被袭后，石国王子求援。高仙芝出兵，与史书所称大食的军队交战。葛逻禄部众在交战中与大食协同，高仙芝部撤回。",
  "这次会战不同于739年唐军进入怛罗斯的行动。关于纸张技艺传播，战役记载本身没有提供完整证据链。",
  {xuan:"在位时安西军在怛罗斯败退",gao:"率军出战后撤回"}, "t216 gao", []),
 ("coins",752,"十一载二月","经济","长安两市官府收换恶钱，办法随后放宽",
  "朝廷发粟、帛与库钱，在两市兑换成色不良的钱币。商贾认为办法不便，向杨国忠反映。朝廷随后准部分钱币继续使用。",
  "规则针对钱币材质与状态，需分别看最初的兑换期限和后来仍可行用的范围。",
  {xuan:"下令兑换并放宽",linfu:"奏请禁恶钱",yang:"转达商人意见"}, "t216", []),
 ("tibet_alliance",752,"十一载","政治","南诏转与吐蕃结盟",
  "西洱河交战后，阁罗凤向吐蕃建立从属关系。《旧唐书》系于天宝十一载，记他获吐蕃授号及金印。",
  "751年唐军战败和752年授号可分开读。德化碑对改换关系另有南诏自己的说法。",
  {xuan:"在位时南诏外交转向",ge:"与吐蕃建立关系"}, "t216 nanzhao stele", [stele]),
 ("right",752,"十一载十一月","政治","李林甫去世，杨国忠接任右相",
  "李林甫去世后，玄宗任杨国忠为右相兼文部尚书，他原领的部分使职照旧。",
  "度支差遣与宰相名位有不同时间线。这次更替还影响下一年的选官程序。",
  {xuan:"授杨国忠右相",linfu:"任相期间去世",yang:"接任右相"}, "t216 yang linfu", []),
 ("feng_appointment",752,"十一载十二月","军事","封常清任安西四镇节度使",
  "朝廷以安西行军司马封常清任安西四镇节度使。封常清此前曾随高仙芝在安西任事。",
  "行军司马和节度使各有职掌。754年加派封常清权领北庭和伊西另有纪年。",
  {xuan:"任安西节度使",feng:"由行军司马升任节帅"}, "t216 gao", []),
 ("selection",753,"十二载正月","政治","杨国忠集中唱注，吏部选官手续缩减",
  "杨国忠召左相、给事中和百官至都堂，在一天内办完名单宣读与注官。他认为门下官员已经在座，可以省去另行复审。",
  "史书记事后出现资格错置。流程缩短与任官是否得当须分别判断。",
  {xuan:"在位时选官手续变化",yang:"主持唱注"}, "t216 yang", []),
 ("linfu_posthumous",753,"十二载二月","政治","李林甫死后遭追案，官爵被削",
  "李林甫去世后，朝中有人告他与阿布思有谋。玄宗命人按问，诏削其官爵，部分家属与相关官员遭处分。",
  "这里可核的是死后追究和诏书处分。告发内容仍应与史家的叙述分别阅读。",
  {xuan:"在位时下诏削爵",linfu:"身后被追究",yang:"推动追案"}, "t216 linfu", []),
 ("jiuqu",753,"十二载夏秋","军事","哥舒翰取九曲诸部，兼领河西",
  "陇右节度使哥舒翰与吐蕃作战，攻下洪济、大漠门等城，控制九曲部分地区。其后兼领河西，并受封西平郡王。",
  "军事控制与正式设郡、置军有不同纪年。次年才见洮阳、浇河与神策军的设置。",
  {xuan:"任其兼领河西并封王",geshu:"在九曲用兵"}, "t216 gao t217", []),
 ("dabolu",753,"十二载","军事","封常清出兵大勃律",
  "安西节度使封常清至菩萨劳城一带，同大勃律军交战。段秀实参与军中判断，编年史记战后军队受降回师。",
  "大勃律和小勃律在史料中分称。754年封常清又受命权掌北庭，与本次出兵另有时间。",
  {xuan:"在位时安西出兵",feng:"率军出战"}, "t216 gao", []),
 ("voyage",753,"十二载至十三载","文化","鉴真随遣唐使船渡海，赴日本传戒",
  "鉴真在多次尝试后，随归国的日本遣唐使船出海。753年出航，随后赴奈良，并在东大寺等处传戒。",
  "启航、抵日本、入奈良及授戒各有日期。古历与公历在岁末节点容易出现不同标年。",
  {xuan:"在位时鉴真启航",monk:"渡海赴日本传戒"}, "voyage monk", []),
 ("feng_beiting",754,"十三载春","军事","封常清受命权北庭都护、伊西节度使",
  "程千里押送阿布思至京后获授京职，朝廷命封常清暂行北庭都护、伊西节度使的职务。",
  "权领是暂时代理的任命。752年底领安西与754年权领北庭各有记录。",
  {xuan:"命封常清权领边镇",feng:"暂领北庭与伊西"}, "t217 gao", ["v235_obj_beiting"]),
 ("second_nanzhao",754,"十三载六月","军事","李宓进至太和城一带，唐军再败",
  "李宓率唐军进逼太和城。编年史记军中粮尽、疾病流行，退兵时遭追击，李宓被擒。",
  "751年由鲜于仲通领兵，754年由李宓领兵。第二次战事不能并入首次失利，各史所记人数也有差别。",
  {xuan:"在位时唐军再败",ge:"守太和城并追击",yang:"史书记其未如实报败"}, "t217 nanzhao stele", [stele,"v244_obj_taihe"]),
 ("shence",754,"十三载七月","政治","九曲所开之地置洮阳、浇河与神策军",
  "哥舒翰奏在取得的九曲地区设二郡和神策军，临洮太守成如璆兼领新设职任。",
  "此时神策军在边地设置，和后来进入京师的神策军有一段制度变迁。",
  {xuan:"准设置二郡一军",geshu:"提出设郡与军"}, "t217", []),
 ("weijiansu",754,"十三载八月","政治","陈希烈罢知政事，韦见素入相",
  "陈希烈多次请辞，玄宗改授太子太师，韦见素经杨国忠举荐，以武部尚书同平章事。",
  "这次是左相一侧的人事交接。同一时期发生南诏败报和关中灾情，任免与每一道具体决定仍应分别查证。",
  {xuan:"改任韦见素参与议政",yang:"举荐韦见素"}, "t217 xuan", []),
 ("rain",754,"十三载秋","社会","京师久雨谷贵，朝廷开场平价售粮",
  "关中雨水持续，长安房屋受损、物价上涨，有人乏食。《旧唐书》记朝廷取太仓米开场低价售卖济贫。",
  "《通鉴》还记地方报灾遭追问。可以分开核对灾情、官员怎样呈报和仓米怎样用于赈售。",
  {xuan:"在位时发太仓米赈售",yang:"被史书记为淡化雨损"}, "xuan t217", []),
 ("horses",754,"十三至十四载","经济","交河郡长行坊留下驿馆马料账",
  "吐鲁番出土文书保留若干驿馆向郡长行坊申报的马料帐历，见支用月份、经手机构和粮料项目。",
  "这是驿传怎样运转的地方账簿。卷内分件年代有别，不宜把所有账目归给一次军事出行。",
  {xuan:"在位时西州保存驿传账目"}, "horse", [horse]),
]
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    span = {"voyage":"753—754", "horses":"754—755"}.get(key, year)
    put("events", f"v246_{key}", title=title, year=f"天宝{date}（{span}）", sortYear=year,
        kind="历史事件", category=category, body=body, impact=impact, people=list(roles),
        peopleRoles=roles, sources=evidence(keys), objects=objects)

put("objects", stele, title="南诏德化碑", subtitle="766年太和城所立，回述天宝年间的战事",
    body="一块碑的两个时间\n\n碑立于唐代宗大历元年，今在大理太和城遗址内。碑文叙述的战事早在天宝年间。把立碑年份与所叙事件分开，才能辨认碑文是南诏王廷事后对交涉和战事的陈述。\n\n用哪些史料对读\n\n可先读碑文关于唐方官员、来往使节和转与吐蕃结盟的记载，再对照《旧唐书》与《资治通鉴》。几种材料都记到双方转为交战，但在因由、兵数和责任上有不同的陈述。\n\n为什么与太和城一起看\n\n遗址的建筑基址提供都城空间的材料。石碑保存当时南诏如何解释已发生的事。它还留下两种材料各自难以回答的问题，如战事究竟波及多少军民。",
    note="766年立碑。现存石刻与后世释文可以相互参照。", people=[ge],
    sources=evidence("stele library nanzhao archaeology"), dynasties=["tang"], symbol="doc.text")
put("objects", horse, title="交河郡长行坊支贮马料文卷", subtitle="吐鲁番出土的驿馆草料支用记录",
    body="有哪些机构经手\n\n阿斯塔那墓葬中出土交河郡长行坊马料文书。编目可见柳中县所属驿馆等单位上报的帐历。郡长行坊、县与驿馆在报账中留下了各自的称呼。\n\n怎样看一笔马料\n\n文书按月份和项目记录、申报支用，亦有郡仓申报所请粮料的记录。可以看看何时申请、由谁付出、哪些单位再上报。数量的意义需回到每件原文与当时的单位。\n\n为什么会出现在墓里\n\n出土材料曾被用于纸棺。考古编目记录墓号与文书分件，原来的驿馆账目经再利用才在地下留存。现存范围不能代表当时所有驿馆。",
    note="条目所用分件主要为754—755年记录，见出土文书编目。", people=[],
    sources=evidence("horse"), dynasties=["tang"], symbol="doc.text")

chapters = {
    ge: [
        ("以太和城为治所时的继承", "《旧唐书》与《通鉴》记皮逻阁在天宝七载去世，阁罗凤继位。此前皮逻阁已获云南王册封，势力跨过原来各自为政的数诏。太和城是继承时的治所，也在后来战事中成为重要地点。史料所见父子袭位与唐廷认可，合起来才能解释他继承的名位。", "nanzhao t216 archaeology", "ge_succeeds @v244_taihe", [pi]),
        ("地方争执转成战事", "史书记云南太守张虔陀与阁罗凤发生争执，随后有告发、进兵和张虔陀被杀。唐史和德化碑分别记录交恶缘由。阅读这段时应先分辨谁在陈述、当时具体做了什么，以及数年后为什么还要追述。没有独立材料能逐件证实所有控诉。", "nanzhao t216 stele", "yunnan", [xuan]),
        ("西洱河战前还有交涉", "751年鲜于仲通率兵进攻，唐史记南诏曾遣使请求和解，交涉失败，唐军在西洱河败退。朝廷随后进一步募兵。交涉和用兵并非同一时刻，战后征发也涉及远离战场的家庭。可将它们沿先后顺序，而非按单个胜负来读。", "t216 stele nanzhao", "first_nanzhao recruiting", [yang]),
        ("与吐蕃关系为何改变", "南诏在首次战争后转向吐蕃。《旧唐书》在天宝十一载记吐蕃给阁罗凤授号和金印，碑文也表达南诏对这一选择的解释。册封用语能看出双方如何称呼关系，但具体军政责任和其后的变化还须查看后来各自的行动。", "nanzhao t216 stele", "first_nanzhao tibet_alliance", []),
        ("李宓再至太和城", "754年李宓出兵，军中粮食和疾病是《通鉴》叙述失利的重要环节。太和城方面闭城，唐军撤后遭追击。唐史各条记录的数量有差异，皆不能代替点名册。分辨出征人、行军和战果，才能把此次作战与鲜于仲通的前一次区别开。", "t217 nanzhao stele", "second_nanzhao", [yang]),
        ("德化碑为何在多年后立起", "766年德化碑在太和城立起，保留南诏一方对战争缘起、使节与外交转向的解释。碑文是王廷面向后来的公开陈述，可以与唐方所修史书对照；石碑的位置和纪年可据实物资料查证，文字所叙细节仍需逐项核实。", "stele library archaeology", "yunnan first_nanzhao second_nanzhao", []),
    ],
    geshu: [
        ("王忠嗣幕下任事", "哥舒翰早年在边军任职，经王忠嗣任用，先后领大斗军等差遣。传记记他出兵积石军，涉及当地麦熟时的争夺。军职的递迁说明他怎样进入河陇防务，不能把后来领两道节度直接套到他早年每次行动。", "gao t215", "@v245_four", [wang]),
        ("接掌陇右，也为王忠嗣申说", "747年王忠嗣因攻石堡城一事被审后，哥舒翰受召见并接领陇右。他在朝廷为王忠嗣申说，拟死最终改为外贬。两人关系是此前曾共事，这次任命与处分也有独立记录。可以据此查他从边军职任到节度的交接。", "gao t215", "@v245_shibao @v245_wang_case", [wang,xuan]),
        ("749年再攻石堡城", "唐廷调发数镇军队，由哥舒翰总领。史书称城险而守具充足，唐军付出很大伤亡后攻下，随后置神武军。旧史对出兵规模的说法不同。此前741年城失、747年未克、749年攻下是不同事件。", "t216 gao", "@v244_shibao @v245_shibao shibao shenwu", [xuan,wang]),
        ("从九曲战事到设置神策军", "753年哥舒翰在九曲一带作战，入据洪济、大漠门等地，后兼河西节度。次年奏设洮阳、浇河二郡及神策军。边地先发生战争，再设常驻军和行政区，时间上相隔。边地最初建立的神策军后来又转移，有自己的沿革。", "t216 t217 gao", "jiuqu shence", [xuan]),
        ("封王和幕府人事", "史书记哥舒翰因河陇任职受封西平郡王。754年他又为王思礼等部将奏功，并举裴冕、高适等入幕府。奖赏、军镇任命与实际日常运作相互牵连。不是每位列名者都在一场战事中发挥同一职能。", "t217 gao", "jiuqu shence", [xuan]),
        ("河陇履历如何接到潼关", "安禄山起兵后，玄宗起用病中的哥舒翰在潼关统军，列传记军中亦任命行军司马和不同部将。此时需要重新组织兵力。河陇的进攻、陕州方向的守备与长安的政治决定，各有不同的处境。到潼关后，他的病情影响亲自统军，行军司马和诸将分担军务，权责分配也随之改变。", "t217 gao", "@v43t_anlushan", [an,xuan]),
    ],
    feng: [
        ("在安西城门楼读书", "《旧唐书》说封常清由外祖父带大，曾在安西城门楼随外祖读书。后来求见高仙芝，从随从进入军府。传记中的求见经过带有叙事色彩，早年在安西与后来开始承担文书、军务的履历则可以分段查看。", "gao", "@v245_xiaobolu", [gao]),
        ("幕府文书和边镇差遣", "封常清为高仙芝写军中奏报，后来在幕府掌书记并累迁。军队中的书记处理文移和奏报，与前线领兵的将官分工不同。《旧唐书》又记他后来知留后事务，可借此了解一名军中文职如何获得独立办事机会。", "gao", "feng_appointment", [gao]),
        ("从安西行军司马到节度使", "天宝十一载十二月，《通鉴》记以安西行军司马封常清为安西四镇节度使。在正式授命前后，他在军府的职责发生变化。行军司马参与军府办事，节度使掌更广范围。不同官名和实际职掌要按授命与任事分开核对。", "gao t216", "feng_appointment", [xuan]),
        ("大勃律与小勃律的纪年", "753年封常清率军至菩萨劳城一带。编年史记段秀实建议留意对方佯退，随后封常清受降回师。读条目时可以与747年高仙芝攻小勃律相照，辨别名称相近的两个地方、两名主将和不同战事。", "t216 gao", "@v245_xiaobolu dabolu", [gao]),
        ("受命权领北庭和伊西", "《通鉴》在754年记封常清权领北庭都护、伊西节度使。北庭与安西在开元末已分置节度，职名也有前后变化。权领是这次任命的具体形式。读文书时，应辨认该职是暂时代领还是已经正式接任。程千里押送阿布思入朝后改任京官，封常清的任命有这一交接背景。", "t217 gao", "@v244_beiting feng_appointment feng_beiting", [xuan]),
        ("入朝时转赴东京", "安禄山起兵后，封常清恰在朝，奉命赴东京募兵。这是从西域军镇到两京御敌的突然转换。早先封常清在安西已有履历，仓促募得的新军却有自己的供给和训练问题，不能从旧有战功直接推断此次结果。", "t217 gao", "@v43t_anlushan", [an,xuan]),
    ],
    gao: [
        ("先袭石国，后在怛罗斯相遇", "750年高仙芝袭石国，石国王子逃出并求援。751年高仙芝军与大食在怛罗斯交战，葛逻禄部众同大食协同。739年唐军也曾进抵怛罗斯，当时属于与突骑施交战的一路。两次行动的时间和对手均可分别查到。", "t216 gao", "@v244_suyab shiguo talas", [xuan]),
    ],
    xuan: [
        ("军队败报和关中灾情如何上报", "754年李宓再征南诏失败。关中久雨也使长安物价上涨、居民受灾。《通鉴》分别记朝廷收到的战报和灾报情况，本纪另有开场售粮的记载。把军队后勤、地方发灾报、发太仓米分开看，能读出史书保存的几条办事线索。", "t217 xuan nanzhao", "second_nanzhao rain", [ge,yang]),
        ("从左藏所见回到市井与驿馆", "天宝后期玄宗曾领百官观左藏，朝廷也在两市收换恶钱。交河郡留下的马料帐历记录驿馆的支用，不是首都储备的数字。库藏、市场和驿传都有记录，但各自回答的供给问题不同。", "t216 horse", "store coins horses", [yang]),
    ],
    pi: [
        ("太和城在继承后仍是治所", "748年皮逻阁去世，阁罗凤继立。太和城在此后唐与南诏的战争中仍是关键地点，766年又立德化碑回述战事。用城址读都城延续，用碑文读后来的南诏陈述，可以区分不同君主的活动及其所据证据。", "nanzhao stele library", "ge_succeeds second_nanzhao", [ge]),
    ],
    an: [
        ("第三镇及其留后", "751年朝廷让安禄山兼河东节度，并保留他原有平卢和范阳职任。《通鉴》另记吉温等在河东掌留后事务。三镇集中一位节帅与分地办理日常军政可以同时存在，这和下一步各镇怎样响应起兵仍须分别核对。", "t216 an", "@v244_pinglu @v245_fanyang three_commands", [xuan]),
    ],
}

for pid, parts in chapters.items():
    if pid not in records["articles"]:
        person = records["people"][pid]
        put("articles", pid, title=person["name"], dek=person["summary"], sections=[], sources=[])
    article = records["articles"][pid]
    article["sections"] = [row for row in article["sections"] if "_v246_" not in row["id"]]
    for number, (title, body, keys, links, people) in enumerate(parts, 1):
        article["sections"].append(dict(
            id=f"{pid}_v246_{number}", title=title, text=body, kind="史实与解读",
            people=people, sources=evidence(keys), events=[
                link[1:] if link.startswith("@") else f"v246_{link}" for link in links.split()
            ],
        ))
    article["sources"] = unique(article["sources"] + [
        source for row in article["sections"] for source in row["sources"]
    ])
    person = records["people"][pid]
    person["sources"] = unique(person["sources"] + article["sources"])


relations = [
    (ge, "与唐方由册立转为交战的南诏王", "在其统治时期受册并与唐交战的皇帝",
     "748年阁罗凤继位，751、754年南诏两次与唐军交战。", "nanzhao t216 t217"),
    (geshu, "攻取石堡城并兼领河陇的将领", "派其会军并任其领边镇的皇帝",
     "749年哥舒翰攻取石堡城，随后边镇职任有变动。", "gao t216"),
    (feng, "曾任安西四镇节度使的边将", "任其领安西等边镇的皇帝",
     "封常清752年领安西，后又权领北庭和伊西。", "t216 t217 gao"),
]
period = "唐玄宗天宝后期"
targets = {target for target, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if not (row["from"] == xuan and row["to"] in targets and row["period"] == period)]
for target, role, inverse, note, keys in relations:
    data["associations"].append({"from": xuan, "to": target, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

context = index("reignContexts", "person")[xuan]
context["people"] = unique(context["people"] + [target for target, *_ in relations])
context["events"] = unique(context["events"] + [f"v246_{row[0]}" for row in rows])
context["sources"] = unique(context["sources"] + evidence("t216 t217 gao nanzhao stele horse"))
profile = index("dynastyProfiles")["tang"]
for section_id, addition, keys in [
    ("tang-world", "天宝后期的三场边事各有来由。石堡城数度易手，怛罗斯之战发生在唐军袭石国之后，南诏则与唐军两度交战并转与吐蕃结盟。太和城留下的德化碑提供南诏一方的说法，可与唐方史书对照。", "t216 t217 nanzhao stele"),
    ("tang-government", "天宝后期，长安两市曾收换恶钱，关中久雨时又出仓米低价赈售。在西州，交河郡长行坊留下分月申报的马料账。这些记录分别说明市场规则、灾年供粮和驿传支用。", "t216 t217 xuan horse"),
]:
    section = next(row for row in profile["sections"] if row["id"] == section_id)
    if addition not in section["text"]:
        section["text"] += "\n\n" + addition
    section["sources"] = unique(section["sources"] + evidence(keys))
    profile["sources"] = unique(profile["sources"] + section["sources"])
data["version"] = 220
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
