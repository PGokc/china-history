#!/usr/bin/env python3
"""Connect Taihe 4–5 returnees, relief, court procedure and local government."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (256, 257)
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
    return key[1:] if key.startswith("@") else "v283_" + key

refs = dict(chron="v282_chron", shang="v280_wen", zai="v280_zai", guo="v282_guo",
            yin="v281_yin")
for key,title,url,note in [
    ("wen","《旧唐书》卷十七下·文宗纪","https://zh.wikisource.org/wiki/舊唐書/卷17下","太和四、五年本纪载军镇、赈济、归民、司法与朝议。"),
    ("song","《旧唐书》卷一百六十七·宋申锡传","https://zh.wikisource.org/wiki/舊唐書/卷167#宋申錫","载宋申锡进用、诬告、朝臣要求覆核及后来追复官爵。"),
    ("cui","《旧唐书》卷一百六十五·崔玄亮传","https://zh.wikisource.org/wiki/舊唐書/卷165#崔玄亮","载崔玄亮历任监察官和州刺史，及文宗朝请将宋案交法司。"),
    ("zao","《旧唐书》卷一百六十五·温造传","https://zh.wikisource.org/wiki/舊唐書/卷165#温造","载温造出使河北、任御史以及兴元与河阳任事。"),
    ("yang","《旧唐书》卷一百八十·杨志诚传","https://zh.wikisource.org/wiki/舊唐書/卷180#楊志誠","载杨志诚在卢龙的任职、逐帅及朝廷先授留后再授节度。"),
    ("ya","《旧唐书》卷一百六十九·王涯传","https://zh.wikisource.org/wiki/舊唐書/卷169#王涯","载王涯历任及据旧乐复演、盐铁与铜铁冶任事。"),
    ("wei","李德裕《论维州归降及悉怛谋事状》","https://zh.wikisource.org/wiki/論大和五年八月將故維州城歸降淮詔却執送本蕃就戮人吐蕃城副使悉怛謀狀","《全唐文》收李德裕后来追述。题称八月，编年和本纪系于九月。"),
    ("dey","《旧唐书》卷一百七十四·李德裕传","https://zh.wikisource.org/wiki/舊唐書/卷174","载李德裕任西川及奏议，和编年及本人事状对勘。"),
]:
    refs[key] = eid(key)
    put("sources",refs[key],title=title,url=url,note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wen, shou, niu, jiang, zai, guo, dey, pei, gong, bai, yuan, yin, lu = (
    "t_wenzong","t_wangshoucheng","t_niusengru","t_lijiang","t_lizaiyi","t_guozhao_tang","t_lideyu",
    "t_peidu","t_liugongchuo","t_baijuyi","t_yuanzhen","t_yinyou_tang","t_lusui")
song,cui,zao,yang,ya = "t_songshenxi","t_cuixuanliang","t_wenzao_tang","t_yangzhicheng","t_wangya_tang"
case, xing, returnees, granaries, lul, weizhou, music = [
    eid("obj_"+key) for key in ("song_case","xingyuan","returnees","granaries","lulong","weizhou","music")]
profiles = [
    (song,"宋申锡","翰林出身的宰相，受诬后外贬开州，身后追复",
     "文宗太和四年拜相，次年被诬为谋立漳王。京兆、大理和言官请求外廷复核，宋申锡最终外贬，开成元年追复官爵。",
     "太和五年事分传告、初贬、请求复核与终处分，史书分月不同。",
     "song chron wen","宋申锡案如何从禁中指控走到外贬"),
    (cui,"崔玄亮","散骑常侍，率同僚请把宋申锡案转交法司",
     "曾任御史和州刺史，文宗朝入为谏议大夫、散骑常侍。宋申锡遭诬，崔玄亮与同僚请求由外廷覆核。",
     "史书所载是请求移审，不能由此断定交法司重新审结。",
     "cui song wen chron","崔玄亮为什么主张把案件交给法司"),
    (zao,"温造","历任御史、兴元节帅和东都留守",
     "曾奉使河北、出守朗州及任御史。李绛在兴元军变中遇害后，温造受命出镇，处置军变余事。离兴元后又在河阳理渠。",
     "兴元军变、接任后的处置及官方处分各有文书。",
     "zao chron wen","温造怎样由御史任事走到接管兴元"),
    (yang,"杨志诚","卢龙军中逐李载义后领留后，随后获朝廷授节",
     "太和五年初在幽州军变中接掌军务。朝廷随后命他为留后，四月授卢龙节度，李载义同时另获山南西道任命。",
     "军变发生、唐廷确认暂领和正式授职分见不同时间。",
     "yang zai chron wen","杨志诚怎样掌卢龙，李载义又如何离镇"),
    (ya,"王涯","先后任翰林、宰相与盐铁使，曾参与复演旧乐",
     "历任翰林、方镇及财计官。文宗朝曾按旧工所传整理乐舞，王播死后接领盐铁，又请调整部分州的冶税归属。",
     "史传所载云韶乐与本纪新乐演奏可以互参，题名和记日各有来源。",
     "ya wen","王涯如何在太常乐事与盐铁转运任事"),
]
for pid,name,call,summary,note,keys,title in profiles:
    put("people",pid,name=name,call=call,summary=summary,note=note,parent=None,dynasty="tang",
        era="中晚唐",kind="人物",temple="",reign="",sources=evidence(keys))
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (case,"宋申锡案与法司复核之请","先有禁中指控，后来为什么有多名朝臣要求外廷覆核",[song,cui,wen,shou,niu],
     "指控怎样到皇帝面前\n\n史书记郑注构陷宋申锡与漳王，神策军虞候豆卢著告发，中尉王守澄奏入。召见宰相时名单没有宋申锡，相关人员在禁中受讯。告状所称的谋反与史书归为诬构，分别是指控内容和记载者判断。\n\n崔玄亮等人要求什么\n\n京兆尹崔琯、大理卿王正雅以及崔玄亮等言官，请将案件交外廷法司复核。并非只有一人发言，也没有证据表明请求落实为完整外廷重审。编年还记牛僧孺在复议时质疑谋反之说。\n\n结果怎样分阶段看\n\n宋申锡先罢相为右庶子，后贬开州司马，漳王降巢县公。本纪将处置并在二月，编年将后段系在三月。宋申锡死于贬所，开成元年才获追复。",
     "并读《旧唐书》文宗纪、宋申锡传、崔玄亮传和《资治通鉴》。","wen song cui chron"),
    (xing,"兴元募兵、撤遣与军变","南诏已退，援兵为什么在回镇后仍成为问题",[jiang,zao,wen],
     "为何临时募兵\n\n南诏进成都时，山南西道也被调发援兵。编年记李绛在兴元募千人，未及抵达蜀川，南诏已退。临时增募与军镇原定员额有别。\n\n撤遣以后发生什么\n\n朝廷命遣散新募兵。编年记李绛告知诏旨、给廪麦，监军杨叔元又以给付少激起不满。随后军变，李绛和僚属遇害。杨叔元上报的理由与朝臣后来申说不相同。\n\n接任与问责\n\n朝廷另任温造接管兴元。官书载他对新募军士大规模处置，杨叔元被流康州。各种死伤人数以奏报和编年所载为限，不能把全体新募军士都认作同一责任。",
     "据《资治通鉴》及《旧唐书》文宗纪、温造传。","chron wen zao"),
    (returnees,"李德裕奏报南诏放还蜀人","从西川遭掳到部分居民、工匠和僧道归来",[dey,guo,wen],
     "事起于何时\n\n太和三年冬南诏进入成都外郭，撤退时掳走居民与工匠。郭钊与南诏接触并报告退兵。太和四年郭钊以病求代，李德裕接任西川。\n\n怎样知道有人回来了\n\n太和五年五月李德裕奏报，通过遣使交涉，南诏放还原被掳者约四千人。本纪明确提到百姓、工匠和僧道，编年也记归来的人数。\n\n约四千指什么\n\n这是此次奏报所称返回人数。没有前后同口径的名单，无法以此推算全部被掳者有多少已归、多少未归，也不能确定每人回到的原居地。",
     "据《旧唐书》文宗纪和郭钊传、《资治通鉴》两年相关记事。","wen chron guo dey"),
    (granaries,"太和四、五年的赈粮、和籴与义仓","遇到旱涝，直接发粮、购粮和借粮各是什么办法",[wen,yin],
     "太原如何用粟赈饥\n\n太和四年七月，本纪记太原饥，发粟三万石。次年正月太原又因旱赈粟十万石。两次分属不同年日，不能只从数额增长推断灾情变化多少。\n\n绫绢怎样变为粮食\n\n太和四年八月，朝廷拨内库绫绢给户部用于和籴，即由官府组织购粮。这条给出拨付物资和用途，未列成交粮价。九月舒州水灾则下诏从义仓贷给，是不同办法。\n\n还有哪些地方见于本纪\n\n太和五年东川奏梓州遭水涨损屋，次月朝廷遣使宣抚赈给两川。年末多道因水害请蠲秋租，奏请与是否获准各有证据。",
     "以《旧唐书》文宗纪逐条核对地域、月份以及动词。","wen"),
    (lul,"卢龙逐帅后，留后与节度怎样交替","杨志诚在幽州获得军中支持，朝廷如何分别安排两人",[yang,zai,niu,wen],
     "正月先变的是幽州军府\n\n李载义在卢龙被部将杨志诚逐出，先往易州。官书将军中推举和朝廷命令分记，《旧唐书》杨志诚传还记由嘉王遥领、杨志诚留后的安排。\n\n朝廷还怎样安排李载义\n\n李载义入朝后仍得太保、同平章事等官称，文宗另予优礼。魏博此前也有军中暂领后获命的情况，具体安排随人随镇而异。\n\n四月再授节度\n\n朝廷命杨志诚为卢龙节度，同时让李载义去山南西道接温造。由暂领到正式任命和旧帅另有任使，是同一轮调度的两面。",
     "据《旧唐书》文宗纪、李载义及杨志诚传，并读《资治通鉴》。","wen chron yang zai"),
    (weizhou,"维州请降、退城与交还悉怛谋","李德裕与牛僧孺的意见各依据什么，谁承担了后果",[dey,niu,wen],
     "请降和进驻的时间\n\n吐蕃维州副使悉怛谋请降，李德裕遣人接管州城并报朝廷。其后来奏状题称八月，文宗纪和编年系在九月，按来源保留不同记法。\n\n朝臣在争论什么\n\n李德裕看重维州的边地地位。牛僧孺从唐蕃此前和好及关中所受压力出发，主张放弃接收。朝廷最终命退还州城，并将悉怛谋及随来者交还。\n\n决定对降人有什么影响\n\n史书记降人被吐蕃处死。李德裕后来追论此事，认为此举有负降人并妨碍后来归附，奏状保存当事者的意见。朝廷当时命令、降人遭遇和后来追论应顺序阅读。",
     "据文宗纪、编年和《全唐文》所载李德裕奏状。","wen chron wei dey"),
    (music,"云韶乐怎样从旧工传到会昌殿","太常官访乐工、教乐童，再把乐曲呈给皇帝",[wen,ya],
     "为什么要询问旧工\n\n《旧唐书》王涯传载文宗欲听古乐，命王涯访问旧乐工，取开元时雅乐，由学艺乐童演奏，称为云韶乐。\n\n从排演到宫中演奏\n\n本传列王涯及太常、少府经办官，同乐工到梨园亭呈献，后来于会昌殿演奏。文宗纪太和四年八月也记会昌殿奏新乐。\n\n能从文字听见哪些细节\n\n文献让人辨认哪些机关与人员参与，也能认识所谓复古乐曾经过择取、传习和演奏过程。乐谱和演奏细节未随这两条记载保存。",
     "据《旧唐书》文宗纪、王涯传。","wen ya"),
]
for oid,title,subtitle,people,body,note,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note=note,sources=evidence(keys))


def event(key,year,month,category,title,body,impact,roles=None,keys="wen chron",objects=()):
    roles = roles or {wen:"在位时所记"}
    phase = "四" if year == 830 else "五"
    civil = f"{year}—{year+1}" if month.endswith("十二月") else str(year)
    put("events",eid(key),year=f"太和{phase}年{month}（{civil}）",sortYear=year,kind="历史事件",category=category,
        title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,sources=evidence(keys),objects=list(objects))
    extend(tables["reignContexts"][wen],"events",[eid(key)])

event("niu_in",830,"正月","政治","牛僧孺自武昌入朝，再任宰相",
      "牛僧孺从武昌军来朝，经李宗闵推荐，获授兵部尚书、同平章事。",
      "这次入相与他在敬宗时出领武昌相接；次年的卢龙和维州争议发生在此次任内。",
      {wen:"任命牛僧孺入相",niu:"由武昌入朝受任"},objects=[lul,weizhou])
event("ya_salt",830,"正月","经济","王播卒，王涯继领盐铁转运",
      "本纪记盐铁转运使王播去世，随后命王涯承接盐铁转运。",
      "是财计使职交代。王涯后来另提若干州铜铁冶的税额问题。",
      {wen:"命王涯接领使职",ya:"接领盐铁转运","t_wangbo":"卒于任上"},"wen ya")
event("lu_king",830,"正月","政治","文宗封长子李永为鲁王",
      "文宗纪记封长男永为鲁王，另记其母王氏为昭仪。",
      "鲁王是此时封爵；李永立为太子另在太和六年。",None,"wen chron")
event("xing_release",830,"二月","军事","援蜀新募兵回兴元后奉诏撤遣",
      "援兵尚未到蜀，南诏已经退去。编年记李绛谕知撤遣之命，并给新募者廪麦。",
      "发援兵、新募军士归镇及撤销临时员额是连续的三个环节。",
      {wen:"下诏撤额",jiang:"向新募军士传达并给付"},"chron",[xing,returnees])
event("xing_mutiny",830,"二月","军事","兴元军变，李绛和僚属遇害",
      "军中不满撤遣及给付，随后发生变乱。节度使李绛和观察判官薛齐、推官赵存约等遇害。",
      "监军的上报与朝官后来陈述需分开阅读，不据单一奏报认定责任。",
      {wen:"在位时收到兴元奏报",jiang:"任节帅时遇害"},"wen chron zao",[xing])
event("zao_appointed",830,"二月","政治","朝廷任温造接管兴元军府",
      "李绛遇害后，朝廷任温造为山南西道节度使。",
      "授任发生在二月，接管后的处置另见三月。",
      {wen:"命温造接任",zao:"受任山南西道"},"chron wen zao",[xing])
event("xing_aftermath",830,"三月","政治","温造奏报兴元处置，监军杨叔元流康州",
      "温造到镇后处置大批新募军士。官书又记朝廷将监军杨叔元流康州。",
      "列传、编年和奏报的人数详略不同。不能把被处置的所有新募军士都认定为同一责任。",
      {wen:"下诏流杨叔元",zao:"处置并奏报"},"wen chron zao",[xing])
event("river_trade",830,"三月起","经济","柳公绰领河东期间接待回鹘市马使",
      "编年在柳公绰出领河东后记回鹘使李畅以马互市，河东方面接待并约束来使队伍。",
      "该条连同出镇叙写，未另给到境日期。史书所称马数不宜径作成交账册。",
      {wen:"时任柳公绰为河东节帅",gong:"在河东接待互市使"},"chron")
event("shatuo",830,"春后","军事","柳公绰请任朱邪执宜守代北",
      "柳公绰奏以沙陀首领朱邪执宜担任阴山都督、代北行营招抚使，居云、朔边地。",
      "这是唐朝给地方首领的官职和防务安排。修复废府另见编年叙事。",
      {wen:"在位时见河东奏请",gong:"提议任朱邪执宜"},"chron")
event("xi_chief",830,"四月","军事","李载义击退犯幽州的奚兵，送茹羯入朝",
      "《资治通鉴》记奚寇幽州，李载义击败并获茹羯，本纪后来记茹羯受官。",
      "李载义本传概记抗契丹并获名王；奚王茹羯称谓据本纪及编年。",
      {wen:"朝廷受报",zai:"出兵应对幽州边事"},"chron wen zai",[lul])
event("silk_reduced",830,"五月","经济","度支奉诏减少西川岁造绫罗锦",
      "本纪载诏在旧岁造额内核减西川绫罗锦，列出旧额与减额。",
      "可见定额调整。旧额、减额和实际已织造数量有别。",
      {wen:"下诏减少岁造定额"},"wen",[eid("@v282_obj_silk")])
event("prisons",830,"六月","政治","朝廷要求监察官纠举诸司久系不决",
      "本纪六月敕尚书左右丞和监察御史纠举诸司刑狱积滞。此前五月旱，另有疏理系囚。",
      "分别属于监察积案和遇灾疏囚，不宜一律理解为释放。",
      {wen:"令纠举积案"},"wen",[case])
event("song_in",830,"七月","政治","宋申锡由尚书丞入相",
      "文宗以宋申锡为同平章事。列传和编年把任用与文宗不满内官掌权相联系。",
      "入相任命有本纪可核，私下询问的具体内容来自史家记述。",
      {wen:"授同平章事",song:"由尚书丞入相"},"wen song chron",[case])
event("taiyuan_grain",830,"七月","社会","太原饥，官府发粟三万石赈济",
      "文宗纪记录太原饥荒，赈粟三万石。",
      "记载是此次赈粮数。太和五年正月另有太原赈粟，不能把两次合写成一诏。",
      {wen:"在位时命赈太原"},"wen",[granaries])
event("fuzhou_flood",830,"八月","社会","鄜州水灾，本纪记居民家户溺没",
      "文宗纪载鄜州发生水灾，并记受害居民家户。",
      "史书以家数报告受害情形，不能直接换算死亡人数。",
      {wen:"在位时鄜州受水灾"},"wen",[granaries])
event("textile_buy",830,"八月","经济","朝廷拨内库绫绢给户部和籴",
      "文宗纪记从内库拨绫绢三十万匹给户部用于和籴，即官府组织购粮。",
      "拨的是织物，最终买到多少粮仍需不同账册。",
      {wen:"拨给户部用于购粮"},"wen",[granaries])
event("yunshao",830,"八月","文化","会昌殿奏新乐，王涯传另记云韶乐的排演",
      "文宗纪八月记会昌殿奏新乐。王涯本传把访旧工、择开元雅乐与会昌殿演奏联系起来。",
      "可对读演奏日期和排演过程。新乐名目据本传补读。",
      {wen:"在会昌殿听演奏",ya:"在本传记述中经办乐事"},"wen ya",[music])
event("shu_granary",830,"九月","社会","舒州三县发水，朝廷诏以义仓赈贷",
      "太湖、宿松、望江等县水灾，朝廷令从义仓贷给。",
      "本纪明记赈贷，与直接发粟、以绫绢购粮是不同办法。",
      {wen:"命以义仓赈贷"},"wen",[granaries])
event("ya_metal",830,"九月","经济","王涯请重新厘定部分州铜铁冶税",
      "王涯传记其仍主盐铁，提出以建中旧例处理兖、郓、淄、青、濮等州旧有铜铁冶税额。",
      "从奏准可以确认归属和定额的处理方向，不能由此推定每个矿冶的产量。",
      {wen:"准奏厘定冶税",ya:"以盐铁使提出"},"ya wen")
event("deyu_shu",830,"十月","政治","郭钊因病求代，李德裕任西川节度使",
      "李德裕由义成赴西川，郭钊改入为太常卿。",
      "这是南诏撤军后的任免。此前郭钊与南诏交涉，归民在李德裕接任之后另有奏报。",
      {wen:"调李德裕赴西川",dey:"从义成出任",guo:"因病求替"},"wen chron guo dey",[returnees,weizhou])
event("border_tower",830,"冬","军事","李德裕到西川后建筹边楼，访查边地",
      "编年记李德裕到任后绘蜀地形，向熟悉边事者询问山川、政区与往来情形。",
      "是接任后了解防务的记录，和以后维州是否接收的朝议分开。",
      {wen:"在位时西川战后治理",dey:"在西川访查边境"},"chron dey",[returnees,weizhou])
event("deyu_jing",830,"十二月","政治","殷侑请废景州为景平县",
      "本纪载沧州殷侑请将景州改作景平县。",
      "本条明记呈请。具体裁并和赋籍变化还需参看后续诏令。",
      {wen:"朝廷收到调整行政区划请求",yin:"上请改州为县"},"wen yin",[eid("@v282_obj_recovery")])
event("lulong_mutiny",831,"正月","军事","卢龙军变，李载义去幽州，杨志诚掌军务",
      "李载义被部将杨志诚逐出，先往易州。杨志诚在军中接掌军务。",
      "军变当月的实际管领、留后命和四月正式授职分开记录。",
      {wen:"在位时接报",zai:"在军变后离开幽州",yang:"接掌军务"},"chron wen yang zai",[lul])
event("taiyuan_grain_again",831,"正月","社会","太原旱，诏赈粟十万石",
      "文宗纪记太原因旱受赈，赈粟十万石。",
      "前一年太原饥赈的三万石属于另一笔记录。不能以两数相加为一次拨付。",
      {wen:"在位时命赈太原旱灾"},"wen",[granaries])
event("yichang_name",831,"正月","政治","朝廷赐沧齐德所领节镇名义昌军",
      "本纪和编年记赐名义昌军，前条所称沧德或沧齐德可对读。",
      "赐军名与治下州县沿革各有记录，不能由改名判断所有辖境当月更改。",
      {wen:"给节镇赐军名",yin:"任事于该军镇"},"wen chron yin",[eid("@v282_obj_recovery")])
event("lulong_interim",831,"二月","政治","李载义入朝保官称，杨志诚获卢龙留后之命",
      "朝廷以李载义仍为太保、同平章事。编年同时记杨志诚为卢龙留后。",
      "前帅入朝后的官称和新主暂领是两项并行安排，四月另有正式授节。",
      {wen:"处置卢龙新旧两帅",zai:"入朝仍得官称",yang:"获授留后",niu:"参与卢龙换帅朝议"},"wen chron yang zai",[lul])
event("song_accused",831,"二月","政治","王守澄奏豆卢著所告，宋申锡被诬",
      "神策军虞候豆卢著告宋申锡与漳王有谋，王守澄奏入。史书归为郑注等诬构。",
      "告发内容是指控。编年、本纪与宋申锡传都保留了此案的诬构性质。",
      {wen:"听取告发并命追究",song:"受到诬告",shou:"向文宗奏告"},"wen chron song",[case])
event("song_removed",831,"二至三月","政治","宋申锡先罢相，改太子右庶子",
      "本纪把初贬接记二月，编年系三月。宋申锡先由宰相改太子右庶子。",
      "太子右庶子是第一道任免，开州司马是后续处分。",
      {wen:"先免宋申锡相职",song:"由宰相改右庶子"},"wen chron song",[case])
event("cui_review",831,"二至三月","政治","崔玄亮等请交法司覆核宋申锡案",
      "崔玄亮与同僚入对，请勿在禁中讯鞫，将案交给外廷法司。此前京兆、大理亦请外廷核实。",
      "这条记录的是覆核请求。最终处分另见诏令，不能从请求推出完整移审已经实行。",
      {wen:"听取群臣进言",cui:"率同僚请交法司",song:"案由仍待核"},"wen chron cui song",[case])
event("song_exiled",831,"二至三月","政治","宋申锡贬开州司马，漳王降巢县公",
      "文宗最终以宋申锡为开州司马，漳王李湊降巢县公。本纪系二月，编年系三月。",
      "宋申锡先罢相、后贬开州，身后追复又是后事。",
      {wen:"下达终处分",song:"贬开州司马",cui:"此前主张外廷覆核",niu:"复议中质疑指控"},"wen chron song cui",[case])
event("lulong_appointed",831,"四月","政治","杨志诚正式领卢龙，李载义改山南西道",
      "朝廷授卢龙留后杨志诚为卢龙节度使；命李载义领山南西道，代温造。",
      "已有正月军变和二月暂领命。这一回是正式任命，并另外安置离镇的李载义。",
      {wen:"改任两镇节度",yang:"由留后获正式任职",zai:"改领山南西道",zao:"离任山南西道"},"wen chron yang zai",[lul,xing])
event("court_record",831,"四月","文化","诏中书门下按季向史馆送时政记录",
      "本纪记文宗要求涉及政刑的奏事和临时处置随时记下，每季送史馆。",
      "诏文说明谁负责记录及送交频次，具体记录存佚另需查考。",
      {wen:"令近臣记录政事并送史馆"},"wen")
event("temple_repair",831,"五月","文化","太庙屋漏，韦温谏复交有司修缮",
      "太庙两室漏雨。文宗先命中使带工、调用内廷工料；韦温以宗庙事务应由有司主管进谏，文宗改令有司修奉。",
      "这条有先命、进谏和改命三个环节，说明官署职责争论如何影响工程。",
      {wen:"听进谏后改命有司"},"wen chron")
event("shu_return",831,"五月","社会","南诏放还蜀人，李德裕奏报约四千人归来",
      "本纪记西川奏报，南诏放还先前被掳的百姓、工匠与僧道，约四千人。编年记李德裕此前遣使交涉。",
      "约四千为此次归来所报人数。无法从两书得知全部被掳者的去向。",
      {wen:"收到西川奏报",dey:"遣使交涉并奏报"},"wen chron dey",[returnees,eid("@v282_obj_chengdu")])
event("zizhou_flood",831,"六月","社会","玄武江水涨，梓州报告城内外民居受灾",
      "本纪载东川上报玄武江涨水、梓州受灾，居民房舍被冲毁。",
      "东川是地方奏报。次月赈给两川为另行派使。",
      {wen:"收到东川灾情奏报"},"wen",[granaries])
event("two_chuan_relief",831,"七月","社会","东西两川发水，朝廷遣使宣抚赈给",
      "本纪载朝廷因两川水灾派人宣抚赈给。此前六月载东川的梓州受水害。",
      "能确定赈给命令和地域，沿线各州所领数量仍需查。",
      {wen:"下令遣使赴两川赈给"},"wen",[granaries])
event("yuan_dies",831,"八月","文化","元稹卒于武昌节度使任上",
      "本纪记武昌军节度使元稹八月卒。",
      "元稹晚年在武昌任事；与白居易等的诗文往来另见本传和文集。",
      {wen:"在位时元稹去世",yuan:"卒于武昌节度使任上"},"wen")
event("zao_canal",831,"秋","经济","温造改领河阳后奏浚古秦渠枋口堰",
      "本纪八月记温造调河阳，本传在九月记调任并叙开浚怀州旧渠，灌益济源等四县。",
      "渠堰、役工与灌溉范围来自本传。调任月份异文以秋概系。",
      {wen:"在位时见河阳整治水利",zao:"在河阳任内奏开浚旧渠"},"wen zao",[eid("@v281_obj_fields")])
event("weizhou_surrender",831,"八至九月","军事","维州副使悉怛谋请降，李德裕遣人接管州城",
      "悉怛谋携部众归唐，李德裕遣人进驻维州，并将此事上奏。",
      "李德裕后来奏状题称八月，文宗纪与编年系九月，暂按两种记法标示。",
      {wen:"收到西川奏报",dey:"先派人接管再奏"},"wen chron wei dey",[weizhou])
event("weizhou_reverse",831,"秋","军事","朝廷命退还维州并交还悉怛谋等",
      "李德裕主张接纳，牛僧孺援引唐蕃和约与关中防务反对。文宗命退还州城并交还降人，史书记悉怛谋等被吐蕃处死。",
      "退城和交人是两项处置。李德裕后来上奏追论，不等同于当时命令。",
      {wen:"命退城并交人",dey:"此前主张接纳，后来追论",niu:"以守约和边防为由反对接纳"},"chron wei dey",[weizhou])
event("qingshui_move",831,"十月","政治","沧州清池县移入南罗城",
      "文宗纪记清池县迁入沧州南罗城。殷侑本传也写他奏请将子城北的县治移到南郭。",
      "迁县治和此前沧州地区复耕关系可并读，迁址并不等于全县人户同时搬迁。",
      {wen:"在位时州县迁治",yin:"本传记奏迁清池县治"},"wen yin",[eid("@v282_obj_recovery")])
event("tax_request",831,"岁末","经济","多道因水害请蠲秋租",
      "本纪岁终总录称淮南、浙东西、荆襄、鄂岳、剑南东川等地发水伤稼，因而请蠲秋租。",
      "史书在此记录的是奏请。各道后续实际获准程度需要另查。",
      {wen:"在位时收到多地蠲租请求"},"wen",[granaries])

chapters = {
    song: [
        ("从校书郎到翰林任事", "宋申锡字庆臣，进士及第后为秘书省校书郎，先在使府任职，后来历监察御史、起居舍人。敬宗朝他又为翰林侍讲学士，文宗朝转知制诰。几项职掌分别涉及文书、记录与内廷讲读，因有这些履历，皇帝能够在召对时直接询问身边事务。", "song wen", "song_in song_accused", [wen,shou]),
        ("入相任命与密议如何分别核对", "太和四年七月，本纪列宋申锡为同平章事。宋申锡传和编年另记文宗对内官掌权不满，曾私下与他商议。任相可对到朝廷正式官命，密谈内容多由史传转述。阅读时应保留两种记载的性质，不能反向把一切任命都归于某次密议。", "song wen chron", "song_in song_accused", [wen,shou,niu]),
        ("告状经过谁的手", "禁军虞候豆卢著告宋申锡与漳王有谋，王守澄将状奏入。《旧唐书》与《资治通鉴》都从郑注等人的作为解释指控何以出现。禁中讯问涉及多人，供述又有史书所谓自诬的情况。告状提出的一套说法不能由后来的供词自动证成。", "song wen chron", "song_accused song_removed", [wen,shou]),
        ("为什么有人要求交外廷", "京兆尹崔琯、大理卿王正雅先要求将案出内狱查实。崔玄亮等又在延英请付法司，在意的是受讯地点和谁来审理案件。牛僧孺复议时也质疑谋反说。史书明确录下请求和复议，未见交给外廷重新审结的完整程序，因此须分清进言和执行。", "song cui wen chron", "song_removed cui_review song_exiled", [cui,niu,wen]),
        ("从罢相到开州的时间记法", "宋申锡先改太子右庶子，后贬开州司马；漳王李湊则降巢县公。《旧唐书》文宗纪在二月把几项处分接记，编年将后段系三月。贬官次序可以明确，公历日期不必从单条强定。不同人的处分由各自官职与宗室封爵体现。", "song chron wen", "song_accused song_removed song_exiled", [wen,cui]),
        ("为何还要读身后追复", "《旧唐书》载宋申锡太和七年卒于开州，开成元年才追复官爵并赠官。这些诏书能说明朝廷如何在他死后改定名位。追复与太和五年的罢相、贬开州时间相隔多年，不能误读为当时已经撤销一切处分。史书后来如何评价其居官，也有另载。", "song wen", "song_exiled cui_review", [wen,cui,shou]),
    ],
    cui: [
        ("任御史以前和以后做过什么", "崔玄亮字晦叔，磁州人。贞元年间进士及第，先从事方镇幕府，后任监察御史、侍御史，又历任密、湖、曹三州刺史。监察官、州刺史与后来在朝的散骑常侍各有职掌。用本传对读宋申锡案，可见出面请议的官员具有此前多种任事经历。", "cui wen", "cui_review song_in", [wen,song]),
        ("太和初年何以从太常转到谏职", "《旧唐书》记崔玄亮先为太常少卿，太和四年任谏议大夫，后来为散骑常侍。太常、谏官和常侍位次不同，到案发时，他已经能够直接请求朝廷复议。职位是发言的背景，不等于他能独自主持审讯。由谁办案正是他和同僚请求改变的事项。", "cui wen", "song_in cui_review", [wen,song]),
        ("禁中起狱为何会引发上疏", "史书记本案先由禁军官员告发，王守澄奏入，禁中讯问相关人员。崔琯和王正雅质疑关键相关者尚未到案，先请外廷查实。崔玄亮等后来同进面对，集中要求交外廷法司。案件由何处发端和应由谁核事实，是本案两类不同的史料问题。", "song chron cui", "song_accused cui_review", [song,shou,wen]),
        ("请付法司的论点落在哪里", "崔玄亮本传写他借《孟子》所谈慎刑说明即使众人主张处分，仍须察实后才可以断狱。旧本纪多记群臣伏奏过程，列传保留了辩论理由。既有不同人联署，也有反复请对。读奏议要留意他所争的是查案程序，以及重刑取舍何以需要审慎。", "cui wen song", "song_removed cui_review", [wen,song,niu]),
        ("他的请求最后改变了什么", "史书说文宗听取奏议后再次同宰臣商议，宋申锡最后出贬开州。请求外廷覆核的结论与案件如何执行须分别看，缺完整复审案卷。朝议中另有牛僧孺等人的意见，处分并非某一篇奏议自动推出。崔玄亮晚年请求外任，太和七年卒于虢州。", "cui song chron", "cui_review song_exiled", [wen,song,niu]),
        ("怎样理解纪、传所写伏奏", "文宗纪记崔玄亮与言官伏奏玉阶，崔玄亮传突出其面陈的条理，宋申锡传则把同时请外核的官员并录。把三条并读，可以还原不同职位的人如何提出请求，仍不能逐字核实当日谈话。各篇所重不同，读者可顺着事件出处来辨认。", "cui song wen", "cui_review song_exiled", [wen,song]),
    ],
    zao: [
        ("他怎样由使府进入监察", "温造字简舆，河内人。早年受张建封招揽，曾出使幽州。穆宗朝再往河北宣谕，从京兆府属官迁入朝中。此后任过州刺史、侍御史、御史中丞。本传还载他任朗州刺史时开后乡渠。历任官职跨地方使事、监察及军府，可从本传分别核查，不能用兴元一案概括他的早年任事。", "zao chron", "zao_appointed zao_canal", [jiang,wen]),
        ("从援蜀到撤额是怎样接续的", "南诏进成都时，唐廷征山南西道援蜀。李绛为兴元增募兵员，部队未及到达，南诏已撤。兵员归镇后，朝廷要求裁去临时增加的名额。何时调发、行到哪里和回来以后如何给付，有各自记载，需先厘清这些节点再读接替李绛的任命。", "chron wen zao", "@v282_relief_armies xing_release xing_mutiny", [jiang,wen]),
        ("接任之前中央收到哪些说法", "兴元新募军士在撤遣后作乱，李绛及僚属遇害。监军杨叔元上奏归责李绛，朝臣随后另陈杨叔元激发军士不满。本纪与编年的重点不同，能确认后续另任温造。辨认各方发言的立场，有助于理解太和四年的问责如何开始。", "chron wen zao", "xing_mutiny zao_appointed", [jiang,wen]),
        ("新帅到镇后怎样处置", "温造接镇后对新募军士作大规模处置，又将监军杨叔元拘系。后来朝廷令流杨叔元于康州。史书对人数和处置细节所记略异，两项处分也经过不同职掌。读这一段应同时留意军变中原先的受害者，以及新军中后来被处置的人。", "chron zao wen", "zao_appointed xing_aftermath", [jiang,wen]),
        ("从兴元调走后为何又谈水利", "太和五年李载义改任山南西道，温造改兵部侍郎，后曾任东都留守及河阳节度。温造本传叙他奏开浚怀州古秦渠枋口堰，列四县受益。河阳役工和堰渠情况来自本传，与直接发放粮物或京畿发水车，是可并读的其他地方治理方式。", "wen zao chron", "lulong_appointed zao_canal @v281_waterwheel", [zai,wen]),
        ("州镇用水数字的证据到哪里", "本传称枋口堰与灌溉面积有关，列出役工和四县。所见数字由传记保存，没有现成的逐县账册用来核查多少田每年得到灌溉。文宗纪与本传又把调任写在不同月次，故系于秋。任命日、施工过程和灌溉收益应分别阅读。", "zao wen", "zao_canal two_chuan_relief", [wen,zai]),
    ],
    yang: [
        ("原先在卢龙负责什么", "杨志诚在李载义任卢龙节度时为后院副兵马使。卢龙军府治幽州，以往也发生过地方将士另推主帅，李载义本人就是在此前变动后取得朝命。杨志诚先为军府属将，到太和五年才掌实际军务。前后职名看似相近，能调用的人和获任的依据各有不同。", "yang zai chron", "@v280_zai_granted lulong_mutiny", [zai,wen]),
        ("逐帅后谁暂时掌握军务", "太和五年正月幽州军变，李载义离开军府，先至易州。杨志诚在军中任事，唐廷先收到监军报告，随后议定如何应对。地方已有实际主事者时，中央还需要决定是否追究、如何安置旧帅、由谁持有正式官命。几项问题并未在事变当天全部解决。", "yang zai chron wen", "lulong_mutiny lulong_interim", [zai,wen]),
        ("牛僧孺怎样说明暂时接受的理由", "编年记牛僧孺用此前刘总献地的费用和实际结果举例，又说卢龙担负北边防务。皇帝采纳先安抚的意见。本传所载交涉因此保留嘉王遥领和杨志诚任留后的区别。群臣所用财费数字是议论根据，不宜直接代入本次军变的全部费用。", "yang chron", "lulong_mutiny lulong_interim", [niu,wen,zai]),
        ("二月与四月怎样分开", "二月李载义入朝继续获太保、同平章事，杨志诚先领留后。到四月本纪才授杨志诚正式节度，李载义同一次调度中改去山南西道。唐廷既承认后来实际领镇者，也另任前帅。两人的安排应并列查，免把同一旌节理解成两个人当月都住在幽州。", "yang zai wen chron", "lulong_interim lulong_appointed", [zai,zao,wen]),
        ("后来地方为什么仍计较加官", "本传记杨志诚获加检校吏部尚书时，军中把工部转吏部看不作真正升迁，使者因而遭留。这是在太和七年发生的后续摩擦。留后、节度和兼衔都能成为争议对象，但作用并不相同，不能把较晚的索官纠纷混作太和五年逐李载义的直接原因。", "yang zai", "lulong_mutiny lulong_appointed", [zai,wen]),
        ("有了节度名号为何仍会失镇", "杨志诚传记他后来也为军众所逐，军中另推史元忠。朝廷又以亲王遥领、地方留后等安排处理，说明中央承认可在既成局面之后发生。李载义、杨志诚与史元忠更替各有史料，读者可用军中任事、朝廷授命、再度失镇三类记载核对。", "yang zai chron", "lulong_interim lulong_appointed", [zai,wen]),
    ],
    ya: [
        ("由文书职到外镇", "王涯字广津，太原人，贞元年间中进士及宏辞科，后任翰林与知制诰，又曾在宪宗朝任相。穆宗即位后他出任东川节度，宝历间又领山南西道。各次官命既包括处理文书的朝职，也有以驻地为依托的外任，须按年分清，不能以一相职概括。", "ya wen", "ya_salt yunshao", [wen,guo]),
        ("太常卿为什么要访旧乐工", "王涯传记他太和三年入为太常卿，文宗随后想听古乐，使他问旧工，取开元雅乐，由乐童学习演奏。事情所涉并非王涯一人作曲，另有旧工传习和多个官署参与。从访工到最后宫中演奏，是选择、排演与呈献分别发生的过程。", "ya wen", "yunshao", [wen,lu]),
        ("曲名如何同本纪日期对读", "本纪在太和四年八月记会昌殿奏新乐。王涯传叙同类演奏时称云韶乐，另记王涯和相关太常、少府官参与。将两条并读可供理解音乐如何进入宫廷，现有记载不足以还原调式和演奏细节。不同史条各自提供记日或题名的线索。", "wen ya", "yunshao", [wen,lu]),
        ("王播死后为何另委盐铁", "太和四年，文宗纪记王播死于盐铁转运使任上，王涯随即接任。使职交接能查到任免，但官阶、财计使职和外镇各有区分。王涯前后兼带官阶变化，也不宜据一条任命推定其立即接管所有地方细目。后续冶税奏请提供他实际任事的记录。", "wen ya", "ya_salt ya_metal", [wen,"t_wangbo"]),
        ("铜铁冶税为什么重新划归", "列传记李师道旧地有铜铁冶，收复以后一些州未定税额。王涯请复系盐铁司，依建中时例重新制置，朝廷答允。文书能说明征管归属和定额思路，史书给的往年利额不是这次照实征到的税收，也不足以换算各处矿产总量。", "ya wen", "ya_salt ya_metal", [wen,"t_wangbo"]),
        ("把盐铁和救荒账目分开读", "王涯掌盐铁时，本纪另载内库拨绫绢给户部用于和籴，又有舒州以义仓赈贷。这几件事都涉及财用，但主管机关、物资和使用目的不同。把盐铁对铜铁冶征管与户部组织购粮分开读，能看见文宗朝钱谷政务如何通过不同官署运作。", "ya wen", "ya_metal textile_buy shu_granary", [wen,"t_wangbo"]),
    ],
    dey: [
        ("接掌西川后怎样追问被掳人口", "郭钊病求代，朝廷使李德裕领西川。次年李德裕通过遣使交涉，奏报归来者约四千。百姓、工匠和僧道同时见于本纪。此数归于当次奏报，不能用来计算所有被掳者如何安置。", "wen chron dey guo", "deyu_shu shu_return", [guo,wen]),
        ("接纳维州何以变成交还州城与降人", "维州副使悉怛谋请降，李德裕派人先入城，后上奏。牛僧孺以唐蕃和好和关中风险反对，文宗命退城并交还降人。李德裕后来追论犹自陈己见，题目月份与本纪有别。", "wen chron wei dey", "weizhou_surrender weizhou_reverse", [wen,niu]),
    ],
    jiang: [
        ("调援归来为何仍有兵额争议", "李绛出领兴元后奉命援蜀，增募军士因南诏撤退而返回。中央命撤临时兵额，李绛告知并给麦。编年又记监军挑动不满，随后爆发军变。监军原奏、朝臣陈述与温造接任后的处置需要各读。", "wen chron zao", "@v282_relief_armies xing_release xing_mutiny zao_appointed", [wen,zao]),
    ],
    zai: [
        ("离开卢龙后被调到哪里", "太和五年杨志诚逐李载义，李载义先往易州，随后入朝。朝廷仍授太保、同平章事，四月改任山南西道。杨志诚由留后获授节度同月另有命令，旧帅和新任都须分阶段读。", "wen chron zai yang", "lulong_mutiny lulong_interim lulong_appointed", [wen,yang,zao]),
    ],
    niu: [
        ("为何卢龙和维州引出两种朝议", "牛僧孺由武昌入相后，先就卢龙逐帅主张降命暂领，后来又就维州请降主张退还。他对前一事援引方镇既有关系，对后一事强调唐蕃和好和关中风险。讨论理由各出于具体场景。", "chron wen yang wei", "niu_in lulong_interim weizhou_reverse", [wen,zai,dey]),
    ],
}
for pid,sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v283_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=evidence(keys)))
    extend(article,"sources",[source for section in article["sections"] for source in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

period = "太和四至五年"
relations = [
    (song,"由翰林官入相、次年遭诬外贬的朝臣","先任他为相、后下贬令的皇帝","开成元年获追复。","song chron wen"),
    (cui,"就宋案请求交法司的散骑常侍","多次听群臣就宋案进言的皇帝","与京兆及大理所请相接。","cui song wen"),
    (zao,"兴元军变后获授山南西道的官员","派他接管兴元的皇帝","后来另拨河阳。","zao chron wen"),
    (yang,"军中掌卢龙、后来获正式任命的节帅","先授留后再授节度的皇帝","李载义另任山南西道。","yang chron wen"),
    (ya,"经办宫廷旧乐及盐铁的朝臣","曾命访旧工并授盐铁事务的皇帝","王播卒后任盐铁转运使。","ya wen"),
    (niu,"自武昌入相并就卢龙和维州进议的旧相","重新任其为相的皇帝","见两次具体朝议。","chron wen yang"),
    (jiang,"援蜀撤遣后在兴元遇害的节帅","在位时命兴元援蜀的皇帝","李绛获任早于军变。","chron wen zao"),
    (gong,"在河东处理回鹘市马及沙陀任命的节帅","任他出领河东的皇帝","回鹘市马另有接待记录。","chron wen"),
    (guo,"西川因病求代的节帅","改命李德裕并召郭钊入朝的皇帝","郭钊在南诏退去后交任。","wen guo chron"),
]
related = {pid for pid,*_ in relations}
data["associations"] = [row for row in data["associations"]
                        if row["period"] != period or row["from"] != wen or row["to"] not in related]
for pid,role,inverse,note,keys in relations:
    data["associations"].append({"from":wen,"to":pid,"role":role,"inverse":inverse,
                                 "note":note,"period":period,"sources":evidence(keys)})
extend(tables["reignContexts"][wen],"people",[pid for pid,*_ in relations])
extend(tables["reignContexts"][wen],"sources",list(refs.values()))
for key,ids in [
    ("v282_chengdu",[returnees]),("v282_nanzhao_leaves",[returnees]),("v282_relief_armies",[xing]),
    ("v280_zai_granted",[lul]),
]:
    extend(tables["events"][key],"objects",ids)
data["version"] = 257
path.write_text(json.dumps(data,ensure_ascii=False,indent=2) + "\n")
