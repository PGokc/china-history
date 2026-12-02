#!/usr/bin/env python3
"""Trace early Kaiyuan administration, regional affairs and Buddhist translation."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (211, 212)

def index(key, field="id"):
    return {row[field]: row for row in data[key]}

def put(key, records, identifier, **fields):
    if identifier not in records:
        records[identifier] = {("person" if key == "articles" else "id"): identifier}
        data[key].append(records[identifier])
    records[identifier].update(fields)

def unique(values):
    return list(dict.fromkeys(values))

def evidence(keys):
    return [refs.get(key, key) for key in keys.split()]

xuan, rui, zhong, wu = "t_xuanzong", "t_ruizong", "t_zhongzong", "t_wuzetian"
guo = "t_guoyuanzhen"
yao, song, shang, mo = "t_yaochong", "t_songjing", "t_shangdi", "t_mochuo"
lu, xue, wang, yi = "t_luhuaishen", "t_xuene", "t_wangjun_kaiyuan", "t_yijing"
pagoda, book = "v238_obj_jianfu_pagoda", "v238_obj_yijing_nanhai"
refs = dict(xuan="v43t_jts8", t210="v237_t210", yao="v237_song", tibet="v236_tibet", dao="v237_dao")
sources = index("sources")
for key,title,url,note in [
    ("t211","《资治通鉴》卷二百一十一·唐纪二十七","https://zh.wikisource.org/wiki/資治通鑑/卷211",
     "载按察、仓法、蝗灾、边务以及姚崇与宋璟的交接。"),
    ("lu","《旧唐书》卷九十八·卢怀慎传","https://zh.wikisource.org/wiki/舊唐書/卷98#盧懷愼",
     "载卢怀慎任官、上疏与荐举，附记玄宗对其家属的赐恤。"),
    ("generals","《旧唐书》卷九十三·薛讷、王晙传","https://zh.wikisource.org/wiki/舊唐書/卷93",
     "可对照两人的任官与开元初年渭源战事，纪月和军数与本纪有出入。"),
    ("monk","《宋高僧传》卷一·义净传","https://zh.wikisource.org/wiki/宋高僧傳/01",
     "记海路求法、洛阳与长安译场及协作者，部分年代称谓需与同时代目录互校。"),
    ("catalog","法鼓文理学院｜《南海寄归内法传》经录","https://authority.dila.edu.tw/catalog/search.php?editor=A001470",
     "著录作者、卷数、藏经底本和不同版本的年代。"),
    ("text","东京大学 SAT 大藏经数据库｜《南海寄归内法传》","https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?kaeri=1&mode=detail&nonum=&useid=2125_,54,0212",
     "大正藏第54册第2125号，可检索卷次及僧团日用规则。"),
    ("pagoda","《西安市志》｜荐福寺与小雁塔","https://dfz.shaanxi.gov.cn/zslm/fzzlk/xbsxsxz/xbsxz/xas_16198/201711/P020240923626792713048.pdf#page=149",
     "说明唐代荐福寺原址和安仁坊塔院的区别，以及后世寺院迁入塔院的过程。"),
    ("unesco","联合国教科文组织｜长安—天山廊道路网遗产点","https://whc.unesco.org/en/list/1442/maps/",
     "名录与地图列小雁塔为长安—天山廊道路网组成部分。"),
]:
    refs[key] = f"v238_{key}"
    put("sources",sources,refs[key],title=title,url=url,note=note)

people = index("people")
for pid,name,call,summary,note,keys in [
    (lu,"卢怀慎","与姚崇共事的开元宰相","曾任御史台官，与姚崇共同参与开元初政。曾就任官与外戚案件建言，去世前又荐宋璟等官员。","史书中的时人评语可与实际奏议和任官对读。","lu t210 t211 xuan"),
    (xue,"薛讷","薛仁贵之子，开元初年边将","曾镇幽州。714年出兵契丹失利，被削官爵，又受命到陇右，与王晙迎击吐蕃。","同年的滦河和武街之战分属东北与陇右。","generals t210 t211 xuan"),
    (wang,"王晙","兼任民政、边防和群牧的长官","曾治桂州，任朔方军将领与陇右群牧使。与薛讷在渭源迎击吐蕃，后来为河曲归附人户的安置建言。","晙读 jùn。","generals t211 xuan"),
    (yi,"义净","由海路求法，在洛阳、长安译经","唐代僧人，曾经由番禺南下，赴南海和印度求法。归来后参与多处译场，著有《南海寄归内法传》。","宋代僧传记其卒于先天二年。","monk catalog text pagoda"),
]:
    put("people",people,pid,name=name,call=call,summary=summary,note=note,parent="t_xuerengui" if pid == xue else None,
        kind="人物",dynasty="tang",era="武周至开元初年",temple="",reign="",sources=evidence(keys))

rows = [
    ("translation",706,"神龙二年","文化","义净随中宗回长安，荐福寺设译场",
     "义净随中宗从洛阳返回长安。《宋高僧传》记大荐福寺置翻经院，后来仍在此译经、译律。译场工作包括读梵本、笔受和润文。",
     "译场设在荐福寺，数年后所建荐福寺塔在安仁坊塔院。两处都与义净有关，可以从唐长安坊里区分。",
     {zhong:"由东都还京后设译场",yi:"在荐福寺翻译并讲授戒律"},"monk pagoda v236_t208",[pagoda,book]),
    ("pagoda",707,"景龙年间","文化","长安安仁坊营建荐福寺塔",
     "唐中宗时期，荐福寺在原寺院以外的安仁坊营建塔院。塔为砖构密檐式佛塔，后来称小雁塔。",
     "唐代寺院与塔院原分处两坊。今日所见寺塔一体的格局还经历了另一段沿革，周围殿宇与唐塔的年代各异。",
     {zhong:"在位时建荐福寺塔",yi:"其译经活动与荐福寺有关"},"pagoda unesco monk",[pagoda]),
    ("yijing",713,"先天二年","文化","荐福寺译经僧义净去世",
     "义净曾经由海路到南海诸地与印度，归唐后在洛阳和长安参与译经，晚年在荐福寺主持翻经。《宋高僧传》系其卒年于先天二年。",
     "义净自撰的《南海寄归内法传》与后世僧传各有用途。前者可读僧团日常规则，后者可查译场纪事。",
     {xuan:"在位时义净去世",yi:"海路求法者与译经僧"},"monk catalog text",[book,pagoda]),
    ("review",713,"先天二年十月","军事","玄宗在新丰讲武，郭元振遭贬",
     "玄宗在骊山一带阅兵，以军容不整追究郭元振。刘幽求、张说等请求保全其性命，郭元振最终被流放。史书另记薛讷与解琬部仍维持队列。",
     "这次讲武还带来官员处分和任命变化。史书所列参与人数体现其叙述规模，可与不同记载比对。",
     {xuan:"主持讲武并处置官员",xue:"时领一部军队",guo:"讲武后受处分"},"t210 xuan generals",[]),
    ("appoint",713,"先天二年十月","政治","玄宗召姚元之入相",
     "李隆基在渭川行猎时召见同州刺史姚元之，任兵部尚书、同中书门下三品。十二月改元开元，姚元之兼紫微令，复名姚崇。",
     "武周、景云和先天时各有姚崇入相的记载。开元初年参政的起点可以按先天二年的任命来读。",
     {xuan:"从同州召姚元之入相",yao:"由同州刺史返朝任相"},"t210 xuan yao",[]),
    ("rename",713,"先天二年十二月","政治","改元开元，改京兆、河南两府官名",
     "玄宗下诏改元开元。同月将雍州改为京兆府、洛州改为河南府，地方长史、司马改称尹、少尹，中书与门下也更改了官署称谓。",
     "两京所在地的行政机构和朝中官署同时调整。紫微省、黄门省等称谓在后续几年仍会发生变化。",
     {xuan:"颁行改元与官名调整",yao:"旋以紫微令参议政务",lu:"改元后同紫微黄门平章事"},"t210 xuan lu",[]),
    ("courtcase",714,"开元二年正月","政治","姚崇、卢怀慎复核王仙童案",
     "御史弹劾王仙童侵扰百姓，薛王李业为他请免。玄宗令两省复查，姚崇、卢怀慎认为御史并无枉断，皇帝采纳。",
     "此案可显示弹劾、亲属请托和中央覆核的先后。个案所见的执法结果不能概括所有皇亲所涉案件。",
     {xuan:"令两省复核并接受奏议",yao:"参与覆核",lu:"共同奏明处分意见"},"t211",[]),
    ("temple",714,"开元二年二月","社会","朝廷限制新建佛寺",
     "朝廷下敕限制创设佛寺。旧寺毁坏需要修葺的，先向官府申报，由主管机关检视后再决定。",
     "限制创寺与准许修葺分别规定。可与更早的荐福寺营建并读，观察朝廷对寺院空间的不同管理办法。",
     {xuan:"下敕规定创寺及修葺程序"},"t211 xuan",[pagoda]),
    ("settlement",714,"开元二年闰二月","经济","安北都护府移治中受降城，置兵屯田",
     "编年书记王晙兼安北大都护，若干沿河军镇归他节制。大都护府移至中受降城，朝廷安排驻军屯田。",
     "都护府迁治影响公文、驻兵和供粮的安排。中受降城早已营建，714年记录的是迁治与屯田。",
     {xuan:"在位时调整安北治所",wang:"任安北大都护"},"t211 generals",[]),
    ("offices",714,"开元二年五月","经济","朝廷因饥荒裁撤多类额外官职",
     "编年史记年成不佳，朝廷裁撤员外、试、检校官。对战功或另有诏命的任用保留例外。",
     "几类官职名目不等同于斜封授官。此次诏书把节用与任官联系起来，其实际施行还要查个别任命。",
     {xuan:"下诏裁减额外官职"},"t211 xuan",[]),
    ("luan",714,"开元二年夏秋之际","军事","薛讷出兵契丹，在滦河失利",
     "薛讷主张出兵恢复营州的军事控制，杜宾客与姚崇等提出异议。薛讷所部在滦河失利，朝廷削其官爵。",
     "《旧唐书》本纪与列传纪月和军数不同，宜保留范围。此战与同年秋在渭源迎击吐蕃各有地点和结果。",
     {xuan:"同意出兵",xue:"所部在滦河失利",yao:"对出兵提出异议"},"xuan t211 generals",[]),
    ("shang",714,"开元二年七月","政治","退位后的李重茂去世",
     "少帝李重茂退位后复为温王，后来改封襄王，移往外地。《旧唐书》记他在梁州去世，追谥殇帝，十一月葬于武功西原。",
     "殇帝是谥号。710年让位、之后改封和714年去世可以查各自的纪年。",
     {xuan:"在位时为李重茂定谥",shang:"退位数年后去世"},"xuan v236_sons t210",[]),
    ("granary",714,"开元二年九月","经济","玄宗诏诸州修常平仓法",
     "玄宗以丰收时谷价过低可能损害农户为由，命诸州修常平仓法。诏书对不宜久贮的部分地区列出例外。",
     "常平仓以谷价和储备为施策依据。因湿不便贮积而列出的例外，显示诏令需要考虑当地条件。",
     {xuan:"下诏修常平仓法"},"t211",[]),
    ("weiyuan",714,"开元二年十月","军事","薛讷、王晙在渭源迎击吐蕃",
     "吐蕃进攻临洮等地并掠群牧。薛讷奉命重新任军职，与王晙等在渭源武街一带迎击。王海宾战死，唐军获胜，朝廷停止亲征准备。",
     "同年滦河兵败后薛讷被削官，之后才奉命在陇右任职。本纪和列传的兵数、战果数字不能彼此简单相加。",
     {xuan:"战后停止亲征",xue:"复起在渭源领兵",wang:"与薛讷同御吐蕃"},"xuan t211 generals tibet",[]),
    ("locust",715,"开元三年六月","经济","姚崇请遣御史督州县捕蝗",
     "山东诸州受蝗灾。姚崇主张遣御史督促州县捕蝗，卢怀慎等对大规模捕杀持异议。玄宗准许实施。",
     "御史承担督促之责，具体由州县组织。史书所写的灾情和救济成效，仍需区分地点及纪年。",
     {xuan:"准许遣使督捕",yao:"奏请组织治蝗",lu:"对捕蝗办法持异议"},"xuan t211 yao",[]),
    ("readers",715,"开元三年秋","文化","玄宗命马怀素、褚无量入内侍读",
     "玄宗提出选儒学之士入内讲解疑义，卢怀慎荐马怀素。马怀素与褚无量受命轮值，宫中给年长侍读安排乘舆。",
     "本纪与编年书对具体月份记载有出入，可确定这一任命发生在该年秋季。侍读与地方学校的职责不同。",
     {xuan:"命两人侍读",lu:"荐马怀素"},"xuan t211 lu",[]),
    ("locust_again",716,"开元四年夏","经济","山东、河南、河北再见蝗灾",
     "次年夏，山东、河南、河北又发生蝗灾，朝廷再派使者分区组织捕蝗。相邻年份的记载涉及不完全相同的地区。",
     "前次议决并未让此后各地免于受灾。分开715年与716年的记录，可读区域、应对与延续。",
     {xuan:"在位时再遣使督捕"},"xuan t211",[]),
    ("steppe",716,"开元四年六月","政治","默啜死后，部分归附人户安置于大武军北",
     "默啜在同拔曳固交战后被杀，后突厥政权随即出现继承争端。唐廷把回纥、同罗等归附部众安置于大武军以北。",
     "可汗更替和归附人户迁居是两件相连的事。史书中的归附名录能说明唐廷安排，部众各自选择仍有不同缘由。",
     {xuan:"在位时安排归附人户",mo:"去世后汗位转移",wang:"后来就河曲安置建言"},"xuan t211 generals",[]),
    ("qiao",716,"开元四年十月","文化","唐睿宗葬于桥陵",
     "睿宗六月死于百福殿，十月葬于桥陵。朝廷将蒲城改为奉先县，隶京兆府。",
     "陵区的礼制和县名改置可以同读。睿宗去世时为太上皇，他在712年传位，次年交出仍由太上皇掌理的政务。",
     {xuan:"在位时办理睿宗丧葬",rui:"葬于桥陵"},"xuan t211",[]),
    ("recommend",716,"开元四年十一月","政治","卢怀慎病中上表举荐宋璟等人",
     "卢怀慎病重时举荐宋璟、李杰、李朝隐、卢从愿，请朝廷重新评估此前处分。史书记玄宗采纳其奏。",
     "荐举所列四人各有履历。此表能确认卢怀慎的意见，随后宋璟获任还需看具体人事诏令。",
     {xuan:"接受卢怀慎的举荐",lu:"上表荐四位官员",song:"被卢怀慎举荐"},"lu t211 xuan",[]),
    ("handoff",716,"开元四年闰十二月","政治","姚崇罢相，宋璟、苏颋入相",
     "姚崇请辞相位，推荐宋璟接任。闰月，朝廷命宋璟任吏部尚书兼黄门监、苏颋参与政事，姚崇改授开府仪同三司。",
     "姚崇和宋璟在景云年间曾共同议政，开元初年则前后主持政务。《旧唐书》将任命列在本年冬十二月。",
     {xuan:"调整宰辅任命",yao:"去相位并荐宋璟",song:"返朝入相"},"t211 xuan yao",[]),
    ("east",717,"开元五年正月至二月","社会","关中收成不佳，玄宗东行洛阳",
     "关中收成欠佳，玄宗准备驻东都。遇长安太庙屋舍毁坏，宋璟、苏颋与姚崇先后发表意见。玄宗仍启程，二月到洛阳。",
     "迁驻关系到两京供给和沿途州县。宋璟还就沿途道路不畅进谏，担心若过重处分官员，会使地方百姓负担更重。",
     {xuan:"依计划前往洛阳",yao:"建议如期启行",song:"就行程及沿途负担建言"},"xuan t211 yao",[]),
]
events = index("events")
ids = {"appoint":"v43t_kaiyuan_governance"}
for key,year,date,category,title,body,impact,roles,keys,linked in rows:
    eid = ids.setdefault(key,f"v238_{key}")
    put("events",events,eid,sortYear=year,year=f"{date}（{year}）",title=title,body=body,impact=impact,
        kind="历史事件",category=category,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=linked)

objects = index("objects")
put("objects",objects,pagoda,title="小雁塔",subtitle="安仁坊荐福寺塔院留下的唐代砖塔",
    body="寺院和塔院原分处两坊\n\n《西安市志》把荐福寺原址放在唐长安开化坊，把小雁塔所在的塔院放在安仁坊。义净在荐福寺译经，唐人专门为寺院另建塔院。今天进入西安博物院看到的寺塔格局，是寺院后来迁入塔院后形成的。\n\n从密檐辨认砖塔\n\n塔身按层叠砌，每层出檐，逐层收分。远看可以先认轮廓，再看砖檐怎样从墙体伸出。现存塔顶与后世地震和修葺有关，不能把现状直接当成唐代最初高度。\n\n海路也通向长安\n\n小雁塔是长安—天山廊道路网的遗产点。与荐福寺相关的义净曾经由南海赴印度求法。寺院、塔院和译经文献可以帮助理解海路抵达中国后，典籍还怎样流向长安。",
    note="塔为唐代遗存。周围殿宇及院落经历后世营建。",
    people=[yi,zhong],sources=evidence("pagoda unesco monk"),dynasties=["tang"],symbol="building.columns")
put("objects",objects,book,title="《南海寄归内法传》",subtitle="义净记录南海和印度僧团生活的四卷著作",
    body="从卷目读僧团日常\n\n义净把各地所见整理成可逐题查读的文字。卷次写到服装、饮食、安居、礼拜和洁净等问题。有关用匙、使用何种坐具或如何洗浴的条目，让日常生活留下了具体记录。\n\n观察与劝诫同在\n\n义净常把南海或印度的做法同汉地比较，也向僧众提出自己的取舍。文字保存了他所见与所主张的内容。对照不同章节，可以分辨哪些是观察，哪些是他希望读者遵循的规范。\n\n用经录查版本\n\n法鼓文理学院经录将其著录为四卷，列出不同藏经所用年代与底本。大正藏本可通过东京大学数字佛典按行检读。此条所列资料为传世文本与经录。",
    note="成书系年随所用藏经而异。经录与大正藏数字文本可对照。",
    people=[yi],sources=evidence("catalog text monk"),dynasties=["tang"],symbol="book")

chapters = {
    lu: [
        ("由进士到御史台","卢怀慎是滑州灵昌人，祖辈从范阳迁来。他登进士第，任过监察御史和吏部员外郎。中宗景龙年间为御史台中丞，留下多篇关于时政的奏疏。这些经历先于开元入相，能看到御史监察与后来宰相议政的分别。列传也保留了他早年对考课和地方治理的主张。","lu t210","rename",[xuan]),
        ("与姚崇同入中枢","713年末玄宗调整官名，中书称紫微、门下称黄门。姚崇任紫微令，卢怀慎在同一时期进入议政班列。《旧唐书》与《通鉴》所见头衔随先后任命变化，读这一段宜把官署改名和某人接掌职务分开。","lu t210 xuan","appoint rename",[xuan,yao]),
        ("复核王仙童案","御史上奏王仙童侵扰百姓，王仙童有与薛王相连的亲属关系。玄宗命两省复查，卢怀慎与姚崇联名提出御史所奏有据，不宜因请托而免。另一次，他们也反对由亲属请托直接授官，认为官员任用应交有司核定。","lu t211","courtcase",[xuan,yao]),
        ("治蝗为何有不同意见","715年多州出现蝗灾。姚崇主张组织捕蝗，卢怀慎担心大量捕杀会伤和气。编年史写玄宗采纳姚崇的办法。这里保留的是决策过程，不同意见反映当时人解释灾害的方式。次年仍有蝗灾，不能用一次议决推定各地都已恢复。","t211 xuan","locust locust_again",[yao,xuan]),
        ("荐马怀素入内侍读","玄宗希望有人解答读书中的疑问，卢怀慎推荐马怀素。朝廷命马怀素与褚无量轮值。编年书还记对年老侍读的乘舆安排，能看到讲读有明确的职事和朝廷礼遇。此任命也提供了观察卢怀慎参与用人的另一项具体记录。","lu t211 xuan","readers",[xuan]),
        ("最后一次奏表荐了谁","卢怀慎病重时上表，为宋璟、李杰、李朝隐和卢从愿建言。他要求把官员既有处分与还能承担的职任一并考虑。《旧唐书》保存荐表，编年史继写宋璟入相的过程。两者相连，但任相仍要经过玄宗下达任命。","lu t211 xuan","recommend handoff",[xuan,song,yao]),
    ],
    xue: [
        ("薛仁贵之子也曾任县令","薛讷是绛州万泉人，父亲是薛仁贵。他早年任蓝田县令。《旧唐书》记有人想以义仓储粮偿还私债，薛讷认为仓粮要备水旱，没有依其处分拨付。列传借此交代他在镇守边地以前，也处理过地方粮食与行政事务。","generals","granary",["t_xuerengui"]),
        ("由幽州转到并州","武周任薛讷经略东北，后来做幽州都督。睿宗末年朝廷换将，以孙佺接任，薛讷转任并州。两年后的滦河之败另有参战者。查冷陉与滦河两次失利，先要看清两次任命和两场战争并非同一件事。713年新丰阅兵时，薛讷已为左军节度，史书记其所部仍维持队列。","generals t210 t211","@v237_lengxing review luan",[rui,xuan]),
        ("出兵契丹之前有过争论","薛讷提出用兵契丹，主张恢复朝廷对营州的经营。姚崇、杜宾客等对远征有异议，玄宗采纳薛讷的意见。史书的廷议可以查各方事先主张，后来军队在滦河失利，朝廷又作出削去官爵的处分。","generals t211 xuan","luan",[xuan,yao]),
        ("同一年改赴陇右","吐蕃攻临洮一带、掠走官牧牲畜后，玄宗重新任用薛讷。在渭源武街一带，他与王晙等会兵，唐军获得胜利，王海宾战死。地理位置、战后任命与本纪军数各有证据，不能用一次得失覆盖他整年的军事经历。","generals t211 xuan tibet","weiyuan",[xuan,wang]),
        ("战后怎样核功","朝廷停止亲征计划，并派倪若水核录战功。薛讷获复封，死者王海宾也获追赠。列传对获赏、追赠和家属的安排有具体记载，可见军事胜负之后还有验功与任命流程。此次核功对应的是陇右战事。","generals t211 xuan","weiyuan",[xuan,wang]),
        ("留在西北的任职","薛讷战后还担任凉州镇守职务。《通鉴》在邻近年份记他接受朔方差遣，《旧唐书》又载他以年老致仕。幽州、并州、陇右与朔方的称谓指向不同区域，分别列出这些差遣，可以理解同一将领为何同时出现在不同边地的史料里。","generals t211","weiyuan steppe",[xuan,wang]),
    ],
    wang: [
        ("曾任御史，也治理过桂州","王晙原籍沧州景城，后迁洛阳。他以明经入仕，曾任殿中侍御史和地方长官。史传记他在桂州兼理城防、屯兵和粮食供应。此前军粮由邻州调运，他又提出罢去旧有屯兵和转运，经营本地屯田。","generals","settlement",[xuan]),
        ("迁安北都护府到受降城","714年编年书记王晙兼安北大都护，中受降城成为安北治所，附近多处军镇受其节制。三受降城早在中宗时由张仁愿主持营建。读王晙的调任，需要分开两朝的营建、迁治、驻军和供粮安排。","generals t211","@v236_forts settlement",[xuan]),
        ("群牧与渭源战事相连","史书称王晙当时为太仆少卿、陇右群牧使。群牧与军马、牲畜供给相关。吐蕃在先前进军中掠取官牧，王晙与薛讷后来在渭源合兵。获胜后史书还记收回被掠的羊马，可以把战事和区域物资相联系。","generals t211 xuan tibet","weiyuan",[xue,xuan]),
        ("同一场战事为什么有几种数字","关于武街一带交战，编年史和列传都记王晙、薛讷共同领军，也都记王海宾阵亡。叙述分别侧重用兵经过和官员功绩，所列军数及战果有出入。可先确认共同记下的人员、地点及战后停止亲征等事项。","generals t211 xuan","weiyuan",[xue,xuan]),
        ("河曲归附人户如何安置","默啜死后，唐廷安置从北方归附的人户。王晙认为部众的亲族与既有往来使定居情况复杂，提出迁入内地等方案。他把内迁、增加驻兵和维持现状列为三种选择，并计算如何供应迁途中的粮食。《通鉴》保存的是边臣的奏议，部众各自的意见并未完整记录，施行情况也要查后续材料。","generals t211","steppe",[mo,xuan]),
        ("地方措施与边将奏议的不同证据","桂州屯田、受降城迁治、渭源交战和河曲建议，分别属于地方行政、驻守、战事和奏议。王晙任官范围很广。把已经施行的命令与仍在讨论的方案分别对照，才能辨认他何时是在执行政务，何时仅向朝廷说明看法。","generals t211","settlement weiyuan steppe",[xue,xuan]),
    ],
    yi: [
        ("从番禺登船求法","义净在唐高宗咸亨二年启程，先到番禺，再搭船向南。《宋高僧传》说他少年已有西行之志，景仰法显和玄奘。其书记录南海各地所见，显示海路不是附在陆路故事后面的注脚，而是僧侣、梵本和知识往来的一条具体路线。","monk text","yijing",["t_xuanzang"]),
        ("印度寺院怎样安排日常","义净所写包括寺院供养、饮食、器具和礼仪。大正藏录文可读到他辨析食时如何坐、哪些坐具可用，他还把南海和印度的做法同汉地僧侣习惯比较。他还记录有些地方用粳米饭搭配煮豆，进食时用右手。文章有观察，也有义净自己针对僧团提出的规范。","catalog text","yijing",[]),
        ("在武周时带回梵本","僧传记义净在695年回到洛阳，带回梵本经、律、论，并同实叉难陀等参加译经。各次翻译涉及不同典籍，地点也有洛阳与长安的变化。传记所列卷数和分工可进一步和经录互核。","monk catalog","translation yijing",[wu]),
        ("荐福寺翻经院怎样分工","义净随中宗回长安后，大荐福寺置翻经院。僧传记有僧人读梵文或证义，也有人笔受，官员参与润文或监护。翻译过程还包括校核、誊写以及呈进，不宜把每一部译文都理解成义净独自执笔完成。","monk pagoda","translation",[zhong]),
        ("小雁塔原在另一坊","唐代荐福寺位于开化坊，塔院在安仁坊。义净工作的译经场和今存的砖塔虽都与荐福寺相关，具体空间却需分清。后世寺院移入塔院，形成今日所见的关联。《西安市志》可用来核对旧坊址及现存遗迹。","pagoda unesco monk","translation pagoda",[zhong]),
        ("著作、译经与晚年纪年","《南海寄归内法传》由义净撰写，和译自梵本的经、律体裁不同。经录可查四卷的传本及底本，也保存了高丽藏与大正藏的系年差异，《宋高僧传》又为译经活动和卒年提供线索。将作者所写、译场协作和宋代僧传分开使用，可以更准确地理解他的工作。","monk catalog text","yijing translation",[xuan]),
    ],
    yao: [
        ("从任命读开元初年的姚崇","先天二年十月，玄宗从同州召姚元之入相。十二月改元开元、官署改名，他兼紫微令，复名姚崇。武周入相、景云复用和开元参政各有诏命，不能把几段合成一段。","t210 xuan yao","appoint rename",[xuan,lu]),
        ("州县捕蝗的争论","姚崇建议由御史督促州县治蝗，玄宗准许。编年书保存卢怀慎的异议。本纪次年再记几处蝗灾。两年记载并读，可以了解朝廷如何决定应对，也能看到灾害仍在不同地点反复发生。","t211 xuan yao","locust locust_again",[xuan,lu]),
    ],
    song: [
        ("荐举与入相各有日期","716年卢怀慎病中上表举荐宋璟，姚崇后来也荐宋璟接任。闰月宋璟掌黄门，苏颋也参与政务。随后东行时，宋璟还针对处罚道路主管官员提出任官与民力上的顾虑。","lu t211 xuan yao","recommend handoff east",[xuan,yao,lu]),
    ],
    xuan: [
        ("仓法、治蝗与两京供给","714年因岁稔伤农修常平仓法，次年与再下一年又为蝗灾派使。到717年关中收成欠佳，玄宗驻洛阳。储粮、州县应灾和迁驻分别处理米价、虫灾和京师供给，可沿时间查读。","t211 xuan","granary locust locust_again east",[yao,lu,song]),
    ],
    shang: [
        ("退位后改封与安葬","李重茂让位后复称温王，后来改封襄王，被安排到外州。714年七月在梁州去世，死后谥殇帝，十一月葬于武功西原。世称殇帝与生前在位时的唐隆年号各有来历。","xuan v236_sons t210","shang",[xuan,rui]),
    ],
}

articles=index("articles","person")
for pid,parts in chapters.items():
    if pid not in articles:
        put("articles",articles,pid,title=people[pid]["name"],dek=people[pid]["summary"],sections=[],sources=[])
    article=articles[pid]
    article["sections"]=[part for part in article["sections"] if "_v238_" not in part["id"]]
    for number,(title,body,keys,related,figures) in enumerate(parts,1):
        links=[eid[1:] if eid.startswith("@") else ids[eid] for eid in related.split()]
        article["sections"].append(dict(id=f"{pid}_v238_{number}",title=title,text=body,kind="史实与解读",
                                        people=figures,events=links,sources=evidence(keys)))
    article["sources"]=unique(article["sources"]+[sid for part in article["sections"] for sid in part["sources"]])
    people[pid]["sources"]=unique(people[pid]["sources"]+article["sources"])

period="开元初年与前后"
associations=[
    (xuan,lu,"与姚崇共事的宰相","开元初任其议政的皇帝","卢怀慎参与复核、用人和灾害议论。","lu t211"),
    (xuan,xue,"在滦河、武街先后任事的边将","两次任用他的皇帝","薛讷开元二年先北征，后在陇右任事。","generals t211"),
    (xuan,wang,"出任安北及群牧职务的臣僚","任命其负责安北与群牧的皇帝","王晙先后有屯田、群牧和边防差遣。","generals t211"),
    (zhong,yi,"荐福寺翻经院的僧人","支持长安译场的皇帝","义净随中宗回长安后住大荐福寺翻译。","monk pagoda"),
    (xuan,song,"继姚崇任相的大臣","自广州召其回朝的皇帝","宋璟在开元四年冬入相。","yao t211"),
]
pairs={(a,b) for a,b,*_ in associations}
data["associations"]=[r for r in data["associations"] if not (r["period"]==period and (r["from"],r["to"]) in pairs)]
for origin,target,role,inverse,note,keys in associations:
    data["associations"].append({"from":origin,"to":target,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
if not any((r["from"],r["to"],r["kind"])==(xue,"t_xuerengui","father") for r in data["familyLinks"]):
    data["familyLinks"].append({"from":xue,"to":"t_xuerengui","kind":"father","note":"《旧唐书》薛讷传载为薛仁贵之子。",
                                "sources":evidence("generals")})
contexts=index("reignContexts","person")
for pid,keys,figures,source_keys in [
    (zhong,"translation pagoda",[yi],"monk pagoda unesco"),
    (xuan,"yijing review appoint rename courtcase temple settlement offices luan shang granary weiyuan locust readers locust_again steppe qiao recommend handoff east",
     [lu,xue,wang,song],"t210 t211 xuan lu generals monk"),
]:
    ctx=contexts[pid]
    ctx["events"]=unique(ctx["events"]+[ids[key] for key in keys.split()])
    ctx["people"]=unique(ctx["people"]+figures)
    ctx["sources"]=unique(ctx["sources"]+evidence(source_keys))
tomb=index("tombs")["v61_tomb_qiaoling"]
tomb["sources"]=unique(evidence("xuan t211")+tomb["sources"])
tomb["body"]=("开元四年六月，太上皇李旦在百福殿去世，十月入葬桥陵。朝廷改蒲城县为奉先县，隶京兆府。"
              "墓主两次在位、712年传位、713年归政以及716年丧葬，各有独立日期。\n\n"
              "桥陵位于蒲城丰山，地面可见神道及石刻。葬陵年月来自本纪，石刻、地形与陵园布局则可从文物资料查读。")
profile=index("dynastyProfiles")["tang"]
section=next(r for r in profile["sections"] if r["id"]=="tang-government")
addition="开元初年，朝廷更名京兆府、河南府，又因岁饥裁减多类额外官职。设置常平仓法时，诏令顾及部分地区不便久贮的问题。715年和716年分别见到朝廷调动御史和州县捕蝗。政策中的任官、仓储和应灾各有程序，从这些具体安排可以认识早期的开元政务。"
if addition not in section["text"]:
    section["text"]+="\n\n"+addition
section["sources"]=unique(section["sources"]+evidence("t210 t211 xuan"))
profile["sources"]=unique(profile["sources"]+section["sources"])
data["version"]=212
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
