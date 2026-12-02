#!/usr/bin/env python3
"""Extend the final Zhenguan years through the accession of Li Zhi."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (199, 200)

tai, zhi, fang = "t_taizong", "t_gaozong", "t_fangxuanling"
wuji, ji, dao = "t_zhangsunwuji", "t_lishiji", "t_lidaozong"
she, tum, ma, xu = "t_ashinasheer", "t_tumidu", "t_mazhou", "t_xuanzang"
yinan, empress, yeon = "t_yinan", "t_changsun_empress", "t_yeongaesomun"
pagoda = "v226_obj_wild_goose_pagoda"
evidence_ids = dict(t198="v225_t198", annals="v43t_jts3", reign="v43t_jts4",
                    yinan="v224_yinan", samguk="v225_samguk", life="v43t_cien6")

def unique(values):
    return list(dict.fromkeys(values))

def index(key, id_key="id"):
    return {row[id_key]: row for row in data[key]}

def save(key, indexed, identifier, **fields):
    if identifier not in indexed:
        id_key = "person" if key == "articles" else "id"
        indexed[identifier] = {id_key: identifier}
        data[key].append(indexed[identifier])
    indexed[identifier].update(fields)

sources = index("sources")
for key, title, url, note in [
    ("t199", "《资治通鉴》卷一百九十九·唐纪十五", "https://zh.wikisource.org/wiki/資治通鑑/卷199", "载贞观末年剑南船役、龟兹战事、慈恩寺营建及太宗、高宗交接。"),
    ("she", "《旧唐书》卷一百零九·阿史那社尔传", "https://zh.wikisource.org/zh-hans/舊唐書/卷109", "记东突厥出身、归唐、参加高昌和龟兹战事与陪葬。具体出师年次用编年与本纪互校。"),
    ("uyghur", "《旧唐书》卷一百九十五·回纥传", "https://zh.wikisource.org/wiki/舊唐書/卷195", "载吐迷度与诸部击薛延陀、瀚海都督任命及死后由婆闰继任。"),
    ("ma", "《旧唐书》卷七十四·马周传", "https://zh.wikisource.org/zh-hant/舊唐書/卷74#馬周", "保存常何代奏经过及马周有关官吏、役使与朝政的奏议。"),
    ("cien7", "《大唐大慈恩寺三藏法师传》卷七", "https://zh.wikisource.org/wiki/大唐大慈恩寺三藏法師傳/卷07", "载李治为纪念生母营建新寺及玄奘入慈恩寺的经过。"),
    ("cien_site", "长安—天山廊道遗产展示｜大慈恩寺与大雁塔", "https://www.silkroadshow.cn/relics_15_show.html", "介绍慈恩寺和大雁塔的沿革，区分648年寺与652年塔。"),
    ("unesco", "联合国教科文组织｜长安—天山廊道的路网", "https://whc.unesco.org/en/list/1442/", "大雁塔属于长安—天山廊道跨国系列遗产的组成部分。"),
    ("fang", "《旧唐书》卷六十六·房玄龄传", "https://zh.wikisource.org/wiki/舊唐書/卷66", "记房玄龄留守、临终上表以及去世。"),
]:
    evidence_ids[key] = f"v226_{key}"
    save("sources", sources, evidence_ids[key], title=title, url=url, note=note)

def refs(keys):
    return [evidence_ids[key] for key in keys.split()]

people = index("people")
for pid, name, call, summary, note, evidence in [
    (she, "阿史那社尔", "东突厥出身，入唐封毕国公", "出身东突厥王族，归唐后参加高昌、辽东和龟兹战事。", "阿史那社尔、阿史那思摩与阿史那贺鲁各有不同的履历。", "she t198 t199 annals"),
    (tum, "吐迷度", "回纥首领、瀚海都督", "与仆骨、同罗等部击败薛延陀，受唐授瀚海都督，保有回纥内部的首领地位。", "七世纪中叶的回纥首领，早于八世纪回纥汗国的建立。", "uyghur t198 t199"),
    (ma, "马周", "字宾王，官至中书令", "因替常何草拟奏议被召见，曾任监察御史，太宗晚年辅太子监国并参与朝政。", "奏议是否被采纳，要结合记载的诏令和实施结果核对。", "ma annals t198"),
]:
    save("people", people, pid, name=name, call=call, summary=summary, note=note, era="贞观时期",
         temple="", reign="", parent=None, kind="人物", dynasty="tang", sources=refs(evidence))

rows = [
    ("review", 646, "二十年正月", "政治", "遣孙伏伽等以六条巡察",
     "朝廷命孙伏伽等二十二人分赴各地，以六条察核地方政务。巡察后，有官员被贬黜，也有人到朝廷申诉。",
     "太宗命褚遂良汇总申诉，随后裁决。巡察、地方处分和中央复核有各自的文书与程序。",
     {tai: "派遣巡察使并复核申诉"}, "annals t198"),
    ("collapse", 646, "二十年六月", "军事", "薛延陀多弥可汗败亡",
     "夷男死后，其子拔灼成为多弥可汗。回纥、仆骨、同罗等攻之，唐也下令出兵。拔灼逃亡后被杀，诸部又争相遣使。",
     "回纥等部的进兵与唐廷调军彼此交错。薛延陀余众一度另立咄摩支，随后咄摩支投降，一些部众仍遭攻击和俘掠。",
     {tai: "下令派诸军进兵", tum: "领回纥与诸部攻拔灼", dao: "受命招抚", she: "与李道宗受命安抚", ji: "随后处理咄摩支及其余众"}, "t198 yinan uyghur"),
    ("lingzhou", 646, "二十年九月", "政治", "铁勒诸部遣使赴灵州",
     "在薛延陀败亡后的议附过程中，唐太宗到灵州。回纥等铁勒诸部使者陆续来会，史书载其请求设置官司，并称太宗为天可汗。",
     "使节辞令保存了当时双方公开表达的关系。具体府州、官职和驿传后来另有安排，不能仅从一个称号推知各部的治理方式。",
     {tai: "赴灵州与各部交涉", tum: "其部参与交涉，岁末首领入朝"}, "annals t198 uyghur"),
    ("delegate", 646, "二十年十一月", "政治", "太子受命处理多数政务",
     "太宗自灵州返回，因病欲休养，诏祭祀、兵马、高级官员任免和死刑等事项仍须奏闻，其余事务由太子处分。",
     "645年的定州监国和这次在京分掌有不同情境。诏书列出保留事项，李治此时仍是太子。",
     {tai: "下诏划分奏报与处分事项", zhi: "以太子身份处理政务"}, "t198 reign"),
    ("prefectures", 647, "二十一年正月", "政治", "铁勒诸部设六府七州",
     "唐廷以回纥为瀚海府、仆骨为金微府等，按部设六都督府和七州，用原部首领为都督、刺史。诸部另议开设驿传。",
     "当地首领保有部众关系，又领唐朝官号。州府名称见于诏书，不能据此理解为各处都照内地州县编户、征税。",
     {tai: "授各部首领府州官号", tum: "领回纥所设瀚海府"}, "t198 annals uyghur"),
    ("yanran", 647, "二十一年四月", "政治", "燕然都护府统辖新设府州",
     "唐廷设置燕然都护府，任李素立为都护，统辖瀚海等六府、皋兰等七州。",
     "正月设置诸府州，四月设上一级都护府。燕然都护府与多滥葛所领燕然府名称近似，职掌和层级有别。",
     {tai: "命李素立任燕然都护", tum: "继续领瀚海都督府"}, "t198 uyghur"),
    ("raids", 647, "二十一年三月", "军事", "李世勣、牛进达分路再出",
     "安市未克班师后，朝廷决定改派较小部队。牛进达从莱州出海，李世勣由营州方向进兵。朝议试图借反复出兵扰乱对方耕作与城守。",
     "这次分路出兵与645年太宗亲征分属两轮。朝议中对作物、旱情和守堡的判断，表明耕作与粮食已被纳入用兵计划。",
     {tai: "采纳分批派军的主张", ji: "领辽东道陆军"}, "t198 samguk"),
    ("resettle", 647, "二十一年六月", "社会", "诏访求并赎还被掠人口",
     "朝廷命使者赴燕然等地，同新授都督联系，查访隋末被掠未归者，以财物赎回，给粮送还本贯。受薛延陀掠取的室韦、乌罗护、靺鞨等部人也在赎还之列。",
     "府州与首领新近受命，诏令利用这一联系办理跨境归还。诏文能确认查访对象和程序，实际返回的人数仍待其他资料。",
     {tai: "命使者与各部都督查访赎还"}, "t198"),
    ("shipyard", 647, "二十一年秋", "经济", "发江南十二州工人造大船",
     "朝廷命宋州刺史王波利等调发江南十二州工人，为对高句丽用兵准备船只。",
     "前线仍在东北，造船差役已经及于江南。次年又命在剑南伐木造船，征调地点和执行阶段可以分开查证。",
     {tai: "下敕调发工人"}, "t198 t199"),
    ("ma_death", 648, "二十二年正月", "政治", "中书令马周去世",
     "马周自常何代奏获任用，后任中书令。他曾留定州辅太子，贞观二十二年正月去世。",
     "他的奏议涉及地方官考任、营造与赋役。史传所存奏议可用来了解朝廷面对的选择，施行范围须另查。",
     {tai: "在位时任用马周", ma: "以中书令身份卒于任内"}, "annals ma"),
    ("fang_memorial", 648, "二十二年七月", "政治", "房玄龄临终上表劝停东征",
     "房玄龄病重时上表，劝太宗停止征募和远征，指出士卒死伤、舟船耗费与征讨目标都应纳入权衡。史书随后记其去世。",
     "房玄龄提出停战主张后，朝廷仍继续筹造船只。停辽东之役见于649年政权交接时的记载。",
     {tai: "收到劝停东征的奏表", fang: "病中上表反对继续用兵"}, "t199 annals fang"),
    ("ship_levy", 648, "二十二年九月", "社会", "剑南造船徭役波及沿线居民",
     "朝廷先命在剑南伐木造船。征发加重后，一些居民请求出钱雇潭州工人替代，州县仍催征。《通鉴》记有居民变卖田宅和粮价上涨。",
     "朝廷遣长孙知人查问，后命潭州造船费用改由官给。伐木、拖运与船工所需钱物并存，减去一项费用也不能抹去此前损失。",
     {tai: "遣官查问并命官给船庸"}, "t199 annals"),
    ("tumidu_death", 648, "二十二年十月", "政治", "吐迷度遇害，唐遣使安抚回纥",
     "吐迷度被侄乌纥等袭杀。燕然副都护诱捕乌纥，唐派崔敦礼安抚，后授吐迷度之子婆闰瀚海都督。",
     "这次处置暴露府州安排仍依赖本部的首领继承及各部间的关系。授官与本地继承不是同一程序。",
     {tai: "遣崔敦礼赴回纥安抚", tum: "遇袭身亡"}, "t199 uyghur"),
    ("cien", 648, "二十二年十二月", "文化", "太子为文德皇后营大慈恩寺",
     "李治为纪念生母文德皇后，发令在长安择址营寺。十二月寺成，玄奘转入寺内继续从事译经。",
     "大慈恩寺建成在648年，慈恩寺塔始建于高宗永徽三年（652）。今天所见塔体经历历代改建与修葺。",
     {zhi: "以太子身份为母亲营寺", empress: "受追念的文德皇后", xu: "入寺继续译经"}, "t199 cien7 cien_site"),
    ("kucha", 648, "二十二年闰十二月", "军事", "阿史那社尔攻取龟兹诸城",
     "唐在上年末部署龟兹战事，阿史那社尔率军逼龟兹都城，国王西走；唐军追至拨换城，破城后俘获国王。龟兹臣那利曾纠集兵众反攻，安西都护郭孝恪战死。",
     "都城易手、拨换城失守和都城反攻先后发生。648为唐历所属年，闰十二月可跨到公历次年；俘王后来到长安。",
     {tai: "遣军出征", she: "率军攻龟兹和拨换城"}, "annals t199 she"),
    ("hear", 649, "二十三年三月", "政治", "太子奉命于金液门听政",
     "太宗病中赦天下，继而命太子在金液门听政。",
     "继646年分掌事务后，这次命令让李治进一步处理庶务。他在太宗去世后才正式继位。",
     {tai: "诏太子听政", zhi: "在金液门听政"}, "annals t199 reign"),
    ("death", 649, "二十三年五月", "政治", "太宗在翠微宫去世",
     "太宗病重，在含风殿召长孙无忌、褚遂良托付后事，命起草遗诏。去世后先暂缓公开发丧，太子先返长安。",
     "本纪记遗诏令皇太子继位。《通鉴》在五月宣遗诏、六月朔即位赦天下处都有记载，分别依发丧宣诏和颁布赦令记述交接。",
     {tai: "病中留遗诏", zhi: "据遗诏继承", wuji: "受托辅导并参与交接"}, "annals t199 reign"),
    ("accession", 649, "二十三年六月", "政治", "李治即皇帝位并颁赦",
     "《旧唐书》高宗本纪记贞观二十三年六月初一，太子李治即皇帝位并大赦。诏书也免除部分供军劳役较重地区一年的赋役。",
     "立储在643年，监国、听政都在登位之前。649年停止辽东之役，至次年才改元永徽。",
     {zhi: "承统即位", wuji: "继续参与辅政"}, "reign t199"),
    ("pagoda", 652, None, "文化", "大慈恩寺始建经塔",
     "高宗永徽三年，玄奘主持在大慈恩寺营建佛塔，用以安置从西域、印度带回的经像等。",
     "648年大慈恩寺建成与652年塔初建相隔四年。塔身后来重修，现存外观经过不同时期整修。",
     {zhi: "在位期间营塔", xu: "主持营建经塔"}, "cien_site unesco"),
]

events = index("events")
ids = {}
for key, year, date, category, title, body, impact, roles, evidence in rows:
    eid = ids.setdefault(key, f"v226_{key}")
    label = f"贞观{date}（{year}）" if date else "永徽三年（652）"
    save("events", events, eid, title=title, year=label, sortYear=year, category=category, kind="历史事件",
         body=body, impact=impact, people=list(roles), peopleRoles=roles, sources=refs(evidence))
for key in ("cien", "pagoda"):
    events[ids[key]]["objects"] = [pagoda]
for eid, pid, label in [
    ("v225_regency", ma, "留在定州共掌机务"),
    ("v225_anshi", she, "奉命率骑兵诱敌"),
    ("v223_capture", she, "与侯君集等参与高昌战事"),
]:
    event = events[eid]
    event["people"] = unique(event["people"] + [pid])
    event.setdefault("peopleRoles", {})[pid] = label
    event["sources"] = unique(event["sources"] + refs("ma" if pid == ma else "she t198" if eid == "v225_anshi" else "she"))

objects = index("objects")
save("objects", objects, pagoda, title="大慈恩寺与大雁塔", subtitle="太子建寺与玄奘营塔",
     symbol="building.columns", people=[zhi, xu, empress], dynasties=["tang"],
     body="648年，太子李治为追念母亲文德皇后营建大慈恩寺，玄奘从弘福寺转来继续译经。寺院须容纳僧众、保存经书，也承担宫廷追福活动。\n\n652年，玄奘在寺内营建经塔。塔初建时为五层，后世经历改修。今天所见塔身可帮助认识唐长安寺院所在；现存建筑的构件与外观不能全部回推到初建时。\n\n大雁塔是长安—天山廊道路网的遗产点之一。由归国、译场、营建到后来的保护，史书、僧传和当代遗产资料各有可以核对的记录。",
     note="寺成纪年与塔创修纪年分别见于编年史与遗产资料。", sources=refs("t199 cien7 cien_site unesco"))

chapters = {
    she: [
        ("在东突厥王族中长大", "阿史那社尔是处罗可汗之子，少年时已有统兵经历。东突厥局势改变后，他向西活动，与薛延陀等势力交战，所领部众一度离散，后来来归唐朝。他从原来的王族身份进入唐的军政秩序，受授军职。这个经历和阿史那思摩受唐册立后率部渡河，是不同的两条履历。", "she", "@v43t_eastturk @v224_simo_cross", [tai, "t_ashinasimo"]),
        ("归唐之后参与高昌用兵", "640年侯君集等攻高昌，社尔参与出师。列传特别叙述诸将得财物时，他等待朝廷诏令才接受赏赐。这是史家用来写其军纪的故事，其他材料则能帮助核对攻城、国王投降和后来置州的先后。高昌战事中体现的任职，不宜等同于后来龟兹部署的主将身份。", "she annals", "@v223_capture @v223_anxi", [tai, "t_houjunji"]),
        ("安市城外和漠北分别受命", "《通鉴》记645年在安市附近，社尔领突厥骑兵引诱高句丽援军前进。下一年，朝廷任命他与李道宗招抚薛延陀败亡后的部众，当时回纥、仆骨、同罗等已经参战。两次任命显示唐廷在不同方向使用善率部曲的将领，不能把城外引敌与漠北诸部议处分写在同一场战争中。", "she t198", "@v225_anshi collapse", [tai, dao, tum]),
        ("龟兹都城和拨换城先后失守", "647年末唐廷部署攻龟兹。社尔攻其都城，龟兹王退往拨换城，唐军继而追击。都城交给郭孝恪守备后，那利联合其他武装反攻，郭孝恪在交战中死去。读这段史事要把进兵、守城和俘王分开，攻克一处城并不意味着军队立刻能掌握整个区域。", "she annals t199", "kucha", [tai]),
        ("俘获国王之后仍要处理继承", "编年史记主力攻破诸城后，社尔会见龟兹父老，改立其王的弟弟。被俘的布失毕与那利后来押到长安，又获太宗释放，布失毕受唐官职。该记载留下几种不同处置：地方谁主持政务，在唐的俘虏如何处理，唐朝官爵如何授予。社尔本人后来获准陪葬昭陵，记功方式又属身后礼遇。", "she annals t199", "kucha death", [tai, zhi]),
    ],
    tum: [
        ("和仆骨、同罗一起对抗薛延陀", "吐迷度是回纥首领。薛延陀夷男去世后，拔灼夺位，诸部关系重组。回纥与仆骨、同罗合兵击败拔灼，唐也遣将出兵。史书所写的薛延陀败亡，包含各部主动脱离与军事行动。若只看长安调兵的诏令，便会遗漏回纥首领与邻部已经形成的合力。", "uyghur yinan t198", "collapse", [tai, yinan]),
        ("灵州交涉和岁末入朝有先后", "646年铁勒诸部遣使赴灵州，提出设官和名号等请求。到岁末，《通鉴》又记回纥吐迷度与其他多名首领入朝，各有宴劳。使者先行与部落首领先后出现，对双方约定如何落地很重要。名称相近的诸部也不是同一队人；编年分别记录回纥、仆骨、同罗、拔野古等。", "uyghur annals t198", "lingzhou prefectures", [tai, dao]),
        ("瀚海都督仍是本部首领", "唐廷正月给回纥设置瀚海府，以吐迷度为都督。同时其他部也受不同府州职名。四月再置燕然都护府统摄这些府州。吐迷度既领唐朝任命，又有原先的部落人众与首领权力。史书记他另使用可汗名号，两者并存，不能仅凭唐所授权衔看尽漠北实际权力。", "uyghur t198", "prefectures yanran", [tai]),
        ("经过草原的使者需要驿与供给", "诸部首领提出开设道路，供使者往来，安排马匹和接待，同时议及貂皮输纳。这些文书写的是约定和供给责任，并不证明沿线各驿即日完备。647年另有赎还诏，命使者与各部都督联系，写到给粮送归。", "t198 annals", "lingzhou prefectures resettle", [tai]),
        ("侄辈袭杀后由其子继任", "648年乌纥等袭杀吐迷度，燕然副都护设法捕杀乌纥，唐派崔敦礼安抚回纥。吐迷度之子婆闰后来接任瀚海都督。遇害、按察与继任几项反应说明，唐任其首领为都督以后，地方权力转移仍与亲族和草原其他力量相连。史书记唐以财物和礼仪致祭，是继任以外的另一项处置。七世纪的这段安排也早于后来回纥汗国的形成。", "uyghur t199", "tumidu_death yanran", [tai, she]),
    ],
    ma: [
        ("常何递上的奏议出自马周", "马周字宾王，早年做过地方助教，后来在长安居于中郎将常何家。贞观五年，太宗征求官员意见，常何呈上多条建议。太宗追问之后，常何说草稿是马周所作。马周由此受召并获任。这个故事说明奏稿的执笔者、正式上奏的署名者和后来获任的官员可以不同。", "ma", "@v221_relief review", [tai]),
        ("反对地方官职不经考察而世袭", "马周上疏谈及宗室、勋臣出任地方长官。他主张封爵和给俸禄可以照顾元勋，地方治事仍需看任职者才干。奏疏把爵位待遇、地方行政与继承三件事区分开。后来贞观朝也有世袭刺史的反复讨论，应把这些不同年月的奏议、诏书和撤销文件分别阅读。", "ma", "@v223_hereditary review", [tai, wuji]),
        ("从御史任事到定州辅太子", "他在获召后做过监察御史，晚些时候任中书令。太宗征辽东，太子在定州监国，马周与高士廉、刘洎等负责机务。这里既有太子名义，也有朝臣共同办事，和远征主帅在前线的职掌不同。读官衔还需放回具体任命场合，不能把一人的全部政务都归给单一职位。", "ma annals t198", "@v225_regency delegate", [tai, zhi, "t_gaoshilian"]),
        ("用两份记载看刘洎案中的证言", "辽东还军后，刘洎因被指私议将来辅政而奉诏自尽。《旧唐书》刘洎传称马周所答与刘洎所陈一致，并指褚遂良诬告。《通鉴》记为有人进谗，并未明确说此人是褚遂良。史料的写法不完全一样，宜把可核对的处决结果与对于告发人的具体指认分开。", "ma t198", "@v225_regency review", [tai, zhi]),
        ("四时选官改为集中办理", "《资治通鉴》记马周在贞观十九年兼摄吏部尚书时，认为一年四季都选官增加事务，建议恢复十一月开始、次年三月办毕的做法，太宗同意。官员入选还涉及资格和地方政务需要。这段记载直接说明的是办理时间的调整，不足以说明选官标准也同时改变。", "t198 ma", "@v225_regency review", [tai]),
        ("任中书令期间参与法司之外的朝议", "646年张亮被告，太宗命马周等查问。其后百官议罪，李道裕提出异议，张亮仍被处死。马周主持查问的职责与异议、皇帝最后裁决不是同一回事。648年马周以中书令身份去世，留下的本传既有早年自荐经历，也保存了多类奏议供核对。", "ma annals t198", "@v225_trial ma_death", [tai, "t_zhangliang"]),
    ],
    tai: [
        ("草原诸部先议附，后分别设官", "夷男死后，回纥等与拔灼交战，唐出兵。646年铁勒诸部遣使赴灵州，次年先设六府七州，再置燕然都护府。朝廷以各部现有首领授官，部落关系因此仍然重要。吐迷度遇害后，又有安抚、议定继任等措施。", "annals t198 uyghur t199", "collapse lingzhou prefectures yanran tumidu_death", [tum, she, yinan]),
        ("辽东再征如何影响江南和剑南", "647年改派偏师，又调江南工人造船。648年朝廷选定剑南伐木，民间负担增加，出现要求出钱雇工、官府继续催征的情形。房玄龄病中上表主张停战。把征输与劝谏一起读，便能理解为什么前线之外的州县也是这场远征的承担者。", "t198 t199 fang", "raids shipyard ship_levy fang_memorial", [fang, ji, yeon]),
        ("听政、遗诏和新君即位", "病中太宗命太子李治在金液门听政，后在翠微宫病重，召长孙无忌、褚遂良。遗诏、护送太子先还长安及正式即位赦令，分别处在交接的不同环节。高宗本纪以六月朔书即位，当年仍沿用贞观年号。", "annals reign t199", "hear death accession", [zhi, wuji]),
    ],
    zhi: [
        ("监国之后又分掌朝政", "定州监国后，646年太宗返京休养，诏书列出仍须奏闻的祭祀、任官及司法等事项，将其余庶务交给李治。649年太宗又命他到金液门听政。从几次任事可以看到太子在登位前如何接触朝政，所负职责也因太宗出行、返京和患病而调整。", "annals t198 t199", "@v225_regency delegate hear", [tai, ma]),
        ("在即位前营大慈恩寺", "648年李治仍是太子。他为纪念长孙皇后命人在长安营寺，寺成后玄奘入寺继续译经。652年，在已即位的高宗朝，玄奘主持在寺内造塔。因此寺院和塔虽在同一处，营建时间、起因和具体主持者各有线索。", "t199 cien7 cien_site", "cien pagoda", [empress, xu]),
    ],
    fang: [
        ("病中陈说辽东远征的代价", "太宗亲征时，房玄龄曾留守长安，也曾料理玄奘归来后的接引与译场所需。648年他病重，上表认为不宜再发应募者和战船，并把慎决死刑和将士伤亡相提并论。次年交接时停止辽东之役。这几段经历分别留下政务分工、对外用兵与晚年的劝阻。", "fang t199", "@v43t_xuanzang_return fang_memorial ship_levy accession", [tai, xu, zhi]),
    ],
    xu: [
        ("寺院建成四年后才开始造塔", "玄奘最早在弘福寺译经，随后进长安大慈恩寺。新寺是太子李治为纪念文德皇后而营建，652年玄奘又在寺内主持造塔以安置经像。今天看大雁塔，现存塔历经改修。从文字记载可清楚辨认早期寺院、塔初建和后来形制的先后。", "cien7 cien_site unesco", "cien pagoda", [zhi, empress]),
    ],
}
articles = index("articles", "person")
for pid, sections in chapters.items():
    if pid not in articles:
        save("articles", articles, pid, title=people[pid]["name"], dek=people[pid]["summary"], sections=[], sources=[])
    article = articles[pid]
    article["sections"] = [section for section in article["sections"] if "_v226_" not in section["id"]]
    for number, (title, body, evidence, related, figures) in enumerate(sections, 1):
        event_links = [key[1:] if key.startswith("@") else ids[key] for key in related.split()]
        article["sections"].append(dict(id=f"{pid}_v226_{number}", title=title, text=body, kind="史实与解读",
                                        people=figures, events=event_links, sources=refs(evidence)))
    article["sources"] = unique(article["sources"] + [source for part in article["sections"] for source in part["sources"]])
    people[pid]["sources"] = unique(people[pid]["sources"] + article["sources"])

period = "贞观末年"
relationships = [
    (tai, she, "领军赴辽东与龟兹的唐将", "授其军职并遣其出征的唐帝", "阿史那社尔原出自东突厥王族，后归唐任将。", "she annals"),
    (tai, tum, "受任瀚海都督的回纥首领", "为回纥置瀚海府的唐帝", "薛延陀败亡后，各部经历遣使、议附与府州安排。", "t198 uyghur"),
    (tai, ma, "由常何代奏而获荐的中书令", "召见并任用他的唐帝", "贞观后期任中书令，与同僚辅太子监国。", "ma annals"),
    (zhi, ma, "定州监国期间共掌机务的朝臣", "在定州监国的太子", "645年太宗远征，马周和高士廉等留辅太子。", "ma annals"),
    (tum, yinan, "在其死后发生继承冲突的薛延陀首领", "领回纥参与反抗其继任者的首领", "夷男死后，吐迷度所部与拔灼交战。", "t198 uyghur"),
    (she, dao, "共同奉派往漠北招抚的宗室将领", "共同奉派往漠北招抚的唐将", "646年唐任两人为瀚海安抚大使。", "t198"),
]
pairs = {(origin, target) for origin, target, *_ in relationships}
data["associations"] = [row for row in data["associations"]
                        if not (row["period"] == period and (row["from"], row["to"]) in pairs)]
data["associations"].extend(
    dict(role=role, inverse=inverse, note=note, period=period, sources=refs(evidence),
         **{"from": origin, "to": target})
    for origin, target, role, inverse, note, evidence in relationships
)

for pid, keys, figures, evidence in [
    (tai, [key for key in ids if key not in {"accession", "pagoda"}], [she, tum, ma], "t198 t199 annals"),
    (zhi, ["accession", "pagoda"], [], "reign t199 cien_site"),
]:
    context = next(context for context in data["reignContexts"] if context["person"] == pid)
    context["events"] = unique(context["events"] + [ids[key] for key in keys])
    context["people"] = unique(context["people"] + figures)
    context["sources"] = unique(context["sources"] + refs(evidence))

profile = next(row for row in data["dynastyProfiles"] if row["id"] == "tang")
section = next(section for section in profile["sections"] if section["id"] == "tang-government")
addition = "贞观末年，漠北各部首领受授都督、刺史，仍以原有部众为基础。辽东用兵的造船和征调却远及江南、剑南。读太宗末年的章节，可以对照各部官号怎样设立、运送军粮的人力怎样组织，以及李治怎样从听政走到即位。"
if addition not in section["text"]:
    section["text"] += "\n\n" + addition
section["sources"] = unique(section["sources"] + refs("annals t198 t199 reign"))
profile["sources"] = unique(profile["sources"] + section["sources"])

data["version"] = 200
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
