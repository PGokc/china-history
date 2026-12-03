#!/usr/bin/env python3
"""Connect late Kaicheng succession, provincial relief, and Ennin’s travel records."""

import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "App/Resources/history.json"
data = json.loads(path.read_text())
assert data["version"] in (260, 261)
tables = {
    key: {row["person" if key in ("articles", "reignContexts") else "id"]: row for row in data[key]}
    for key in ("sources", "people", "events", "objects", "articles", "reignContexts", "tombs")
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
    return key[1:] if key.startswith("@") else "v287_" + key

refs = dict(sons="v284_sons", chron0="v286_chron", pen="v60_jts165", shi="v285_shi",
            zong="v284_zong", wei="v286_wei", chen="v286_chen", pei="v275_pei",
            reign="v43t_jts18a", old="v276_b")
for key,title,url,note in [
    ("ann","《旧唐书》卷十七下·开成三至五年","https://zh.wikisource.org/wiki/舊唐書/卷17下#開成三年",
     "载李永之死、封立李成美、开成末交接及灾赈、官书和地方奏报。"),
    ("chron","《资治通鉴》卷二百四十六·开成三至五年","https://zh.wikisource.org/wiki/資治通鑑/卷246",
     "分记李石遇刺、义武易帅、两次储位变更和武宗初政。"),
    ("heirs","《旧唐书》卷一百七十五·敬宗诸子","https://zh.wikisource.org/wiki/舊唐書/卷175#敬宗子",
     "保存陈王成美两次受命，以及立储后尚未行册礼的记录。"),
    ("lament","王起《庄恪太子哀册文》","https://zh.wikisource.org/wiki/莊恪太子哀冊文",
     "记少阳院去世、册谥及下葬的时间和礼程，另见李永本传。"),
    ("yang","《旧唐书》卷一百七十六·杨嗣复传","https://zh.wikisource.org/wiki/舊唐書/卷176#楊嗣復",
     "记贡举、出镇、兼盐铁入相，与同僚议铜禁及改朝后的处分。"),
    ("jue","《旧唐书》卷一百七十三·李珏传","https://zh.wikisource.org/wiki/舊唐書/卷173#李玨",
     "载其谏增茶课、入相掌户部、御前争议及出贬。"),
    ("wenwei","《旧唐书》卷一百六十八·韦温传","https://zh.wikisource.org/wiki/舊唐書/卷168#韋溫",
     "记宋申锡案、太庙修缮、东宫侍读及姚勖任命中的封驳。"),
    ("diary","圆仁《入唐求法巡礼行记》卷一","https://deerpark.app/cbeta/B0095/1",
     "汉文大藏经收初入唐记，可对读所经州县与日常交涉。"),
    ("diary2","圆仁《入唐求法巡礼行记》卷二","https://deerpark.app/cbeta/B0095/2",
     "接记山东沿海、在唐新罗人与后续求法旅程。"),
    ("diary4","圆仁《入唐求法巡礼行记》卷四","https://deerpark.app/cbeta/B0095/4",
     "记会昌时长安行旅及宗教限制，可与朝廷诏令对读。"),
    ("newsons","《新唐书》卷八十二·穆宗、敬宗、文宗子","https://zh.wikisource.org/zh-hans/新唐書/卷082#穆宗子",
     "可对读安王溶、陈王成美和蒋王宗俭。宗俭缺卒年，两书所载成美行序有异。"),
    ("catalog","京都国立博物馆·圆仁承和五年求法目录","https://emuseum.nich.go.jp/detail?content_base_id=101060&content_part_id=000&content_pict_id=000&langId=ja",
     "馆藏有嘉保二年（1095）题记的写本，保有开成四年所报经卷和法具数目。"),
    ("culture","日本文化厅·圆仁入唐求法目录","https://online.bunka.go.jp/db/heritages/detail/509857",
     "著录另一份目录传本，说明圆仁在扬州获得的部分经卷来自抄写和购买。"),
    ("county","陕西省地方志办公室《富平县志》","https://dfz.shaanxi.gov.cn/zslm/fzzlk/xbsxsxz/xbsxz/wns_16202/201405/P020240923618977423522.pdf#page=31",
     "大事记载开成五年唐文宗葬于富平天乳山，陵号章陵。"),
    ("site","陕西省地方志办公室《陕西省志·建设志》","https://dfz.shaanxi.gov.cn/zslm/fzzlk/xbsxsz/szdylpdf/201404/P020240923623109161543.pdf#page=140",
     "唐帝陵条列章陵的位置，并将旧志所记陪葬墓标为无考。"),
]:
    refs[key] = eid(key)
    put("sources", refs[key], title=title, url=url, note=note)


def evidence(keys):
    return [refs[key] for key in keys.split()]


wen, wu, jing, yong, shi, tan, chen, wei, pei, qiu, dey, zong, yan, liu, pen = (
    "t_wenzong","t_wuzong","t_jingzong","t_liyong_wenzong","t_lishi_wenzong","t_zhengtan_tang",
    "t_chenyixing","t_weimo_tang","t_peidu","t_qiushiliang","t_lideyu","t_lizongmin","t_wangyanwei","t_liucongjian","t_liugongquan")
yang, jue, wenwei, cheng, en, mother, consort = (
    "t_yangsifu","t_lijue_tang","t_weiwen_wenzong","t_lichengmei","t_ennin","t_wangdefei_wenzong","t_yangxianfei_wenzong")
heir, handoff, famine, copper, yiding, catalogue, lament, chronicle = [
    eid("obj_" + key) for key in ("heir", "handoff", "famine", "copper", "yiding", "ennin", "lament", "chronicle")]
profiles = [
    (yang,"杨嗣复","由西川调掌盐铁，开成三年入相","主持过礼部贡举，历东川、西川节度，入朝任盐铁转运使。开成三年与李珏同日入相，参与财赋和储位政事。","yang ann chron","从主持贡举到开成辅政"),
    (jue,"李珏","谏增茶税，后判户部并任宰相","穆宗朝曾论加征茶税，文宗朝掌户部。开成三年与杨嗣复同日入相。文宗病重时反对改立储君。","jue ann chron reign","李珏怎样看茶价、铜钱和储位"),
    (wenwei,"韦温","言官、东宫侍读，曾劝文宗慎议废太子","太和中曾为宋申锡申辩，并请由官署修缮太庙。开成时先任太子侍读，后参与东宫和朝官任命等争论。","wenwei ann chron sons","从太庙修缮到东宫讲读"),
    (cheng,"李成美","敬宗之子，开成四年立为太子","开成二年封陈王。李永死后，文宗诏立成美为太子。次年被改封回陈王，未行册礼，随后遇害。","heirs ann chron reign","陈王李成美如何立储，又如何失去储位"),
    (en,"圆仁","日本入唐求法僧、《入唐求法巡礼行记》作者","838年到唐，在扬州求取经卷与法具，后辗转至五台山和长安。日记及求法目录保存了传授、抄写和购置的不同线索。","diary catalog culture","从扬州的求法目录看圆仁在唐的旅程"),
    (mother,"王德妃","唐文宗妃，太子李永之母","开成二年由昭仪册为德妃。《旧唐书》宗室传以她为李永生母，其他材料关于她的遭际多从宫廷冲突叙起。","sons chron ann",None),
    (consort,"杨贤妃","唐文宗妃，曾请以安王李溶为继嗣","开成二年由昭容册为贤妃。李永死后参与嗣君之议，开成五年储位改定后遭赐死。李永本传以时传记述关于她的部分指控。","sons chron ann reign",None),
]
for pid,name,call,summary,keys,title in profiles:
    put("people",pid,name=name,call=call,summary=summary,note="",parent=jing if pid == cheng else None,
        dynasty="tang",era="唐文宗时期",kind="宗室" if pid == cheng else "人物",temple="",reign="",sources=evidence(keys))
    if pid == jue:
        tables["people"][pid]["note"] = "李珏亦写作李玨。"
    if title and pid not in tables["articles"]:
        put("articles",pid,title=title,dek=summary,sections=[],sources=[])

topics = [
    (heir,"李永为何曾面临废黜","少阳院、群臣救谏与正史对死因的不同写法",[wen,yong,wenwei,mother,consort],
     "东宫受教有专人负责\n\n李永做鲁王时另择师傅，太和六年获立为储，翌年在宣政殿正式受册。侍读负责讲经和规劝。韦温曾劝李永早起问安，随后辞去侍读。\n\n群臣怎样介入废储议\n\n开成三年九月，文宗召集宰臣、两省和御史等议废太子。狄兼谟与韦温等进言，翌日还有翰林学士及神策军官进表。李永归少阳院，身边许多人遭杀、贬或流放，仍有侍读隔日入见。\n\n哪些是当时的指责\n\n十月十六日李永死于少阳院。编年称暴薨，宗室列传将杨贤妃进谗一说写为时传。虽然文宗后来又追究宫人和乐工，现存材料仍无法确认具体死因。册谥、安葬则在哀册里有独立的月日。","sons ann chron wenwei lament"),
    (handoff,"从陈王立储到皇太弟承统","立太子、改立皇太弟、文宗去世和武宗受册的四道时间节点",[wen,wu,jing,yong,cheng,consort,qiu,yang,jue],
     "为什么召回敬宗一支\n\n文宗长子李永已死，开成四年十月，文宗诏立侄儿陈王李成美为太子。宗室列传记正式册礼尚未实行。编年另载杨贤妃曾请立安王李溶，李珏有异议。\n\n病中授权和换储\n\n开成五年正月二日，诏称让皇弟颍王李瀍为皇太弟，暂摄军国事，成美复为陈王。文宗本纪载诏命，武宗本纪与《资治通鉴》把换储写为两军中尉矫诏，又叙李珏等原拟奉原太子监国。应分别看诏辞和史书对诏命形成过程的追述。\n\n正月还有哪些节点\n\n初四文宗去世。编年初六记李成美、李溶、杨贤妃遭赐死，十四日记武宗即位。武宗本纪另记遗诏中柩前即位与十四日受册。会昌改元在次年，840年这组事仍系开成五年。","ann chron reign heirs"),
    (famine,"开成末年的州县报灾与赈贷","从蝗旱、堤决和田苗受损到官仓拨贷与专使宣慰",[wen,yan,yang],
     "从上年蝗灾接到正月赈贷\n\n开成二年，各地报蝗，朝廷遣使覆核。三年正月下诏，受灾处免去所欠赋税，同时可用本处常平仓赈贷。免欠赋与从仓中贷给粮食，各有办法与账目。\n\n河堤冲决后有哪些地方获派使\n\n三年八月，山南东道等地洪水坏屋损稼。朝廷派人分赴陈许、郑滑、曹濮与山南东道、鄂岳、蕲黄，向灾区宣慰。魏博另有六州受蝗之报。十一月再有存抚、赈给的诏文，分处不同。\n\n次年灾情仍续\n\n四年又有西蜀、沧景、淄青水害及镇冀蝗情。史书记各地报告与朝廷反应，未逐乡留存损田和实发粮数。","ann chron"),
    (copper,"铜钱为什么会流向铜器作坊","开成三年关于禁铜、物价和改法的御前讨论",[wen,yang,jue],
     "钱重、币轻是朝廷提出的问题\n\n文宗问宰臣，什么办法可以缓解当时的钱币问题。杨嗣复以改法可能扰民，主张先约束铜器所用之铜。李珏指出禁铜已有条令，希望先核查执行。\n\n市井利润来自哪一环\n\n列传保存李珏对江淮以南铜器作坊的描述。依其奏对，销钱制器所得多于直接使用铜钱，单增铸钱仍可能遇到销铸。所谓几倍是奏议估算，有地区和语境。\n\n措施与议论须分别看\n\n文宗纪记此次奏对，列传载更多推论。由这里可知有人主张加强既有禁令，尚不能由这一条重建各地钱价或推出全部措施同日施行。","ann yang jue"),
    (yiding,"易定军乱后，节度使怎样交接","从军中留张元益，到朝廷改授韩威",[wen,chen,yang],
     "一纸任命为什么没有办成\n\n张璠死后，军中想留其子张元益。朝廷新任李仲迁遭拒。文宗与宰相议及急征和谨守四境等选择，编年记文宗认为此镇部分军资仰赖中央。\n\n何时真正交出军镇\n\n朝廷一度改授张元益代州，十一月赦先前拥立他的人，张元益离定州，另任韩威。候任者获授、离开驻地和新的节帅接任，时间各有前后。\n\n家属也参与交涉\n\n次年又有张元益改任及其母侯莫陈氏受封的记载。编年说明其母曾劝儿子听朝命、向军中说明，使母子的名字一起出现在交接之后。","ann chron"),
    (catalogue,"圆仁承和五年求法目录","839年在唐所报的书目与1095年写本",[en,wen,dey],
     "清单记的是在扬州求得的物品\n\n圆仁838年到唐。京都国立博物馆著录记他于次年四月报告所获，经书137部201卷，另有约20种法具。部是书目单位，卷是卷数。部分来自抄写或购买，可与他的旅程记录互读。\n\n从古目录到传世写本\n\n目录虽称承和五年，馆方将报告系于承和六年即唐开成四年。现藏写本题有日本嘉保二年（1095）书写日期、据前唐院本抄录的说明。圆仁自笔本未传，写本年代与清单记事相隔两百多年。\n\n日记又能告诉读者什么\n\n《入唐求法巡礼行记》还有海路、州县、寺院与道路方面的记录。目录可用来数书和辨法具，日记让读者看到资料是在怎样的往来和行程中取得的。","catalog culture diary"),
    (lament,"《庄恪太子哀册文》","王起代撰的祭告文字如何保存三个月的礼程",[yong,wen,tan,yang],
     "哀册先记清哪些日期\n\n王起撰文记开成三年十月十六日李永卒于少阳院，翌日迁座。十一月由郑覃、杨嗣复持节行册谥之礼。十二月十二日葬于骊山北原。死、册谥、安葬分在三个月。\n\n礼文怎样描述太子\n\n行文写太子从王府到东宫，称述师傅教导及其德行，并表达宫廷哀悼。它是奉命作的礼仪文本，可用于确认礼程和名号；日常讲学是否顺利，还要和列传中的侍读进言并读。\n\n两个陵名如何区分\n\n哀册所记庄恪陵属于太子李永。文宗去世后葬章陵，旧志系于富平天乳山。父子分葬，地点和年份各有来源。","lament sons ann county"),
    (chronicle,"官书怎样留下开成末年的政事","皇唐玉牒、开元政要和魏謩执守起居注",[wen,wei,chen,yang],
     "皇室世系和君臣政议各有记录\n\n开成三年进《皇唐玉牒》一百五十卷。四年文宗问新修《开元政要》，杨嗣复建议先交宰相参定，讨论玄宗治绩如何作为后代读本。前者在本纪确有卷数，后者的奏对无法直接证明定本如何传行。\n\n史官如何对待当事皇帝\n\n开成四年十月，文宗索阅起居注。魏謩坚持，若君主取阅，史官书写时可能回避善恶，反而难取信后代，文宗遂止。这与开成初左右史入阁执笔的恢复相互呼应。","ann chron wei"),
]
for oid,title,subtitle,people,body,keys in topics:
    put("objects",oid,title=title,subtitle=subtitle,people=people,symbol="doc.text",image=None,
        dynasties=["tang"],body=body,note="",sources=evidence(keys))


def event(key,year,month,category,title,body,impact,keys,roles=None,objects=(),reigns=(wen,)):
    era={838:"三",839:"四",840:"五"}[year]
    civil=f"{year}—{year+1}" if month.startswith("十二月") else str(year)
    identifier=eid(key)
    roles=roles or {wen:"在位时所记"}
    put("events",identifier,year=f"开成{era}年{month}（{civil}）",sortYear=year,kind="历史事件",
        category=category,title=title,body=body,impact=impact,people=list(roles),peopleRoles=roles,
        sources=evidence(keys),objects=list(objects))
    for ruler in reigns:
        extend(tables["reignContexts"][ruler],"events",[identifier])


event("shi_attacked",838,"正月5日","政治","李石途中遇袭，次日入朝官员骤减",
      "李石途中遇袭受伤。文宗命备卫搜捕，编年记未获来犯者，次日入朝官员仅九人。",
      "编年归事于仇士良暗遣。宫中嫌疑、实际捕获和此后任免分别有记载。","ann chron shi",
      {wen:"令设防并搜捕",shi:"遇袭后生还",qiu:"史书指为暗遣者"},[])
event("yang_jue_in",838,"正月","政治","杨嗣复、李珏同日入相，原判使如故",
      "杨嗣复仍领盐铁转运，李珏仍判户部。两人于开成三年正月加同平章事。",
      "与李石出镇先后发生于同月。各人何时留京或另领使职，可依制命核查。","ann chron yang jue",
      {wen:"任二人同平章事",yang:"入相兼盐铁转运",jue:"入相仍判户部"},[copper])
event("shi_jingnan",838,"正月","政治","李石请退，改任荆南节度使",
      "李石受袭后屡表请辞。朝廷改命出镇荆南，仍有同平章事衔。",
      "出镇与先前在京处理朝务是不同的职务状态。","ann chron shi",
      {wen:"命李石出镇荆南",shi:"请退后改领荆南"})
event("grain_loan",838,"正月","经济","上年蝗灾地区免欠赋，并由常平仓赈贷",
      "诏对前一年蝗害所及地方免逋赋，令以本处常平仓赈贷。",
      "逋赋为尚未缴清的赋税。诏令另有粮贷，执行时的各地实际数量仍需别据。","ann",
      objects=[famine,"v286_obj_grain"])
event("zong_hangzhou",838,"二月","政治","宰相议李宗闵去留，文宗授杭州刺史",
      "朝廷讨论李宗闵长期在外是否另任。郑覃、陈夷行反对重用，杨嗣复、李珏进言，文宗命宗闵任杭州。",
      "编年连叙争议及任命，本纪系在二月。官职授予与各人的评价可分开看。","ann chron zong",
      {wen:"授李宗闵杭州刺史",zong:"由衡州迁杭州",tan:"反对重用",chen:"参与反对",yang:"参与议官",jue:"参与议官"})
event("selection_reversed",838,"二月","政治","吏部称长定选格不便，请恢复旧格",
      "开成二年修长定选格。次年吏部奏其与旧例多有抵牾、实行不便，文宗准用旧格。",
      "这次调整针对官员铨选。礼部的进士考取限额另有条文。","ann")
event("qingxi",838,"三月","军事","牂柯来兵侵涪州清溪镇，镇兵抵御",
      "编年记三月牂柯来兵至涪州清溪镇，镇兵击退。",
      "这条简记定位到军镇。没有具体兵数、行军道路和后续贸易记录。","chron")
event("music_court",838,"四月","文化","《法曲》改称《仙韶曲》，置仙韶院",
      "文宗纪载改曲名，并以乐官所处另称仙韶院。该年十月又以仙韶乐赐曲江宴。",
      "改名、设置和后续演奏各有记载，曲谱与实际编制并未在本纪完整保存。","ann")
event("genealogies",838,"四月","文化","李衢等进《皇唐玉牒》一百五十卷",
      "李衢与林赞等进所修皇室谱牒。文宗纪以一百五十卷记其规模。",
      "卷数为进呈书的口径。文宗晚年的立储、册礼仍有各次独立文书。","ann",objects=[chronicle,handoff])
event("exam_limit",838,"五月","文化","礼部贡院进士岁限三十人及第",
      "文宗纪记敕令贡院进士举人每年所放不逾三十。",
      "诏书给出规定数，每届实取与补录应按名录再查。","ann",objects=["v285_obj_exam"])
event("palace_released",838,"六月","社会","朝廷放出宫人，送两街寺观安置",
      "文宗纪记出宫人四百八十，送两街寺观安置。",
      "能确认本纪所记人数及安置类型。宫人家世、后续生活和寺观接收分配未逐人留载。","ann")
event("alum_office",838,"六月","经济","晋州平阳院废矾官，相关事务归州县",
      "文宗纪在六月记废平阳院矾官，事务并归州县。",
      "事关征管职务归属。矿业、市场流通和各户负担还需其他材料。","ann")
event("copper_debate",838,"六月","经济","文宗问钱币之弊，杨嗣复、李珏议铜禁",
      "文宗问币轻钱重。杨嗣复主张暂依铜禁，李珏论及江淮以南销钱铸器与现有禁令失行。",
      "本纪记问答，杨嗣复列传有较详的作坊和利润论述。此为奏议，地方价格需要另证。","ann yang",
      {wen:"向宰臣询问钱币",yang:"主张先行铜禁",jue:"论销钱制器及禁令执行"},[copper])
event("yan_zhongwu",838,"七月","军事","殷侑去世，王彦威受命领忠武军",
      "文宗纪记时任陈许节度的殷侑去世，同月命王彦威为忠武军节度使。",
      "一年前王彦威在朝进《供军图》，此条记录的是再任外镇。","ann",
      {wen:"改授忠武节度",yan:"由卫尉卿出镇"},["v286_obj_fees"])
event("en_arrives",838,"七月","文化","日本僧人圆仁到唐，在扬州一带求法",
      "日本文化机构整理圆仁行迹及传世目录，系启程入唐于838年。圆仁在扬州停留数月，抄写、购买经卷并收集法具。",
      "旅程记录和求法目录彼此参照。京都馆藏写本形成于更晚的1095年。","culture diary catalog",
      {wen:"在位时圆仁到唐",en:"随日本使团入唐求法"},[catalogue])
event("riverbank",838,"八月","社会","山南东道等地水潦，朝廷分遣使者宣慰",
      "本纪记堤防溃溢、屋舍与田苗受损，遣两组官员分赴陈许、郑滑、曹濮及山南东道、鄂岳、蕲黄。",
      "诏书保留灾况和诏使分工，地方受助户数无完整记录可核。","ann",objects=[famine])
event("weibo_locust",838,"八月","社会","魏博六州报告蝗害秋苗",
      "本纪记魏博六州蝗害严重。同月条中另有洪涝与遣使。",
      "蝗害和洪灾分地分因。十一月诏书另提灾区存抚赈给。","ann",objects=[famine])
event("heir_review",838,"九月7日","政治","文宗召群臣议废李永，狄兼谟等进谏",
      "文宗在延英提出废储，狄兼谟、韦温等进言。翰林和神策军官也上表。李永归少阳院，身边数十人受处分。",
      "李永此时仍有太子称号，后来亦以太子身份获册谥。关于身边人员的处置，各史详略有别。","ann chron sons wenwei",
      {wen:"召群臣议废储",yong:"经进谏保留储位",wenwei:"参与规劝"},[heir])
event("shence_review",838,"九月","军事","诏神策将吏迁官须先奏，再由中书检勘",
      "开成以来军将常以牒文径报中书。朝廷下诏，改为神策官吏改官须先上奏，再按送到中书的文书检勘。",
      "诏中的流程与长期军中能否遵行，需分别核对。","chron")
event("yiding_reject",838,"九至十月","军事","张璠去世，义武军拒不接纳李仲迁",
      "张璠卒后，朝廷令李仲迁掌义武。军中支持张元益，十月监军报新帅不能进入军镇。",
      "授命已发而未能赴任。后来处分和实际交接另记于十一月。","ann chron",objects=[yiding])
event("yong_dies",838,"十月16日","政治","太子李永在少阳院去世",
      "文宗纪和王起哀册记李永去世于少阳院，之后册谥庄恪。",
      "编年称暴薨，列传载时传中对宫人和妃嫔的指责。材料未能确认具体死因。","ann chron sons lament",
      {wen:"其子李永去世",yong:"死于少阳院",mother:"李永生母",consort:"其事涉及当时传言"},[heir,lament])
event("disaster_order",838,"十一月","经济","朝廷诏水蝗受灾处存抚赈给",
      "本纪十一月载诏，除量减刑责并列例外，亦令本年水蝗所及地区存抚赈给。",
      "这道诏在八月分遣宣慰之后，具体下发方式及到户数量仍需别据。","ann",objects=[famine])
event("yiding_settled",838,"十一月","军事","张元益离定州，朝廷任韩威领义武",
      "朝廷赦先前拥立张元益的军士，张元益离开定州后，韩威获义武节度任命。",
      "军镇实际交接发生在拒纳李仲迁之后，缓征、赦令、离镇及任帅可依编年分读。","ann chron",objects=[yiding])
event("yong_title",838,"十一月24日","文化","郑覃、杨嗣复奉命册谥李永为庄恪",
      "王起哀册记郑覃为册使、杨嗣复为副使，持节为皇太子册谥。",
      "册谥与生前册为太子是不同礼仪。葬礼另在十二月。","sons lament",
      {wen:"命册太子谥号",yong:"获谥庄恪",tan:"为册使",yang:"为副使"},[lament,heir])
event("yong_burial",838,"十二月12日","文化","庄恪太子葬于骊山北原",
      "王起哀册载太子李永于十二月十二日葬在骊山北原庄恪陵。",
      "文献记葬期和所在地区。章陵是后来文宗的陵号。","lament sons",
      {wen:"命行太子葬礼",yong:"葬庄恪陵"},[lament])
event("pei_recalled",838,"十二月","政治","文宗召河东节度使裴度入知政事",
      "裴度因病求归东都，朝廷诏召进京，命狄兼谟继领河东。",
      "召令与裴度次年实际到京各有日期。","ann chron pei",
      {wen:"命裴度入京",pei:"接到回京诏命"})
event("pei_arrives",839,"闰正月","政治","裴度自太原抵京，因病未能入见",
      "裴度到京后归第，文宗遣人往慰问。",
      "上年冬已发召令，抵京系于次年闰正月。","ann chron pei",
      {wen:"遣人问疾",pei:"抵京后在家养病"})
event("han_shi",839,"二月","社会","寒食文宗至通化门观游人",
      "本纪记皇帝临通化门观看游人，又于不同日子在勤政楼观角抵、蹴鞠。",
      "节日与场所可由记录辨认。书中未写出每类人群如何过节。","ann")
event("pei_dies",839,"三月","政治","裴度卒，史书记遗表草稿忧储嗣",
      "裴度去世，编年称文宗向其家询得遗表半稿，其中关切储嗣。",
      "两书在三月日干支上有异文。草稿所述和最终立成美相隔数月。","ann chron pei",
      {wen:"遣人访求遗表",pei:"史书载草稿论储位"},[handoff])
event("en_inventory",839,"四月","文化","圆仁编报在扬州求得的经卷与法具",
      "京都国立博物馆著录记圆仁于开成四年四月汇报所获经书和法具。现藏传本有嘉保二年抄写题记。",
      "记事年代和写本年代分开。目录记137部201卷，经籍的报告年代与写本不同。","catalog culture diary",
      {wen:"在位时求法目录成",en:"汇报扬州所得"},[catalogue])
event("policy_book",839,"五月","文化","文宗询新修《开元政要》，杨嗣复请先参定",
      "文宗向宰臣问及新修读本。杨嗣复建议把书交给宰臣商量，再决定怎样传给后代。",
      "奏对说明编史择例有争论，旧史未在此条系定本颁行日期。","ann",
      {wen:"询问新修读本",yang:"请参定可否"},[chronicle])
event("tan_chen_leave",839,"五月","政治","宰相廷议发生冲突，郑覃、陈夷行罢相",
      "开成四年讨论任官及历年政事，郑覃与杨嗣复等异议。五月郑覃、陈夷行离相职。",
      "也是同朝宰相权责的争执。两书对郑覃罢后所授仆射方向有异文。","ann chron yang jue chen",
      {wen:"调郑覃、陈夷行离相职",tan:"罢知政事",chen:"罢相为吏部侍郎",yang:"参与廷议",jue:"参与廷议"})
event("yao_appointment",839,"六月","政治","姚勖因审狱拟擢郎官，韦温反对",
      "文宗欲因姚勖善于审案而试授职方员外郎。韦温执奏，杨嗣复在六月回应。最终姚勖改授检校职，仍任盐铁推官。",
      "这里的分歧关乎怎样评价司法实务与郎官资格。审案成绩和最后制书可以分辨。","chron wenwei",
      {wen:"改姚勖拟授之职",wenwei:"执奏反对原授",yang:"回答文宗"},
      [])
event("xichuan_flood",839,"七月","社会","西蜀、沧景、淄青先后报水害",
      "本纪当月分记西蜀水害伤稼，以及沧景、淄青发水。",
      "奏报涉及不同地域，不能据此合并成同一洪水过程。","ann",objects=[famine])
event("zhenji_locust",839,"八月","社会","镇冀四州报蝗伤稼",
      "本纪记镇冀等州蝗食庄稼，并记当地野草树叶遭食。",
      "开成三年魏博的六州蝗报属于上年。各次受灾范围以当次记录为准。","ann",objects=[famine])
event("wei_history",839,"十月","文化","魏謩拒绝先呈起居注，文宗作罢",
      "文宗欲取起居注，起居舍人魏謩以史官应直书、君主先阅会使记注有所回避为由坚持不呈。",
      "起居注记录君臣言动。此处的执奏和本纪追记开成初左右史入阁可以对读。","chron wei",
      {wen:"索阅起居注后作罢",wei:"执守记注不呈"},[chronicle,"v286_obj_record"])
event("cheng_heir",839,"十月","政治","文宗诏立侄儿李成美为皇太子",
      "李永死后，文宗诏立陈王成美为太子。成美是敬宗之子，编年另记曾议安王，李珏以为不可。",
      "史书有立储制书。敬宗诸子传明确记载，正式册礼尚未举行。","ann chron heirs",
      {wen:"下诏立储",cheng:"获立皇太子",jing:"成美之父",consort:"编年记建议立安王",jue:"对安王之议持异议"},[handoff])
event("registered_households",839,"年内","经济","户部计当年在册户数近五百万",
      "文宗纪年末载户部计见管户约四百九十九万七千。",
      "这是登记在册的户数。它受行政覆盖和统计口径影响，不可直接换成当年总人口。","ann chron")
event("younger_heir",840,"正月2日","政治","颍王李瀍被立为皇太弟，李成美复为陈王",
      "文宗病重，制书称由颍王李瀍暂摄军国事，李成美复为陈王。",
      "文宗纪载诏命所定名位。武宗纪和编年记两军中尉矫诏改立。二日是改立日，受册还在十四日。","ann chron reign heirs",
      {wen:"在病中",wu:"获立皇太弟",cheng:"复为陈王",qiu:"史载参与矫诏",jue:"反对改储",yang:"奉召入禁中谋监国"},[handoff])
event("wen_dies",840,"正月4日","政治","文宗在大明宫太和殿去世",
      "本纪载文宗正月初四去世，遗诏命皇太弟继位，并由杨嗣复摄冢宰。",
      "即位交接、丧礼、八月葬章陵分别有各自日期。","ann chron reign",
      {wen:"在太和殿去世",wu:"遗诏命继位",yang:"摄冢宰"},[handoff],(wen,wu))
event("cheng_dies",840,"正月6日","政治","陈王李成美、安王李溶与杨贤妃遭赐死",
      "编年载仇士良劝新主赐死三人。武宗纪另记二王死于各自宅邸。",
      "处分发生在文宗去世后、武宗正式受册前。关于谁曾支持安王的追责说法，史书保存不同立场。","chron reign heirs",
      {wu:"在继位交接中作出赐死决定",qiu:"编年记其推动处置",cheng:"被赐死",consort:"被赐死"},[handoff],(wu,))
event("wu_installed",840,"正月14日","政治","武宗在正殿受册",
      "武宗本纪以正月十四日记受册，编年以同日记武宗即位。李瀍是文宗弟，即后来的李炎。",
      "改立皇太弟、文宗崩逝、受册各有时间。会昌元年是次年。","ann chron reign",
      {wu:"受册为帝",wen:"已去世的前帝"},[handoff],(wu,))
event("zhang_tomb",840,"八月","文化","文宗葬于章陵",
      "本纪载文宗去世当年八月葬章陵，所在地按陕西地方志为富平天乳山。",
      "正月去世，八月葬。章陵和太子李永的庄恪陵分属不同地点。","ann chron county site",
      {wu:"在位时葬先帝",wen:"葬章陵"},[lament],(wu,))
rong, jian = "t_lirong_tang", "t_lizongjian_wenzong"
for pid,name,call,summary,parent,keys in [
    (rong,"李溶","安王，唐穆宗之子","长庆初与漳王同册封王。开成末杨贤妃曾建议立他为嗣，文宗问及李珏，这项建议未成。文宗死后遭赐死。","t_muzong","newsons chron reign"),
    (jian,"李宗俭","蒋王，唐文宗第二子","开成二年八月初封蒋王。两唐书宗室传记其父和封王，卒年没有传下。",wen,"sons newsons ann"),
]:
    put("people",pid,name=name,call=call,summary=summary,parent=parent,dynasty="tang",era="唐文宗时期",
        kind="宗室",temple="",reign="",note="",sources=evidence(keys))

event("en_chishan",839,"六月","社会","圆仁抵登州赤山，后来留居法华院",
      "圆仁在山东海岸得到在唐新罗人相助，留居赤山法华院。《行记》记有寺院生活和其后如何请行。",
      "日记还记寺田所得用以供粥饭，并提到冬夏讲经。船舶、庄田和讲经在同一篇行记里相遇。","diary2",
      {en:"留居赤山法华院",wen:"在位时赤山行记"},[catalogue])
event("zhang_family",839,"七月","社会","张元益及其母在义武交接后分别获授官封",
      "编年载张元益任左骁卫将军、其母侯莫陈氏封赵国太夫人。记其母先前劝儿子听从朝廷，并向军中说明。",
      "此次任授和封赐发生在张元益离开定州之后。","chron",objects=[yiding])

chapters = {
    cheng: [
        ("陈王与文宗是什么关系",
         "李成美是唐敬宗之子，文宗是他的叔父。开成二年敬宗几个儿子获封，李成美受封陈王。《旧唐书》封王诏和《新唐书》宗室传所列行序不同，可以稳妥核定父子关系和王号。朝廷给宗室定爵，另有由皇帝选择、颁布立储制命和举行册礼的步骤。", "heirs newsons ann", "@v286_sons_fiefs cheng_heir", [jing,wen,yong]),
        ("李永死后为何再议东宫",
         "文宗长子李永死后，朝臣累月请建储位。文宗另有子李宗俭，史书只记封蒋王等少量信息，卒年失载。编年同时记杨贤妃方案一度提到安王李溶，李珏说不宜。通过史料可以看出讨论过几条宗室支系，但不能据留下的争论就推定每位宗室的意向。", "heirs newsons chron", "yong_dies cheng_heir", [wen,jian,rong,jue]),
        ("立太子制书怎样交代下一步",
         "开成四年十月立李成美为皇太子，本纪系于该月，宗室传也保存制书文字。诏文要求有关官署择日行礼，数月后改储时仍未完成册礼。李永早年立储诏到次年册礼有两道史实可对照，成美的制书和未册记录则显示礼程停在了哪一步。", "heirs ann sons", "@v284_heir_decree @v284_heir_ceremony cheng_heir younger_heir", [wen,jing,yong]),
        ("正月二日留下了哪些不同记载",
         "开成五年初文宗病重。文宗本纪以改立诏报道新名位，称成美复为陈王。武宗本纪和编年补写原拟让成美监国、两军中尉改变继承人和李珏反对的经过。将叙事分开，可以确认成美失去储位、李瀍受皇太弟之命，也保留史书怎样指称诏令形成过程。", "ann chron reign heirs", "cheng_heir younger_heir", [wen,wu,qiu,jue]),
        ("册立诏怎样描述陈王",
         "立储制书称赞陈王的学行，说明朝廷希望由他承担宗庙礼事，也命有司准备册仪。此类制书以宣告任命为目的，读者可以确认它如何界定太子的职分、预定什么仪节。李成美自己的日常讲学、出入和奏对仍少见记载，不能把套用的称功辞逐句视为个人行迹。", "heirs ann", "cheng_heir younger_heir", [jing,wen,wu]),
        ("陈王的最后记载为何还须分日读",
         "文宗正月初四去世，编年初六记陈王成美、安王李溶和杨贤妃遭赐死。武宗本纪记二王死于邸第，武宗十四日受册。事件分别标明前帝的终点、新朝受册和中间的人事处置。敬宗诸子传有陈王遇害的记录，太子之名属于短时立储经历。", "heirs ann chron reign", "wen_dies cheng_dies wu_installed", [wen,wu,rong,consort]),
    ],
    yang: [
        ("新科贡士和主考官怎样相识",
         "杨嗣复与牛僧孺、李宗闵都曾是权德舆主持贡举时的门生。到了宝历元年，杨嗣复自己负责礼部考试，本传记所取贡士六十八人。后来文宗朝又有不同的录取限额。把同科和先后任考官的具体关系查明，才能理解人际往来，录取名单与后来的政见还需分开核对。", "yang ann", "exam_limit yang_jue_in", ["t_niusengru",zong,wen]),
        ("东川、西川与盐铁转运是哪些差遣",
         "文宗朝，杨嗣复先后领剑南东、西川，其后从西川入朝，接办盐铁转运。李固言同年由朝中出领西川。节镇兼领州郡和军务，朝中的盐铁使经手的是另一套财务系统。开成三年杨嗣复受命入相，同时继续主持原使务。几次调动可从本纪、列传找回。", "yang ann chron", "@v286_gu_xichuan yang_jue_in", [wen,"t_liguyan",jue]),
        ("为什么先提禁铜而缓于改法",
         "文宗问钱币轻重。杨嗣复认为直接改动法令可能干扰民间，提出先处置销铜问题。李珏补说相关禁令早已存在，却有人把钱销作器物获利。读这段问答既要留意二人的侧重，也要分清奏议中的价格推算、持续铸钱的成本和当时已知的地方执行。", "yang jue ann", "copper_debate", [wen,jue]),
        ("和陈夷行意见相左时在议什么",
         "陈夷行与杨嗣复在御前争议时，既有具体的人选和职务，也有宰相怎样参议、皇帝如何裁决的问题。开成四年郑覃对近年朝务的评论加深冲突，杨嗣复曾请求退出，后复入朝。同月郑覃、陈夷行离相职。记事保留不同立场，宜沿任命和改授逐项整理。", "ann chron yang chen", "tan_chen_leave yao_appointment", [wen,tan,chen,jue]),
        ("储位争议后哪项职务还能查明",
         "文宗病重，编年把杨嗣复、李珏列在原拟奉李成美监国的人员中。武宗继位后指称各人拥护的对象不同，宰臣则说部分情形难辨。两段分别是病中记事与后来追责。至文宗死时杨嗣复摄冢宰，是本纪尚可查到的丧葬行政安排。", "ann chron reign yang", "cheng_heir younger_heir wen_dies", [wen,wu,cheng,jue]),
        ("从上一朝的执政到下一朝的贬调",
         "武宗受册数月后，杨嗣复罢相；后被外调，并受到对前朝立嗣的追究。史书还记原想加严的处分因宰臣进言而改。执政、罢相、出镇与再贬分属不同安排。沿着他在开成朝主持财务、建议参定官书和办理丧礼的经历，可看到升降之外的具体政务。", "yang chron", "policy_book wen_dies wu_installed", [wen,wu,jue]),
    ],
    jue: [
        ("茶税争议里为何提到贫户",
         "穆宗时王播奏增茶课，李珏为谏官，认为茶在各地早为常用物，若因加税抬价，先受影响的是贫弱家庭。他又谈及价格过高可能影响销量。朝廷未采纳此议。到文宗朝曾另议集中榷茶并随后停新法，可以循年代比较各次税制调整的起因。", "jue old ann", "@v277_tea_rise @v285_tea_stopped", ["t_muzong",wen]),
        ("进入户部以前为何曾外贬",
         "李珏从知制诰、翰林等职做到户部侍郎。太和九年李宗闵获罪后，他受牵连出江州。开成元年才逐步迁移，其后再入户部。任命有制书和本纪可核；人际关系如何影响某一次升降，还要对看当时的奏对。开成三年他和杨嗣复同日被任命为宰相。", "jue ann chron", "@v285_zong_demoted yang_jue_in", [zong,wen,yang]),
        ("钱币为何在作坊被用于铸器",
         "在文宗问钱币的议论中，李珏指出江淮以南有铜器店肆，商贩可能因铜器售价较高而愿将钱销成原料。他认为如果旧禁失行，单靠增加铸钱难免重入销铸的循环。奏对保存了官员怎样解释货币流向及市价，而每个地方是否如此、多少铜钱离开流通，未有完整账册。", "yang jue ann", "copper_debate", [wen,yang]),
        ("宰相进拟官员可以有什么意见",
         "开成四年，文宗谈主管度支者是否可改任户部尚书，陈夷行强调任用由皇帝决定。李珏举唐太宗用相为例，强调大事先由宰相评议、君臣互信。本传另载他谈贞元时地方进奉给民户带来的压力。两场问答把政务分工与钱粮负担连入同一人的仕历。", "jue chron ann", "tan_chen_leave copper_debate", [wen,chen,yang]),
        ("关于立嗣，他在哪两个节点评议",
         "编年记杨贤妃曾拟推安王李溶，文宗问李珏，李珏以为不可。陈王既立，次年文宗病甚，李珏又对于改立皇太弟提出反对。一次是候选未定时的议论，一次是原储位已经有制书后的处置。并读武宗本纪可看到新朝史书怎样回述这两段中的君臣意见。", "jue chron reign heirs", "cheng_heir younger_heir", [wen,wu,cheng,rong]),
        ("文宗章陵和李珏之后的调任",
         "武宗初，李珏仍见于文宗丧礼相关记事。编年称他因担任山陵使时礼车陷落，改任太常卿。后来又外贬，与立嗣的责任指控有所牵连。山陵礼程、职务变化和政治追责各有落点。理解李珏的一生仍可从他给出的茶税、钱币与任人意见进入。", "jue chron reign", "wen_dies zhang_tomb wu_installed", [wen,wu,yang]),
    ],
    wenwei: [
        ("从书判入仕到谏官",
         "韦温传写他早年通过经书考试和书判拔萃，任校书郎，后任右补阙。他的父亲韦绶曾任翰林，传中还记家人自行考验其文书能力。史书对这一段多有品评，可以分出可查的科目和任官，以及作者描绘他从学和侍奉父亲的细节。后来他以言官身份介入几次朝议。", "wenwei", "@v283_cui_review @v283_temple_repair", [wen,"t_cuixuanliang"]),
        ("太庙漏雨为何关乎官署分工",
         "太和五年，太庙有屋漏，文宗最初命内臣组织工役。韦温以宗庙维修应有官署承担为由，建议更派主管官员，文宗改令有司办理。记载分别指出维修需要、原来的命令和进谏后的改变。可据此理解官员关注的不只是补葺结果，也包括任用人员与责任所在。", "wenwei ann", "@v283_temple_repair @v285_taimiao_back", [wen,tan]),
        ("太子侍读如何把礼节放进一日作息",
         "韦温担任侍读，清早到少阳院等待，日中才见太子。他劝李永依礼早起向长辈问候。编年说他辞侍读、守原官；本传还接记他称疾及官职调整。可由两类史料看见侍读怎样就一日作息表达意见，不能从单次交涉推断太子的全部学习安排。", "wenwei chron sons", "@v286_weiwen_steps_down heir_review", [wen,yong,chen]),
        ("为什么又在废太子争论中进言",
         "李永受责时，文宗召见宰相与群官。韦温表示太子年幼，还要考虑皇帝督教是否及时。御史中丞狄兼谟也切谏，后来另有学士、军官进表，太子归少阳院。先前曾规劝其早起，后来又在廷议中申说教育责任。两次话题都有关东宫，所回答的问题不同。", "wenwei chron sons", "@v286_weiwen_steps_down heir_review", [wen,yong]),
        ("同一位官员为何拒绝姚勖入省",
         "姚勖在盐铁系统中曾审疑狱，文宗拟使他试任职方员外郎。韦温主张郎官有既定选用标准，拒绝按原命引其入省。杨嗣复指出通晓实务也应成为任官理由。最终姚勖获授检校衔，仍办盐铁事务。争议可以依原拟职、在廷意见与最后的差遣对照。", "wenwei chron", "yao_appointment", [wen,yang]),
        ("不同朝廷如何重新使用韦温",
         "文宗晚年韦温有尚书右丞等职。武宗时曾再被召为吏部侍郎，后来出任宣歙观察使。列传写他同李德裕在重查官员过失的问题上有争执，也写他曾劝杨嗣复和李珏与李德裕解怨。目前几份传记的重点各异，读者可以按进谏的具体事由和当时的官职串起几次移任。", "wenwei chron", "yao_appointment wu_installed", [wen,wu,yang,jue,dey]),
    ],
    en: [
        ("从日本渡海为什么先到了扬州",
         "圆仁于开成三年随日本使团抵达唐朝。他所求是学习佛法、了解仪轨并收取可带回的典籍。扬州一带是入唐初期重要停留处。唐朝本纪多从皇帝和官府记事，《行记》从远来僧人的行程记录海船、州县交涉和寺院。两类叙事写法不同，却可以放进同一时代。", "diary culture", "en_arrives en_inventory", [wen,dey]),
        ("留在一座城市可以怎样获得经卷",
         "国立文化财机构的说明将扬州所得与日记中的授教、抄写及购买相联系。寺院里能够向师僧请教，买书和抄书又需要出资、备纸与寻找可据的底本。目录列出所得的名目，适合核清卷数，阅读逐日记录则有机会知道同一物品怎样经过不同人的手。", "diary catalog culture", "en_arrives en_inventory", [wen,dey]),
        ("为什么是137部、201卷",
         "开成四年，圆仁汇报在扬州得到的经籍及法具。馆方按内容统计算出经书一百三十七部、二百零一卷，另有约二十种法具。部与卷所在层级不同，一部经书可有多卷；法具另按种类记。数字由目录而来，不能直接概括他此后多年在唐的全部所获。", "catalog culture", "en_inventory", [wen,dey]),
        ("承和五年题名与开成四年报书",
         "馆藏题名沿用承和五年求法目录，指圆仁入唐那一段。馆方把汇报列在翌年四月。现藏写本又有嘉保二年七月抄写题记，说明据前唐院藏本转录。入唐、汇报和写本形成是三个不同日期。能够拿着传世写本回读清单，靠的是后来逐本抄存的过程。", "catalog culture", "en_arrives en_inventory", [wen,dey]),
        ("离开扬州后为何能留在赤山",
         "旅程继续向山东一带展开，圆仁得到在唐新罗人帮助，留居赤山法华院。对他而言，住宿、寻访和继续旅行要经过地方寺院、海边社群与州县交涉。书中的名字和地点来自一个行旅者的记述，能补足本纪较少书写的跨海联系，也保留了观察范围的边界。", "diary2", "en_inventory en_chishan", [wen,dey]),
        ("目录与日记如何接着读下去",
         "在扬州所报目录完成时，圆仁在唐的行程还远未结束。他后来到五台山和长安，留下更多求法和采录的经历。《入唐求法巡礼行记》里所载日期便于跟唐朝的年号相互转换。一本目录集中核对器物和经卷，一部日记保存迁徙和接触过程，二者可各自核查再合读。", "diary2 catalog culture", "en_chishan en_inventory wu_installed", [wen,wu]),
    ],
    yong: [
        ("少阳院的结局能从哪些材料核对",
         "正史都记李永在开成三年秋被议废，群臣进言后仍为太子，十月去世。关于宫中流言，旧书以时传记述，后来的追责无法确定李永实际死因。王起哀册另外列十月十六日去世、十一月册谥和十二月安葬。可确认的礼程与无法证明的宫廷传言宜分别阅读。", "ann chron sons lament", "heir_review yong_dies yong_title yong_burial", [wen,wenwei,tan,yang]),
    ],
    wen: [
        ("文宗最后一年怎样选定继承人",
         "李永去世后，大臣屡次请建东宫。开成四年十月立侄儿李成美为太子，尚未行册礼。次年正月病重时储位发生改变，皇弟李瀍暂摄军国，文宗随后去世。文宗纪、武宗纪和编年对改立过程的措辞各异，受册、前帝丧礼和改元仍各有日期。", "ann reign chron heirs", "cheng_heir younger_heir wen_dies wu_installed", [wu,cheng,jue,qiu]),
    ],
    wu: [
        ("李瀍获立皇太弟到武宗受册",
         "文宗本纪记开成五年正月初二立颍王李瀍为皇太弟。武宗本纪和编年记两军中尉更改先前的立储安排。初四文宗死，武宗本纪记遗诏中柩前即位，十四日又记正殿受册。入继发生在开成五年，次年礼毕改元会昌，可将帝序纪年和年号分开读。", "ann chron reign", "younger_heir wen_dies wu_installed", [wen,cheng,qiu]),
    ],
    wei: [
        ("拒绝文宗索阅起居注的确切月次",
         "编年在开成四年十月记魏謩拒绝把起居注先呈给文宗，与本传说法相合。此事不是开成二年十二月召对左右史的同一次，后一条只追述开成初史官入阁执笔。职位、记录过程与皇帝索看发生在不同时间，三处能够串起来读。", "ann chron wei", "@v286_court_record wei_history", [wen,chen]),
    ],
}

for pid,title in [
    (mother,"王德妃的册封与李永的东宫生涯"),
    (consort,"杨贤妃曾怎样介入储位讨论"),
    (rong,"安王李溶为什么进入储位讨论"),
    (jian,"从蒋王封爵读懂文宗的两个儿子"),
]:
    if pid not in tables["articles"]:
        put("articles",pid,title=title,dek=tables["people"][pid]["summary"],sections=[],sources=[])

chapters.update({
    mother: [
        ("史料如何识别王德妃",
         "《旧唐书》把王德妃列为文宗长子李永的生母。文宗纪留下开成二年八月由昭仪进册德妃的一条命令。读同一人时，册命以前后用的名位可能不同。这里由孩子的本传确认母子关系，再由本纪定位妃号的册授。宫中的生母、实际养育及东宫师傅各有不同记法。","ann sons newsons","@v286_sons_fiefs heir_review",[wen,yong]),
        ("册妃与立太子相隔数年",
         "李永早在太和四年封鲁王，六年得立储诏，七年受册。生母后来册为德妃，两类礼文各有对象，先后差了数年。看母子关系，生母出自皇子的宗室传；讨论立储年次，则制命和受册另可查。王德妃的进册也与杨氏进贤妃见于同月，关系两位宫中人物的名位。","ann sons","@v284_heir_decree @v284_heir_ceremony @v286_sons_fiefs",[yong,wen,consort]),
        ("王妃失宠的说法从哪里来",
         "李永本传将生母宠衰及杨贤妃进谗有关说法写作时传。武宗本纪与编年也提王妃去世，叙述与东宫危机相连，对宫人的口气与细节各有侧重。王德妃本人的话很少留下，具体身心处境无法还原。阅读时宜保留妃号册授、母子关系、死亡叙述和作者归因各自的证据。","sons chron reign","heir_review yong_dies",[wen,yong,consort]),
        ("儿子的讲读另有师傅承担",
         "李永做鲁王时，文宗曾问其王傅，再令庾敬休等兼王府职。立为太子后朝廷还有陈夷行、韦温等分时讲读，韦温在晚年废储议论中又谈到教养责任。所见资料能分清师职、进谏和生母身份。王德妃有没有具体参与这些讲读安排，现存条目无法逐项核对。","sons wenwei chron","@v284_yong_tutors @v286_weiwen_steps_down heir_review",[wen,yong,wenwei,chen]),
        ("李永受追悼的日子如何记录",
         "王起代撰哀册，从李永死于少阳院写到册谥和葬礼。哀册可用于核准获谥庄恪与葬骊山北原，不足以补出王德妃本人的葬地或准确卒日。文宗后来另选敬宗子成美为储，说明正史继续关注继嗣。今天能确认王德妃为生母，也能分别了解她和其子的礼仪记录。","sons lament ann","yong_dies yong_title yong_burial cheng_heir",[yong,wen,cheng]),
    ],
    consort: [
        ("昭容和贤妃在记事里怎样相承",
         "开成二年八月，本纪记由昭容杨氏册为贤妃，同时王氏由昭仪册为德妃。文献以身份、姓氏和册号来指称她们，名字与幼年生活多不详。把任命记在太子出事以前，便可从两人的确切宫廷称号入手，随后再查史书如何叙述围绕东宫发生的争论。","ann sons","@v286_sons_fiefs heir_review",[wen,mother,yong]),
        ("关于李永的指责可靠到哪一步",
         "李永宗室传把杨贤妃担心未来、进谗等细节置于时传中，编年保留相近叙事。文宗召群臣议废，太子最后保留名位并死于少阳院，有事件次序可核。对谁影响谁的揣测和对具体死因的推定，仍超出目前材料。传言应作为同时流传的说法读，和任免、告谥分开。","sons ann chron","heir_review yong_dies yong_title",[wen,yong,mother]),
        ("安王建议如何进入御前议论",
         "李永死后，编年记杨贤妃请立文宗弟安王李溶，文宗询问宰相李珏。李珏不赞成，朝廷最终诏立敬宗子李成美。这个过程记的是谁被提出和什么制书最终颁布，不能从推荐推定安王曾正式获任。不同人提出的方案也和之后病中改立李瀍有所区别。","chron heirs newsons","yong_dies cheng_heir younger_heir",[wen,rong,cheng,jue]),
        ("武宗即位初期发生了什么",
         "两军中尉拥立李瀍之后，开成五年正月初四文宗去世。编年把杨贤妃、安王、陈王遭赐死记在初六。武宗本纪另从杨妃建议立安王的往事解释后来处分。宫中记事的作者掌握的信息不同，可以确认她受到处置，但有关数年前具体意图仍须逐条辨析。","chron reign","wen_dies cheng_dies wu_installed",[wen,wu,rong,cheng]),
        ("后来追究杨嗣复时怎样提到杨妃",
         "杨嗣复传记武宗后来追述立嗣争端，并将杨嗣复与贤妃联系。宰臣答称部分情事难辨。与改立时刻的纪年对照，后来言说的语境已是问责，所述内容不能直接补进文宗生前的奏议。读这一层材料，能看出后来的处罚如何援引旧事，也能划定史书记载的强弱。","yang chron reign","cheng_heir younger_heir cheng_dies",[wen,wu,yang,jue]),
    ],
    rong: [
        ("安王的父兄如何对应",
         "安王李溶为穆宗之子，与敬宗、文宗、后来继位的武宗为兄弟。两唐书所列宗室条能够确认兄弟关系。《新唐书》另记其母姓名与位号没有传下。不同皇帝所封王爵不要单凭称号归到一人，李溶的名字、父亲和文宗末年参与的继承讨论可以互相对照。","newsons chron","cheng_heir younger_heir",[wen,jing,wu]),
        ("与漳王同封何以有助于读史",
         "《新唐书》在穆宗诸子条记长庆初漳王李湊与安王同封。后来李湊牵涉宋申锡案，安王则在开成末才频见于立嗣讨论。同一次册封能确认他们处在同一辈份，后来的案情却有各自时间。将册封和不同朝中的名字先排清楚，可避免把两个兄弟的遭际接成一个故事。","newsons chron","@v283_song_exiled cheng_heir",[wen,wu,consort]),
        ("被推荐为继承人之后有没有成命",
         "杨贤妃建议立李溶，文宗将此事问李珏。编年记李珏认为不可，接下来本纪和宗室传都记正式立储的是敬宗之子李成美。李溶由此出现在议论里，现有史书没有立安王为储的诏书。建议、宰相答复和陈王立储，是三个可从不同记事核对的环节。","chron reign newsons heirs","cheng_heir younger_heir",[wen,cheng,jue,consort]),
        ("十六宅宴饮留下怎样一笔",
         "文宗纪在开成四年六月记皇帝曾到十六宅安王、颍王院宴饮，赐给两人不少财物。编年在交接时也说二王曾受文宗厚待。这个信息说明两位皇弟都进入宫廷活动记录，不能由礼遇倒推出文宗已作出最后的立储决定。后续明确任命还要另看次年正月。","ann chron","cheng_heir younger_heir",[wen,wu]),
        ("安王最后为何又见于武宗本纪",
         "开成五年改立皇太弟，文宗去世后，编年将安王、陈王和杨贤妃一同记入赐死名单。武宗本纪说二王死于宅邸，并回顾先前杨贤妃举荐安王一事。两段可以帮助辨认处分对象、时间和史家的解释。武宗随后受册，安王的遭遇属于这一场交接之间。","chron reign newsons","wen_dies cheng_dies wu_installed",[wen,wu,cheng,consort]),
    ],
    jian: [
        ("蒋王宗俭的名字可在哪里查",
         "《旧唐书》文宗二子条列太子李永和蒋王宗俭，称宗俭为文宗第二子。《新唐书》也将宗俭与李永并列，写李永生母为王德妃，宗俭只记由后宫所生。两种家世记载互相参照，可以确认这位皇子的父亲和王号，尚不足以按生母身世推断其宫廷处境。","sons newsons","@v286_sons_fiefs heir_review",[wen,yong,mother]),
        ("开成二年这次封爵还包括哪些人",
         "开成二年八月，本纪在册德妃、贤妃的记事附近列若干王爵，既有敬宗支系的王子，也有文宗子宗俭。李宗俭称蒋王，李成美受陈王号。后来看两人如何进入同一时期的宗室记录时，先查授爵本身，再按父亲、名号和所据版本辨别两支。","ann sons newsons heirs","@v286_sons_fiefs cheng_heir",[wen,jing,cheng]),
        ("王爵为何与太子册书分别查",
         "宗俭获授王爵的文献与李永获储位的制书不同。李永从鲁王到太子，另有诏命、次年行册礼、侍读安排。可见封为宗室王和获选承继有不同记事。宗俭现存材料集中在王爵和亲属关系，并未见到相当于李永所获的立储文书和东宫讲读记录。","sons ann newsons","@v284_heir_decree @v284_heir_ceremony @v286_sons_fiefs",[wen,yong]),
        ("为什么李永死后史书转去写李成美",
         "李永死后，开成四年出现陈王成美的立储诏，史书记载讨论过安王李溶。蒋王宗俭并未列入这几条留下的任命纪事。《新唐书》注明宗俭卒年失载，在史料不足时，无法由对其他宗室的详细讨论来倒推蒋王确切的生活经历、卒月或是否参与过讨论。","sons newsons heirs chron","yong_dies cheng_heir younger_heir",[wen,yong,rong,cheng]),
        ("沿家族关系还能确认什么",
         "从文宗家族看，宗俭和庄恪太子同父。陈王成美则为敬宗之子，与文宗父子支系要分别查。开成年间的封爵诏给这两支人物定下王号，随后的立储没有消除王族之间的真实亲属关系。读到不同纪传时，可以先用家世和官爵核对人物，再读纪年中的制度变化。相近的称号也可以借当年的封王名单和所记父亲进一步分辨。","sons newsons heirs","@v286_sons_fiefs cheng_heir",[wen,yong,cheng,jing]),
    ],
})

for pid, sections in chapters.items():
    article = tables["articles"][pid]
    prefix = f"{pid}_v287_"
    article["sections"] = [row for row in article["sections"] if not row["id"].startswith(prefix)]
    for index,(title,body,keys,events,people) in enumerate(sections,1):
        article["sections"].append(dict(id=f"{prefix}{index}",title=title,text=body,kind="史实与解读",
                                        people=people,events=[eid(key) for key in events.split()],sources=evidence(keys)))
    extend(article,"sources",[ref for section in article["sections"] for ref in section["sources"]])
    extend(tables["people"][pid],"sources",article["sources"])

period="开成三至五年"
relations = [
    (wen,yang,"开成三年入相并领盐铁转运","授相并问以钱币的皇帝","文宗死后命其摄冢宰。","ann chron yang"),
    (wen,jue,"判户部的宰相","听其议储位与钱币的皇帝","李珏在开成五年反对中途改储。","ann chron jue"),
    (wen,wenwei,"曾任东宫侍读的谏官","听其太庙与东宫进言的皇帝","韦温曾规劝李永日常起居。","wenwei sons chron"),
    (wen,cheng,"敬宗之子，曾立为皇太子","其叔，曾诏立其为储","立储后尚未举行册礼。","heirs ann chron"),
    (wen,en,"在开成三年入唐的日本求法僧","圆仁入唐时在位的皇帝","圆仁于扬州求得经卷并形成目录。","diary catalog culture"),
    (wen,mother,"德妃、太子李永生母","册其为德妃的皇帝","开成二年由昭仪册为德妃。","sons chron"),
    (wen,consort,"贤妃，曾建议以安王为嗣","册其为贤妃、曾听其议嗣的皇帝","去世后的追责说法见编年与武宗纪。","ann chron reign"),
    (wen,rong,"其弟，曾被推荐为继嗣","其兄，在储位讨论中被进言","安王未获立为太子。","newsons chron"),
    (wen,jian,"其第二子，开成二年封蒋王","其父，授其王爵","宗室传缺卒年。","sons newsons"),
    (wu,cheng,"文宗原立的储君，正月复为陈王","同次改储中获立为皇太弟的叔父","随后成美被赐死。","reign heirs chron"),
    (wu,jue,"开成末反对改换储君的宰相","在开成五年获立并受册的皇帝","李珏在武宗初逐渐离开中枢。","chron reign jue"),
    (wu,yang,"文宗朝宰相，曾主丧礼事务","杨嗣复后离中枢时在位的皇帝","两朝交接时一度摄冢宰。","chron reign yang"),
    (wu,en,"记录会昌宗教限制的在唐僧人","会昌宗教政策的颁行者","圆仁的行记保存寺院和僧侣的见闻。","diary4"),
]
pairs={(a,b) for a,b,*_ in relations}
data["associations"]=[row for row in data["associations"]
                      if row["period"] != period or (row["from"],row["to"]) not in pairs]
for a,b,role,inverse,note,keys in relations:
    data["associations"].append({"from":a,"to":b,"role":role,"inverse":inverse,"period":period,"note":note,"sources":evidence(keys)})
for emperor in (wen,wu):
    extend(tables["reignContexts"][emperor],"people",[
        b for a,b,*_ in relations if a == emperor and b in tables["articles"]
    ])
    extend(tables["reignContexts"][emperor],"sources",evidence("ann chron reign"))

for child,parent,kind,keys,note in [
    (cheng,jing,"father","heirs newsons","李成美为唐敬宗之子。"),
    (yong,mother,"mother","sons newsons","李永生母为王德妃。"),
    (jian,wen,"father","sons newsons","蒋王李宗俭为文宗第二子。"),
    (rong,"t_muzong","father","newsons","安王李溶为穆宗之子。"),
]:
    if not any(row["from"]==child and row["to"]==parent and row["kind"]==kind for row in data["familyLinks"]):
        data["familyLinks"].append(dict(**{"from":child,"to":parent},kind=kind,sources=evidence(keys),note=note))
for partner,keys in [(mother,"ann sons"),(consort,"ann reign")]:
    if not any(row["from"]==partner and row["to"]==wen and row["kind"]=="spouse" for row in data["familyLinks"]):
        data["familyLinks"].append(dict(**{"from":partner,"to":wen},kind="spouse",sources=evidence(keys),note="文宗妃。"))

for key,pid_roles,topics,keys in [
    ("v286_sons_fiefs",{jian:"封蒋王",cheng:"封陈王"},[handoff],"sons heirs newsons"),
    ("v286_weiwen_steps_down",{wenwei:"进谏后辞侍读"},[heir],"wenwei"),
    ("v283_temple_repair",{wenwei:"请由有司修奉"},[],"wenwei"),
    ("v286_locust_check",{},[famine],"ann"),
    ("v286_court_record",{},[chronicle],"wei ann"),
    ("v43t_huichang_buddhism",{en:"在行记中记录会昌宗教限制"},[catalogue],"diary4"),
    (eid("cheng_heir"),{rong:"曾被建议为嗣"},[],"newsons"),
    (eid("cheng_dies"),{rong:"遭赐死"},[],"newsons"),
]:
    row=tables["events"][key]
    extend(row,"people",list(pid_roles))
    row.setdefault("peopleRoles",{}).update(pid_roles)
    extend(row,"objects",topics)
    extend(row,"sources",evidence(keys))

put("tombs",eid("tomb_zhangling"),person=wen,title="唐文宗章陵",area="陕西富平 · 天乳山",
    location="陕西省渭南市富平县西北天乳山",status="唐文宗李昂陵寝。开成五年八月葬。",
    body="文宗正月崩于大明宫，武宗受册后继续办理丧礼，八月葬章陵。《富平县志》将地点系在富平天乳山。正史确定陵号与葬期，地方志可核现代地望。\n\n"
         "同在富平，宪宗景陵、代宗元陵和文宗章陵各有自己的陵号与方位。庄恪太子李永早于其父下葬，哀册把他的葬地记在骊山北原。看陵寝时，可先按墓主和下葬年月逐项对应。\n\n"
         "旧志提及章陵陪葬墓，陕西省志注明地望已无考。现有文字足以联系葬事和陵址，墓室内部布局、随葬品及未确认墓位仍缺少相应实物材料。",
    note="地望据陕西地方志，葬期据文宗纪与编年。",sources=evidence("ann chron county site"))
next(row for row in data["sequence"] if row["person"]==wu)["transition"]="文宗病中被立为皇太弟，文宗卒后受册"
data["version"]=261
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
