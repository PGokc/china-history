#!/usr/bin/env python3
"""Connect Kaiyuan appointments, frontier diplomacy and staged grain transport."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (215, 216)


def index(key, field="id"):
    return {row[field]: row for row in data[key]}


def put(key, identifier, **fields):
    records = tables[key]
    if identifier not in records:
        records[identifier] = {"person" if key == "articles" else "id": identifier}
        data[key].append(records[identifier])
    records[identifier].update(fields)


def unique(items):
    return list(dict.fromkeys(items))


tables = {key: index(key) for key in ("sources", "people", "events", "objects", "dynastyProfiles")}
tables["articles"] = index("articles", "person")
refs = dict(t213="v241_t213", ministers="v241_ministers", xuan="v43t_jts8",
            xiao="v241_xiao", zhang="v43t_jts99",
            cellar="v120_nmc_hanjia")
for key, title, url, note in [
    ("t214", "《资治通鉴》卷二百一十四", "https://zh.wikisource.org/wiki/資治通鑑/卷214",
     "载秦州地震、钱法议论、置转运仓及开元二十二年的人事变化。"),
    ("transport", "《旧唐书》卷四十九·食货志下",
     "https://zh.wikisource.org/wiki/舊唐書/卷49", "记裴耀卿早年转运奏议、河阴和三门一带的置仓及转输。"),
    ("tibet", "《旧唐书》卷一百九十六上·吐蕃传",
     "https://zh.wikisource.org/wiki/舊唐書/卷196上",
     "记唐蕃使节、请书争论和李佺于赤岭分界立碑。"),
    ("pei", "《旧唐书》卷八十四·裴光庭传",
     "https://www.shidianguji.com/zh/book/SK0723/chapter/1kf9v3g4yob3m",
     "载裴光庭的履历、循资格制度，以及他去世后的议谥。"),
    ("selection", "中央研究院史语所｜《唐代的文官考课制度》",
     "https://www11.ihp.sinica.edu.tw/storage/w2_file/3500ZcrwIwe.pdf#page=29",
     "讨论考课、官资、选限与循资格之间的关系。"),
    ("rubbing", "中国国家博物馆｜含嘉仓铭砖拓片",
     "https://www.chnmuseum.cn/zp/zpml/gjwxbt/202203/t20220301_253941.shtml",
     "展示铭砖拓片并说明铭文记录的粮食品种、来处、数量和窖位等信息。"),
    ("mural", "陕西历史博物馆｜唐韩休墓壁画考古发掘与保护展",
     "https://www.sxhm.com/Temporary/detail/17861.html",
     "介绍壁画在墓室的位置、题材和考古保护过程。"),
    ("conservation", "陕西历史博物馆｜唐韩休墓壁画保护修复项目",
     "https://www.sxhm.com/detail/1135.html",
     "说明墓主辨认、乐舞图等大幅壁画的整体搬迁与保护。"),
    ("ritual", "《大唐开元礼》四库本提要",
     "https://www.shidianguji.com/zh/book/SK1157/chapter/1lln6ldwc0755",
     "说明文本的卷数和修纂经过，并可进入各卷查看仪节。"),
]:
    refs[key] = f"v242_{key}"
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


xuan, xiao, princess = "t_xuanzong", "t_xiaosong", "t_jincheng_princess"
yao, guang, han = "t_peiyaoqing", "t_peiguangting", "t_hanxiu"
jiuling, shougui = "t_zhangjiuling", "t_zhangshougui"
granary, music, rituals = "v242_obj_hanjia", "v242_obj_hanxiu", "v242_obj_ritual"

for pid, name, call, summary, note, keys in [
    (yao, "裴耀卿", "主持分段转运漕粮的开元宰相",
     "曾任长安令、济州刺史、户部侍郎与京兆尹。关中久雨谷贵时提出沿河置仓、分段运输，后任宰相兼领转运。",
     "漕粮统计在《旧唐书》与《通鉴》中单位写法有异，均为史籍记账口径。", "ministers t213 t214"),
    (guang, "裴光庭", "制定循资格的吏部尚书",
     "729年入相，次年兼吏部尚书并推行循资格。选官更依官资、候选时间和任职等级，引发关于公平与用人的争论。",
     "父裴行俭亦曾主管铨选，父子的办法有传承，也有调整。", "pei t213 selection"),
    (han, "韩休", "由两京间的州政进入中枢",
     "曾为虢州刺史，就当地马草负担与张说争论。733年短期入相，继裴光庭参与议政，屡与荐举自己的萧嵩意见不同。",
     "与妻柳氏合葬，墓志及墓室壁画经考古发掘和保护。", "ministers t213 mural conservation"),
]:
    put("people", pid, name=name, call=call, summary=summary, note=note,
        parent=None, kind="人物", dynasty="tang", era="唐玄宗开元年间",
        temple="", reign="", sources=evidence(keys))

rows = [
    ("selection", 730, "十八年四月", "政治", "裴光庭主持吏部铨选，实行循资格",
     "裴光庭兼吏部尚书后，按官资规定候选时限，到期再铨注，通常依等级迁转。他还令部分流外任用经过门下审查。",
     "候选者有了较明确的等候次序，超资擢用的空间随之缩小。宋璟提出反对意见，制度也影响官员对资历与才行的取舍。",
     {xuan:"任裴光庭兼吏部尚书",guang:"奏行循资格","t_songjing":"反对循资格"}, "t213 pei selection", []),
    ("khitan_shift", 730, "十八年五月", "军事", "可突干杀李邵固，率众转向突厥",
     "可突干杀契丹王李邵固，带领其部众并胁迫部分奚众归附突厥。奚王李鲁苏等人奔唐，朝廷派幽州方面出兵，并在数道募兵。",
     "契丹与奚各部的立场并不一致。后续数次作战仍须指明参与者，不能把一方政变当作所有部众同时改变立场。",
     {xuan:"令幽州出兵、诸道募兵"}, "t213", []),
    ("luo", 730, "十八年六月", "社会", "洛水泛滥，东都沿河人家受淹",
     "《资治通鉴》记洛水溢出，水淹东都千余家。受灾记载紧接在当年六月的朝廷政务之后。",
     "这是史书记下的受淹户数，不能直接换算成死亡人数。次年另有疏浚禁苑水道的记录，工程成因仍须分别核对。",
     {xuan:"在位时东都遭洛水泛滥"}, "t213", []),
    ("envoy", 730, "十八年秋冬", "政治", "皇甫惟明奉使吐蕃，两方恢复通使",
     "吐蕃求和后，忠王属官皇甫惟明陈述持续战争给河西、陇右带来的耗费。玄宗遣他与张元方往访金城公主。吐蕃随后遣大臣随唐使入朝。",
     "恢复通使使双方重开交涉。其后的赤岭互市、请立界碑和遣使立碑分别见于不同年份。",
     {xuan:"遣使赴吐蕃",princess:"唐使奉命往访"}, "t213 tibet", []),
    ("early_plan", 730, "十八年", "经济", "裴耀卿早议江南租粮交接与沿河设仓",
     "宣州刺史裴耀卿上陈江南租粮运送中的困难，建议在不同水路的交接处设仓，由近段船运接续。水势不通时先存粮，通畅再发运。",
     "这道奏议在关中谷贵之前。食货志说玄宗当时没有推行，后来再问漕运时才有置仓与改运的安排。",
     {xuan:"在位时收到转运奏议",yao:"提出沿流设仓接续转运"}, "transport", []),
    ("horse_office", 731, "十九年正月", "政治", "王毛仲遭贬，禁军多名将领同时外调",
     "玄宗下制贬掌内外闲厩与监牧的王毛仲，多名与其往来密切的禁军将领同时遭贬。王毛仲途中又被追赐死。",
     "这一任免波及禁军与宫廷近臣。《通鉴》随后记高力士更受信任，书中所载私人对话可与正式处分区别阅读。",
     {xuan:"下制贬王毛仲"}, "t213 xuan", []),
    ("books", 731, "十九年正月", "文化", "金城公主求书，唐廷议定赠送经籍",
     "吐蕃使者转达金城公主求书。于休烈主张不要交付可能被用来谋略的典籍；裴光庭等认为经籍可传播礼义，玄宗同意赠书。",
     "编年史与正史列传对请求书目的记载有出入。可确定的是求书引发了公开奏议，朝廷最终同意赠书。",
     {xuan:"同意赠书",princess:"经使者转达求书",guang:"参与中枢议论"}, "t213 tibet pei", []),
    ("market", 731, "十九年九月", "经济", "吐蕃请在赤岭互市，唐廷准许",
     "吐蕃遣大臣入见，提出在赤岭设互市，唐廷同意。赤岭处于唐蕃交往所经地带，后又成为双方议界地点。",
     "获准互市能证明地点进入交涉，具体市日、每次所交易品类与规模并未在这道记载中逐项列明。",
     {xuan:"批准赤岭互市",princess:"与同期唐蕃往来相关"}, "t213 tibet", []),
    ("khitan", 732, "二十年三月", "军事", "信安王李祎会诸军出击奚、契丹",
     "信安王李祎与裴耀卿、赵含章分道进军。赵含章在白山遭到挫败，平卢将领乌承玼出兵接应，各路随后取得战果。",
     "统帅的战报与各路军队经历有不同层次。这次进军之后，可突干一方仍在，733年唐军又在都山受挫。",
     {xuan:"命信安王领军",yao:"奉命任副总管"}, "t213 ministers", []),
    ("silk", 732, "二十年六月", "经济", "裴耀卿到奚部按功分发绢帛",
     "唐廷令裴耀卿将绢帛分给立功的奚部官员。列传记载他提前动身，分路发放，以减轻大宗财帛在边地转送的阻碍。",
     "分赏是战后的政治安排，也是具体的物资运输。史书记发运总额，未保存所有受赐者的分领账簿。",
     {xuan:"命按功分赐",yao:"办理运输及分发"}, "t213 ministers", []),
    ("rite", 732, "二十年九月", "文化", "《大唐开元礼》修成奏进",
     "张说曾奉命与学士刊定五礼。张说去世后由萧嵩接续，起居舍人王仲丘等参订仪节，书成后奏进。",
     "传世本按吉、宾、军、嘉、凶等仪礼编排。典章规定了官府认定的程序，地方实践还要结合各自记录。",
     {xuan:"在位时定新礼",xiao:"接续修纂","t_zhangshuo":"先奉命刊定五礼"}, "t213 xiao ritual", [rituals]),
    ("dengzhou", 732, "二十年九月", "军事", "渤海将领张文休渡海攻登州",
     "渤海王大武艺遣张文休率兵渡海攻登州，刺史韦俊遇害，唐廷命葛福顺发兵应对。此前黑水设官与大门艺奔唐已引发两方争执。",
     "登州受袭和次年的南北应对各有时序，不能合为一次唐军渡海远征。",
     {xuan:"命葛福顺应对"}, "t213 xuan", []),
    ("bohai", 733, "二十一年正月", "军事", "唐命幽州与新罗方面应对渤海",
     "唐廷遣大门艺往幽州发兵，并派金思兰赴新罗，命发兵攻渤海南境。编年史记雪深、山道阻塞，军队未取战功。",
     "幽州方向、新罗方向和大门艺后来在洛阳遇刺未遂都有各自的记载。战事也受冬季山地交通制约。",
     {xuan:"遣大门艺赴幽州、金思兰使新罗"}, "t213 xuan", []),
    ("border_request", 733, "二十一年二月", "政治", "金城公主请于赤岭立碑明界",
     "金城公主请在赤岭立碑，以表明唐与吐蕃之间的界线，朝廷同意。她通过使节网络参与了具体交涉。",
     "本年是提出并获准的节点；次年《旧唐书》才记李佺赴赤岭分界立碑。",
     {xuan:"同意立碑请求",princess:"提出在赤岭立碑"}, "t213 tibet", []),
    ("han_enter", 733, "二十一年三月", "政治", "裴光庭去世后，韩休入相",
     "裴光庭死后，玄宗命萧嵩荐人。《通鉴》记王丘让贤，萧嵩遂荐韩休。玄宗任韩休为黄门侍郎、同平章事。",
     "裴光庭的治选办法进入议谥争论。韩休与萧嵩随后在朝中多有争执，推荐关系并未消除议政分歧。",
     {xuan:"任韩休同平章事",xiao:"推荐韩休",han:"受任参与议政",guang:"其去世后补任宰辅"}, "t213 ministers pei", []),
    ("dushan", 733, "二十一年闰月", "军事", "唐军在都山作战失利，郭英杰战死",
     "幽州节度使薛楚玉遣副总管郭英杰出兵。可突干联合突厥兵参战，同行的奚众撤走，唐军战败，郭英杰战死。",
     "732年曾有唐军胜报，次年局势仍在改变。编年史叙述的是都山一仗及其人员损失，不能代替更长时期的边情。",
     {xuan:"在位时幽州方面战败"}, "t213", []),
    ("prefer", 733, "二十一年六月", "政治", "诏许吏部择才行临时擢用",
     "朝廷允许吏部临时擢用才业操行突出的人，不再令流外任用一概经过门下。",
     "诏书改变程序，编年史仍记有司多沿用循资格。制度文本和实际办理并不同步。",
     {xuan:"下制调铨选程序",guang:"其先前制定的办法继续影响办理"}, "t213 pei selection", []),
    ("rain", 733, "二十一年秋", "社会", "关中久雨伤稼，京师谷价上涨",
     "关中连日降雨影响秋收，京师谷价上涨。玄宗将赴东都，召京兆尹裴耀卿询问如何赈给与补足关中粮储。",
     "急用粮可以从既有仓储发给，稳定京师供给则需改变转运。裴耀卿奏议把两方面分开讨论。",
     {xuan:"问赈给与关中储粮",yao:"受问并提出粮食调运对策"}, "t213 ministers", []),
    ("proposal", 733, "二十一年秋", "经济", "裴耀卿建议河口置仓、粮船分段转运",
     "裴耀卿提议让江淮来的船在河口卸粮，由官府另雇熟悉河道的船继续运送。在三门两侧各设仓，水势不宜时可先储，必要时经山路转搬。",
     "问题出在江淮船等水、换水路和黄河险段。733年史书详记问策，实际调人设仓可与次年的记录对读。",
     {xuan:"采纳分段运输的建议",yao:"提出河口与三门分设转运仓"}, "t213 t214 ministers transport", [granary]),
    ("cabinet", 733, "二十一年冬", "政治", "萧嵩、韩休罢相，裴耀卿与张九龄入相",
     "萧嵩与韩休议事不合，先后在玄宗面前争论。两人罢知政事后，裴耀卿、张九龄同平章事。",
     "韩休的执政期很短。裴耀卿进入中枢与漕运问策相接，张九龄则由居丧中被起复。",
     {xuan:"调整宰相人选",xiao:"罢知政事",han:"罢知政事",yao:"由京兆尹入相",jiuling:"起复任宰相"}, "t213 ministers xiao zhang", []),
    ("circuits", 733, "二十一年", "政治", "朝廷分十五道，置采访使巡察",
     "朝廷分京畿、都畿及关内、河南等十五道，各置采访使，以规定条目察举地方事务。两京周边与其他道的领使方式有别。",
     "这是监察区划和使职的调整。道的范围、设置的官职与具体军事辖区需要分别辨认。",
     {xuan:"在位时调整巡察区划"}, "t213 xuan", []),
    ("quake", 734, "二十二年二月", "社会", "秦州地震，萧嵩受命赈恤",
     "史书记秦州连震，毁坏公私房屋，居民伤亡。玄宗命左丞相萧嵩前往赈恤。",
     "《通鉴》所载压死人数反映当时报灾规模，缺少完整名册。萧嵩此时已经离开实际宰相班列，仍可奉命办理救灾。",
     {xuan:"命赈秦州",xiao:"受命处理灾后赈恤"}, "t214 xuan", []),
    ("mint", 734, "二十二年三月", "经济", "张九龄请弛铸钱之禁，议后未实行",
     "张九龄提出放宽禁铸。裴耀卿等担心劣钱增加，崔沔谈到铜料与官冶，刘秩指出能出资开炉的多是富家。玄宗听取议论后没有实行。",
     "这场争论涉及流通所需、成色和获利归属。可与729年限制铜、铅、锡交易的诏敕对读。",
     {xuan:"令百官议后停止",jiuling:"提出放宽铸钱限制",yao:"反对开放私铸"}, "t214", []),
    ("warehouses", 734, "二十二年八月", "经济", "河阴与三门转运仓投入新漕运安排",
     "裴耀卿领江淮、河南转运。朝廷在河口输场东西设河阴、柏崖仓，在三门东西设集津、盐仓。江淮粮船到河阴卸粮，再换河船运向东都或继续西行。",
     "《通鉴》写开凿漕渠以避险，《旧唐书·食货志》强调在三门旁开山路以陆运避险。太原仓在陕州；含嘉仓在洛阳，可从铭砖看官仓怎样记入窖粮食。",
     {xuan:"任转运使并设置仓场",yao:"统筹分段转运"}, "t213 t214 ministers transport rubbing cellar", [granary]),
    ("boundary", 734, "二十二年", "政治", "李佺奉使至赤岭，唐蕃分界立碑",
     "《旧唐书·吐蕃传》记玄宗遣将军李佺在赤岭与吐蕃分界立碑。它承接上一年金城公主提出的请求。",
     "赤岭立碑有自身的地点和纪年。拉萨大昭寺前的唐蕃会盟碑对应九世纪的交涉，阅读时应区分。",
     {xuan:"遣李佺赴赤岭",princess:"此前提出立碑请求"}, "tibet t213", []),
    ("khitan_end", 734, "二十二年十二月", "军事", "李过折杀屈烈与可突干，率部降唐",
     "幽州节度使张守珪遣王悔调查契丹请降。王悔说服同可突干争权的李过折，李过折杀契丹王屈烈和可突干，率余众来降。",
     "编年史的简记以张守珪领军记功，详文则交代李过折动手、王悔参与联络。参与者的角色可以分别核对。",
     {xuan:"在位时接受降附",shougui:"遣王悔往来接洽并出师镇抚"}, "t214", []),
    ("poor", 734, "二十二年十二月", "社会", "京城限制行乞，以病坊收养给食",
     "朝廷禁止京城行乞，并设置病坊向相关人群给食。编年史把管束街巷和给食收养放在同一条政令里。",
     "病坊让人看见城市救济与管束同时存在。现有简记不足以回答可入住人数、照护条件或政策落实范围。",
     {xuan:"在位时置病坊"}, "t214", []),
]
for key, year, date, category, title, body, impact, roles, keys, objects in rows:
    put("events", f"v242_{key}", sortYear=year, year=f"开元{date}（{year}）", title=title,
        body=body, impact=impact, kind="历史事件", category=category, people=list(roles),
        peopleRoles=roles, sources=evidence(keys), objects=objects)

put("objects", granary, title="含嘉仓铭砖拓片", subtitle="从一座粮窖读唐代官仓的入库记录",
    body="入窖时写下什么\n\n中国国家博物馆藏有含嘉仓铭砖的拓片。粮食放入窖时，把粮种、来源、数量、时间、窖位等刻在砖上，随粮留在窖内。铭砖可以把一窖粮食和交纳地、储存位置对应起来。\n\n粮如何走到洛阳\n\n含嘉仓位于洛阳，是两京供给体系中的大仓。裴耀卿改革后，江淮粮船可在河阴卸粮，由河船再转运。含嘉仓、河阴仓和陕州太原仓各在不同地点，作用也有区别。\n\n让实物和漕运账目互证\n\n砖铭能说明某批粮怎样登记。史籍所记三年合计运量则来自整体奏报；一方拓片不能代表三年全部入仓的粮食。",
    note="此条目所据为国博的铭砖拓片著录与粮窖考古资料。", people=[yao,xuan],
    sources=evidence("rubbing cellar t214"), dynasties=["tang"], symbol="doc.text")
put("objects", music, title="韩休墓《乐舞图》", subtitle="墓室东壁所绘的舞者与乐队",
    body="原在墓室何处\n\n韩休与柳氏合葬墓经考古发掘，墓志确认了墓主身份。《乐舞图》绘在墓室东壁，可观察舞者和乐队的安排。与墓内的山水、四神等题材并读，更能理解不同壁面承担的表现内容。\n\n怎样读画中乐舞\n\n画面能用来比较乐器形制、队列与人物动作。它是墓室中的绘画，其场景未必对应一次可考的真实宴会。画中人物也没有留下可与名单核验的题记。\n\n如何保护这幅画\n\n陕西历史博物馆的项目资料说明，大幅完整壁画若在原处铲取容易受损，因此《乐舞图》等采用整体打包搬运，再在实验室保护修复。",
    note="可在陕西历史博物馆的专题展览资料中查看图像和保护过程。", people=[han],
    sources=evidence("mural conservation"), dynasties=["tang"], symbol="photo")
put("objects", rituals, title="《大唐开元礼》", subtitle="从祭祀、宾客到丧葬的唐代礼典",
    body="从旧礼到新礼\n\n唐初以来，朝廷曾数次整理礼制。开元年间张说请讨论旧礼所异，后由萧嵩、王仲丘等续修，732年奏进。传世《大唐开元礼》一百五十卷。\n\n五礼怎样读\n\n吉礼包括祭祀，宾礼涉及接待，军礼收录与军政相关的礼仪，嘉礼包括一部分冠婚与朝会仪节，凶礼涉及丧葬。可先读各卷目录，找到仪节的地点、主持人和前后顺序。\n\n礼文和当时的实践\n\n礼典规定应如何办理。泰山封禅、太庙祭祀等实际施行，还可对照本纪、碑铭或所用器物，辨认不同场合的安排。",
    note="所列为传世礼书，可查四库本及篇目。", people=[xuan,xiao,"t_zhangshuo"],
    sources=evidence("ritual t213 xiao"), dynasties=["tang"], symbol="book.closed")

chapters = {
    yao: [
        ("长安征买怎样落到户", "裴耀卿早年任长安县令。当时官府用和市等办法采购，向各户分派。列传记他改从有储备的人家征买，并先给价钱。这个办法处理的是京城官府采购和临时摊派，和多年后通过河船运输租粮的制度应分开理解。", "ministers", "rain", []),
        ("东巡所经的济州怎样供给", "725年玄宗东行，济州在行程上，州境所经道路较长而登记人户不多。裴耀卿以刺史安排沿途所需，列传因此称许他。州郡为车驾供应的人员与物资由地方办理，耕作人口、道路和取给方式影响了可提供的规模。", "ministers", "@v240_fengshan", [xuan]),
        ("丝帛也要经过边地转运", "732年裴耀卿先参与北方军务，随后奉命向立功的奚部官员分发绢帛。《旧唐书》说他提前动身，分路送达。发给不同受赐者需兼顾路线、时日与安全；发运总数和最终到每处的份额是不同账目。", "ministers t213", "khitan silk", [xuan]),
        ("谷价上涨时先用什么粮", "733年关中久雨。列传记裴耀卿先谈将既有储粮分道赈给，再从东都广漕以补关中。皇帝出行也会改变朝廷和随行官员的供给地点。救急使用已有存粮，而增加长期储备取决于每一段是否能发出、接收和暂存。", "ministers t213 transport", "early_plan rain proposal", [xuan]),
        ("江淮船和黄河船在哪里交接", "江淮来的船到河阴卸粮，再用河舟送往洛阳等处，部分粮食经陕州太原仓入渭而达关中。三门附近另设仓场以处理险段，河道条件不合时可以暂存或转搬。对同批粮来说，粮过险段未必需要同一艘船全程陪同。", "t214 transport rubbing", "proposal warehouses", [xuan]),
        ("三年奏报和一块铭砖", "史书记三年共转运七百万，《通鉴》写斛，《旧唐书》列传写石。这是记账口径，不能径行换算现代重量。史书还说节省的运费被建议用作购粮；国博著录的含嘉仓砖铭则能看单批入窖登记。两类材料分别解释供给网络和一笔账怎样落到仓窖。", "t214 ministers rubbing cellar", "warehouses", [xuan]),
    ],
    guang: [
        ("家世与早期差遣", "裴光庭是裴行俭的儿子。列传记他早年任太常丞，后来因与武三思的婚姻关系受牵连。开元初他逐步历任司门、兵部等差遣，办理的日常事务有别于父亲的履历。家世能说明部分仕进条件，任职次序仍要看史书明记。", "pei", "@v241_cabinet", [xuan]),
        ("封禅前怎样讨论留守", "玄宗将赴泰山，张说忧虑京师可能空虚，曾向裴光庭问计。列传记裴光庭不赞成临时大加征发，提出邀突厥大臣赴会，以外交安排配合巡幸。这个建议出现在封禅的筹备阶段，可以同典礼与沿途供给分开看。", "pei", "@v240_fengshan", ["t_zhangshuo"]),
        ("候选年限怎样改变任官", "裴光庭于729年入相，随后兼吏部尚书。循资格按官资规定要经过多少次候选，不得轻易越级。手续统一后，手续本身也成了仕进的门槛。等待较久或希望按级迁转的人，与希望破格擢用的人，承受的变化不同。", "pei t213 selection", "@v241_cabinet selection", [xuan,"t_songjing"]),
        ("经书能否随使节出境", "金城公主请求经籍，朝廷讨论是否给书。于休烈担心典籍中的谋略可被利用；裴光庭等看重礼义的传布，主张应允。史书对请求书目有出入。这次议论能看见吏部官兼入中枢后还要处理外交文书与政策。", "pei t213 tibet", "books", [princess,xuan]),
        ("死后议谥为什么涉及选官", "裴光庭去世后，太常博士孙琬以循资格未能鼓励才行为由提出谥号，裴家申诉。玄宗另赐谥号，史官也对这一改动提出意见。议谥是对政治生涯的评价，能把不同人的批评保留下来，却无法代替具体候选人的任免记录。", "pei t213", "han_enter", [han,xiao]),
        ("诏令改了，手续仍在沿用", "733年诏书让吏部临时擢用才行突出者，也改了流外奏用程序。《通鉴》说有司办事仍常循旧资格。可以先看文书允许的变动，再看执行者采用什么标准。纸面的变通与多数候选人的常规任用，可能持续并行。", "t213 selection pei", "selection prefer", [xuan]),
    ],
    han: [
        ("制举和文书职务", "韩休早年以文章应制举，曾任桃林县丞，后任左补阙。玄宗为太子时亲问时政，列传写韩休参与对策。入中枢后，他还担任中书舍人、礼部侍郎并知制诰。对策、进谏与拟诏各是不同差遣。", "ministers", "han_enter", [xuan]),
        ("两京之间的马草负担", "韩休任虢州刺史时，虢州居两京之间，车驾在长安或洛阳时都常被要求供应厩马草料。韩休请均配诸州，张说认为若免虢州，负担也只是转给别州。这个争论说明纸面上一项供应，落到不同地区会造成不均。", "ministers", "han_enter", ["t_zhangshuo"]),
        ("萧嵩推荐他入相", "733年裴光庭去世，玄宗询问继任人选。编年史记王丘辞让、萧嵩改荐韩休。韩休受任之后多次与萧嵩议事相左。谁向皇帝举荐与入相后谁同意具体奏议，是两个层次。荐举关系没有决定以后的议政立场。", "t213 ministers xiao", "han_enter cabinet", [xiao,guang]),
        ("一名县尉和一名近臣的处分", "列传记玄宗欲将万年县尉李美玉流放岭外，韩休认为受宠的程伯献亦有贪冒问题，不应舍重取轻，坚持同审其责。这段材料体现他如何在个案中提出先后次序。关于各人实际所犯，仍须以列传所存材料为限。", "ministers", "han_enter", [xuan]),
        ("短暂相位后的任免", "韩休与萧嵩数次争论，随后同年离开相位，韩休转工部尚书。史家用玄宗评论他的言行概括君臣关系，官职所载的任免时间则可用来计算执政期间。不能从一个广为流传的对话推知玄宗接纳了所有进谏。", "ministers t213", "cabinet", [xiao,xuan]),
        ("从墓志走向墓室壁画", "韩休与柳氏合葬墓经考古发掘，墓志提供身份线索，墓室东壁还绘有乐舞场景。它补充传记少写的丧葬空间与视觉文化。画中的编制、姿态与乐器可以观察，人物是谁、演的是哪一场不能仅凭画面确定。墓室还绘有山水、四神及日月星象。东壁的乐舞可以和其他壁面一起看，理解画者怎样安排整个墓室。", "mural conservation ministers", "", []),
    ],
    princess: [
        ("恢复通使与交涉求书", "730年玄宗派皇甫惟明、张元方往访金城公主，吐蕃派大臣随同来唐。随后使者转达公主求书。《通鉴》记《毛诗》《春秋》《礼记》，《旧唐书》另写《左传》《文选》等。文献保留了求书的不同书目，也保留了朝官同意和反对的理由。", "t213 tibet", "envoy books", [xuan,guang]),
        ("赤岭从互市地点成为议界地点", "731年吐蕃提出在赤岭设互市，获唐廷同意。733年金城公主再请在此立碑。734年，唐朝遣李佺赴赤岭分界立碑。互市准许、公主请立碑和使者实际赴会可以按三次纪年读，不能拿九世纪拉萨会盟碑去替代这一处记载。", "t213 tibet", "market border_request boundary", [xuan]),
    ],
    xuan: [
        ("从关中谷贵到河口换船", "关中久雨伤稼时，玄宗向裴耀卿问对策。裴先谈救急储粮，又提出在河口及三门两侧设仓。后者让江淮船与河船分段承运，险处可暂存或转搬。含嘉仓砖铭则可补充单批粮的登记与入窖环节。", "t213 t214 ministers rubbing", "rain proposal warehouses", [yao]),
        ("从重新通使到赤岭立碑", "遣使往访金城公主后，唐蕃使节往还。吐蕃请设互市，后来公主请在同一地点立碑，李佺于次年奉使。双方围绕边境的安排由多次交涉形成。733年与734年的两道记载可分别核对参与者和办理事项。", "t213 tibet", "envoy books market border_request boundary", [princess]),
        ("铨选如何兼顾资序和才行", "裴光庭定循资格，使任官更按资序。其死后朝廷允许择才临时擢用，但有司仍多依旧例。同年韩休短期入相，随后裴耀卿、张九龄接任。一般官员怎样候选，和皇帝怎样任命宰相，属于不同层次的用人办法。", "t213 pei selection", "selection han_enter prefer cabinet", [guang,han,yao]),
    ],
    jiuling: [
        ("开元后期入相与铸钱争议", "733年玄宗起复张九龄，与裴耀卿一同入相。次年他建议放宽铸钱禁令，裴耀卿、崔沔、刘秩等分别就恶钱、铜料与获利者提出异议，玄宗停止推行。多方奏议留在编年史中，可以看到对同一市场问题的不同判断。", "t213 t214 zhang", "cabinet mint", [xuan,yao]),
    ],
}

for pid, parts in chapters.items():
    if pid not in tables["articles"]:
        person = tables["people"][pid]
        put("articles", pid, title=person["name"], dek=person["summary"], sections=[], sources=[])
    article = tables["articles"][pid]
    article["sections"] = [section for section in article["sections"] if "_v242_" not in section["id"]]
    for number, (title, body, keys, links, figures) in enumerate(parts, 1):
        article["sections"].append(dict(id=f"{pid}_v242_{number}", title=title, text=body,
                                        kind="史实与解读", people=figures, sources=evidence(keys),
                                        events=[link[1:] if link.startswith("@") else f"v242_{link}"
                                                for link in links.split()]))
    related_sources = [source for section in article["sections"] for source in section["sources"]]
    article["sources"] = unique(article["sources"] + related_sources)
    person = tables["people"][pid]
    person["sources"] = unique(person["sources"] + article["sources"])

relations = [
    (xuan, yao, "奉命统筹漕运的宰相", "采纳河口分段转运建议的皇帝",
     "733年问策，次年由裴耀卿兼领转运。", "t213 t214 ministers"),
    (xuan, guang, "兼领吏部的宰相", "命兼吏部尚书的皇帝",
     "裴光庭在任时推行循资格。", "pei t213"),
    (xuan, han, "开元二十一年入相", "任韩休同平章事的皇帝",
     "韩休在裴光庭去世后短期参政。", "t213 ministers"),
    (xiao, han, "所荐宰相", "荐其入相的宰相",
     "萧嵩推荐韩休后，两人仍因政务意见不同而争论。", "t213 ministers xiao"),
]
period = "玄宗开元中期"
pairs = {(origin, target) for origin, target, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
for origin, target, role, inverse, note, keys in relations:
    data["associations"].append({"from": origin, "to": target, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": evidence(keys)})

context = index("reignContexts", "person")[xuan]
context["people"] = unique(context["people"] + [yao, guang, han])
context["events"] = unique(context["events"] + [f"v242_{row[0]}" for row in rows])
context["sources"] = unique(context["sources"] + evidence("t213 t214 ministers tibet transport selection"))
profile = tables["dynastyProfiles"]["tang"]
for section_id, addition, keys in [
    ("tang-government", "开元二十一年关中久雨，京师谷价上涨，朝廷既要调粮救急，也要补足长安的储备。裴耀卿提出在河口及三门两侧置仓，把远程漕运分成可以交接的几段。含嘉仓的铭砖让人看到另一端的作业：一批粮入窖时，交纳地、数量和窖位会被记录下来。", "t213 t214 rubbing"),
    ("tang-world", "开元中期的唐蕃交涉经历复通使节、准在赤岭互市、金城公主请立碑，直到李佺奉命赴赤岭分界立碑。几次安排各有纪年。使者还曾转达公主求书，引发朝廷对是否赠送典籍的讨论。", "t213 tibet"),
]:
    section = next(section for section in profile["sections"] if section["id"] == section_id)
    if addition not in section["text"]:
        section["text"] += "\n\n" + addition
    section["sources"] = unique(section["sources"] + evidence(keys))
    profile["sources"] = unique(profile["sources"] + section["sources"])
data["version"] = 216
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
