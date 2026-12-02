#!/usr/bin/env python3
"""Expand the second reign of Tang Zhongzong and connect its primary evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (209, 210)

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

zhong, wu, wei = "t_zhongzong", "t_wuzetian", "t_empresswei"
waner, taiping = "t_shangguan_waner", "t_taiping"
jian, yong, guo, mo = "t_zhangjianzhi", "t_lixianhui", "t_guoyuanzhen", "t_mochuo"
run, jun, jc = "t_li_chongrun", "t_li_chongjun", "t_jincheng_princess"
shouli, xian = "t_li_shouli", "t_li_xian_zhanghuai"
rubbing, wall = "v60_obj_shangguan", "v236_obj_gate_towers"
refs = dict(annals="v43t_jts7", t207="v235_t207", jian="v235_jian", later="v60_xts76",
            wei="v60_jts51", guo="v235_guo", qian="v43t_qianling_site")
sources = index("sources")
for key, title, url, note in [
    ("t208","《资治通鉴》卷二百八·唐纪二十四","https://zh.wikisource.org/wiki/資治通鑑/卷208",
     "载神龙初年用人、河患、储位与五王案，以及李重俊起兵。"),
    ("t209","《资治通鉴》卷二百九·唐纪二十五","https://zh.wikisource.org/wiki/資治通鑑/卷209",
     "载受降城、斜封官、食实封、关中粮运及送金城公主。"),
    ("sons","《旧唐书》卷八十六·高宗及中宗诸子","https://zh.wikisource.org/wiki/舊唐書/卷86",
     "可对照李守礼的世系与李重润、李重俊的封赠。"),
    ("tibet","《旧唐书》卷一百九十六上·吐蕃传","https://zh.wikisource.org/wiki/舊唐書/卷196上",
     "载请婚、使节迎送、始平给复及后来的边务争端。"),
    ("wall","陕西历史博物馆｜唐阙楼图（之二）","https://www.sxhm.com/collections/detail/9972.html",
     "可核对懿德太子墓阙楼图的出土位置、楼阙配置与设色。"),
    ("archaeology","宿白｜西安地区唐墓壁画的布局和内容","https://ygx.sxu.edu.cn/static/xzts/1/西安地区唐墓壁画的布局和内容_宿白.pdf#page=8",
     "以有纪年的考古发掘墓例比较壁画布局，列懿德太子墓为706年。"),
    ("epitaph","Reed College｜上官婉儿墓志录文及相关文献",
     "https://www.reed.edu/new-frontiers/Reader%20I%20-%20Transcription%20and%20Images.pdf#page=19",
     "陆扬据李明、耿庆刚发表的墓志释文并核对拓片，提供录文及可供比读的文献。"),
]:
    refs[key] = f"v236_{key}"
    put("sources", sources, refs[key], title=title, url=url, note=note)

people = index("people")
for pid, name, call, summary, note, parent, keys in [
    (run,"李重润","中宗长子，追谥懿德太子","幼年曾立为皇太孙，武周晚年受封邵王，701年去世。中宗复位后追赠太子，迁葬乾陵。","懿德太子是身后追赠。",zhong,"sons annals t207 wall"),
    (jun,"李重俊","中宗第三子，神龙二年立为皇太子","706年由卫王受立为太子，次年起兵失败。睿宗朝恢复其太子名位。","李重俊并非韦皇后所生，史料未能确定其生母。",zhong,"sons annals t208"),
    (jc,"金城公主","李守礼之女，中宗养女","707年获封并许婚吐蕃赞普，710年由中宗送至始平，杨矩护送入吐蕃。","史籍记其封号，个人名讳缺乏可核实记录。",shouli,"sons annals tibet t209"),
    (shouli,"李守礼","章怀太子李贤之子，金城公主生父","武周时期封嗣雍王。中宗复位后任光禄卿，后来封邠王，并任数州刺史。","本名光仁，武则天临朝后改名守礼。",xian,"sons annals tibet"),
]:
    put("people", people, pid, name=name, call=call, summary=summary, note=note, parent=parent,
        kind="人物", dynasty="tang", era="武周晚年至唐中宗时期", temple="", reign="", sources=evidence(keys))

rows = [
    ("duties",705,"神龙元年","社会","中宗准改丁役年龄与出母丧服",
     "韦皇后上表，请将成丁年龄定为二十三岁，五十九岁免役，并请士庶为被父亲休弃的生母服丧三年。中宗准许。编年记上官婉儿曾参与建言。",
     "厘定丁役年龄影响家庭何时开始和结束承担役务，出母服丧则关乎亲属礼制。诏令颁行与各地实际执行各有证据。",
     {zhong:"批准制度调整",wei:"上表提出调整",waner:"参与建言"},"t208 wei",[]),
    ("flood",705,"神龙元年六月至八月","社会","洛水泛滥，朝廷因水患求直言",
     "六月洛水溢，波及大量人户。稍后河南、河北十七州也发生水患，朝廷在八月下诏求言，宋务光借机谈储位、外戚与任官。",
     "受灾范围和奏疏中的政治批评可分别查读。史书没有交代每一户的受灾与恢复经过。",
     {zhong:"下诏因水灾求言"},"t208 annals",[]),
    ("extra",706,"神龙二年三月","政治","京师官署与州佐增设员外官",
     "《旧唐书》记神龙二年三月在京师官署和各州佐官中增设员外官。李峤参与推动，后来又上疏批评任官失序和耗损府库。",
     "员外官超出原定员额。史书列出的数量涉及中央和州县，各处缺额、待遇和实际差遣仍需另查。",
     {zhong:"在位时增加员外官"},"annals t208",[]),
    ("wuburial",706,"神龙二年五月","文化","武则天合葬乾陵",
     "武则天在上阳宫去世后，朝廷按皇后名位办理丧事。次年五月，与早先葬于乾陵的高宗李治合葬。",
     "705年传位、当年去世和706年合葬有各自的日期。乾陵碑刻与陵园也提供与本纪不同的线索。",
     {wu:"与高宗合葬",zhong:"在位时办理合葬"},"t208 annals qian",[]),
    ("reburial",706,"神龙二年","文化","李重润与李仙蕙改葬乾陵",
     "李显复位后追赠李重润为懿德太子，追封李仙蕙为永泰公主。随后两人分别改葬于乾陵陪葬区。李重润墓道中保存了阙楼与仪仗的壁画。",
     "追赠、改葬和绘制礼仪图像共同改变了两人的身后待遇。墓葬的等级可和生前官号分别核对。",
     {zhong:"追赠其子女并命改葬",run:"以懿德太子之号改葬",yong:"追封公主后改葬"},"sons wall archaeology v235_epitaph", [wall, "v235_obj_yongtai_lines"]),
    ("five",706,"神龙二年六月以后","政治","神龙五王削爵贬徙",
     "张柬之、崔玄暐、敬晖、桓彦范、袁恕己先后离开朝廷。六月五人削爵贬为州司马，后来再遭远徙。编年书记录武三思参与推动追究与其后处置。",
     "复位功臣的封爵、出任刺史、削爵和远徙有不同时间。案中对证据和是否重新审理也有不同意见。",
     {zhong:"在位时先后处置五王",jian:"五位被贬者之一"},"t208 annals jian",[]),
    ("heir",706,"神龙二年七月","政治","中宗立卫王李重俊为皇太子",
     "中宗将卫王李重俊立为太子。《旧唐书》载其为第三子。东宫随之配置宾客、庶子等官，姚珽曾担任左庶子并多次进谏。",
     "东宫官员有辅导和规谏的职责。李重润则在此前已经去世，太子称号来自追赠。",
     {zhong:"立李重俊为皇太子",jun:"由卫王受立为太子"},"t208 annals sons",[]),
    ("capital",706,"神龙二年十月","政治","中宗由东都返回长安",
     "中宗从东都洛阳启程，十月抵达京师长安，此前已命李怀远担任东都留守。",
     "皇帝驻地改变也牵动留守、粮食供应和官员往来。中宗朝此后仍在两京之间转运粮食。",
     {zhong:"由东都还长安"},"annals t208 t209",[]),
    ("ming",706,"神龙二年十二月","军事","默啜进攻鸣沙，唐军失利",
     "突厥默啜军攻灵州鸣沙，沙吒忠义领军应对而失利。随后战事延至原州、会州一带，史书记有陇右牧马被掠。",
     "《旧唐书》与《资治通鉴》给出的唐军损失数字差异很大。可核对战事走向与处分经过。",
     {zhong:"在位时发生鸣沙之败",mo:"领突厥军进入鸣沙"},"t208 annals",[]),
    ("betrothal",707,"神龙三年四月","政治","中宗封金城公主，许婚吐蕃赞普",
     "在吐蕃请婚之后，中宗以所养的李守礼之女为金城公主，许婚赞普。此时尚未启程，正式迎送在数年后。",
     "《旧唐书》本纪与吐蕃传所载内容各有重点。707年的许婚、709年的迎亲使团和710年送行可相互核对。",
     {zhong:"封养女为公主并许婚",jc:"受封并许婚",shouli:"金城公主生父"},"annals tibet sons",[]),
    ("relief",707,"神龙三年夏","社会","山东、河北旱饥疾疫，朝廷遣使赈恤",
     "《旧唐书》记山东、河北二十余州遭旱，有饥荒和疾疫，朝廷派使者赈恤。这里的山东是当时的区域称法。",
     "史书留下受灾范围和救济命令，地方发放的物资总量与哪些人户得到救济，仍需要更细的文书。",
     {zhong:"在位时派使者赈恤"},"annals",[]),
    ("coup",707,"神龙三年七月","政治","太子李重俊起兵失败",
     "李重俊与李多祚等起兵，武三思及子武崇训被杀。中宗和韦皇后等移至玄武门楼，参与起兵的部分宿卫随后倒戈。李重俊出奔，途中被杀。",
     "当年九月才改元景龙。同一年的七月事仍可系神龙三年。睿宗后来恢复李重俊太子名位。",
     {jun:"以皇太子身份起兵",zhong:"在宫变中出面召谕宿卫",wei:"同中宗登玄武门楼",waner:"史书记她也被搜求"},"annals t208 sons",[]),
    ("forts",708,"景龙二年三月","军事","张仁愿在黄河沿线筑三受降城",
     "朔方道大总管张仁愿建议在黄河北岸筑城。唐休璟担心耗费人力和长期驻守困难，中宗采用了张仁愿的意见。东、中、西三城此后在沿河防务中使用。",
     "营建、驻军与后续迁改分属不同阶段。史书概述防务成效的数字需要结合其成书和叙述目的理解。",
     {zhong:"采纳筑城建议",mo:"其军西进是奏议所据时势"},"annals t209",[]),
    ("academy",708,"景龙二年四月","文化","修文馆增置大、直学士",
     "中宗朝修文馆增置大学士八员、直学士十二员。国史所列具体名额，有助于把宫廷文会放到有官职和任命的制度中理解。",
     "馆职、奉诏作诗和作为后妃参与制诰各有规则。宫廷诗文活动也可从制书、传记与存世作品交叉阅读。",
     {zhong:"在位时增置修文馆学士"},"annals t209 later",[]),
    ("appointments",708,"景龙二年","政治","朝廷出现绕过常程的斜封授官",
     "景龙年间，部分授官文书不经中书、门下的常规程序而直接发给主管机关，史称斜封。吏部官员李朝隐曾拒绝承认一批这类任命。",
     "员外官涉及额外官职，斜封涉及授官程序，两者可能相遇，却各指不同问题。旧史批评也要联系当时的铨选制度。",
     {zhong:"在位时有斜封授官"},"annals t208 t209",[]),
    ("sog",708,"景龙二年十一月","军事","娑葛立号，安西与突骑施冲突",
     "突骑施首领娑葛与旧将阙啜忠节发生争端，朝廷内部对是否支持忠节也有分歧。郭元振上疏反对引吐蕃介入。随后唐使被杀，唐军与娑葛的部众交兵。",
     "冲突涉及突骑施内部继承、安西驻军和朝廷意见分歧。郭元振的奏疏反映边将对安排的判断。",
     {zhong:"在位时处理安西边务",guo:"上疏反对引吐蕃助忠节"},"t209 annals guo",[]),
    ("rites",709,"景龙三年十一月","文化","中宗祭南郊，韦皇后任亚献",
     "南郊大礼前，祝钦明等主张皇后参加献祭，唐绍、蒋钦绪按经义提出异议。中宗采用韦巨源拟定的安排，由韦皇后担任亚献。",
     "礼官争的是谁可在祭天地时担任何位。保留反对意见，有助于读清结果怎样经过经义争辩和皇帝裁定。",
     {zhong:"祭南郊并裁定礼仪",wei:"在南郊礼任亚献"},"t209 wei annals",[]),
    ("fiefs",709,"景龙三年十一月","经济","宋务光上疏论实封征收",
     "宋务光巡察河南道时上疏，指出部分封户承担较重，滑州等地出现人户逃散。他建议分散封户，并把相关征收并入常规租庸输纳，中宗未采纳。",
     "实封牵涉封户的赋税收入。奏疏列的是巡察官员见到的问题和建议，可与朝廷诏令互读。",
     {zhong:"未采纳改征建议",taiping:"所受食封为奏疏论及"},"t209",[]),
    ("grain",709,"景龙三年","经济","关中饥荒，从山东、江淮输粮入京",
     "关中收成困难，粮价上涨。唐廷从山东、江淮调运谷物供应长安，编年书记运粮役牛损失严重。部分朝臣建议改驻东都，未获采用。",
     "调粮牵动产地、运输与京师消费。旧史给出的米价与役牛损失是特定灾年的记录。",
     {zhong:"在位时调粮并维持驻跸长安",wei:"编年书载其不愿东迁"},"t209",[]),
    ("escort",709,"景龙三年十一月","政治","吐蕃派使团迎金城公主",
     "吐蕃遣大臣率使团前往唐朝迎亲。《旧唐书》吐蕃传记中宗在苑内球场宴使，并安排双方人员参加打球。",
     "使者到达先于公主启程。球场宴会是这次接待的一环，婚期仍须看次年送行诏书。",
     {zhong:"宴请来迎的吐蕃使者",jc:"使团为迎其入吐蕃而来"},"t209 tibet",[]),
    ("wedding",710,"景龙四年正月","政治","金城公主入吐蕃",
     "中宗送金城公主至始平县，命杨矩继续护送。朝廷改始平为金城县，并给本地居民一年给复。《旧唐书》记公主到达吐蕃后另有居处。",
     "始平送别、正式护送与公主抵达属于行程中的不同节点。婚姻开启交往渠道，唐与吐蕃仍有后续边地争议。",
     {zhong:"亲送公主至始平",jc:"离唐前往吐蕃"},"annals tibet t209",[]),
]

events = index("events")
ids = {"coup":"v43t_chongjun","wedding":"v43t_jincheng"}
for key, year, date, category, title, body, impact, roles, keys, linked in rows:
    eid = ids.setdefault(key, f"v236_{key}")
    put("events", events, eid, sortYear=year, year=f"{date}（{year}）", title=title,
        body=body, impact=impact, kind="历史事件", category=category, people=list(roles),
        peopleRoles=roles, sources=evidence(keys), objects=linked)

objects = index("objects")
put("objects", objects, wall, title="懿德太子墓阙楼图（之二）", subtitle="从三出阙读乾陵陪葬墓的礼仪等级",
    people=[run, zhong], sources=evidence("wall sons"), dynasties=["tang"], symbol="building.columns",
    body="先辨三重楼阙\n\n画中的主阙与两座子阙高低递降，形成三出阙。顺着城墙还可以辨认角楼和外凸的墙体。画工以赭色铺出墙与台基，又在屋顶、构件等处用其他颜色区分。\n\n再看所在位置\n\n这幅壁画出于懿德太子墓墓道。两侧绘有相应的阙楼。把它放回墓道空间，可以理解入墓者如何经过一组模拟宫城出入的图像。\n\n追赠与改葬之间\n\n李重润生前曾是皇太孙和邵王，去世后才获赠皇太子。陕历博将画中三出阙与改葬时的高规格礼遇相联系。画面能展示葬礼如何表现等级，墓主生前持有何种封号则须核对史书。",
    note="此条对应陕西历史博物馆所藏唐阙楼图（之二）。壁画出土于墓道，所画楼阙的具体原型尚无法仅凭壁画锁定。")
objects[rubbing]["sources"] = unique(evidence("epitaph later") + objects[rubbing]["sources"])
objects[rubbing]["note"] = "志面列家世、册封和卒葬年月，也记太平公主遣使吊祭。祭文、墓志和正史各有立场。"
objects[rubbing]["subtitle"] = "对读册封、卒葬与太平公主吊祭"
objects[rubbing]["body"] = (
    "先辨昭容与婕妤\n\n墓志记神龙元年册为昭容，也记请求降为婕妤。志盖和志文可各自读出身份称呼。后妃封号有变动，使用不同称谓时须注明所据材料和时间。\n\n墓志怎样叙述争执\n\n志文把墓主写成劝谏者，记她反对韦皇后与安乐公主的储位图谋。旧史则从制诰、宫廷往来和政变叙述其经历。正史与葬文措辞不同，不能凭其中一处断定她始终属于某一方。\n\n葬礼是谁参与的\n\n墓志还记太平公主遣使吊祭，并有具体葬期。这可与710年的政治变动并读。吊祭说明死后的礼仪往来，生前关系仍应逐事考察。"
)

chapters = {
    run: [
        ("在东宫出生的皇孙","李重润生在高宗朝，本名重照，父亲李显当时在东宫。高宗为孙辈设置皇太孙府，并为其配置官属。这发生在李显首次即位之前。史传还记重照后来因避讳改名，前后两个名字分别出现在不同阶段的材料中。","sons annals","@v231_zhe", [zhong, wei]),
        ("皇太孙府随父亲失位撤销","684年，李显被废为庐陵王。列传把皇太孙府废罢与李显被迁联系在一起。府的设置让孙辈拥有官属，废罢也意味着这些制度安排不能脱离父辈政治身份长期维持。武周时期他后来获封邵王，属于另一段封爵经历。","sons annals","@v43t_zhongzong_deposed @v43t_heir_return",[zhong, wu]),
        ("大足元年的宫廷案件","701年，李重润、李仙蕙与武延基先后死去。史书把此事同三人议论张易之兄弟联系。不同材料对处置方式有差异，墓志又各有葬礼用语。可以确认三人的关系和年份，三人各自遭遇的细节不能简单用孤立的一句概括。","sons t207 v235_epitaph","@v235_yongtai",[yong, wu]),
        ("追赠名号与乾陵改葬","李显在705年复位，追赠儿子为皇太子，谥懿德。神龙二年改葬乾陵陪葬区。生前皇太孙、后来的邵王与追赠太子是三种名位。改葬时用的称号写进了墓葬礼仪，读这些遗物要先知道当时已经过了数年。","sons wall archaeology","@v235_enthrone reburial",[zhong, yong]),
        ("墓道里为什么画楼阙","两侧墓道壁画画出楼阙、城墙和仪仗。游客可由陕历博藏品页辨认细节，主阙外还有两座较低的子阙。博物馆将这种三出阙与墓葬的高规格礼遇联系。图像描绘的是仪礼空间，若要落实成某一座真实宫门，还需要其他证据。","wall archaeology","reburial",[yong]),
        ("同一片陵园的不同材料","李仙蕙的资料可以读墓志与石椁仕女线刻拓片。李重润墓则可看阙楼等壁画。乾陵正陵还有高宗与武则天的合葬记载。读一家人的改葬时，可以分别留意墓道场景、石刻文字、称号和墓葬位置如何互补。","wall sons v235_epitaph qian","reburial wuburial",[yong, wu]),
    ],
    jun: [
        ("中宗第三子由郡王进封","《旧唐书》把李重俊列为李显第三子，记他在武周封义兴郡王，后在中宗朝进封卫王。史书明确他非韦皇后所生，具体生母未见可核实的记载。身世、封号和生母是不同层面，不能由史籍未具名推定其出身细节。","sons annals","heir",[zhong, wei]),
        ("神龙二年进入东宫","706年，李重俊以卫王身份受立为皇太子。《旧唐书》列东宫宾客与庶子人选。宾客武崇训是武三思之子，也是安乐公主的丈夫。左庶子姚珽曾进谏，传记也记另一位庶子以经传文章规劝他，反映东宫辅导有不同途径。","sons annals t208","heir",[zhong]),
        ("宫廷亲疏与储位争议","列传记武崇训和安乐公主轻慢李重俊，有人建议公主求为皇太女。《通鉴》另记朝臣围绕储位建言。此类材料提供冲突的线索，太女之议没有变成公开任命。读储位要把请托、奏议、正式册立放在各自的位置。","sons t208","heir coup",[wei, zhong]),
        ("七月起兵与宿卫倒戈","707年七月，李重俊与李多祚等起兵，武三思父子被杀。他们进逼宫城后，中宗出面召谕，部分宿卫倒戈。李重俊离开宫城后被部下杀死。史书按宿卫、宫廷和东宫各方记行动，太子的身份并未让出兵得到统一支持。","sons annals t208","coup",[zhong, wei, waner]),
        ("起兵失败以后的审理","太子败亡后，守门者、东宫人员和被指牵连的大臣面临不同处置。《通鉴》记有人要求进一步追究守门官，法司有官员主张停止翻案。相王和太平公主也曾被指涉案，史书另载其后没有追究的经过。","t208 sons","coup",[zhong, taiping]),
        ("睿宗朝追赠节湣太子","中宗在位时，李重俊死于起兵失败。睿宗即位后以诏书追赠他为皇太子，谥节湣，并陪葬中宗定陵。宁嘉勖也因事后为太子收殓而获得追赠。比较两朝诏书的名位和评价，可以看到政局改变以后国家如何重新处理死者的礼仪身份。","sons annals","coup",[zhong, "t_ruizong"]),
    ],
    jc: [
        ("生父李守礼，养父唐中宗","金城公主出自章怀太子李贤一支。父亲李守礼在武周封嗣雍王。《旧唐书》吐蕃传记中宗养其女，封号来自许婚时的任命。婚诏用皇帝女儿的措辞表达亲近，列传补足她的生父和此前受养的关系，二者可互相核对。","sons tibet annals","betrothal",[shouli, zhong, xian]),
        ("许婚在实际启程之前","吐蕃赞普去世后，其幼子继位。吐蕃传载新赞普的祖母遣大臣为孙请婚。707年中宗封李守礼之女为金城公主，许嫁赞普。《旧唐书》在不同篇目分别记请婚缘由和君主颁命，从许婚到亲自送别还有数年。","annals tibet","betrothal",[zhong, shouli]),
        ("使团到长安以后","709年冬，吐蕃派人来迎。中宗在苑中的球场宴请使者，传记还记唐方驸马与吐蕃来使同场打球。政治交涉也有接待活动，宫廷如何安排宴会可从传记读出。使团抵达长安和公主正式离唐各有纪年。","tibet t209","escort",[zhong]),
        ("中宗送到始平县","710年正月，李显亲自送金城公主至始平，命杨矩护送。史书记席间命群臣赋诗，并记给本县百姓一年给复、改县名等安排。送行地在关中，吐蕃境内的受礼与居住又是行程的下一段，不能把始平当成婚礼终点。","tibet t209 annals","wedding",[zhong]),
        ("婚后仍有边界交涉","到吐蕃后，赞普为公主另筑居城。几年间的争端又涉及河西九曲，杨矩后来以地方官身份处理相关请求。送亲使的差遣与后来的地方行政是不同职务。公主的婚姻构成交涉条件，军队与边将的动向仍随局势变化。","tibet","wedding",[zhong]),
        ("使者带来了公主的求书请求","后来唐蕃使节继续来往，吐蕃使者曾代金城公主请求《毛诗》《礼记》《左传》《文选》。《旧唐书》记玄宗命秘府抄写，也保留了唐官员反对的理由。这是和亲之后的文化往来，有当时的诏命可核对，是否影响具体读者还需其他材料。请书、抄书和书在吐蕃的传播各有时间。","tibet","wedding",[zhong, "t_xuanzong"]),
    ],
    shouli: [
        ("章怀太子李贤之子","李守礼本名光仁，是章怀太子李贤的儿子。李贤在高宗晚年由皇太子被废，后来死于巴州。父子关系在《旧唐书》中与武周时期获封嗣雍王的记载相连。理清这一支，可分辨金城公主与中宗的宗室关系。","sons","betrothal",[xian, jc]),
        ("武周时长期留在宫中","李贤被废后，李守礼仍留在宫内。据列传，他与睿宗的儿子们同处宫中十余年，698年李旦改封相王后，几人才得居外邸。受封王爵、得以出居和是否掌理政事在制度上各有意义，并非一次决定的结果。","sons annals","@v43t_heir_return",[xian, wu, "t_ruizong"]),
        ("李显复位后任光禄卿","中宗复位后，李守礼获授光禄卿同正员。列传先后记他的王爵、京官和后来的地方差遣。某项任命写有职名或品秩，不能直接推出他在任上执行了哪些事务。需要把本纪的任命同传记对职务的描述并读。","sons annals","@v235_enthrone",[zhong]),
        ("女儿被封为金城公主","707年，李守礼之女受封为金城公主，许婚吐蕃赞普。她在中宗宫中受养，仍可用史书核对生父。皇室收养与正式公主封号使双方婚姻成为国事。记在实录里的授封没有给出她从李守礼家到宫中受养的确切年月。","sons tibet annals","betrothal wedding",[jc, zhong]),
        ("邠王与地方职任","李守礼后来进封邠王，睿宗朝兼幽州刺史。至开元初任过多州刺史。《旧唐书》同时交代，诸王出任地方官时有王府长史、州佐料理实际事务。把地方职位同配备僚属并读，可以知道一纸任命背后的分工。","sons","wedding",["t_ruizong", "t_xuanzong"]),
        ("从支系看中宗朝的关系","李守礼一支同武周时期几位受约束的宗室有共同经历。中宗再即位后，原先的宫中生活变成出任官职与新的姻亲安排。列传还保存他在玄宗朝追述早年遭遇的故事，那是当事人的回顾，不能当成年年都有记载的现场档案。这个故事是在诸王内宴中讲出的。","sons tibet","@v235_enthrone betrothal",[xian, zhong, jc]),
    ],
    waner: [
        ("昭容与婕妤的称谓","墓志记神龙元年册为昭容，并记其后请求退为婕妤。朝廷史书也用过不同称号。对读时先确定材料所说时间，再看名位和制诰等差遣，避免误把后妃称号变化当成两个不同的人。","epitaph later wei","duties coup", [zhong, wei]),
        ("墓志如何叙述宫廷争执","墓志突出她反对韦氏母女储位图谋和太平公主参与吊祭。史书则还把她写在韦氏建言与707年冲突当中。葬文有纪念墓主的目的，史家也各有取舍。这些材料可用来查证任命、葬期和传世说法的差异。","epitaph t208 later","coup academy",[wei, taiping]),
    ],
    wei: [
        ("丁役年龄与丧服奏议","韦皇后在神龙初上表，提出二十三岁成丁、五十九岁免役，也提出士庶为被父休弃的生母服丧三年。中宗准许。《通鉴》把上官婕妤列入建言经过。调整役龄涉及州县登记，改服丧规则涉及家庭礼仪，两项制度各有效力范围。","wei t208","duties",[waner, zhong]),
        ("祭南郊时担任亚献","709年南郊礼，韦皇后随祭并任亚献。祝钦明、唐绍等人对所据经义有不同理解，仪注后来由韦巨源拟定。礼典中的实际位次有史书可核，也不能概括韦后在内廷的所有作用。","t209 wei annals","rites",[zhong]),
    ],
    zhong: [
        ("两京驻跸和京师的粮食","706年李显从东都回长安，安排官员留守。709年关中缺粮，唐廷从外地调谷入京，部分朝臣再建议回东都。一次迁驻有官员交接，持续供粮又牵涉多个地区的物资和人力。","annals t208 t209","capital grain fiefs",[wei]),
        ("封金城公主并亲送始平","中宗把所养的李守礼之女封为金城公主。许婚在707年，吐蕃迎亲使团到来在709年，710年中宗才送她到始平。唐蕃传记还记当地改名及给复，将宫廷送行与沿途县的行政变化相联。","tibet t209 annals","betrothal escort wedding",[jc, shouli]),
    ],
    guo: [
        ("从凉州转到安西争端","中宗在位时，突骑施娑葛和阙啜忠节起争端。郭元振的上疏反对按忠节一方的建议把吐蕃军引入四镇问题。建言反映他的边地判断。《通鉴》记宗楚客等人所议与之不同，稍后使者被杀，战争扩大。","t209 annals guo","sog",[zhong]),
    ],
}

articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v236_" not in part["id"]]
    for number, (title, body, keys, related, figures) in enumerate(parts, 1):
        links = [event[1:] if event.startswith("@") else ids[event] for event in related.split()]
        article["sections"].append(dict(id=f"{pid}_v236_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=links, sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "中宗复位前后"
associations = [
    (zhong,run,"追赠为懿德太子的长子","复位后追赠他的父亲","李重润生前封邵王，去世后才获赠太子。","sons wall"),
    (zhong,jun,"立为太子的第三子","下诏立其为太子的父亲","李重俊神龙二年受立，次年起兵失败。","sons annals"),
    (zhong,jc,"许婚吐蕃的养女","封之为金城公主的养父","《旧唐书》称中宗养李守礼之女。","tibet annals"),
    (zhong,shouli,"金城公主的生父","封女儿为金城公主的皇帝","中宗养李守礼之女，后封公主。","sons tibet annals"),
    (zhong,guo,"在安西争端中建言的边将","在位时处理突骑施交涉的皇帝","郭元振对是否借吐蕃兵有明确意见。","guo t209"),
    (zhong,mo,"神龙年间交兵的突厥可汗","鸣沙战事发生时的唐朝皇帝","鸣沙之败后战事延至原州、会州一带。","t208 annals"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)
for child, parent, kind, keys, note in [
    (run,zhong,"father","sons wall","《旧唐书》列为中宗长子。"),
    (run,wei,"mother","sons wei wall","李重润为韦皇后所生。"),
    (jun,zhong,"father","sons annals","《旧唐书》列为中宗第三子。"),
    (shouli,xian,"father","sons","李守礼为章怀太子李贤之子。"),
    (jc,shouli,"father","tibet annals","亲生父亲为李守礼，中宗收养见于吐蕃传。"),
]:
    if not any((row["from"], row["to"], row["kind"]) == (child, parent, kind) for row in data["familyLinks"]):
        data["familyLinks"].append({"from":child,"to":parent,"kind":kind,"sources":evidence(keys),"note":note})

context = index("reignContexts", "person")[zhong]
context["events"] = unique(context["events"] + list(ids.values()))
context["people"] = unique(context["people"] + [run, jun, jc, shouli, guo, mo])
context["sources"] = unique(context["sources"] + evidence("t208 t209 sons tibet wall epitaph"))

profile = index("dynastyProfiles")["tang"]
section_id = "tang-zhongzong"
sections = [row for row in profile["sections"] if row["id"] != section_id]
position = next(i for i, row in enumerate(sections) if row["id"] == "tang-wuzhou") + 1
sections.insert(position, dict(id=section_id, title="复唐之后的两京、储位与边务",
    text="中宗复位后先在洛阳，706年回到长安。朝廷追赠李重润，又另立李重俊。神龙五王遭贬、东宫起兵、员外官增设和斜封授官，分别牵动功臣、继承人和铨选制度。员外官是超出编制的官，斜封授官则绕过中书、门下的常程，史书对两种做法分别有记载。\n\n朝廷同时要应对关中缺粮、封户承担的征收及多处边务。北方有三受降城，安西曾与突骑施交战，吐蕃关系还有从许婚、迎亲到送金城公主的数年过程。\n\n乾陵的陪葬墓提供了另一条阅读线索。中宗复位后追赠李重润与李仙蕙，两人先后移葬。墓道的阙楼壁画与石椁上的仕女线刻各有位置与用途，从中可看到皇室如何用墓葬礼仪表达新授的名位。",
    sources=evidence("annals t208 t209 tibet sons wall v235_epitaph")))
profile["sections"] = sections
profile["sources"] = unique(profile["sources"] + sections[position]["sources"])
data["version"] = 210
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
