#!/usr/bin/env python3
"""Detail Xiantong 5–7 and connect dynasty chapters with primary evidence."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (272, 273)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "people", "events", "objects", "articles", "reignContexts")
}


def put(table, identifier, **fields):
    if identifier not in tables[table]:
        field = "person" if table == "articles" else "id"
        row = {field: identifier}
        tables[table][identifier] = row
        data[table].append(row)
    row = tables[table][identifier]
    row.update(fields)
    return row


def extend(row, field, values):
    row[field] = list(dict.fromkeys(row.get(field, []) + list(values)))


def key(name):
    return name[1:] if name.startswith("@") else "v299_" + name


def keys(names):
    return [key(name) for name in names.split()]


references = [
    ("chron", "《资治通鉴》卷二百五十·咸通五至七年", "https://zh.wikisource.org/wiki/資治通鑑/卷250", "按年追查邕州防务、海门奏报、安南设军、河朔接任与河西消息。"),
    ("old", "《旧唐书》卷十九上·咸通五至七年", "https://zh.wikisource.org/wiki/舊唐書/卷19上#咸通五年", "载五月优恤诏、咸通六年秋收复安南之说，以及郑氏之丧和寿安公主上表。"),
    ("compare", "《资治通鉴》卷二百五十·胡注与考异", "https://ctext.org/wiki.pl?chapter=608797&if=en&remap=gb", "相关注文比较实录、旧纪、高骈传和编年对海门进兵及安南易手的差异。"),
    ("layer", "升龙河内遗产保护中心·前升龙文化层", "https://hoangthanhthanglong.vn/tang-van-hoa-thoi-tien-thang-long/", "记录黄耀街18号大罗时期建筑基址、木柱、排水沟、灰砖井及砖瓦。"),
    ("walls", "升龙河内遗产保护中心·前升龙城垒", "https://hoangthanhthanglong.vn/nguoc-dong-lich-su-ha-noi-thoi-ky-tien-thang-long-ky-2-he-thong-thanh-luy/", "展示大罗时期建筑陶，并说明不同城墙路线与相对位置来自文献和历史地理推考。"),
    ("unesco", "联合国教科文组织·河内升龙皇城中心区", "https://whc.unesco.org/en/list/1328/", "区分早期城址、黄耀街考古叠层与11世纪越南李朝的皇城建设。"),
    ("yang", "《新唐书》卷一百八十四·杨收", "https://zh.wikisource.org/zh-hans/新唐書/卷184#杨收", "记杜悰幕府、财计差遣、江西募兵与泛舟馈粮，也记录杨收出镇。"),
    ("zheng", "《新唐书》卷七十七·宪宗孝明郑皇后", "https://zh.wikisource.org/zh-hans/新唐書/卷077#宪宗孝明郑皇后", "载早年不同说法、两次受尊、身后谥册与景陵旁园。"),
    ("chengde", "《新唐书》卷二百一十一·成德列传", "https://zh.wikisource.org/zh-hans/新唐書/卷211", "记王元逵尚寿安公主、王绍鼎与王绍懿先后掌军及王景崇接任。"),
    ("zhengding", "正定县文化广电体育和旅游局·王氏家族墓地", "https://www.zd.gov.cn/columns/43963463-a71c-430f-9175-f99b70dc4417/202005/07/1a4cd075-2550-48d3-a0f4-eef876998f80.html", "公布木庄王元逵墓清理范围及王元逵、王士真墓志等发现。"),
    ("marriage", "秦中亮·论唐代皇室与河朔节度使家族的联姻", "https://www.xsyk021.com/fileXSYK/journal/article/xsyk/2021/10/PDF/202110qinzhongliang.pdf#page=10", "对读王氏墓志与官书记载，讨论寿安公主的婚姻、家族职任及奏请入朝。"),
    ("he", "上海市民族和宗教事务局转载·何弘敬墓志与何氏家族", "https://mzzj.sh.gov.cn/2021xwzx_rdyw/20240528/c0d8a7f9d625404c94cbf39b01daee18.html", "有河北大名出土背景、墓志与墓志盖、石刻纹饰和藏展线索。"),
    ("he_date", "贾晋华·临济义玄平生事迹考辨", "https://cbhc.crs.cuhk.edu.hk/main2/wp-content/uploads/2019/07/8.-%E8%B3%88%E6%99%89%E8%8F%AF.pdf#page=12", "以墓志等材料讨论何弘敬任官与辞世月份，和编年六月条有异。"),
    ("bd", "台湾大学佛学数字图书馆·BD11287号文书研究书目", "https://dlbs.liberal.ntu.edu.tw/jp/search/search_detail.jsp?comefrom=authorinfo&seq=565196", "收研究摘要，以国图敦煌文书对比咸通、乾符间西州回鹘材料。"),
]
for name, title, url, note in references:
    put("sources", key(name), title=title, url=url, note=note)

yi, gao, kang, xia, wei, zhang, liu, shi, he, dowager, guo, xuan, xizong = (
    "t_yizong", "t_gaopian", "t_kangchengxun", "t_xiahouzi", "t_weizhou_tang",
    "t_zhangyichao", "t_liutong_tang", "t_shilong_nanzhao", "t_hehongjing",
    "t_zheng_xiaoming", "t_guo_yian", "t_xuanzong_late", "t_xizong",
)
yang, li, wei_support, ren, princess, king, quant, prince = (
    "t_yangshou_tang", "t_liweizhou_tang", "t_weizhongzai_tang", "t_wangjingchong_chengde",
    "t_shouan_gongzhu", "t_wangshaoyi_chengde", "t_hequanhao_weibo", "t_likan_wei",
)
profiles = [
    (yang, "杨收", "唐懿宗时参与议置镇南军的宰相", "咸通年间任相，建议在洪州积粮、近地募兵以应接岭南。后来出镇宣歙，相关人事争议见于纪传。", "yang chron old"),
    (li, "李维周", "海门监军", "高骈进兵时留在海门掌余军。编年又记双方就援军、军情奏报与交接指令发生冲突。", "chron compare @v298_south"),
    (wei_support, "韦仲宰", "由监陈敕使率援军到峰州", "咸通七年领军支援高骈。高骈一度奉召北还时，将围城军务交给了他。", "chron compare @v298_south"),
    (ren, "王景崇", "由成德留后受命为节度使", "王绍鼎之子。咸通七年在叔父王绍懿去世后接办成德，地方推戴、留后和朝廷正式授节各有记载。", "chengde chron old marriage"),
    (princess, "寿安公主", "绛王李悟之女，成德节度使王元逵之妻", "文宗时下嫁成德。咸通七年为孙王景崇的任命上表请入朝，懿宗答诏暂缓。", "chengde old marriage"),
    (king, "王绍懿", "王元逵之子，继兄掌成德", "在王绍鼎去世后领镇。咸通七年病重，编年记他将军政交还给兄长的儿子王景崇。", "chengde chron old"),
    (quant, "何全皞", "何弘敬之子，魏博留后", "咸通七年军中推领魏博，次年朝廷正式任节度使。父亲墓志和官书留下不同层面的方镇承接材料。", "he he_date chron @v297_new"),
    (prince, "李侃", "唐懿宗之子，先封郢王，后封威王", "咸通六年受封郢王，后徙威王。宗室传又有偘字写法，不宜和后来即位的普王李儼混为一人。", "chron @v297_new @v298_sons @v298_sons_old"),
]
for pid, name, call, summary, refs in profiles:
    put("people", pid, name=name, call=call, summary=summary, note="", parent=yi if pid == prince else None,
        dynasty="tang", era="晚唐", kind="皇子" if pid == prince else "人物", temple="", reign="", sources=keys(refs))

guides = [
    ("haimen", "从海门到交趾，高骈怎样接手", "张茵、高骈与监军各掌什么", [yi, gao, li, wei_support, xia], "chron old compare @v298_south", [
        ("张茵接办的时候，署府在哪", "交趾失守以后，唐廷把行交州寄治在海门。咸通五年初，张茵兼管交州事务，朝廷增补海门守兵并命他进军。说到官署和部队驻地，仍应与交趾城区别。"),
        ("高骈何时真正向前推进", "几部官书所记授高骈安南差遣的时点不同。编年把夏侯孜荐用高骈放在咸通五年，次年记高骈由海门先渡、在南定一带获粮。职位任命、离开海门和首次展开作战各有条目。"),
        ("到了峰州之后，援军从哪边来", "编年记高骈先行后，李维周没有派剩余军士跟上。次年韦仲宰率兵到峰州增援。把两次增援分别列出，才能看清军队为何分驻海门、峰州和交趾。"),
    ]),
    ("reports", "交趾捷报为何影响主帅更换", "军书滞留、另遣使者与夺城纪年", [yi, gao, li, wei_support], "chron old compare @v297_new @v298_south", [
        ("谁能把军情传回长安", "编年写高骈奏捷的文书到海门后被李维周扣留。朝廷另询海门，得到的是高骈停留峰州的报告，遂命王晏权接替。京师的判断一时依赖掌握中转的人。"),
        ("前线怎样把消息另送出去", "围城期间高骈接到交接文牒，一度交军务给韦仲宰。后者与高骈所派的两名使者在途中避过新到的大军，另把捷报送京。编年记懿宗随即命高骈复镇安南。"),
        ("865和866年各见于哪里", "旧纪把收复安南写在咸通六年秋，新纪在七年十月记高骈克安南。编年叙七年六月进击围城，秋冬更换主将后再克交趾，十一月置静海军。"),
    ]),
    ("dala", "河内大罗时期砖瓦与水井", "黄耀街18号考古所见", [gao, yi], "layer walls unesco chron", [
        ("脚下的文化层怎样辨认", "黄耀街18号考古区的底部文化层是前升龙时期的遗存，越南保护机构亦称大罗时期或安南都护府时期。叠压在它上方的建筑层属于更晚时期。城内曾因不同政权的使用反复营建。"),
        ("灰砖井为何值得看", "保护机构公布一口深约5.9米的大罗时期井，用灰砖按一层竖砌、四层横砌的方式叠筑，砖缝紧密。邻近地层还发现木柱、建筑基址、排水沟、铺地砖与瓦当，材料能帮助观察水与建筑如何组织。"),
        ("遗物能落实到866年哪座建筑吗", "文献记高骈在866年设军后筑安南城。考古层所见砖瓦和水井来自一个较长时期，具体建造者和旧城垣范围还要查地层与记录。保护机构发布的旧城垣线路也保留推考性质。"),
    ]),
    ("relief", "战时馆驿、商船和戍兵如何分担", "864年五月诏的四项办法", [yi, wei, kang], "old chron @v298_later_decree", [
        ("为何潭州、桂州另拨钱", "诏书称军人和粮运屡经潭、桂，路上的驿站接待与供给又牵涉当地差派。潭、桂各赐三万贯，兼顾军费和馆驿息利本钱，江陵、江西、鄂州按实际轻重另定。"),
        ("如何限制额外扣留商船", "为海运取船曾妨碍商业，货物被卸到岸边也有散失。诏令规定先按搬运米数报盐铁巡院，配足后不得以备用为由多扣商船。小船到江口、使司另有船时也有豁免规定。"),
        ("募到多少人才能启程", "徐泗团练选募三千赴邕管防戍，敕令每满五百便遣军将押送，并写下粮料赏给和岭外平定后替换的条件。另令当地收瘗邕州以西黎、嶲之间的死者。两部分处理的是不同人群的损失与负担。"),
    ]),
    ("hongzhou", "江西镇南军能怎样接济岭南", "洪州积粮、就近征募与行军负担", [yi, yang, gao], "chron yang @v298_south old", [
        ("旧的远程戍守费在哪里", "杨收说两河军士赴岭南后病死者多，建议在江西备粮征募。史书给出的是奏议中的严重程度，缺少全体军士名册时，不宜替这个比例换算死亡人数。"),
        ("在洪州设军与从近处积粮", "编年记咸通六年五月置镇南军，以洪州为节点，后用严譔。《新唐书》杨收传写练强弩、泛舟馈给，南诏传与编年所录募额并不一致。各道兵粮仍要按来源与目的地看。"),
        ("与海上运米有哪些联系", "运米至广州对应岭南港口，洪州设置军镇则可同时筹集人员、训练和存粮。把两项办法相连，能看出唐廷为何尝试调整补给起点。敕置军镇可确证，逐年供粮量则另需账簿。"),
    ]),
    ("envoys", "董成为何与西川节度使争礼", "南诏使节、成都馆舍和长安接见", [shi, liu, yi], "chron @v298_south", [
        ("争的是以谁的身份见面", "南诏遣清平官董成等赴成都。编年记李福要求按原例拜见，董成一行要求按对等礼节相见。礼仪涉及南诏新称号、唐廷承认和地方军府权限。"),
        ("译者为什么往返多次", "南诏传说双方由通译往返沟通，礼节未定，李福命人将使者拘系。该段材料使用唐方史家的表述，在史书保留的来使话语中，也能看到南诏方面怎样解释自己的资格。"),
        ("放还与后来停攻如何接上", "刘潼继任西川后释使，上奏遣还。朝廷又召董成等到长安接见。十一月另有安南、邕州、西川各守疆域的命令，并让刘潼向南诏传达重修旧好的条件。"),
    ]),
    ("chengde", "寿安公主怎样为成德接任上表", "王氏亲缘、三军推戴与懿宗授节", [princess, king, ren, yi], "old chron chengde marriage zhengding", [
        ("先受军中推举的是谁", "王绍鼎去世后，成德先由其弟王绍懿主持。编年写王绍懿病重时把军政交还给兄长之子王景崇；旧纪又记三军推举。家族承接和军中确认各占一环。"),
        ("祖母为什么请到长安", "寿安公主是王元逵之妻、王景崇祖母。旧纪存四月答诏，提到王景崇尚候朝命，公主请入朝觐见。懿宗以孝明太后即将下葬、有关事务暂缓为由答复。"),
        ("上表、留后和节度使分在哪几月", "编年六月写王景崇为留后，旧纪八月又有以多重官衔承领留后的记载。编年十二月正式授为节度使。可对照同年魏博的过渡，辨认地方推领和朝廷授命的不同阶段。"),
    ]),
    ("he_stele", "何弘敬墓志留下哪些魏博线索", "河北大名出土石刻、家族承接与纪年", [he, quant, yi], "he he_date chron @v297_new", [
        ("志石和志盖记录什么", "1973年，大名万堤农场发现何弘敬墓志与志盖。青石志盖的篆额能确认墓主与累加官衔，周边还可见浮雕。墓志成文与丧葬、子孙名位关系密切。"),
        ("卒月与军报能否合成同一天", "编年六月把何弘敬去世和军中推立何全皞合载。现代研究据石刻等另将何弘敬之死系于三月。地方死亡、刻石纪念、朝廷获知和新帅受命各有可能的日期，现有条目保留来源。"),
        ("留后后来何时得到正式任命", "编年咸通七年七月记何全皞为留后，次年正月另记授节。墓志上对父辈政绩与家世的写法也可与官书对读。由谁撰写、为什么书写，会影响不同材料记录的重心。"),
    ]),
    ("mourning", "两位皇后的庙礼与景陵旁园", "郭氏配享、郑氏谥葬及懿宗罢元会", [guo, dowager, xuan, yi], "chron old zheng @v297_new", [
        ("郭氏何时配享宪宗室", "编年咸通六年正月载懿安郭皇后始配享宪宗室；礼官王皞重新陈议。配享是宗庙祭礼，和皇后去世或入葬各有时间。郭氏生穆宗。"),
        ("郑氏之丧为何影响来年朝会", "郑氏生宣宗，是懿宗祖母。咸通六年十二月去世后，旧纪记朝廷次年以太皇太后丧停正月元会。她身后谥孝明皇后，与懿宗的生母元昭晁氏可以分辨。"),
        ("景陵旁园与配享有什么区别", "新唐书后妃传记葬景陵旁园，编年记七年五月葬于景陵侧、神主入别庙。景陵是宪宗陵。这些文字记葬礼和宗庙安排；具体墓室平面需对照考古材料。"),
    ]),
    ("northcourt", "从张议潮奏报看北庭与西州", "仆固俊与敦煌文献BD11287", [zhang, yi], "chron bd", [
        ("四地出现在谁的奏里", "咸通七年二月，编年记归义军的张议潮上奏称北庭回鹘固俊克西州、北庭、轮台、清镇等城。这里首先能确定的是张议潮所报告的内容以及编年将报告放在何月。"),
        ("一件敦煌写本怎样帮助定年", "研究者用国图藏BD11287与官书、墓志等互证，将它所涉史事置于866至876年，并倾向于866至869年。这个范围来自研究者的推断，不能在写卷条目里改成某一个确定的年月。"),
        ("为什么不把西边所有消息并为一事", "同一时期，编年另记拓跋怀光与论恐热的冲突，涉及廓州、鄯州等地。固俊的发展与吐蕃地方军事变化同时进入奏报，但两事所涉人群、地点和文书各有区别。"),
    ]),
]
for name, title, subtitle, people, refs, sections in guides:
    put("objects", key("obj_" + name), title=title, subtitle=subtitle, people=people,
        symbol="building.columns" if name == "dala" else "doc.text", image=None, dynasties=["tang"],
        body="\n\n".join(f"{heading}\n\n{body}" for heading, body in sections),
        note="", hasReadingSections=True, sources=keys(refs))


def event(name, year, month, category, title, body, impact, refs, roles, readings):
    roles = {yi: "在位皇帝", **roles}
    era = {864: "咸通五年", 865: "咸通六年", 866: "咸通七年"}[year]
    identifiers = [key(ref) if ref.startswith("@") else key("obj_" + ref) for ref in readings.split()]
    row = put("events", key(name), year=f"{era}{month}（{year}）", sortYear=year, kind="历史事件",
              category=category, title=title, body=body, impact=impact, people=list(roles), peopleRoles=roles,
              objects=identifiers, sources=keys(refs))
    extend(tables["reignContexts"][yi], "events", [row["id"]])

event("cancel_reception", 864, "正月", "文化", "因用兵暂停元日朝会",
      "旧纪载咸通五年元日因用兵停元会。裴坦又劝懿宗勿在大规模调兵、财赋紧张时过多兴建佛寺。",
      "停朝会的直接缘由是用兵。裴坦的奏疏另保留当时官员对财政支出的意见。", "old", {}, "relief @v298_obj_ordination")
event("zhangyin", 864, "正月", "军事", "张茵兼理交州，海门增守兵",
      "编年记容管经略使张茵兼办交州，朝廷补充海门驻军并命其进取安南。",
      "海门所在地仍是战时寄治之处。征调额度和前线所到兵力需分别核对。", "chron compare", {}, "haimen @v298_obj_jiaozhi")
event("xi_works", 864, "正月", "军事", "颜庆复请筑新安、遏戎防南诏",
      "编年载西川报嶲州事，调神策与诸道士兵戍守，忠武将领颜庆复建议筑两城，获准。",
      "建议、批准和竣工各有时间。次年旧纪另记牛丛报筑城工程告成。", "chron old", {shi: "同期南诏君主"}, "envoys")
event("liu_demoted", 864, "正月前后", "政治", "令狐绹申诉后，刘蜕与张云遭贬",
      "编年在咸通五年初记令狐绹为子申诉，刘蜕出任华阴令，张云任兴元少尹。",
      "贬官体现争议的处分结果。刘蜕、张云先前奏章中的对令狐氏指控仍须另据证据判断。", "chron old", {"t_liutui_tang": "被贬华阴令", "t_linghutao_tang": "为子申诉"}, "@v297_obj_appointments")
event("comet", 864, "三月", "文化", "司天官奏彗星为含誉星",
      "编年与新纪载彗星见于娄宿，编年还记司天监据星书把它解释为吉兆，获准留在史册。",
      "观测天象和解释吉凶是两层记录。此条也显示呈报、解读与收录分别经过不同环节。", "chron @v297_new", {}, "@v298_obj_ordination")
event("yong_defense", 864, "三至四月", "军事", "邕州守军解围，军中对奏功有异议",
      "编年记邕州早期外援受损，节度副使李行素整备防守，城内将士随后出击，围军退去。康承训上报战功并受赏。",
      "编年也保留出战将校未受相应赏赐的异议。加衔、奏捷和战场实际功劳宜分别理解。", "chron @v43t_xts148 old", {kang: "西道节度使", wei: "后来向宰相转告邕州军情"}, "relief")
event("gao_yong", 864, "四月", "军事", "旧纪载高骈率禁军赴邕管",
      "旧纪把秦州经略使高骈领禁军赴邕列在四月。编年中，他受命经略安南另在张茵长期未进之后。",
      "赴邕管援防和继领安南是不同差遣，不能将两处任命写成同一日期。", "old chron compare", {gao: "旧纪载自秦州经略使赴南方"}, "haimen")
event("xiao_cabinet", 864, "四月", "政治", "判户部萧寘入相",
      "编年与新纪均把萧寘进同平章事放在咸通五年四月。此前后妃传还有萧寘为晁氏撰铭的记载。",
      "判户部、入相及较早的翰林撰铭来自不同材料。萧寘与曾进谏的萧倣也须分辨。", "chron @v297_new @v297_women", {"t_chao_yuanzhao": "萧寘早年曾奉命为其撰铭"}, "@v297_obj_appointments")
event("inn_money", 864, "五月", "经济", "朝廷给潭桂军费并置馆驿本钱",
      "五月诏称潭州和桂州在兵马、粮运经过之处，沿途供应与差配较重。各给三万贯，并准江陵、江西、鄂州视情况安排。",
      "诏内包括助军与馆驿用钱，未按驿站逐笔列支。此处可接读863年的军粮运输。", "old @v298_later_decree", {}, "relief @v298_obj_routes")
event("shipping_limit", 864, "五月", "经济", "诏限淮南两浙额外扣留商船",
      "五月诏提到船被阻留与岸上货物散失，要求按运米数量报盐铁巡院配船，运力已足时不得再以备船为由扣夺。",
      "官府由临时征取转向定额安排的意图可见于诏，实际运价、雇船数和损失尚须其他材料。", "old @v298_later_decree", {}, "relief @v298_obj_routes")
event("burials", 864, "五月", "社会", "下诏收瘗邕州以西战事死者",
      "五月诏记黎、嶲界内相互杀伤，令本道收埋死者，并酌设祭奠。",
      "诏书保留了战后安葬命令与大致地域，未列可核对的性别、人数或家庭去向。", "old @v297_new", {shi: "当时南诏君主"}, "relief")
event("xu_recruit", 864, "五月", "社会", "徐泗募兵分批赴邕管戍守",
      "诏令选募三千，按每满五百由军将押送，并明载粮料赏给及局势转安后替换归还。",
      "召募、行程与之后的戍期是不同环节。这道敕命给出了人数目标，未记最终的实到人数。", "old chron", {kang: "邕管此前由其领防"}, "relief @v298_obj_xuzhou")
event("gao_recommended", 864, "七月后", "军事", "编年载夏侯孜荐高骈经略安南",
      "编年在张茵改任西道、久未进军的叙述后载夏侯孜举荐高骈，朝廷令其领安南并将张茵所部交给他。新纪另在四年二月已列经略招讨使。",
      "保留任命先后异记。高骈实际自海门先渡，又在编年次年章节。", "chron compare @v297_new", {gao: "受命统兵", xia: "向朝廷举荐"}, "haimen")
event("lu_cabinet", 864, "十一月", "政治", "夏侯孜出镇河东，路岩入相",
      "编年以夏侯孜带同平章事出镇河东，另记翰林学士承旨路岩获相衔，新纪亦列路岩入相。",
      "带相衔出守一镇与留在长安议政有别，可与此前夏侯孜主持的安南用人相连。", "chron @v297_new", {xia: "由中枢出镇河东"}, "haimen @v297_obj_appointments")
event("guo_temple", 865, "正月", "文化", "懿安郭皇后始配享宪宗室",
      "编年记王皞重申原议，朝廷准郭氏配享。她是穆宗生母，庙礼发生在她去世多年之后。",
      "配享所指为宗庙祭祀，和皇后入葬、后代获尊各是不同礼仪。", "chron @v292_hou", {guo: "配享于宪宗室的皇后"}, "mourning")
event("xi_forts_done", 865, "四月", "军事", "旧纪载牛丛奏边城筑成",
      "旧纪记西川节度使牛丛报告新城、安城与遏戎州等工事完毕，又记当地再有南诏兵事。",
      "竣工奏与上年编年所载请筑可对照，名称与工事数按各自文字，不以工程告成推定战事结束。", "old chron", {shi: "同期南诏君主"}, "envoys")
event("hong_grain_plan", 865, "四至五月", "经济", "杨收请江西积粮近地募兵",
      "杨收以长途戍守岭南、军士多病为由，建议江西积粟、募兵并设节镇。其传又写从水路转粮给南方。",
      "军队从何处招募与谷物从何处装运可以分别辨认，不能用史书的病亡比例推算户口。", "chron yang @v298_south", {yang: "提出积粟和征募方案"}, "hongzhou")
event("hongzhou_army", 865, "五月", "政治", "洪州置镇南军",
      "编年在咸通六年五月载置镇南军于洪州，并记严譔由桂管观察使调任镇南节度使。",
      "镇名、治所及任命能分别核对，筹粮训练与实际各期军费仍需更多文书。", "chron yang", {yang: "提出在江西设镇的宰相"}, "hongzhou")
event("xi_falls", 865, "五月前后", "军事", "嶲州失守，地方部众出现不同选择",
      "编年记喻士珍侵掠两林人，南诏再进时两林有人开城接纳，喻士珍降。次年又载地方各部与唐及南诏关系发生变化。",
      "史书中的各部有不同处境。州城失守与地方归附不能写成一场态度一致的行动。", "chron @v298_south", {shi: "当时南诏君主"}, "envoys")
event("two_princes", 865, "七月", "政治", "李侃封郢王，编年同月载李儼封普王",
      "编年同时记郢王侃、普王儼。新纪懿宗条同月列李侃，新纪僖宗条说明李儼之后承继帝位时改名儇。",
      "郢王后来改封威王。两位皇子的封爵、改名和承统各有时间。", "chron @v297_new @v298_sons", {prince: "初封郢王", xizong: "此时名儼，受封普王"}, "@v298_obj_princes")
event("separate_march", 865, "秋", "军事", "高骈由海门先渡，李维周未续发兵",
      "编年记高骈先领部分部队渡进，与监军李维周约定后援，但对方没有遣留余士兵继进。",
      "这条说到前进和后援脱节。其后由韦仲宰到峰州增援是另一次派遣。", "chron compare @v298_south", {gao: "先领军渡进", li: "留海门掌余军"}, "haimen reports")
event("nanding_grain", 865, "九月", "经济", "编年载高骈于南定获粮给军",
      "编年记高骈到南定，遇峰州一支兵众正在收获田谷，战后取所获供给军队。",
      "这是战时在前线取得食粮的一条记载，不能替代区域粮产量或日常军粮来源。", "chron compare", {gao: "所领军队就地获粮"}, "haimen hongzhou")
event("dowager_death", 865, "十二月", "社会", "太皇太后郑氏去世",
      "编年与懿宗本纪都把郑氏去世放在咸通六年十二月。郑氏是宣宗生母，懿宗在位时为太皇太后。",
      "此为唐历岁末，公历换算另考。次年停元会、下葬和附入别庙是随后三项礼仪安排。", "chron old zheng @v297_new", {dowager: "懿宗祖母", xuan: "郑氏所生的宣宗"}, "mourning")
event("mourning_court", 866, "正月", "文化", "因孝明太后之丧，朝廷罢元会",
      "《旧唐书》咸通七年正月记因太皇太后丧停当年的元会。",
      "可与咸通五年因用兵停元会相比较，两次停会的直接理由不同。", "old chron", {dowager: "身后丧仪引出的停会"}, "mourning")
event("gucun", 866, "二月", "政治", "张议潮奏北庭回鹘固俊克数城",
      "编年二月记张议潮奏称固俊克西州、北庭、轮台、清镇等地。敦煌文书研究常以仆固俊为名和相关事件对照。",
      "此条以奏报的月份入年序。不同城的变化与西州回鹘此后发展要各自核查。", "chron bd", {zhang: "将西域军情奏报朝廷"}, "northcourt @v298_obj_liang")
event("chengde_heir", 866, "三月", "政治", "王绍懿去世，成德军推王景崇接办",
      "编年写王绍懿病重时将军政交给兄王绍鼎的儿子王景崇，旧纪写三军推举。",
      "王景崇处置军务在前，朝廷留后与正式授节在后。前任、继任与军中参与者要分别记。", "chron old chengde", {king: "成德前任", ren: "地方接办军政"}, "chengde")
event("liu_envoy", 866, "三月前后", "政治", "刘潼到西川后释还南诏使者董成",
      "编年回叙董成与李福争见面礼仪后被拘系。刘潼接镇，释放使者并奏遣还；唐廷后来另召其入京见礼。",
      "争礼、拘留、释放和长安接见不是一处发生。官书又保留了两边的礼仪说辞。", "chron @v298_south", {liu: "接任后释放来使", shi: "使者所奉的南诏君主"}, "envoys")
event("shouan_petition", 866, "四月", "政治", "寿安公主为成德接任上表请入朝",
      "旧纪载寿安请来朝，理由与王景崇的任命尚未下达有关。懿宗答称随孝明太后园寝礼成后再办。",
      "答诏保存公主关切和朝廷程序。请入朝的文书不能证明她当月已启程。", "old marriage chengde", {princess: "上表的王景崇祖母", ren: "尚候朝命的成德接办者", dowager: "园寝礼程所及"}, "chengde mourning")
event("dowager_burial", 866, "五月", "文化", "孝明郑皇后葬于景陵旁园",
      "新唐书后妃传和编年相互印证，郑氏葬于宪宗景陵之侧，编年又记神主入别庙。",
      "旁园葬处和神主配祀是不同记录，可与前一年郭氏配享宪宗室对读。", "chron old zheng @v297_new", {dowager: "葬景陵旁园的皇后", guo: "上一年配享宪宗室"}, "mourning")
event("ren_acting", 866, "六月至八月", "政治", "王景崇获成德留后任命",
      "编年在六月列成德留后，旧纪八月又载王景崇受一组官衔并任成德节度观察留后。",
      "两种材料的官衔和月份保留原样。到十二月朝廷又改授正式节度使。", "chron old chengde", {ren: "受留后任命", princess: "此前为其请朝觐"}, "chengde")
event("wei_reinforcements", 866, "六月", "军事", "韦仲宰至峰州增援，高骈围交趾",
      "编年记监陈敕使韦仲宰率军赴峰州，高骈得援后进击至交趾。南诏另派杨缉思协助段酋迁守城。",
      "此处是进击与围城阶段，后来的换帅、改命和夺城须按后续文书阅读。", "chron @v298_south compare", {wei_support: "从后方率军支援", gao: "率军进击", shi: "南诏另派援军时期的君主"}, "haimen reports")
event("intercepted", 866, "围城前后", "政治", "海门扣留奏捷文书，朝廷命王晏权代领",
      "编年记李维周扣留送京的奏捷文书，并报告高骈驻峰州未进。朝廷据此另任王晏权，召高骈回京。",
      "这一往返提供了军情中转如何改变任命的实例。具体动机来自史家解释，个人奏牍未完整保存。", "chron compare", {li: "掌海门并奏军情的监军", gao: "接到召还命令", wei_support: "随后接办围城军务"}, "reports")
event("he_handoff", 866, "六月至七月", "政治", "魏博军中推何全皞，朝廷授留后",
      "编年六月将何弘敬去世和军中推子何全皞合载，七月列何全皞为留后。现代研究据墓志等材料另定何弘敬卒于三月。",
      "此条以魏博承接及留后命令入时序。去世的异月不宜用七月受任反推，正式授节还在次年。", "chron he he_date @v297_new", {he: "魏博前任", quant: "被推为留后的儿子"}, "he_stele chengde")
event("report_arrives", 866, "秋冬", "军事", "前线另遣使者报捷，懿宗命高骈复镇",
      "编年记韦仲宰与高骈所遣使者绕过监军一行，把捷报送达京师，高骈获准折返安南。",
      "送报的是围城期间的军情。该条与最终城破、正式设静海军各有先后。", "chron compare", {gao: "接到复镇命令后折返", wei_support: "派人送报", li: "随新经略使行进的监军"}, "reports")
event("yang_leaves", 866, "十月", "政治", "杨收离相位出镇宣歙",
      "编年十月记杨收由宰臣转任宣歙观察使，新纪也列其罢相。列传保存其与杨玄价关系变化等说法。",
      "离相、赴地方和以后受到追究有先后，可从后续年代继续核查。", "chron yang @v297_new", {yang: "离开中枢出镇"}, "hongzhou @v297_obj_appointments")
event("retake", 866, "十月", "军事", "新纪载高骈克安南，交趾回到唐军控制",
      "新纪系于咸通七年十月，编年在召还、复镇后叙重攻交趾并克之。旧纪则把收复概写于咸通六年秋。",
      "年序保留两说，并区分七年六月围城、十月克城及十一月置静海军。", "old chron compare @v297_new @v298_south", {gao: "夺城主将", wei_support: "此前参与援军和围城", shi: "南诏当时君主"}, "reports dala")
event("jinghai", 866, "十一月", "政治", "唐廷置静海军，高骈任节度使",
      "编年在克交趾后载置静海军，并令高骈掌军镇。高骈在此之前已有安南都护等差遣。",
      "军镇建置与原都护府职任既有承接也有区别，十一月设军日期不必向前移写。", "chron compare", {gao: "新设静海军节度使"}, "dala reports")
event("dala_city", 866, "十一月前后", "文化", "高骈筑安南城与后世大罗城遗址",
      "编年将筑安南城与设静海军相连。河内保护机构报告大罗时期的水井、排水设施及建筑陶构件。",
      "旧城的确切线路以及某件砖瓦是否来自866年的工程，仍要从地层、遗址范围和营建记录判断。", "chron layer walls unesco", {gao: "编年记其筑城"}, "dala")
event("stop_attacks", 866, "十一月", "政治", "诏诸军各守疆域，令刘潼向南诏传达和意",
      "编年记同时命安南、邕州、西川各守疆，不再进攻南诏，授权刘潼就恢复旧好说明条件。",
      "诏令表达收兵和重开交涉意向。双方互使与以后的战争另有阶段。", "chron @v298_south", {liu: "奉诏向南诏开谕", shi: "交涉对方的南诏君主", gao: "新任静海军节度使"}, "envoys")
event("dues", 866, "十一月", "经济", "新纪载大赦，免咸通三年以前逋负",
      "新纪在高骈克安南后次月书赦天下、蠲咸通三年以前拖欠款项，并给官员加赏。",
      "此处是按欠缴情形与截止年给予宽免，和安南遭劫地本户免两年税丁钱不同。", "@v297_new chron", {}, "relief @v298_obj_trade")
event("ren_full", 866, "十二月", "政治", "成德留后王景崇正式获授节度使",
      "编年十二月记王景崇从留后改授成德节度使。旧纪先前记录了家族主政、军中推举与公主请觐。",
      "地方推领、朝廷过渡任命和正式授旄分开读，有助于比较成德和魏博的承接。", "chron old chengde marriage", {ren: "正式受命为节度使", princess: "前曾上表的祖母"}, "chengde he_stele")

chapters = {
    yang: [
        ("幕府任事怎样通向朝廷", "《新唐书》说杨收早年登进士第，曾由杜悰延为淮南推官，随其在度支、东西川等差遣间迁转。随后又任集贤校理、侍御史、长安令。他在相位之前已接触军府、礼官和财计，不能用一顶宰相头衔概括这些不同工作。", "yang", "hong_grain_plan", [yi, xia]),
        ("他怎样评估西南屯田", "列传写有人请在嶲州西南近边地带兴屯田，以减少远处转馈。杨收反对用现有防兵下田，顾虑抽走驻军及所种谷粮暴露在前线。当地的水源和田地虽有利用条件，谁来耕种、如何守田仍是另外的问题。杜悰没有采用该项屯田建议。", "yang @v298_south", "xi_works xi_forts_done", [yi, shi]),
        ("岭南用兵为何回到江西筹措", "安南战事延长，杨收任相时转而请在江西储粮并募兵，把较远的戍守改由更近的地区应接。编年说五月置镇南军于洪州，以桂管观察使严譔主持。募兵建议、朝廷设军、官员赴任、粮食装运分别留下不同种类的史料。", "chron yang", "hong_grain_plan hongzhou_army", [yi, gao]),
        ("两万人和三万人能否相加", "《新唐书》南诏传在写这项建议时列两万，杨收传与编年作三万。两处都是议募兵额的记载，不能加为洪州五万实兵。驻戍者患病的比例也因文本而异。可核之处是往来遥远、军供不易，以及朝廷为征募、转运另设一个节点。", "chron yang @v298_south", "hong_grain_plan hongzhou_army", [yi, gao]),
        ("离相去宣歙是哪一段", "新纪、编年在咸通七年十月记其离相，编年列实任宣歙观察使。两部主要史书还叙述他与杨玄价从受援到失和，细节属于纪传和史家的说明。其后贬谪及身后官爵恢复另见传记，不能把后来的处置直接当成洪州建镇的评价。", "chron yang @v297_new", "yang_leaves", [yi, xia]),
        ("从财政任事怎样读他的奏议", "他先在军镇幕府、度支案任事，后来以宰相身份提出备粟和训练兵士。传里还记泛舟向南海送粮，可与前一阶段的福建海运提议互读。早年反对抽去戍卒耕田，和后来请陆续调集兵粮，并不针对同一个地点与军情。", "yang old chron", "hong_grain_plan shipping_limit", [yi, gao]),
    ],
    li: [
        ("监军在海门掌握哪些资源", "交趾失陷后，海门同时是行交州的寄治处和部队集结地。高骈到这一带整兵时，李维周以监军参与其事务。《资治通鉴》写高骈先渡，约其后援，然后方有两方不相接应的叙述。现存记录重在军政行为，未详载李维周早年履历。", "chron compare", "@v298_haimen_setup separate_march", [yi, gao]),
        ("高骈先渡之后留下什么约定", "编年说高骈领一部先行，并与维周约定海门所余军士跟上，却未得到这批援兵。文意能分辨海门未发之军和随后韦仲宰实际带到峰州的兵。两条不能合并作李维周督率援军，也不宜把当时所有防军列作高骈可任意调配的兵力。", "chron compare @v298_south", "separate_march wei_reinforcements", [gao, wei_support]),
        ("奏报者与在京断事者的距离", "编年写前方奏捷经海门被扣，皇帝因不见奏报另问李维周。他对前线驻留所作判断，影响朝廷召回高骈及另任王晏权。此段可看到送信的中间处能够影响皇帝所见材料。史书对监军动机的评语与奏报实际内容仍需区分。", "chron compare", "intercepted", [yi, gao, wei_support]),
        ("为什么朝廷又改了原命", "围交趾期间，韦仲宰与高骈所遣信使避开自海门而来的新军，把军情直接带到京城。皇帝重新命高骈赴安南。有令和真正接印指挥之间尚有时间：高骈先交韦仲宰、北返至海门折回，读这些事需容纳传令往返造成的空档。", "chron compare", "report_arrives retake", [gao, wei_support, yi]),
        ("为何军功评断仍要寻不同材料", "关于李维周，编年与南诏传留下不少批语，而相关当事人奏牍未完整传世。可见的是高骈进军、海门后援未到和主帅任命往返。围城、解除包围和地方守军去向涉及多方，宜用不同编年条目的先后核实，不把冲突全部归因于一个人。", "chron compare @v298_south", "intercepted report_arrives retake", [gao, wei_support]),
        ("为何海门还会出现在交州史里", "旧组织的迁设与军报流转都经过海门。六月置行交州、七月寄设都护府是咸通四年的旧事，后来此处又成为交援军的出发地。把行政寄治和行营掌兵分开，有助解释李维周虽留在后方，却会出现在夺城前的任命争执中。", "chron compare", "@v298_haimen_setup @v298_haimen_restore intercepted", [gao, yi]),
    ],
    wei_support: [
        ("史书中何时记得他的确切差遣", "咸通七年六月，编年称韦仲宰为监陈敕使，负责把军队带到峰州。这个称谓能确定他当时的差遣，但关于他早年的任职、亲缘和启程经过，这几条材料并不详细。可先将他放回高骈先渡之后，旧有后援未到的军事背景。", "chron compare", "wei_reinforcements separate_march", [gao, li]),
        ("援兵会合后往哪里走", "编年载高骈获兵后继续进击至交趾，南诏方面也派杨缉思等支援守城。峰州的会师与交趾的围城不在同一地。史书所记人数来自到军和战事叙述，现存文字没有兵籍可逐一复核，配合地名与行程比累加不同数字更可取。", "chron @v298_south", "wei_reinforcements", [gao, shi]),
        ("高骈奉召时他怎样接办", "高骈接到王晏权发出的交接文书后，把军事交给韦仲宰，先随少数随从北归。编年所叙是一次前线暂时交办，不能据此称韦仲宰已任静海军节度使。静海军还未设置，正式职任和围城中一时负责的事务需按史书逐条辨认。", "chron compare", "intercepted report_arrives", [gao, li, yi]),
        ("谁奉他的命令把消息送往京城", "编年写韦仲宰遣王惠赞，高骈遣曾衮。中途两人发现王晏权及李维周来船，避开同行军队后把捷报送到长安。在官方驿传以外另择陆海行程的具体经过，编年写得并不完整，但使者、主将及负责中转的人已可分别确认。", "chron compare", "report_arrives", [gao, li]),
        ("从围城到设军，他的作用在哪里", "高骈复镇后才攻克交趾，十一月朝廷设静海军，以高骈任节度使。援军到峰州、暂管围城和派使通报这三件事，才是材料对韦仲宰写得较清楚的行动。将军事结果全部归给一个主将，会漏掉同一战事中的副手与使者。", "chron @v297_new", "retake jinghai", [gao, yi]),
        ("军报如何留下与战斗不同的年月", "新纪把克安南放在咸通七年十月，编年在更早月份写增援、推进和开始围城。韦仲宰的任事集中在两者之间，先收到交办与派人送报，后有改命。要理解不同来源的年月，可先核对写的是哪次行军或报奏，再讨论有无异记。", "chron old compare @v297_new", "wei_reinforcements report_arrives retake", [gao, yi]),
    ],
    ren: [
        ("王景崇的父亲和叔父是谁", "成德军长期由王氏主持。《新唐书》将王景崇列为王绍鼎之子；绍鼎身后先由弟王绍懿掌镇。到王景崇成年，叔父病笃时交办军政。把当时掌权者与亲生父亲分别列明，才能读懂编年所叙叔父把职位交还给侄儿的说法。", "chengde chron old", "chengde_heir", [king, princess]),
        ("三军推举与家族交办有何关系", "编年保存王绍懿临终谈话，写此前兄长因子尚幼而托付军政。旧纪更强调三军推王景崇领留后事。这两类文字分别涉及交代家事与当地军府认同。席位如何在亲属间承接与朝廷将怎样授官，尚有后续程序。", "chron old chengde", "chengde_heir ren_acting", [king, yi]),
        ("寿安公主为什么请入朝觐见", "旧纪留有四月答寿安公主上表的诏书。诏中提及孙王景崇尚未获恩命，接受地方军众的认可正等中央决定。懿宗答称要先处理孝明太后园寝与祔庙礼。文书显示祖母的宗室身份给了家族向皇帝另行上表的机会。", "old marriage", "shouan_petition", [princess, yi, dowager]),
        ("留后任命是否只有一个月份", "编年系于六月，旧纪在八月写王景崇起复，列忠武将军、检校左金吾卫将军等官衔及成德留后。两条命令可分别核对，不能简单省略一条。继续读十二月可看到从留后到节度使的正式授职。", "chron old", "ren_acting ren_full", [yi, princess]),
        ("与魏博同年的交接为何有别", "魏博也是旧帅去世后先推其亲属，但何全皞是接父职，王景崇由叔父交办。他们成为留后和正式担任节度使的月份也不一样。用同一套问题比较两个军镇，可以从相似的世袭趋势中看到具体继任环节的差别。", "chron old chengde he", "ren_full he_handoff", [quant, king, yi]),
        ("王氏家族还留下哪些实物", "正定文物部门公布过木庄的王元逵墓志和其他成德王氏的发现。墓志能提供王家较早一代的官衔及葬地。王景崇这一阶段的承接仍要从懿宗纪、编年和成德传核对，祖先墓志上的官职不能直接挪到孙辈。", "zhengding marriage old chengde", "chengde_heir ren_full", [yi, princess]),
    ],
    princess: [
        ("她和唐朝皇室有什么亲缘", "《新唐书》成德传记文宗诏令成德节度使王元逵尚绛王悟之女寿安公主。绛王李悟另见宗室列传，辨认两人的父女关系宜对照公主称号、婚配和成德所在。她向懿宗上表时保有公主之名和王氏长辈身份两重关系。", "chengde old marriage", "shouan_petition", [yi, ren]),
        ("嫁入成德的背景怎样核对", "成德列传先叙王元逵接管本镇、赴边任事，再叙唐廷授婚。墓志研究将朝廷文书和当地刻石放到一起阅读，能观察皇室与河北藩镇之间以诸多手段建立联系。婚姻本身不能替代每一次授官、调兵的独立记载。", "chengde marriage zhengding", "chengde_heir", [king, ren]),
        ("她如何经历儿孙先后管镇", "王绍鼎与王绍懿在旧纪中都被称为寿安公主之子。王景崇为王绍鼎的儿子，自己成年后才从叔父接办军政。公主所关切的不是为自己请官，而是孙辈能否被朝廷正式承认为成德的领导人。这样的祖孙关系有明确的任命文书可检索。", "old chengde chron", "chengde_heir shouan_petition", [king, ren, yi]),
        ("上表得到怎样的答复", "咸通七年四月旧纪记录懿宗称王景崇受到三军支持，相关恩命还待处置。他又说孝明太后园寝礼将举行，待祔庙礼成后再允朝觐。公主上表、皇帝回复和实际出行各是不同动作，能确认的是前两项。", "old marriage", "shouan_petition dowager_burial", [yi, ren, dowager]),
        ("随后的授职为什么要另外写", "编年在六月列王景崇为留后，旧纪八月还有起复承领诸职的记录，十二月才有正式节度任命。寿安公主不掌一镇的军事事务，却能参与家族与中枢之间的交涉。地方选帅与她的上表互有关联，也保留各自时间和责任。", "chron old chengde marriage", "ren_acting ren_full", [yi, ren]),
        ("考古发现为何不直接题作公主墓志", "正定文物部门公布木庄王元逵墓中找到王元逵墓志一合，并另记鲁国长公主墓志盖。志石与志盖上载称号不同，判断是否有关联要研究碑文和发掘位置。公主的成德家族身份与请觐经过仍应回到列传、诏书核验。", "zhengding marriage old chengde", "shouan_petition", [ren, king]),
    ],
    king: [
        ("何时从兄长手中接过成德", "成德旧帅王元逵之后，先由王绍鼎领镇。绍鼎去世后其子王景崇尚幼，王绍懿被授留后，后来担任节度使。成德列传和编年都叙述这段叔侄前后的承接。兄弟之间的交替须和后来王景崇继位分别看，不能把家族数代合成同一任期。", "chengde chron old", "chengde_heir", [ren, princess]),
        ("王绍懿与寿安公主的关系", "《旧唐书》咸通七年记王绍懿去世时，说明他是王绍鼎之弟，兄弟二人同为寿安公主之子。公主在文宗时嫁给王元逵，是成德家族与唐朝之间的姻亲。她后来出面奏请的对象是孙王景崇，亲子和祖孙在文书中能分别查到。", "old chengde marriage", "chengde_heir shouan_petition", [princess, ren]),
        ("编年怎样写他在镇十年", "编年称他任镇十年，政事宽简，为军民所便。这属于传世叙事对任内治理的总评，未细列逐州税册或具体法令。咸通七年史料写他病笃时召王景崇，称此前受托有继还之意。这为接班提供一种当事人话语的转述。", "chron chengde", "chengde_heir", [ren, yi]),
        ("辞世后地方如何保持军政运转", "旧纪在三月记其死，并写三军推王景崇领兵马留后事。编年也以王景崇接办为后续。留后可使地方行政先行，而节度使仍待中央授命。王绍懿前后两次成德承接都用了类似官名，其任职对象和时点有必要区分。", "old chron chengde", "chengde_heir ren_acting", [ren, yi]),
        ("十二月授命怎样结束过渡", "王绍懿的死亡与继任者正式任官相隔数月。旧纪有寿安上表及八月起复，编年另列六月留后和十二月任节度使。照不同文本排列这些步骤，能看到地方推立之外朝廷仍需处理一轮轮的政治、礼仪和官衔事务。", "old chron marriage", "shouan_petition ren_acting ren_full", [ren, princess]),
        ("为何需要与另一方镇比较", "同年魏博何弘敬去世后，何全皞由军中推戴。两镇都出现家族内接替，但叔侄交办、父子递承以及接获正式命令的速度各异。王绍懿这段经历既可当作成德内部的个案，也能说明唐廷面对各方镇时仍有不同授职安排。", "chron chengde he", "he_handoff ren_full", [ren, quant]),
    ],
    quant: [
        ("交接前已担任什么职位", "编年记魏博节度使何弘敬去世时，何全皞已任左司马，地方军中推他主持。先前的军府差遣、临时留后和正式节度使都是可以分别查的职位。此时他是接父职；同年成德是叔侄交接，可以顺着不同的亲缘两相比较。", "chron he chengde", "he_handoff chengde_heir", [he, ren]),
        ("墓志怎样帮助核对父辈身份", "河北大名万堤发现的墓志与志盖有何弘敬的身份和衔号，志石刻字与传世材料的抄录是不同证据。石刻也保留关于家世和功绩的铺陈。写志的目的包括祭葬与纪念，读文字时要对照实际任命、军报和墓志对家族的自述。", "he he_date", "he_handoff", [he, yi]),
        ("为何卒月与军中推戴可能错开", "贾晋华据墓志等把何弘敬去世系于三月，编年六月也有去世及推其子两件相连的记载。不同文献的纪年可能着眼于本人身死或军镇已经报告的阶段，尚不能断定每种记法间的具体关系。接任者的留后任命另在七月。", "chron he_date", "he_handoff", [he, yi]),
        ("留后与正任分别在什么时候", "编年咸通七年七月列何全皞为魏博留后，八年正月才改为节度使。地方军众已经推立新帅，朝廷仍用两个时段先确认过渡、后正式授命。两道官职文字的区别能帮助判断双方何时开始对各自的治理责任作出承认。", "chron @v297_new", "he_handoff", [yi, ren]),
        ("对读魏博与成德任命", "王景崇在成德由叔父王绍懿之后接办军政，也出现先留后、后节度使。成德有寿安公主请觐的诏书，魏博可用何弘敬墓志补看家族背景。比较同一时期的两镇，地方军中推戴、家族关系和中央授命的记录不能相互替代。", "chron old he marriage", "he_handoff ren_acting ren_full", [ren, princess]),
        ("墓志和今天保存地点的关系", "大名出土地点是万堤农场，相关机构后来把墓志与何进滔德政碑的展示联系起来。展出地点不等于唐代的墓地，德政碑与墓志的用途也不同。读何全皞的继任时，实物能加深对何氏家族的认识，朝廷给他的任命仍须查官书。", "he chron", "he_handoff", [he, yi]),
    ],
    prince: [
        ("封郢王时，史书还记录了谁", "《资治通鉴》把李侃受封郢王和李儼受封普王同列于咸通六年七月。《新唐书》懿宗纪载李侃受封；僖宗纪接续说明后来的僖宗原名儼，曾封普王。这几条交叉读可辨两位皇子各自获得的名号，不能以一个月只写一王推断另一项不存在。", "chron @v297_new @v298_sons", "two_princes", [yi, xizong]),
        ("名字为何可见侃与偘", "《旧唐书》宗室传作侃，《新唐书》宗室传的异体可见偘；两书所列咸通六年封郢可以互证。个人名、王号和后来的封爵须分层识读。今将李侃作为检索识别的姓名，同时把古籍可能出现的另一写法保留给读者对照。", "@v298_sons @v298_sons_old @v297_new", "two_princes", [yi, xizong]),
        ("排行和受封顺序出自哪些材料", "《唐会要》的诸王封爵条将后来封威王者列为懿宗第四子，三位更早同封的魏、凉、蜀王依次在前。新纪另记僖宗为第五子。机构性文书中偶有异写，可按郢、威二号互核。这个排行用于宗室关系，不能当作他在家族中政治权力的排序。", "@v298_prince_order @v298_sons @v297_new", "two_princes @v298_three_princes", ["t_liyi_wei", "t_liting_liang", "t_liji_shu", xizong]),
        ("何时换用威王封号", "新纪于咸通十年三月列李侃徙封威王，宗室传写同一年的变更。旧书宗室传写作咸王，与新书所载王号有差，现以新纪及新传所写威王呈现。初封和徙封相隔数年，不能看到威王称呼就改写六年初封的名称。", "@v297_new @v298_sons @v298_sons_old", "two_princes", [yi, xizong]),
        ("为什么他和僖宗是同父兄弟", "两人都是懿宗皇子。惠安王皇后是僖宗生母，这一点见本纪与后妃资料；李侃的生母在这里所据宗室传中失载。已知的父系足以确认兄弟关系。生母为何人、实际在何地生活，不能由僖宗一人的材料类推给李侃。", "@v297_new @v298_sons", "two_princes", [yi, xizong]),
        ("册立与皇室承统怎样分开", "李侃得郢王时，懿宗尚在世，李儼的普王之封也属于亲王。后来懿宗病重，史书说神策军中尉立普王为太子，再继位为僖宗。父子、同辈之间的亲缘可以从谱中确认，实际承继还须另看军国任命与新帝本纪。", "@v297_new chron @v298_sons", "two_princes", [yi, xizong]),
    ],
}

chapters.update({
    gao: [
        ("从秦州到海门的任命各有来源", "旧本纪咸通五年四月载高骈自秦州经略使领禁军援邕；编年在张茵受命却未进之后写夏侯孜荐高骈领安南。新纪在较早四年二月已列经略招讨使。可先保留各书所记职名和月份，再从实际出海、到峰州与围交趾辨行军步骤。", "chron old compare @v297_new", "gao_yong gao_recommended separate_march", [yi, xia, li]),
        ("邕州与峰州的援兵是不同拨次", "编年写高骈从海门先渡时未得到李维周约定的余部。次年韦仲宰却另率兵到峰州，才使前线人数增多。应先辨援军出发点和报道月份，才能理解他为何一面在南定获粮给军，一面仍要等增援。这也解释海门为何持续出现在军报里。", "chron compare @v298_south", "separate_march nanding_grain wei_reinforcements", [li, wei_support, yi]),
        ("何以先召还又命复镇", "高骈的前方奏报被留在海门，李维周又报告高骈屯峰州未进。朝廷一度遣王晏权接手，令高骈返京，随后读到另一路送达的捷报又撤回前命。编年写高骈交军务给韦仲宰，至海门接到复镇命令，这中间还隔着几次往返。", "chron compare", "intercepted report_arrives", [li, wei_support, yi]),
        ("交趾夺城与设静海军各叫什么", "旧纪回叙咸通六年秋收复，新纪列咸通七年十月高骈克安南。编年又分六月进击、秋冬更换主帅以及十一月置静海军。高骈实际接办了战时都护、夺城、设镇诸事，读这段履历不宜为统一纪年而略去另一部史书的写法。", "old chron @v297_new compare", "retake jinghai", [yi, wei_support, shi]),
        ("大罗时期的地层还保留什么", "编年把筑安南城写在置静海军一段。黄耀街18号发掘见灰砖井、排水沟、木构件和建筑陶，属于前升龙的广义大罗时期。越南遗产保护机构也提醒旧城墙走向多据文献推定。现有遗迹帮助了解城市营建，范围并不能直接定为高骈一人某年的工程。", "chron layer walls unesco", "dala_city", [yi, shi]),
    ],
    yi: [
        ("战地告急何以影响沿途商民", "咸通五年五月诏保留了潭、桂各赐三万贯及馆驿本钱，也明说商船被扣、货物散失。田谷、转运和被差派的家庭都在战争所及范围。编年又记次年以洪州为据点积粮和征募。看不同地区用钱及用船的规定，可免把军费只理解为战场兵员。", "old chron yang", "inn_money shipping_limit xu_recruit hong_grain_plan", [yang, kang, gao]),
        ("两次更换军令如何牵动交趾", "咸通七年朝廷一度依海门上报认为高骈未进，派王晏权更代，获另一批军书后又令高骈复镇。新纪和编年可分别查围城、交接、夺城及建静海军；旧纪另系于咸通六年。有关军讯如何抵达长安，比只记最后一次胜报更能解释这些任命。", "chron old compare @v297_new", "intercepted report_arrives retake jinghai", [gao, li, wei_support]),
        ("太皇太后之丧如何牵动礼程与朝觐", "祖母郑氏在咸通六年岁末去世，次年正月停元会，五月葬景陵旁园。四月懿宗回复寿安公主的请觐表，说明还要待园寝、祔庙礼完成。成德留后任命的时间由几道诏敕另定，宫廷丧仪与地方上表在同一年相互交错。", "old chron zheng marriage", "dowager_death mourning_court shouan_petition dowager_burial", [dowager, princess, ren]),
    ],
    dowager: [
        ("十二月病逝与次年丧仪", "咸通六年十二月郑氏去世。旧纪写次年因太皇太后之丧暂缓元会；寿安公主四月请觐，皇帝也以园寝将至、等礼成再允来答。宫中丧礼由此在朝会和地方朝觐的记载里留下两种后续影响。", "old chron zheng", "dowager_death mourning_court shouan_petition", [yi, princess]),
        ("景陵旁园如何与别庙对应", "新唐书后妃传记郑氏谥孝明，葬景陵旁园。编年把葬期系在咸通七年五月，另记神主入别庙。园寝的位置、大殿祭祀和神主祔入之处各有专用词义，尤其不能把郑氏的礼遇与上年懿安郭氏配享宪宗室合为一事。", "chron old zheng", "dowager_burial guo_temple", [yi, guo]),
    ],
    he: [
        ("为什么卒月与接任要分开", "编年咸通七年六月载何弘敬去世，并写军中立其子何全皞。现代学者引墓志等材料另把他的死亡系于三月。七月以何全皞为魏博留后，次年授节另有记载。分开读可保留去世日期的异说，也能核实权力移交经历了什么程序。", "chron he he_date", "he_handoff", [yi, quant]),
    ],
    liu: [
        ("成都释放南诏来使发生了什么", "《资治通鉴》述董成使团要求与西川节度使李福行对等礼节，争执后被拘。刘潼接任后将其释放，奏请遣还。朝廷另召董成等入京接见。作出扣留决定、保护使者和最后主持会面的是不同的人。", "chron @v298_south", "liu_envoy stop_attacks", [shi, yi]),
    ],
    xizong: [
        ("普王李儼在咸通六年获得王号", "编年七月记李儼封普王、李侃封郢王。新唐书僖宗纪确认李儼是懿宗第五子，母惠安王皇后，少年时先有普王号，后来才立为皇太子、改名儇并即位。知道他早年的王号，才能接读懿宗诸子和后来的皇位承接。", "chron @v297_new @v298_sons", "two_princes", [yi, prince]),
    ],
})
article_titles = {
    yang: "杨收怎样在江西筹兵粮",
    li: "海门监军李维周如何影响交趾军令",
    wei_support: "韦仲宰在交趾军前接过哪些事务",
    ren: "王景崇怎样从成德留后获得旄节",
    princess: "寿安公主为何为孙辈接任上表",
    king: "王绍懿为何将成德交给侄儿",
    quant: "何全皞怎样接办魏博军",
    prince: "李侃从郢王到威王",
}
for pid, sections in chapters.items():
    if pid in article_titles:
        article = put("articles", pid, title=article_titles[pid], dek=tables["people"][pid]["summary"], sections=[], sources=[])
    else:
        article = tables["articles"][pid]
    prefix = f"{pid}_v299_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    additions = [
        dict(id=f"{prefix}{index}", title=heading, text=body, kind="史实与解读", people=people,
             events=keys(events), sources=keys(refs))
        for index, (heading, body, refs, events, people) in enumerate(sections, 1)
    ]
    if pid == yi:
        article["sections"][7:7] = additions
    elif pid == gao:
        article["sections"][1:1] = additions
    elif pid == xizong:
        article["sections"][0:0] = additions
    else:
        article["sections"].extend(additions)
    extend(article, "sources", (ref for row in additions for ref in row["sources"]))
    extend(tables["people"][pid], "sources", article["sources"])

for child, parent, order, refs in [
    (prince, yi, 4, "@v298_sons @v298_prince_order @v297_new"),
    (xizong, yi, 5, "@v43t_jts19b @v297_new"),
    (king, princess, None, "old chengde marriage"),
    (quant, he, None, "chron he"),
]:
    person = tables["people"][child]
    if order is not None:
        person["birthOrder"] = order
        extend(person, "sources", keys(refs))
    kind = "mother" if parent == princess else "father"
    links = data["familyLinks"]
    existing = next((row for row in links if row["from"] == child and row["to"] == parent and row["kind"] == kind), None)
    if existing is None:
        existing = {"from": child, "to": parent, "kind": kind, "note": "亲缘见纪传及相关文书。", "sources": []}
        links.append(existing)
    extend(existing, "sources", keys(refs))

roles = [
    (yi, yang, "提议在江西置军、备粮的宰相", "杨收议置镇南军时在位的皇帝", "洪州置军见咸通六年五月。", "chron yang"),
    (yi, li, "负责海门军务与奏报的监军", "接到海门军报后曾改派主帅的皇帝", "扣报及复镇事以编年为据。", "chron compare"),
    (yi, wei_support, "从峰州增援高骈军的监陈敕使", "派员增援安南时在位的皇帝", "围城期间又一度接办军务。", "chron @v298_south"),
    (yi, ren, "由留后升成德节度使的王景崇", "正式批准其领成德的皇帝", "编年十二月载正式任命。", "chron old"),
    (yi, princess, "为孙辈接任成德请觐的寿安公主", "答复寿安公主请觐的皇帝", "四月答诏与太后园寝礼相连。", "old marriage"),
    (yi, king, "去世前交办成德军政的王绍懿", "王绍懿去世时在位的皇帝", "旧纪载赠司徒。", "chron old"),
    (yi, quant, "在位时受命为魏博留后的何全皞", "先授留后、后来正式授节的皇帝", "地方推举与节度任命相隔数月。", "chron he"),
    (yi, he, "在位时期任魏博节度使的何弘敬", "何弘敬晚年任职时在位的皇帝", "卒月异记见墓志相关考订。", "chron he he_date"),
    (yi, liu, "奉命从西川向南诏传达和意的刘潼", "派遣刘潼传达停攻条件的皇帝", "先有释放使者，随后另有保疆诏。", "chron @v298_south"),
    (yi, dowager, "懿宗的祖母孝明郑皇后", "为郑氏举行太皇太后丧仪的孙辈皇帝", "宣宗是郑氏所生，懿宗是宣宗之子。", "zheng old chron"),
    (gao, li, "留守海门并经手军情的监军", "先行渡进并曾被召还的主将", "援军、奏报及主帅更换见编年。", "chron compare"),
    (gao, wei_support, "增援峰州并临时领围城军务的同僚", "获其渡海援兵、召归时托付军务的主将", "围城与克城是两个时点。", "chron @v298_south"),
    (ren, king, "曾在成德代兄接任的叔父", "病重时交付军政的侄儿", "前任王绍鼎为景崇之父，也是绍懿兄长。", "chron chengde old"),
    (ren, princess, "曾为其上表请觐的祖母", "受命接任成德的孙儿", "答诏见咸通七年四月。", "old marriage"),
]
period = "咸通五至七年"
pairs = {(a, b) for a, b, *_ in roles}
data["associations"] = [
    row for row in data["associations"] if row["period"] != period or (row["from"], row["to"]) not in pairs
]
for a, b, role, inverse, note, refs in roles:
    data["associations"].append({"from": a, "to": b, "role": role, "inverse": inverse,
                                 "note": note, "period": period, "sources": keys(refs)})

context = tables["reignContexts"][yi]
extend(context, "people", [yang, li, wei_support, ren, princess, king, quant, he, liu, dowager])
extend(context, "sources", keys("chron old compare yang chengde zheng"))
for target, related in [
    ("v51t_annam_recovery", ["haimen", "reports", "dala"]),
    ("v298_merchant_ships", ["relief"]),
    ("v298_sea_grain", ["relief", "hongzhou"]),
    ("v43t_pangxun", ["relief"]),
    ("v298_haimen_restore", ["haimen"]),
]:
    extend(tables["events"][target], "objects", (key("obj_" + item) for item in related))

tang = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section_id = "tang-xiantong-reconstruction"
tang["sections"] = [section for section in tang["sections"] if section["id"] != section_id]
for section in tang["sections"]:
    if section["id"] == "tang-dazhong-xiantong":
        section["readings"] = ["v297_obj_succession", "v297_obj_relief"]
    elif section["id"] == "tang-xiantong-networks":
        section["readings"] = ["v298_obj_liang", "v298_obj_routes"]

macro_sources = keys("chron old compare yang layer walls unesco chengde marriage")
tang["sections"].append(dict(
    id=section_id, title="从海门进军到大罗营建",
    text="咸通五年，军粮和戍卒的征调已牵动岭南馆驿、淮南两浙商船及徐泗兵士。朝廷给沿途驿站设本钱、限制额外扣船，并在次年于洪州置镇南军。备粮的地方、造船和装船的地点、受粮的军镇并不相同，连在一起才能看出南北如何供给前线。\n\n高骈从海门出兵，先有后援中断，继而得到韦仲宰带兵会合。七年军书在海门滞留，朝廷一度更换主帅，收到另路捷报后才改命。新纪写十月克交趾，编年随后写十一月置静海军并修城。越南黄耀街的砖瓦、水井与排水设施属于前升龙的考古叠层，早于十一世纪李朝皇城。\n\n同年，成德和魏博更换节度使。寿安公主上表、地方军人推领、京师先授留后再正式任命，留下与边地军报不同的一组证据。",
    sources=macro_sources,
    readings=keys("obj_reports obj_dala obj_chengde"),
))
extend(tang, "sources", macro_sources)
data["version"] = 273
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
