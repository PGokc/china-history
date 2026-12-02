#!/usr/bin/env python3
"""Connect early Taihe institutions, local life and the Henghai conflict."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (254, 255)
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
    return key[1:] if key.startswith("@") else "v281_" + key

refs = dict(chron="v279_chron", wen="v280_wen", pei="v275_pei", wei="v280_wei", bai="v60_jts166")
for key, title, url, note in [
    ("fen","《旧唐书》卷一百九十下·刘蕡传","https://zh.wikisource.org/wiki/舊唐書/卷190下#劉蕡","录太和二年试问与刘蕡对策，另载其进士和使府经历。"),
    ("tong","《旧唐书》卷一百四十三·李全略、李同捷传","https://zh.wikisource.org/wiki/舊唐書/卷143#李全略","记横海承袭、调镇、各镇参战与供军钱粮。"),
    ("gao","《旧唐书》卷一百六十二·高瑀传","https://zh.wikisource.org/wiki/舊唐書/卷162#高瑀","列高瑀历官、忠武军选任及陈许兴修堤塘。"),
    ("wang","《旧唐书》卷一百五十六·王智兴传","https://zh.wikisource.org/wiki/舊唐書/卷156#王智興","记王智兴领武宁军及参与讨李同捷。"),
    ("yin","《旧唐书》卷一百六十五·殷侑传","https://zh.wikisource.org/wiki/舊唐書/卷165#殷侑","记殷侑议成德、主沧齐德及战后耕牛和军粮。"),
    ("wu","《旧唐书》卷一百六十一·乌重胤传","https://zh.wikisource.org/wiki/舊唐書/卷161#烏重胤","记乌重胤历镇与晚年受命征横海。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


wen, jing, wei, pei, bai, bo, jiang = "t_wenzong","t_jingzong","t_weichuhou","t_peidu","t_baijuyi","t_wangbo","t_lijiang"
shi, wu, zai, liu, shou = "t_shixiancheng","t_wuchongyin","t_lizaiyi","t_liucongjian","t_wangshoucheng"
fen, tong, gao, wang, yin = "t_liufen_tang","t_litongjie","t_gaoyu_tang","t_wangzhixing","t_yinyou_tang"
court, exam, heng, officers, fields, supplies = [eid("obj_"+key) for key in ("court","exam","henghai","officers","fields","supplies")]
profiles = [
    (fen,"刘蕡","由进士应贤良方正制科，因对策直论内廷掌兵而落第",
     "宝历二年进士，太和二年再应制科。对策从禁军、官司和用人说到内官摄权。考官称许其文，却未录取。此后曾在使府任职。",
     "蕡读 fén。同一人的进士及第和制科落第分属两科。","fen chron wen","刘蕡为什么进士及第之后又落第"),
    (tong,"李同捷","李全略之子，自领横海留后，拒绝调往兖海",
     "李全略死后，李同捷自行主持横海。文宗命他转任兖海，并另选横海主帅；他留在沧景拒命，朝廷遂诏诸镇进讨。",
     "横海与兖海是不同军镇。地方实际领镇与中央授官也须分开。","tong chron wen","李同捷从求袭横海到拒受兖海任命"),
    (gao,"高瑀","由太仆卿获授忠武军节度，后在陈许兴修堤塘",
     "早年曾任陈、蔡刺史。王沛去世，裴度和韦处厚拟荐高瑀，陈许军也上表请求。到任后，本传又记他组织兴修堤塘。",
     "瑀读 yǔ。“债帅”是编年和本传保存的时人议论。","gao chron wen","忠武军为什么选曾任陈蔡刺史的高瑀"),
    (wang,"王智兴","武宁军节度使，请自备粮出兵，次年奏拔棣州",
     "所领武宁军以徐州为治所。文宗时先奏请以本军讨李同捷，太和二年三月攻棣州，九月奏报得城。",
     "请兵时所报兵数、军粮与后来实际投入应分别查考。","wang chron wen","王智兴的徐州军怎样卷入横海战事"),
    (yin,"殷侑","太和初任卫尉卿，议缓讨成德，后主持沧齐德军政",
     "曾任江西观察使，后在集议主张集中处理横海。沧景平后，他接手战后州县，上请购牛给归来的流民。",
     "集议发言、朝廷一时处置及后来削爵三事各有先后。","yin chron wen","殷侑怎样从战前议兵走到战后安置"),
]
for pid, name, call, summary, note, keys, title in profiles:
    put("people",pid,name=name,call=call,summary=summary,note=note,parent=None,dynasty="tang",
        era="唐敬宗、文宗时期",kind="人物",temple="",reign="",sources=sources(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (court,"文宗初诏中的宫人、教坊与供给","一份新君诏书怎样改变宫内外的工作与支出",[wen,jing,wei],
     "从哪里减人\n\n文宗在宝历二年十二月正式受册。《旧唐书》接录诏书，令放没有职掌的宫人三千名，并停多个机构合计一千二百七十名冗员。诏内列教坊、翰林待诏、技艺职官及总监等，也有原属诸军而令归本司者。\n\n哪些物资回到旧额\n\n诏书停部分加给衣粮和非常贡品；度支、盐铁、户部及州府供应宫禁的年额，按贞元原额。部分租粮改回户部收管，具体款项各有主管。\n\n怎样读这些数字\n\n精确人数是诏书所列名额，编年作约数。诏书表明命令范围，无法推算全年实际节余，也不能代替被遣放者各自的去处。",
     "据《旧唐书》文宗纪所录诏令与《资治通鉴》相关记事。","wen chron"),
    (exam,"刘蕡制科对策","从皇帝的策问到考官的取舍，再读文章怎样流传",[wen,fen],
     "皇帝出了什么题\n\n文宗在宣政殿亲试。策问由官吏考课、仓储不足、太学生学业等问题展开，也请应试者指出皇帝和施政的缺失。《旧唐书》本传收录较长的策问和回答。\n\n刘蕡把问题归到哪里\n\n他从内官掌兵并干预废立说到内外官署法令不同，提出让宰相掌政、将领管兵、内外刑法一体。文章引用汉代等旧事作警告，呈现应试者的判断。不同于这些例证，宝历末的宫中交接有另外的史料可查。\n\n写出来以后怎样\n\n三月策试，闰三月放榜。编年记考官认可文章，惧内官而不录。登科的李郃求让所授给刘蕡以表其直，没有得到答复。刘蕡后来曾在使府任职。",
     "据《旧唐书》刘蕡传、文宗纪和《资治通鉴》。","fen wen chron"),
    (heng,"横海、兖海与沧景之争","地名相近，李同捷拒绝的是哪一项调任",[tong,wu,wang,zai,yin],
     "先有军中自领\n\n横海的核心是沧州一带。李全略死后，其子李同捷在横海自领留后，向相邻军镇寻求支持。文宗即位后，李同捷一度遣弟弟与幕僚入朝，表示听从安排。\n\n五月诏令怎样分两路\n\n乌重胤从天平调横海。李同捷获兖海节度，治所在兖州，名位仍是节度使，但离开了自己眼下控制的沧景。他以军中挽留为由拒命，随后朝廷削官，调数镇进讨。\n\n战报为什么分开读\n\n太和二年三月，王智兴攻棣州；九月才奏报拔城。停留在某处、攻击城池、报得一城和接管整个军镇是不同环节。其余军镇有进讨、迟疑与暗中支援等不同做法。",
     "据《资治通鉴》太和元年至二年、《旧唐书》李全略附李同捷传。","chron tong wen"),
    (officers,"忠武军用人与“债帅”之议","王沛去世后，谁推荐高瑀，军中又怎样表态",[wen,gao,pei,wei],
     "候选人熟悉哪里\n\n忠武军主帅王沛去世，高瑀当时已在京任太仆卿，更早在陈、蔡两州任刺史。裴度和韦处厚看重其地方经历，陈许军也上表请用他。\n\n史书为何提到借债\n\n本传与编年称此前有禁军将领借债行贿求节度，入镇后再加重征敛偿债。时人因此把高瑀的选任视为不同做法。这个说法解释了批评所指的弊端，不能据它推定此前每位节帅都如此。\n\n后来如何看他的任事\n\n本传在高瑀受命之后记陈许连年水旱时组织修堤塘。它既是地方履历，也能和太和二年发水车的另一项记载并读。两项工程位于不同地区，经办人和年代都要各自核对。",
     "据《旧唐书》高瑀传、文宗纪及《资治通鉴》太和元年。","gao wen chron"),
    (fields,"太和二年的农书与郑白渠水车","州县抄书和京兆制器怎样到乡村",[wen,jiang,gao],
     "抄的是已有的农书\n\n太和二年二月，李绛进武则天时代所删定的《兆人本业》三卷，诏令各州县抄写并发给乡村。编书和此次传抄隔了百余年，朝廷此时要求地方执行的是传布。\n\n水车给到哪里\n\n同年闰三月，本纪记宫中发出水车的样式，令京兆府制造，分给郑白渠沿线百姓，以灌水田。命令有机关、地域和用途，史条未列每村车数。\n\n什么仍须另查\n\n这两条可以读出谁接受命令、物事如何分给地方。农书的实际读者和覆盖范围、水车的具体形制和灌溉收益，不能仅靠这两道命令估计。",
     "据《旧唐书》文宗纪太和二年二月和闰三月。","wen"),
    (supplies,"横海战事中的军粮、战报和东南负担","从请自备粮到多镇出兵，朝廷为什么还要筹饷",[wang,tong,wen,yin],
     "请战表中的粮从哪里来\n\n朝廷发兵之初，武宁王智兴请将本军出战，称可自备五个月军粮。表中数字说明他请求时提出的条件，不能用来推计整个战事的总支出。\n\n小捷为何会牵动支出\n\n诸道久出在外，李同捷传记置供军粮料使，编年也记诸军报功邀赏，并说江淮因供给而耗弊。调粮、给赏和作战伤亡各有不同文书，个别军中的消耗仍不明。\n\n战场之外有什么\n\n唐廷同时争论要不要扩大到成德。后来殷侑任沧齐德观察使，本传写流民回归、请购耕牛，呈现战线收束之后还须恢复生产。文宗纪在太和三年已记殷侑获任，本传在次年记其加官与领镇。购牛发生在接管、流民回归之后。",
     "据《资治通鉴》与《旧唐书》文宗纪、李同捷等人本传。","chron tong wang yin wen"),
]
for oid,title,subtitle,people,body,note,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note=note,sources=sources(keys))


def event(key,year,month,category,title,body,impact,people=None,keys="chron wen",objects=()):
    year_label = "宝历二年" if year == 826 else "太和元年" if year == 827 else "太和二年"
    civil = "826—827" if year == 826 else "828—829" if month == "十二月" else str(year)
    roles = dict(people or {wen:"在位时所记"})
    put("events",eid(key),year=f"{year_label}{month}（{civil}）",sortYear=year,kind="历史事件",category=category,
        title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,sources=sources(keys),objects=list(objects))
    extend(tables["reignContexts"][wen],"events",[eid(key)])

event("@v43t_wenzong_retrench",826,"十二月","经济","文宗还长春宫租粮于户部，部分宫地归府县",
      "新君诏令长春宫斛斗诸物仍由户部收管，鄠县、渼陂及凤翔骆谷等处土地还府县。",
      "这里是主管机关和管地的调整。另有同诏裁减员额和压回宫禁岁额的规定。",
      {wen:"重定粮物和土地由谁主管"},objects=[court])
event("court_release",826,"十二月","社会","文宗诏遣放无职掌宫人并裁减冗员",
      "本纪所录诏书令放没有职掌的宫人三千名，并停教坊、翰林待诏与总监等冗员共一千二百七十人。",
      "名数见诏文。冗员中原属诸军者有人归本司，裁除职额后去处并不相同。",
      {wen:"下诏遣放与裁员"},objects=[court])
event("supply_quota",826,"十二月","经济","宫禁年支按贞元旧额，停若干额外进索",
      "诏令度支、盐铁、户部和州府应供宫禁的年支依贞元旧额，停所索常贡之外的组绣、雕镂等。",
      "显示哪些项目受限，没有给出整年实际支出。此举与裁减宫中员额同见一诏。",
      {wen:"颁定宫禁供给口径"},objects=[court])
event("era",827,"二月","政治","文宗大赦，改元太和",
      "受册时仍在宝历二年十二月，次年二月颁赦并改元。《旧唐书》作大和，《资治通鉴》作太和。",
      "受册、改名和改元分别有记日，两种年号写法见不同史书。",
      {wen:"颁赦改元"},objects=[court])
event("handover",827,"二月","政治","诏方镇交代时具状，新使限期复奏",
      "各道节度使、观察使离任时须列交割状。继任者到任后限一月分析上奏，供朝廷判断前任治绩。",
      "诏文把纸面交接和新任核实分成两道手续。各镇是否照办需看分镇材料。",
      {wen:"规定离任与接任手续"},objects=[officers])
event("tong_envoys",827,"三月","政治","李同捷遣弟及幕僚入朝，表示听从调度",
      "李同捷在父死后已自领横海。文宗即位后，令其弟与掌书记赴京奉表，请遵朝旨。",
      "这一阶段只是表态，朝廷五月才把横海与兖海分授两人。",
      {wen:"即位后收到来表",tong:"遣亲属与幕僚奉表"},"chron tong wen",[heng])
event("bai_library",827,"三月","文化","白居易自苏州归朝，任秘书监",
      "本纪三月记以前苏州刺史白居易为秘书监，赐金紫。",
      "可接在此前离苏州、扬州唱和之后读官历。任命记录没有详列白居易在任修书。",
      {wen:"任白居易为秘书监",bai:"由前苏州刺史受任"},"wen bai",[eid("@v280_obj_poems")])
event("wei_debate",827,"四月","政治","韦处厚在延英论朝议反复，一度请辞",
      "编年称文宗善听意见，却有议定之后改意的情形。韦处厚面奏此事，继而请求避位，文宗慰留。",
      "可与即位之初愿听议政并读。议事通道和议决能否落实是两个环节。",
      {wen:"接受陈奏并慰留",wei:"面论朝议并请避位"},"chron wei wen",[officers])
event("gao_appointed",827,"四月","政治","王沛死后，高瑀获授忠武节度使",
      "曾在陈州、蔡州任刺史的太仆卿高瑀，由裴度、韦处厚推举，陈许军也上表请高瑀为帅。",
      "可同时看到朝臣举荐、地方军中表态和最终授职。史书另记时人借此批评债帅。",
      {wen:"授忠武节度",gao:"自太仆卿出任",pei:"参与荐举",wei:"参与荐举"},"chron gao wen",[officers])
event("reroute",827,"五月","政治","乌重胤改领横海，李同捷获授兖海",
      "朝廷命天平节度使乌重胤调往横海，以李同捷领兖海，同时加魏博史宪诚同平章事。",
      "五月诏任是两处军镇的平行调动。李同捷后来拒绝离开横海。",
      {wen:"下诏分授两镇",tong:"获授兖海而未赴任",wu:"自天平调横海",shi:"加同平章事"},"chron tong wu wen",[heng,officers])
event("wangbo",827,"六月","经济","王播由淮南入朝，任左仆射并仍领盐铁",
      "王播入朝进财物，之后任尚书左仆射、同平章事，继续任盐铁转运使。段文昌继任淮南节度。",
      "财计使职和驻镇职务可拆开授命；编年对进献动机的归断属于史家叙述。",
      {wen:"任王播而保留使职",bo:"入朝后仍领盐铁"},"chron wen",[eid("@v280_obj_canal"),court])
event("edict_review",827,"六月","政治","尚书省复核元和以来临时制敕",
      "本纪录诏，元和、长庆时曾因用兵发临时敕令，命尚书省取相关条文整理删定，再送中书门下议奏。",
      "复核规则是程序安排，本纪此条未列最终废留清单。",
      {wen:"命两级官署先后覆议"},objects=[officers])
event("drought_amnesty",827,"六月","社会","本纪记文宗因旱放系囚",
      "六月本纪在制敕清理诏后另记因旱放系囚。这是文宗朝当月有日期的宽释措施。",
      "旱情催生诏令的背景可考，释放范围及人数没有在本条中列出。",
      {wen:"遇旱命释放所系囚人"},"wen")
event("jing_burial",827,"七月","文化","敬宗葬庄陵",
      "文宗在位太和元年七月，敬宗安葬庄陵。本纪及编年分别记相关丧葬。",
      "这次安葬在正式受册数月之后，与宝历末宫中交接分开记。",
      {wen:"在位时安葬兄长",jing:"葬庄陵"},"chron wen",[eid("@v280_obj_handoff")])
event("wang_requests",827,"七月","军事","王智兴请以武宁军自备军粮讨横海",
      "李同捷未赴兖海。王智兴上表请用本军出战，编年载三万人并自备五个月军粮，朝廷答允。",
      "奏请数字是预定条件。实际进攻、战果和耗费须另据阶段性记载。",
      {wen:"准奏",wang:"以武宁军请战",tong:"拒赴调任"},"chron wang tong",[heng,supplies])
event("campaign",827,"八月","军事","诏削李同捷官爵，命诸镇讨横海",
      "朝廷削李同捷在身官爵，命乌重胤、王智兴、史宪诚、李载义等率本军进讨。",
      "调动的是数个军镇，并不意味着各镇从同日同地开始进军。",
      {wen:"调诸道讨横海",tong:"被削在身官爵",wu:"奉诏出兵",wang:"奉诏出兵",shi:"所部奉命",zai:"所部奉命"},"chron tong wen",[heng,supplies])
event("zai_refuses",827,"八月","政治","李载义拘送李同捷前来求援的亲属",
      "李同捷派子弟向河北诸镇寻求支持。卢龙李载义拘其侄，连同所带财物等送朝廷。",
      "可以侧看各镇对横海的立场并不一致。",
      {wen:"在位时收到卢龙所献",zai:"扣留来人并上报",tong:"派人求援"},"chron tong",[heng])
event("wu_front",827,"十月","军事","乌重胤领军数次进击横海",
      "编年把乌重胤数次击破李同捷之军系于十月。李同捷当时仍守横海。",
      "这是战役中的局部胜利。横海军府并未于当月归朝。",
      {wen:"在位时收到战事消息",wu:"领兵出战",tong:"所部被击破"},"chron wu tong",[heng])
event("wu_dies",827,"十一月","政治","乌重胤死，李寰接任横海节度",
      "乌重胤去世，朝廷应王智兴请求任李寰为横海节度使。文宗纪也记当月更替。",
      "朝廷任命的新节帅还需赴军前，当时李同捷仍控制部分军镇。",
      {wen:"改授横海节度",wu:"在讨横海期间去世",wang:"建议用李寰"},"chron wen wu",[heng])
event("farm_book",828,"二月","文化","李绛进《兆人本业》，诏各州县抄发乡村",
      "本纪记李绛进武则天时代删定的《兆人本业》三卷。朝廷令所在州县抄写，分配乡村。",
      "这次命令涉及旧农书的传布。所收作法和当地实际采用情形需要其他证据。",
      {wen:"命州县传抄",jiang:"进献农书"},"wen",[fields])
event("salt_pond",828,"三月","经济","度支奏禁奉先卤池边煎盐，诏从之",
      "度支报告京兆府奉先县卤池附近居民以灰煎盐，请比照两池盐法禁断、按灰折盐计罪。",
      "奏文提出的折算用于执法。当地生计受何影响，不能由折算比例直接推得。",
      {wen:"准度支所请"},"wen")
event("dizhou_attack",828,"三月","军事","王智兴攻棣州，编年记焚其三门",
      "《资治通鉴》记王智兴在三月攻棣州。更晚到九月，才另有攻克的奏报。",
      "两条间隔数月，不能把早先攻城直接写为已经占领。",
      {wen:"在位时所记战事",wang:"领武宁军攻城",tong:"横海遭攻"},"chron wang tong",[heng,supplies])
event("exam_held",828,"三月","文化","文宗在宣政殿亲试，刘蕡上制科对策",
      "文宗策问官吏、仓储与学校等事务。刘蕡答论内官掌兵、干预废立及内外法令相异。",
      "旧本纪列冯宿、贾餗、庞严为考制策官，录取在闰月另发。",
      {wen:"于宣政殿亲试",fen:"应试并作对策"},"fen chron wen",[exam])
event("exam_result",828,"闰三月","文化","制科放榜，刘蕡落第，李郃请让所授",
      "《资治通鉴》记裴休、李郃、杜牧等二十二人中第。考官称许刘蕡的对策，因惧宦官而未录取；李郃上疏不报。",
      "刘蕡此前已中进士。这次落第是文宗朝制科的结果。",
      {wen:"朝廷发布录取结果",fen:"制科未获录取"},"fen chron wen",[exam])
event("waterwheel",828,"闰三月","经济","京兆府奉命制作水车，给郑白渠沿线百姓",
      "本纪记内廷提供水车样式，令京兆府制造并发郑白渠沿线民户以灌水田。",
      "已有受领地域和灌溉用途，所发车数和各处收益未载。",
      {wen:"命京兆府制造发放"},"wen",[fields])
event("tribute_silver",828,"五月","经济","诸道节礼中金饰银器等改折银铤绫绢",
      "《旧唐书》记四节及皇帝生辰所进部分器物和织物，改折银铤、绫绢。",
      "是实物种类与交纳口径变更，不能仅据此断定各道实际负担增减。",
      {wen:"改诸道部分节礼交纳办法"},"wen",[court])
event("snake_tribute",828,"五月","社会","桂、贺、泉三州改轮供蚺蛇胆",
      "本纪记文宗听许康佐讲述取胆后，令度支把三州合供每年四两减为轮供一两。",
      "诏中谈取胆及给贡额，史料不足以统计当地实际捕取数量。",
      {wen:"下诏减额并轮供"},"wen",[court])
event("paint_shangshu",828,"五月","文化","文宗辑《尚书》君臣事迹，命图于太液亭",
      "文宗选辑《尚书》中的君臣事迹，命画工画在太液亭，供宫中浏览。",
      "本纪记所辑范围及绘制地点，未留下可以逐图核对的画面。",
      {wen:"选文并命画工绘图"},"wen")
event("liu_volunteers",828,"五月","军事","刘从谏上请出军讨援横海的成德",
      "本纪记王庭凑出兵扰动邻镇，意在援助李同捷，昭义刘从谏请求出军。",
      "记载的是请求。中央对是否出兵讨成德的处置还出现多次调整。",
      {wen:"在位时收到昭义请战",liu:"请出军",tong:"获成德支援"},"wen",[heng])
event("chen_flood",828,"六月","社会","陈州水灾，史书记秋稼受害",
      "文宗纪记陈州发水，损伤秋粮作物。京畿多县的水灾另系八月。",
      "地方灾情各有记载，不能把它们合计成同一次洪水或同一笔赈济。",
      {wen:"在位时陈州报灾"},"wen",[fields])
event("yin_debate",828,"七月","政治","百官议讨成德，殷侑主张先集中处理横海",
      "《资治通鉴》系集议于七月。卫尉卿殷侑认为王庭凑援横海尚未完全显露，主张先集中处置李同捷。",
      "本纪把诏集朝臣系于六月，编年系于七月。本条从编年；成德九月被削官是另一步。",
      {wen:"命朝臣集议",yin:"主张先讨李同捷",tong:"当时在横海抵抗"},"chron yin wen",[heng,supplies])
event("capital_flood",828,"八月","社会","本纪记京畿奉先等十七县发水",
      "京畿奉先等十七县发水。本纪此条未列损失数目。",
      "同一年有灌溉水车令也有水灾。两类记事应按地区和月份核对。",
      {wen:"在位时京畿多县发水"},"wen",[fields])
event("dizhou_taken",828,"九月","军事","王智兴奏报攻克棣州",
      "《资治通鉴》与文宗纪都记九月拔棣州。《旧唐书》李同捷传另记棣州后割隶淄青。",
      "三月开始攻城、九月奏报得城、战后处置各能找到相应材料。",
      {wen:"在位时收到拔城奏报",wang:"奏报攻克棣州",tong:"所控棣州失守"},"chron tong wen wang",[heng,supplies])
event("chengde_penalty",828,"九月","军事","朝廷削王庭凑官爵，命邻道进讨",
      "朝廷在争论及告诫后下令削成德王庭凑官爵，命相邻诸道出兵。",
      "这道命令扩大了军事处置方向，不能倒推百官初议时已决定出军。",
      {wen:"下诏削爵并发兵",yin:"此前主张先专讨横海",tong:"在位时横海战事仍在延续"},"chron wen yin",[heng])
event("annan_change",828,"九月","军事","安南军中驱逐都护韩约",
      "本年早先编年记韩约讨峰州王升朝，九月容管又奏安南军中驱逐韩约。",
      "安南这次军中更替发生在横海用兵同时，双方没有同一战役关系。",
      {wen:"在位时收到容管奏报"})
event("hais",828,"十月","经济","朝廷罢扬州海陵监牧",
      "文宗纪记撤扬州海陵监牧。监牧与官府畜养有关，本纪在此仅记裁撤。",
      "同属扬州辖地，监牧裁撤与宝历年间的漕河改线分属不同政务。",
      {wen:"下令撤监牧"},"wen",[eid("@v280_obj_canal")])
event("supply_cost",828,"十一月","经济","横海久战，编年记报功邀赏使江淮供给吃紧",
      "《资治通鉴》将诸军久战、夸大战功索赏与江淮耗弊并记。《旧唐书》李同捷传另记置供军粮料使。",
      "材料可说明战费怎样传到后方，没有可以核算全部耗费的同口径账册。",
      {wen:"在位时中央持续供饷",tong:"横海战事未结",wang:"参与战事的武宁节帅"},"chron tong wang",[supplies])
event("heng_next",828,"十一月","政治","傅良弼未及到镇去世，李祐代领横海",
      "傅良弼在九月接替改镇的李寰，赴任途中去世。朝廷十一月另任李祐。",
      "官书中的横海任命是一连串朝廷调度。李同捷仍在本镇据守。",
      {wen:"改任横海节度",tong:"仍据横海"},"chron tong wen",[heng])
event("imperial_fire",828,"十一月","社会","昭德寺失火，波及宫人所居",
      "文宗纪记宫内昭德寺火势延烧，编年并载宫人居处受灾和伤亡。",
      "一书偏重时刻、风势，一书补出受灾人群。同一次火灾可并读。",
      {wen:"在位时宫中发生火灾"},"wen chron",[court])
event("weibo_mutiny",828,"十二月","军事","亓志绍部回逼魏州，朝廷命宣慰并发兵",
      "魏博将亓志绍率部转向魏州，史宪诚告急。朝廷派柏耆宣慰，命李听率军应对。",
      "出事者此前参与对横海用兵，这次回军又使朝廷面对魏博内部冲突。",
      {wen:"派使者和军队应对",shi:"从魏博告急",tong:"仍处横海战事中"},"chron tong wen",[heng,supplies])
event("wei_dies",828,"十二月","政治","韦处厚去世，路随后入相",
      "韦处厚卒于相位。朝廷以翰林学士路随为中书侍郎、同平章事。",
      "路随曾在宝历末草遗制，与此时的正式相职是两件事。",
      {wen:"命路随入相",wei:"在相位去世"},"chron wei wen",[eid("@v280_obj_handoff"),officers])

chapters = {
    fen: [
        ("两次应试各是哪一科", "刘蕡字去华，昌平人。《旧唐书》记他熟悉《左氏春秋》，宝历二年进士及第。太和二年文宗亲试贤良方正，刘蕡前来应这一场制科。这是皇帝另下诏举人策试的途径，和寻常进士的榜次不同。两条纪年相隔两年，因此可以同时有先及第、后落第的记载。", "fen wen chron", "era exam_held exam_result", [wen,jing]),
        ("策问为什么从仓储和学校起", "文宗策问从旱灾、仓储储备少谈到太学生不勤学，又追问官员如何考课、地方怎样执行命令，并请应试者指出君主自身和行政的缺失。刘蕡试答逐项处理问题，其中文字用《春秋》解释歉年粮储，又要求按官员实绩决定升迁。只读批评宦官的一段会漏掉这套问答。", "fen wen", "exam_held farm_book", [wen,jiang]),
        ("南司、北司为什么在对策中出现", "刘蕡说官府内外多头用法，有人触犯外官规则却靠内司庇护。他把该现象和内官掌兵联在一起，主张重新明确相臣、将领和地方官的职责。文中提到先帝的结局和今帝承统，需与宝历末各项交接材料对读。对策是士人主张，可以用来理解当时的争论。", "fen chron wen", "exam_held @v280_jiang_enters @v280_wen_ascends", [wen,jing,shou]),
        ("录取名单出来后有谁上书", "本纪列左散骑常侍冯宿等为考官。编年说他们称许文章，因惧宦官未予录取。闰三月榜出，李郃等人中第。李郃请求将自己所授职让给刘蕡以表彰其敢言，没有回复。考官态度由史书转述，应与名次、任官及诏令是否采纳分开标明。", "chron fen wen", "exam_held exam_result", [wen,wei]),
        ("文章和仕途怎样分别传下来", "编年说刘蕡后来在使府任御史，表明制科落第并未终止他一切任事。本传则有长篇篇幅保留皇帝策问及刘蕡回答。用本传读完整主张，再用编年核对试日、闰月放榜和李郃求让，可辨文章的传世价值与作者当时得到的任用。文中的谏言并无一一实施的诏文。", "fen chron wen", "exam_held exam_result", [wen,wei]),
        ("治郡为何不能只看军功", "策中谈到地方长官有执法、救济和保境的职责。他建议战阵有功的将校按功酬赏，任刺史还须考察是否有治民能力。上一年高瑀的选任恰能印证当时有人在意地方履历，但高瑀获授在策试之前。具体任命与答策主张可以并读，不能混作因果。", "fen gao chron", "exam_held gao_appointed", [wen,gao]),
    ],
    tong: [
        ("父亲所领的横海怎样到了他手中", "李同捷原为横海副大使。《旧唐书》记其父李全略本名王日简，归朝后赐李姓，曾以横海军帅名义为儿子求得沧州任事。李全略去世后，儿子自行主事，希望朝廷承认承袭。此前在州军任职，与父亡后自领，又与正式任命，是可以分查的三个阶段。", "tong chron", "@v280_henghai tong_envoys", [wen,jing,wu]),
        ("入朝上表和接受命令隔了几步", "文宗即位后，李同捷遣弟弟和掌书记到朝廷奉表，表示遵旨。中央没有让他继续领横海，而是在五月授以兖海，派乌重胤接横海。两镇名称相近，治所在不同州，旧部及钱粮也随管地分开。李同捷以军士挽留为由不离本镇，这才进入下一阶段。", "tong chron wen", "tong_envoys reroute campaign", [wen,wu,shi]),
        ("周边军镇如何分别回应", "朝廷令多军镇出兵，但河北各镇不能概括为同一态度。卢龙李载义扣了一名前来求援的李氏亲属并送朝。成德王庭凑后来资助李同捷，朝廷则先争论如何对成德发令，再有削爵与出兵。魏博也同时有名义上的奉诏和后来军中倒戈，须按人按时读。", "chron tong yin", "campaign zai_refuses yin_debate weibo_mutiny", [zai,shi,yin]),
        ("控制州县怎样一步步改变", "乌重胤曾数次得胜，去世后中央另命李寰。武宁王智兴则在太和二年三月先攻棣州，直到九月才报得城。官书同时列横海节度继任，不能凭一纸任命断说接任者已据有沧州。把哪支军、哪一州和哪一个日期放在一起，才可见战事分段。", "chron tong wen wang", "wu_front wu_dies dizhou_attack dizhou_taken heng_next", [wu,wang,wen]),
        ("战事所需怎样传到东南", "《旧唐书》记各道长期出兵时朝廷置供军粮料使，随着战事延长，开支增多。《资治通鉴》记录个别军报声称战果以求更多给赏，江淮因持续供给受累。文献能交代前线所需如何牵动后方，却没有给出一个口径不变的总数。李同捷兵败的处置到次年另有记载。", "chron tong wen", "supply_cost weibo_mutiny", [wen,wang,yin]),
        ("被削官后军府为什么仍能任事", "太和元年八月的诏令撤去李同捷官爵，给朝廷出军以名义。棣州直到次年才陷，而沧州仍未很快交接。这段间隔可见诏命生效与州府实际归属未必同时。后续另任李祐，也须等出师和对方请降，才谈得上接收州府。", "tong chron wen", "campaign dizhou_taken heng_next", [wen,wang,wu]),
    ],
    gao: [
        ("陈蔡刺史的履历如何用到选帅", "高瑀为渤海蓚人，曾在京任金吾胄曹，此后辟入地方幕府，先后在陈、蔡为刺史。至太和初，他已经任太仆卿。王沛死后，忠武军如何选后任尚有争论。裴度与韦处厚看重高瑀熟悉陈蔡、当地已有治绩，拟在朝议中荐他出镇。", "gao chron wen", "gao_appointed handover", [pei,wei,wen]),
        ("军中的上表与朝中任命如何相合", "《旧唐书》特记朝臣拟请而未上闻时，陈许军的表章恰到，也请高瑀为帅。朝廷随即授高瑀许州刺史和忠武节度。军中希望的人与宰相要举荐的人碰巧一致，州中意见才有机会同任命衔接。这种从推举到授职的经过还可与横海的争议作比较。", "gao chron wen", "gao_appointed reroute", [wei,wen,tong]),
        ("所谓债帅说的是哪一种弊端", "编年和本传都把高瑀任用与过去一些禁军将领借钱求节联系起来。其弊端是赴任以后再加重征敛，偿还先前投入；批评涉及债权人、掌军者、得到官位的人和镇内百姓。《旧唐书》保存时人因此庆贺的说法，仍需逐案才能判断其他授任。", "gao chron", "gao_appointed wangbo", [wei,pei,bo]),
        ("连年水旱时在陈许做了什么", "本传在太和三年叙事附近记当地屡遇水旱歉收，高瑀召集州民沿城修堤塘，兼顾蓄水与泄水。具体长度据本传所称，文献没有各段工程册。文宗二年令京兆做水车，地点是郑白渠沿线，不能把那道诏令算作高瑀任内堤塘的施工根据。", "gao wen", "gao_appointed chen_flood waterwheel", [wen,jiang]),
        ("从后来调任回看早年的一纸军命", "高瑀后来获授徐州武宁，关乎王智兴离镇后如何安置当地军士；本传说当时议者又主张另择人选，遂以崔珙代其任，再召高瑀为刑部尚书。高瑀随后又获授忠武。对照第一次忠武任命，朝中以地方既往经历、驻军情形择帅，不同地方和阶段考量会变。", "gao wang chron", "gao_appointed wang_requests", [wen,wang,pei]),
        ("从忠武回看方镇交割诏", "文宗二月曾诏地方节度、观察使离任列交割状，由新使到任后一月核报。高瑀四月受命，属于另有缘由的选任。现存这两条可以用来认识交接制度与具体治理履历；单从通行诏令，无法知道高瑀收到的交割状列了哪些户口或账目。", "gao wen", "handover gao_appointed", [wen,pei]),
    ],
    wang: [
        ("徐州军是怎样成为他的根基", "王智兴字匡谏，怀州温县人。早年为徐州军卒，德宗朝曾为刺史李洧赴阙请援。元和讨李师道时，他率徐州兵参战，后来参与穆宗朝河北行营。到归师徐州，他排挤原节帅崔群后才获朝廷授任。此前军中经历和后来取得节度之职，不能缩成一次升迁。", "wang chron", "wang_requests campaign", [wen,tong,wu]),
        ("为什么强调自备五个月军粮", "太和元年李同捷拒不赴兖海，王智兴上表愿带武宁军讨他。记载给出三万人与五个月粮，这说明请战时用徐州军及自筹粮作条件。中央允请后仍陆续命多镇进讨，不宜据此推算各军所需都由徐州筹措。王智兴后来还就横海换帅向朝廷建议。", "wang chron tong", "wang_requests campaign wu_dies", [wen,tong,wu]),
        ("棣州三月与九月的记载要怎样拼读", "《资治通鉴》记三月王智兴攻棣州；九月王智兴奏拔棣州，《旧唐书》本纪也把得城系于九月。此前作战的结果不能直接等同于九月攻克。随后史书又写平原、坚固寨等处的战况，主战场未随一城易手便告结束。读部队战功也宜看不同月份。", "wang chron wen tong", "dizhou_attack dizhou_taken supply_cost", [wen,tong]),
        ("报功会让朝廷和后方付出什么", "军情通报中包含战果与请赏。编年讨论各镇邀赏时写到江淮供奉受损，《旧唐书》李同捷传也记设使供应军粮。王智兴自备是早期请战条件，不能用来消去后续各方交付。此时殷侑就要不要再对成德用兵进言，也可以从粮费和行营久驻的记录切入理解。", "chron tong wang yin", "wang_requests yin_debate supply_cost", [yin,wen,tong]),
        ("战后升授与在武宁时的作为", "本传以讨横海立功解释王智兴受赏，后记其移忠武等镇。又记他早年先驱逐崔群再获授徐州，并从泗口税中补用。朝廷后来倚重武宁军讨横海，与其怎样控制徐州、取得地方收入，是同一人不同阶段的材料，各有不同的叙事角度与评价。", "wang chron wen", "campaign dizhou_taken heng_next", [wen,tong,gao]),
        ("节帅死后谁继续负责行营", "乌重胤在横海战事延续时去世，朝廷按王智兴所请另任李寰。王智兴本人随后加同平章事。参与地方出兵的人能影响继任建议，但举荐、节度任命与行营的实际推进各有手续。李寰离任和再换两帅说明此期指挥人员数次更动。", "wang chron wen", "wu_dies heng_next", [wen,wu]),
    ],
    yin: [
        ("熟习经礼之后如何进入政务", "殷侑是陈郡人，本传说他以五经登第，曾任太常博士，习历代礼制。元和中参与回鹘使事，也曾招谕王承宗。此后任谏官、出领桂管，宝历间又领江西。到文宗初，他以卫尉卿身份参与朝议，这些经历使其同时接触礼仪、使事和地方供给。", "yin chron", "yin_debate chengde_penalty", [wen,jing]),
        ("他对成德的意见针对什么时点", "王庭凑资助横海之后，朝廷拟议一并对成德出兵。殷侑认为对方援助虽有迹象，却未充分公开，主张暂缓。文宗纪把诏集官员系六月，编年把集议系七月。两书谈的是令集与议事，保留两处日期可避免用单一时间抹平所载细节。", "yin chron wen", "yin_debate chengde_penalty", [wen,tong,liu]),
        ("朝议之后为何仍有九月削爵", "编年写夏秋之际朝廷先申明王庭凑过失、命邻道守备并容其自新，九月又削官命进讨。殷侑的本传评价皇帝虽然没有采纳其议，却嘉许他进言。两处叙事一处着眼战局中的命令，一处解释臣子的立场，均不宜单独用作永远免讨的依据。", "chron yin wen", "yin_debate chengde_penalty", [wen,tong]),
        ("接手战后沧州时怎样帮人复耕", "文宗纪在太和三年已记殷侑获授齐德沧节度使，本传在太和四年记其加检校工部尚书并领沧齐德观察使。本传称战后城野人烟稀少，后来流民归来，殷侑请为他们置耕牛。朝廷以绫绢拨度支购给。这里有请拨、筹资、购买和发给数个环节，能看到恢复耕种涉及农户，也涉及中央拨给与州镇执行。", "yin chron wen", "supply_cost dizhou_taken", [wen,wang]),
        ("州内军费和上供如何先后变化", "本传说接管时驻军供给依赖中央，恢复后州镇赋入逐步维持支出，殷侑才请停中央给赐。后来任天平，他又提出把部分两税、榷酒钱及粮食纳入上供。这是不同地方和时间的两道安排。把战时调粮、战后恢复和此后常赋分开，可以看出各自筹款对象。", "yin chron tong", "supply_cost yin_debate", [wen,tong,wu]),
        ("本传中的恢复数字怎样读", "殷侑本传有请借耕牛三万和度支拨绫绢五万匹两项数字。前者是请求数，后者是朝廷拨付的购置经费，单位和发生的环节都不同。材料未列实际买到并送至每一户的牛数。用这些数字可以看到恢复农业需要调集物资，也能分辨记载保存到哪一步。", "yin tong", "supply_cost heng_next", [wen,tong]),
    ],
    wen: [
        ("新诏逐项改变了哪些给付", "文宗受册后下诏，遣放无职掌宫人、裁教坊和翰林等冗员，宫禁年支回到贞元旧额。两年后若干节礼器物改折银铤绫绢。几道诏令涉及员额、物资、贡纳不同项目，可以分别查其公布时间和范围。", "wen chron", "court_release supply_quota tribute_silver", [jing,wei,bo]),
    ],
    wei: [
        ("文宗朝的朝议与地方用人", "文宗初年韦处厚在延英指出朝议前后反复，曾请辞。王沛死后，他和裴度举荐有陈蔡履历的高瑀。太和二年末韦处厚去世，路随入相。本段可与他在受册时参与拟定仪式的经历分开读。", "wei gao chron", "wei_debate gao_appointed wei_dies", [wen,pei,gao]),
    ],
    wu: [
        ("第二次受命横海时的记载为何不同", "乌重胤早年领过横海。文宗朝李同捷拒命时，编年记乌重胤五月调横海、十月数胜、十一月死，本纪也记十一月更帅。本传把晚年调度写作领兖海兼沧景，又简记诏出不久去世。这里以纪、鉴排列任命与战事，保留列传叙述的差异。", "chron wu wen tong", "reroute wu_front wu_dies", [wen,tong,wang]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v281_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=sources(keys)))
    extend(article,"sources",[source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

relations = [
    (fen,"亲试的贤良方正应举者","亲试制科、朝廷后来公布榜次的君主","答策在太和二年，宝历年间已中进士。","fen chron wen"),
    (tong,"获授兖海、留在横海拒命的军府主事者","授兖海、拒命后下诏调军的君主","横海与兖海各有任命。","tong chron wen"),
    (gao,"自太仆卿调忠武的地方节帅","授予忠武节度的君主","裴度和韦处厚推荐，陈许军也上表支持。","gao chron wen"),
    (wang,"以武宁军请战横海的节帅","允许武宁请战并按功升授的君主","太和二年九月报拔棣州。","wang chron wen"),
    (yin,"主张先处置横海的卫尉卿","召群臣议成德、此后仍命削爵进讨的君主","殷侑后来主管沧齐德。","yin chron wen"),
    (wu,"从天平改任横海的主帅","于横海拒命之际改任他的君主","十一月后另命李寰接任。","wu chron wen"),
    (zai,"收到求援财物后拘送来人的卢龙节帅","收到卢龙上报及所送的君主","李载义奉诏参与横海军事。","tong chron"),
    (shi,"奉诏讨横海、后来魏博军中生变的节帅","调魏博出兵、其后遣使宣慰的君主","太和二年末亓志绍回逼魏州。","chron tong wen"),
    (bai,"由前苏州刺史入任秘书监的文臣","任其为秘书监的君主","翌年又任刑部侍郎。","wen bai"),
    (bo,"入相而仍主管盐铁转运的官员","准其入相仍领盐铁的君主","淮南驻镇另授段文昌。","chron wen"),
]
period = "太和元至二年"
related = {pid for pid,*_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or row["from"] != wen or row["to"] not in related]
for pid,role,inverse,note,keys in relations:
    data["associations"].append({"from":wen,"to":pid,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":sources(keys)})
old_henghai = tables["events"]["v280_henghai"]
extend(old_henghai,"people",[tong])
old_henghai["peopleRoles"][tong] = "父死后自行主持横海"
extend(old_henghai,"objects",[heng])
extend(old_henghai,"sources",sources("tong"))
extend(tables["reignContexts"][wen],"people",[pid for pid,*_ in relations])
extend(tables["reignContexts"][wen],"sources",list(refs.values()))
data["version"] = 255
path.write_text(json.dumps(data,ensure_ascii=False,indent=2) + "\n")
