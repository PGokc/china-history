#!/usr/bin/env python3
"""Connect Kaiyuan household registration, transport, observation and court rites."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (213, 214)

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

xuan, wang = "t_xuanzong", "t_wangjun_kaiyuan"
zhang, yu, yi, jiang = "t_zhangshuo", "t_yuwenrong", "t_yixing", "t_jiangshidu"
jiuling, song, qing = "t_zhangjiuling", "t_songjing", "t_songqingli"
bridge, stele = "v240_obj_pujin", "v240_obj_taishan_inscription"
refs=dict(xuan="v43t_jts8", t212="v239_t212", t211="v238_t211", t210="v237_t210",
          money="v43t_jts48", engineers="v239_qing", generals="v238_generals")
sources=index("sources")
for key,title,url,note in [
    ("zhang","《旧唐书》卷九十七·张说传","https://zh.wikisource.org/wiki/舊唐書/卷97#張説",
     "载张说参与制诰、领军、入相及主持封禅筹备。"),
    ("yu","《旧唐书》卷一百零五·宇文融传","https://zh.wikisource.org/wiki/舊唐書/卷105",
     "载括户、客户赋调、劝农使以及州县虚报与反对意见。"),
    ("yi","《旧唐书》卷一百九十一·一行传","https://zh.wikisource.org/wiki/舊唐書/卷191",
     "记一行学术经历、与梁令瓒等协作以及新历成书经过。"),
    ("astro","《旧唐书》卷三十五·天文志","https://zh.wikisource.org/wiki/舊唐書/卷35",
     "可区分黄道游仪、各地测景与水运浑天装置。"),
    ("iron","山西省考古研究院等｜蒲津渡遗址唐代铁牛研究","https://journal.buct.edu.cn/CN/10.13543/j.bhxbzr.2025.05.012",
     "交代遗址位置、铁质遗存和现代保护调查。"),
    ("bridge","中国工程院｜蒲津渡浮桥锚碇及铁牛保护","https://www.cae.cn/cae/html/main/col84/2012-03/02/20120302135615959334647_1.html",
     "记东岸出土铁牛、锚碇等构件及遗址保护。"),
    ("road","陕西省交通运输厅｜《陕西古代道路交通史》","https://jtyst.shaanxi.gov.cn/static/book/road_history/4-0.pdf#page=61",
     "收录蒲津浮桥沿革及开元十二年改建的纪年线索。"),
    ("bridge_text","张说《蒲津桥赞》","https://www.shidianguji.com/book/SBCK130/chapter/SBCK130_437",
     "可对读唐人对渡桥及改建的叙述，与实物互证。"),
    ("stele","泰山管委会｜唐开元《纪泰山铭》刻石","https://tsgw.taian.gov.cn/art/2023/4/13/art_322517_1585.html",
     "提供大观峰唐摩崖的图文和铭文释文。"),
    ("mount","泰山管委会｜泰山石阙、碑碣与摩崖碑","https://tsgw.taian.gov.cn/art/2021/6/16/art_162237_10286435.html",
     "记《纪泰山铭》刻于开元十四年九月，可区分封禅与刻石的年代。"),
]:
    refs[key]=f"v240_{key}"
    put("sources",sources,refs[key],title=title,url=url,note=note)

people=index("people")
for pid,name,call,summary,note,keys in [
    (zhang,"张说","开元宰相，兼理边务与书院","武周时参与制诰，开元年间兼领朔方，参与调整宿卫和中书门下分工，又主持书院和泰山封禅筹备。","说读 yuè。曾与姚崇、宇文融等在不同年份共事。","zhang t210 t212 xuan"),
    (yu,"宇文融","主持开元年间检括流户与籍外田","由京县属官入御史台，提出登记逃移人户、核查田亩，后领劝农差遣。搜括既扩大登记范围，也出现扰民和虚报。","史书中的客户数量是当时的申报口径。","yu t212 money"),
    (yi,"一行","参与开元新历、测影和仪器研制的僧人","俗姓张，出家后以一行闻名。奉命参与改历，与梁令瓒等研制仪器，又组织利用不同地点的观测资料。","黄道游仪与水运浑天装置各有用途。","yi astro t212"),
    (jiang,"姜师度","处理漕运、屯田与河渠的地方官","曾在河北疏理水道，开元初又处理陕州太原仓装船问题，并参与717年营州复置。","陕州太原仓位于陕州，与今山西太原市是不同地点。","engineers t211 t212"),
]:
    put("people",people,pid,name=name,call=call,summary=summary,note=note,parent=None,
        kind="人物",dynasty="tang",era="武周至开元前期",temple="",reign="",sources=evidence(keys))

rows=[
 ("warehouse",713,"开元初","经济","姜师度疏通陕州太原仓至河边装粮路线",
  "陕州太原仓处在两京水陆运输衔接处。旧法先用车辆从仓搬粮到河边，再装船。姜师度开凿通道，使粮食可由仓下到近水装船处。",
  "史传记此举节省转运费用，未提供完整账册。太原仓是陕州仓名，粮食从仓到船的这一段是水陆转接。",
  {xuan:"在位时调整两京转运",jiang:"在陕州办理仓粮转运"},"engineers",[]),
 ("register",721,"开元九年正月至二月","经济","宇文融请检括逃移人户",
  "监察御史宇文融上奏，认为人户逃移、名籍不实，建议检括。源乾曜支持，玄宗令有司议定招集流移人户和核查名籍的办法。",
  "朝廷此时先讨论整顿办法。此后的劝农差遣、归首条件和征收办法有各自诏令。",
  {xuan:"令主管机关议办法",yu:"上言检括户口"},"t212 yu money",[]),
 ("puzhou",721,"开元九年正月至七月","政治","蒲州一度改为河中府、置中都",
  "朝廷正月改蒲州为河中府，置中都。七月罢中都，恢复蒲州旧名。",
  "中都名位的设置与取消可据同年两道记载核对。黄河渡口与城址仍可作为了解河东和关中往来的线索。",
  {xuan:"在位时调整蒲州地位"},"xuan t212",[bridge]),
 ("liuhu",721,"开元九年四月至七月","军事","康待宾起兵，朔方出兵处置",
  "康待宾等攻占六胡州部分据点，唐廷遣王晙等出兵，康待宾被擒。张说也参与处置了相关战事与归附的党项部众。",
  "康待宾案与次年康愿子起兵、随后人户迁徙各有时间。传世史书给出的杀获人数有出入。",
  {xuan:"命将处理河曲战事",wang:"参与镇压康待宾",zhang:"参与处置党项归附者"},"xuan t212 zhang",[]),
 ("appoint",721,"开元九年九月","政治","张说以兵部尚书再入相",
  "本纪记张说此前以并州大都督府长史等职任事，九月转任兵部尚书、同中书门下三品。后来又兼管朔方军务。",
  "张说早在睿宗、玄宗初年已有议政经历。开元九年的任命可作为他再次入相的节点。",
  {xuan:"再次任张说参与议政",zhang:"由并州任职转入中枢"},"xuan t212 zhang",[]),
 ("cal_start",721,"开元九年","文化","玄宗命一行改历，梁令瓒造游仪",
  "太史上奏旧历推算与所见日食有偏差。玄宗命一行改历，梁令瓒等参与制造黄道游仪。",
  "历法推算依赖可核的观测。黄道游仪用于测候，数年后史书所记水运浑天装置另有用途。",
  {xuan:"命改历",yi:"参与历法重订及观测"},"t212 astro yi",[]),
 ("bridge",721,"开元九年","经济","蒲津桥在开元年间增修",
  "蒲津是黄河渡口。《资治通鉴》在开元九年记新作蒲津桥，使用铁牛固定缆索。今山西永济蒲州故城西侧出土有关构件。",
  "《通鉴》将工程系在开元九年，另有材料记开元十二年改建。两处记法可同唐人桥赞和出土遗存对读。",
  {xuan:"在位时有蒲津桥工程",zhang:"传世文集存《蒲津桥赞》"},"t212 bridge iron bridge_text road",[bridge]),
 ("fields",722,"开元十年正月","经济","朝廷收回部分职田，拟补逃户与贫户",
  "朝廷下诏收回内外官职田，保留公廨田园。《旧唐书》记所收田拟补给逃户、贫下户所欠的丁田。",
  "职田原与官员职任相连。收回、仓粟补偿和补给民户是不同办理环节。",
  {xuan:"在位时下诏调整职田"},"xuan t212",[]),
 ("flood",722,"开元十年五月至八月","社会","伊、汝水泛滥，朝廷遣使存抚赈给",
  "五月伊、汝等水泛滥，河南府及许、汝等州居民受灾。八月，朝廷命陆象先赴汝州、许州等地存抚赈给。",
  "受灾和遣使有各自的月份。本纪另记黄河堤决等灾情，不能合成同一场洪水。",
  {xuan:"在位时命陆象先赈抚"},"xuan t212",[]),
 ("move",722,"开元十年秋","社会","河曲六州部分人户被迁往内地",
  "康愿子起兵被平定后，唐廷迁河曲六州部分居民到许、汝、唐、邓、仙、豫等州。编年史记了迁徙的数量与目的地。",
  "这次是朝廷组织的人户迁徙。入住后的耕作与赋役、原有亲族联系及人户自身意愿，史书记述有限。",
  {xuan:"在位时迁置人户",zhang:"参与处置康愿子起兵"},"t212 zhang",[]),
 ("north",723,"开元十一年正月","政治","玄宗北巡，并州改太原府、置北都",
  "玄宗自东都北巡，经潞州到并州。朝廷置北都，改并州为太原府，地方长官改称尹。",
  "北都设置有本纪和编年史可核。它与此前短暂设置于蒲州的中都处在两个地点。",
  {xuan:"北巡时置北都"},"xuan t212",[]),
 ("academy",723,"开元十一年","文化","丽正书院聚学士，张说总领修书",
  "朝廷在丽正书院集召学者，徐坚、贺知章等或修书或侍讲，命张说总领。陆坚批评其用度，张说则主张继续。",
  "书院有讲读与整理文献等差遣。早先丽正殿校书可以与后来的书院建置和改名分开读。",
  {xuan:"在位时聚学士于丽正书院",zhang:"奉命总领修书"},"t212 zhang",[ "v239_obj_sibu"]),
 ("permit",723,"开元十一年八月","社会","朝廷命州县安集逃移人户",
  "此前下令检括逃移人户。玄宗另下敕，担心办理过程形成烦扰，命各地州县就地安集，使迁居者得以经营生计。",
  "敕令承认督办可能有扰民后果。是否原地登记、开垦、纳税，须与次年的具体规定合读。",
  {xuan:"命地方安集人户"},"t212 yu",[]),
 ("guard",723,"开元十一年十一月","军事","朝廷选长从宿卫，分番入值",
  "朝廷命萧嵩和京兆等地长官选府兵及白丁为长从宿卫，分番入值，免杂役。史书也记张说此前提出改进宿卫募选。",
  "政策先有募选和番次安排，725年再见彍骑设置记载。两步有不同名称，旧有府兵也有其后续变化。",
  {xuan:"在位时颁发选宿卫命令",zhang:"此前建言改变宿卫募选"},"xuan t212 zhang",[]),
 ("rooms",723,"开元十一年","政治","政事堂改称中书门下，设五房分办事务",
  "张说奏改政事堂名为中书门下，在其后设五房分掌事务。这里的中书门下指议政办事机构。",
  "中书省、门下省分别有日常职责。改名与增设事务分工连在一起，可从官署组织理解此举。",
  {xuan:"在位时调整议政机构",zhang:"奏请设五房分办事务"},"t212 zhang",[]),
 ("survey",724,"开元十二年四月","文化","南宫说等分地观测日影和北极高度",
  "朝廷命太史监南宫说等在多地测量夏至正午的日影和北极出地高度。《通鉴》列阳城、浚仪等观测数据。",
  "同一节令多地测量，可以比较地点带来的差异。这些是史书所载古代度量数据，不能直接作为现代测量值。",
  {xuan:"下命分地观测",yi:"所参与的新历编订利用观测资料"},"t212 astro yi",[]),
 ("levy",724,"开元十二年六月","经济","逃户获准归首垦闲田，宇文融出巡议定赋役",
  "朝廷准逃移人户申报并开垦所居地闲田，按情况收税，规定免除部分赋役。宇文融为劝农使，巡行州县与吏民议定办理。",
  "列传与食货志对蠲免年数记载不同。归首、登记、所纳轻税和原有租庸征收须分开理解。",
  {xuan:"发布归首与赋役诏令",yu:"任劝农使巡行州县"},"t212 yu money",[]),
 ("counts",724,"开元十二年八月以后","经济","宇文融任御史中丞，括户数字遭质疑",
  "宇文融获任御史中丞。编年书说官府上报增录大量客户及田亩，也记地方虚张数字。户部侍郎杨玚反对部分征收办法。",
  "申报的户数受地方考核影响。有关反对意见可以说明负担怎样转移，不能依据一个总数推断新增人口或土地。",
  {xuan:"听取括户争议",yu:"主持调查及申报"},"t212 yu money",[]),
 ("qi",725,"开元十三年二月","军事","朝廷置彍骑，分隶诸司",
  "《旧唐书》记开元十三年设置彍骑，分隶诸司。《通鉴》把这一名称连到此前的长从宿卫。",
  "先有募选长从，后来另定名称和隶属。两次记录可用来追查京师宿卫的制度变化。",
  {xuan:"在位时置彍骑"},"xuan t212",[]),
 ("jixian",725,"开元十三年四月","文化","书院改称集贤殿书院",
  "玄宗以集贤为殿名，设置学士与直学士，命张说知院事，徐坚为副。书院职事包括修书和讲读。",
  "从丽正到集贤期间，书籍整理和人员任命都有延续与调整。可和721年奏进四部书目的记录并读。",
  {xuan:"更名并任命书院官员",zhang:"奉命知院事"},"t212 zhang",[ "v239_obj_sibu"]),
 ("clock",725,"开元十三年十月","文化","水运浑天装置制成",
  "编年史记水运浑天装置制成，以水推动轮轴来演示天体运动，并以钟鼓报时。参与研制者包括一行、梁令瓒和工匠。",
  "它和黄道游仪不同，主要用于演示与报时。《旧唐书》也记装置后来运转受阻。",
  {xuan:"在位时制成水运装置",yi:"与梁令瓒等参与研制"},"t212 astro yi",[]),
 ("fengshan",725,"开元十三年十一月","文化","玄宗封泰山，禅礼在社首举行",
  "玄宗登泰山祭天，次日在社首祭地。张说等先前参与拟定仪制，苏颋等承担撰文差遣。朝廷在礼毕后颁诏赦免。",
  "登山、祭地和礼毕朝贺分别有记录。仪仗、人员与供给牵涉沿途地方，后来的唐摩崖也有单独的刻石纪年。",
  {xuan:"主持泰山封禅",zhang:"参与筹备仪制", "t_suting":"奉命撰朝觐碑文"},"t212 xuan zhang stele v239_su",[stele]),
 ("stele",726,"开元十四年九月","文化","《纪泰山铭》勒刻于岱顶大观峰",
  "封禅后，玄宗撰书《纪泰山铭》，刻于泰山大观峰崖壁。刻石留下日期及朝廷对祭礼的叙述。",
  "先查崖壁位置和纪年，再和本纪所记前一年的礼仪日次对照。铭文中的礼制主张可按其文体阅读。",
  {xuan:"撰文并书铭"},"stele mount xuan",[stele]),
]
events=index("events")
ids={}
for key,year,date,category,title,body,impact,roles,keys,linked in rows:
    eid=ids.setdefault(key,f"v240_{key}")
    put("events",events,eid,sortYear=year,year="开元初（713—721）" if key == "warehouse" else f"{date}（{year}）",title=title,body=body,impact=impact,
        kind="历史事件",category=category,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=linked)
ying=events["v239_ying"]
ying["people"]=unique(ying["people"]+[jiang])
ying["peopleRoles"][jiang]="参与营州复置和营建"

objects=index("objects")
put("objects",objects,bridge,title="蒲津渡铁牛与浮桥锚碇",subtitle="黄河东岸出土的唐代桥头构件",
    body="从铁牛看桥头\n\n永济蒲州故城西侧的蒲津渡遗址出土铁牛、铁人和锚固用铁件。铁牛与地下锚碇组合，和水面浮桥的牵系有关。今天能直接观察的是桥头构件。\n\n把渡口放回黄河两岸\n\n蒲州与关中隔黄河相望，蒲津渡是连通两岸的地点。水位与河道会变，浮桥和岸边设施需要分别维护。考古所见还涉及后世道路和渡口，不同时期有各自的设施。\n\n如何读营建年份\n\n《通鉴》在开元九年记新作蒲津桥，唐人另有《蒲津桥赞》。桥梁文献和实物所说明的内容各异。单凭一则工程纪年，不能确定每一件出土铁器的铸成日期。",
    note="遗址位于山西永济蒲州故城西侧，浮桥桥面无完整实物可见。",
    people=[zhang,xuan],sources=evidence("bridge iron bridge_text t212 road"),dynasties=["tang"],symbol="building.columns")
put("objects",objects,stele,title="《纪泰山铭》摩崖",subtitle="岱顶大观峰保存的唐玄宗封禅铭文",
    body="写在崖壁上的日期\n\n刻石位于泰山大观峰。玄宗在725年到泰山举行封禅，摩崖于次年勒刻。阅读时可先分辨铭文纪年和它所回述的典礼。\n\n铭文怎样记一场祭礼\n\n铭文由玄宗撰书，说明朝廷如何陈述告祭与祈福。编年史另记祭天、祭地、朝贺与赦令的次序。文章的政治表达与礼仪的日次可以互相参看。\n\n把唐摩崖放在泰山石刻中\n\n大观峰的摩崖与秦刻石、其他朝代题刻所在位置和文体有别。可借文物管理机构的图文和释文核对碑面，再回到具体年份。",
    note="原刻在岱顶大观峰。725年为玄宗封禅，726年为此铭勒刻。",
    people=[xuan,zhang],sources=evidence("stele mount t212"),dynasties=["tang"],symbol="doc.text")

chapters={
 zhang:[
  ("制诰与魏元忠案","张说在武周时任凤阁舍人，因文书差遣参与朝议。魏元忠被告发时，他被要求出面作证，史书载他在庭上没有认可指控。此事另见宋璟传，涉及作证和审理。后世所记对话宜同官职与处分经过一起阅读。","zhang v237_song","@v235_wei_case",[song]),
  ("先天与开元初的任免","玄宗在先天二年诛处太平公主一方后，张说被召回中枢。姚元之入相后，张说转出任相州刺史。其后他还任地方军职。时间上有数次离朝和召回，开元九年再次入相不能视为此前一直任相。此番任命以兵部尚书兼参政，后来又有朔方军差遣。","zhang t210 t212","@v43t_xiantian @v43t_kaiyuan_governance appoint",[xuan]),
  ("河曲战事与安置","康待宾起兵后，唐廷遣王晙等处置，张说参与处理归附的党项部众。翌年又有康愿子起兵和六州人户迁徙。两年里军事行动和行政安置分别推进。编年书关于迁居数目的叙述，难以代替每户的名册与去向。","zhang t212 xuan","liuhu move",[wang,xuan]),
  ("宿卫规则与中枢办公","张说提出用分番宿卫调整旧有兵员供给。朝廷下令挑选长从，后来又置彍骑。他也建议改政事堂为中书门下，设五房分掌事务。军队的选人、服役和宫廷中枢的行政分工，各有不同的办事机构。","zhang t212 xuan","guard rooms qi",[xuan]),
  ("主持书院又筹备封禅","丽正书院集召学士后，由张说总领修书，后来他又知集贤院事。玄宗准备封禅时，张说参与拟定仪制，源乾曜对此前筹议持异议。人员和仪式都须另行安排，书院修书并没有因此成为典礼的附带工作。","zhang t212","academy jixian fengshan",[xuan,jiuling]),
  ("礼成以后仍有不同评价","泰山封禅后，赏授如何分给随行者引起争议。编年史记张九龄曾就此进言。岱顶唐摩崖是玄宗次年撰刻的公开文字，另有张说奉命制作的礼仪文辞。对读这些材料，可兼看朝廷的自我表述、典礼分工与官员异议。","zhang t212 stele mount","fengshan stele",[xuan,jiuling]),
 ],
 yu:[
  ("从富平属官进入御史台","宇文融是京兆万年人，开元初任富平主簿，后来为监察御史。列传交代源乾曜等重视他的吏干。到721年他把人户逃移、名籍不实和赋役问题一并报告朝廷。先有任命与奏议，再有地方办理的制度。","yu t212","register",[xuan]),
  ("迁出原籍的人如何登记","朝廷先令有司讨论查核。723年下敕担心催办生扰，命州县安集。到次年准许人户在所在地归首、垦闲田，并规定征役和轻税。可按次序看，朝廷并未始终要求每个人都回原籍，迁住地也逐渐进入办理范围。","yu t212 money","register permit levy",[xuan]),
  ("按户调查也要按田调查","宇文融为劝农使，列传记分遣劝农判官检查户口与田亩。按原籍和迁入地核对，可以防止漏征或两处并征。是否纳入名籍与当年具体承担的赋役是两项问题，临时减免规定的年数在不同史料中也有分歧。","yu t212 money","levy counts",[xuan]),
  ("地方申报为什么值得怀疑","《通鉴》和《旧唐书》均报告新增客户很多，也记州县为迎合上级而虚列、甚至把已经登记的人户算作客户。数字保留了官府当时的申报结果，无法据此直接推算人口增长。数据怎样得到与它看起来有多大同样重要。食货志还把田亩列为另一项统计。","yu t212","counts",[xuan]),
  ("还有谁承担了征收压力","户部侍郎杨玚等反对部分办法，认为新附客户免部分税之后，原有居民仍可能承担负担。地方官也有人指出邻里代缴和农时受扰等问题。奏议反映的是制度执行中的争论，哪些负担确实发生还得按地方材料核实。","yu t212","permit levy counts",[xuan]),
  ("财政事务后来进入宰辅争议","宇文融的差遣牵动户部、州县和中枢。列传记张说对办法多次表示异议，两人后来又有政治上的冲突。宇文融还曾短期入相。理解他的职务变化，应把括户得来的申报、官员的不同意见和其后的官场处分分别查证。","yu zhang","levy counts rooms",[zhang,xuan]),
 ],
 yi:[
  ("僧人的学业与历算差遣","一行俗姓张，出家后以法名著称。列传既写他研读佛典，也写他通历法。玄宗朝太史部门报告旧历推算与日食不合，朝廷命其参与重订。佛教僧侣身份和受命历算并不矛盾，史书这里记录的是一项具体的学术差遣。","yi astro t212","cal_start",[xuan]),
  ("黄道游仪要测什么","新历需要推算日月和星宿的位置。一行所议包括怎样按黄道观测，梁令瓒等参与制作游仪。天文志记先有木样，之后又用金属制作。拿仪器对照天象，这一步为后续历法编订提供观测办法，和完成整部新历还有距离。","astro yi","cal_start survey",[xuan]),
  ("在不同地点看同一个夏至","南宫说等奉命在不同地区测日影和北极出地高度。测同一个节令，可以把日影差异同地点联系起来。古书列阳城、浚仪等地的数据。小数记法、尺数和地名都需还原到当时条件，不能据一个数值给出今天的精确坐标。","astro t212","survey",[xuan]),
  ("水运装置怎样表现天体运动","史书另载以水推动轮轴的浑天装置，能演示星宿运转，并按时间以钟鼓示意。它由多人协作制造，天文志还记金属部件后来运转不灵。这段叙述可以读当时如何设想机械和天象的对应，不能据此推出装置始终准确。","astro yi t212","clock",[xuan]),
  ("新历的完成与颁行","一行在世时参与编订，去世以后仍由朝廷人员整理和推行。传记和历志记述不同步骤。预报修订、制造仪器、留下观测记录和正式采用新历，均有各自的日期和成果，不宜把早年朝廷下命就当成历法已经颁布。","astro yi","cal_start survey clock",[xuan]),
  ("一行研究留下什么证据","在这一段历史里，诏命说明朝廷为什么组织改历，报告保存测景和比较方法，天文志还记两类装置。现今阅读主要依赖传世文字，工作细节以可核对的记录为准。兼看梁令瓒、南宫说等人，能辨认仪器、观测与推算各由谁完成。","yi astro t212","cal_start survey clock",[xuan]),
 ],
 jiang:[
  ("由明经进入地方事务","姜师度通过明经入仕，神龙年间见于易州刺史与河北营田等任命。列传记他在靠海区域开渠，并利用先前的水道以方便转运。各地渠道有不同地形与用途。比如河北的平虏渠，列传把它和躲避海路风险联系起来。","engineers","warehouse",[]),
  ("陕州仓粮先坐车再上船","开元初姜师度任陕州刺史。史书记太原仓处于两京水陆运输的衔接地，粮食旧须先由车运至河边，再装船。姜师度开凿通道，把仓中粮食送到近水处装船。这里的太原仓是陕州的仓名，与后来的北都太原府有别。列传另记姜师度后来调任河中尹。","engineers","warehouse north",[xuan]),
  ("营州营建为什么需要支度","717年恢复营州柳城治所时，姜师度和宋庆礼等奉命前往。姜师度有营田、支度的差遣，涉及营建所用物资和地方粮食安排。城址建成、设官与随后恢复屯田并不同步，后人的记述也分别着重于几个环节。","t211 engineers","@v239_ying @v239_farm",[qing,xuan]),
  ("经营盐池与农田不是一项工程","列传还记姜师度治理安邑盐池的水道，在同州等地又用河水和陂池经营稻田。盐池需处理水道与生计，稻田工程则涉及灌溉与屯田。记载所列面积和收获可以用于认识规模，难以据此重算每户产量。","engineers","warehouse puzhou",[xuan]),
  ("有奏议并未推行","有人建议设置盐铁官以取收益。姜师度和强循参与其事，列传又记有反对意见，相关方案最终未能推行。判断一项措施是否确实执行，需要读后续记载。官员受命议定、主持调查和地方已经征收，各有不同证据。","engineers","fields warehouse",[xuan]),
  ("从转运细节读两京关系","在姜师度履历中，仓粮由哪个环节搬运、哪里接船、附近州县能否供应，是理解两京关系的具体问题。陕州通道可和渡桥的不同用途一起比较。史书褒称节省转运成本，但没有留下完整账目与工程图。","engineers t212 bridge","warehouse bridge",[xuan]),
 ],
 xuan:[
  ("从查户到地方安集","朝廷先受宇文融建议讨论核查，后要求州县安集迁居人户，再允许在新居地开垦和归首。地方申报数量受到上级考核影响。三次安排可据诏令和奏议分开读。","t212 yu money","register permit levy counts",[yu]),
  ("泰山礼仪和摩崖的两个日期","玄宗于725年祭天、祭地，次年岱顶刻《纪泰山铭》。宋代编年史保存仪程，崖壁则留下唐代铭刻。可分别阅读典礼怎样举行、铭文怎样陈述典礼。","t212 xuan stele mount","fengshan stele",[zhang]),
 ],
 wang:[
  ("从归附人户议论到河曲战事","王晙此前已就河曲归附居民如何安置建言。721年康待宾起兵，王晙奉命参与处置。各次归附、起兵和迁徙有不同的人群与纪年，不能用同一个称呼概括。","generals xuan t212","liuhu move",[xuan,zhang]),
 ],
}
articles=index("articles","person")
for pid,parts in chapters.items():
    if pid not in articles:
        put("articles",articles,pid,title=people[pid]["name"],dek=people[pid]["summary"],sections=[],sources=[])
    article=articles[pid]
    article["sections"]=[part for part in article["sections"] if "_v240_" not in part["id"]]
    for number,(title,body,keys,related,figures) in enumerate(parts,1):
        links=[eid[1:] if eid.startswith("@") else ids[eid] for eid in related.split()]
        article["sections"].append(dict(id=f"{pid}_v240_{number}",title=title,text=body,kind="史实与解读",
                                        people=figures,events=links,sources=evidence(keys)))
    article["sources"]=unique(article["sources"]+[sid for part in article["sections"] for sid in part["sources"]])
    people[pid]["sources"]=unique(people[pid]["sources"]+article["sources"])
period="玄宗开元前期"
associations=[
    (xuan,zhang,"主持书院与封禅筹备的宰相","任其议政与知书院事的皇帝","张说参与开元宿卫与礼仪制度调整。","zhang t212"),
    (xuan,yu,"奉命查核户籍的御史","批准检括建议的皇帝","宇文融后来作为劝农使在州县办事。","yu t212"),
    (xuan,yi,"参与改历与仪器制作的僧人","命其参与改历的皇帝","新历讨论和仪器制作皆有天文志。","yi astro"),
    (xuan,jiang,"办理转运和营田的地方官","其任内主持地方工程的皇帝","姜师度在开元初转运粮食并参与营州复置。","engineers t211"),
]
pairs={(a,b) for a,b,*_ in associations}
data["associations"]=[r for r in data["associations"] if not (r["period"]==period and (r["from"],r["to"]) in pairs)]
for origin,target,role,inverse,note,keys in associations:
    data["associations"].append({"from":origin,"to":target,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
context=index("reignContexts","person")[xuan]
context["people"]=unique(context["people"]+[zhang,yu,yi,jiang])
context["events"]=unique(context["events"]+list(ids.values()))
context["sources"]=unique(context["sources"]+evidence("t212 zhang yu yi astro bridge stele mount"))
profile=index("dynastyProfiles")["tang"]
section=next(r for r in profile["sections"] if r["id"]=="tang-government")
addition="开元中期，逃移人户的登记办法反复调整。朝廷先令查核，再要求安集，后来允许登记与开垦并规定赋役。官府申报的户数既能看到施行规模，也有地方虚报的记录。两京的供给则离不开不同地点的仓、道路与渡口。陕州仓粮要过水陆交接，黄河蒲津的铁牛和锚碇也留下渡桥营建的物证。"
if addition not in section["text"]:
    section["text"]+="\n\n"+addition
section["sources"]=unique(section["sources"]+evidence("t212 yu engineers bridge"))
profile["sources"]=unique(profile["sources"]+section["sources"])
data["version"]=214
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
