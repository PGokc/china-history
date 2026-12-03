#!/usr/bin/env python3
"""Document relief, taxation and written records in 852–854."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (268, 269)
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
    return key[1:] if key.startswith("@") else "v295_" + key


refs = dict(dha="v293_cave17", pre="v293_chron", laws="v294_ann", wei="v294_cui", liu="v294_liu",
            pei="v294_pei", weiao="v293_wei_ao", zh="v292_hou")
for key, title, url, note in [
    ("ann", "《旧唐书》卷十八下·大中六至八年", "https://zh.wikisource.org/wiki/舊唐書/卷18下#大中六年", "载国舅田租、常平义仓、平赃月估、张戣进书、崔铉和魏謩修史。"),
    ("chron", "《资治通鉴》卷二百四十九·大中六至八年", "https://zh.wikisource.org/wiki/資治通鑑/卷249", "载郑光庄田、河东整顿、僧尼给牒、度支年报、元会及甘露旧案。"),
    ("land", "《敦煌学》第二十六期·东榆算会和众年使算会", "https://nhuwebfile.nhu.edu.tw/UploadedFiles/2023/3/52daa438-9b94-46cf-98e8-2565c70a3bc4.pdf#page=27", "据S.6235录文，见大中六年四月李安定验看生荒，附前缺与地块四至。"),
    ("census", "《敦煌学》第二十六期·敦煌寺窟算会释读", "https://nhuwebfile.nhu.edu.tw/UploadedFiles/2023/3/52daa438-9b94-46cf-98e8-2565c70a3bc4.pdf#page=28", "录寺窟抄帐文书与往年算会；文中藏号依国际敦煌项目目录核正。"),
    ("census_compare", "《敦煌学》·归义军佛教寺院田产研究", "https://nhuwebfile.nhu.edu.tw/UploadedFiles/2023/3/6d96ae63-19e2-429f-a411-e584d6d8114a.pdf#page=25", "录咸通四年寺窟算会文书，据癸酉推回853年，所录馆藏号为S.1947。"),
    ("census_paper", "《政大中文学报》第三十六期·敦煌出家类赞歌", "https://bdcl.nccu.edu.tw/uploads/chapter_file/file/6499cbd836737600804fed51/%E6%95%A6%E7%85%8C_%E5%87%BA%E5%AE%B6_%E9%A1%9E%E8%AE%9A%E6%AD%8C%E6%8A%84%E5%AF%AB%E6%A8%A3%E8%B2%8C%E8%88%87%E6%87%89%E7%94%A8_.pdf#page=6", "据S.1947正反面考察两篇赞歌和寺窟账簿的用纸。"),
    ("census_catalog", "国际敦煌项目藏品目录·Or.8210/S.1947", "https://idp.bl.uk/collection/715A2C1A66F54EA18BF76FBEA45997E9/", "英国图书馆斯坦因敦煌写卷目录，寺窟算会文书在背面。"),
    ("land_back", "《唐史论丛》·归义军初期的户口与田地文书", "https://tslc.cbpt.cnki.net/portal/journal/portal/client/paper/3215c359c938be0403679852ef756c91", "列S.6235背面唐君盈申报户口田地状，系于大中六年。"),
    ("tong", "《新唐书》卷一百四十九·刘潼", "https://zh.wikisource.org/zh-hans/新唐書/卷149#暹孫_潼", "附刘晏传，载刘潼供军、果州奉使和后来出任各镇。"),
    ("ann_new", "《新唐书》卷八·宣宗本纪", "https://zh.wikisource.org/wiki/新唐書/卷008", "记雍王名渼，六月卒；怀、昭、康三王受封列大中八年。"),
    ("bi", "《旧唐书》卷一百七十七·毕諴", "https://zh.wikisource.org/wiki/舊唐書/卷177#畢諴", "载随杜悰入幕、入翰林、镇邠宁、整修降户登记及懿宗朝入相。"),
    ("rang", "《旧唐书》卷一百八十七下·李景让", "https://zh.wikisource.org/wiki/舊唐書/卷187下", "李景让附见李憕传，载科举、吏部任职及奏减郑光卒后的停朝日数。"),
    ("rang_new", "《新唐书》卷一百七十七·李景让", "https://zh.wikisource.org/wiki/新唐書/卷177#李景讓", "载李景让母家事、诸州官历、贡举及任御史大夫时的奏议。"),
    ("huiyao", "《唐会要》四库提要", "https://zh.wikisource.org/wiki/唐會要", "叙苏冕《会要》、崔铉监修《续会要》和宋初王溥编书的关系。"),
    ("poet", "《旧唐书》卷一百九十下·李商隐", "https://zh.wikisource.org/wiki/舊唐書/卷190下#李商隱", "载令狐楚、王茂元、郑亚、柳仲郢几段仕历及文章著录。"),
    ("poet_new", "《新唐书》卷二百零三·李商隐", "https://zh.wikisource.org/wiki/新唐書/卷203#李商隱", "可对校李商隐在令狐楚等幕府与晚年幕职，注意传记评价。"),
    ("poems", "李商隐《夜雨寄北》", "https://zh.wikisource.org/wiki/夜雨寄北", "传世诗文可对读题名、寄远者、巴山与西窗等意象。"),
    ("poem_variants", "《中正汉学研究》·《夜雨寄北》的题名异文", "https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/35_02.pdf#page=15", "颜崑阳讨论姜道生刊本《夜雨寄内》异题及收诗人解释。"),
    ("poet_study", "安徽师范大学中国诗学研究中心·李商隐梓府时期", "https://sx.ahnu.edu.cn/info/1011/2214.htm", "刘跃进介绍刘学锴的编年研究，引用梓府经历起讫与幕府写作的分析。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def sources(keys):
    return [refs[key] for key in keys.split()]


xuan, zheng, wei, wei_ao, cui, pei, lu, bai, ling, ling_f, zhong, gui, hong, liu = (
    "t_xuanzong_late", "t_zheng_xiaoming", "t_weimo_tang", "t_weiao", "t_cuixuan_tang", "t_peixiu_tang",
    "t_lujun_tang", "t_baiminzhong", "t_linghutao_tang", "t_linghuchu", "t_liuzhongying", "t_zhangyichao",
    "t_hongbian_dunhuang", "t_liuzhuan_tang",
)
guang, bi, rang, poet, tong = (
    "t_zhengguang_tang", "t_bixian_tang", "t_lijingrang", "t_lishangyin", "t_liutong_tang",
)
profiles = [
    (guang, "郑光", "孝明郑太后之弟，宣宗舅父", "由金吾将军出领平卢、河中。所得鄠县及云阳庄田曾议免税，魏謩等提出异议，朝廷最后命依例供税。", "ann chron rang zh", "郑光的赐庄、纳税与外戚礼遇"),
    (bi, "毕諴", "曾任翰林学士、邠宁节度使", "郓州须昌人，曾在杜悰幕府供职。宣宗朝由刑部侍郎出镇邠宁，负责在北边处置军务与招抚。", "bi ann chron", "毕諴如何从翰林官走到邠宁边镇"),
    (rang, "李景让", "曾掌贡举、吏部与御史台", "出自太原李氏，历地方军镇与中书、礼部。宣宗朝宣问论恐热、入为吏部尚书，后来又就皇帝舅父的丧礼进谏。", "rang rang_new ann chron", "李景让怎样在宣宗朝处理朝仪与外戚礼"),
    (poet, "李商隐", "晚唐诗人，曾为东川幕府执笔", "字义山。早年得令狐楚赏识，后历县尉、校书与地方幕职。大中年间在梓州柳仲郢幕，留下诗歌及多种表启文字。", "poet poet_new poems poem_variants poet_study", "李商隐如何在梓州幕府写诗和公文"),
    (tong, "刘潼", "京兆少尹，曾奉命到果州招谕", "宣宗朝奉使到果州向聚众者传宣赦意。此后军队继续进讨，招降的承诺未能成为结局。", "chron tong", "刘潼在果州的招谕为何没有终止用兵"),
]
for pid, name, call, summary, keys, title in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=None, dynasty="tang",
        era="晚唐", kind="人物", temple="", reign="", sources=sources(keys))
    if pid not in tables["articles"]:
        put("articles", pid, title=title, dek=summary, sections=[], sources=sources(keys))

grain, estates, books, law, lands, cave, temple, poem, revenue, border, appeals, amnesty = [
    eid("obj_" + key) for key in ("grain", "estates", "books", "law", "lands", "cave", "temple",
                                 "poem", "revenue", "border", "appeals", "amnesty")
]
guides = [
    (grain, "灾年官仓怎样把粮给到贫户", "核看仓粮、核灾户与常平义仓", [xuan, pei, wei], "doc.text", "ann chron", [
        ("先核仓里的斛斗", "大中六年四月敕规定常平、义仓每年检勘斛斗。普通年份的库藏核数是前一步，遇有水、旱实灾才依敕办理支给。文书可以证实核验手续，个别州的实际粮数须从仓册找。"),
        ("录事参军为什么要核户", "诏要求录事参军先核受灾人户多少，再给贫下户，富户不在这项支给之限。州府官员的责任落实到检查户等与灾情，不仅是把米从廪中搬出来。"),
        ("仓粮、漕米与赈济各有去向", "裴休在此年入相，仍有盐铁转运经历。江淮米进渭仓的总量、灾地常平和义仓发放、度支年末的钱项，各是不同账簿的数字。由地方官名和办理文书可以辨明这三层。"),
    ]),
    (estates, "郑光的赐庄为什么仍须纳税", "鄠县、云阳庄与宰相的复奏", [xuan, guang, zheng, wei, wei_ao], "doc.text", "ann chron weiao rang", [
        ("赐田与免役是两件政务", "编年提到宣宗赐舅父郑光鄠县与云阳的庄田，随后有并免税役的敕。旧纪在二月记郑光以赐田请免税，编年把争议写到三月。赐田的财产待遇要同免税命令分别读。"),
        ("魏謩等为什么反对", "本纪说魏謩认为给国舅田地有恩例，另免田租会影响百姓服从统一税法。中书门下奏重申税役画一，宣宗听从，命依人户例供税。赐地仍在，税额应照记户查。"),
        ("再看韦澳查庄吏欠租", "韦澳后来任京兆尹，也有郑光掌庄吏欠官租而被追责的记述。《新唐书》说最后补输得免。请免税役与查欠租各见于不同材料，未能据此确证是同一处地、同一笔欠款。"),
    ]),
    (books, "从《续会要》到《文宗实录》", "分类记制度与按时记一朝政事", [xuan, cui, wei], "doc.text", "ann huiyao wei", [
        ("大中七年上哪一部会要", "大中七年十月，崔铉进《续会要》四十卷。杨绍复、崔瑑、薛逢、郑言等修撰有赏。四库提要把它和苏冕此前按制度分类的《会要》相接。"),
        ("大中八年上哪一部实录", "大中八年三月，魏謩监修《文宗实录》四十卷进呈，参与的史官获赐。会要与实录恰好都记四十卷，编排目的、记述时段与修撰班列不同。"),
        ("今天所见《唐会要》又是谁编的", "传世《唐会要》是一百卷本，由宋初王溥汇编、续入唐末材料。四库提要还指出现存本多传抄讹脱。大中七年卷数可查本纪，今人使用传本仍须留意它的汇编经过。"),
    ]),
    (law, "大中两部《刑法统类》怎样分辨", "刘瑑辑制敕、张戣类律令格式", [xuan, liu, wei], "doc.text", "ann laws liu", [
        ("刘瑑何时上书", "大中五年四月，刑部侍郎刘瑑编历年可行的制敕，分六百四十六门。本纪和本传所列条数另有异文，沿其各自文本可以核读。"),
        ("张戣为何又上一本近名的书", "大中七年五月，左卫率府仓曹张戣取律、令、格、式条件相近者一千二百五十条，分一百二十一门，上《刑法统类》。这是另一位作者和另一组材料，书名虽近，卷内统计须分开。"),
        ("同一件赃案如何估价", "大中六年敕以犯罪处当月上旬市估平赃，目的是给物价确定时间与地点。历史上的一案可同时涉及律文、旧制敕与临时估价，所以不同法书与地方案簿各有用处。"),
    ]),
    (lands, "一纸沙州营田牒里怎样写荒地", "敦煌文书S.6235所存四至与验田", [gui, hong, xuan], "doc.text", "land land_back dha", [
        ("这纸牒保存什么", "文书S.6235存大中六年四月沙州都营田李安定牒，前部残缺。余文列地十五亩，用官道、水泽、石碛等说明边界。传下的是核查文书，可先从它的形制、地名和结尾的职名读起。"),
        ("生荒空闲由谁确认", "李安定牒说亲赴查验，核其是闲荒、当时无主，提交长官决定。一定要土地四至与核验相合，才形成可办理的文书。现存文字停在请求处，领田者能否获地没有在这纸牒里记录。"),
        ("户籍和田地还可以读哪面", "同号背面另有大中六年唐君盈申报户口田地状。田亩核验从官署一侧留下记录，户口田地状则保存申报一侧文字，两者分面、分事项，便于看地方官署怎样统计人口和土地。"),
    ]),
    (cave, "敦煌十六寺三禅窟怎样对账", "由863年文书追读853年的算会", [gui, hong], "doc.text", "census_catalog census_compare census_paper census dha", [
        ("算会汇总哪些账", "咸通四年写本文书写敦煌管内十六寺、三所禅窟，并记此前算会及后期抄录成账。算会是按期汇查账项，和莫高窟影堂的绘塑、榜题属于不同材料。"),
        ("853年怎样推得", "这件文书题年是863年，所追叙的癸酉年为853年。研究者据回溯语句讨论吴僧统时算会，因此两种年月应并列。大中七年的记事以这份后出的账文为依据。"),
        ("纸的正反面各写了什么", "英国图书馆藏本编号为Or.8210/S.1947。研究者指出，正面有晚唐赞歌，背面存算会、花毯锦褥等记录。同一纸张的两面保留了寺院仪式和财物管理两类文字。"),
    ]),
    (temple, "出家与远游各要哪种文书", "祠部给牒、本州公验与繁会县寺院", [xuan, hong, pei], "doc.text", "chron laws dha", [
        ("州县寺额再分细目", "大中五年十月规定已有州府寺宇可完工、远县得一寺、乡村不增设；次年十二月再议灵迹可修及繁会县许置一院。两年诏文前后相接，条件和地点各有说明。"),
        ("补僧缺和发牒分别由谁做", "852年奏准禁止私度。官度僧尼有缺，依议择其人补，再申祠部发牒。资格、名额和凭证各需办理。维持僧籍的目的也可从前朝并省后恢复祠部给牒的记录看出。"),
        ("出本州求师又如何办理", "同诏要求欲远游寻师者先取本州公验。官度的牒是身份文书，出行公验是本州作证的出境手续。敦煌早期算会是寺院自身账务，可以分别查看。"),
    ]),
    (poem, "李商隐的幕府公文与巴山夜雨", "梓府任职、诗题与寄远的两种时空", [poet, zhong, ling, ling_f], "doc.text", "poet poet_new poems poem_variants poet_study", [
        ("梓州为什么成为写作地点", "柳仲郢领东川后，李商隐在其幕府任掌书记，写表启等公务文字。研究把这段梓州经历系在851年深秋至855年冬。同一人可能在幕府办公，也写寄远诗，两个场景可沿诗文对读。"),
        ("从题名先辨收信人", "《夜雨寄北》有别题《夜雨寄内》，诗中只见询问归期的人与将来重聚的想象。收信者有妻子、友人等理解。仅凭诗中四句，不能断定对方姓名或准确写作的月日。"),
        ("先读眼前，再读想象", "前半写眼前巴山秋雨与未定归期，后半写设想重聚时回说今夜。时间从此刻移到未来，又回到眼前雨夜。可读原诗和传记，体察作品怎样把异地与等待写成一篇。"),
    ]),
    (revenue, "度支奏报的钱数怎样读", "九百二十五万余缗与几项分类", [xuan, pei, wei], "doc.text", "chron ann pei", [
        ("奏报起点放在哪里", "大中七年编年收录度支奏，称河湟恢复后每年纳钱九百二十五万余缗。这是奏报以钱计列的数字。以前一年义仓斛斗、裴休漕米对读，必须先辨单位及文书对象。"),
        ("租税、酒与盐各有多少", "编年列租税约五百五十万缗，榷酤八十二万余，盐利二百七十八万余。三项约合九百一十万，和总数存在差额。原文用“内”列项，不能把差额摊进某一已知类别。"),
        ("财计与实际民户分担", "宣宗同时期又讨论国戚庄田、州县赈粮和漕粮到仓。总数可用来比较奏报中的几项来源；单个农户究竟缴多少，仍须看其户籍、田亩、免调凭证和当地旧例。"),
    ]),
    (border, "河东与邠宁如何调整边务", "边将问责、禁侵掠与地方招抚", [xuan, lu, bai, bi, wei], "doc.text", "ann chron bi", [
        ("李业离河东有怎样的前因", "编年称李业任河东节度使时纵侵掠、杀降，魏謩请黜。朝廷命卢钧代之，李业调义成。本纪和编年对卢钧受命月次有异。"),
        ("地方怎么改变做法", "卢钧荐韦宙任副职。编年记韦宙向边人晓谕，又禁本地人越边侵掠。朝廷官员的迁调与地方执行各有主事者。"),
        ("邠宁事也经历过几次任命", "白敏中转西川后，毕諴由翰林、刑部差遣到邠宁，后来报党项来降。大中九年又因边事稍定与边仓趋足，邠宁军还治邠州。每条任命、招抚奏报以及以后的移治要按原史月次辨认。"),
    ]),
    (appeals, "果州招谕为什么没能阻止进兵", "朝廷使者、地方军队和赦意", [xuan, cui, tong], "doc.text", "chron pre", [
        ("为什么先派出刘潼", "编年记崔铉称当地居民迫于饥寒，希望先遣使传谕。朝廷派京兆少尹刘潼赴果州。传文对聚众者有不同称呼，关于原因的判断是奏对一方所言。"),
        ("招谕和进讨各有文书", "刘潼奏请不要立刻出兵。到山中后称奉诏赦罪，编年接记有人投弓请降；但另有地方官军出动，后续仍发生进讨。传文留下不同办理方式没有对接的过程。"),
        ("史书怎样收束这件事", "同年编年又以王贄弘平鸡山收束军事叙述。鸡山、果州与巴南名目分别出现，招谕是一段记载。人员何时返回乡里、具体死伤及安置，现存条目没有完整说明。"),
    ]),
    (amnesty, "甘露旧案在大中朝如何追复", "文宗朝的早先补救与854年复议", [xuan, ling, ling_f, wei_ao], "doc.text", "chron ann pre", [
        ("甘露事变后已有不同处置", "835年甘露之变，王涯、贾餗等宰臣遇害，牵连多家。次年令狐楚请收殓暴骨，又有部分家属获释的诏。家属释放、遗骸收殓与官府后来判定旧案分属事项。"),
        ("854年另降追复命令", "编年十月载宣宗认为其中王涯、贾餗等无罪，诏为伸雪，李训、郑注仍列应负罪者。新命发在事变近二十年后，可从裁断对象区分这次追复和前朝先行处置。"),
        ("官书另记内廷权力争论", "同段编年又叙宣宗与韦澳、令狐绹谈内侍权势。密谈来自编年与列传的转述，追复是史书另载的一项公开命令。两类史料结合可以看出皇帝对旧案及当朝问题有不同处理。"),
    ]),
]
for oid, title, subtitle, people, symbol, keys, sections in guides:
    note = ""
    put("objects", oid, title=title, subtitle=subtitle, people=people, symbol=symbol, image=None,
        dynasties=["tang"], body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note=note, hasReadingSections=True, sources=sources(keys))


def event(key, year, month, category, title, body, impact, keys, roles, *objects):
    identifier = eid(key)
    era = {852: "大中六年", 853: "大中七年", 854: "大中八年"}[year]
    roles = {xuan: "在位时事", **roles}
    put("events", identifier, year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
        category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
        objects=list(objects), sources=sources(keys))
    extend(tables["reignContexts"][xuan], "events", [identifier])

event("qin_tianxiong", 852, "正月", "军事", "薛逵由陇州防御使转领秦州、天雄军",
      "旧纪正月命薛逵为秦州刺史、天雄军使，兼秦、成两州经略。此时距接收秦州已两年多。",
      "849年进驻、850年隶凤翔和852年设置军职可以依次读。秦、成两州经略是这次任命的地域。", "ann pre", {}, border, "v293_obj_passes")
event("chicken_hill", 852, "二月", "军事", "王贄弘在鸡山进讨，编年记告平",
      "《资治通鉴》承接大中五年蓬、果间聚众及出兵记载，二月列王贄弘平鸡山。",
      "同卷另记果州招谕没有拦住后来的官军行动。地方招抚与军事报捷可分别查。", "chron tong", {tong: "另奉使到果州"}, appeals)
event("guozhou_envoy", 852, "春", "社会", "刘潼到果州招谕，编年记有人投弓请降",
      "崔铉认为当地聚众者迫于饥寒，主张遣使。朝廷派京兆少尹刘潼。编年载刘潼传达赦意后有人来降，王贄弘所部随后继续进讨。",
      "使者宣赦与地方军队的命令没有顺利衔接。编年把招谕附在二月军报之后，未另列月日。", "chron tong", {tong: "奉使传谕", cui: "主张先遣使"}, appeals)
event("estate_tax", 852, "二至三月", "经济", "郑光赐田请免税，宣宗改令依例纳税",
      "《旧唐书》二月载魏謩反对给国舅免租，宣宗命依人户例供税。编年三月详记鄠县、云阳赐庄本有免税役安排，宰相奏论后更改。",
      "赐庄与免税各是一次处置。仍可沿郑光与魏謩看官员、外戚和一般民户同受何种制度。", "ann chron", {guang: "所得庄田原拟免租", wei: "以国戚不宜独免进言", zheng: "郑光之姊，宣宗生母"}, estates)
event("fixed_pass", 852, "三月", "军事", "薛逵奏定成关修筑完成",
      "宣宗本纪三月载薛逵上报定成关筑毕。本纪同年又有关秦州、秦成两州的经略任命。",
      "定成关修筑是接地之后的具体营建。此条保留完成奏报，施工细目及关城现代位置还须其他记录。", "ann", {}, border, "v293_obj_passes")
event("granary_relief", 852, "四月", "经济", "常平义仓按年核粮，实有水旱先给贫户",
      "宣宗本纪四月丁酉诏，常平义仓的斛斗年年检勘，实际受水旱之处，令录事参军先核人户，再给贫下户，富户不在给粮范围。",
      "从灾情、人户到仓粮的发放各有一环。此敕留下的是办法，实际受助数不能由这道诏推算。", "ann", {}, grain)
event("shazhou_land", 852, "四月", "经济", "敦煌文书记沙州都营田检验荒地",
      "S.6235大中六年四月李安定牒存十五亩地的四至，以官道、水泽等为地界。牒上写勘验空闲无主，请上官处理。",
      "同号另有户口田地状。实地核查、文书上呈和最终授地各是一个环节，现存正面没有最后批复。", "land land_back dha", {gui: "当时任沙州归义军节度使"}, lands)
event("pei_enters", 852, "四至八月", "政治", "裴休领盐铁转运后入相",
      "宣宗本纪四月记以礼部尚书、盐铁转运使裴休同平章事，编年八月记入相，裴休本传亦系八月。",
      "入相发生在漕法调整背景中。月次留异文，原盐铁使职与相位可以相接查读。", "ann chron pei", {pei: "由盐铁转运加平章事"}, grain, "v294_obj_boats")
event("bai_west", 852, "四月", "政治", "白敏中由邠宁改领西川",
      "编年记原邠宁节度使白敏中四月改授西川。此前他还曾主持党项行营与两路供军。",
      "中枢差遣、邠宁留任、西川任命有先后。邠宁发生新一轮边情后，六月另命毕諴领邠宁。", "chron pre", {bai: "由邠宁转任西川", bi: "六月继领邠宁"}, border)
event("hengzhou_report", 852, "四月", "社会", "湖南奏报衡州聚众事已平",
      "编年在四月记湖南团练副使冯少端讨衡州邓裴告平，旧纪上一年末曾写湖南大饥。",
      "先后记录不能直接证明两事的因果。官书对受灾、聚众及地方安顿各有不同叙述，现存细目有限。", "chron ann", {}, grain, appeals)
event("military_training", 852, "五月", "军事", "军府设教练使，按时向兵部报告",
      "宣宗本纪五月敕军府从熟悉兵法、弓马者中选教练使，应教习之时办理，届时上报兵部。",
      "现存材料能查官府规定专任和申报，训练的实况不可从诏文一概推定。", "ann", {}, border)
event("court_case_form", 852, "五月", "政治", "刑案牵连一定品秩朝官，御史台须先奏",
      "御史台奏，涉及尚书省四品以上、诸司三品以上朝官的刑案须先奏；要取有关官员陈状，也要申中书裁定。",
      "品秩决定是否多一层奏请，取状、法司推按和最终判决各有程序。", "ann", {wei: "曾历御史、户部等中枢职"}, law, "v294_obj_petitions")
event("bi_binning", 852, "六月", "军事", "毕諴先迁刑部侍郎，继出镇邠宁",
      "编年记宣宗向翰林学士毕諴问边事，先授刑部侍郎，次日除邠宁节度使。毕諴此前曾在杜悰幕中从事。",
      "翰林近职、法司官名和边镇任命分为三个层次。就任后还有招抚之奏。", "chron bi", {bi: "由禁署受命出镇", bai: "此前任邠宁节度"}, border)
event("yong_wang", 852, "六月", "社会", "雍王去世，追谥靖怀太子",
      "《资治通鉴》六月记雍王去世并追谥靖怀。《新唐书》本纪于初封与去世处均作渼。",
      "追谥太子是本人死后所得名位。此条记录与当时宣宗在世皇子的储位议论需分别看。", "chron ann_new", {}, amnesty)
event("li_replacement", 852, "闰月至七月", "军事", "卢钧代李业镇河东，魏謩奏论前任",
      "编年说李业纵当地人侵边、妄杀降者，魏謩请贬。朝廷令卢钧代任，李业改义成。旧纪把卢钧出守列七月。",
      "魏謩建言、前任改调、地方新政各有记录。编年将任命列在闰月，本纪列在七月，保留异记。", "ann chron wei", {lu: "接河东节度", wei: "请黜李业"}, border)
event("wei_zhou_frontier", 852, "秋", "社会", "河东以韦宙为副职，约束本地人侵掠",
      "编年载卢钧荐韦宙为副使，韦宙到边地召首领晓谕，并申禁本地百姓过境掠取。",
      "官书记的是接任后地方处置的一段。对外晓谕和对辖内约束同时出现。", "chron", {lu: "荐韦宙为副"}, border)
event("li_jue_death", 852, "七月", "政治", "前淮南节度使李珏去世，赠司空",
      "宣宗本纪记大中六年七月李珏去世。会昌时他曾遭贬，宣宗初五相迁北，此时旧纪称前淮南节度使。",
      "身后赠司空不可倒推为生前所任职位。相关事可自会昌谪迁、放还和最后任官依次阅读。", "ann pre", {"t_lijue_tang": "身后获赠司空"}, amnesty)
event("market_value", 852, "七月", "经济", "平赃以所犯地当月上旬时估核价",
      "敕令由经手者按犯赃地点当月上旬的物价估贓。与先前律有上旬估一层相接，明定取犯处及月内时价。",
      "地点、时间和适用的办案手续一并列出。这关系按价值断罪，不能用其他地区的钱帛比价直接代替。", "ann laws", {liu: "曾辑敕条为法书"}, law)
event("historian_service", 852, "九月", "政治", "敕起居郎转官例以二十个月作限",
      "《旧唐书》大中六年九月敕起居郎转官，以二十个月为时限。",
      "月限是选任规则，可以同宫中近职迁转及起居注、实录工作一并看。", "ann wei", {wei: "更早在文宗朝兼过起居注"}, books)
event("bi_reports", 852, "十月", "军事", "毕諴奏邠宁招谕党项来降",
      "《资治通鉴》大中六年十月记邠宁节度使毕諴奏招谕有成。本传还有任内营田、筹措军谷之叙。",
      "来降见于毕諴奏报，以后移军回邠州还要看大中九年另一道敕令。", "chron bi", {bi: "从邠宁上奏招抚"}, border)
event("clergy_documents", 852, "十二月", "文化", "再议寺额，官度僧尼仍由祠部给牒",
      "中书门下请依旧敕许置寺，灵迹可修，繁会县许一院，禁私度。官度有缺经选补，申祠部给牒；远游寻师须本州公验。",
      "851年秋议乡村佛舍后，次年再细分补僧名额、修造与出行条件。", "chron laws", {pei: "时为同平章事"}, temple, "v294_obj_temple")
event("suburban_rite", 853, "正月", "文化", "宣宗祀圆丘，礼毕赦天下",
      "编年记大中七年正月戊申郊祀圆丘并赦。圆丘属祭天处，赦令另涉及国内各地如何执行。",
      "次年正月遇日食罢元会，朝会和郊祀并非同一仪礼。", "chron", {}, amnesty)
event("zheng_lang", 853, "四月", "政治", "御史大夫郑朗进中书侍郎、同平章事",
      "本纪四月载郑朗由御史大夫拜相。御史台官和中书侍郎的职掌有别。",
      "就在这一阶段，朝廷又命法司用常行杖，并有续会要进呈。人事、刑政、修史各可沿本文著录看。", "ann chron", {}, books, law)
event("measured_punishments", 853, "四月", "社会", "编年记常行杖折法杖、笞的规定",
      "编年四月载宣宗向法司下敕，规定执行时不同杖、笞以一定数相折，以便经办人有准。",
      "本条规范历史执行口径。具体案件仍要依同年律令、估价及申案流程分别核实。", "chron laws", {}, law)
event("zhang_kui_book", 853, "五月", "文化", "张戣上《刑法统类》，编一百二十一门",
      "旧纪五月载左卫率府仓曹张戣取律令格式中条件相类者一千二百五十条，编成一百二十一门。",
      "刘瑑在851年编历年制敕，法书名称相近。张戣的门数、条数、取材与进呈时间可分开核实。", "ann liu laws", {liu: "两年前有另一编制敕的法书"}, law)
event("huiyao_presented", 853, "十月", "文化", "崔铉进《续会要》四十卷",
      "旧纪载崔铉进《续会要》，杨绍复、崔瑑、薛逢与郑言等修撰官各有赐。它接续苏冕所类制度。",
      "来年上《文宗实录》也有四十卷，修撰者和体例另有记载。宋初王溥后来续采编成今所见《唐会要》。", "ann huiyao", {cui: "监修并进书"}, books)
event("assembly_debate", 853, "十二月", "政治", "赵璘请罢来年元会，宣宗提治安与少雪",
      "左补阙赵璘请停来年正旦元会，宰相重其为大礼。宣宗以华州所报下邽劫事及关中少雪问复。",
      "此为年末朝廷议论。编年次年元日又将罢元会与日食并载。", "chron", {}, amnesty)
event("budget_report", 853, "年末", "经济", "度支奏岁纳钱九百二十五万余缗",
      "编年年末记度支奏，自河湟平后岁纳钱九百二十五万余缗，分列租税约五百五十万、榷酤八十二万余、盐利二百七十八万余。",
      "三项与总数并不完全相合。它是传世奏报所列的钱项，不能当作含实物军粮的完整总账。", "chron pei", {pei: "任宰相，先前掌转运"}, revenue, grain)
event("monastery_census", 853, "", "社会", "敦煌后出抄帐文书追述癸酉年寺窟算会",
      "咸通四年题记的寺窟成帐文书追叙往次算会。研究据癸酉年推及853年，文书又列一十六寺与三所禅窟。",
      "852年沙州营田牒是同时所写，853年寺窟算会据863年文书追溯。两者证据日期不同。", "census_catalog census_compare census_paper census dha", {hong: "账文追记吴僧统任内", gui: "当时为归义军节度使"}, cave, lands)
event("eclipse", 854, "正月1日", "文化", "元日见日食，朝廷罢元会",
      "编年大中八年正月丙戌朔载日食，罢元会。旧纪同月另记陕州黄河清。岁时朝廷纪事可有不同取舍。",
      "前一年十二月已议办不办元会，元日天象、停止朝会和早先谏议各有文本。", "chron ann", {}, amnesty)
event("kin_pardon", 854, "正月", "政治", "朝廷诏不再追究宪宗旧事中疏远族属",
      "编年称新帝曾追问宪宗身后旧案，现令其余疏远的族从一切不问。",
      "诏书可确认停止部分追究；它也保留当时的归责说法，不能据此还原宪宗去世的全部实情。", "chron", {}, amnesty)
event("advisers", 854, "二月", "政治", "朝廷议拾遗补阙的缺员与职责",
      "编年记中书门下请补谏官缺员，宣宗举张道符、牛丛、赵璘，强调任者应当尽言。",
      "这是名额与任职效果的讨论。编年在同处又叙牛丛的章服，属于另一个时间未定的任官故事。", "chron", {}, books)
event("returned_rhinoceros", 854, "二月", "社会", "朝廷诏还南方来进的犀牛",
      "旧纪二月记南方进犀牛，宣宗命送还。此条没有详细记具体使团名称和遣还路线。",
      "贡物到朝后仍可能退还；相关礼节可与宗族、僧寺和其他外来来使的记载分别看。", "ann", {}, amnesty)
event("dry_review", 854, "三月", "社会", "春旱时遣使疏审系囚",
      "旧纪大中八年三月记因旱敕使疏决系囚。此前大中元年也曾因旱复理京城狱囚，并讨论宽宥范围。",
      "疏决有检查狱案和按案处理的意思，诏文没有给本年释囚总数。", "ann laws", {}, "v292_obj_relief", law)
event("wenzong_records", 854, "三月", "文化", "魏謩等进《文宗实录》四十卷",
      "魏謩监修国史，大中八年三月进《文宗实录》。本纪列卢耽、蒋偕、王渢等获银器锦彩，本传另列若干修史官，写法有异。",
      "史馆修一朝实录和前一年崔铉进《续会要》分别成书。魏謩此前在文宗朝任起居官，旧时职掌另有记载。", "ann wei huiyao", {wei: "监修并进实录", cui: "此前主持《续会要》"}, books)
event("rang_personnel", 854, "三月", "政治", "李景让自山南东道回朝任吏部尚书",
      "旧纪三月载李景让此前任襄州刺史、山南东道节度使，现入为吏部尚书。传又载他此前掌贡举的经历。",
      "方镇任职和吏部选任有不同职责，后来李景让任御史大夫时又留下就外戚礼遇的奏议。", "ann rang rang_new", {rang: "由襄州入掌吏部"}, books, estates)
event("weiao_capital", 854, "五月", "政治", "韦澳由翰林学士改京兆尹",
      "《旧唐书》五月记中书舍人、翰林学士韦澳入掌京兆。其传还载为田租查问郑光庄吏。",
      "《资治通鉴》又在856年记韦澳以另一官衔出任京兆尹，并叙郑光庄吏欠租。宜保留两处任命记载，欠租案不能移到854年。", "ann weiao chron", {wei_ao: "由翰林治京兆", guang: "其庄吏欠租见韦澳传"}, estates)
event("wei_finance", 854, "七月", "经济", "魏謩以门下侍郎、同平章事兼户部尚书",
      "本纪七月载魏謩兼户部尚书。他前已在宣宗初判户部，也曾兼御史台相关职务。",
      "户部兼衔、此前提出国戚按例输税和监修国史是不同事项。任官条说明当时负责的范围。", "ann wei", {wei: "兼户部尚书"}, revenue, estates)
event("xia_new", 854, "八月", "军事", "郑助任夏绥银宥节度，兼管营田安抚",
      "旧纪八月载司农卿郑助改夏州刺史、夏绥银宥节度等使，同时领营田与安抚。",
      "这一任命说明同一方镇兼防务、营田、接洽边部。其与850—852年的旧差遣分见不同纪年。", "ann", {}, border)
event("post_station", 854, "九月", "社会", "高少逸报硤石驿官受责，敕使归来被问",
      "编年称敕使过硤石，因不满驿食责打驿吏，高少逸将饼封进，宣宗事后问责使者。",
      "史官用个案显示驿站接待、趁程供食和过往使者的权限。故事未留可逐环核对的驿簿。", "chron", {}, appeals)
event("imperial_sons_variants", 854, "九月", "社会", "编年记三位皇子受封怀、昭、康王",
      "《资治通鉴》在大中八年九月载李洽、李汭、李汶受封；《旧唐书》大中五年正月已经列同一批封命。",
      "同一组封名在官书中相隔数年，应保留异记，不能据月分推演皇子其时所有行迹。", "ann chron", {}, amnesty)
event("old_case_restoration", 854, "十月", "政治", "宣宗追复甘露事变中王涯、贾餗等人",
      "编年记宣宗议甘露事变李训、郑注当死，王涯、贾餗等无罪，下诏伸雪。",
      "854年诏处理的是835年的旧案。早先文宗时收殓遗骸、放还部分家族和这次裁断分属阶段。", "chron pre", {ling_f: "早年曾就收殓遗骸进言"}, amnesty)
event("cabinet_inner", 854, "冬", "政治", "宣宗向韦澳、令狐绹问内侍职权",
      "编年把两次问话写在秋冬事后，另有韦澳本传提到面问敕使及内廷。叙述含密谈与史官判断，具体发生月日不明。",
      "内廷关系的记述可同起居、法司先奏和甘露旧案复议分读。", "chron weiao", {wei_ao: "传称受召论内侍", ling: "编年载曾密议"}, amnesty)
event("zizhou_writing", 854, "前后", "文化", "东川梓州见李商隐幕府写作",
      "依李商隐编年研究，大中五年深秋至九年冬，他长时间佐柳仲郢幕。本纪和两唐书本传有关柳氏、李氏任职可互核。",
      "掌书记写表启等官文，诗作又可写往来、羁旅。以854年前后表示正在幕职，不能推定《夜雨寄北》必作本年。", "poet poet_new poet_study poems", {poet: "在东川任幕职", zhong: "为东川节度使时辟李商隐"}, poem)

chapters = {
    guang: [
        ("郑氏姐弟如何进入宣宗朝的记载", "郑光是孝明郑太后之弟。宣宗即位后尊生母为太后，亲属郑光在本纪已有官爵和赴镇的记载。理解这层亲属关系，才知道大中六年奏对为何特别讲到国舅的田租。文献关于太后早年的记载稀少，凭已知的姐弟关系已可说明本案。", "zh ann chron", "estate_tax", [xuan, zheng]),
        ("从金吾出任地方节度", "大中初，郑光由金吾将军出领平卢，另有任河中节度使的记录。京城武卫与地方节度是不同官职，平卢和河中也各有辖境。奏议中称国舅指其亲属身份；任官须再查各镇任命，不能由亲缘推知他实际管过哪些地方。", "zh chron ann", "estate_tax", [xuan, zheng]),
        ("鄠县与云阳的两处庄田", "《资治通鉴》大中六年三月列出鄠县、云阳两庄，写到赐庄后并免税役。宣宗本纪二月则把重心放在郑光请免田租。两处记载可以确定议题是庄田的税役待遇，较难仅凭一行诏文判断每一处庄田面积、收益与年年实缴数。", "ann chron", "estate_tax", [xuan, wei]),
        ("魏謩的反对改变了哪一项", "魏謩等指出，以外戚身份赐田已有优礼，再开免税成例容易影响同一税法的执行。皇帝听从，命依人户例供税。末次命令调整的是课税待遇，史料没有说收回两庄。赐田、免税敕和后来依例供税有各自的施行对象。", "ann chron", "estate_tax wei_finance", [xuan, wei]),
        ("韦澳主持的是另一件租案", "韦澳由翰林学士入任京兆尹。韦澳传还载郑光庄吏欠租，韦澳追究，补输后获免。有关赐田的奏对和京兆查欠租各有文本，无法仅用田主同名确认它们是同一笔田赋。记录分别呈现改定税例和州府追办欠租。", "ann weiao", "weiao_capital estate_tax", [xuan, wei_ao]),
        ("去世后停朝几天仍要议礼", "郑光卒，朝廷拟停朝三日。李景让援例，指出太后之母去世曾停朝二日，宣宗听从减为二日。两事都是循礼讨论亲疏与恩例，所议一个是土地税役，一个是朝会礼节。李景让当时任御史大夫，和大中八年任吏部尚书分属不同阶段。", "rang rang_new chron", "rang_personnel estate_tax", [xuan, rang]),
    ],
    bi: [
        ("在杜悰幕府办过哪些事", "毕諴字存之，郓州须昌人，年少家贫。先中进士，又经书判拔萃，杜悰辟为许昌从事。后来他曾随杜悰处理度支和扬州幕府事务，继入御史台。进士是入仕的一条途径，幕府荐任和中央差遣又各有程序。", "bi", "bi_binning", [xuan, "t_ducong_tang"]),
        ("由磁州回到中书和翰林", "《旧唐书》传说会昌中李德裕令毕諴出任磁州刺史。宣宗时他累迁户部、驾部、仓部等，入翰林，又任中书舍人。文书经验是史传所列的实际履历，下一次任命为何选他，还要看宣宗向他询问边事的具体情节。", "bi chron", "bi_binning", [xuan, "t_lideyu"]),
        ("先改刑部官名，再派邠宁", "白敏中由邠宁调西川后，朝廷另择邠宁主帅。按照《资治通鉴》大中六年六月所列的次序，宣宗与毕諴论边事，先授刑部侍郎，次日除邠宁节度使。列传把出镇笼统放在大中晚期，月日据编年保留。", "bi chron", "bai_west bi_binning", [xuan, bai]),
        ("十月报告招抚，列传还记营田", "编年记当年十月毕諴奏党项有来降者。本传把招谕、降人登记及军中储粮一并写入任内治绩，记有所得谷物数。数字属于传世政绩叙述，不能由此反推邠宁每户的产量，也不能当作该道多年一致的财赋数字。本传还称毕諴亲自接见来者，令他们回去转告同部人群。", "bi chron", "bi_binning bi_reports", [xuan, bai]),
        ("边镇交接之后怎样看承诺", "大中五年招抚敕已涉及闲田、税役和被侵扰时向何处申诉。次年毕諴出镇，又留有十月来降奏报。敕命规定能做什么，主帅奏报说发生了什么，地方案牍才可能说明各户怎样办理。三类材料问的是不同问题。", "bi chron pre", "@v294_border_land bi_reports", [xuan, bai]),
        ("后来为什么又出现在宰相表", "本传记毕諴后来任昭义、河东等镇，懿宗朝入相，继出镇河中。邠宁任命时他已在文书近职，后来的军镇履历与宰相职位依时相接。阅读边镇议论时，仍要以当年官衔为准，不能把晚年相位移到宣宗朝。", "bi chron", "bi_binning bi_reports", [xuan, "t_yizong"]),
    ],
    rang: [
        ("李憕后人及母家教养", "两唐书把李景让写在李憕后人的传记中。早年父亲去世，母亲郑氏抚养数子，史传保存她督教子弟的故事。此处的郑氏是李景让之母，与宣宗生母孝明郑太后分别见于不同传记，勿因姓氏或同处一朝而混在一起。", "rang rang_new zh", "rang_personnel", [xuan, zheng]),
        ("从贡举到地方任职", "李景让进士出身，历地方官，后在朝廷任中书舍人、礼部侍郎等。列传记录他掌贡举并取士，举李蔚、杨知退等为例。进士及第是他本人的早年经历；礼部知贡举则是后来选拔考生的职掌，二者可以依官历先后读。", "rang rang_new", "rang_personnel", [xuan, pei]),
        ("曾奉命宣问论恐热", "大中年间，论恐热来朝，编年记朝廷命李景让往宣问；来朝所请与朝廷实际允给另有上下文。一位朝官奉使问话，留下接待与奉诏的记录。由此可见中央任职和具体差遣可以并行，史传有时只详载其中一项。", "chron pre rang_new", "@v294_khan_request rang_personnel", [xuan, gui]),
        ("从襄州回京入掌吏部", "大中八年三月，旧纪写从襄州刺史、山南东道节度使入为吏部尚书。此前李景让已有地方与贡举履历。吏部选任和礼部贡举各有分工，节度使所管又以地方军政为主，官名称谓可帮助辨清他兼任、调任发生在哪一步。", "ann rang rang_new", "rang_personnel", [xuan, wei]),
        ("为郑光丧礼援引什么先例", "大中后期郑光去世，李景让以御史大夫身份对拟停朝三日提出异议，引用太后母亲去世曾停朝二日的先例。传中记宣宗采纳。停朝说明朝廷给予的礼遇，礼遇天数在这次奏议中仍按亲缘与先例逐一斟酌。", "rang rang_new", "rang_personnel estate_tax", [xuan, guang]),
        ("同一郑家可见三道程序", "郑光赐庄税役见魏謩等奏，庄吏欠租见京兆尹韦澳处置，郑光身后停朝日数又由御史大夫李景让谏议。把三个案件并排读，可以分辨宰相和皇帝如何议制、地方官怎样依法催纳、礼仪异议怎样递到御前。", "ann chron rang weiao", "estate_tax weiao_capital rang_personnel", [guang, wei_ao]),
    ],
    poet: [
        ("令狐楚如何教他写表章", "李商隐字义山。早年令狐楚爱其文，任之幕府，教以章奏写法。表章需要适合受文者、礼仪和官场场合，诗文别集之外这些公文也是他实际工作的记录。令狐楚之子令狐绹与诗人后来另有往来，不能把父子的经历合在一起。", "poet poet_new", "zizhou_writing @v294_ling_chancellor", [ling_f, ling]),
        ("及第以后进入王茂元幕", "李商隐开成二年中进士，后来曾在王茂元幕中并与王氏结婚。两唐书叙述此事时夹有当时人对其交游的褒贬。及第、婚姻与入幕均有传记依据；史家转述的门户评价仍须作为一种记载理解。作品与仕历可以另从编年核对。", "poet poet_new poet_study", "zizhou_writing", [ling_f, ling]),
        ("从县尉、校书到桂管幕", "传记有弘农尉、秘省校书及与郑亚去桂管的经历。朝廷命官、州县任职和受地方长官延聘各有不同。大中初他在南方随郑亚，后来去东川柳仲郢幕，行程横跨数地。某些诗题标明地域，其写作年与作诗动机仍需从文本求证。", "poet poet_new poet_study", "zizhou_writing", [ling, zhong]),
        ("梓州掌书记日常写什么", "柳仲郢镇东川，延李商隐掌书记。职掌常与表章、奏记等幕府文字有关。编年研究将其梓府阶段大致系于851年深秋到855年冬。他的诗歌也保存羁旅和交游，但这一段任官时间的起讫只能作为阅读诗歌的背景。", "poet poet_new poet_study", "zizhou_writing", [xuan, zhong]),
        ("《夜雨寄北》为何留下两种题名", "明代姜道生刊本题作《夜雨寄内》，多种传本则题作《夜雨寄北》。诗中写巴山夜雨，再设想回去同剪西窗烛，把眼前所见和未来回忆连在一起。是否寄妻、写在梓州何处及写作年份存在不同解释。题名的异文和幕府任职史能够帮助理解，仍不足以裁定诗的收件人。", "poems poem_variants poet_study", "zizhou_writing", [zhong, ling]),
        ("回读晚唐小传和诗文", "两唐书以官历、幕府师友和传世文集组织小传，传下相当多的诗，也有用骈文写的实务文章。读诗可先区分诗题、意象和可独立核对的人事。读一篇表启也可先问为谁写、写在何处，再回到同一阶段的驿路和州府记载。", "poet poet_new poems poem_variants poet_study", "zizhou_writing post_station", [zhong, ling_f]),
    ],
    tong: [
        ("刘暹孙辈怎样入仕", "刘潼字子固，《新唐书》将他附于刘晏传，记他是刘晏兄刘暹的孙辈。他中进士，杜悰判度支时荐任巡官，后来迁祠部郎中。同族刘晏早一代掌转运，刘潼也做过供军差事，两人的任命和所属朝代阶段各可查考。", "tong", "guozhou_envoy", [xuan, "t_liuyan"]),
        ("河湟供军为何另设案", "传记叙大中初西边军食不足，任刘潼为供军使；河湟有州关接收、调兵屯守，他又判度支河湟供军案。供给依赖调发与沿途转送，两职均与军需有关。另有薛逵领秦州、白敏中掌两路供军等记录，各有时间与职责范围。", "tong pre chron", "qin_tianxiong @v294_bai_goes", [xuan, bai]),
        ("果州为什么由京兆少尹去", "刘潼曾历京兆少尹。大中六年编年在蓬、果间事件后追叙，崔铉认为聚众者迫于饥寒，主张派使晓谕。朝廷遣刘潼前往传达赦意，此次是临时奉使，京兆官职并不因此成为统辖果州的长期任命。", "tong chron", "guozhou_envoy chicken_hill", [xuan, cui]),
        ("在果州承诺随后遇到什么事", "《新唐书》刘潼传记当地人约降时，山南节度使封敖已遣兵进讨，刘潼罢归。《资治通鉴》在同一故事中写到将领王贄弘，两书详略不同。至少可以确定招抚与进兵两条命令先后交错。使者无法以宣谕直接指挥另一道兵马。", "tong chron", "guozhou_envoy chicken_hill", [xuan, cui]),
        ("由谏官任到地方军镇", "刘潼后来多次谈边地事务，被升为右谏议大夫，出任朔方、灵武节度使。传中又有贬郑州刺史、改湖南观察使、还朝任左散骑常侍。列传的连叙跨越多年，果州奉命时仍称京兆少尹，后来的官职要随其历次任命判断。", "tong chron", "guozhou_envoy advisers", [xuan, bi]),
        ("后来在西川看见旧地的新问题", "刘潼以后历昭义、河东、再移西川。刘潼传以处理南诏方面事务叙其任内政绩，可与较早白敏中从邠宁移西川的记录分读。同一军镇在不同时代面对的人事与任务会变动，朝廷编年所见的派任只是其中一环。", "tong chron", "bai_west guozhou_envoy", [xuan, bai]),
    ],
    wei: [
        ("从记一日政事到修一朝实录", "魏謩曾在文宗朝任起居官。宣宗大中八年，他监修的《文宗实录》四十卷进呈，本纪列部分修史者受赐，传记的列名与官衔还可对读。任起居官记录当下，后来监修实录整理一朝政事，两段经历相接，中间又历税政和相位。", "ann wei huiyao", "wenzong_records estate_tax", [xuan, cui]),
    ],
    pei: [
        ("漕米到仓以后怎样读赈济诏", "裴休入相当年、次年可见三类记录。先是转运漕米和船户成本，再是四月命人验常平义仓与受灾户，另有度支上年纳钱项。官仓发粮的资格须看地方实灾及贫富户等，不能从江淮运到京畿的粮数直接推出。", "ann chron pei", "pei_enters granary_relief budget_report", [xuan, wei]),
    ],
    gui: [
        ("在沙州见军州以外的账册", "归义军早期留下营田牒、户口田地状与寺窟账。852年的李安定牒具体写十五亩荒地四至和现场核验。863年寺窟抄帐还回溯853年算会。朝廷本纪记录受命授官，这些地方文书则显示归义军辖境内有人在核田和记账。", "land land_back census_catalog census_compare", "shazhou_land monastery_census", [xuan, hong]),
    ],
    hong: [
        ("账上为什么还可看到吴僧统", "算会底账记有吴僧统任内的核查。现存账文题年为咸通四年，所叙癸酉年由研究者推为大中七年。可与洞窟的画像、榜题合看其在敦煌佛教组织中的位置，各材料所能证实的日期依各自题记与录文确定。", "census_catalog census_compare census_paper dha", "monastery_census clergy_documents", [gui, xuan]),
    ],
}
for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v295_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index, (title, body, keys, events, people) in enumerate(sections, 1):
        article["sections"].append(dict(id=f"{prefix}{index}", title=title, text=body, kind="史实与解读",
                                        people=people, events=[eid(key) for key in events.split()], sources=sources(keys)))
    extend(article, "sources", sources(" ".join(section[2] for section in sections)))
    extend(tables["people"][pid], "sources", article["sources"])

relations = [
    (xuan, guang, "国舅，鄠县与云阳赐庄依例纳税", "因赐庄田租听取宰相意见的外甥", "赐田与请免税役在本纪、编年分别著录。", "ann chron"),
    (xuan, bi, "从翰林出任邠宁节度的边臣", "问边事后授邠宁节度的皇帝", "先迁刑部侍郎，次日出镇。", "chron bi"),
    (xuan, rang, "掌过吏部并曾援丧礼先例的臣僚", "听李景让论停朝日数的皇帝", "大中八年自襄州召为吏部尚书。", "ann rang"),
    (xuan, poet, "在东川幕府任职的诗人", "诗人在柳仲郢幕中时在位的皇帝", "其梓州经历依诗人编年与两唐书列传互参。", "poet poet_new poet_study"),
    (xuan, tong, "奉使向果州聚众者传谕的京兆少尹", "因崔铉进言遣刘潼往果州的皇帝", "宣谕记载与官军进讨在同卷前后互见。", "chron tong"),
    (zheng, guang, "孝明郑太后之弟，宣宗生舅", "郑光之姊、宣宗生母", "编年称郑光为宣宗舅氏。", "ann chron zh"),
    (guang, wei_ao, "查问郑光庄吏欠田租的京兆尹", "其庄吏曾被查欠租的国舅", "任京兆与追欠案的时间不能强行并为同日。", "ann weiao"),
    (guang, rang, "援朝仪成例议其身后停朝的御史大夫", "去世后停朝日数曾受李景让奏议的国舅", "本传记停朝日数由三日改作二日。", "rang rang_new"),
    (zhong, poet, "负责幕府表启的掌书记", "延其掌书记的东川节度使", "梓州任职历时数年，详见李商隐编年。", "poet poet_new poet_study"),
    (ling_f, poet, "早年入幕、随之习表章的门生", "赏识并教授章奏的幕主", "两唐书文艺传均叙李商隐受知于令狐楚。", "poet poet_new"),
    (ling, poet, "曾受父亲令狐楚延入幕府的诗人", "早年经其父令狐楚授以表章的同辈", "后来往来的记载含列传评价，须同实际职履对读。", "poet poet_new"),
]
period = "大中六至八年及相关仕历"
pairs = {(a, b) for a, b, *_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or (row["from"], row["to"]) not in pairs]
for a, b, role, inverse, note, keys in relations:
    data["associations"].append({"from": a, "to": b, "role": role, "inverse": inverse, "period": period,
                                 "note": note, "sources": sources(keys)})

ctx = tables["reignContexts"][xuan]
extend(ctx, "people", [row[0] for row in profiles])
extend(ctx, "sources", sources("ann chron census_catalog land poet_study"))
for event_id, objects, keys in [
    ("v91t_dazhong_finance", [revenue, estates, grain], "ann chron"),
    ("v91t_dazhong_recovery", [temple, law, books], "ann chron huiyao"),
    ("v43t_hehuang", [lands, cave], "land census_catalog census_compare"),
    ("v293_guiyi", [lands, cave], "land census_catalog"),
    ("v294_legal_book_induction", [law], "ann laws"),
    ("v294_pei_transit", [revenue, grain], "ann chron"),
    ("v294_temple_final", [temple], "chron"),
]:
    extend(tables["events"][event_id], "objects", objects)
    extend(tables["events"][event_id], "sources", sources(keys))

data["version"] = 269
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
