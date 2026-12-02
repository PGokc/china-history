#!/usr/bin/env python3
"""Connect the Tanglong succession, Jingyun government and early Xuanzong court."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (210, 211)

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

zhong, shang, rui, xuan = "t_zhongzong", "t_shangdi", "t_ruizong", "t_xuanzong"
wei, tai, waner = "t_empresswei", "t_taiping", "t_shangguan_waner"
yao, guo, jun = "t_yaochong", "t_guoyuanzhen", "t_li_chongjun"
liu, song, fu = "t_liuyouqiu", "t_songjing", "t_li_chongfu"
bell, grave = "v237_obj_jingyun_bell", "v60_obj_shangguan"
refs = dict(annals="v43t_jts7", xuan="v43t_jts8", t209="v236_t209", sons="v236_sons",
            epitaph="v236_epitaph", tibet="v236_tibet", guo="v235_guo")
sources = index("sources")
for key,title,url,note in [
    ("t210","《资治通鉴》卷二百一十·唐纪二十六","https://zh.wikisource.org/wiki/資治通鑑/卷210",
     "载重福之变、景云用人、监国条款、传位和两次政务权限调整。"),
    ("liu","《旧唐书》卷九十七·刘幽求传","https://zh.wikisource.org/wiki/舊唐書/卷97#劉幽求",
     "记唐隆时拟制、睿宗朝任官及获罪复起。"),
    ("song","《旧唐书》卷九十六·宋璟传","https://zh.wikisource.org/wiki/舊唐書/卷96#宋璟",
     "记武周至开元时任官与议政，含与姚元之共事及出任州刺史。"),
    ("bell","宝鸡市文物局｜景云铜钟","https://wwj.baoji.gov.cn/col1892/col17273/202505/t20250521_1150476.html",
     "著录原为景龙观铸钟、钟体铸模痕迹、李旦铭文及西安碑林收藏情况。"),
    ("catalog","陕西省文物局｜一级文物名录","https://wwj.shaanxi.gov.cn/sy/dtyw/tzgg/jgsw/202506/P020250623566794161850.pdf#page=109",
     "名录著录唐景云铜钟，收藏单位为西安碑林博物馆。"),
    ("dao","《唐会要》卷五十·道观","https://zh.wikisource.org/wiki/唐會要_(四庫全書本)/卷050",
     "按坊记景龙观、金仙观与玉真观，可分辨名称及所处街坊。"),
]:
    refs[key]=f"v237_{key}"
    put("sources",sources,refs[key],title=title,url=url,note=note)

people = index("people")
for pid,name,call,summary,note,parent,keys in [
    (liu,"刘幽求","参与唐隆政变，随后参与朝廷议政","原任县尉，唐隆时参与拟制，支持睿宗复位及李隆基受立。玄宗即位后曾被流放，又获召用。","列传所列制敕数量是史书记数。",None,"liu t209 t210"),
    (song,"宋璟","两度参与议政，曾反对斜封官","武周时期任御史官，中宗时一度出任州刺史，睿宗朝与姚元之建议罢斜封官，后来再在开元朝任相。","与他共事的姚元之即姚崇。",None,"song t210 v236_t208 xuan"),
    (fu,"李重福","中宗第二子，封谯王","在中宗复位后先后外任，至睿宗复位后入洛阳起兵，未能取得东都军队支持。","史籍没有留下可核实的生母姓名。",zhong,"sons t209 t210"),
]:
    put("people",people,pid,name=name,call=call,summary=summary,note=note,parent=parent,
        kind="人物",dynasty="tang",era="武周至唐睿宗、玄宗初年",temple="",reign="",sources=evidence(keys))

rows=[
    ("death",710,"景龙四年六月2日","政治","唐中宗在神龙殿去世",
     "本纪记李显六月死于神龙殿，韦皇后先总理政务，朝廷随后发丧。关于中宗之死，传记及编年书另有韦氏一方谋害的叙述。",
     "地点、月份与继承次序可核。现存材料无法独立查证毒害的具体过程，宜保留史书的叙述归属。",
     {zhong:"在神龙殿去世",wei:"发丧前已过问政务"},"annals t209",[]),
    ("accession",710,"唐隆元年六月7日","政治","李重茂即位，韦太后临朝",
     "中宗去世后，温王李重茂先成为皇太子，随后即帝位，韦氏以太后身份临朝。《通鉴》还记太平公主与上官婉儿参与拟遗制，之后相王辅政安排被改变。",
     "发丧、改元唐隆和少帝即位是先后发生的朝廷手续。旧史保留的遗制草拟与实际施行安排有差别。",
     {shang:"由温王受立并即位",wei:"临朝摄政",rui:"拟议中的辅政者",tai:"参与拟遗制",waner:"参与拟遗制"},"annals t209 sons",[]),
    ("coup",710,"唐隆元年六月20日","政治","李隆基与太平公主发动唐隆政变",
     "李隆基联合太平公主一方及部分宿卫发动政变，韦太后、安乐公主与上官婉儿等遇害。事后李重茂暂仍在帝位。",
     "唐隆政变和少帝传位相隔数日。上官婉儿的墓志另记她在同年八月安葬及太平公主遣使吊祭。",
     {shang:"政变发生时在位",xuan:"参与发动政变",tai:"与李隆基一方协力",wei:"在政变中遇害",waner:"在政变中遇害",liu:"参与其事并拟制",rui:"事后奉少帝慰谕"},"t209 annals xuan epitaph liu",[grave]),
    ("restore",710,"唐隆元年六月24日","政治","李重茂传位，睿宗再即帝位",
     "唐隆政变后，太平公主与刘幽求等推动传位。李重茂让位于叔父李旦，李旦再次即帝位，重茂恢复温王名号。",
     "李旦第一次在位结束于690年。这次由少帝传位，与稍早的政变和稍后的立太子各有记载。",
     {shang:"让位后复为温王",rui:"第二次即帝位",tai:"在殿上推动传位",liu:"向宗王陈述复位建议",xuan:"参与劝相王受位"},"t209 annals sons liu",[]),
    ("prince",710,"710年六月27日","政治","李隆基受立为皇太子",
     "睿宗再即位后议储。长子宋王李成器请求让位，刘幽求等建议立在唐隆政变中有功的李隆基，《通鉴》载睿宗六月下制立李隆基为太子，《旧唐书》本纪另记七月行册礼。",
     "朝廷讨论涉及嫡长次序及政变功劳。传记记载的辞让话语、下制和随后举行的册礼各有依据。",
     {rui:"下命立太子",xuan:"受立为太子",liu:"建言立李隆基"},"t209 annals xuan liu",[]),
    ("luoyang",710,"景云元年八月","政治","谯王李重福在洛阳起兵失败",
     "李重福从均州赴东都，谋取屯营兵而未获响应。东都留守官员与洛州军应对，李重福败走，后溺死。",
     "朝廷对洛阳的控制依赖当地留守、州官和驻军。李重福阵营以宗室名位为号召，未得到足以控制东都的支持。",
     {rui:"在位时处置东都事件",fu:"入洛阳起兵"},"t210 sons annals",[]),
    ("cancel",710,"景云元年八月","经济","睿宗罢停先朝斜封官",
     "姚元之、宋璟和御史大夫毕构请求罢去绕过常规程序任命的斜封官，睿宗采纳。编年书称罢停涉及数千人。",
     "争议涉及吏部能否按常程核验任官，也牵动已获任者的品秩与俸给。次年朝廷又改变处分。",
     {rui:"批准罢停",yao:"建言罢斜封官",song:"共同建言"},"t210 song annals",[]),
    ("dig",710,"景云元年十一月","文化","中宗入葬定陵，朝议不祔葬韦后",
     "朝廷在定陵安葬中宗。韦太后在唐隆政变后被处置，朝议不让她祔葬，另追谥中宗早年的英王妃赵氏，并以衣物招魂祔葬。",
     "合葬与祔葬的安排体现朝廷对死者身份与礼遇的处理。史书没有记下赵氏遗骸的确切下落。",
     {zhong:"葬于定陵",rui:"在位时办理中宗丧葬",wei:"朝议不予祔葬"},"t210 annals",[]),
    ("yaozhou",710,"景云元年","军事","唐廷在姚州营城，引发地方反抗",
     "李知古在姚州动员剑南兵营城，并主张加重征税。地方首领傍名联合吐蕃反抗，李知古被杀，姚州与巂州间一度道路不通。",
     "营城、设州县与征收涉及边地居民的负担。治所与道路阻断可由编年史了解，地方部众的经历多由唐方转述。",
     {rui:"在位时发生姚州冲突"},"t210 tibet",[]),
    ("mon",711,"景云二年二月","政治","睿宗命太子李隆基监国",
     "睿宗命太子处理六品以下任命和徒罪以下刑狱。四月又扩大太子参与范围，军旅、死刑与高品官任命仍须先商议再上报。",
     "监国的权限在同一年内发生变化。对照二月和四月诏令可见皇帝与太子怎样分办日常与重大事务。",
     {rui:"先后下达监国诏命",xuan:"受命掌理部分政务"},"t210 annals xuan",[]),
    ("reopen",711,"景云二年二月","经济","朝廷准许量材叙用部分斜封官",
     "罢停后，朝臣对撤销先帝任命的影响提出异议，太平公主也有建言。睿宗下诏允许已停任者按才重新叙用。",
     "诏令改变了此前一律罢停的做法。重新叙用仍有程序，个别官员是否复职须看后续任命。",
     {rui:"下诏量材叙用",tai:"参与建言"},"t210 song",[]),
    ("downgrade",711,"景云二年二月","政治","姚元之与宋璟出任州刺史",
     "姚元之、宋璟建议调整宗王与太平公主的驻地和宿卫职务。太平公主得知后责难太子，睿宗随后将姚、宋分别外放申州和楚州。",
     "两位宰相的地方任命与太子监国、宗室安置相近。此后的开元任相另有年月。",
     {rui:"改任两位宰相",tai:"反对有关宗室的安排",xuan:"储位与此事相连",yao:"出为申州刺史",song:"出为楚州刺史"},"t210 song annals",[]),
    ("dao",711,"景云二年五月","社会","睿宗改封金仙、玉真公主并置道观",
     "睿宗为两位入道公主安排道观。编年书记营建占用民居，魏知古、李乂等提出劝谏。《唐会要》把两观都记在长安辅兴坊。",
     "敕置、改封和实际建成可分开追查。史书所记扰民与徙居问题，关系到都城坊内土地的分配。",
     {rui:"为两位女儿置观"},"t210 annals dao",[]),
    ("circuit",711,"景云二年六月","政治","朝廷设二十四都督纠察州官",
     "朝廷增置都督纠察地方刺史以下官员，洛州和近畿部分州有例外。朝臣认为军事与监察权集中于一人风险过高，后来朝廷罢去相关安排。",
     "此举与分道按察相邻。读唐代地方监察时，应区分官署设置、例外辖区与制度持续时间。",
     {rui:"在位时推行监察调整"},"t210 annals",[]),
    ("bell",711,"景云二年","文化","景龙观铸景云钟",
     "长安崇仁坊景龙观所用铜钟铸于景云二年。睿宗李旦撰书铭文，文辞述及道观及铸钟。现藏西安碑林博物馆。",
     "钟的通行名取自铸造纪年，景龙观是原安置处。钟铭和钟壁留下的铸痕可分别阅读。",
     {rui:"撰写并书写钟铭"},"bell catalog dao",[bell]),
    ("lengxing",712,"延和元年六月","军事","幽州唐军在冷陉败于奚军",
     "孙佺接掌幽州后与奚首领李大酺交战，唐军大败。孙佺与周以悌被俘，战事又牵涉默啜的突厥政权。",
     "同一时期朝廷既有与北方诸部的婚议，也有边将出兵。将谈判与战事放在同一条时间轴上，可以看见两者并行。",
     {rui:"在位时发生冷陉之败",liu:"此前推荐孙佺接掌幽州"},"t210 annals",[]),
    ("abdication",712,"延和元年七月至八月","政治","唐睿宗传位，李隆基即帝位",
     "七月睿宗下传位诏，八月李隆基即位，李旦为太上皇。三品以上任命与重大刑政仍由太上皇决定，其余政务由新帝处理。",
     "在位称号和政务权限同时发生变化。先天元年的分权与次年政变后的归政是两步。",
     {rui:"传位后保留重大政务权限",xuan:"即位后处理日常政务"},"t210 annals xuan",[]),
    ("exile",712,"先天元年八月","政治","刘幽求获罪，流放封州",
     "刘幽求与宿卫将领谋对付太平公主一方。计划泄露后，刘幽求入狱。玄宗以旧功为其说情，最后流放封州。",
     "玄宗即位后仍与太上皇分掌政务。制书和处分记录可用来理解刘幽求的处境怎样改变。",
     {xuan:"为刘幽求申说旧功",tai:"被刘幽求一方视为政治对手",liu:"获罪流放"},"t210 liu xuan",[]),
    ("balhae",713,"先天二年二月","政治","唐册大祚荣为渤海郡王",
     "中宗时已遣张行岌与大祚荣联络。玄宗朝册大祚荣为渤海郡王，并以其所部置忽汗州，命他兼都督。",
     "册封是唐廷确认往来的方式。大祚荣此前已有政权基础，册封的名号和他在当地的实际治理需要分别理解。",
     {xuan:"在位时遣使册封"},"t210 xuan",[]),
    ("farm",713,"先天二年五月","经济","朝廷因农忙暂停修缮大明宫",
     "大明宫修缮未完，朝廷以农事正忙为由下敕停工，待闲月再议。修缮工程需要调配工匠、役力和物料。",
     "停役诏留下了朝廷在农时与宫殿营建之间的取舍。工程复工情况需要另查其后记载。",
     {xuan:"在位时下敕暂罢营建"},"t210",[]),
    ("xiantian",713,"先天二年七月3日","政治","玄宗在先天政变中处置太平公主一方",
     "玄宗在魏知古告发之后发动行动，窦怀贞、岑羲、萧至忠等被处置。太平公主随后被赐死。旧史对公主一方预谋的叙述来自政变后的政治环境。",
     "可以核对处置对象、先后日期与随后归政诰令。对各方动机和未实施的行动应保留证据界限。",
     {xuan:"发动行动",rui:"闻变后登承天门楼",tai:"事后被赐死",guo:"参与处置并向太上皇奏报"},"t210 xuan annals guo",[]),
    ("return",713,"先天二年七月4日","政治","太上皇将军国政刑交由玄宗处置",
     "玄宗发动先天政变的次日，李旦颁诰，军国政刑此后由皇帝处置，同日迁居百福殿。",
     "这道诰令撤去先天元年由太上皇保留的重大政务权限。传位、即位与归政可据各自诏书来读。",
     {rui:"下诰交出重大政务权限",xuan:"自此处置军国政刑"},"t210 annals xuan",[]),
]

events=index("events")
ids={"accession":"v43t_tanglong_accession","coup":"v43t_tanglong_coup",
     "abdication":"v43t_ruizong_abdication","xiantian":"v43t_xiantian"}
for key,year,date,category,title,body,impact,roles,keys,objects in rows:
    eid=ids.setdefault(key,f"v237_{key}")
    put("events",events,eid,sortYear=year,year=date if date.startswith(str(year)) else f"{date}（{year}）",title=title,body=body,
        impact=impact,kind="历史事件",category=category,people=list(roles),peopleRoles=roles,
        sources=evidence(keys),objects=objects)

objects=index("objects")
put("objects",objects,bell,title="景云钟",subtitle="从景龙观铜钟读唐睿宗的铭文与长安铸造",
    body="先看钟身\n\n钟口外张，钟身纹带将图像分区，格内可辨飞天、禽鸟与兽形。部分接缝能看到分块铸模留下的痕迹。纹样和接缝都是实物上可观察的细节。\n\n一口钟上的两个年代名称\n\n景龙观位于唐长安崇仁坊。钟在睿宗景云二年铸造，所以馆藏称景云钟。景龙是中宗的年号，景云是睿宗的年号。道观名称和钟的铸造纪年各有所指。\n\n李旦留下的文字\n\n铭文见于钟身，文与字均归于睿宗李旦。它记道观、造钟与信仰用语，可以与《唐会要》的坊里记录并读。有关睿宗梦见祥瑞的故事属于传说。",
    note="原器藏于西安碑林博物馆。宝鸡市文物局的图文可供对照钟体。",
    people=[rui],sources=evidence("bell catalog dao"),dynasties=["tang"],symbol="bell")

chapters={
    liu:[
        ("县尉怎样进入朝廷","刘幽求是冀州武强人。武则天圣历年间应制举，任阆中县尉，离任后又任朝邑尉。传记记他在神龙政变后曾向敬晖等人提出看法。见于人物传的预警可能带有事后回顾色彩，和可以按年月核对的任官记录应分开读。","liu t209","@v43t_shenlong",[zhong]),
        ("唐隆政变中的制敕","中宗死后，刘幽求参与李隆基、太平公主一方的行动。列传把当天集中拟写的制敕归于刘幽求，并记他因功授中书舍人、参知机务。由这两项可以看到，政变中的职分还有起草命令和让新的人事安排得到传达。","liu t209","coup",[xuan,tai,shang]),
        ("少帝让位前的劝进","政变后李重茂暂仍在位。刘幽求向宋王李成器、平王李隆基陈述由相王接位的主张。史书也记少帝传位时他在殿上答话。这些对话以传世编年为据，正式皇位变化则要看传位制及当日睿宗即位的记载。","liu t209 annals","restore",[shang,rui,tai]),
        ("由议储到参与景云政务","李旦复位后议储，刘幽求支持李隆基。睿宗同意立李隆基为太子。景云朝官员多次调整，刘幽求又任侍中。把支持立储和随后参与政务分别记录，可以看到他先后同新皇帝、东宫和其他大臣发生联系。","liu t209 t210","prince",[rui,xuan]),
        ("玄宗即位后为何仍遭流放","刘幽求在玄宗即位后进入宰相班列。由于试图动用宿卫处置太平公主一方，事发后下狱。朝廷最终处以流放，玄宗曾以此前功劳为他申说。此时太上皇仍掌部分大政，影响官员命运的权力结构并未随新帝登基立即改变。","liu t210 xuan","abdication exile",[rui,xuan,tai]),
        ("归来任相与再次出州","先天政变后，刘幽求被召回朝。随后一度任尚书左丞相，不久转太子少保，又出任地方官。列传记他在调任途中去世。将唐隆后的升迁、封州流放和开元初再任合读，可以看清数次不同的任免缘由和诏令背景。","liu t210","xiantian return",[xuan,yao]),
    ],
    song:[
        ("从河北家乡到御史台","宋璟籍贯邢州南和，登进士第后进入官场。武周时历官，曾任御史中丞，参与纠察与案件议论。唐代列传常以奏对表现官员如何办案和进言，可结合同年官职分辨他是以御史身份纠劾，还是以后在中书门下参与政务。","song","cancel",[yao]),
        ("中宗朝一次要求审理的奏对","韦月将上书告武三思，中宗怒，宋璟请求由有司查审。编年史记他当面争执，后来外任贝州。陈告中的宫廷指称有其叙述立场，事件可核的部分包括宋璟主张审理以及朝廷后来作出的处分。列传还记河北水灾时，他拒绝武三思的使者在贝州征收封邑租赋。","song v236_t208","@v236_five",[zhong]),
        ("与姚元之建议罢斜封官","睿宗复位后，宋璟与姚元之、毕构请求罢先朝斜封官。斜封是绕过常规程序的授官方式。大批官员停任后，朝中又有人认为直接撤销先帝任命会造成怨望。次年下诏量才叙用，说明处分有后续变化。","song t210","@v236_appointments cancel reopen",[rui,yao,tai]),
        ("宗王安置与东宫安全","宋璟与姚元之主张调整宗王职务及太平公主居处，希望减轻围绕储位的争执。睿宗不同意将妹妹远置东都，部分职务另作安排。宋璟与姚元之随后离开中枢，宋璟改任楚州刺史。","song t210","mon downgrade",[rui,yao,tai,xuan]),
        ("离开中枢后的地方任职","宋璟的列传继续记录地方职任，包括玄宗时任广州都督。京师任命与地方实务在传记中以不同方式保存。前者常有官名和日期，后者常用一两类施政来说明评价，需要逐事核查，不能把几处州的治理泛作一个故事。","song xuan","downgrade",[xuan]),
        ("开元再任宰相","玄宗开元年间再用宋璟为相。他后来与苏颋共事，讨论法度与日常政务。后世常把他与姚崇并称，但两人在开元的主要宰相任期先后不同。只有放回景云年间，才能看到他们早先共同进言罢斜封官的那段经历。","song xuan t210","cancel @v43t_kaiyuan_governance",[xuan,yao]),
    ],
    fu:[
        ("中宗次子的几次封爵","《旧唐书》把李重福列为中宗次子，先封唐昌王，继封平恩王，又进封谯王。哥哥李重润曾是皇太孙，弟弟李重俊后来被立为太子。几种名号各有授予时间，亲属排行也不能说明当时谁已获朝廷确认为继承人。","sons annals","@v236_heir",[zhong,jun]),
        ("从京师到均州","李显复位后，李重福先任濮州、后转均州。《旧唐书》将此与韦皇后提出的指控相连，又记他被防守、不能正常处理州事。在史书中有刺史称号，和实际获准办理州务是不同状态。了解这一点可以解释何以他后来上表请归。","sons t209","@v235_enthrone",[zhong,wei]),
        ("南郊赦令后的上表","709年中宗祭南郊并大赦，传记记李重福以他人能够放还而自己不得归为由上表。他试图援引赦令请求朝见，没有得到答复。奏表保留的是当事人对自身处境的说明，也显示一般赦令的范围和个案处理可能不同。","sons t209","@v236_rites",[zhong,wei]),
        ("京师换了皇帝之后","中宗去世，韦太后曾遣官兵防备李重福。睿宗即位后改任他为集州刺史。列传又记张灵均等劝他利用宗室身份去东都。判断局势要把少帝的正式即位、睿宗受位和重福后来的主张分开读。","sons t209 t210","accession restore",[shang,rui,wei]),
        ("洛阳留守和驻军没有响应","李重福抵达东都后，一度有人跟从。他试图取得屯营兵，遭到拒绝。编年书点出洛州长史崔日知和留台官员李邕等人各自的应对。事情发生在洛阳，处理者也包括当地常驻官员，不能只从长安的继位经过推断结果。","sons t210","luoyang",[rui]),
        ("失败与事后诏命","起事失败后，李重福离开洛阳城区，在被搜捕时溺死。睿宗诏书一面公布处置的理由，一面许以相应礼仪收葬。官方列传保留这一诏命。它能说明朝廷如何对外定性，至于支持者如何理解皇位次序，还须对读各自的说辞。","sons t210 annals","luoyang restore",[rui,shang]),
    ],
    shang:[
        ("从中宗去世到温王即位","中宗死于神龙殿后，温王李重茂先被立为太子。发丧、改元唐隆以及重茂即位各有日次。关于相王辅政，编年史保存了草拟遗制与后来改定的不同安排。","sons annals t209","death accession",[zhong,wei,waner,rui]),
        ("政变与退位相隔数日","唐隆政变后，李重茂暂仍在帝位，曾与相王同在安福门慰谕。之后在太极殿传位给叔父，恢复温王封号。其短暂在位可以从本人获立、政变和传位三个节点读清。","sons t209 annals","coup restore",[rui,tai,xuan]),
    ],
    rui:[
        ("斜封官的罢停和再用","复位后睿宗同意姚元之、宋璟与毕构的建议，罢停先朝斜封官。次年听取不同意见，许停任者量材叙用。两次诏令各有对象和程序。","t210 song","cancel reopen",[yao,song,tai]),
        ("监国、传位与最后归政","711年李隆基的监国权限先后调整。712年睿宗传位，仍掌高品官除授与重大刑政。713年先天政变次日又下诰将军国政刑交给玄宗。三份不同阶段的安排可据诏命对读。","t210 annals xuan","mon abdication xiantian return",[xuan,tai]),
    ],
    xuan:[
        ("新帝与太上皇分掌政务","玄宗受禅即位后处理日常政务，三品以上任命与重大刑政仍归太上皇。到次年七月，先天政变后太上皇颁诰才改变这种安排。","t210 annals xuan","abdication xiantian return",[rui,tai]),
    ],
    tai:[
        ("唐隆年间先议辅政再议传位","中宗去世，太平公主和上官婉儿参与拟遗制，拟由相王参谋政事。辅政安排后来被改动。唐隆政变后公主又推动少帝传位，前后涉及两次不同的安排。","t209 annals epitaph","accession coup restore",[shang,rui,waner,xuan]),
    ],
}

articles=index("articles","person")
for pid,parts in chapters.items():
    if pid not in articles:
        put("articles",articles,pid,title=people[pid]["name"],dek=people[pid]["summary"],sections=[],sources=[])
    article=articles[pid]
    article["sections"]=[part for part in article["sections"] if "_v237_" not in part["id"]]
    for number,(title,body,keys,related,figures) in enumerate(parts,1):
        links=[eid[1:] if eid.startswith("@") else ids[eid] for eid in related.split()]
        article["sections"].append(dict(id=f"{pid}_v237_{number}",title=title,text=body,kind="史实与解读",
                                        people=figures,events=links,sources=evidence(keys)))
    article["sources"]=unique(article["sources"]+[sid for part in article["sections"] for sid in part["sources"]])
    people[pid]["sources"]=unique(people[pid]["sources"]+article["sources"])

period="唐隆至先天"
associations=[
    (shang,liu,"推动传位的大臣","传位于相王的少帝","刘幽求参与唐隆政变和之后的传位。","t209 liu"),
    (shang,tai,"参与拟遗制与推动传位的姑母","由温王即位、后让位的侄子","太平公主先后参与拟制和传位。","t209 sons"),
    (shang,waner,"参与拟遗制的宫中女官","中宗死后即位的温王","上官氏参与草拟遗制，后遇害。","t209 epitaph"),
    (rui,liu,"推动其复位的大臣","唐隆后参与劝进的皇帝","又与立储议论有关。","liu t209"),
    (rui,song,"建言罢斜封官的宰相","用其参与景云政务的皇帝","宋璟后来出任楚州刺史。","song t210"),
    (rui,fu,"在东都起兵的侄子","东都之变时在位的叔父","李重福于睿宗朝在洛阳起兵。","sons t210"),
    (xuan,liu,"参与唐隆政变的臣僚","曾为其说情并再召回的皇帝","刘幽求先天初遭流放，后复召。","liu t210"),
    (xuan,guo,"先天政变中参与奏报的宰相","先天年间任其为相的皇帝","郭元振参与先天政变。","guo t210"),
    (zhong,fu,"先后在濮州、均州外任的次子","将其外任的父亲","李重福在中宗朝不得归京。","sons t209"),
]
pairs={(a,b) for a,b,*_ in associations}
data["associations"]=[r for r in data["associations"] if not (r["period"]==period and (r["from"],r["to"]) in pairs)]
for origin,target,role,inverse,note,keys in associations:
    data["associations"].append({"from":origin,"to":target,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
if not any((r["from"],r["to"],r["kind"])==(fu,zhong,"father") for r in data["familyLinks"]):
    data["familyLinks"].append({"from":fu,"to":zhong,"kind":"father","note":"《旧唐书》列李重福为中宗第二子。",
                                "sources":evidence("sons")})
contexts=index("reignContexts","person")
for pid,keys,figures in [
    (zhong,"death",[fu]),
    (shang,"accession coup restore",[liu,tai,waner]),
    (rui,"restore prince luoyang cancel dig yaozhou mon reopen downgrade dao circuit bell lengxing abdication",[liu,song,fu]),
    (xuan,"abdication exile balhae farm xiantian return",[liu,guo]),
]:
    ctx=contexts[pid]
    ctx["events"]=unique(ctx["events"]+[ids[key] for key in keys.split()])
    ctx["people"]=unique(ctx["people"]+figures)
    ctx["sources"]=unique(ctx["sources"]+evidence("t209 t210 annals xuan"))
profile=index("dynastyProfiles")["tang"]
section=next(r for r in profile["sections"] if r["id"]=="tang-zhongzong")
addition="710年的接位也分几步。李重茂即位后遇到唐隆政变，数日后才将皇位传给叔父。睿宗复位后立李隆基为太子，先让他监国，后来传位，自己仍保留重大人事及刑政权限。713年下诰归政时，新旧君主的权限才有新的分配。景云朝同时讨论过斜封官、地方监察和长安道观用地。景云钟所存李旦铭文，可以连到这一时期的都城与宗教生活。"
if addition not in section["text"]:
    section["text"]+="\n\n"+addition
section["sources"]=unique(section["sources"]+evidence("t209 t210 bell"))
profile["sources"]=unique(profile["sources"]+section["sources"])
data["version"]=211
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
