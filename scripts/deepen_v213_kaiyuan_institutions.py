#!/usr/bin/env python3
"""Trace early Kaiyuan monetary policy, books and regional administration."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (212, 213)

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

xuan, rui, song = "t_xuanzong", "t_ruizong", "t_songjing"
su, ma, chu, qing = "t_suting", "t_mahuaisu", "t_chuwuliang", "t_songqingli"
lu, xue, wang = "t_luhuaishen", "t_xuene", "t_wangjun_kaiyuan"
catalogue, palace, coin = "v239_obj_sibu", "v239_obj_xingqing", "v219_obj_kaiyuan"
refs = dict(xuan="v43t_jts8", t211="v238_t211", song="v237_song", coin="v219_coin",
            money="v43t_jts48", t209="v236_t209", t210="v237_t210", t208="v236_t208")
sources = index("sources")
for key,title,url,note in [
    ("t212","《资治通鉴》卷二百一十二·唐纪二十八","https://zh.wikisource.org/wiki/資治通鑑/卷212",
     "载州县俸钱、禁恶钱、官牧、服丧争议与宋璟、苏颋罢相。"),
    ("su","《旧唐书》卷八十八·苏瑰、苏颋传","https://zh.wikisource.org/wiki/舊唐書/卷88",
     "同卷记苏氏父子仕历，苏颋所任文书职务及开元入相。"),
    ("reader","《旧唐书》卷一百零二·马怀素、褚无量等传","https://zh.wikisource.org/wiki/舊唐書/卷102",
     "记讲读、校书、搜求异本和东都与长安两地的整理。"),
    ("biblio","《旧唐书》卷四十六·经籍志","https://zh.wikisource.org/wiki/舊唐書/卷46",
     "记借抄异本、元行冲奏进书目与经史子集分类。"),
    ("qing","《旧唐书》卷一百八十五下·宋庆礼传","https://zh.wikisource.org/wiki/舊唐書/卷185下#宋慶禮",
     "记营州迁治背景、宋庆礼重建及地方事务。"),
    ("palace","《陕西省志·建设志》｜兴庆宫遗址","https://dfz.shaanxi.gov.cn/zslm/fzzlk/xbsxsz/szdylpdf/201404/P020240923623109161543.pdf#page=114",
     "介绍兴庆宫西南隅的考古发掘、勤政务本楼遗址和龙池布局。"),
    ("park","西安曲江新区管理委员会｜兴庆宫遗址与公园","https://qjxq.xa.gov.cn/zwgk/ndzdxxgk/jytabl/1877651460638957570.html",
     "说明现代公园在唐宫遗址上兴建，现代园林有其营建年代。"),
]:
    refs[key]=f"v239_{key}"
    put("sources",sources,refs[key],title=title,url=url,note=note)

people=index("people")
for pid,name,call,summary,note,keys in [
    (su,"苏颋","开元宰相，与宋璟共同议政","曾在中书草拟诏命，开元四年入相，参与钱币管理和礼典决策，720年与宋璟同月改任。","颋读 tǐng。其父为唐代宰相苏瑰。","su t211 t212 xuan"),
    (ma,"马怀素","侍读、秘书监，组织秘书省校书","由御史、考功等职转入中枢，在玄宗朝轮值侍读，建议选人整理官藏、补录旧目未收之书。","马怀素先发起校书，进呈四部书目是后续工作。","reader t211 biblio"),
    (chu,"褚无量","国学讲官，主持东都和长安的校书","曾任国子司业与皇太子侍读。开元年间同马怀素讲读，并在洛阳和长安参与校理官藏图书。","读其礼议可区分史书所记意见与朝廷最终施行。","reader t211 t212 biblio"),
    (qing,"宋庆礼","营州复置与屯田的重要执行者","曾任地方官。717年与姜师度等负责在柳城恢复营州，随后整备屯田、招集流散人户。","营州恢复治所与696年的营州之变相隔二十余年。","qing t211 xuan"),
]:
    put("people",people,pid,name=name,call=call,summary=summary,note=note,parent=None,
        kind="人物",dynasty="tang",era="武周至开元前期",temple="",reign="",sources=evidence(keys))

rows=[
    ("palace",714,"开元二年七月","文化","玄宗以兴庆坊旧邸为兴庆宫",
     "《旧唐书》记玄宗将即位前的兴庆里旧邸改为兴庆宫。宫苑在长安东部，后来继续增建，勤政务本楼等建筑有各自的营建记载。",
     "旧邸改宫、随后扩建和现代公园的建设各有时间。考古发掘主要提供部分建筑基址与宫苑布局。",
     {xuan:"将旧邸改为宫苑"},"xuan palace park",[palace]),
    ("remit",717,"开元五年二月","经济","河南、河北部分受灾地区免当年地租",
     "玄宗抵达东都后下诏，河南百姓给复一年，河南、河北遭水患及蝗灾的地方免缴当年地租。",
     "给复与地租减免各有对象。诏书把减免落到特定地区和灾情，实际征收仍由地方执行。",
     {xuan:"到东都后颁布减免"},"xuan t211",[]),
    ("ying",717,"开元五年三月","军事","唐廷在柳城复置营州都督府",
     "奚、契丹内附后，宋庆礼建议恢复柳城治所，列传记宋璟反对。朝廷复置营州都督府，命姜师度与宋庆礼等营建，营州兼理平卢军务。",
     "营州在696年失陷后曾寄治渔阳。717年复置改变驻防和行政中心，随后才有屯田及人户招集。",
     {xuan:"下制复置营州都督府",qing:"参与建言和复置",song:"反对在旧城复置"},"t211 qing xuan",[]),
    ("farm",717,"开元五年以后","经济","宋庆礼在营州经办屯田与招集流民",
     "营州恢复柳城治所以后，宋庆礼等开展屯田、招集流散人户。列传还记招纳商人并安排店铺。编年书称若干年后营州仓储和市邑逐渐恢复。",
     "史书所列屯田数量和复业成效属于营州个案。恢复城址、生产和市场并不在同一日完成。",
     {xuan:"在位时恢复营州屯田和民户",qing:"开屯田并招集流散人户"},"t211 qing",[]),
    ("flood_gong",717,"开元五年六月","社会","巩县、汜水遭暴雨与洪水",
     "《旧唐书》记巩县因连雨发生山水泛滥，城中和民居受损，出现伤亡。汜水近河居民也在同日受灾。",
     "两地都在东都附近。史书列举受灾房屋和死者，可用于核对灾情规模，难以逐户重建灾后生活。",
     {xuan:"在位时东都附近发生洪水"},"xuan",[]),
    ("eastbooks",717,"开元五年","文化","马怀素请校官书，褚无量在东都主持",
     "秘书监马怀素请选能通学术者整理散乱讹缺的官书。尹知章、韦述等参与刊校，褚无量受命在洛阳乾元殿前组织整理。",
     "查访缺书、抄写异本、校勘文字和编目各有分工。现存史志把数年工作分开记述。",
     {xuan:"批准搜访与校书",ma:"上疏建议校书并补录书目",chu:"主持东都校理群书"},"t211 reader biblio",[catalogue]),
    ("ban",718,"开元六年正月","经济","唐廷诏禁恶钱，命销改不堪用钱",
     "朝廷限制各州流通不合标准的钱，要求不堪用者销改重铸。《旧唐书》本纪还载可行钱的重量要求。",
     "先有流通标准，之后才有卖粮收钱及江淮巡查。开元通宝早在武德年间始铸，玄宗朝此处所见是钱币管理。",
     {xuan:"在位时颁禁钱诏"},"xuan money coin",[coin]),
    ("luohong",718,"开元六年二月","文化","朝廷礼聘嵩山隐士卢鸿",
     "《旧唐书》记朝廷再以礼币征召嵩山隐士卢鸿。玄宗朝既以官职安排侍读、学士，也会以征召方式延请未在朝者。",
     "礼聘是向隐士发出的政令。受聘、是否入仕和回山后的活动各需对照传记。",
     {xuan:"礼聘卢鸿"},"xuan",[]),
    ("flood_luo",718,"开元六年六月","社会","洛阳瀍水暴涨，冲毁民居",
     "《旧唐书》记瀍水暴涨，毁坏居民房舍并造成溺亡。它和前一年巩县、汜水的暴雨分属不同时间。",
     "洛阳附近的灾害记录有不同河流和受影响区域。仅据本纪难以确知每个里坊的灾后迁徙。",
     {xuan:"在位时瀍水暴涨"},"xuan",[]),
    ("salaries",718,"开元六年","经济","崔沔建议改变州县俸钱筹措",
     "州县一度令富户掌钱取息，用于官员俸给。编年书称利息负担重，部分人破产。崔沔建议改由常赋之外略加征收筹俸，获准。",
     "俸给来源发生变化，也改变负担落在谁身上。旧法和新法可对照，具体征额及各州执行需要更多文书。",
     {xuan:"采纳改变州县俸钱筹措的建议"},"t212",[]),
    ("township",718,"开元六年八月","文化","朝廷颁乡饮酒礼于州县",
     "朝廷向州县颁发乡饮酒礼，命每年十二月举行。地方官办理礼仪时，要依朝廷所定程序安排参加者和席位。",
     "本纪和仪制记载提供礼令层面的证据。举行频率和地方实际做法仍会因州县而异。",
     {xuan:"在位时颁礼于州县"},"t212",[]),
    ("returnbooks",718,"开元六年冬","文化","车驾还长安，褚无量续校官书",
     "玄宗自东都返回长安后，继续命褚无量整理图书。据列传，长安丽正殿承担此前在洛阳进行的部分校书工作。",
     "官书在两京都曾整理。马怀素本年去世，褚无量仍继续推进。最后成目还需要后来的编校人员。",
     {xuan:"还京后下命续办",chu:"在丽正殿继续校书",ma:"此前与同僚发起校书"},"reader biblio xuan",[catalogue]),
    ("cashgrain",719,"开元七年二月","经济","官府卖粮收取恶钱，转少府销毁",
     "朝廷命太府和府县出售官粮，收回民间不合标准的钱，转交少府销毁。",
     "禁钱诏后又有官粮交易和收钱销毁。府县收取的钱是否全部退出市场，史书没有提供逐地结果。",
     {xuan:"下令出粮收钱"},"t212 xuan money",[coin]),
    ("horses",719,"开元七年三月","经济","王毛仲兼理闲厩、营田并行太仆卿",
     "王毛仲已兼管内外闲厩与苑内营田，三月行太仆卿。编年史将其职任与马匹、苑内生产和管事官吏相连。",
     "官牧需要饲草、牧地与日常核计。受任、牧畜数量和储备成效属于不同证据，史书称誉难代账籍。",
     {xuan:"任王毛仲行太仆卿"},"t212 xuan",[]),
    ("tomb",719,"开元七年四月","文化","宋璟、苏颋就王仁皎墓制进谏",
     "皇后父亲王仁皎去世，家人请求比照先例高筑坟墓。宋璟、苏颋按令所定品级与陪陵限度提出异议，玄宗接受。",
     "如何处理旧例与成文规定，是奏议中可辨的争点。史书中的高度是奏议所据，墓址和实际营建需另用材料确认。",
     {xuan:"听取两位宰相的礼制意见",song:"据令进谏",su:"共同进谏"},"t212 song su",[]),
    ("mourning",719,"开元七年闰七月至八月","社会","朝廷重议父在为母服丧年限",
     "卢履冰提出恢复旧制，褚无量表示同意。朝廷令五服依《丧服传》旧文，史书称士大夫仍有争论，实际做法并不一致。",
     "这一争论涉及母丧与家内尊卑。服制如何写入令文、官员怎样解释、家属如何实践，可以分别追问。",
     {xuan:"颁行服制诏敕",chu:"参与服丧期限的礼议"},"t212 xuan reader",[]),
    ("sulu",719,"开元七年十月","政治","玄宗册突骑施首领苏禄为忠顺可汗",
     "玄宗向突骑施首领苏禄授予忠顺可汗号。苏禄此前已在突骑施诸部中扩大实力，唐廷早先也曾授以官爵。",
     "册授称号反映唐朝和苏禄当时的政治往来。突骑施内部权力来自其所领部众，不能只由唐朝册号说明。",
     {xuan:"颁册命"},"t212 xuan",[]),
    ("currency_end",720,"开元八年正月","经济","江淮查括恶钱扰民，朝廷放宽钱禁",
     "宋璟、苏颋主持钱禁，命监察御史萧隐之赴江淮查括恶钱。编年书记其执行严急，多有怨言。萧隐之受处分，钱禁随后放宽。",
     "这次执行过程可和718年的标准诏令、719年的卖粮收钱连起来读。政策目的与承担执行成本的人并不相同。",
     {xuan:"处分萧隐之并放宽钱禁",song:"主张严禁恶钱",su:"参与制定钱禁"},"t212 xuan money",[coin]),
    ("cabinet",720,"开元八年正月","政治","宋璟、苏颋罢相，源乾曜、张嘉贞参政",
     "正月朝廷改授宋璟开府仪同三司，苏颋为礼部尚书，两人不再知政事。同时起用源乾曜、张嘉贞参与中枢议政。",
     "罢知政事与保留或改授其他官职可以并存。货币管理的争议与人事变动相邻，史书也记录同一时期的刑狱争论。",
     {xuan:"下命更换宰辅",song:"罢知政事",su:"改礼部尚书"},"t212 xuan su",[]),
    ("bookhandoff",720,"开元八年正月","文化","褚无量去世，元行冲接办官书整理",
     "褚无量在长安续校书籍，去世后朝廷命元行冲接手。此前参与整理的人和抄录过的异本，仍是新书目的基础。",
     "校理官藏是一项跨任期事务。人员更换与编目完成之间还有时间，不能算成一人的著作。",
     {xuan:"命元行冲续办",chu:"此前在两京主持校理"},"t212 reader biblio",[catalogue]),
    ("flood_gu",720,"开元八年六月","社会","瀍水、谷水涨溢，东都附近多地受灾",
     "东都暴雨，附近河水上涨，影响新安、渑池等州县。史书把受损的住户和在当地的番兵分别记载。",
     "本纪与编年史对伤亡有详略之别。条目据其共同记载说明受灾范围，受灾者的具体生活经历较少保存。",
     {xuan:"在位时东都附近发生洪灾"},"xuan t212",[]),
    ("catalogue",721,"开元九年十一月","文化","元行冲奏进四部书目",
     "元行冲奏上官书目录。本纪记二百卷，经籍志以《群书四部录》记此项整理。韦述等人参与，目录按经、史、子、集编排。",
     "进呈的二百卷书目与毋煚后来节编的书录各有记录。今天可以通过经籍志阅读当时的分类和书名。",
     {xuan:"在位时收贮新书目"},"xuan reader biblio",[catalogue]),
]

events=index("events")
ids={}
for key,year,date,category,title,body,impact,roles,keys,linked in rows:
    eid=ids.setdefault(key,f"v239_{key}")
    put("events",events,eid,sortYear=year,year=f"{date}（{year}）",title=title,body=body,impact=impact,
        kind="历史事件",category=category,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=linked)

readers=events["v238_readers"]
readers["people"]=unique(readers["people"]+[ma,chu])
readers["peopleRoles"].update({ma:"受命轮值侍读",chu:"受命轮值侍读"})
readers["sources"]=unique(readers["sources"]+evidence("reader"))
objects=index("objects")
put("objects",objects,palace,title="兴庆宫遗址",subtitle="从玄宗旧邸到长安东部的宫苑",
    body="先从旧邸找到位置\n\n本纪记714年将兴庆里的旧邸改为兴庆宫。宫苑在唐长安东部。后来增建楼殿，才逐步形成史书中所见的布局。\n\n用发掘分辨楼与池\n\n二十世纪考古工作在遗址西南一带记录了勤政务本楼等处的基址。地方建设志还把宫院分区与史书所记的龙池相对照。建筑基址、历史名称和后人复原图的用途各有不同。\n\n现代公园可以看见什么\n\n今日兴庆宫公园建于唐宫部分遗址上。水面、游园道路和可见的现代建筑反映后续建设。阅读遗址时，可先看考古记录，再辨地面展示所指的位置。",
    note="唐代宫苑遗址与现代兴庆宫公园范围有重合，地面建筑有不同年代。",
    people=[xuan],sources=evidence("palace xuan park"),dynasties=["tang"],symbol="building.columns")
put("objects",objects,catalogue,title="《群书四部录》",subtitle="从开元官书目录读经、史、子、集的归类",
    body="一份目录怎样形成\n\n马怀素和褚无量分别推动补书、抄写和校读。官府搜访逸书，也向有异本的人家借书抄录。校完的图书需要分类，写成可查的目录，工作历经多任官员。\n\n经、史、子、集是目录次序\n\n《旧唐书》经籍志借开元书目介绍四部。比如史部有职官、地理和谱系等类，子部则收录农家、医方等著作。按部查书可以看见当时如何给不同知识安排位置。\n\n今天从哪里读\n\n本纪记元行冲奏进二百卷目，经籍志保留分类、书名和后续书录的说明。这里的阅读入口指向正史所保存的著录。安史之乱后官藏有大批散失，史志旧录仍可用来追踪当年收书的范围。",
    note="可通过《旧唐书·经籍志》查阅传世著录。",
    people=[ma,chu,xuan],sources=evidence("biblio reader xuan"),dynasties=["tang"],symbol="books.vertical")
objects[coin]["sources"]=unique(objects[coin]["sources"]+evidence("xuan t212"))
extra="玄宗开元年号与钱文用字相同。718至720年的禁钱、卖粮收钱和放宽钱禁，说明是已流通近百年的钱制面临新的管理问题。"
if extra not in objects[coin]["body"]:
    objects[coin]["body"]+="\n\n"+extra

chapters={
    su:[
        ("从乌程县尉到覆核旧狱","苏颋是苏瑰之子，年轻时中进士，任乌程尉，后任监察御史。武周末年受命复核来俊臣等人经手的旧狱。《旧唐书》传记强调复核使多人得以申冤，现存记载主要提供任命和概述，难以逐案恢复原来的卷宗。","su","@v233_di_case",[xuan]),
        ("在中书草拟诏命","神龙年间苏颋出任给事中、修文馆学士，后来任中书舍人。列传记父亲苏瑰进入宰相班列时，两人曾同时处理朝廷事务。父亲的议政职务和儿子的文书差遣各有官名，传记用草拟文诰的细节说明苏颋在其中负责什么。","su t208","@v236_academy",[xuan]),
        ("父丧和再次任职","苏瑰在睿宗景云年间去世。朝廷一度希望苏颋在服丧期间恢复任职，他上表固辞，获准服完丧期。服阕后再次任官并袭父爵。读当时礼法时，起复是恢复职任的命令，个人上表请求仍可能改变办理结果。","su t210","mourning",[rui]),
        ("与宋璟在朝中分工","苏颋在开元四年进入议政班列，与宋璟合作。列传着重写宋璟作判断、苏颋在奏对时协助；两人也会同议典章。王仁皎墓制争论保留了两人如何将过往的处理与成文的品级相比较。共同议政能从一件件奏议看见。","su t212 song","@v238_handoff tomb",[song,xuan]),
        ("钱禁到江淮之后","719年朝廷已有卖粮收恶钱的尝试。宋璟、苏颋又主张严格查括，萧隐之在江淮的做法引起怨言。720年钱禁放宽，两位宰相改任。史书还记当时审理诉冤者引起争议，人事变化不能由单独一个政策概括。","su xuan t212","cashgrain currency_end cabinet",[song,xuan]),
        ("离开宰相位置之后","苏颋改任礼部尚书，后来在益州任事。《旧唐书》记他停止用库存财物织造进奉用的新式锦缎，后来又随玄宗赴泰山并撰碑文。地方用度、礼典文书与身在中书时的诏令分属不同职事。罢相没有终止他后来任官与撰文的经历。","su xuan","cabinet",[xuan]),
    ],
    ma:[
        ("由县尉到御史","马怀素是润州丹徒人，曾寓居江都，师事李善。他中进士，也应制举，任县尉后在御史台任职。《旧唐书》同时记其学业与行政经历。他后来出任秘书监以前，已经经手案情和考课，读书和任官在这段履历中并行。","reader","@v238_readers",[lu]),
        ("魏元忠案以外的送行争议","武周末年魏元忠被贬，有东宫官员送行，引来参与合谋的指控。马怀素受命审查，认为送行不足以判为谋反。这个环节发生在魏元忠被处分之后。读传记要区分最初的告发、送行者被追究以及御史办理的个案。","reader t208","@v235_wei_case",[]),
        ("为什么要入内侍读","玄宗希望有人解答读书中的疑义，卢怀慎荐马怀素。他和褚无量轮日侍读。编年书记朝廷允许两人在特定场合乘舆等安排，列传也记玄宗按师傅礼相待。讲解典籍和在秘书省办理校书属于两个不同的差遣。","reader t211","@v238_readers",[lu,chu,xuan]),
        ("秘书省缺的是什么书","马怀素奏称库存典籍有散失和讹误，有的篇目没有进入旧志，有的晚出文本又需要辨明来历。他建议按部核查书名、补登失录之书。编年书记朝廷选出尹知章、韦述等人参与。编目之前已有寻找、抄补和校勘的工作。","reader t211 biblio","eastbooks",[chu,xuan]),
        ("校书并非在一处完成","洛阳乾元殿有褚无量组织排次校理，朝廷随后回到长安，丽正殿又继续承办。马怀素在718年去世，他负责推动的部分已经有了框架。比较两京的记载，可以分清谁在何地做过哪些事，和后来人员怎样把未完成的工作接下去。","reader xuan t211","eastbooks returnbooks",[chu,xuan]),
        ("后来奏上的是二百卷目录","马怀素没有活到元行冲奏进四部书目时。经籍志后来记卷数、分类，以及毋煚重新节编的目录。查阅经、史、子、集各自下设的门类，可以看到书目如何标明书名和卷数。它的形成有不同阶段，也有多人分别负责。","reader xuan biblio","catalogue",[chu,xuan]),
    ],
    chu:[
        ("从国子博士到太子侍读","褚无量字弘度，杭州盐官人。因明经入仕，先为国子博士，后来任国子司业。李隆基仍在东宫时，褚无量已任皇太子侍读，曾为太子讲《孝经》和《礼记》。入东宫讲读与后来向皇帝讲读属于两次不同的职事。","reader","@v238_readers",[xuan]),
        ("在中宗朝参与南郊礼议","中宗将祭南郊，礼官争议皇后能否为亚献。褚无量引用《周礼》等材料反对，韦巨源另拟礼仪，中宗采用后者。列传保存褚无量详细引经的理由，举办的典礼仍需以本纪和仪制最终记录核对。","reader t209","@v236_rites",[xuan]),
        ("在洛阳主持编校官书","玄宗朝马怀素建议整理秘书省图书，褚无量主持在东都乾元殿前排次校理。采书、借抄、查讹和编目是几个不同环节。列传还记朝廷安排官员观看整理后的图书。负责校书的学者也需要善于组织这项集体工作。刊校的对象包括部分从太宗、高宗以来留在宫内的旧书。","reader biblio t211","eastbooks",[ma,xuan]),
        ("回长安也继续校书","车驾回长安后，褚无量在丽正殿继续前项工作。他还提出为太子与诸王安排学习，并抄写《论语》《孝经》呈进。编校群书和讲授经书都涉及书籍，但各自有不同对象，前者面对内府藏书，后者是对东宫和宗王教育的安排。","reader biblio xuan","returnbooks",[ma,xuan]),
        ("为母服丧的年限争议","719年卢履冰提出父亲在世时为母服丧的期限应恢复旧制，褚无量支持。朝廷颁敕要求依旧文。编年书也说议论仍在继续，各人的实际做法有别。此事让人看到引经提出原则，和礼令能否统一实践，是两个问题。","reader t212 xuan","mourning",[xuan]),
        ("元行冲从哪里接手","褚无量去世以后，朝廷命元行冲继续整理。列传说他临终仍惦念丽正殿写书未完。后来本纪记录元行冲奏上二百卷目录。把马怀素的建议、两京整理和奏上目录按时间排开，便可看清先后几批官员协作的过程。","reader t212 biblio xuan","bookhandoff catalogue",[ma,xuan]),
    ],
    qing:[
        ("从卫县县尉到地方差遣","宋庆礼是洺州永年人，通过明经入仕，初任卫县尉。武周军政中已有他的差遣记录，后来又任岭南采访使。列传记他到崖、振等州询访当地情势。地方使职并非只在京师议计，也要走访州县并同当地首领交涉。","qing","ying",[]),
        ("营州曾迁到渔阳","柳城原是营州都督府治所。武周时赵文翙在任，契丹起兵攻陷营州，此后朝廷曾在渔阳设治。宋庆礼建言恢复柳城时，面对的是已经变更二十余年的治所和当地部众形势。旧时营州与渔阳寄治地各有位置。","qing t211","@v234_yingzhou ying",[xuan]),
        ("复置旧城有不同意见","开元五年奚、契丹内附后，宋庆礼建议复置营州，列传记当时的宰相宋璟持反对意见。玄宗命姜师度、宋庆礼等赴柳城营建。州县治理是否恢复，需要看驻军、官府及城中生活，朝廷诏令只是恢复的起点。","qing t211 xuan","ying",[xuan,song]),
        ("仓储、耕作和市场怎样合起来","宋庆礼在营州设屯田，招集流散人户。列传还记招纳商人、为其设置店铺。官府仓粮和边城市场面向的需求各不一样，共同关系到新治所能否持续运行。史书用若干年后的仓廪与市邑变化评价他的施政。当地店铺也接纳了来自外地的商人。","qing t211","farm",[xuan]),
        ("去世后为何还有争议","宋庆礼在开元七年去世。太常博士张星认为他兴作太多，张九龄则就恢复营州和节省转运为其申论，最后谥为敬。两人的奏议分别提供工程成本和恢复治所的看法。不能只凭最终所定谥号概括所有官员的态度。","qing","ying farm",["t_zhangjiuling"]),
        ("北方经营也要看人户","传世材料多从边臣与朝廷的立场记城郭、屯田、店铺和粮食。宋庆礼传已留下有关人户迁入和商人往来的线索，户籍与市场的日常细节仍不多。读复置营州时，可将调任官员、营建、耕作和市场各按证据追查。","qing t211","farm",[xuan]),
    ],
    song:[
        ("三年钱禁如何转弯","718年定流通标准，719年官府卖粮收回恶钱，720年江淮查括扰民而收紧政策被放宽。三件事各有负责机关，也发生在不同年份。并读本纪与编年史，可以了解朝廷如何从颁布标准转向执行。","t212 xuan song","ban cashgrain currency_end cabinet",[xuan,su]),
        ("营州议论有不同意见","宋庆礼赞成在柳城复置营州，宋璟据列传持异议。朝廷最后决定复置，再有人负责营建和屯田。知道谁提出反对和谁实际办事，可以更具体地读开元朝的边地决策。","qing t211","ying farm",[xuan,qing]),
    ],
    xuan:[
        ("从钱币标准到地方执行","开元六年朝廷限制劣钱流通，次年用官粮交易收钱，后来在江淮严查又引发负担。720年钱禁放宽，恰逢宋璟、苏颋罢知政事。相关条目把三个措施与人事命令分开记述。","t212 xuan money","ban cashgrain currency_end cabinet",[song,su]),
        ("官藏书籍怎样在两京整理","马怀素请校秘书省典籍，褚无量在洛阳与长安先后组织工作。两人去世后，整理仍然继续。721年元行冲上二百卷目录。本纪与经籍志可对读人数、卷数与后来的分类。","reader biblio xuan","eastbooks returnbooks catalogue",[ma,chu]),
    ],
}
articles=index("articles","person")
for pid,parts in chapters.items():
    if pid not in articles:
        put("articles",articles,pid,title=people[pid]["name"],dek=people[pid]["summary"],sections=[],sources=[])
    article=articles[pid]
    article["sections"]=[part for part in article["sections"] if "_v239_" not in part["id"]]
    for number,(title,body,keys,related,figures) in enumerate(parts,1):
        links=[eid[1:] if eid.startswith("@") else ids[eid] for eid in related.split()]
        article["sections"].append(dict(id=f"{pid}_v239_{number}",title=title,text=body,kind="史实与解读",
                                        people=figures,events=links,sources=evidence(keys)))
    article["sources"]=unique(article["sources"]+[sid for part in article["sections"] for sid in part["sources"]])
    people[pid]["sources"]=unique(people[pid]["sources"]+article["sources"])

period="玄宗开元前期"
associations=[
    (xuan,su,"与宋璟共事的宰相","任命其同宋璟议政的皇帝","苏颋开元四年入相，开元八年罢相。","su t212"),
    (xuan,ma,"组织秘书省校书的侍读","命其讲读并采用校书建议的皇帝","马怀素在玄宗朝兼顾侍读与官藏校理。","reader t211"),
    (xuan,chu,"在两京校书的侍读","命其整理两京藏书的皇帝","褚无量在洛阳与长安主持整理。","reader biblio"),
    (xuan,qing,"参与恢复营州的地方官","命其营建旧治的皇帝","宋庆礼先上奏，后到柳城主持地方事务。","qing t211"),
]
pairs={(a,b) for a,b,*_ in associations}
data["associations"]=[r for r in data["associations"] if not (r["period"]==period and (r["from"],r["to"]) in pairs)]
for origin,target,role,inverse,note,keys in associations:
    data["associations"].append({"from":origin,"to":target,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
context=index("reignContexts","person")[xuan]
context["people"]=unique(context["people"]+[su,ma,chu,qing])
context["events"]=unique(context["events"]+list(ids.values()))
context["sources"]=unique(context["sources"]+evidence("t211 t212 su reader biblio qing"))
profile=index("dynastyProfiles")["tang"]
section=next(r for r in profile["sections"] if r["id"]=="tang-government")
addition="宋璟、苏颋主政时，朝廷试过定钱币标准、用官粮回收劣钱，再遣使江淮查括，最后因执行扰民而放宽。类似的政策变化，可以从谁接到诏令、谁实际办理、哪些地方需要调整读起。朝廷也在两京校理典籍。马怀素、褚无量到元行冲，几批人才最终把异本、校本与目录接续起来。"
if addition not in section["text"]:
    section["text"]+="\n\n"+addition
section["sources"]=unique(section["sources"]+evidence("t212 reader biblio"))
profile["sources"]=unique(profile["sources"]+section["sources"])
data["version"]=213
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
