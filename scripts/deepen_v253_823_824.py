#!/usr/bin/env python3
"""Trace the 823–824 succession, metropolitan administration and public burdens."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (252, 253)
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
    return key[1:] if key.startswith("@") else "v279_" + key

refs = dict(mu="v43t_jts16", guo="v277_guo", lake="v278_lake", bai="v60_jts166", han="v275_han", treaty="v277_inscription")
for key,title,url,note in [
    ("chron","《资治通鉴》卷二百四十三","https://zh.wikisource.org/zh-hans/資治通鑑/卷243",
     "记长庆三、四年京兆府与御史台争议、敬宗受册、即位赏给和地方奏报。"),
    ("jing","《旧唐书》卷十七上·敬宗纪","https://zh.wikisource.org/zh-hans/舊唐書/卷17上",
     "记敬宗柩前即位、宝册礼、分等给赏及两宫尊号。"),
    ("shen","《旧唐书》卷一百七十三·李绅传","https://zh.wikisource.org/zh-hans/舊唐書/卷173",
     "记李绅任翰林、御史中丞及长庆末年贬为端州司马。"),
    ("liu","《旧唐书》卷一百六十五·柳公绰传","https://zh.wikisource.org/zh-hans/舊唐書/卷165",
     "记柳公绰在山南东道等地的仕历及治吏事。"),
    ("eunuch","《旧唐书》卷一百八十四·宦官传","https://zh.wikisource.org/zh-hans/舊唐書/卷184",
     "记王守澄关联徐州监军、郑注与内廷枢密的经历。"),
    ("cheng","《旧唐书》卷一百六十七·李程传","https://zh.wikisource.org/zh-hans/舊唐書/卷167",
     "记李程入相以及劝将拟建新殿所备木石用于山陵。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


mu, jing, guo, pei, han, bai = "t_muzong","t_jingzong","t_guo_yian","t_peidu","t_hanyu","t_baijuyi"
feng, niu, wing, deyu, bo, gong = "t_lifengji","t_niusengru","t_niuyuanyi","t_lideyu","t_libo_yuanhe","t_liugongquan"
wt, wangbo = "t_wangtingcou","t_wangbo"
wang, shen, liu, shou, cheng = "t_wang_gongxi","t_lishen_tang","t_liugongchuo","t_wangshoucheng","t_licheng_tang"
transition, office, materials, ordination, schedule = (eid("obj_"+k) for k in ("accession","office","materials","ordination","audience"))
lake, treaty, court, cloth = "v278_obj_lake","v277_obj_treaty","v277_obj_court","v276_obj_cloth"

profiles = [
    (wang,"王氏","穆宗妃、敬宗生母，824年尊为皇太后",
     "出自越州。少入太子宫，生李湛。穆宗在位时为妃，敬宗即位后受尊为皇太后。",
     "恭僖是身后谥号；宝历太后是文宗即位后的称法。","guo jing chron","敬宗生母王氏如何获得皇太后尊号"),
    (shen,"李绅","翰林学士，因台参争议与储位指摘先后被调",
     "穆宗末任御史中丞，与京兆尹韩愈就台参等事相争，后改户部侍郎。敬宗即位后因遭指摘被贬端州。",
     "当时关于储位的指控见于史书所记奏言，不宜当作已经证实的事实。","shen chron jing","从京兆府与御史台之争读李绅的调任"),
    (liu,"柳公绰","由尚书左丞出领山南东道，柳公权之兄",
     "早年曾任京兆尹等职。长庆三年由尚书左丞出任山南东道节度使，史书记赴任途中曾断吏案。",
     "公绰是柳公权兄。邓县案件以史书所记个案阅读。","liu chron mu","柳公绰从朝官出镇后如何看待地方吏治"),
    (shou,"王守澄","曾在徐州监军，长庆、宝历之际参与内廷奏事",
     "元和末参与拥立李恒。曾在徐州监军，与郑注结交，后来入掌枢密。敬宗即位之初曾转达对李绅的指摘。",
     "史书关于宫廷言事多由后人追录。此篇主要写至824年。","eunuch chron jing","王守澄从外镇监军如何进入内廷奏事"),
    (cheng,"李程","敬宗初任相，谏将拟建新殿木石用于穆宗山陵",
     "历任翰林、尚书省官。824年擢同平章事。敬宗欲营别殿，李程请将已备木石用于山陵，获从。",
     "李程与同朝李逢吉、李绅各有履历。","cheng chron jing","李程如何劝停别殿营建并改用木石"),
]
for pid,name,call,summary,note,keys,title in profiles:
    put("people",pid,name=name,call=call,summary=summary,note=note,parent=None,
        dynasty="tang",era="唐穆宗、敬宗时期",kind="人物",temple="",reign="",sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (transition,"敬宗受册与两宫尊号","柩前承统、举行宝册礼、尊两宫各在哪一步",[mu,jing,wang,guo],
     "穆宗晚年怎样留出过渡\n\n824年正月穆宗病重，命太子李湛监国。编年记有请郭太后临朝的提议，郭氏拒绝。太子监国时穆宗仍在世。\n\n两个日期怎么读\n\n《旧唐书》敬宗本纪记癸酉柩前即位，丙子宝册礼毕。《资治通鉴》将丙子系于太极殿东序的即位仪式。两处叙述侧重不同，可分别核对当日所行之礼；宝历改元则在次年。\n\n两位尊亲如何区分\n\n敬宗继位后尊祖母郭氏为太皇太后，尊生母王氏为皇太后。史传也有恭僖、宝历太后等写法，各有使用时间。这是同朝两位尊亲，不宜把王氏和郭氏合成一个宫廷角色。","据《旧唐书》敬宗纪、郭王两氏传及《资治通鉴》长庆四年。","jing chron guo"),
    (office,"韩愈与李绅的台参与职事争论","京兆府负责首都行政，御史台负责监察，两职相兼后如何行礼",[han,shen,mu,feng],
     "先辨清两个人的官职\n\n823年韩愈任京兆尹并兼御史大夫，李绅转御史中丞。京兆府办京城及附近政务，御史台有监察职责。韩愈还有兼官，两人在是否应赴御史台行礼及其他职事上发生争论。\n\n书面交涉怎样变成调任\n\n两人往来公文。李逢吉以二人不协上奏，朝廷先令韩愈为兵部侍郎，李绅出领江西。其后皇帝分别听两人说明，改令韩愈任吏部侍郎、李绅任户部侍郎。属官、兼官和实际调任须依日期分别查。\n\n翌年端州之贬另有所指\n\n敬宗即位后，李绅又因涉及储位的指摘被贬端州。此前的台参争论和后来的贬任，各有参与者和奏议，史书保留的指控不能直接当成调查结论。","据《资治通鉴》长庆三、四年与《旧唐书》韩愈、李绅本传。","chron han shen jing"),
    (materials,"别殿木石、山陵和地方役工","宫廷项目怎样消耗备料与劳力，谁能改变用途",[jing,cheng,mu],
     "已经备料又改做什么\n\n敬宗想在宫中另营别殿。李程建议将已备木石转用于穆宗山陵，获准。《旧唐书》李程传和编年都记这一经过。木石经改拨仍用于工程，读者可以查清停下的是哪一项。\n\n难以通行的山地也需要人力\n\n824年龙州奏请修补牛心山。编年以当地有神异之说解释原奏，也记工程征用大量劳力，使东川受累。神异之说属当时说法，能核的是史籍所载的奏议和役工负担。\n\n进献和官用材料有何区别\n\n同年有波斯人进沉香亭材，李汉认为过于奢靡，进言劝阻。此事和别殿改拨、牛心山役工分别发生，合读可比较朝廷接受进献、分拨已有材料和征调劳力的几种渠道。","据《资治通鉴》长庆四年与李程本传。牛心山神异叙述按奏请语境保留。","chron cheng jing"),
    (ordination,"泗州戒坛与州县丁籍","地方允许度僧尼以后，朝廷为何重新议到户籍和役负",[jing,deyu],
     "戒坛为什么设在泗州\n\n824年，王智兴请在泗州设戒坛，为皇帝生日祈福并度僧尼，朝廷初准。编年说江淮等处有人前来。设坛首先是一次获准施行的事项。\n\n地方官担心人口怎样登记\n\n浙西观察使李德裕上奏，认为若继续办理，两浙、福建所登记的丁口可能减少。涉及出家登记与原户籍中一些赋役责任的变化。他上报的数目属于对延续做法的估算。\n\n奏议之后发生什么\n\n朝廷接到奏议后命停止。史书记聚财和动机有所批评，能核的是设坛、上奏与撤销。不宜由奏中估数推算实际有多少人已受戒，或认为当时所有僧尼都在同一套制度下。",
     "据《资治通鉴》长庆四年岁末。关于丁口数字采用奏议的语境。","chron jing"),
    (schedule,"敬宗初年视朝与延英问政","同在宫中，门外列班和宰相入殿奏事各是什么场合",[jing,bo,feng],
     "先从朝见时点读起\n\n敬宗即位后，史书记三月始在延英殿对宰相。延英问政与百官按班在殿门外等候奏见是不同场合。两种记录涉及官员能否见皇帝与有无议论机会。\n\n哪次进言由迟朝触发\n\n编年记有一天日已高而朝会未始，官员在紫宸门外久候。李渤和刘栖楚等进言，批评等待及丧礼期间的游宴。史家包括了进言者所说和随后官员被遣回的过程。\n\n宫中游宴与政务时间\n\n游宴、操球和例行朝见可以在同一段史料中看到。言官议论的关键是时间与礼制如何被占用。须按具体朝会查阅，不能把一次长时等待直接推及每一日。",
     "据《资治通鉴》长庆四年三月及敬宗纪。","chron jing"),
]
for oid,title,subtitle,people,body,note,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note=note,sources=evidence(keys))


def event(key,year,when,category,title,body,impact,roles,keys,objects=(),rulers=None):
    phase = "长庆三年" if year == 823 else "长庆四年"
    display_year = f"{year}—{year+1}" if when == "十二月" else str(year)
    put("events",eid(key),year=f"{phase}{when}（{display_year}）",sortYear=year,kind="历史事件",category=category,
        title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=list(objects))
    for ruler in rulers or ((mu,) if year == 823 else (jing,)):
        extend(tables["reignContexts"][ruler],"events",[eid(key)])


event("niu_in_office",823,"三月","政治","牛僧孺入相，韩弘家财簿成为朝廷所见材料",
      "史书记穆宗查韩弘家财簿，见牛僧孺没有收取所送钱，随后以其为中书侍郎、同平章事。",
      "家庭簿册经诉讼入朝，成为皇帝观察交往的证材。对后来牛李政争的解释须另查。",
      {mu:"阅簿并任牛僧孺入相",niu:"受命入相",deyu:"当时亦有入相之望"},"chron mu",[office])
event("guard_subsidies",823,"春","经济","朝廷向宿卫与统军发钱、绵彩及银器",
      "编年在正月、二月分别记两军中尉以下得钱，统军、军使等获绵彩和银器，给付有差。",
      "史书分次记发给。京军赏赐和边镇的日常衣资应各按经费来源观察。",
      {mu:"在位时发给京军和统军"},"chron mu",[cloth])
event("liu_shannan",823,"五月","政治","柳公绰由尚书左丞出领山南东道",
      "朝廷以尚书左丞柳公绰为山南东道节度使。编年附记其过邓县时审理两名胥吏所涉案件。",
      "到镇任命有纪日。邓县个案保存他对收赃与曲改文书的不同看法。",
      {mu:"命柳公绰出镇",liu:"出领山南东道"},"chron liu mu")
event("shou_shuzhou",823,"条下追叙","政治","长庆末年王守澄由监军经历转入内廷枢密",
      "编年回叙王守澄曾在徐州监军，并在当地认识郑注。后来王守澄入掌枢密，将郑注带入京师。",
      "这是长庆末年条下追叙的履历。相识、入京与内廷任事实有先后，各自具体年月须逐项查。",
      {mu:"晚年在位期间内廷枢密参与奏事",shou:"由徐州监军转入内廷"},"chron eunuch")
event("han_jingzhao",823,"六月","政治","韩愈获任京兆尹，掌京城及近畿政务",
      "朝廷由吏部侍郎任韩愈为京兆尹。编年借军士反应记其到任，十月另见同御史台的职事争论。",
      "京兆尹和御史大夫兼官的权限可从后来争议一起查。",
      {mu:"任韩愈为京兆尹",han:"入京兆府任尹"},"chron mu han",[office])
event("pei_out",823,"八月","政治","裴度出领山南西道，不再兼平章事",
      "朝廷任裴度为司空、山南西道节度使，不兼平章事。编年又记朝臣对其用于内外的异议。",
      "职位变化分为司空、地方节度和原有宰相职分，后来敬宗朝另有复授。",
      {mu:"任裴度出镇",pei:"出领山南西道",feng:"为当时在朝宰相"},"chron mu")
event("nanzhao",823,"秋","政治","南诏劝利去世，丰祐继立",
      "编年记南诏劝利去世后，南诏人请其弟丰祐继立。",
      "南诏内部继立与后来唐廷遣使、册封是不同事件。",
      {mu:"在位时南诏换任"},"chron")
event("tabai",823,"岁间","文化","拉萨大昭寺前刻立长庆唐蕃会盟碑",
      "821年长安盟誓、822年逻些再盟之后，823年在今拉萨大昭寺前立会盟碑，以汉藏两种文字记盟约。",
      "刻碑承接此前两地会盟。碑文可用来核两方对交往规则的表述。",
      {mu:"在位时会盟碑刻立"},"treaty chron",[treaty])
event("taican",823,"秋冬间","政治","李绅转御史中丞，韩愈与其争台参及职事",
      "李绅任御史中丞后，与京兆尹兼御史大夫韩愈就台参及其他职事交涉。史书记往来公文多有争执。",
      "台参涉及赴御史台行礼。两人的争论还牵涉职务权限，不宜把全部事项归为一项礼节。",
      {mu:"在位时京兆与御史台发生争议",han:"以京兆尹兼御史大夫参与",shen:"任御史中丞参与"},"chron han shen",[office])
event("two_transfers",823,"十月","政治","朝廷先改韩愈和李绅官职，再听其自述",
      "李逢吉奏两人不协。朝廷先任韩愈兵部侍郎、李绅江西观察使，分别召见听他们说明后，改授韩愈吏部侍郎、李绅户部侍郎。",
      "先授的官、实际赴任和其后改授分别有记录。李绅次年贬端州属于后来事件。",
      {mu:"听两人自述后改命",han:"先调兵部再改吏部",shen:"先命江西后改户部",feng:"奏两人不协"},"chron han shen",[office])
event("monitoring",824,"正月","政治","穆宗病重命太子监国，郭太后辞临朝",
      "穆宗病重令李湛监国。编年记宦官欲请郭太后临朝，郭氏不从。",
      "监国在穆宗去世前。太后答话见于编年，随后由太子承统。",
      {mu:"病重令太子监国",jing:"以太子监国",guo:"拒绝临朝之议"},"chron mu guo jing",[transition,court],(mu,jing))
event("mu_death",824,"正月","政治","穆宗在寝殿去世，李逢吉摄冢宰",
      "穆宗正月在寝殿去世。史书随后记宰相李逢吉摄冢宰，太子李湛承统。",
      "皇帝去世、主持过渡和新帝受册可分别核日期。",
      {mu:"卒于寝殿",jing:"随后承统",feng:"摄冢宰"},"chron mu jing",[transition],(mu,jing))
event("jing_accession",824,"正月","政治","李湛柩前承统，随后举行宝册礼",
      "敬宗本纪记癸酉柩前即位、丙子宝册礼毕。《资治通鉴》以丙子记太极殿东序仪式。",
      "柩前承统和受册有不同日期。824年仍为长庆四年，次年改元宝历。",
      {jing:"承统并受册",mu:"先于仪式去世",feng:"宫廷交接时摄冢宰"},"jing chron mu",[transition],(mu,jing))
event("accession_pay",824,"正月","经济","敬宗即位赏宿卫，另以内库缯帛助边衣",
      "宰相议穆宗即位时京军钱赏较厚，此次酌减并分等给付，另以内库织物助边军衣资。",
      "京军钱绢、边军物资和各镇实际领取情况有别。两书对拨出织物的细目有不同表述。",
      {jing:"即位后按差颁赏",mu:"其早年赏数被作为参照"},"jing chron",[transition,cloth])
event("li_demoted",824,"二月","政治","敬宗听储位指摘，李绅被贬端州司马",
      "李逢吉方面经王守澄等指摘李绅曾支持他人承储。编年记敬宗反复询问，随后贬李绅为端州司马。",
      "所传储位说法来自政治指摘，贬任可查，指摘本身须另行审视。",
      {jing:"听取奏言后贬李绅",shen:"贬端州司马",shou:"转达相关指摘",feng:"奏请贬调"},"chron jing shen eunuch",[office])
event("grand_dowager",824,"二月","文化","敬宗尊祖母郭氏为太皇太后",
      "敬宗即位后尊郭氏为太皇太后。郭氏此前已在穆宗朝受尊为皇太后。",
      "祖母和生母分别受不同尊号。不能用后来的尊称替换早期史事里的名位。",
      {jing:"尊祖母",guo:"受尊太皇太后"},"chron guo jing",[transition])
event("mother_dowager",824,"二月","文化","敬宗尊生母王氏为皇太后",
      "敬宗尊此前为妃的生母王氏为皇太后。史传记她来自越州。",
      "这次授王氏尊号在已尊郭氏之后。恭僖是身后称号。",
      {jing:"尊生母王氏",wang:"受尊为皇太后"},"jing chron guo",[transition])
event("palace_play",824,"二月","社会","敬宗在中和殿击球，内廷活动获赏",
      "编年记敬宗在中和殿击球，其后还有游宴、奏乐，并赐赏内官和乐人。",
      "这些宫廷活动分别有参加者与所需用度。言官随后也就视朝、游宴时点进言。",
      {jing:"参与宫中击球、给赏"},"chron jing",[schedule])
event("regular_tribute",824,"三月","经济","唐廷诏诸道常贡之外不得进奉",
      "敬宗朝赦令要求诸道在常贡之外不得进奉。此后仍有地方或官员另求献纳。",
      "诏令划分了常贡和额外进献。是否执行要再核个案。",
      {jing:"颁禁常贡以外进奉的诏令"},"chron jing",[materials])
event("audience_starts",824,"三月","政治","敬宗始在延英殿对见宰相",
      "《资治通鉴》记三月在延英殿听宰相奏事。",
      "和百官等候朝会相比较，延英奏对的对象不同。",
      {jing:"在延英对见宰相",feng:"在朝任宰相"},"chron jing",[schedule])
event("late_audience",824,"三月","社会","百官等候视朝，李渤与刘栖楚进言",
      "一日朝会迟开，百官久候紫宸门外。李渤、刘栖楚等进言，提到迟朝和丧期游宴。",
      "进言保留朝官等待与丧仪时间的细节。实际安排可按具体朝会查。",
      {jing:"受言官进谏",bo:"以迟朝进言",feng:"在朝传达处置"},"chron jing",[schedule])
event("lake_record",824,"三月","文化","白居易署记《钱塘湖石记》，记湖水的蓄泄与灌田",
      "白居易在《钱塘湖石记》署长庆四年三月，文中写旱时给水、湖堤、水位和官河通船。",
      "822年赴任，824年记述。可从任命、赴任路程和后来的地方水务分别进入。",
      {jing:"在位时杭州留下石记",bai:"据杭州任事经验作记"},"lake bai",[lake])
event("wing_household",824,"三月","社会","牛元翼去世后，成德的牛氏家属遭杀",
      "牛元翼脱出深州后在襄阳，曾希望救出滞留成德的家人。编年记其去世消息传来后，王廷凑杀其家属。",
      "守将离开深州和家属获释并不是一回事。军镇冲突的后果延续到家属。",
      {jing:"在位时得知牛氏家属遇害",wing:"去世前曾求释放家属",wt:"命杀其家属"},"chron jing")
event("palace_intrusion",824,"四月","社会","张韶等入宫作乱，敬宗一度到左神策军",
      "宫中染坊役夫张韶参与作乱，敬宗一度前往左军。神策军入宫处置，次日皇帝还宫。",
      "宫廷役夫、守门人员、宿卫承担不同职责。其后问责另及染坊使和宫门人员。",
      {jing:"一度离宫并于次日还宫",bo:"事后进谏"},"jing chron",[schedule])
event("palace_penalties",824,"四月","社会","宫门与染坊官员因宫中变乱受处分",
      "敬宗本纪在张韶事后记多名宫门监守人员受罚，染坊使亦被流放。",
      "处分及于守门和用工官员。直接参与变乱和原有管理责任需分读。",
      {jing:"在位时宫门、染坊主管受处分"},"jing")
event("cheng_chancellor",824,"五月","政治","李程、窦易直入相",
      "朝廷以吏部侍郎李程、户部侍郎窦易直同平章事。编年记李逢吉参与举荐人选。",
      "同日受命并不意味先前职务或入相后议事方向相同。",
      {jing:"任两人为宰相",cheng:"以吏部侍郎入相",feng:"参与举荐李程"},"chron jing cheng")
event("timber",824,"五月","经济","李程请将别殿所备木石改供山陵",
      "敬宗欲营别殿，工程规模不小。李程劝将所备木石改供穆宗山陵，敬宗采纳。",
      "这项诏意关系备料用途。改用已有木石与其他项目是否继续，应分别核对。",
      {jing:"准改拨木石",cheng:"奏请改作山陵之用",mu:"山陵所葬先帝"},"chron jing cheng",[materials])
event("pei_title",824,"六月","政治","韦处厚、李程进言，裴度恢复同平章事",
      "敬宗问到裴度奏状未署平章事，韦处厚说明其出镇前后的争议，李程也劝加礼。朝廷恢复裴度同平章事。",
      "加相衔与本人住朝还是领外镇是不同事项。",
      {jing:"命恢复裴度同平章事",pei:"获加相衔",cheng:"劝加礼于裴度"},"chron jing cheng")
event("horses",824,"七月","经济","李祐进马被退，温造奏其违进奉诏",
      "李祐向朝廷进马，敬宗退回。御史温造随后奏其违敕进奉，朝廷免处分。",
      "退回马匹与免究个人责任各有程序。可同三月禁额外进献诏并读。",
      {jing:"退马并免处分","t_liyou_cai":"进马后受到弹议"},"chron jing",[materials])
event("mountain_labor",824,"八月","社会","龙州奏修牛心山，东川承担役工",
      "龙州刺史称牛心山有神异传闻，请修补旧有缺处。朝廷准许，编年记在艰险处调动大量役工。",
      "神异属于当时奏请的理由。史书所记役工人数无法由另存名单逐一复核。",
      {jing:"准龙州所请"},"chron jing",[materials])
event("agarwood",824,"九月","经济","波斯李苏沙进沉香亭材，李汉进谏",
      "编年载波斯人李苏沙进献沉香亭子材料，左拾遗李汉进言反对奢侈营造。",
      "记录能区分外来进献材料与宫廷实际建成的建筑。该条不能据以确认新亭建成。",
      {jing:"在位时收到呈献与进言"},"chron jing",[materials])
event("burial",824,"十一月","文化","穆宗葬光陵，庙号穆宗",
      "朝廷葬李恒于光陵，庙号穆宗。与正月病重、去世和敬宗受册相隔数月。",
      "山陵营建在葬礼前已有备料、改拨等议论。",
      {jing:"在位时行葬礼",mu:"葬于光陵"},"chron mu jing",[materials,transition],(mu,jing))
event("salt_return",824,"冬","政治","王播求重新领财计，数名言官请开延英论奏",
      "编年记王播通过王守澄谋求再领财计，柳公权等请开延英讨论相关事。",
      "进献钱物、内廷转达与言官请求奏对是不同材料。应分清史家指摘和所见诏令。",
      {jing:"在位时获诸官请奏对",wangbo:"谋复领财计",shou:"涉及内廷交涉",gong:"参与请奏"},"chron jing eunuch",[schedule])
event("pizhou",824,"岁末","经济","泗州获准置戒坛，李德裕上奏后朝廷停办",
      "王智兴请在泗州设戒坛，朝廷初准。李德裕担心两浙、福建丁籍与赋役受影响，上奏后朝廷停办。",
      "设坛与停办都有记载。奏中预测的丁口数并非实际已度数字。",
      {jing:"先许置戒坛后令停办",deyu:"就丁口影响上奏"},"chron jing",[ordination])

event("grain_market",824,"二月","经济","长安米贵，朝廷出太仓粟在两市平价出售",
      "敬宗本纪记京师米价偏高，朝廷命拿出太仓粟在两市低价出售，以助贫民。",
      "这里的两市是长安两处市场。开仓贱粜与免费赈给是不同做法。",
      {jing:"命以太仓粟在两市贱粜"},"jing")
event("palace_release",824,"二月","社会","敬宗下敕放出一批宫人",
      "敬宗本纪记录释放原没入掖庭及先前配入内园的一些宫人，听其自择去处。",
      "敕令写的是特定来历的宫人。原条没有说明每个人后来住在何处或如何谋生。",
      {jing:"下敕放出部分宫人"},"jing",[transition])
event("yongguan",823,"秋","军事","邕州、钦州相继奏报南部军镇攻守",
      "七月岭南报告邕州一带的左江镇受攻，邕州又报钦州千金镇失守。八月邕管上报反击得胜。",
      "军报涉及不同州、镇和月份。原文用当时的称谓指地方群体，不能据此把多处居民等同于参战者。",
      {mu:"在位时收到岭南军报"},"chron mu")
event("luzhou",824,"十一月","军事","安南奏陆州失守，刺史葛维遇害",
      "安南方面奏报当地一支武装与环王一方合兵，攻陷陆州，陆州刺史葛维遇害。",
      "这条材料保存的是安南方面的奏报。陆州归属与长期地方生活仍需结合别的地域记录理解。",
      {jing:"在位时接到安南军报"},"chron jing")
event("han_dies",824,"十二月","文化","韩愈去世，朝廷追赠礼部尚书",
      "韩愈在长庆四年去世，史传记赠礼部尚书、谥文。他曾任京兆尹、吏部侍郎。",
      "追赠是死后名号，生前官职可从州县和朝署任事逐项查。",
      {jing:"在位时韩愈去世并获追赠",han:"去世后获赠礼部尚书"},"jing han",[office])

chapters = {
    wang: [
        ("早年如何进入太子宫", "王氏来自越州，后妃传记父王绍卿任金华令。她年轻时进入太子宫，生李湛。当时李恒尚未做皇帝。宫中时序宜按孩子出生、太子即位及王氏随后的名位查阅，不能用多年后的皇太后称号替代记载当时的妃嫔身份。", "guo jing", "mother_dowager", [mu, jing]),
        ("穆宗在位时是怎样的身份", "李恒即位后，王氏为妃。她的儿子李湛先封景王，后来在穆宗病中被立为皇太子。史书有关于选立太子的朝议，王氏作为生母的身份另有记载。把这两组材料分开，可以看到母子关系和朝廷决定册立并不是同一类证据。", "guo mu jing", "@v278_heir_zhan monitoring", [mu, jing]),
        ("先监国还是先尊太后", "穆宗病重时令李湛以太子监国，随后才有皇位交接。王氏在李湛继位后获尊号。按《旧唐书》敬宗纪，柩前即位与受宝册之间还有间隔。从王氏角度看，成为皇太后有后续专门的礼仪，不应写成儿子监国时她已受尊。", "guo jing chron", "monitoring jing_accession mother_dowager", [mu, jing, guo]),
        ("两宫为何分别称太皇太后与皇太后", "敬宗先尊祖母郭氏为太皇太后，后尊生母王氏为皇太后。两位都在宫中，因与新帝的亲属辈分不同而有不同位号。郭氏此前已是穆宗朝皇太后；王氏此前是穆宗妃。把称号放回即位纪事，可以避免看到太后二字就误认人。", "guo jing chron", "grand_dowager mother_dowager", [jing, guo]),
        ("宫中变乱中两宫如何受到波及", "张韶事起，敬宗一度离宫至左神策军。编年记皇帝忧虑两位太后与宫中消息隔绝，左军方面另安排迎接。此时太后是否获知皇帝去向、宫内外如何传递消息均受变乱影响。双方行动可按记事先后理解，不由这些材料推断太后的日常权力。", "chron jing guo", "palace_intrusion palace_penalties", [jing, guo]),
        ("恭僖与宝历太后出现在什么时候", "王氏在这段时间的正式称号为皇太后。后妃传还记文宗即位以后称宝历太后，另有后来的宫殿名号；恭僖是身后谥号。因此检索不同书时可能在几种名字下找到同一人。可以循《旧唐书》的官礼日期辨认各称谓，避免把它们当成824年同时使用的位号。", "guo jing", "grand_dowager mother_dowager", [guo, jing]),
    ],
    shen: [
        ("诗人与翰林学士是两种身份", "李绅历经读书应举与翰林任事。史传记他在穆宗朝参与内廷文书和议政。821年贡举复试争议时，他也在被咨询的翰林之列。写诗、起草文书、答复官员提问可以同时出现，却分别需要从作品、官职和当日编年核实。", "shen chron", "@v277_exam_recheck taican", [mu, feng]),
        ("御史中丞与京兆尹怎样相遇", "穆宗末年李绅转任御史中丞，韩愈已为京兆尹并兼御史大夫。京兆府办京城及近畿事务，御史台负责监察。两职相兼之后就有官阶与礼仪如何配合的争执。史载不单为台参一事，双方还为其他职事往来公文。", "shen chron han", "han_jingzhao taican", [han, mu]),
        ("先发的任命为何又改变", "李逢吉以两人不协奏闻，朝廷先任韩愈兵部侍郎、李绅江西观察使。皇帝分别询问后，又改韩愈为吏部侍郎、李绅为户部侍郎。读此段仕历，要把一次初命与后来改命分开，特别要问当事人是否实际到江西任事，而不能以一纸诏命概括其后行止。", "shen chron han", "taican two_transfers", [han, mu, feng]),
        ("新帝即位后是谁提出指摘", "敬宗即位后，李逢吉方面指李绅此前支持另选储君，王守澄也参与转达。编年说敬宗再三问后才同意贬调。朝廷听到的是不同人提交的说法。这段可确认贬任及谁参与言事，不能仅凭政治指摘坐实谁先前策划另立。", "shen chron jing eunuch", "jing_accession li_demoted", [jing, shou, feng]),
        ("端州之贬与京兆争议为什么分读", "台参争议时穆宗仍在位，当事人围绕官署职事往来。次年敬宗即位后，李绅被指在储位问题上与新帝不利，遂贬端州。两次处分对象虽是同一人，内容、皇帝和参与者均有变化。把两件事并成一次政争，就会漏掉其中一次改授户部的具体经过。", "shen chron jing", "two_transfers li_demoted", [mu, jing, han]),
        ("官员在几种奏事渠道之间往来", "翰林、御史台和户部职责不同。李绅先后处于这些位置，对朝廷事务的接触也有变化。与王守澄从内廷转达指摘相比，御史台问题更多见于官署公文与奏议。后来的记载可借两种渠道对照，辨认一项意见进入皇帝耳中的过程。", "shen chron eunuch", "taican li_demoted audience_starts", [shou, jing, han]),
    ],
    liu: [
        ("柳公绰与柳公权各有官历", "柳公绰是柳公权的兄长。前者在朝、地方皆有任事，后者曾因书迹受到穆宗赏识并为翰林侍书。兄弟关系可从本传相互核对。若两人在同朝出现，要按官名辨认：到山南东道任节度的是柳公绰，在朝因笔法答问的是柳公权。", "liu chron mu", "@v277_liu_calligraphy liu_shannan", [gong, mu]),
        ("从尚书左丞改任山南东道", "823年朝廷以柳公绰出领山南东道。由朝官到以襄阳为中心的外镇，须面对州县、军府和沿途办事的人。编年附记他路经邓县时裁断一件涉及胥吏的事，这些材料所见是不同位置上的经历，不能将本传全部褒贬当作一条调令。", "liu chron mu", "liu_shannan @v278_niu_reassigned", [mu, wing]),
        ("邓县记录说了什么", "史书记同案有吏收赃，也有吏舞弄官文，柳公绰说两者对法令作用的影响不同，于是对后者严处。应把这段作为史家所记个案，而不由一人判语推成唐代通行刑律。它说明官员怎样理解书写和管理公文对地方治理的影响。", "liu chron", "liu_shannan", [mu, gong]),
        ("地方行政为什么离不开经手公文的人", "从刺史、节帅到办理日常文书的胥吏，权责并不相同。邓县的个案让人看见，实际决定还须通过文件把话传下去；文字若被不当改动，官员原有命令就可能改变。可以同首都京兆府和御史台的公文争执并读，前者关乎审核文书，后者涉及不同官署权限。", "liu chron", "liu_shannan taican", [han, shen, mu]),
        ("和牛元翼赴任时的困难相比", "此前牛元翼在深州受围便获授山南东道节度，一度不能离开旧地。柳公绰从中央官署出领同一道，编年附记赴镇途中事务。两人之间还有先后任命。共同点是同一辖区需要有经办者，实际到任条件则要按各人处境核实。", "liu chron mu", "@v278_niu_reassigned @v278_niu_escapes liu_shannan", [wing, mu]),
        ("如何从个案读回地方官职责", "史传习惯以几件典型事评价官员，未必详写每年政务和各地家庭的遭遇。柳公绰条中任命有纪日，邓县所记有审断理由，可分别使用。与白居易在杭州留下水务自述相较，前者多是史家选录事例，后者是官员本人给来者留下的办理办法。", "liu chron lake", "liu_shannan lake_record", [bai, mu, jing]),
    ],
    shou: [
        ("元和末已参与宫廷交接", "编年在宪宗突然去世后，把王守澄列在拥立太子李恒的内官之中。皇太子随后在太极殿正式即位。王守澄参与宫中拥立见于记录，但这并不足以确定宪宗的具体死因。读他的长庆经历之前，可以把去世、宫中处置与正式即位各自查阅。", "chron eunuch mu", "@v277_eunuch_transfer @v277_mu_ascends", [mu, guo]),
        ("在徐州监军时见到郑注", "王守澄曾在徐州任监军。史书回叙他起初不满郑注受到军府信任，后来与郑注交往，认为其可任事。史家对动机多有评语，可先确定外镇监军在什么位置、交往之后有哪些可以查证的任用，以及其二人入京后的官历。", "eunuch chron", "shou_shuzhou", [mu, jing]),
        ("外镇监军与内廷枢密有何区别", "外镇监军在一处军府传达中央诏命并参与监督；内廷枢密则在宫中接触皇帝和进出的奏议。王守澄由外镇经历转入内廷，史书记还带郑注入京。两种工作地点和办事关系不同，也能解释为什么有人通过他转达原本可以另经朝臣渠道的消息。", "eunuch chron", "shou_shuzhou li_demoted", [mu, feng]),
        ("敬宗初年为何出现储位指摘", "敬宗即位后，李逢吉方面指李绅在先前储位选择中支持他人。编年称王守澄向新帝转达相关说法，随后又有其他官员上章。新帝对这些说法曾反复询问，最后命李绅去端州。此处能确定参与转达及贬任，原指摘本身不能据此坐实。", "chron shen jing eunuch", "jing_accession li_demoted", [jing, shen, feng]),
        ("财计使职为何也经内廷交涉", "《通鉴》记王播求再次领财计，向王守澄送财物，柳公权等随后请求开延英论奏。官员希望获得任命、史书所记私人送财、言官想取得正式奏对机会，在同一件事里可以相互关联。经办结果仍应从正式任命查阅，不能只以事先私下活动来断定。", "chron eunuch jing", "salt_return audience_starts", [jing, wangbo, gong]),
        ("这段官历留下怎样的证据", "这一时期的史书多用人物对话来理解内廷政治，叙述未必由当时逐字保存。王守澄的监军、枢密经历可同受影响的官员的调任放在一起比较。李绅的官历可说明何时被贬，王播的财计经历则显示任命另有文书，几类材料各自回答不同问题。", "chron eunuch shen jing", "shou_shuzhou li_demoted salt_return", [jing, shen, wangbo]),
    ],
    cheng: [
        ("从翰林等职走到尚书省", "李程本传记他早年历任朝职并入翰林。到敬宗初年出任吏部侍郎，后来擢同平章事。读官历时可先了解翰林在宫廷草拟文书与吏部任官事务的差别，再看他为何在新帝议相时作为一名资望较深的朝官被列为候选者。", "cheng chron jing", "cheng_chancellor", [jing, feng]),
        ("与窦易直同日入相", "824年李程和窦易直同日入相。当时李程原任吏部侍郎，窦易直在户部、度支任事。编年记李逢吉参与举荐李程。获得同一种相衔之前，他们参与的人事、财计事务不同。任命反映新帝开始安排朝臣，而不是说各人在以后议政中都作出同一判断。", "cheng chron jing", "cheng_chancellor audience_starts", [jing, feng]),
        ("新殿木石为何改供山陵", "敬宗欲另营宫殿，木石已经有所筹备。李程请改作穆宗山陵用料，皇帝听从。此处能核实的是改变已备材料的用途和暂停新的别殿项目。若关心山陵实际建造规模、调拨费用或工期，还需要另查工程记录，不能由这道答复直接推算。", "cheng chron jing", "timber burial", [jing, mu]),
        ("把一件停建和另一件役工并看", "同年还有龙州奏修牛心山，涉及险地劳作；另有沉香亭材进献遭言官劝止。李程处理的是宫中新殿备料，地方役工和外来进献经手人员不同。几条记事能让读者辨认用工、材料、进献的不同来路，不必把所有事合成一个项目。", "cheng chron jing", "timber mountain_labor agarwood", [jing, mu]),
        ("裴度的相衔是另一类奏议", "裴度先前已经出领山南西道，不兼平章事。韦处厚上疏后，李程也劝敬宗在名位上加礼，朝廷恢复裴度相衔。这与改拨木石分属人事和营建。恢复相衔仍须看裴度此后何处任事，不能从衔名直接得知他当日已回长安议政。", "cheng chron jing", "pei_out pei_title", [pei, jing]),
        ("从朝会看建议怎样生效", "敬宗初年有延英对宰相的记载，也有言官因迟朝、营建进言。李程能在入相后提出改拨方案，朝廷当时接受。其他官员所写的反对与实际诏命未必一致。按每项事务的后来处理逐条查，能看出同一时期的各道建议有各自的结果。", "cheng chron jing", "audience_starts late_audience timber", [jing, bo, feng]),
    ],
    mu: [
        ("监国和宫廷移交怎样发生", "长庆四年正月，穆宗病重命太子李湛监国。编年记郭太后拒绝临朝之议，皇帝去世后，李湛依礼承统。柩前即位和太极殿受册在文献中各有记日。此后两宫尊号和山陵葬礼另有手续。", "chron mu jing guo", "monitoring mu_death jing_accession burial", [jing, guo, feng]),
    ],
    jing: [
        ("柩前承统之后还有哪些仪礼", "李湛长庆四年初继位。敬宗本纪分记柩前即位与宝册礼，编年强调太极殿东序的仪式。此后尊祖母郭氏为太皇太后，尊生母王氏为皇太后。即位之年仍用长庆，宝历在次年开始。", "chron mu jing guo", "monitoring jing_accession grand_dowager mother_dowager", [mu, guo, wang]),
        ("朝会、游宴与营建如何走到朝议", "史书并记敬宗初年延英奏对、百官因迟朝久候和宫中活动。李渤等进言，李程又在朝议中劝把新殿木石改用于山陵。地方牛心山工程和泗州戒坛有其他经办者。各条须按自己的诏命和后续处置查阅。", "chron jing cheng", "audience_starts late_audience timber mountain_labor pizhou", [bo, cheng, mu]),
    ],
    guo: [
        ("到敬宗朝为什么要改称太皇太后", "穆宗病重时，编年记郭太后拒绝临朝称制的提议。李湛继位后尊祖母郭氏太皇太后，另尊生母王氏皇太后。两次尊号各有日子，也对应不同亲属辈分。郭氏在长庆初年称皇太后，到孙辈即位后才改变。", "chron guo jing", "monitoring grand_dowager mother_dowager", [mu, jing, wang]),
    ],
    han: [
        ("任京兆尹时与御史台的争论", "823年韩愈任京兆尹并兼御史大夫，与御史中丞李绅就台参和职事发生争执。朝廷先命改任，后来又分别听两人自述，改变任命。京兆府的地方政务与御史台的监察工作相遇，可从这件事看到各自职责和兼官规矩需要协调。", "chron han shen", "han_jingzhao taican two_transfers", [shen, mu, feng]),
    ],
    bai: [
        ("湖水管理怎样写给后来任事的人", "《钱塘湖石记》题长庆四年三月，白居易写如何旱时报水、按需放水、久雨及时泄水，也谈如何补给官河。湖既关系稻田也关系舟行。题记与822年获任杭州各有日期，可将赴任路线与任内遇到的水务分开追踪。", "lake bai jing", "@v278_bai_hangzhou lake_record", [mu, jing]),
    ],
}

for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v279_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=evidence(keys)))
    extend(article,"sources",[source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

period = "长庆三至四年"
relations = [
    (jing,wang,"即位后尊为皇太后的生母","即位后尊她为太后的儿子","王氏在穆宗朝为妃。","guo jing"),
    (jing,shen,"即位初年遭储位指摘后外贬的户部官","听取奏言后将李绅贬端州的皇帝","823年的台参争议是另外一事。","chron jing shen"),
    (jing,shou,"向新帝转达储位指摘的内官","即位后获王守澄奏言的皇帝","编年记其转达关于李绅的指摘。","chron jing eunuch"),
    (jing,cheng,"任相后劝改拨木石的官员","任他为相、接受木石改拨建议的皇帝","木石改用于山陵。","chron jing cheng"),
    (jing,bo,"因迟朝和宫中变乱进谏的官员","收到他数次进言的皇帝","824年言官多次论朝政。","chron jing"),
    (jing,guo,"其即位后尊为太皇太后的祖母","即位后尊她为太皇太后的孙子","生母王氏同年另尊皇太后。","chron guo jing"),
    (jing,feng,"穆宗去世后摄冢宰的宰相","在宫廷交接时由其摄冢宰的新帝","先后有柩前承统与宝册礼。","chron jing"),
    (mu,shen,"转任御史中丞、后改户部侍郎的官员","分别询问他和韩愈后调整任命的皇帝","长庆三年京兆和御史台争议。","chron shen"),
    (mu,liu,"由尚书左丞出领山南东道的官员","任他出镇的皇帝","前往任所时有邓县审案记载。","chron liu mu"),
    (mu,shou,"元和末拥立后在长庆内廷任事的内官","长庆朝在位的皇帝","王守澄曾任徐州监军，后入掌枢密。","chron eunuch mu"),
    (mu,han,"任命为京兆尹后改任吏部侍郎的官员","任他为京兆尹并调整职位的皇帝","长庆三年与御史台意见不合。","chron mu han"),
    (mu,wang,"其妃、敬宗生母","在太子时已有王氏入宫、后来即位的皇帝","王氏在穆宗在位时为妃。","guo jing"),
    (han,shen,"在台参与职事上与他争论的御史中丞","兼御史大夫并与他交涉的京兆尹","穆宗分别询问，两人随后改任。","chron han shen"),
    (liu,gong,"在翰林以书艺受任的弟弟","曾领山南东道的兄长","二人官历各有记载。","liu chron"),
]
pairs = {(start,end) for start,end,*_ in relations}
data["associations"] = [row for row in data["associations"]
                        if (row["from"],row["to"]) not in pairs or row["period"] != period]
for start,end,role,inverse,note,keys in relations:
    data["associations"].append({"from":start,"to":end,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
for start,end,kind,keys,note in [
    (jing,wang,"mother","guo jing","敬宗李湛生母。"),
    (wang,mu,"spouse","guo","李恒即位后为妃。"),
]:
    if not any(row["from"] == start and row["to"] == end and row["kind"] == kind for row in data["familyLinks"]):
        data["familyLinks"].append({"from":start,"to":end,"kind":kind,"sources":evidence(keys),"note":note})

extend(tables["reignContexts"][jing],"people",[wang,shen,shou,cheng,bo,guo,feng])
extend(tables["reignContexts"][mu],"people",[shen,liu,shou,han,wang])
for ruler in (mu,jing):
    extend(tables["reignContexts"][ruler],"sources",list(refs.values()))
data["version"] = 253
path.write_text(json.dumps(data,ensure_ascii=False,indent=2) + "\n")
