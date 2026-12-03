#!/usr/bin/env python3
"""Connect Taihe 6–7 succession, education, taxation and relief."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (257, 258)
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
    return key[1:] if key.startswith("@") else "v284_" + key

refs = dict(chron="v282_chron",wen="v283_wen",yin="v281_yin",ya="v283_ya",song="v283_song",zao="v283_zao",
            yang="v283_yang",dey="v283_dey",fen="v281_fen")
for key,title,url,note in [
    ("sons","《旧唐书》卷一百七十五·文宗二子","https://zh.wikisource.org/wiki/舊唐書/卷175#文宗子","载鲁王永的家世、择傅、立储及庄恪谥号。"),
    ("zong","《旧唐书》卷一百七十六·李宗闵传","https://zh.wikisource.org/wiki/舊唐書/卷176#李宗閔","记其制科、朝中任用及出镇兴元。"),
    ("tan","《旧唐书》卷一百七十三·郑覃传","https://zh.wikisource.org/wiki/舊唐書/卷173#鄭覃","载郑覃侍讲、奏请校经及后来参与刻经。"),
    ("yan","《旧唐书》卷一百五十七·王彦威传","https://zh.wikisource.org/wiki/舊唐書/卷157#王彥威","载其《元和新礼》、历职及《度支占额图》和《供军图》。"),
    ("xiu","《旧唐书》卷一百七十七·裴休传","https://zh.wikisource.org/wiki/舊唐書/卷177#裴休","载裴休应举、任史官及后来典盐铁漕运。"),
    ("stone","西安碑林博物馆《开成石经》出版事项论证会资料",
     "https://www.beilin-museum.com/index.php?a=index&aid=1868&c=View&m=home","馆方注明始刻于太和七年，开成二年刻成。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wen, jing, niu, dey, pei, yin, ya, fen, zao, zai, yang, song, cui, du, liu, gao = (
    "t_wenzong","t_jingzong","t_niusengru","t_lideyu","t_peidu","t_yinyou_tang","t_wangya_tang","t_liufen_tang",
    "t_wenzao_tang","t_lizaiyi","t_yangzhicheng","t_songshenxi","t_cuixuanliang","t_duyuanying","t_liucongjian","t_gaoyu_tang")
yong,zong,tan,yan,xiu = "t_liyong_wenzong","t_lizongmin","t_zhengtan_tang","t_wangyanwei","t_peixiu_tang"
heir,school,relief,tax,skill,archives = [eid("obj_"+key) for key in ("heir","school","relief","tax","farm_work","archives")]
kaicheng = "v43t_kaicheng_object"
profiles = [
    (yong,"李永","文宗长子，先封鲁王，后立为太子",
     "太和四年封鲁王，六年朝廷换王府师傅并下诏立储，七年在宣政殿行册礼。开成三年去世，谥庄恪。",
     "封王、立储诏、册礼和身后谥号各有记录。","sons wen chron","李永从鲁王到皇太子经历了哪些步骤",wen),
    (zong,"李宗闵","由进士及制科入仕，文宗朝入相，后出镇兴元",
     "曾应制科，在淮西行营任事。文宗朝入相并推荐牛僧孺。太和七年李德裕入相数月后，李宗闵改领山南西道。",
     "朝中互相指为朋党是史料中的立场，官历可以逐次核实。","zong wen chron","李宗闵如何由制科走到文宗朝相位",None),
    (tan,"郑覃","以经学侍讲，历任御史大夫，倡校经勒石",
     "曾任京兆尹和侍讲，太和七年改任御史大夫。其本传记倡议校定儒经后刻石，开成石经后来立成。",
     "本传系任御史大夫于五月，本纪与编年记为六月。","tan wen chron stone","郑覃如何从宫廷讲经走到校经刻石",None),
    (yan,"王彦威","礼官出身，曾任史馆修撰，后来进呈财计图",
     "从太常搜集典章，编《元和新礼》。太和六年任史馆修撰，后来参与度支，以图文汇陈供军和国家经费。",
     "财计图数字按其覆盖的地区与年份使用。","yan wen","王彦威如何用典章与图账解释制度",None),
    (xiu,"裴休","进士及制科出身，文宗朝任史官，后来典盐铁漕运",
     "太和二年制科中第。参与请求覆核宋申锡案，太和六年与王彦威等同任史馆修撰，后来掌盐铁转运并议漕运。",
     "应举、修史和整顿漕运分属不同阶段。","xiu wen chron song","裴休怎样从制科、史馆走到江淮漕运",None),
]
for pid,name,call,summary,note,keys,title,parent in profiles:
    put("people",pid,name=name,call=call,summary=summary,note=note,parent=parent,dynasty="tang",
        era="唐文宗时期",kind="人物",temple="",reign="",sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (heir,"李永的王府师傅、立储诏与册礼","鲁王改置官属以后，哪一年决定立他，哪一年正式册命",[yong,wen],
     "鲁王的官属先怎样更换\n\n李永是文宗长子，太和四年封鲁王。六年文宗询问王傅和元亮，随后换庾敬休为王傅，并命郑肃、李践方兼王府长史、司马。王府官属经历在立储前。\n\n十月诏与次年八月礼\n\n太和六年十月有命册李永为皇太子的诏。七年八月文宗在宣政殿行册礼。诏令确定人选，后来举行册命仪式，阅读纪年可顺查这两条。\n\n先前的人选与后来结果\n\n《资治通鉴》记文宗曾考虑敬宗长子李普，李普去世以后久未言储。李永为太子后亦未继位，开成三年先于文宗去世，本传载有哀册。",
     "据《旧唐书》文宗纪、文宗子传与《资治通鉴》。","sons wen chron"),
    (school,"册太子诏里的国学与进士试法","东宫讲经、应举前习业与考试内容各要求什么",[yong,wen,dey,tan,fen],
     "谁要先入国学习业\n\n太和七年宣政殿册命同日，诏在国子学选五经博士，且要求公卿士族子弟次年起先入国学习业才可应明经、进士。文书也写皇太子从师傅传授六经，再设想入国学。\n\n考什么有两种记法\n\n《旧唐书》本纪记进士先试帖经并略问大义。《资治通鉴》记李德裕主张试论议，诏停诗赋。前者保存操作规定，后者着重取士争论，不能把奏议与实际每场考试合为一路。\n\n刻经和考试可以怎样并读\n\n郑覃传载校经勒石建议。西安碑林博物馆记石经在太和七年始刻，开成二年完成。这些事都涉及经籍，但试法改变、国学用书和刻石是三项工作。",
     "据文宗纪、编年、郑覃传以及西安碑林博物馆馆方资料。","wen chron tan stone"),
    (relief,"从苏湖水灾到关河旱灾的仓粮调拨","常平仓和义仓怎样进入两年的救荒记录",[wen,yin],
     "苏、湖为何合记一项赈米\n\n太和六年苏州、湖州水灾，文宗纪载发米二十二万石，由本州常平、义仓出给。这个数是文书所载两州合记的赈粮，不能直接按县或按户分摊。\n\n次年赈粮怎样分列额度\n\n太和七年正月诏回顾关辅、河东旱害秋稼，列京兆与同、华等州府的赈粟额度，仍用常平、义仓。各地名下额度不同；所记是应拨数量，难据此确认实到。\n\n减宫中开支属于另一项措施\n\n同年闰七月旱，记文宗减膳、暂停若干营造并裁减宫中供给。诏书同时陈经济支出和礼仪举措，但没有说明减少的物资全部用于同一笔赈济。",
     "据《旧唐书》文宗纪太和六、七年。","wen"),
    (tax,"天平与平卢怎样重新向中央上供","军镇本地留用、两税、榷酒和上供为何要分别算",[wen,yin,ya,yan],
     "平卢五州的两税\n\n文宗纪在太和六年九月记淄青初定五州两税额并开始上供。这里的淄青指当时相关州镇的财赋记载，不能从称呼推回李师道旧领十二州的范围。\n\n天平三州的上供\n\n殷侑传记鄆、曹、濮部分收入先留养军，后来殷侑请自太和七年起岁供两税、榷酒等钱十五万贯、粟五万石。是天平三州的另一份奏请，来源和单位都须注明。\n\n为何不能合成一份总账\n\n本纪的平卢两税、列传的天平钱粟和王涯负责的盐铁转运各有口径。王彦威后来呈图也区分地方留用和上供。留用有自己的常例，上供是入中央之数，其中也会指定军用。",
     "据《旧唐书》文宗纪、殷侑传、王彦威传。","wen yin yan ya"),
    (skill,"贡茶改期、停监牧与河阳渠堰","三项不同地方政务如何牵涉农时、田地和用水",[wen,pei,zao],
     "新茶为何延后\n\n本纪称吴蜀过去在冬中以办法做新贡茶，文宗命贡新茶在立春后制。令文涉及地方贡茶制作时点，不宜扩展为禁止民间冬季生产。\n\n襄州为什么请停监牧\n\n裴度奏停临汉监牧，本纪记其占用百姓田地、停之为便，朝廷同意。载有此前养马与占田之数，停后各户如何受地需另证。\n\n河阳修的堰怎样记载\n\n温造传记枋口堰所灌涉及四县。本纪太和七年河阳修防口堰条列五县，役工、灌田面积相近。两处可对读，但县名和数量宜各从来源，不强作一套名册。",
     "据《旧唐书》文宗纪、温造传。","wen zao"),
    (archives,"太和年间的时政记与史馆修撰","从按季送档到任命四位史官，朝廷怎样留下记录",[wen,yan,xiu,song],
     "诏令要求谁记什么\n\n太和五年诏令中书门下在办理有关政刑的议事时记录，按季送史馆。政事过程的记录与后日撰史分属不同工作。\n\n太和六年新任了谁\n\n太和六年七月，本纪记王彦威、杨汉公、苏涤、裴休同任史馆修撰，并记有人认为以往通常只有两三人。任四人与批评意见可同时查到。\n\n史馆修撰与财计图有何区别\n\n王彦威做过礼官，后来典财计，撰《供军图》等。裴休此后才任盐铁转运。这些人并非只有史官身份，按日期可辨史馆任职与之后的政务著述。",
     "据《旧唐书》文宗纪、王彦威传及裴休传。","wen yan xiu"),
]
for oid,title,subtitle,people,body,note,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note=note,sources=evidence(keys))


def event(key,year,month,category,title,body,impact,roles=None,keys="wen chron",objects=()):
    roles = roles or {wen:"在位时所记"}
    phase = "六" if year == 832 else "七"
    civil = f"{year}—{year+1}" if month.endswith("十二月") else str(year)
    put("events",eid(key),year=f"太和{phase}年{month}（{civil}）",sortYear=year,kind="历史事件",category=category,
        title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=list(objects))
    extend(tables["reignContexts"][wen],"events",[eid(key)])

event("snow_relief",832,"正月","社会","久雪后诏以常平、义仓粮赈京畿",
      "大雪延续，文宗令京畿诸县用常平及义仓粮赈恤，京兆尹另核京城无资自活者。",
      "县仓赈恤与城内分别核给在同诏中安排，具体到户数量未见于此条。",keys="wen",objects=[relief])
event("prison_weather",832,"正月","政治","文宗因寒灾降部分系囚刑等",
      "本纪载因久雪降刑，官吏犯赃与故意杀人被列为例外。",
      "赈粮与减刑虽同诏，适用对象、核定程序各别。",keys="wen",objects=[relief])
event("yin_tianping",832,"二月","政治","殷侑由义昌改领天平军，辖郓曹濮",
      "文宗命殷侑由义昌节度转为天平节度及郓曹濮观察使，代令狐楚。",
      "换防使履历从沧州复耕接到天平财赋，属于两次任职。",
      {wen:"命改领天平",yin:"从义昌移天平"},"wen yin",[tax])
event("suhu_rice",832,"二月","社会","苏州、湖州水灾，发常平义仓米赈济",
      "本纪记苏、湖水灾，用本州常平、义仓赈米二十二万石。",
      "合记数不能视为每州各发同样的量。",keys="wen",objects=[relief])
event("tuntian",832,"二月","经济","朝廷准王起请于邠宁、灵武置营田务",
      "户部尚书、判度支王起奏请在邠宁、灵武设营田事务，文宗准奏。",
      "有设置和举奏者的记录，实际开垦规模仍需另查。",keys="wen",objects=[skill])
event("xuzhou_switch",832,"三月","军事","王智兴改忠武，李听获武宁任命后未赴",
      "编年记王智兴改领忠武，李听获命后因武宁军中生变而辞，朝廷再选人。",
      "任命不等于接任。名为武宁节度而未能入镇有另外的军情。",keys="chron")
event("qionglai",832,"五月","军事","李德裕奏修邛崃关，并议徙巂州治所",
      "编年记李德裕为西川节度使时奏修邛崃关，将巂州治所迁台登城。",
      "奏报关防和治所调整与上年维州接收、退还为不同政务。",
      {wen:"在位时收到奏报",dey:"就西川关防及治所上奏"},"chron dey",[eid("@v283_obj_weizhou")])
event("historians",832,"七月","文化","王彦威、裴休等四人同任史馆修撰",
      "文宗纪记王彦威、杨汉公、苏涤、裴休同时受任史馆修撰，旧例常为两三人，时有非议。",
      "四人同任有记录，未见四人分别负责哪一卷。",
      {wen:"命四人任史职",yan:"兼任史馆修撰",xiu:"由右补阙兼任修撰"},"wen yan xiu",[archives])
event("pinglu_tax",832,"九月","经济","淄青五州初定两税额，开始上供",
      "文宗纪记淄青五州初定两税额约十九万四千贯，并记自此开始上供。",
      "史书记的是定额与上供起点，定额、实际征收及运达额各有口径。",keys="wen",objects=[tax])
event("yong_tutors",832,"年内","文化","文宗更择鲁王傅及王府其他官属",
      "李永本传载文宗询问原王傅和元亮，后任庾敬休兼王傅，另置长史郑肃、司马李践方。",
      "教师和官属属王府阶段。选傅、立储诏和正式册礼可顺次查。",
      {wen:"命更择王傅",yong:"为鲁王时另得师傅和属官"},"sons wen",[heir,school])
event("heir_decree",832,"十月","政治","文宗下诏，命册鲁王李永为皇太子",
      "文宗纪系立储诏于太和六年十月。李永此前已经封鲁王。",
      "十月先决定人选。次年八月在宣政殿正式行册礼。",
      {wen:"下命册太子的诏",yong:"获立为储君"},"wen sons chron",[heir])
event("niuwei",832,"十一至十二月","政治","维州处置再入朝议，牛僧孺随后出镇淮南",
      "史书记监军王践言谈及交还降人之失，文宗对先前决定起疑。牛僧孺后来请罢，十二月出镇。",
      "编年同时保存各方对僧孺的评价。任免时点与具体动机宜分别核。",
      {wen:"再次听取维州意见并调任宰相",niu:"由中枢出镇淮南"},"chron wen",[eid("@v283_obj_weizhou")])
event("dey_returns",832,"十二月","政治","段文昌接西川后，李德裕归任兵部尚书",
      "朝廷十一月任段文昌为西川节度使，十二月命前西川节度李德裕为兵部尚书。",
      "结束西川任职、归朝任兵部和后来入相三事各有日期。",
      {wen:"令李德裕归朝",dey:"从西川归任兵部"},"wen chron dey",[eid("@v283_obj_returnees")])
event("du_dies",832,"十二月","政治","杜元颖卒于循州贬所，获赠湖州刺史",
      "本纪载杜元颖以循州司马身份卒，身后获赠湖州刺史。",
      "去世距南诏入蜀、杜元颖被贬约三年，身后赠官与生前任事有别。",
      {wen:"在位时加身后赠官",du:"在贬所去世"},"wen",[eid("@v282_obj_chengdu")])
event("tea_spring",833,"正月","经济","文宗诏吴蜀贡新茶改在立春后制作",
      "本纪记原先吴蜀冬中制新茶进贡，文宗令等到立春后再制作所供新茶。",
      "诏文涉及进贡的茶及制茶时间，实际地方采茶日仍需别据。",keys="wen",objects=[skill])
event("pasture_stop",833,"正月","经济","裴度奏请停临汉监牧，朝廷答允",
      "本纪说襄州裴度上奏停临汉监牧。文书提到此前所养马和所占百姓田地，朝廷准奏。",
      "停监牧的决定可查，撤后具体退田安排不在本条。",
      {wen:"批准停监牧",pei:"以占用民田等上请"},"wen",[skill])
event("dry_store",833,"正月","社会","关辅、河东前秋旱歉，朝廷分府州赈粟",
      "文宗纪列京兆、河南府、河中府、绛州及同、华等州的分别赈粟数，用常平义仓粮接济。",
      "赈令按府州列数。各府州是否足额安排与最终到户，要查别处记录。",keys="wen",objects=[relief])
event("tianping_remit",833,"年内","经济","殷侑请天平三州自太和七年起岁供钱粟",
      "殷侑传记他上请郓、曹、濮岁供两税、榷酒等钱及粟，朝廷嘉其奏。",
      "出自天平节镇的上供方案，须与太和六年淄青五州定额分读。",
      {wen:"朝廷接受天平上供奏报",yin:"请自本年起岁供钱、粟"},"yin wen",[tax])
event("dey_in",833,"二月","政治","文宗以李德裕为同平章事",
      "李德裕自西川归朝任兵部尚书后，二月获授同平章事。",
      "入相之后有与李宗闵的朝议，也有新一轮任免。",
      {wen:"任命李德裕入相",dey:"由兵部尚书入相"},"wen chron dey",[school])
event("yang_appointment",833,"二月","政治","杨志诚由检校工部尚书改检校吏部尚书",
      "卢龙节度使杨志诚获加检校吏部尚书，进奏官徐迪随后述军中不愿受此改衔。",
      "原本改变的是检校官衔，节镇并未因此更换主帅。",
      {wen:"颁诏改检校官衔",yang:"受改衔诏"},"chron yang",[eid("@v283_obj_lulong")])
event("lulong_envoys",833,"三月","政治","卢龙留朝廷使者，并遣人入朝辞官告",
      "编年记杨志诚不满加衔，扣留数名使者，并派王文颖赴朝让官。",
      "正式改衔和军中拒受发生于不同月份，八月有另行加官。",
      {wen:"在位时处理卢龙辞官",yang:"留使者并遣人入朝"},"chron yang",[eid("@v283_obj_lulong")])
event("yongqiao",833,"三月","经济","朝廷复于埇桥置宿州，划三县属之",
      "本纪记在埇桥恢复宿州，割徐州符离、蕲县和泗州虹县归其治，授盐铁院官吴季真为刺史。",
      "复置州城、调整属县及新刺史任命是同一次区划调整。",keys="wen")
event("annan",833,"三月","军事","安南报金龙州遭袭，邻近部众出兵",
      "文宗纪记安南上奏金龙州遇袭，另有当地部众联合出兵。",
      "只存唐廷收到的安南奏报，史书族群称谓和各方自称须分开。",keys="wen")
event("huihu",833,"四月","文化","遣唐弘实赴回鹘册立新可汗",
      "文宗纪记唐弘实任使，册回鹘新可汗。前一位可汗更替另有上一年编年。",
      "使职和此次册命都能定位，不能由册命推断两方往来止于一次仪式。",
      {wen:"派使行册命"},"wen chron")
event("bai_east",833,"四月","文化","白居易由河南尹改太子宾客，分司东都",
      "本纪记白居易改任太子宾客、分司东都，之前任河南尹。",
      "此处太子宾客是所授官名，不能径解为白居易已在宣政殿参加太子册礼。",
      {wen:"官调白居易","t_baijuyi":"改太子宾客分司"},"wen")
event("zai_hedong",833,"六月","军事","李载义由兴元移河东，兼太原尹",
      "朝廷以山南西道节度使李载义充太原尹、北都留守、河东节度使。",
      "卢龙、山南西道、河东是三段任职。编年另写他晚年接待回鹘使。",
      {wen:"调任河东",zai:"由兴元移镇"},"wen chron",[eid("@v283_obj_lulong")])
event("tan_censor",833,"五至六月","政治","郑覃由工部尚书任御史大夫",
      "本纪和编年系任命于六月，《旧唐书》本传系于五月。编年另叙李宗闵、李德裕议郑覃和殷侑的意见。",
      "保留各书记月。经学侍讲与监察任命是两个不同职掌。",
      {wen:"任郑覃为御史大夫",tan:"受命任御史大夫",zong:"见编年所载的朝议",dey:"见编年所载的朝议"},"wen chron tan",[school])
event("zong_out",833,"六月","政治","李宗闵出镇为兴元尹、山南西道节度使",
      "朝廷使李宗闵离开中枢主持政事，出任兴元尹、山南西道节度，同时带同平章事。",
      "在朝执政与外任带同平章事须按任地分读，同一称号不说明仍在原岗位。",
      {wen:"改派李宗闵领兴元",zong:"离开中枢出镇"},"wen chron zong")
event("river_dam",833,"六月","经济","河阳修治防口堰，本纪称灌田五千余顷",
      "本纪记河阳修防口堰，列五县。温造本传所述枋口堰列四县。",
      "两数来自不同史条，文献所列役工与灌田规模不能直接当作逐户记录。",
      {wen:"在位时有河阳修堰记载",zao:"本传亦载其河阳任内奏浚堰渠"},"wen zao",[skill,relief])
event("ya_in",833,"七月","经济","王涯入相，仍领盐铁等财计事",
      "本纪称王涯入相而所领盐铁如故，编年还列度支。",
      "官职和主管钱粮的使职可以并兼。各书详略不同。",
      {wen:"授王涯同平章事",ya:"入相仍管财计"},"wen chron ya",[tax])
event("song_dies",833,"七月","政治","宋申锡卒于开州，朝廷许归葬",
      "文宗纪及本传记开州司马宋申锡去世，诏许归乡安葬。同年七月崔玄亮也去世。",
      "许可归葬与开成元年的追复官爵相隔数年。",
      {wen:"准归葬",song:"去世",cui:"同月去世但另有官历"},"wen song",[eid("@v283_obj_song_case")])
event("drought_cuts",833,"闰七月","社会","久旱下诏，减膳、停乐与暂缓不急营造",
      "本纪记文宗因旱减供膳、暂停教坊乐及非急修造，另有遣出宫人和缩减廄马等条。",
      "闰月的宫中减省和正月的各地仓粮赈令，各有对象。",keys="wen",objects=[relief])
event("heir_ceremony",833,"八月","政治","文宗在宣政殿正式册命李永",
      "文宗纪八月记文宗御宣政殿册皇太子永，与上年十月下诏相隔数月。",
      "册礼同日另发有关国学、应举和诸王的敕令，可分别阅读。",
      {wen:"在宣政殿行册礼",yong:"正式受册为太子"},"wen sons chron",[heir,school])
event("school_decree",833,"八月","文化","诏设五经博士，并规定士族子弟应举前习业",
      "册礼同日，诏国子学选五经博士，公卿士族子弟次年起先入国学习业方许应明经、进士。",
      "规定针对特定家庭的子弟，实际入学和应举名单尚需查。",
      {wen:"颁国学与应举诏",yong:"其册礼当日有诏"},"wen",[school,kaicheng])
event("exam_change",833,"八月","文化","进士试法变更，本纪记先试帖经并问大义",
      "《旧唐书》本纪保存先试帖经、略问大义的规定，《资治通鉴》记李德裕请不试诗赋和诏停诗赋。",
      "同次改制有考查内容及减停科目两个方面，实际取中仍需看榜次和试文。",
      {wen:"颁进士试法",dey:"提出考查经义等见解"},"wen chron",[school])
event("princes_out",833,"八月","政治","册礼同日诏诸王出阁，授官方案后来未行",
      "本纪所录诏令拟让诸王相次出阁任州官。编年另记有关具体官职的意见未定，终于未行。",
      "可同时确认有诏和出阁方案未按拟议落实。",
      {wen:"下诏拟调整诸王安排",dey:"主张部分宗室出阁"},"wen chron",[heir,school])
event("yang_promoted",833,"八月","政治","朝廷加杨志诚检校右仆射，另遣使慰谕",
      "此前杨志诚不满改吏部尚书并留使，编年记八月另加检校右仆射。",
      "加衔与他在卢龙的节度任职相区别。此前官诰争执另有时序。",
      {wen:"另授兼衔",yang:"获加检校右仆射"},"chron yang",[eid("@v283_obj_lulong")])
event("celebration",833,"十月","文化","文宗生日改定为庆成节",
      "文宗纪记路随等进议，以十月十日生日定名庆成节，文宗同意。",
      "此前有僧道在麟德殿讲论，节名变更与礼仪实际调整须分读。",
      {wen:"准定庆成节","t_lusui":"与同僚提出改名"},"wen")
event("stone_start",833,"年内","文化","《开成石经》开始刻石",
      "西安碑林博物馆资料记石经太和七年始刻。郑覃本传载有校定经书并勒石的奏议和组织校经者。",
      "倡议、校经、刻石和开成二年刻成分属阶段。石经现藏西安碑林博物馆。",
      {wen:"在位时经籍刻石",tan:"建议校定并勒石"},"tan stone",[kaicheng,school])

chapters = {
    yong: [
        ("鲁王是怎样的身份", "李永是唐文宗长子，本传称其母为王德妃。太和四年正月封他为鲁王，文宗纪在这段还记王氏为昭仪。王爵和后来的太子名位各有诏命，母亲的宫中称号也有不同阶段。兄弟及亲属应依宗室传记核对，不能以封王推定此时储位已经确定。", "sons wen", "@v283_lu_king heir_decree", [wen,jing]),
        ("为何在立储前先换师傅", "本传叙文宗召问鲁王原来的傅和元亮，对其不能回答所问不满意，遂命庾敬休兼作王傅，又用郑肃、李践方任王府长史与司马。三人原有朝中职务，兼领王府事务。此举在六年十月立储诏以前，从官署设置可见文宗如何先安排王府教导。", "sons wen", "yong_tutors heir_decree", [wen,jing]),
        ("先前考虑过谁", "《资治通鉴》与文宗诸子传都提到文宗曾考虑敬宗长子李普，认为其谨愿。李普去世以后，储位之议一度停下。太和六年文宗才下命立鲁王永。有关李普的文字是经历和史书所述意向，不能把他生前未受的储位当作已正式册立。", "chron sons", "@v281_era heir_decree", [wen,jing]),
        ("立储诏和宣政殿册礼差了多久", "文宗纪在太和六年十月记命册李永，又在太和七年八月记宣政殿亲行册礼。前一条确认人选和名位，后一条记录仪式。册礼当日另有朝廷诏令，涉及东宫习经、国学、选举与诸王出阁。几项命令虽同载一日，执行对象和结果应依条文分别查。", "wen sons chron", "heir_decree heir_ceremony school_decree", [wen,dey]),
        ("为什么册礼还提到六经", "本纪录诏说太子正从师傅学习六经，随后拟入国学，并要求设置各经博士。经学教育牵涉东宫和国学，但任职的教师、授课内容、入学计划与进士考试并非一项事。文献可以说明朝廷准备怎样培养太子，其入学计划仍须查实际行动。", "wen sons", "heir_ceremony school_decree exam_change", [wen,tan]),
        ("庄恪是何时得的谥号", "李永没有成为皇帝。开成三年他在文宗在位时去世，宗室传收哀册，写少阳院去世、后行册谥，所用谥号为庄恪。早先的鲁王与皇太子是生前获任，庄恪为身后所定。先读两次立储材料，再核哀册，可把人物一生的身份分段。", "sons wen", "heir_decree heir_ceremony", [wen,tan]),
    ],
    zong: [
        ("进士和制科怎样同时见于履历", "李宗闵字损之，为唐宗室远支，先登进士，后与牛僧孺同应制科。本传叙其对策直陈时政，并记录朝议牵连考官。几项材料的作用不一，有获第事实，也有史家所记争执。与太和年间刘蕡制科落第并读，两人跨进士、制科的经历可各自辨认。", "zong fen chron", "dey_in @v281_exam_result", [fen,niu]),
        ("淮西行营和长庆贡举怎样进入官历", "裴度平淮西时曾奏李宗闵为幕僚，后来他入朝知制诰。穆宗朝钱徽贡举受复试，李宗闵的女婿在复试中落第，李宗闵也因所涉请托被贬。旧传把这一事件与后来嫌隙相联，史料既有任免结果，也有参与者互相指摘，不宜笼统定作固定集团。", "zong chron", "zong_out dey_in", [pei,dey]),
        ("先入相以后又曾荐谁", "李宗闵在文宗太和三年拜相，次年引荐牛僧孺由武昌入朝。朝廷同时有其他任免，李德裕后来出镇西川。旧传把某些人事决定归在彼此相排之下，读取时可先核任命日期、谁被引入及所任职，再看史家如何解释亲疏与去留。", "zong wen chron", "@v283_niu_in @v283_deyu_shu", [wen,niu,dey]),
        ("郑覃任命争论中说了什么", "太和七年郑覃任御史大夫。编年在此旁记朝中议论，李宗闵肯定郑覃与殷侑通经，对其议论有保留，李德裕则说皇帝希望听他们发言。各人所说见于编年转述，不等于任命诏文。此次朝议与后来李宗闵离中书在同年，但须分别核对。", "chron zong tan", "tan_censor zong_out", [wen,dey,tan,yin]),
        ("为何出为节帅仍有同平章事", "太和七年六月文宗使李宗闵出为兴元尹、山南西道节度使，官书仍列同平章事。这是外镇任命所带官衔，不能照此前在京处理朝议理解。兴元在李绛、温造、李载义之后另有接任。将所在地与官名一起看，读者才能辨认是朝中职位还是外任。", "zong wen chron", "zai_hedong zong_out", [wen,zai,dey]),
        ("朋党之说怎样核查", "《旧唐书》李宗闵本传多以党争叙人事，对归附、排挤和荐举作了自己的解释。具体可核的还有李德裕二月入相、郑覃五月或六月改御史大夫，以及宗闵六月出镇。把可查的官命放在前，再读列传与编年对原因的说明，便于分辨事实和评价。", "chron wen zong tan", "dey_in tan_censor zong_out", [wen,dey,tan]),
    ],
    tan: [
        ("监察、州府与侍讲是不同职掌", "郑覃由弘文馆校理等职入仕，曾任谏议大夫、京兆尹，文宗朝又作侍讲学士。谏议大夫可以向朝廷陈政，京兆尹掌京畿事务，侍讲则为宫中讲经。不同官职会改变接触政务的方式，读石经之前可先看他何以能为朝廷讲论典籍。", "tan wen", "tan_censor school_decree", [wen,yong]),
        ("宫廷讲经为何会牵动任用", "本传说李宗闵曾不满郑覃在禁中言事，奏罢侍讲，文宗后来还召他。编年同时记宰相如何评价郑覃和殷侑。一方说明经学素养，一方说明朝廷是否愿听意见。几条都是史书所传的政治过程，不能把后来的官命归于单一私人关系。", "tan chron zong", "dey_in tan_censor zong_out", [wen,dey,yin,zong]),
        ("御史大夫一任如何核月", "郑覃由工部尚书任御史大夫，《旧唐书》本纪和《资治通鉴》记六月，本传作五月。可以确定的是李德裕入相之后郑覃任监察长官，预先的侍讲任事另计。本传述及争论未必逐日，相关读法保留不同月次，避免把其中一种写作唯一日期。", "wen chron tan", "dey_in tan_censor", [wen,dey,zong]),
        ("勒石之前为何先校定经籍", "本传载郑覃上奏经籍文字传写多误，建议召博学者校正，效法后汉写刻经书置太学。校经会涉及采用文本、核对异字和负责的官员，勒石是校定后的工作。郑覃所说经学主张和谁实际书写石面都可再据文献查，不宜把多人工作统称为他写了所有字。", "tan stone", "school_decree stone_start", [wen,dey]),
        ("石经始刻和落成怎样相接", "西安碑林博物馆资料记太和七年始刻、开成二年完成。文宗七年八月诏令又提出国学博士与考试要求，可和石经并读。前者记刻石年代，后者记录学校和取士政策，不能以其中一事代替另一事。现存实物可以帮助读者把制度叙述与经文载体联系起来。", "wen tan stone", "exam_change stone_start @v43t_kaicheng_stone", [wen,yong]),
        ("从经籍到教与考要经过哪些环节", "郑覃传还记后来请置博士、给禄及校定经字。国学师职关乎传习，试法规定关乎如何应举，碑刻则保留文本。三者可以互相参看。今日从遗珍进入开成石经，仍可回到太和阶段的讲官、议政与书籍校定，免将不同年代的提议和完成日期合在一起。", "tan wen stone", "school_decree exam_change stone_start", [wen,yong,dey]),
    ],
    yan: [
        ("从太常散吏到编辑新礼", "王彦威出自太原，少时通三礼，入京后曾在太常任事。传记说他搜集隋以来朝廷礼仪沿革，按吉凶等门类编成《元和新礼》。这是整理既有典礼记录，日后的史馆修撰和度支图又有不同材料。由著述可回看一个礼官怎样接触官署档案。", "yan wen", "historians @v283_court_record", [wen,xiu]),
        ("宪宗庙号为何交礼官议", "宪宗去世后曾有人建议尊称祖，王彦威按旧制认为宜称宗，《旧唐书》记朝廷从其议。庙号论证引用前代制度，也涉及唐朝本朝先例。此事在王彦威任太常官时发生，从奏议可读到如何援引先例，再看他后来如何从礼官转为史官。", "yan wen", "historians", [wen,xiu]),
        ("四位修撰同任意味着什么", "太和六年七月，王彦威与杨汉公、苏涤、裴休同任修撰。文宗纪以往往仅两三人指出当时有人非议任员过多。四人同任是可核的名单，具体每人在何书何卷所用材料则不见本条。史馆工作与上年要求中书门下按季送时政记也宜分别看。", "yan wen xiu", "@v283_court_record historians", [wen,xiu]),
        ("由史官调任和后来的入度支", "文宗纪记太和六年十月王彦威因论一案被改授河中少尹。传记后又记他审看钱谷簿书、汇成度支图。史馆、地方任职和财计官职按年递变。后来的统计性记载不应当成他仍在史馆之时写出的逐城实录，也不应由转任推定一切与某案相关。", "yan wen", "historians yan_out", [wen,xiu]),
        ("《供军图》为什么要分列款项", "本传所录《供军图》叙各镇兵额、租赋以及上供、留州和留使钱物。兵员与财赋覆盖的时段有别，图的用意是向皇帝说明供军所需。读者可以用天平奏请和平卢两税两条检验地方上供的不同口径，不能把图中统计从各年代摘出来直接相加。", "yan wen yin", "pinglu_tax tianping_remit ya_in", [wen,yin,ya]),
        ("礼书、史书和财计图各留下什么", "《元和新礼》据仪礼材料分类，史馆依文书撰史，财计图旨在解释国家用度。三类记载后来都与王彦威相关，但生成方式不同。比较相同的官署名称在诏令、史书、图记中怎样被使用，可帮助读者分清季度档案、后来整理的典章和某年所记经费。", "yan wen", "historians dry_store pinglu_tax", [wen,xiu,yin]),
    ],
    xiu: [
        ("两场考试怎样留下不同记录", "裴休字公美，河内济源人。后来同兄弟登进士，裴休又应贤良方正。《资治通鉴》太和二年录他为中第者之一。刘蕡同场写策而落第，裴休进入录取名单。进士与制科各有考试途径，这一段可以在人物长读和制科放榜事件之间来回核对。", "wen xiu chron fen", "@v281_exam_result historians", [wen,fen]),
        ("在宋申锡案中为什么见到他", "太和五年宋申锡被告发，史书记崔玄亮等人请将案交外廷，裴休列在同时进言者之中。此时他以补阙身份参与意见。是否查实和最后如何处分，仍要查宋申锡本传及文宗纪。这里能核见的，是裴休参与请求复核，尚不足以知道他单独说了哪些话。", "song chron wen xiu", "@v283_cui_review @v283_song_exiled", [wen,song,cui]),
        ("为何与王彦威同见史馆名单", "太和六年七月裴休任史馆修撰，王彦威等三人同列。文宗纪还记时论觉得名额太多。裴休本传将监察御史、右补阙及修撰连记。把列传官历和本纪的同日任命相互参照，可以知道他与谁同时受命，仍未能逐篇确定个人撰写的部分。", "xiu yan wen", "historians", [wen,yan]),
        ("史馆官和盐铁转运使之间隔了多久", "裴休曾在会昌间历任州郡，大中初才领盐铁转运，随后入相而领使如故。他在文宗朝作史官与后来主持江淮漕运相隔多年。要查某项漕运建议，应从本传进入大中时期，不能把当时那套钱粮办法提前到太和六年任修撰的时候。", "xiu wen", "historians ya_in", [wen,ya,yan]),
        ("后来漕运整顿有哪些账目", "裴休本传写他让沿河县令参与督漕，调查沉舟、迟到和环节中的侵取，奏行漕运新条，又另有税茶办法。文书中的运量和费用都是特定时期的数字。与太和时王涯等人分掌盐铁、东南上供的材料相比，可看到转运制度和地方责任发生变化。", "xiu wen ya", "ya_in pinglu_tax", [ya,yin]),
        ("奏称运量增加能说明到什么程度", "本传以到仓米数和沉船记事说明漕务变化，数字按在任数年合计。各年水运、不同仓口和路途损耗并无同一份完整账册。读具体成果时，可以承认奏报展示了改动，又把史书转述、民间实际负担和后人的评价分开，避免轻易推广到其他年份。", "xiu yan", "historians ya_in", [ya,yan,wen]),
    ],
    dey: [
        ("入相后为什么同日议及考试和宗室", "李德裕自西川归朝后入相，建议进士改重经义及论议，也建议年长或属疏的宗室有机会出阁。文宗在册太子同日颁相关诏令。编年又记诸王出阁的授官议未定而罢。先看提出、颁诏，再看实际实行，就能读出两类政务各自走到哪里。", "chron wen dey", "dey_in exam_change princes_out", [wen,yong,zong]),
    ],
    yin: [
        ("从义昌调天平以后为何又有上供奏请", "殷侑曾在沧州任事，太和六年改领天平，后来请从七年起上供郓、曹、濮三州钱粟。两次任地不同，沧州战后赋入逐步负担驻军，与天平重新划出部分两税、榷酒等上供不能按同一账目。", "yin wen", "yin_tianping tianping_remit pinglu_tax", [wen,ya]),
    ],
    yang: [
        ("从吏部尚书到右仆射为何两次发诏", "太和七年唐廷先给杨志诚改检校官衔，卢龙留使并让官告，八月另加检校右仆射。节度实际任职与等级荣衔各有手续，此时朝廷的让步应和先前他在军中逐帅、先为留后后授节度分开读。", "chron yang", "yang_appointment lulong_envoys yang_promoted", [wen,zai]),
    ],
}

event("yan_out",832,"十月","政治","王彦威由谏议大夫出为河中少尹",
      "本纪记王彦威因论上官兴案改授河中少尹，七月兼修史馆在先。",
      "诏中所载缘由与实际案情须分读，本条能确认的为任免。",
      {wen:"下令改任",yan:"由谏职改到河中"},"wen yan",[archives])
for pid,sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v284_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=evidence(keys)))
    extend(article,"sources",[source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

period = "太和六至七年"
relations = [
    (yong,"其长子，先封鲁王，后为皇太子","其父，命择师并册立为储","先立储诏，后行宣政殿册礼。","sons wen chron"),
    (zong,"先任相后出镇兴元的朝臣","在位时任相及改任兴元的皇帝","出任山南西道节度使仍带同平章事。","zong wen chron"),
    (tan,"由工部改任御史大夫、后来主持校经刻石的朝臣","听经并命其任监察长官的皇帝","本纪、编年与本传月次不同。","tan wen chron stone"),
    (yan,"被任史馆修撰的谏议大夫","命四人同任史馆修撰的皇帝","后来有《度支占额图》《供军图》。","yan wen"),
    (xiu,"从制科中第到任史馆修撰的言官","任其兼史馆修撰的皇帝","同任四人中有王彦威。","xiu wen chron"),
    (yang,"与朝廷争检校官衔的卢龙节帅","先授一衔、后改加右仆射的皇帝","八月另加官衔。","yang chron"),
]
related = {pid for pid,*_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or row["from"] != wen or row["to"] not in related]
for pid,role,inverse,note,keys in relations:
    data["associations"].append({"from":wen,"to":pid,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
extend(tables["reignContexts"][wen],"people",[pid for pid,*_ in relations])
extend(tables["reignContexts"][wen],"sources",list(refs.values()))
if not any(row["from"] == yong and row["to"] == wen and row["kind"] == "father" for row in data["familyLinks"]):
    data["familyLinks"].append({"from":yong,"to":wen,"kind":"father","sources":evidence("sons wen"),"note":"李永为文宗长子。"})
old = tables["events"]["v283_lu_king"]
extend(old,"people",[yong])
old["peopleRoles"][yong] = "获封鲁王"
extend(old,"sources",evidence("sons"))
extend(old,"objects",[heir])
extend(tables["objects"][kaicheng],"people",[tan])
extend(tables["objects"][kaicheng],"sources",evidence("tan stone"))
for key,ids in [
    ("v283_court_record",[archives]),("v283_zao_canal",[skill]),("v283_tax_request",[relief]),
    ("v281_exam_result",[school]),
]:
    extend(tables["events"][key],"objects",ids)

data["version"] = 258
path.write_text(json.dumps(data,ensure_ascii=False,indent=2) + "\n")
