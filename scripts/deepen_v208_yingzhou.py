#!/usr/bin/env python3
"""Connect the Yingzhou conflict, local recovery and the return of Li Xian."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (207, 208)

wu, rui, zhong = "t_wuzetian", "t_ruizong", "t_zhongzong"
di, lou, yao = "t_direnjie", "t_loushide", "t_yaochong"
wang, lai, zhaode, wcs = "t_wangxiaojie", "t_laijunchen", "t_lizhaode", "t_wuchengsi"
jin, sun, qap = "t_li_jinzhong", "t_sunwanrong", "t_mochuo"
altar = "v234_obj_songshan_altar"
refs = dict(t205="v233_t205", annals="v43t_jts6", heirs="v43t_jts7", di="v233_di",
            wang="v233_wang", lai="v233_lai", li="v233_li")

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
    return [refs[key] for key in keys.split()]

sources = index("sources")
for key, title, url, note in [
    ("t206", "《资治通鉴》卷二百六·唐纪二十二", "https://zh.wikisource.org/wiki/資治通鑑/卷206", "记营州战事后段、分道安抚、李显回朝与默啜入河北。"),
    ("khitan", "《旧唐书》卷一九九下·契丹传", "https://zh.wikisource.org/wiki/舊唐書/卷199下#契丹", "载营州都督与契丹部落关系、李尽忠与孙万荣先后领众。"),
    ("turks", "《旧唐书》卷一九四上·突厥传", "https://zh.wikisource.org/wiki/舊唐書/卷194上", "记默啜联周击契丹时的条件、和亲争议及随后交战。"),
    ("altar", "登封市基层政务公开｜大周封祀坛遗址", "https://df.jiceng.zhengzhou.gov.cn/020007/3631964.jhtml", "标明遗址在登封城西万羊岗，并说明其与少室祭地的关系。"),
    ("song", "河南博物院｜武则天金简及其礼仪背景", "https://www.chnmus.net/ch/collection/appraise/details.html?id=512159938008391396", "辨析嵩山封禅和数年后投金简，说明两次活动的地点和年月。"),
]:
    refs[key] = f"v234_{key}"
    put("sources", sources, refs[key], title=title, url=url, note=note)

people = index("people")
for pid, name, call, summary, note, keys in [
    (jin,"李尽忠","契丹首领，曾任松漠都督","696年与孙万荣起兵攻陷营州，自立为可汗，当年去世。","唐史另以朝廷所改的贬称记他。一人的姓名和史书称呼可随叙事变化。","khitan annals t205"),
    (sun,"孙万荣","契丹首领，曾任归诚州刺史","与李尽忠在营州起兵，继领部众。先后与武周、奚及突厥发生冲突，697年败亡。","《旧唐书》记他是李尽忠的妻兄。","khitan annals t205 t206"),
    (qap,"阿史那默啜","第二突厥汗国可汗","一度接受武周册授并出兵攻契丹，后因婚议与其他争端转而攻河北。","唐史记其名默啜。与较早的骨笃禄可汗分属不同任期。","turks t205 t206 annals"),
]:
    put("people", people, pid, name=name, call=call, summary=summary, note=note, parent=None,
        kind="人物", dynasty="tang", era="武周时期", temple="", reign="", sources=evidence(keys))

rows = [
    ("songshan",696,"万岁登封初","文化","武则天封嵩岳、禅少室",
     "武则天在嵩山举行封礼，随后在少室山一带行禅礼。登封城西万羊岗的大周封祀坛遗址与祭地环节相联系。",
     "嵩岳封礼与少室祭地有不同仪式。数年后嵩山投金简又是另一活动，不能以金简的年代推定封禅日期。",
     {wu:"主持嵩山封禅"},"annals t205 altar song",[altar]),
    ("relief",696,"万岁登封初","经济","封禅后朝廷颁行给复",
     "封禅后朝廷颁布蠲免。《旧唐书》记洛州百姓给复二年，登封、告成二县三年，《通鉴》另记免当年租税的诏文。",
     "给复是一定范围和期限内的免税役安排。不同史书这里记录的地域、期限和对象须分别核对。",
     {wu:"封禅后颁布蠲免"},"annals t205",[]),
    ("yingzhou",696,"万岁通天元年五月","军事","李尽忠、孙万荣攻陷营州",
     "曾受授松漠都督的李尽忠与归诚州刺史孙万荣在营州举兵，营州都督赵文翙被杀。李尽忠自号可汗。",
     "《旧唐书》契丹传把冲突与赵文翙对待部众的方式相联系。起兵者原有的唐授官号，也说明当地关系在冲突前已有较长的交涉与任官方式。",
     {wu:"在位时遣军回应",jin:"领众起兵，自号可汗",sun:"与李尽忠共同举兵"},"annals khitan t205",[]),
    ("valley",696,"万岁通天元年八月","军事","武周军在硖石黄獐谷失利",
     "曹仁师、张玄遇、麻仁节等与契丹交战失利，张玄遇和麻仁节被俘。",
     "此役发生在营州失陷之后，与次年王孝杰在东硖石谷战败各有纪年。",
     {wu:"在位时发兵应对",jin:"仍领契丹部众",sun:"参与契丹一方作战"},"annals khitan t205",[]),
    ("succession",696,"万岁通天元年秋","政治","李尽忠去世，孙万荣继领其众",
     "朝廷继续发兵时，李尽忠去世，孙万荣继而领众。孙万荣后来攻冀州，河北多地受到战事影响。",
     "起兵者的领导交接发生在战争期间。李尽忠、孙万荣和默啜分属不同角色，行动不能并作一人。",
     {jin:"去世",sun:"继领部众",wu:"仍在位并遣将"},"annals khitan t205",[]),
    ("east_valley",697,"神功改元前春","军事","王孝杰在东硖石谷败亡",
     "王孝杰与苏宏晖等与孙万荣军交战，武周军失败，王孝杰死于战场。",
     "此役是对契丹作战，与王孝杰此前在安西四镇和素罗汗山的两场战事分别发生。",
     {wang:"在对契丹作战中败亡",sun:"领军与武周军交战",wu:"在位时遣将出兵"},"t206 annals wang khitan",[]),
    ("six_prefectures",697,"神功改元前","社会","默啜索六州降户与物资，武周允给",
     "契丹战事尚未结束时，默啜要求交还安置在丰、胜、灵、夏、朔、代六州的突厥降户，又索粮种、布帛、农具和铁。周廷议论后允给人户与物资。",
     "武周官员对是否应允有不同意见。降户是早年降附并被安置的居民，再迁涉及他们的住地和生计。编年所记帐数难逐户核对。",
     {wu:"决定允给人户与物资",qap:"向武周提出条件"},"t206 turks",[]),
    ("end",697,"神功改元前六月","军事","孙万荣军败散，孙万荣被杀",
     "孙万荣一方与武周军相持时，默啜出兵攻其后方，奚部亦有脱离者。孙万荣败走，后来被自己的随从所杀。",
     "旧史记录武周军、奚和突厥分别参与，战局变化由多方行动促成。部众此后也有不同去向。",
     {wu:"在位时平息营州战事",sun:"败走后被随从杀死",qap:"出兵攻契丹后方"},"t206 annals khitan turks",[]),
    ("pacify",697,"神功改元前","社会","狄仁杰等分道安抚河北",
     "营州战事结束后，朝廷命武懿宗、娄师德、狄仁杰分道安抚河北。王求礼、杜景俭后来主张区分主动参与者与被胁从的居民，武则天接受宽免胁从者的建议。",
     "战后治理包括辨别胁从、安顿居民和恢复地方秩序。不同官员对归来者的处置并不一致。",
     {wu:"遣官分道安抚",di:"受命分道安抚",lou:"受命分道安抚"},"t206 di annals",[]),
    ("lai",697,"神功改元前六月","政治","来俊臣、李昭德同日被处死",
     "《旧唐书》本纪同记来俊臣和李昭德被处死。李昭德此前已被外贬，来俊臣则先因告密与推事受到任用，后获罪。",
     "两人死在同一天，各有案件与政治背景。与其前后任官及同时人申辩、指证的记载可分开阅读。",
     {wu:"在位时处死两人",lai:"获罪被处死",zhaode:"同日被处死"},"annals t206 lai li",[]),
    ("return",698,"圣历元年三月","政治","庐陵王李哲从房州回神都",
     "朝廷遣徐彦伯召庐陵王李哲及王妃、诸子赴神都。李哲即李显，当时仍以庐陵王身份回朝。",
     "三月抵达神都，九月才重新成为皇太子。683年末至684年初的首次登位和705年复位各有不同背景。",
     {wu:"遣使召还庐陵王",zhong:"从房州回神都",di:"曾劝召还庐陵王"},"t206 annals heirs di",[]),
    ("marriage",698,"圣历元年八月","军事","武延秀赴突厥婚议破裂，默啜攻河北",
     "周廷遣武延秀赴突厥迎娶默啜之女。默啜以所求是李唐宗室子弟为由拒绝，扣留武延秀，随后进攻河北。《通鉴》还载他列举对物资和使团待遇的不满。",
     "696年至697年默啜曾参与对契丹作战。后来双方改以婚议商谈，交涉破裂后出现另一场战争。",
     {wu:"派出婚使并在战事发生后遣军",qap:"拒绝婚议并领兵进攻"},"t206 annals turks",[]),
    ("harvest",698,"圣历元年秋","经济","卫州刺史敬晖令民先回田收获",
     "默啜进攻时，有州征人修城。卫州刺史敬晖认为秋收所获也是守城所需，令当地百姓退回田间收割。",
     "这是《通鉴》所载一州的临时安排。征役、收获和城防的取舍，可以在地方治理中具体观察。",
     {wu:"在位时发生卫州的秋收与守城安排"},"t206",[]),
    ("heir",698,"圣历元年九月","政治","庐陵王重新受立为太子，复名李显",
     "回到神都数月后，庐陵王李哲被重新册立为皇太子，并恢复原名李显。武周国号此时仍在使用。",
     "李显回朝、获立为储与正式复位是三个阶段。朝臣曾为储位提出不同主张，狄仁杰、王方庆、王及善等人的建议分别见于史书。",
     {wu:"册立皇太子",zhong:"重新受立并恢复原名",di:"曾主张召回并立其为储",rui:"此前为皇嗣"},"t206 annals heirs di",[]),
    ("yao",698,"圣历元年十月","政治","姚元崇由夏官侍郎入相",
     "姚元崇以夏官侍郎参议朝政，李峤同日拜相。《通鉴》此前已记他在契丹战事中经办军书。",
     "姚元崇即后来的姚崇。这次入相在武周时期，早于玄宗开元初年的任相。",
     {wu:"任命姚元崇参与议政",yao:"以夏官侍郎拜相"},"t205 t206 annals",[]),
]
events = index("events")
ids = {"lai":"v43t_lai_executed","heir":"v43t_heir_return"}
for key, year, date, category, title, body, impact, roles, keys, related in rows:
    eid = ids.setdefault(key, f"v234_{key}")
    put("events", events, eid, sortYear=year, year=f"{date}（{year}）", title=title,
        body=body, impact=impact, kind="历史事件", category=category,
        people=list(roles), peopleRoles=roles, sources=evidence(keys), objects=related)

objects = index("objects")
put("objects", objects, altar, title="登封大周封祀坛遗址", subtitle="万羊岗上与少室祭地相关的坛址",
    symbol="building.columns", people=[wu], dynasties=["tang"],
    body="坛址在哪里\n\n登封市公布的遗址位于城西万羊岗，和少室山一带的祭地活动相关。地方文保资料可用来识别遗址位置及保护对象。\n\n礼仪分几处进行\n\n《资治通鉴》和《旧唐书》分别记武则天封嵩岳及禅少室。地名相近，礼仪空间和活动有所分工。读考古现场时，可以用原有地点和文字记载相互核对。\n\n从礼仪再看给复\n\n史书在封禅纪年之后记蠲免，涉及洛州和登封、告成等地。坛址为礼仪留下物证，给复命令则须由文献核查。",
    note="现存的是与祭地相联系的遗址。嵩山投金简另有纪年和出处。", sources=evidence("altar annals t205 song"))

chapters = {
    jin: [
        ("松漠都督的来历", "李尽忠在起兵之前已经受唐朝官号，为松漠都督。《旧唐书》把其部族首领先后获得的官职写在契丹传里。松漠都督既是唐廷授予的名号，也要依托契丹首领对本部的实际影响。读营州事件，可以先看两层关系怎样重叠。", "khitan annals", "yingzhou", [wu, sun]),
        ("营州都督与当地部众", "《旧唐书》把事变的前情与赵文翙对部众的处置相连。在营州，武周任命的官员和原有契丹首领并存，双方发生严重冲突。正史的叙述可以核查朝廷如何解释起兵，契丹方面关于此前交涉的文书并未完整保存。", "khitan t205 annals", "yingzhou", [sun, wu]),
        ("妻兄孙万荣一同举兵", "孙万荣在史书中是李尽忠的妻兄，曾任归诚州刺史。两人在营州举兵后，赵文翙被杀。李尽忠自号可汗。起兵前受授的官号与此后自称的可汗有不同来历，不能依据后来的称号倒推此前已完全脱离武周。", "khitan annals t205", "yingzhou", [sun]),
        ("营州失陷后的第一次大败", "周廷派将领回应营州失陷。696年八月，周军在硖石黄獐谷失利，张玄遇、麻仁节被俘。李尽忠尚在契丹首领的位置上。次年东硖石谷之战的周军主将是王孝杰，虽然地名相近，交战年月和参战将领有别。", "annals t205 t206", "valley east_valley", [wu, wang, sun]),
        ("旧史用什么名字记他", "武周朝廷把李尽忠改称尽灭，也给孙万荣另加贬称。《旧唐书》本纪以诏令后的称呼接着记战事，人物传和其他段落仍有原名。阅读时先核对人名变化，可免误以为这些称呼另指一位参战首领。", "annals khitan t205", "yingzhou succession", [wu, sun]),
        ("接掌部众的是孙万荣", "李尽忠当年去世，孙万荣接掌部众，河北战事仍持续。李尽忠未参与次年与王孝杰的交战。将696年的营州和硖石谷，与697年孙万荣所领部众往来于河北的记载并读，可以分清受封的官号与战时实际领众者的变化。曾经接受同一朝廷任命的两个首领，也分别处在战争的不同阶段。", "annals khitan t205 t206", "succession east_valley end", [sun, qap]),
    ],
    sun: [
        ("由归诚州任职到加入起兵", "孙万荣原任归诚州刺史，与李尽忠有姻亲关系。武周任官的背景说明，起兵两人并非初次与朝廷往来。696年，他们在营州对都督赵文翙发难，同一地区原有的官号和部族动员关系由此发生变化。《旧唐书》契丹传把赵文翙慢待部众和当地饥荒并列，说明为何地方官与首领的关系会恶化。", "khitan annals t205", "yingzhou", [jin, wu]),
        ("李尽忠死后领众", "李尽忠在696年秋季去世，孙万荣继领其众。他所领部众随后进入河北，旧史分记攻冀州、周廷发兵和当地居民所受影响。阅读营州之变时，李尽忠的去世与孙万荣最后的败亡相隔数月，并不发生在同一场交战。", "annals khitan t205", "succession valley", [jin, wu]),
        ("面对王孝杰的周军", "697年春，王孝杰和苏宏晖率周军与孙万荣军交战。《通鉴》和官修史都记周军失利、王孝杰身亡，月份和称呼需对照。旧史中的军数反映叙事所列的规模，难以获得两方可以独立核验的军籍。", "t206 annals wang", "east_valley", [wang, wu]),
        ("奚与默啜参与改变战局", "周军与孙万荣相持时，突厥默啜攻其后方，奚部也有脱离者。《通鉴》记孙万荣把老弱和家属留在柳城附近的新城，突厥攻破该城并掳走人口。战局的变化同时牵动战士与留居家属。沿史书各段分别看，能读到战争如何因数方决策而改变，以及原本随附者为何出现新的选择。", "t206 khitan turks", "east_valley end", [qap, wu]),
        ("败亡与战后安置", "孙万荣败走，后来被随从杀死。朝廷随后命各官分道安抚河北，王求礼、杜景俭后来主张区分主动参与者与被胁从的居民，武则天接受宽免胁从者的建议。将两条记录接起来，可以看见领军者败亡和战后处理地方人户是相继发生的不同事务。", "t206 annals di", "end pacify", [wu, di]),
        ("檄文里的庐陵王", "关于战事，史书还记孙万荣一方曾在文书中要求朝廷归还庐陵王。这是对周廷施压的说法，不能据此认定李显授权孙万荣。697年的战争和698年李显由房州回神都各有记录，也各有参与者。", "t206 annals heirs", "end return heir", [zhong, wu]),
    ],
    qap: [
        ("第二突厥汗国的可汗", "默啜是后突厥政权的可汗，继骨笃禄时期继续统领部众。唐史主要从来使、谈判和战争记录他的活动。用朝廷记录的可汗称号可以识别双方交涉节点，但不能只凭武周的册授判断汗国内部怎样治理。", "turks t205", "end marriage", [wu]),
        ("请求归还人户与出兵相连", "营州战事中，默啜向武周要求归还河西降户并表示愿助攻契丹。双方谈判还牵涉称号和边地物资。编年依次列出丰、胜、灵、夏、朔、代六州，又记朝臣曾就能否应允这些条件发生争论。这里的人户有自己的迁徙经历，交涉文本将其作为政治条件，旧史较少留下被归还者的个人声音。", "turks t205 t206", "six_prefectures end", [wu, sun]),
        ("与武周并非始终在同一方", "697年战局末期，默啜派兵攻孙万荣后方。周军、奚和突厥分别参与改变局势，目标不能完全等同。旧史有时强调周廷平事，有时强调默啜如何利用形势。顺次对读可辨认各方有哪些行动真正相互关联。", "t206 turks khitan", "end", [wu, sun]),
        ("和亲一方到达牙帐以后", "698年，武周派武延秀前往婚议。默啜表示希望以女嫁李唐皇室子弟，扣留武延秀。有关两方对婚姻对象与身份的陈述可见于外交争执。婚议和随后出兵河北都出现在当年，各有书信和官员往来记载。", "t206 turks annals", "marriage", [wu, wcs]),
        ("旧史也记录物资上的争端", "《通鉴》还把粮种、器物、布帛等问题列在默啜对武周的责问中。该文书是一个交战方说明缘由的材料。它可以帮助辨认争端涉及哪些事项，不能直接用来判定其中每项对物资质量的指责属实。", "t206 turks", "marriage harvest", [wu]),
        ("进攻河北后当地如何应对", "婚议破裂之后，默啜所领军队进入河北，定州等地受害。州县有征人修城的应对，也有卫州先放民收获的临时安排。放在同一时期看，边境交涉失败如何影响地方人力、庄稼和居民流动，会比只看首领和朝廷的任命更具体。", "t206 annals turks", "marriage harvest", [wu, di]),
    ],
    di: [
        ("营州战后怎样辨别胁从", "697年，狄仁杰与武懿宗、娄师德等奉命分道安抚河北。史书记他们对随附契丹者有不同处置。《通鉴》另外记王求礼、杜景俭为被迫随附的居民辨冤，朝廷同意不追罪。这是离开彭泽任职后又有民政差遣的一段具体经历。", "t206 di annals", "pacify end", [wu, lou]),
        ("房州召还与九月立储", "狄仁杰支持召回庐陵王，王方庆、王及善等也曾为储位建言。李显三月回到神都，九月才重新受立，仍在武周名下。史载各人奏议可据原文查读，无法确认某段私人对话单独决定了继承。", "t206 di heirs annals", "return heir", [wu, zhong, rui]),
    ],
    wu: [
        ("少室祭地与封禅后的蠲免", "在嵩岳封礼之后，武则天又到少室行禅礼。登封城西万羊岗坛址可对应祭地地点。史书还在礼仪之后记免税役的诏令。祭礼、物证和民户实际负担各需参考不同材料。", "annals t205 altar", "songshan relief", []),
        ("北方战事与继承安排交错", "营州之变后，武周曾同默啜交涉，他随后出兵攻击孙万荣后方。698年和亲破裂，突厥进攻河北。同年三月李显已回神都，九月受立。把交涉和储位各按月份读，可以区分谁先作了什么决定。", "t205 t206 annals heirs turks", "yingzhou end marriage return heir", [qap, zhong, di]),
    ],
    yao: [
        ("开元以前已在武周处理军书", "营州战事使军书积压，姚元崇在夏官任职期间经办文书。698年由夏官侍郎参议政事。史书可按任免确认他在武周已入相。后来玄宗任他为相主持开元初政，是另一个年份和政治处境。", "t205 t206 annals", "yingzhou yao", [wu]),
    ],
    zhong: [
        ("三月先回朝，九月才立储", "房州的庐陵王李哲接到召还命令，与家人赴神都。武周史料把三月抵达和九月册储分别记载，后者又命恢复李显之名。李显此时是皇太子，其后至705年才正式复位。", "t206 annals heirs", "return heir", [wu, di, rui]),
    ],
    wang: [
        ("第三场战事的结局在东硖石谷", "696年素罗汗山失利后，王孝杰后来重新领军。697年与契丹孙万荣作战时兵败身亡。这一结局可以与此前青海被俘后归来、安西获胜以及素罗汗山免职分别核查。", "t206 annals wang", "@v233_defeat east_valley", [sun, wu]),
    ],
}

articles = index("articles", "person")
for pid, parts in chapters.items():
    if pid not in articles:
        put("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [part for part in article["sections"] if "_v234_" not in part["id"]]
    for number, (title, body, keys, related, figures) in enumerate(parts, 1):
        links = [event[1:] if event.startswith("@") else ids[event] for event in related.split()]
        article["sections"].append(dict(id=f"{pid}_v234_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=links, sources=evidence(keys)))
    article["sources"] = unique(article["sources"] + [s for part in article["sections"] for s in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "万岁通天至圣历初"
associations = [
    (wu, jin, "攻入营州的契丹首领", "营州事变时在位的武周皇帝", "李尽忠曾受唐官，696年起兵。", "annals khitan t205"),
    (wu, sun, "继领契丹部众的对手", "营州战事期间发兵的武周皇帝", "孙万荣于697年败亡。", "annals t206 khitan"),
    (wu, qap, "先交涉击契丹、后与周军交战的突厥可汗", "与其议兵和婚的武周皇帝", "两方先因契丹接触，后因婚议等争端交兵。", "t205 t206 turks"),
    (jin, sun, "共同起兵并继领部众的妻兄", "先领部众的姻亲", "契丹传记两人的关系与先后。", "khitan annals"),
    (sun, qap, "攻其后方的突厥可汗", "曾在河北领军的契丹首领", "默啜出兵改变孙万荣后方形势。", "t206 khitan turks"),
]
pairs = {(origin, target) for origin, target, *_ in associations}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=evidence(keys),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, keys in associations
)
context = next(row for row in data["reignContexts"] if row["person"] == wu)
context["events"] = unique(context["events"] + list(ids.values()))
context["people"] = unique(context["people"] + [jin, sun, qap])
context["sources"] = unique(context["sources"] + evidence("t205 t206 khitan turks altar"))
profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(row for row in profile["sections"] if row["id"] == "tang-wuzhou")
addition = "营州事变续为河北战事，契丹两位首领先后领众，奚部与突厥也先后介入。战事之后，朝廷遣官安抚受扰州县。698年李显由房州回到神都，数月后才受立为储。北方交涉、地方复业和储位变化可以分别从各自纪年进入。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + evidence("annals t205 t206 khitan turks"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 208
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
