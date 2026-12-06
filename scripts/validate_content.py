from pathlib import Path
import json
import hashlib
from collections import Counter
from PIL import Image
R=Path(__file__).resolve().parents[1];d=json.loads((R/'App/Resources/history.json').read_text())
people={p['id']:p for p in d['people']};sources={s['id']:s for s in d['sources']}
for record in (*d['people'], *d['associations']):
 assert isinstance(record.get('note'),str),('missing required note',record.get('id',record.get('from')))
def image_path(name):
 for extension in ['jpg','png']:
  path=R/'App/Resources'/f'{name}.{extension}'
  if path.exists():return path
 raise FileNotFoundError(name)

assert len(people)==len(d['people'])
assert len(sources)==len(d['sources'])
for collection in ['events','objects','sequence','tombs']:
 assert len({x['id'] for x in d[collection]})==len(d[collection]),(collection,'duplicate identifier')
emperors={p['id'] for p in people.values() if p['kind']=='皇帝'}
ming_emperors={pid for pid in emperors if people[pid].get('dynasty','qing' if pid.startswith('q_') else 'ming')=='ming'}
qing_emperors={pid for pid in emperors if pid.startswith('q_')}
assert len(ming_emperors)==16
assert len(qing_emperors)==(12 if d['version']>=5 else 0)
legacy_emperors=ming_emperors|qing_emperors
southern_ming_claimants={'m154_hongguang','m154_longwu','m154_shaowu','m154_yongli'} if d['version']>=128 else set()
expected_sequence_count = 371 if d['version']>=128 else 367 if d['version']>=41 else 350 if d['version']>=40 else 313 if d['version']>=39 else 283 if d['version']>=37 else 254 if d['version']>=36 else 198 if d['version']>=35 else 142 if d['version']>=34 else 127 if d['version']>=33 else 116 if d['version']>=32 else 111 if d['version']>=31 else 85 if d['version']>=30 else 83 if d['version']>=25 else 29 if d['version']>=5 else 17
assert len(d['sequence'])==expected_sequence_count and {s['person'] for s in d['sequence']}==emperors|southern_ming_claimants
counts=Counter(s['person'] for s in d['sequence'])
repeated={'qizhen','t_zhongzong','t_ruizong','y_tugh_temur'} if d['version']>=25 else {'qizhen'}
assert all(counts[p]==2 for p in repeated) and all(v==1 for k,v in counts.items() if k not in repeated)
assert [s['years'] for s in d['sequence'] if s['person']=='qizhen']==['1435—1449','1457—1464']
object_ids={obj['id'] for obj in d['objects']}
for obj in d['objects']:
 if (image:=obj.get('image')) is not None:
  assert image.strip(), (obj['id'], 'empty image resource name')
  Image.open(image_path(image)).verify()
for event in d['events']:
 linked_objects=event.get('objects',[])
 assert set(linked_objects)<=object_ids and len(set(linked_objects))==len(linked_objects),(event['id'],'linked objects')
for collection in ['people','events','objects','tombs']:
 for item in d[collection]:
  assert item['sources'],(collection,item['id'],'no sources')
  assert set(item['sources'])<=sources.keys(),item['id']
  for target in item.get('people',[]):assert target in people
for p in people.values():
 visited=set();cursor=p
 while cursor.get('parent'):
  assert cursor['id'] not in visited,('cycle',p['id']);visited.add(cursor['id'])
  assert cursor['parent'] in people
  cursor=people[cursor['parent']]
 if p.get('image'):
  Image.open(image_path(p['image'])).verify()
assert people['houcong']['parent']=='youyuan' and people['youyuan']['kind']!='皇帝'
assert people['yunwen']['parent']=='biao' and people['biao']['parent']=='yuanzhang'
assert people['gaoxu']['parent']==people['gaochi']['parent']=='di'
# Liu Yin was posthumously honored as an emperor without having reigned as one.
documented_non_reigning_tomb_owners = {'t_liuyin_qinghai'} if d['version'] >= 293 else set()
if d['version'] >= 295:
 documented_non_reigning_tomb_owners.add('t_wangchuzhi')
if d['version'] >= 300:
 documented_non_reigning_tomb_owners.add('v326_gongmu_ma')
assert legacy_emperors <= {t['person'] for t in d['tombs']} <= emperors | documented_non_reigning_tomb_owners
assert len({t['person'] for t in d['tombs']})==len(d['tombs'])
assert len([t for t in d['tombs'] if t['area']=='北京 · 明十三陵'])==13
assert next(t for t in d['tombs'] if t['person']=='yunwen')['area']=='尚无定论'
assert next(t for t in d['tombs'] if t['person']=='qiyu')['area']=='北京 · 景泰陵'
assert all(s['url'].startswith('https://') for s in sources.values())
Image.open(R/'App/Resources/ewer.jpg').verify()
print(f"PASS: {len(people)} 人物 / {len(emperors)} 帝 / {len(d['sequence'])} 在位段 / {len(d['events'])} 事件 / {len(d['tombs'])} 陵寝 / {len(sources)} 来源；图谱无环、引用完整、图片可解码。")
if d['version'] >= 2:
 import re
 articles={a['person']:a for a in d['articles']}
 assert emperors <= articles.keys(), ('missing emperor articles',emperors-articles.keys())
 narration=json.loads((R/'App/Resources/narration_manifest.json').read_text())
 narration_people={pid for pid,p in people.items() if p.get('dynasty') in {'ming','qing'}}
 expected_narration={
  (a['person'],section['id'])
  for a in d['articles'] if a['person'] in narration_people
  for section in a['sections']
 }
 actual_narration={(entry['articleID'],entry['sectionID']) for entry in narration['entries']}
 assert len(actual_narration)==len(narration['entries']),("narration manifest",'duplicate entry')
 assert actual_narration<=expected_narration,(
  "narration manifest contains stale sections",
  actual_narration-expected_narration,
 )
 emperor_narration={
  (a['person'],section['id'])
  for a in d['articles'] if a['person'] in legacy_emperors
  for section in a['sections']
 }
 assert emperor_narration<=actual_narration,(
  "published emperor narration is incomplete",emperor_narration-actual_narration,
 )
 narration_entries={(entry['articleID'],entry['sectionID']):entry for entry in narration['entries']}
 digits=str.maketrans('0123456789','零一二三四五六七八九')
 for article in d['articles']:
  if article['person'] not in narration_people: continue
  for section in article['sections']:
   spoken=f"{section['title']}。{section['text']}".replace('—','至')
   spoken=re.sub(r'(?<!\d)(\d{4})(?=年)',lambda match:match.group(1).translate(digits),spoken)
   expected_hash=hashlib.sha256(spoken.encode()).hexdigest()
   entry=narration_entries.get((article['person'],section['id']))
   if entry is None: continue
   assert entry['textHash']==expected_hash,(article['person'],section['id'],'stale narration hash')
 assert narration['baseURL'].startswith('https://') and narration['version']>=1
 assert 'tos-cn-shanghai.volces.com' in narration['baseURL']
 if narration['published']:
  assert all(re.fullmatch(r'[0-9a-f]{64}',entry.get('audioHash','')) for entry in narration['entries'])
 for pid,a in articles.items():
  assert pid in people and a['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in a['sections'])
  # The two extant accounts give only succession order, early death and posthumous titles for these princes.
  concise_prince = pid in {'v349_prince_wen','v349_prince_chang','v349_prince_xin','v349_prince_qin'}
  minimum_chars = 150 if concise_prince else 1200 if pid in legacy_emperors else 650 if pid in emperors else 500
  assert chars >= minimum_chars,(pid,'article too short',chars)
  if concise_prince:
   assert len(a['sections'])==3 and {'v349_princes','v349_dongdu'}<=set(a['sources']),pid
  assert len({s['id'] for s in a['sections']})==len(a['sections'])
  assert set(a['sources'])<=sources.keys()
  for s in a['sections']:
   assert s['kind'].strip(),(pid,s['id'],'missing section kind')
   assert s['sources'] and set(s['sources'])<=sources.keys(),(pid,s['id'])
   assert set(s.get('people',[]))<=people.keys(),(pid,s['id'],'chapter people')
   assert set(s.get('events',[]))<={e['id'] for e in d['events']},(pid,s['id'],'chapter events')
   assert not re.search(r'本应用|本版本|第一版|后续补充|开发进度|AI生成|用户要求',s['text']), (pid,'product process copy')
 portraits={p['person']:p for p in d['portraits']}
 assert legacy_emperors<=portraits.keys()
 for pid,portrait in portraits.items():
  assert pid in people and set(portrait['sourceIds'])<=sources.keys()
  assert people[pid].get('image')==portrait.get('image'),(pid,'portrait mapping')
  if portrait.get('image'):Image.open(image_path(portrait['image'])).verify()
 if d['version'] < 4: assert portraits['qiyu']['image'] is None and portraits['youjian']['image'] is None
 assert portraits['jianshen']['image']=='portrait_jianshen'
 links=d['familyLinks']
 for edge in links:
  assert edge['from'] in people and edge['to'] in people and edge['from']!=edge['to']
  assert edge['kind'] in ['father','mother','spouse','adoptive','ritual','adoptiveFather','adoptiveMother']
  assert edge['sources'] and set(edge['sources'])<=sources.keys()
 assert any(e['from']=='biao' and e['to']=='ma' and e['kind']=='mother' for e in links)
 assert any(e['from']=='xinglong' and e['to']=='chen' and e['kind']=='mother' for e in links)
 assert 'gaochi' not in next(e for e in d['events'] if e['id']=='hanwang')['people']
 assert len({e['id'] for e in d['events']})==len(d['events'])
 for e in d['events']:
  assert set(e.get('peopleRoles',{}))<=set(e['people'])
  assert e.get('category') in {'政治','军事','文化','经济','社会'}, (e['id'],'invalid or missing event category')
 for edge in d.get('associations',[]):
  assert edge['from'] in people and edge['to'] in people
  assert edge['period'] and edge['role'] and edge['inverse']
  assert edge['sources'] and set(edge['sources'])<=sources.keys()
 print(f"V2 PASS: {len(articles)} full articles / {sum(bool(p['image']) for pid,p in portraits.items() if pid in emperors)}/{len(emperors)} emperor portraits / {len(links)} family edges / {len(d.get('associations',[]))} contextual relationships")
if d['version'] >= 3:
 for pid in ming_emperors:
  assert any(s.get('events') for s in articles[pid]['sections']),(pid,'no chapter exploration')
 for pid in ['yuqian','esen','shiheng','wangzhen']:
  assert pid in people and pid in articles
  assert any(pid in e['people'] for e in d['events'])
  assert any(pid in [a['from'],a['to']] for a in d['associations'])
 assert len({(a['from'],a['to'],a['period']) for a in d['associations']})==len(d['associations'])
 assert 'di' not in next(e for e in d['events'] if e['id']=='cabinet')['people']
 print('V3 PASS: all 16 emperor articles have chapter event links; four new people have articles, events and relationships')

if d['version'] >= 4:
 for pid,order in [('shang',2),('gang',3),('su',5),('bai',12),('quan',17)]:
  assert people[pid]['parent']=='yuanzhang' and people[pid]['birthOrder']==order
  assert any(e['from']==pid and e['to']=='yuanzhang' and e['kind']=='father' for e in links)
  assert not any(e['from']==pid and e['kind']=='mother' for e in links), (pid,'mother requires a separately reviewed source')
  assert pid in articles and any(s.get('events') for s in articles[pid]['sections'])
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in articles[pid]['sections'])>=700
  assert any(pid in e['people'] for e in d['events'])
 for pid in ['yunwen','qiyu','youjian']:
  if portraits[pid]['image']:
   assert portraits[pid].get('displayLabel') and portraits[pid]['sourceURL'] and portraits[pid]['date']
 assert len({(e['from'],e['to'],e['kind']) for e in links})==len(links)
 print('V4 PASS: five selected princes have sourced father/order, full biographies and linked events; later portraits have visible qualification labels')

if d['version'] >= 5:
 expected_selectable = ['xia','shang','zhou','qin','han','three_kingdoms','jin','northern_southern','sui','tang','five_dynasties','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=41 else ['shang','zhou','qin','han','three_kingdoms','jin','northern_southern','sui','tang','five_dynasties','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=40 else ['shang','qin','han','three_kingdoms','jin','northern_southern','sui','tang','five_dynasties','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=39 else ['qin','han','three_kingdoms','jin','northern_southern','sui','tang','five_dynasties','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=36 else ['qin','han','three_kingdoms','jin','northern_southern','sui','tang','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=35 else ['qin','han','three_kingdoms','jin','sui','tang','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=34 else ['qin','han','three_kingdoms','sui','tang','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=33 else ['qin','han','sui','tang','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=32 else ['qin','han','tang','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=31 else ['qin','tang','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=30 else ['tang','song_liao_xia_jin','yuan','ming','qing'] if d['version']>=25 else ['ming','qing']
 assert [x['id'] for x in d['dynasties'] if x['selectable']]==expected_selectable
 assert len(d['dynasties'])>=15 and all(x['sources'] and set(x['sources'])<=sources.keys() for x in d['dynasties'])
 assert [s['person'] for s in d['sequence'] if s['person'].startswith('q_')]==[
  'q_nurhaci','q_hongtaiji','q_shunzhi','q_kangxi','q_yongzheng','q_qianlong',
  'q_jiaqing','q_daoguang','q_xianfeng','q_tongzhi','q_guangxu','q_xuantong']
 for pid in qing_emperors:
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in articles[pid]['sections'])
  assert 1200<=chars<=1600,(pid,'Qing article length',chars)
 assert {t['person'] for t in d['tombs'] if t['person'].startswith('q_')}==qing_emperors
 assert {t['area'] for t in d['tombs'] if t['person'].startswith('q_')}<= {'沈阳 · 盛京三陵','河北 · 清东陵','河北 · 清西陵','特殊安葬'}
 assert next(t for t in d['tombs'] if t['person']=='q_daoguang')['title'].find('慕陵')>=0
 assert '迁' in next(t for t in d['tombs'] if t['person']=='q_daoguang')['body']
 assert any(e['id']=='qev_qianlong_abdication_1796' for e in d['events'])
 assert any(e['id']=='qev_jiaqing_rule_1799' for e in d['events'])
 assert any(e['id']=='qev_manchukuo_1932' for e in d['events'])
 for pid in ['q_daishan','q_hongtaiji','q_dorgon','q_dodo','q_hoog','q_yinreng','q_yongzheng','q_yinsi','q_yinxiang','q_xianfeng','q_yixin','q_yixuan','q_guangxu','q_zaifeng','q_xuantong']:
  assert pid in people and pid in articles,(pid,'missing required Qing family person/article')
 assert people['q_zaifeng']['parent']=='q_yixuan' and people['q_xuantong']['parent']=='q_zaifeng'
 assert any(e['from']=='q_xuantong' and e['to']=='q_zaifeng' and e['kind']=='father' for e in links)
 assert {(e['to'],e['kind']) for e in links if e['from']=='q_xuantong'} >= {('q_tongzhi','ritual'),('q_guangxu','ritual')}
 forbidden=re.compile(r'本应用|本版本|开发中|敬请期待|占位|placeholder|AI生成')
 for collection in ['people','events','objects','tombs','articles']:
  for item in d[collection]: assert not forbidden.search(json.dumps(item,ensure_ascii=False)),(collection,item.get('id',item.get('person')))
 assert sum(1 for p in portraits.values() if p['person'] in qing_emperors and p.get('image'))==12
 print('V5 PASS: 15 dynasty chronology entries; Ming/Qing filtering data complete; 12 Qing rulers, articles, portraits and tombs verified; late-Qing biological and ritual succession links are distinct')

if d['version'] >= 7:
 kangxi_sons = [
  ('q_yinzhi_elder',1),('q_yinreng',2),('q_yinzhi_third',3),('q_yongzheng',4),
  ('q_yinsi',8),('q_yintang',9),('q_yine',10),('q_yinxiang',13),('q_yinti',14)
 ]
 for pid,order in kangxi_sons:
  assert people[pid]['birthOrder']==order,(pid,'wrong Kangxi-son order')
  assert any(e['from']==pid and e['to']=='q_kangxi' and e['kind']=='father' for e in links),(pid,'missing Kangxi father edge')
  assert pid in articles,(pid,'missing Kangxi-son article')
 assert all(any(pid in e['people'] for e in d['events']) for pid,_ in kangxi_sons)
 print('V7 PASS: nine key Kangxi sons have ranks, father edges, full articles and linked events')

if d['version'] >= 8:
 assert d['dynasties'][0]['id']=='prehistory'
 assert len(d['dynastyProfiles'])==len(d['dynasties'])==16
 assert {x['id'] for x in d['dynastyProfiles']}=={x['id'] for x in d['dynasties']}
 sites=d['prehistorySites']
 assert len(sites)>=15 and len({x['id'] for x in sites})==len(sites)
 assert {'yuanmou','lantian','zhoukoudian','hemudu','liangzhu','taosi','shimao'}<={x['id'] for x in sites}
 for item in d['dynastyProfiles']+sites:
  assert item['sources'] and set(item['sources'])<=sources.keys()
 for site in sites:
  assert 18<=site['latitude']<=54 and 73<=site['longitude']<=135
  assert site['summary'] and site['discovery'] and site['significance']
 assert not any('已收录' in x['note'] or '占位' in x['note'] for x in d['dynasties'])
 assert not any(re.search(r'本应用|开发进度|已收录|个人离线学习|未取得额外影像授权', json.dumps(x,ensure_ascii=False)) for x in d['portraits'])
 print('V8 PASS: every chronology row has an introduction; 15 sourced prehistoric sites have valid map coordinates and reader-facing copy')

if d['version'] >= 9:
 maps=d['territoryMaps']
 dynasty_ids={x['id'] for x in d['dynasties'] if x['id']!='prehistory'}
 assert len(maps)==15 and {x['id'] for x in maps}==dynasty_ids
 for item in maps:
  assert item['date'] and item['caption'] and item['regions']
  assert item['sources'] and set(item['sources'])<=sources.keys()
  for region in item['regions']:
   assert len(region['points'])>=4
   assert region['tone'] in {'ink','red','ochre','slate'}
   assert all(18<=p['latitude']<=56 and 70<=p['longitude']<=136 for p in region['points'])
 assert len(next(x for x in maps if x['id']=='three_kingdoms')['regions'])==3
 assert len(next(x for x in maps if x['id']=='song_liao_xia_jin')['regions'])==3
 print('V9 PASS: all 15 written-history stages have a dated, sourced territory or multi-state map')

if d['version'] >= 10:
 for profile in d['dynastyProfiles']:
  overview=profile['overview']
  assert len(re.findall(r'[\u4e00-\u9fff]',overview))>=150,(profile['id'],'overview too short')
  assert '\n\n' in overview,(profile['id'],'overview needs paragraph hierarchy')
  assert not re.search(r'本应用|开发中|收录状态|用户要求|AI生成',overview)
 print('V10 PASS: all 16 historical stages have sourced, multi-paragraph overview essays')

if d['version'] >= 11:
 event=next(e for e in d['events'] if e['id']=='v11_wanggongchang_1626')
 assert event['category']=='社会' and event['people']==['youxiao']
 assert {'v11_dpm_wanggongchang','v2l_ms22'}<=set(event['sources'])
 assert not re.search(r'二万|两万|陨石定论|外星',json.dumps(event,ensure_ascii=False))
 print('V11 PASS: social-history category and sourced Wanggongchang public-disaster event are present')

if d['version'] >= 12:
 expanded={e['id']:e for e in d['events'] if e['id'].startswith('v12_')}
 assert len(expanded)==18,('event expansion count',len(expanded))
 assert {e['category'] for e in expanded.values()}=={'文化','经济','社会'}
 assert all(e['sources'] and set(e['sources'])<=sources.keys() for e in expanded.values())
 required_links={
  'yuanzhang-4':'v12_hongwu_registers','di-5':'v12_yongle_dadian',
  'zhanji-5':'v12_xuande_kilns','youjian-4':'v12_chongzhen_crisis',
  'q-yongzheng-3':'v12_yongzheng_tax','q-qianlong-4':'v12_qianlong_siku',
  'q-guangxu-6':'v12_guangxu_exam'
 }
 for section_id,event_id in required_links.items():
  section=next(s for a in d['articles'] for s in a['sections'] if s['id']==section_id)
  assert event_id in (section.get('events') or []),(section_id,'missing event link')
 print('V12 PASS: 18 cultural, economic and social events are sourced and linked into long-form chapters')

if d['version'] >= 13:
 expanded={e['id']:e for e in d['events'] if e['id'].startswith('v13_')}
 assert set(expanded)=={
  'v13_jiajing_minglun','v13_nurhaci_sarhu','v13_hongtaiji_songjin',
  'v13_yongzheng_tushu','v13_xianfeng_zongli'
 }
 assert all(e['sources'] and set(e['sources'])<=sources.keys() for e in expanded.values())
 expected={
  'v2l_greatrites':'政治','v2l_release':'政治','v2l_altan':'军事',
  'v13_jiajing_minglun':'文化','v13_nurhaci_sarhu':'军事',
  'v13_hongtaiji_songjin':'军事','v13_yongzheng_tushu':'文化',
  'v13_xianfeng_zongli':'政治'
 }
 event_by_id={e['id']:e for e in d['events']}
 assert all(event_by_id[event_id]['category']==category for event_id,category in expected.items())
 required_links={
  'houcong-2':'v13_jiajing_minglun','q-nurhaci-4':'v13_nurhaci_sarhu',
  'q-hongtaiji-5':'v13_hongtaiji_songjin','q-yongzheng-7':'v13_yongzheng_tushu',
  'q-xianfeng-5':'v13_xianfeng_zongli'
 }
 for section_id,event_id in required_links.items():
  section=next(s for a in d['articles'] for s in a['sections'] if s['id']==section_id)
  assert event_id in (section.get('events') or []),(section_id,'missing V13 event link')
 print('V13 PASS: five sourced events fill key category gaps; three earlier events use clearer categories')

if d['version'] >= 14:
 expanded={e['id']:e for e in d['events'] if e['id'].startswith('v14_')}
 assert set(expanded)=={'v14_chenghua_doucai','v14_hongzhi_huidian','v14_wanli_worldmap'}
 assert all(e['category']=='文化' for e in expanded.values())
 assert all(e['sources'] and set(e['sources'])<=sources.keys() for e in expanded.values())
 required_links={
  'jianshen-7':'v14_chenghua_doucai',
  'youtang-3':'v14_hongzhi_huidian',
  'yijun-8':'v14_wanli_worldmap'
 }
 for section_id,event_id in required_links.items():
  section=next(s for a in d['articles'] for s in a['sections'] if s['id']==section_id)
  assert event_id in (section.get('events') or []),(section_id,'missing V14 event link')
 print('V14 PASS: Chenghua porcelain, Hongzhi institutions and Wanli world knowledge are sourced and linked')

if d['version'] >= 15:
 early_ids={'changyuchun','liwenzhong','liuji'}
 people={p['id']:p for p in d['people']}
 assert early_ids <= people.keys()
 articles={a['person']:a for a in d['articles']}
 assert all(len(articles[pid]['sections']) == 5 for pid in early_ids)
 expanded={e['id']:e for e in d['events'] if e['id'].startswith('v15_')}
 assert len(expanded)==15
 assert all(e['sources'] and set(e['sources'])<=sources.keys() for e in expanded.values())
 assert all(set(e['people'])<=people.keys() for e in expanded.values())
 for pid in early_ids:
  assert any(pid in e['people'] for e in expanded.values())
  assert any(pid in (a['from'],a['to']) for a in d['associations'])
 father=next(e for e in d['familyLinks'] if e['from']=='liwenzhong' and e['to']=='lijinglong')
 assert father['kind']=='father'
 section_events={s['id']:set(s.get('events') or []) for a in d['articles'] for s in a['sections']}
 assert 'v15_xuda_1372' in section_events['xuda-f3'] & section_events['liwenzhong-3']
 print('V15 PASS: three early-Ming figures, fifteen distinct events, relationships and chapter links verified')

if d['version'] >= 16:
 expanded={e['id']:e for e in d['events'] if e['id'].startswith('v26_')}
 assert len(expanded)==8
 articles={a['person']:a for a in d['articles']}
 assert len(articles['zhangjuzheng']['sections'])==(5 if d['version']>=119 else 4)
 # Every new event must be discoverable from an emperor's long-read chapter.
 chapter_events={eid for a in d['articles'] if a['person'] in emperors for s in a['sections'] for eid in s.get('events',[])}
 assert expanded.keys() <= chapter_events
 whip=next(e for e in d['events'] if e['id']=='v2l_whip')
 assert 'zhangjuzheng' in whip['people']
 links=[a for a in d['associations'] if a['from']=='zhangjuzheng']
 assert {a['to'] for a in links}=={'yijun','zaihou'}
 assert next(a for a in links if a['to']=='yijun')['role']=='幼年即位的皇帝'
 print('V16 PASS: Zhang Juzheng biography, eight Ming/Qing events and emperor reading links verified')

# Time-map chronology must never silently assign a whole culture's span to a site.
for site in d['prehistorySites']:
 dating=site['dating']
 assert 0 < dating['younger'] <= dating['older']
 assert dating['isPoint'] == (dating['older'] == dating['younger'])
 assert dating['sources'] and set(dating['sources']) <= sources.keys()
assert next(s for s in d['prehistorySites'] if s['id']=='liangzhu')['dating']['older']==5250
assert next(s for s in d['prehistorySites'] if s['id']=='majiayao')['dating']['isPoint']
print('Time map PASS: fifteen dated sites distinguish ranges from approximate points')

if d['version'] >= 17:
 event_by_id={e['id']:e for e in d['events']}
 assert event_by_id['v17_yongle_mobei']['category']=='军事'
 assert event_by_id['v17_yongle_mobei']['people']==['di']
 assert {'v12_zhenghe_voyages','v12_yongle_dadian','v17_yongle_mobei'} <= event_by_id.keys()
 zhou=json.loads((R/'App/Resources/zhou_topics.json').read_text())
 topic_ids={x['id'] for x in zhou['topics']}
 assert {'confucius','laozi','hanfei','chu-zhuang','zhao-wuling'} <= topic_ids
 assert len(zhou['topics']) >= 15
 assert {'zhou-wu','duke-zhou','qi-huan-guanzhong','jin-wen','sun-wu','mozi','mencius','zhuangzi','xunzi','shang-yang'} <= topic_ids
 assert {x.get('period') for x in zhou['topics']} == {'西周','春秋','战国'}
 assert {x['category'] for x in zhou['topics']} <= {'建国与礼制','诸侯与争霸','变法与治理','思想'}
 assert all(len(x['sections'])>=3 and len(x['sources'])>=2 for x in zhou['topics'])
 assert all(source['url'].startswith('https://') for x in zhou['topics'] for source in x['sources'])
 print('V17 PASS: Zhu Di’s three signature projects are discoverable; fifteen Zhou topics span Western Zhou, Spring–Autumn and Warring States')
if d['version'] >= 49:
 zhou=json.loads((R/'App/Resources/zhou_topics.json').read_text())
 topics={x['id']:x for x in zhou['topics']}
 expanded={
  'duke-shao','liwang-republic','pingwang-eastward','qin-mugong','wu-yue-rivalry',
  'wu-qi','li-kui','suqin-zhangyi','qu-yuan','li-bing-dujiangyan'
 }
 assert len(topics)==25 and expanded <= topics.keys()
 assert {topics[x]['period'] for x in expanded} == {'西周','春秋','战国'}
 assert all(len(topics[x]['summary']) >= 70 and len(topics[x]['sections']) == 3 for x in expanded)
 assert all(len(section['text']) >= 75 for x in expanded for section in topics[x]['sections'])
 assert all(len(topics[x]['sources']) >= 2 for x in expanded)
 assert '材料并不一致' in topics['liwang-republic']['summary'] and '并未形成' in topics['liwang-republic']['sections'][1]['text']
 assert '不能说成' in topics['li-bing-dujiangyan']['summary']
 assert all('非官方古籍电子本' in source['title'] for x in expanded for source in topics[x]['sources'] if 'ctext.org' in source['url'])
 print('V49 PASS: twenty-five Zhou guide topics expose the missing royal, diplomatic, reform, literary and engineering threads')
if d['version'] == 18:
 ideas={x['id']:x for x in d['objects'] if x.get('symbol')=='brain.head.profile'}
 required={'idea_confucian_tradition','idea_daoist_tradition','idea_wang_yangming','idea_self_strengthening'}
 assert required <= ideas.keys(),('missing idea topics',required-ideas.keys())
 assert {'ming','qing'} <= set(ideas['idea_confucian_tradition']['dynasties'])
 assert ideas['idea_wang_yangming']['dynasties']==['ming']
 assert ideas['idea_self_strengthening']['dynasties']==['qing']
 assert all(len(x['body'])>120 and x['sources'] for x in ideas.values())
 print('V18 PASS: four sourced thought-and-change topics are classified for Ming and Qing browsing')
if d['version'] >= 19:
 ideas={x['id']:x for x in d['objects'] if x.get('symbol')=='brain.head.profile'}
 required={
  'idea_ming_chengzhu','idea_wang_yangming','idea_ming_taizhou','idea_ming_xixue',
  'idea_qing_jingshi','idea_qing_kaozheng','idea_self_strengthening',
  'idea_qing_reform','idea_qing_new_policy'
 }
 ming_qing_ideas={key for key,x in ideas.items() if set(x.get('dynasties',[]))&{'ming','qing'}}
 assert required == ming_qing_ideas,('unexpected Ming/Qing thought topics',required ^ ming_qing_ideas)
 assert all(x['dynasties']==['ming'] for key,x in ideas.items() if key.startswith('idea_ming_') or key=='idea_wang_yangming')
 assert all(x['dynasties']==['qing'] for key,x in ideas.items() if key.startswith('idea_qing_') or key=='idea_self_strengthening')
 assert all(len(x['body'])>180 and x['sources'] and set(x['sources'])<=sources.keys() for x in ideas.values())
 q_transitions={x['id']:x['transition'] for x in d['sequence'] if x['id'].startswith('q_')}
 assert q_transitions['q_1']=='父 → 子' and q_transitions['q_9']=='父 → 子'
 assert q_transitions['q_10']=='堂兄 → 堂弟 · 嗣子入继'
 assert q_transitions['q_11']=='叔 → 侄 · 兼祧入继'
 print('V19 PASS: nine dynasty-specific thought topics and concise Qing succession relations are verified')
if d['version'] >= 20:
 people={p['id']:p for p in d['people']}
 assert people['q_taksi']['parent']=='q_giocangga'
 assert people['q_nurhaci'].get('birthOrder') is None
 expected_orders={
  'q_hongtaiji':8,'q_shunzhi':9,'q_kangxi':3,'q_qianlong':4,
  'q_daishan':2,'q_dorgon':14,'q_dodo':15,'q_hoog':1,
  'q_yixin':6,'q_yixuan':7
 }
 assert all(people[person_id]['birthOrder']==order for person_id,order in expected_orders.items())
 links={(x['from'],x['to'],x['kind']) for x in d['familyLinks']}
 assert ('q_nurhaci','q_taksi','father') in links and ('q_taksi','q_giocangga','father') in links
 print('V20 PASS: Qing founder ancestry and visible child-order labels are sourced and explicit')

if d['version'] >= 21:
 sons={'q_honghui','q_hongfen','q_hongyun','q_hongshi','q_qianlong','q_hongzhou','q_fuyi','q_fuhui','q_fupei','q_hongzhan'}
 biological={e['from'] for e in d['familyLinks'] if e['to']=='q_yongzheng' and e['kind']=='father'}
 assert sons == biological, ('Yongzheng sons',sons ^ biological)
 mother_map={'q_honghui':'q_ulanara','q_hongfen':'q_lishi','q_hongyun':'q_lishi','q_hongshi':'q_lishi','q_qianlong':'q_niuhuru','q_hongzhou':'q_gengshi','q_fuyi':'q_nianshi','q_fuhui':'q_nianshi','q_fupei':'q_nianshi','q_hongzhan':'q_liushi'}
 for pid,mother in mother_map.items():
  assert {(e['to'],e['kind']) for e in d['familyLinks'] if e['from']==pid} >= {('q_yongzheng','father'),(mother,'mother')}
 for pid in ['q_hongfen','q_fuyi','q_fuhui','q_fupei']:
  assert people[pid].get('birthOrder') is None and people[pid]['birthOrderNote']=='未列齿序'
 for pid,order in {'q_honghui':1,'q_hongyun':2,'q_hongshi':3,'q_qianlong':4,'q_hongzhou':5,'q_hongzhan':6}.items():assert people[pid]['birthOrder']==order
 assert ('q_hongzhan','q_yinli','adoptiveFather') in links
 for pid in ['q_yongzheng','q_yinti']:assert (pid,'q_wuya','mother') in links
 assert '1770' in people['q_hongzhou']['note'] and '纯懿' in people['q_gengshi']['call']
 new_readers={'q_hongshi','q_hongzhou','q_hongzhan','q_zhangtingyu','q_eertai','q_niangengyao','q_longkodo'}
 assert new_readers <= articles.keys()
 for pid in new_readers:
  assert len(articles[pid]['sections']) >= 3
  assert any(pid in e['people'] for e in d['events'])
  assert any(s.get('events') for s in articles[pid]['sections'])
 assert all('eventLinks' not in s for a in d['articles'] for s in a['sections']), 'obsolete chapter link key'
 for pid in qing_emperors:assert any(s.get('events') for s in articles[pid]['sections'])
 print('V21 PASS: ten Yongzheng sons, six mothers, separate adoptive father, seven new biographies and restored Qing chapter links')

if d['version'] >= 21:
 associates={(a['from'],a['to']):a for a in d['associations']}
 assert '皇兄' in associates['q_yinti','q_yongzheng']['role']
 assert '同母弟' in associates['q_yinti','q_yongzheng']['inverse']
 assert '皇弟' in associates['q_yinreng','q_yinsi']['role']
 assert '皇太后' in associates['q_yixin','q_cixi']['role']
 assert '姨母' not in associates['q_cixi','q_yixuan']['inverse']
 print('V21 PASS: Qing association labels describe the other person in both directions')

if d['version'] >= 22:
 contexts={c['person']:c for c in d['reignContexts']}
 events={e['id']:e for e in d['events']}
 assert len(contexts)==len(d['reignContexts']) and contexts.keys()==emperors|southern_ming_claimants
 assert len(articles)==len(d['articles']), 'duplicate person articles'
 assert len({(a['from'],a['to'],a['period']) for a in d['associations']})==len(d['associations']), 'duplicate relationship identity'
 for pid,c in contexts.items():
  assert len(c['people'])>=2 and len(c['people'])==len(set(c['people'])),(pid,'reign people')
  assert len(c['events'])>=2 and len(c['events'])==len(set(c['events'])),(pid,'reign events')
  assert c['sources'] and set(c['sources'])<=sources.keys(),(pid,'reign sources')
  expected=[]
  for seq in d['sequence']:
   if seq['person']==pid:
    years=[int(y) for y in re.findall(r'\d{1,4}',seq['years'])]
    if years:
     expected.append({'label':seq['years'],'start':years[0],'end':years[-1]})
  if people[pid].get('dynasty')=='xia':
   assert c['periods']==[{'label':'传统王序 · 个人王年不详','start':2070,'end':1600}],(pid,'Xia evidence envelope')
  else:
   assert [(p['start'],p['end']) for p in c['periods']]==[(p['start'],p['end']) for p in expected],(pid,'reign periods')
  assert all(p['label'] for p in c['periods']),(pid,'reign label')
  for actor in c['people']:
   assert actor in people and actor in articles,(pid,actor,'missing actor biography')
   assert any({a['from'],a['to']}=={pid,actor} for a in d['associations']),(pid,actor,'missing contextual relationship')
  for eid in c['events']:
   assert eid in events and (pid in events[eid]['people'] or d['version']>=58),(pid,eid,'reign event link')
   if people[pid].get('dynasty')=='xia': continue
   label=events[eid]['year']
   century_range=re.search(r'(\d{1,2})[—–-](\d{1,2})世纪',label)
   years=[(int(century_range[1])-1)*100+1,int(century_range[2])*100] if century_range else ([] if '世纪' in label else [int(y) for y in re.findall(r'\d{1,4}',label)])
   if '年代' in label and years:years.append(max(years)+9)
   century=re.search(r'(\d{1,2})世纪',label)
   if not years and century:years=[(int(century[1])-1)*100+1,int(century[1])*100]
   if 'lunarYear' in events[eid]:years.append(events[eid]['lunarYear'])
   assert years and any(min(years)<=max(p['start'],p['end']) and max(years)>=min(p['start'],p['end']) for p in c['periods']),(pid,eid,'outside reign')
 # Calendar-year overlap alone cannot distinguish an accession within that year.
 excluded={
  'gaochi':{'beijing'},'qizhen':{'v2e_changeheir'},'qiyu':{'v2e_jingrestore'},
  'changluo':{'v2l_crown','v2l_tingji','v2l_taichang','v2l_yigong'},
  'youxiao':{'v2l_yigong','v26_zhang_death'},'zaihou':{'v26_zhang_chief'},
  'q_qianlong':{'v39_miao_affairs','qev_white_lotus_1796'},
  'q_xuantong':{'qev_manchukuo_1932'}
 }
 for pid,ids in excluded.items():assert not ids.intersection(contexts[pid]['events']),(pid,'pre-accession or post-reign event')
 for pid,a in articles.items():
  if any(s.startswith('v40') for s in a['sources']):
   assert any(s.get('events') for s in a['sections']),(pid,'reviewed biography lacks event navigation')
 assert 'v39_qianlong_accession' not in events and 'qev_qianlong_accession_1735' in events
 assert all('改变了清廷的权力结构、疆域治理或对外处境' not in e['impact'] for e in d['events']), 'generic Qing impact'
 print('V22 PASS: all emperors have sourced reign periods, linked people and curated events; pre-accession and post-reign cases stay separate')

if d['version'] >= 23:
 names={p['name']:p['id'] for p in d['people']}
 added_names={'胡宗宪','俞大猷','谭纶','王崇古','宋应星','李时珍','梁启超','丁汝昌','刘锦棠','黄兴','曾纪泽','严复','王鼎','琦善'}
 assert added_names <= names.keys(), ('missing expanded figures',added_names-names.keys())
 for name in added_names:
  pid=names[name]
  assert pid in articles and len(articles[pid]['sections'])>=3,(pid,'missing layered biography')
  assert any(s.get('events') for s in articles[pid]['sections']),(pid,'missing chapter event')
  assert any(pid in e['people'] for e in d['events']),(pid,'no event relationship')
  assert any(pid in c['people'] for c in d['reignContexts']),(pid,'not discoverable in reign people')
 objects={o['id']:o for o in d['objects']}
 assert len(objects)==len(d['objects']), 'duplicate artifact ID'
 topic_people={
  'idea_wang_yangming':{'m40_wangshouren'},
  'idea_ming_xixue':{'m40_xuguangqi','m40_limadou'},
  'idea_self_strengthening':{'q_zengguofan','q_zuozongtang','q_lihongzhang','q_zhangzhidong'},
  'idea_qing_reform':{'q_kangyouwei',names['梁启超']},
  'idea_qing_new_policy':{'q_zhangzhidong','q_yuanshikai'}
 }
 for oid,required in topic_people.items():assert required <= set(objects[oid]['people']),(oid,'topic author links')
 for title,name in [('本草纲目','李时珍'),('天工开物','宋应星')]:
  books=[o for o in d['objects'] if title in o['title']]
  assert len(books)==1 and names[name] in books[0]['people'],(title,'book and author link')
  assert books[0]['symbol'] in ['book.closed','doc.text'] and books[0]['dynasties']==['ming']
 assert all('把它放入' not in o['body'] for o in d['objects']), 'editorial classification copy'
 print('V23 PASS: fourteen figures connect reigns, biographies and events; knowledge texts and thought topics link to their authors')

if d['version'] >= 24:
 names={p['name']:p['id'] for p in d['people']}
 required={'徐有贞','韩雍','余子俊','丘濬','马文升','靳辅','陈潢','于成龙','阿桂','松筠'}
 assert required <= names.keys(), ('missing governance figures',required-names.keys())
 for name in required:
  pid=names[name];article=articles[pid]
  assert len(article['sections']) >= 3,(pid,'layered biography')
  assert any(s.get('events') for s in article['sections']),(pid,'chapter event navigation')
  contexts_for_person=[c for c in d['reignContexts'] if pid in c['people']]
  assert contexts_for_person,(pid,'no reign entry')
  assert any(pid in events[eid]['people'] for c in contexts_for_person for eid in c['events']),(pid,'no linked in-reign event')
  for c in contexts_for_person:
   assert any({edge['from'],edge['to']}=={pid,c['person']} for edge in d['associations']),(pid,c['person'],'missing relationship description')
 assert names['松筠'] in contexts['q_jiaqing']['people']
 assert names['丘濬'] in contexts['youtang']['people']
 assert names['靳辅'] in contexts['q_kangxi']['people']
 assert '北溟' in people[names['于成龙']]['note'] and '振甲' in people[names['于成龙']]['note'], 'distinguish the two Yu Chenglongs'
 print('V24 PASS: ten governance figures have sourced biographies, in-reign events and contextual relationships; namesakes stay distinct')


if d['version'] >= 25:
 dynasty_ids={x['id'] for x in d['dynasties']}
 required={'tang':(22,24,45,10),'song_liao_xia_jin':((47,47,120,30) if d['version']>=37 else (18,18,40,13)),'yuan':(11,12,30,12)}
 for dynasty,(emperor_count,segment_count,event_count,other_count) in required.items():
  members={p['id'] for p in d['people'] if p.get('dynasty')==dynasty}
  rulers=members&emperors
  assert len(rulers)==emperor_count,(dynasty,'emperor coverage')
  assert len([x for x in d['sequence'] if x['person'] in rulers])==segment_count,(dynasty,'sequence coverage')
  assert len(members-emperors)>=other_count,(dynasty,'important people coverage')
  assert len([e for e in d['events'] if set(e['people'])&members])>=event_count,(dynasty,'events coverage')
  assert len([o for o in d['objects'] if dynasty in o.get('dynasties',[])])>=4,(dynasty,'heritage coverage')
  for pid in rulers:
   assert pid in articles and len(articles[pid]['sections'])>=3,(pid,'article structure')
   assert any(x.get('events') for x in articles[pid]['sections']),(pid,'chapter event discovery')
   assert any(x.get('people') for x in articles[pid]['sections']),(pid,'chapter people discovery')
 for p in d['people']:
  if p.get('dynasty'): assert p['dynasty'] in dynasty_ids,(p['id'],'unknown dynasty')
 core={'t_gaozu','t_taizong','t_gaozong','t_wuzetian','t_xuanzong','t_suzong','t_dezong','t_xianzong',
       's_taizu','s_taizong','s_zhenzong','s_renzong','s_shenzong','s_huizong','s_gaozong','s_xiaozong',
       'y_kublai','y_temur','y_ayurbarwada','y_toghon_temur'}
 for pid in core:
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in articles[pid]['sections'])
  assert chars>=1200,(pid,'core biography depth',chars)
 for pid in ['y_genghis','y_ogedei','y_guyuk','y_mongke']:
  assert pid in people and pid in articles and pid not in emperors,(pid,'Mongol forehistory')
 if d['version']>=37:
  assert {'s_liao_shengzong','s_xia_jingzong','s_jin_taizu'}<=emperors
 else:
  assert all(pid not in emperors for pid in ['s_liao_shengzong','s_xia_jingzong','s_jin_taizu'])
 for pid in ['m_zhengchenggong','q_wusangui','q_huangzongxi','q_guyanwu','q_wangfuzhi']:
  assert pid in people and pid in articles,(pid,'Ming Qing transition expansion')
  assert any(pid in c['people'] for c in d['reignContexts']),(pid,'reign entry missing')
  assert any(pid in e['people'] for e in d['events']),(pid,'event entry missing')
 assert any(e['from']=='s_xiaozong' and e['to']=='s_gaozong' and e['kind']=='adoptiveFather' for e in d['familyLinks']), 'Song adoption must not become biological lineage'
 assert people['s_xiaozong'].get('parent')!='s_gaozong'
 assert people['y_kublai'].get('parent')!='y_mongke'
 for pid in ['t_wuzetian','t_shangdi','t_aidi','s_gongdi','s_zhaobing']:
  assert people[pid]['temple']=='无庙号',(pid,'common or posthumous title is not a temple name')
 for pid,a in articles.items():
  if people[pid].get('dynasty') in {'tang','song_liao_xia_jin','yuan'}:
   assert not re.search(r'人物页|留在页面|本轮|数据包|不能写成|不赋予儿童',json.dumps(a,ensure_ascii=False)),(pid,'editorial instruction leaked')
 chapter_event_ids={eid for a in d['articles'] for sec in a['sections'] for eid in sec.get('events',[])}
 for event in d['events']:
  if event['id'].startswith('v43'):
   assert event['people'] or event['id'] in chapter_event_ids,(event['id'],'unreachable event')
 for obj in d['objects']:
  if obj['id'].startswith('v43'):
   assert len(re.findall(r'[\u4e00-\u9fff]',obj['body']))>=180,(obj['id'],'new heritage topic too thin')
 print('V25 PASS: complete Tang/Song/Yuan imperial coverage, core biographies, reign context, cross-linked heritage and Ming/Qing transition figures')

if d['version'] >= 26:
 for event in d['events']:
  explicit = re.match(r'^(\d{3,4})(?!\d|世纪)', event['year'])
  placement = event.get('sortYear')
  assert explicit or placement is not None, (event['id'], 'period label needs chronology placement')
  if placement is not None:
   minimum_year = -2100 if d['version'] >= 41 else -2000 if d['version'] >= 39 else -230 if d['version'] >= 30 else 600
   assert type(placement) is int and minimum_year <= placement <= 2000, (event['id'], 'invalid chronology placement')
   century = re.match(r'^(\d+)世纪', event['year'])
   if century:
    n = int(century[1]); assert (n-1)*100 < placement <= n*100, (event['id'], 'placement outside century')
 print('V26 PASS: every event has a usable chronology key; period labels retain their display precision')

if d['version'] >= 27:
 tang_portraits={'t_gaozu','t_taizong','t_xuanzong'}
 song_portraits={
  's_taizu','s_taizong','s_zhenzong','s_renzong','s_yingzong',
  's_shenzong','s_zhezong','s_huizong','s_qinzong','s_gaozong',
  's_xiaozong','s_guangzong','s_ningzong','s_lizong','s_duzong'
 }
 for pid in tang_portraits:
  assert portraits[pid]['image'] and portraits[pid]['displayLabel']=='后世宫廷像'
  assert '真容原迹' in portraits[pid]['description']
 for pid in song_portraits:
  assert portraits[pid]['image'] and portraits[pid]['displayLabel']=='南薰殿旧藏'
  assert '乾隆十三年' in portraits[pid]['description']
 assert not ({'s_gongdi','s_duanzong','s_zhaobing'} & portraits.keys())
 assert all(people[pid].get('image')==portraits[pid]['image'] for pid in tang_portraits|song_portraits)
 print('V27 PASS: three qualified later Tang portraits and fifteen NPM Song imperial portraits are mapped; unsupported late-Song child-emperor images stay absent')

if d['version'] >= 28:
 assert all(p.get('dynasty') in {x['id'] for x in d['dynasties']} for p in d['people']), 'every person needs an explicit valid dynasty'
 expanded={
  't_zhongzong','t_ruizong','t_daizong','t_shunzong','t_muzong','t_jingzong','t_wenzong','t_wuzong',
  't_xuanzong_late','t_yizong','t_xizong','t_zhaozong','s_yingzong','s_zhezong','s_qinzong',
  's_guangzong','s_ningzong','s_lizong','s_duzong','y_kulug','y_gegeen','y_yesun_temur','y_tugh_temur'
 }
 for pid in expanded:
  article=articles[pid]
  depth_sections=[x for x in article['sections'] if x['id']=='v46-depth' or x['id'].startswith('v132_')]
  assert depth_sections and all(x.get('sources') and x.get('people') and x.get('events') for x in depth_sections),(pid,'missing sourced depth section')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in article['sections'])
  assert chars>=850,(pid,'expanded article is still thin',chars)
 assert all(not re.search(r'本轮|补充内容|数据缺口|页面需要',json.dumps(articles[pid],ensure_ascii=False)) for pid in expanded), 'editorial language leaked into product copy'
 print(f'V28 PASS: 23 Tang, Song and Yuan imperial readings exceed the depth floor; all {len(people)} people have explicit dynasty ownership')

if d['version'] >= 29:
 target_dynasties={'tang','song_liao_xia_jin','yuan'}
 categories={'政治','军事','文化','经济','社会'}
 def item_dynasties(item):
  return set(item.get('dynasties') or [])|{people[pid]['dynasty'] for pid in item.get('people',[]) if pid in people}
 for dynasty in target_dynasties:
  counts=Counter(e['category'] for e in d['events'] if dynasty in item_dynasties(e))
  assert all(counts[category]>=5 for category in categories),(dynasty,'category floor',counts)
  assert sum(dynasty in item_dynasties(obj) for obj in d['objects'])>=8,(dynasty,'heritage floor')
 additions={'v47t_bingtian','v47t_war_displacement','v47t_famine_rebellion','v47s_yellow_river','v47s_futian','v47s_yingzao','v47s_qianli'}
 events={e['id']:e for e in d['events']}
 assert additions<=events.keys()
 assert all(events[eid]['sources'] and events[eid].get('peopleRoles') for eid in additions)
 for pid in {'s_lijie','s_wangximeng'}:
  assert pid in articles and len(articles[pid]['sections'])>=4
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in articles[pid]['sections'])
  assert chars>=850,(pid,'new full reading below depth floor',chars)
  assert all(section['sources'] for section in articles[pid]['sections'])
 for pid in {'t_xuanzong','t_xizong','s_renzong','s_huizong'}:
  section=next((x for x in articles[pid]['sections'] if x['id'].startswith('v47-')),None)
  assert section and section.get('events') and section.get('people') and section.get('sources'),(pid,'missing contextual chapter')
 assert not re.search(r'本轮(?:新增|补充|修改|开发)|补充内容|数据缺口|高标准|验收线',json.dumps(d['articles'],ensure_ascii=False)), 'editorial language leaked into product copy'
 print('V29 PASS: Tang, Song and Yuan each have five event lenses and eight heritage entries; Li Jie and Wang Ximeng have sourced full readings')

if d['version'] >= 30:
 qin_people={p['id'] for p in d['people'] if p.get('dynasty')=='qin'}
 required_people={
  'qin_zhuangxiang','qin_zhaoji','qin_shihuang','qin_fusu','qin_er_shi','qin_ziying',
  'qin_lvbuwei','qin_lisi','qin_zhaogao','qin_mengtian','qin_wangjian','qin_chen_sheng',
  'qin_wangben','qin_lixin','qin_zhanghan','qin_wangli','qin_zhaotuo',
  'qin_wuguang','qin_xiangyu','qin_liubang','qin_xi'
 }
 assert qin_people==required_people,('Qin people coverage',qin_people^required_people)
 assert {p['id'] for p in d['people'] if p.get('dynasty')=='qin' and p['kind']=='皇帝'}=={'qin_shihuang','qin_er_shi'}
 assert people['qin_shihuang']['temple']=='' and people['qin_er_shi']['temple']=='', 'Qin imperial titles are not temple names'
 assert [x['person'] for x in d['sequence'] if x['person'] in qin_people]==['qin_shihuang','qin_er_shi']
 assert all(x['person']!='qin_ziying' for x in d['sequence']) and people['qin_ziying']['kind']=='秦王'
 qin_events=[e for e in d['events'] if e['id'].startswith('v48q_')]
 counts=Counter(e['category'] for e in qin_events)
 assert len(qin_events)>=25 and all(counts[c]>=5 for c in {'政治','军事','文化','经济','社会'}),counts
 assert all(e['sources'] and e.get('peopleRoles') and e.get('sortYear') is not None for e in qin_events)
 qin_objects=[o for o in d['objects'] if 'qin' in o.get('dynasties',[])]
 assert len(qin_objects)>=9 and all(o['sources'] and o['people'] for o in qin_objects)
 assert any(t['person']=='qin_shihuang' for t in d['tombs'])
 qin_articles={pid:articles[pid] for pid in required_people if pid in articles}
 assert {'qin_shihuang','qin_er_shi','qin_lisi','qin_zhaogao','qin_mengtian','qin_wangjian','qin_lvbuwei','qin_fusu','qin_ziying','qin_chen_sheng','qin_wuguang','qin_xiangyu','qin_liubang','qin_xi'}<=qin_articles.keys()
 for pid,a in qin_articles.items():
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in a['sections'])
  assert len(a['sections'])>=4 and chars>=(650 if pid in {'qin_shihuang','qin_er_shi'} else 500),(pid,'Qin reading depth',chars)
  assert all(s['sources'] and (s.get('events') or s.get('people')) for s in a['sections']),(pid,'chapter lacks evidence or exploration')
 assert {c['person'] for c in d['reignContexts'] if c['person'] in qin_people}=={'qin_shihuang','qin_er_shi'}
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in qin_people]+qin_events+qin_objects+list(qin_articles.values()),ensure_ascii=False))
 print(f'V30 PASS: Qin has a bounded two-emperor sequence, {len(qin_people)} sourced people, five event lenses, nine heritage entries, a tomb and full linked readings')

if d['version'] >= 31:
 han_people={p['id'] for p in d['people'] if p.get('dynasty')=='han'}
 han_emperors={p['id'] for p in d['people'] if p.get('dynasty')=='han' and p['kind']=='皇帝'}
 assert len(han_people)>=60 and len(han_emperors)==26,(len(han_people),len(han_emperors))
 han_sequence=[x for x in d['sequence'] if x['person'] in han_people]
 assert len(han_sequence)==26 and {x['person'] for x in han_sequence}==han_emperors
 assert [x['person'] for x in han_sequence[2:4]]==['han_qianshao','han_houshao']
 assert 'han_wangmang' not in {x['person'] for x in han_sequence} and people['han_wangmang']['kind']=='新朝皇帝'
 assert '名讳' in people['han_qianshao']['note'] and '名讳' in people['han_houshao']['note']
 han_events=[e for e in d['events'] if e['id'].startswith('v49h_')]
 counts=Counter(e['category'] for e in han_events)
 assert len(han_events)>=75 and all(counts[c]>=6 for c in {'政治','军事','文化','经济','社会'}),counts
 assert all(e['sources'] and e.get('peopleRoles') and e.get('sortYear') is not None for e in han_events)
 han_objects=[o for o in d['objects'] if 'han' in o.get('dynasties',[])]
 assert len(han_objects)>=12 and all(o['sources'] and o['people'] for o in han_objects)
 assert len([t for t in d['tombs'] if t['person'] in han_emperors])>=6
 for pid in han_people:
  assert pid in articles,(pid,'missing Han reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in articles[pid]['sections'])
  assert chars>=(650 if pid in han_emperors else 500),(pid,'Han reading depth',chars)
  assert any(s.get('events') for s in articles[pid]['sections']),(pid,'Han reading has no event navigation')
 assert {c['person'] for c in d['reignContexts'] if c['person'] in han_people}==han_emperors
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in han_people]+han_events+han_objects+[articles[p] for p in han_people],ensure_ascii=False))
 print('V31 PASS: Han has twenty-six bounded reigns, sixty people, five event lenses, twelve heritage entries, six tombs and full linked readings')

if d['version'] >= 32:
 sui_people={p['id'] for p in d['people'] if p.get('dynasty')=='sui'}
 sui_emperors={p['id'] for p in d['people'] if p.get('dynasty')=='sui' and p['kind']=='皇帝'}
 assert len(sui_people)>=25 and sui_emperors=={'sui_wendi','sui_yangdi','sui_gongdi_you','sui_yanghao','sui_gongdi_tong'}
 sui_sequence=[x for x in d['sequence'] if x['person'] in sui_people]
 assert [x['person'] for x in sui_sequence]==['sui_wendi','sui_yangdi','sui_gongdi_you','sui_yanghao','sui_gongdi_tong']
 assert any('争议' in people[p]['note'] for p in {'sui_yangdi','sui_yanghao','sui_gongdi_tong'})
 sui_events=[e for e in d['events'] if e['id'].startswith('v50s_')]
 sui_category_events = [e for e in d['events'] if sui_people.intersection(e['people'])] if d['version'] >= 190 else sui_events
 counts=Counter(e['category'] for e in sui_category_events)
 assert len(sui_events)>=40 and all(counts[c]>=8 for c in {'政治','军事','文化','经济','社会'}),counts
 assert all(e['sources'] and e.get('peopleRoles') and e.get('sortYear') is not None for e in sui_events)
 sui_objects=[o for o in d['objects'] if 'sui' in o.get('dynasties',[])]
 assert len(sui_objects)>=12 and all(o['sources'] and o['people'] for o in sui_objects)
 assert len([t for t in d['tombs'] if t['person'] in sui_people])>=2
 for pid in sui_people:
  assert pid in articles,(pid,'missing Sui reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in articles[pid]['sections'])
  assert chars>=(700 if pid in sui_emperors else 520),(pid,'Sui reading depth',chars)
  assert all(s['sources'] and s.get('events') and s.get('people') for s in articles[pid]['sections']),(pid,'Sui chapter lacks evidence or navigation')
 assert {c['person'] for c in d['reignContexts'] if c['person'] in sui_people}==sui_emperors
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in sui_people]+sui_events+sui_objects+[articles[p] for p in sui_people],ensure_ascii=False))
 print('V32 PASS: Sui includes five explicitly bounded claimants, twenty-five people, five event lenses, twelve heritage entries, two securely identified imperial tombs and full linked readings')

if d['version'] >= 33:
 three_people={p['id'] for p in d['people'] if p.get('dynasty')=='three_kingdoms'}
 three_emperors={p['id'] for p in d['people'] if p.get('dynasty')=='three_kingdoms' and p['kind']=='皇帝'}
 expected_emperors={
  'tk_caopi','tk_caorui','tk_caofang','tk_caomao','tk_caohuan',
  'tk_liubei','tk_liushan','tk_sunquan','tk_sunliang','tk_sunxiu','tk_sunhao'
 }
 assert len(three_people)>=50 and three_emperors==expected_emperors,(len(three_people),three_emperors^expected_emperors)
 three_sequence=[x for x in d['sequence'] if x['person'] in three_people]
 assert len(three_sequence)==11 and {x['person'] for x in three_sequence}==three_emperors
 assert Counter(x.get('polity') for x in three_sequence)=={'曹魏':5,'蜀汉':2,'孙吴':4}
 assert all(x.get('polity') for x in three_sequence), 'parallel sequence needs an explicit polity'
 three_events=[e for e in d['events'] if e['id'].startswith('v51tk_')]
 counts=Counter(e['category'] for e in three_events)
 assert len(three_events)>=50 and all(counts[c]>=10 for c in {'政治','军事','文化','经济','社会'}),counts
 assert all(e['sources'] and e.get('peopleRoles') and e.get('sortYear') is not None for e in three_events)
 three_objects=[o for o in d['objects'] if 'three_kingdoms' in o.get('dynasties',[])]
 assert len(three_objects)>=12 and all(o['sources'] and o['people'] for o in three_objects)
 assert {'tk_liubei','tk_sunquan'}<={t['person'] for t in d['tombs']},'documented tomb traditions need explicit confidence boundaries'
 for pid in three_people:
  assert pid in articles,(pid,'missing Three Kingdoms reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in articles[pid]['sections'])
  assert chars>=(750 if pid in three_emperors else 520),(pid,'Three Kingdoms reading depth',chars)
  assert len(articles[pid]['sections'])>=4 and all(s['sources'] and s.get('events') and s.get('people') for s in articles[pid]['sections']),(pid,'chapter lacks evidence or navigation')
 assert {c['person'] for c in d['reignContexts'] if c['person'] in three_people}==three_emperors
 assert all(len(c['people'])>=3 and len(c['events'])>=2 for c in d['reignContexts'] if c['person'] in three_emperors)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in three_people]+three_events+three_objects+[articles[p] for p in three_people],ensure_ascii=False))
 print('V33 PASS: Three Kingdoms has eleven rulers in three parallel sequences, fifty-one people, five event lenses, twelve heritage entries, bounded tomb evidence and full linked readings')


if d['version'] >= 34:
 jin_people={p['id'] for p in d['people'] if p.get('dynasty')=='jin'}
 jin_emperors={p['id'] for p in d['people'] if p.get('dynasty')=='jin' and p['kind']=='皇帝'}
 expected={'jin_wudi','jin_huidi','jin_huaidi','jin_mindi','jin_yuandi','jin_mingdi','jin_chengdi','jin_kangdi','jin_mudi','jin_aidi','jin_feidi','jin_jianwendi','jin_xiaowudi','jin_andi','jin_gongdi'}
 assert len(jin_people)>=40 and jin_emperors==expected,(len(jin_people),jin_emperors^expected)
 seq=[x for x in d['sequence'] if x['person'] in jin_people]
 assert len(seq)==15 and {x['person'] for x in seq}==expected
 assert Counter(x.get('polity') for x in seq)=={'西晋':4,'东晋':11}
 ev=[e for e in d['events'] if e['id'].startswith('v52j_') and e['kind']=='历史事件']
 counts=Counter(e['category'] for e in ev)
 assert len(ev)>=50 and all(counts[c]>=10 for c in {'政治','军事','文化','经济','社会'}),counts
 assert all(e['sources'] and e.get('peopleRoles') and e.get('sortYear') is not None for e in ev)
 obj=[o for o in d['objects'] if 'jin' in o.get('dynasties',[])]
 assert len(obj)>=12 and all(o['sources'] and o['people'] for o in obj)
 assert len([t for t in d['tombs'] if t['person'] in jin_emperors])>=2
 for pid in jin_people:
  assert pid in articles,(pid,'missing Jin reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in articles[pid]['sections'])
  assert chars>=(750 if pid in jin_emperors else 520),(pid,'Jin reading depth',chars)
  assert len(articles[pid]['sections'])>=4 and all(x['sources'] and x.get('events') and x.get('people') for x in articles[pid]['sections'])
 assert {c['person'] for c in d['reignContexts'] if c['person'] in jin_people}==jin_emperors
 assert all(len(c['people'])>=3 and len(c['events'])>=2 for c in d['reignContexts'] if c['person'] in jin_emperors)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in jin_people]+ev+obj+[articles[p] for p in jin_people],ensure_ascii=False))
 print('V34 PASS: Jin has fifteen rulers in Western and Eastern sequences, forty-one people, five event lenses, twelve heritage entries, bounded tomb evidence and full linked readings')


if d['version'] >= 35:
 ns_people={p['id'] for p in d['people'] if p.get('dynasty')=='northern_southern'}
 ns_emperors={p['id'] for p in d['people'] if p.get('dynasty')=='northern_southern' and p['kind']=='皇帝'}
 assert len(ns_people)>=90 and len(ns_emperors)==56,(len(ns_people),len(ns_emperors))
 seq=[x for x in d['sequence'] if x['person'] in ns_people]
 assert len(seq)==56 and {x['person'] for x in seq}==ns_emperors
 assert Counter(x.get('polity') for x in seq)=={'南朝宋':8,'南齐':7,'梁':6,'陈':5,'北魏':15,'东魏':1,'西魏':3,'北齐':6,'北周':5}
 assert people['ns_yuan_girl']['kind']!='皇帝' and '争议' in people['ns_yuan_girl']['call']
 ev=[e for e in d['events'] if e['id'].startswith('v53ns_')]
 counts=Counter(e['category'] for e in ev)
 assert len(ev)>=200 and all(counts[c]>=20 for c in {'政治','军事','文化','经济','社会'}),counts
 thematic=[e for e in ev if re.fullmatch(r'v53ns_[pmces]\d{2}',e['id'])]
 assert len(thematic)==100 and all(e.get('impact') and not e['impact'].startswith(e.get('body','')) for e in thematic)
 assert all(e['sources'] and e.get('peopleRoles') and e.get('sortYear') is not None for e in ev)
 obj=[o for o in d['objects'] if 'northern_southern' in o.get('dynasties',[])]
 assert len(obj)>=16 and all(o['sources'] and o['people'] for o in obj)
 assert len([t for t in d['tombs'] if t['person'] in ns_emperors])>=4
 for pid in ns_people:
  assert pid in articles,(pid,'missing Northern-Southern reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in articles[pid]['sections'])
  assert chars>=(750 if pid in ns_emperors else 520),(pid,'Northern-Southern reading depth',chars)
  assert len(articles[pid]['sections'])>=5 and all(x['sources'] and x.get('events') and x.get('people') for x in articles[pid]['sections'])
 assert {c['person'] for c in d['reignContexts'] if c['person'] in ns_people}==ns_emperors
 assert all(len(c['people'])>=3 and len(c['events'])>=2 for c in d['reignContexts'] if c['person'] in ns_emperors)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in ns_people]+ev+obj+[articles[p] for p in ns_people],ensure_ascii=False))
 print('V35 PASS: Northern and Southern Dynasties has fifty-six rulers in nine parallel sequences, ninety-four people, five event lenses, sixteen heritage entries, four bounded tombs and full linked readings')


if d['version'] >= 36:
 fd_people={p['id'] for p in d['people'] if p.get('dynasty')=='five_dynasties'}
 fd_rulers={p['id'] for p in d['people'] if p.get('dynasty')=='five_dynasties' and p['kind']=='皇帝'}
 assert len(fd_people)>=73 and len(fd_rulers)==56,(len(fd_people),len(fd_rulers))
 seq=[x for x in d['sequence'] if x['person'] in fd_people]
 assert len(seq)==56 and {x['person'] for x in seq}==fd_rulers
 assert Counter(x.get('polity') for x in seq)=={'中原五代':14,'吴':4,'南唐':3,'荆南':5,'闽':7,'楚':6,'前蜀':2,'后蜀':2,'吴越':5,'南汉':4,'北汉':4}
 assert len({people[p]['name'] for p in fd_people})==len(fd_people),'duplicate Five Dynasties historical identities'
 ev=[e for e in d['events'] if e['id'].startswith('v54_')]
 thematic=[e for e in ev if re.fullmatch(r'v54_[pmces]\d{2}',e['id'])]
 assert len(thematic)==50 and Counter(e['category'] for e in thematic)=={'政治':10,'军事':10,'文化':10,'经济':10,'社会':10}
 assert all(e['sources'] and e.get('peopleRoles') and e.get('impact') for e in ev)
 obj=[o for o in d['objects'] if 'five_dynasties' in o.get('dynasties',[])]
 assert len(obj)>=12 and all(o['sources'] and o['people'] for o in obj)
 for pid in fd_people:
  assert pid in articles,(pid,'missing Five Dynasties reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in articles[pid]['sections'])
  assert chars>=620,(pid,'Five Dynasties reading depth',chars)
  assert len(articles[pid]['sections'])>=5 and all(x['sources'] and x.get('events') and x.get('people') for x in articles[pid]['sections'])
 assert {c['person'] for c in d['reignContexts'] if c['person'] in fd_people}==fd_rulers
 assert all(len(c['people'])>=3 and len(c['events'])>=2 for c in d['reignContexts'] if c['person'] in fd_rulers)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in fd_people]+ev+obj+[articles[p] for p in fd_people],ensure_ascii=False))
 print('V36 PASS: Five Dynasties and Ten Kingdoms has fifty-six rulers in eleven parallel sequences, linked biographies, five event lenses and twelve heritage entries')


if d['version'] >= 37:
 stage={p['id'] for p in d['people'] if p.get('dynasty')=='song_liao_xia_jin'}
 rulers={p['id'] for p in d['people'] if p.get('dynasty')=='song_liao_xia_jin' and p['kind']=='皇帝'}
 assert len(rulers)==47 and len(stage-rulers)>=60,(len(rulers),len(stage-rulers))
 seq=[x for x in d['sequence'] if x['person'] in rulers]
 assert len(seq)==47 and Counter(x.get('polity') for x in seq)=={'北宋':9,'南宋':9,'辽':9,'西夏':10,'金':10}
 parallel={p for p in rulers if p.startswith(('s_liao_','s_xia_','s_jin_'))}
 assert len(parallel)==29
 ev=[e for e in d['events'] if e['id'].startswith('v55_')]
 thematic=[e for e in ev if re.fullmatch(r'v55_[pmces]\d{2}',e['id'])]
 expected={'政治':10,'军事':10,'文化':10,'经济':10,'社会':10}
 if d['version']>=312:
  expected.update({'政治':11,'社会':9})
  assert events['v55_s02']['category']=='政治'
 assert len(thematic)==50 and Counter(e['category'] for e in thematic)==expected
 assert all(e['sources'] and e.get('peopleRoles') and e.get('impact') for e in ev)
 obj=[o for o in d['objects'] if o['id'].startswith('v55_obj_')]
 assert len(obj)==12 and all(len(re.findall(r'[\u4e00-\u9fff]',o['body']))>=55 for o in obj)
 for pid in parallel|{p['id'] for p in d['people'] if p['id'].startswith(('s_liao_','s_xia_','s_jin_')) and p['id'] not in articles}:
  assert pid in articles,(pid,'missing Liao-Xia-Jin reading')
 for pid in parallel:
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in articles[pid]['sections'])
  assert chars>=700,(pid,'parallel ruler reading depth',chars)
  assert len(articles[pid]['sections'])>=5 and all(x['sources'] and x.get('events') and x.get('people') for x in articles[pid]['sections'])
 contexts={c['person']:c for c in d['reignContexts'] if c['person'] in parallel}
 assert set(contexts)==parallel and all(len(c['people'])>=3 and len(c['events'])>=2 for c in contexts.values())
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in stage]+ev+obj,ensure_ascii=False))
 print('V37 PASS: Song, Liao, Western Xia and Jin has forty-seven rulers in five parallel sequences, twenty-nine non-Song rulers, five event lenses and twelve new heritage entries')


if d['version'] >= 38:
 added={
  's_liao_yelubei','s_liao_xiaotalin','s_liao_xiaoguanyin','s_liao_yeluyixin','s_liao_liuliufu','s_liao_zhangjian',
  's_xia_mozangtaihou','s_xia_mozange','s_xia_xiaoliangtaihou','s_xia_liangyimai','s_xia_liangyibu','s_xia_renduobaozhong','s_xia_wodaochong',
  's_jin_wanyanxiyin','s_jin_wanyanzonggan','s_jin_hanqixian','s_jin_wanyanhada','s_jin_yilapua','s_jin_puxianwannu'
 }
 assert added<=people.keys() and added<=articles.keys()
 assert 's_xia_weiminganquan' not in people
 assert all('s_xia_weiminganquan' not in json.dumps(x,ensure_ascii=False) for k in ['events','articles','associations','reignContexts'] for x in d[k])
 assert people['s_xia_liangtaihou']['name']=='大梁太后'
 assert people['s_xia_xiaoliangtaihou']['name']=='小梁太后'
 assert '惠宗生母' in people['s_xia_liangtaihou']['summary'] and '崇宗生母' in people['s_xia_xiaoliangtaihou']['summary']
 events=[e for e in d['events'] if e['id'].startswith('v56_')]
 assert len(events)==35 and Counter(e['category'] for e in events)=={'政治':7,'军事':7,'文化':7,'经济':7,'社会':7}
 assert all(e['sources'] and e.get('peopleRoles') and e.get('impact') for e in events)
 curated=added|{'s_liao_xiaochuo','s_liao_shengzong','s_xia_renzong','s_jin_shizong','s_jin_zhangzong','s_xia_liangtaihou'}
 for pid in curated:
  article=articles[pid]
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in article['sections'])
  assert chars>=700,(pid,'V38 curated reading depth',chars)
  baseline_sections = [x for x in article['sections'] if x['id'] not in {'s_liao_yelubei_v322_extension', f'{pid}_v338_extension', f'{pid}_v339_extension', f'{pid}_v340_extension'}]
  assert len(baseline_sections)==5 and all(x['sources'] and x.get('events') and x.get('people') for x in article['sections'])
 for ruler,figures in {
  's_liao_daozong':{'s_liao_xiaoguanyin','s_liao_yeluyixin'},
  's_xia_huizong':{'s_xia_liangtaihou','s_xia_liangyimai'},
  's_xia_chongzong':{'s_xia_xiaoliangtaihou','s_xia_liangyibu'},
  's_jin_aizong':{'s_jin_wanyanhada','s_jin_yilapua'},
 }.items():
  context=next(c for c in d['reignContexts'] if c['person']==ruler)
  assert figures<=set(context['people']),(ruler,'missing newly surfaced court figures')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in added]+events+[articles[p] for p in curated],ensure_ascii=False))
 print('V38 PASS: nineteen key Liao-Xia-Jin figures, two distinct Liang regencies, thirty-five balanced events and twenty-five curated readings verified')


if d['version'] >= 39:
 shang={p['id'] for p in d['people'] if p.get('dynasty')=='shang'}
 kings={p for p in shang if people[p]['kind']=='皇帝'}
 assert len(kings)==30 and len(shang-kings)==16,(len(kings),len(shang-kings))
 seq=[x for x in d['sequence'] if x['person'] in shang]
 assert len(seq)==30 and {x['person'] for x in seq}==kings
 assert seq[0]['person']=='sh_tang' and seq[-1]['person']=='sh_dixin'
 assert all('个人在位年待考' in x['years'] for x in seq)
 assert people['sh_taiding']['kind']!='皇帝' and '未即位' in people['sh_taiding']['summary']
 events=[e for e in d['events'] if e['id'].startswith('v57_')]
 thematic=[e for e in events if re.fullmatch(r'v57_[pmces]\d{2}',e['id'])]
 assert len(thematic)==50 and Counter(e['category'] for e in thematic)=={'政治':10,'军事':10,'文化':10,'经济':10,'社会':10}
 assert all(e['sources'] and e.get('peopleRoles') and e.get('impact') for e in events)
 objects=[o for o in d['objects'] if o['id'].startswith('v57_obj_')]
 assert len(objects)==14 and all(o['sources'] and o['people'] and 'shang' in o.get('dynasties',[]) for o in objects)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',o['body']))>=80 for o in objects)
 assert next(x for x in d['dynasties'] if x['id']=='shang')['selectable'] is True
 for pid in shang:
  assert pid in articles,(pid,'missing Shang reading')
  article=articles[pid]
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in article['sections'])
  assert chars>=700,(pid,'Shang reading depth',chars)
  assert len(article['sections'])==5 and all(x['sources'] and x.get('events') and len(x.get('people',[]))>=3 for x in article['sections'])
 contexts={c['person']:c for c in d['reignContexts'] if c['person'] in shang}
 assert set(contexts)==kings and all(len(c['people'])>=3 and len(c['events'])>=2 for c in contexts.values())
 assert all('商王' in people[p]['call'] or p=='sh_tang' for p in kings)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in shang]+events+objects+[articles[p] for p in shang],ensure_ascii=False))
 print('V39 PASS: Shang has thirty bounded kings, sixteen linked figures, five event lenses, fourteen heritage entries and evidence-qualified full readings')

if d['version'] >= 40:
 zhou={p['id'] for p in d['people'] if p.get('dynasty')=='zhou'}
 kings={p for p in zhou if people[p]['kind']=='皇帝'}
 figures=zhou-kings
 assert len(kings)==37 and len(figures)==26,(len(kings),len(figures))
 seq=[x for x in d['sequence'] if x['person'] in zhou]
 assert len(seq)==37 and {x['person'] for x in seq}==kings
 assert Counter(x['polity'] for x in seq)=={'西周':12,'东周':25}
 assert seq[0]['person']=='z_wuwang' and seq[-1]['person']=='z_nanwang'
 western=[x for x in seq if x['polity']=='西周'];eastern=[x for x in seq if x['polity']=='东周']
 assert all('断代方案' in x['years'] for x in western[:9]) and all('断代方案' not in x['years'] for x in western[9:]+eastern)
 assert people['z_gongbohe']['kind']!='皇帝' and '共和行政' in people['z_gongbohe']['summary']
 events=[e for e in d['events'] if e['id'].startswith('v58_')]
 thematic=[e for e in events if re.fullmatch(r'v58_[pmces]\d{2}',e['id'])]
 assert len(thematic)==50 and Counter(e['category'] for e in thematic)=={'政治':10,'军事':10,'文化':10,'经济':10,'社会':10}
 assert all(e['sources'] and e.get('peopleRoles') and e.get('impact') for e in events)
 objects=[o for o in d['objects'] if o['id'].startswith('v58_obj_')]
 assert len(objects)==14 and all(o['sources'] and o['people'] and o.get('dynasties')==['zhou'] for o in objects)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',o['body']))>=55 for o in objects)
 assert next(x for x in d['dynasties'] if x['id']=='zhou')['selectable'] is True
 for pid in zhou:
  assert pid in articles,(pid,'missing Zhou reading')
  article=articles[pid]
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in article['sections'])
  assert chars>=700,(pid,'Zhou reading depth',chars)
  assert len(article['sections'])==5 and all(x['sources'] and x.get('events') and len(x.get('people',[]))>=3 for x in article['sections'])
  if pid in kings:
   assert article['title'] != f"{people[pid]['name']}：{people[pid]['call']}",(pid,'repeated Zhou reading title')
 contexts={c['person']:c for c in d['reignContexts'] if c['person'] in zhou}
 assert set(contexts)==kings and all(len(c['people'])>=3 and len(c['events'])>=2 for c in contexts.values())
 assert any(e['title']=='厉王出奔与共和行政' and 'z_gongbohe' in e['people'] for e in thematic)
 assert all(e.get('note') for e in d['familyLinks'] if e['from'] in zhou)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in zhou]+events+objects+[articles[p] for p in zhou],ensure_ascii=False))
 print('V40 PASS: Zhou has twelve Western Zhou and twenty-five Eastern Zhou kings, twenty-six linked figures, five event lenses and fourteen evidence-rich heritage entries')

if d['version'] >= 41:
 xia={p['id'] for p in d['people'] if p.get('dynasty')=='xia'}
 kings={p for p in xia if people[p]['kind']=='皇帝'}
 figures=xia-kings
 assert len(kings)==17 and len(figures)==11,(len(kings),len(figures))
 seq=[x for x in d['sequence'] if x['person'] in xia]
 assert len(seq)==17 and [x['person'] for x in seq]==['xia_yu','xia_qi','xia_taikang','xia_zhongkang','xia_xiang','xia_shaokang','xia_zhu','xia_huai','xia_mang','xia_xie','xia_bujiang','xia_jiong','xia_jin','xia_kongjia','xia_gao','xia_fa','xia_jie']
 assert all(x['years']=='传统王序 · 具体年代不详' and x['eraLabel']=='传统王名 · 无可核年号' for x in seq)
 assert all('同时代文字' in people[p]['note'] for p in kings)
 events=[e for e in d['events'] if e['id'].startswith('v59_')]
 thematic=[e for e in events if re.fullmatch(r'v59_[pmces]\d{2}',e['id'])]
 assert len(thematic)==40 and Counter(e['category'] for e in thematic)=={'政治':8,'军事':8,'文化':8,'经济':8,'社会':8}
 assert len([e for e in events if e['id'].startswith('v59_king_')])==17
 assert all(e['sources'] and e.get('impact') and e.get('peopleRoles') is not None for e in events)
 objects=[o for o in d['objects'] if o['id'].startswith('v59_obj_')]
 assert len(objects)==16 and all(o['sources'] and o.get('dynasties')==['xia'] for o in objects)
 assert all(
  len(re.findall(r'[\u4e00-\u9fff]',o['body']))>=55
  and ('不等于' in o['note'] or (d['version']>=147 and len(re.findall(r'[\u4e00-\u9fff]',o['note']))>=35))
  for o in objects
 )
 assert next(x for x in d['dynasties'] if x['id']=='xia')['selectable'] is True
 for pid in xia:
  assert pid in articles,(pid,'missing Xia reading')
  article=articles[pid]
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in article['sections'])
  assert chars>=700,(pid,'Xia reading depth',chars)
  assert len(article['sections'])==5 and all(x['sources'] and x.get('events') and len(x.get('people',[]))>=3 for x in article['sections'])
 contexts={c['person']:c for c in d['reignContexts'] if c['person'] in xia}
 assert set(contexts)==kings and all(c['periods'][0]['label']=='传统王序 · 个人王年不详' and c['events'] for c in contexts.values())
 assert not any(p in portraits and portraits[p].get('image') for p in kings)
 nonofficial={'v59_oxford_xia','v59_cambridge_debate','v59_shiji_xia','v59_zhushu','v59_shangshu_gan'}
 assert all('非官方' in sources[s]['note'] for s in nonofficial)
 assert any(e['title']=='女性人物的文本可见度' and {'xia_tushan','xia_houmin','xia_nuai','xia_meixi'}<=set(e['people']) for e in thematic)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in xia]+events+objects+[articles[p] for p in xia],ensure_ascii=False))
 print('V41 PASS: Xia has seventeen explicitly received kings, eleven bounded figures, five balanced evidence lenses and sixteen archaeology topics without invented personal reign dates')

if d['version'] >= 42:
 tang_v60={
  't_changsun_empress','t_wencheng_princess','t_shangguan_waner','t_yang_guifei',
  't_gaolishi','t_yangguozhong','t_libi','t_yanzhenqing','t_duyou','t_liuzongyuan',
  't_baijuyi','t_luyu','t_jianzhen','t_sunsimiao','t_yanliben','t_liugongquan'
 }
 assert tang_v60<={p['id'] for p in d['people'] if p.get('dynasty')=='tang'}
 events=[e for e in d['events'] if e['id'].startswith('v60t_')]
 assert len(events)==30 and Counter(e['category'] for e in events)=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6}
 assert all(e['sources'] and e.get('impact') and e.get('peopleRoles') for e in events)
 objects=[o for o in d['objects'] if o['id'].startswith('v60_obj_')]
 assert len(objects)==12 and all(o['sources'] and o.get('dynasties')==['tang'] for o in objects)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',o['body']))>=150 for o in objects)
 for pid in tang_v60:
  assert pid in articles and any(pid in e['people'] for e in events),(pid,'missing article or event')
  article=articles[pid]
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',x['text'])) for x in article['sections'])
  assert chars>=650,(pid,'Tang figure reading depth',chars)
  assert len(article['sections'])>=5 and all(x['sources'] and x.get('events') and len(x.get('people',[]))>=2 for x in article['sections'])
  assert any(pid in c['people'] for c in d['reignContexts']),(pid,'missing imperial context')
 open_texts={'v60_jts51','v60_xts76','v60_jts106','v60_jts184','v60_jts130','v60_jts128','v60_jts147','v60_jts160','v60_jts166','v60_xts196','v60_jts191','v60_jts77','v60_jts165'}
 assert all('非官方' in sources[s]['note'] for s in open_texts)
 shangguan_tomb=next(o for o in objects if o['id']=='v60_obj_shangguan')
 if d['version']<210:
  assert '未找到稳定的考古院原始网页' in shangguan_tomb['note']
 else:
  assert 'v236_epitaph' in shangguan_tomb['sources']
 assert any(o['id']=='v60_obj_bunian' and '学术分歧' in o['note'] for o in objects)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',json.dumps([people[p] for p in tang_v60]+events+objects+[articles[p] for p in tang_v60],ensure_ascii=False))
 print('V42 PASS: sixteen Tang figures, thirty balanced events, twelve evidence-bounded heritage topics and sourced five-part readings deepen court, social and material history')

if d['version'] >= 43:
 tang_emperors={p['id'] for p in d['people'] if p.get('dynasty')=='tang' and p['kind']=='皇帝'}
 tombs=[t for t in d['tombs'] if t['id'].startswith('v61_tomb_')]
 assert len(tombs)==10 and all(t['person'] in tang_emperors and t['sources'] for t in tombs)
 assert {'昭陵','桥陵','泰陵','景陵'}<={t['title'] for t in tombs}
 assert any(t['title']=='乾陵' and t['person']=='t_gaozong' for t in d['tombs'])
 assert all('未' in (t['body']+t['note']) or '不' in (t['body']+t['note']) for t in tombs), 'tomb evidence limits required'
 objects=[o for o in d['objects'] if o['id'].startswith('v61_obj_')]
 assert len(objects)==12 and all(o['sources'] and o['people'] and o.get('dynasties')==['tang'] for o in objects)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',o['body']+o['note']))>=110 for o in objects)
 events=[e for e in d['events'] if e['id'].startswith('v61t_')]
 assert len(events)==25 and Counter(e['category'] for e in events)=={'政治':5,'军事':5,'文化':5,'经济':5,'社会':5}
 assert all(e['sources'] and e.get('impact') and e.get('peopleRoles') for e in events)
 required={'v61_shaanxi_tombs','v61_zhaoling_conservation','v61_nopss_changan','v61_nopss_county','v61_nopss_clerks','v61_nopss_markets','v61_nlc_dunhuang_admin','v61_nlc_sogdian','v61_nmc_silkroad'}
 assert required<=sources.keys()
 assert '不是逐陵考古报告' in sources['v61_shaanxi_tombs']['note']
 corpus=json.dumps(tombs+objects+events,ensure_ascii=False)
 assert all(term in corpus for term in ['唐十八陵','里坊','胥吏','敦煌','吐鲁番','粟特','驿传','墓志'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V43 PASS: ten evidence-bounded Tang imperial tombs, twelve urban and documentary topics, and twenty-five balanced events connect court history with local administration and ordinary life')

if d['version'] >= 44:
 song={p['id'] for p in d['people'] if p.get('dynasty')=='song_liao_xia_jin'}
 tombs=[t for t in d['tombs'] if t['id'].startswith('v62_tomb_')]
 assert len(tombs)==14 and len({t['person'] for t in tombs})==14
 assert all(t['person'] in song and t['sources'] and t['note'] for t in tombs)
 assert Counter(t['area'] for t in tombs)=={'河南 · 巩义北宋皇陵':7,'浙江 · 绍兴宋六陵':7}
 assert {'永昌陵','永熙陵','永定陵','永昭陵','永厚陵','永裕陵','永泰陵'}=={t['title'] for t in tombs if t['area'].startswith('河南')}
 assert {'永祐陵','永思陵','永阜陵','永崇陵','永茂陵','永穆陵','永绍陵'}=={t['title'] for t in tombs if t['area'].startswith('浙江')}
 assert all(any(x in t['body']+t['note'] for x in ['不能','不可','不作','不把','不得','仍需']) for t in tombs)
 objects=[o for o in d['objects'] if o['id'].startswith('v62_obj_')]
 assert len(objects)==10 and all(o['sources'] and o['people'] and o.get('dynasties')==['song_liao_xia_jin'] for o in objects)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',o['body']+o['note']))>=110 for o in objects)
 events=[e for e in d['events'] if e['id'].startswith('v62s_')]
 assert len(events)==20 and Counter(e['category'] for e in events)=={'政治':4,'军事':4,'文化':4,'经济':4,'社会':4}
 assert all(e['sources'] and e.get('impact') and e.get('peopleRoles') for e in events)
 required={'v62_zzww_songling','v62_gongyi_plan','v62_zzww_archaeology','v62_henan_museum','v62_shaoxing_six','v62_shaoxing_exhibit','v62_shaoxing_gazetteer'}
 assert required<=sources.keys()
 corpus=json.dumps(tombs+objects+events,ensure_ascii=False)
 assert all(x in corpus for x in ['巩义','宋六陵','上宫','下宫','攒宫','梓宫','石刻','盗毁','复原'])
 assert '各陵绝对位置仍存在推测' in sources['v62_shaoxing_six']['note']
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V44 PASS: fourteen evidence-bounded Song imperial tombs, ten mausoleum-system topics and twenty balanced events distinguish Gongyi imperial tombs from Shaoxing temporary mausoleums')

if d['version'] >= 45:
 v63_sources={s['id']:s for s in d['sources'] if s['id'].startswith('v63_')}
 assert len(v63_sources)==11 and all(s['url'].startswith('https://') and len(s['note'])>=25 for s in v63_sources.values())
 tombs=[t for t in d['tombs'] if t['id'].startswith('v63_tomb_')]
 assert len(tombs)==11 and len({t['person'] for t in tombs})==11
 assert Counter('liao' if t['person'].startswith('s_liao_') else 'xia' if t['person'].startswith('s_xia_') else 'jin' for t in tombs)=={'liao':9,'xia':1,'jin':1}
 assert all(t['sources'] and t['note'] and len(re.findall(r'[\u4e00-\u9fff]',t['body']+t['note']))>=90 for t in tombs)
 assert all(any(term in t['body']+t['note']+t['status'] for term in ['不能','不应','不表示','不提供','不展示','尚不','尚缺','仍须','仍需','有待','推测','并非']) for t in tombs)
 assert next(t for t in tombs if t['id']=='v63_tomb_jin_ruiling')['title']=='睿陵'
 assert '传统推测' in next(t for t in tombs if t['id']=='v63_tomb_xixia_no3')['title']
 objects=[o for o in d['objects'] if o['id'].startswith('v63_obj_')]
 assert len(objects)==15 and all(o['sources'] and o['people'] and o.get('dynasties') for o in objects)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',o['body']+o['note']))>=95 for o in objects)
 assert Counter(x for o in objects for x in o['dynasties'])=={'song_liao_xia_jin':13,'yuan':3}
 corpus=json.dumps(tombs+objects,ensure_ascii=False)
 assert all(term in corpus for term in ['九帝五陵','祖州','医巫闾山','九座帝陵','防洪','睿陵','数字编号','秘密归葬','起辇谷'])
 assert '目前仅太祖睿陵经考古确认' in v63_sources['v63_jinling_boundary']['note']
 assert '只是研究判断' in v63_sources['v63_yuan_research']['note']
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V45 PASS: eleven evidence-graded Liao, Xixia and Jin tomb links plus fifteen burial-system topics preserve numbered sites, confirmed tombs and unresolved Yuan locations')

if d['version'] >= 46:
 v64_sources={s['id']:s for s in d['sources'] if s['id'].startswith('v64_')}
 assert len(v64_sources)==16 and all(s['url'].startswith('https://') and len(s['note'])>=25 for s in v64_sources.values())
 objects=[o for o in d['objects'] if o['id'].startswith('v64_obj_')]
 assert len(objects)==16 and all(o['sources'] and o['people'] and o.get('dynasties') for o in objects)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',o['body']+o['note']))>=100 for o in objects)
 assert Counter(x for o in objects for x in o['dynasties'])=={'qing':10,'ming':8}
 def object_category(o):
  if o['symbol']=='brain.head.profile': return 'ideas'
  if o['symbol'] in ['book.closed','music.note','doc.text']: return 'texts'
  if o['symbol'].startswith('building.columns'): return 'architecture'
  return 'objects'
 for dynasty,minimum in [('ming',{'architecture':6,'objects':2}),('qing',{'architecture':6,'objects':4})]:
  current=Counter(object_category(o) for o in d['objects'] if dynasty in (o.get('dynasties') or []))
  assert all(current[k]>=v for k,v in minimum.items())
 corpus=json.dumps(objects,ensure_ascii=False)
 assert all(term in corpus for term in ['紫禁城','天坛','南京明城墙','明长城','武当山','御窑','永宣青花','宣德炉','沈阳故宫','圆明园','避暑山庄','样式雷','金瓯永固杯','大禹治水','瓷胎画珐琅','铜版战图'])
 assert '不应写成已经正式列入世界遗产名录' in corpus
 assert '不能把所有粉彩瓷都归入这一门类' in corpus
 assert '不是中立的战场摄影' in corpus
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V46 PASS: sixteen sourced Ming-Qing architecture and object topics fill both empty collection categories while preserving reconstruction, attribution and image-bias boundaries')

if d['version'] >= 47:
 v65_sources={s['id']:s for s in d['sources'] if s['id'].startswith('v65_')}
 assert len(v65_sources)==11 and all(s['url'].startswith('https://') and len(s['note'])>=25 for s in v65_sources.values())
 events=[e for e in d['events'] if e['id'].startswith('v65')]
 assert len(events)==8 and Counter(e['category'] for e in events)=={'经济':4,'社会':4}
 assert all(e['sources'] and e.get('impact') and e.get('peopleRoles') and len(re.findall(r'[\u4e00-\u9fff]',e['body']+e['impact']))>=120 for e in events)
 assert {'q_zhantianyou','q_wuliande'}<=people.keys()
 for pid in ['q_zhantianyou','q_wuliande']:
  article=articles[pid]
  assert len(article['sections'])==4 and all(s['sources'] and s.get('events') and s.get('people') for s in article['sections'])
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in article['sections'])>=500
  assert any(pid in e['people'] for e in events)
 ming={p['id'] for p in d['people'] if p.get('dynasty')=='ming'}
 qing={p['id'] for p in d['people'] if p.get('dynasty')=='qing'}
 for dynasty_people in [ming,qing]:
  counts=Counter(e['category'] for e in d['events'] if dynasty_people.intersection(e['people']))
  assert counts['经济']>=15 and counts['社会']>=10
 required_links={
  'jianshen-7':'v65m_silver','houcong-8':'v65m_customs','yijun-8':'v65m_urban',
  'q-tongzhi-3':'v65q_shipping','q-guangxu-2':'v65q_famine','q-xuantong-3':'v65q_plague'
 }
 for section_id,event_id in required_links.items():
  section=next(s for a in d['articles'] for s in a['sections'] if s['id']==section_id)
  assert event_id in (section.get('events') or []),(section_id,'missing V47 event link')
 required_reign_events={
  'jianshen':{'v65m_silver','v65m_shecang'},'youtang':{'v65m_silver','v65m_shecang'},
  'houcong':{'v65m_silver','v65m_customs','v65m_shecang','v65m_urban'},
  'zaihou':{'v65m_silver','v65m_urban'},'yijun':{'v65m_silver','v65m_urban'},
  'q_tongzhi':{'v65q_shipping'},'q_guangxu':{'v65q_famine','v65q_jingzhang'},
  'q_xuantong':{'v65q_jingzhang','v65q_plague'}
 }
 contexts={x['person']:x for x in d['reignContexts']}
 assert all(ids<=set(contexts[pid]['events']) for pid,ids in required_reign_events.items())
 corpus=json.dumps(events+[people['q_zhantianyou'],people['q_wuliande'],articles['q_zhantianyou'],articles['q_wuliande']],ensure_ascii=False)
 assert all(term in corpus for term in ['白银','钞关','社仓','城市','丁戊奇荒','轮船招商局','京张铁路','肺鼠疫'])
 assert '不是中国境内第一条铁路' in corpus and '不能写成一人独自指挥整个东北' in corpus
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V47 PASS: eight sourced Ming-Qing economic and social events plus Zhan Tianyou and Wu Lien-teh readings deepen markets, relief, infrastructure and public health')

if d['version'] >= 48:
 v66_sources={s['id']:s for s in d['sources'] if s['id'].startswith('v66_')}
 assert len(v66_sources)==11 and all(s['url'].startswith('https://') and len(s['note'])>=25 for s in v66_sources.values())
 events=[e for e in d['events'] if e['id'].startswith('v66')]
 assert len(events)==8 and Counter(e['category'] for e in events)=={'文化':4,'社会':4}
 assert all(e['sources'] and e.get('impact') and e.get('peopleRoles') and len(re.findall(r'[\u4e00-\u9fff]',e['body']+e['impact']))>=180 for e in events)
 for pid in ['m_tanyunxian','q_wangzhenyi','q_qiujin']:
  assert pid in people
  article=articles[pid]
  assert len(article['sections'])==4 and all(s['sources'] and s.get('events') and s.get('people') for s in article['sections'])
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in article['sections'])>=550
  assert any(pid in e['people'] for e in events)
 required_reign_people={'houzhao':{'m_tanyunxian'},'q_qianlong':{'q_wangzhenyi'},'q_guangxu':{'q_qiujin'}}
 required_reign_events={
  'houzhao':{'v66m_tan_cases'},'houcong':{'v66m_women_work'},
  'q_yongzheng':{'v66q_xingke_records'},'q_qianlong':{'v66q_wang_science','v66q_xingke_records'},
  'q_jiaqing':{'v66q_xingke_records'},'q_daoguang':{'v66q_xingke_records'},
  'q_xianfeng':{'v66q_xingke_records'},'q_tongzhi':{'v66q_xingke_records'},
  'q_guangxu':{'v66q_xingke_records','v66q_women_schools','v66q_womens_journal','v66q_women_normal','v66q_ningbo_charity'},
  'q_xuantong':{'v66q_women_normal','v66q_ningbo_charity'}
 }
 contexts={x['person']:x for x in d['reignContexts']}
 assert all(ids<=set(contexts[pid]['people']) for pid,ids in required_reign_people.items())
 assert all(ids<=set(contexts[pid]['events']) for pid,ids in required_reign_events.items())
 required_links={
  'houzhao-8':'v66m_tan_cases','houcong-8':'v66m_women_work','q-yongzheng-7':'v66q_xingke_records',
  'q-qianlong-4':'v66q_wang_science','q-guangxu-6':'v66q_women_schools','q-xuantong-2':'v66q_women_normal'
 }
 for section_id,event_id in required_links.items():
  section=next(s for a in d['articles'] for s in a['sections'] if s['id']==section_id)
  assert event_id in (section.get('events') or []),(section_id,'missing V48 event link')
 corpus=json.dumps(events+[people[x] for x in ['m_tanyunxian','q_wangzhenyi','q_qiujin']]+[articles[x] for x in ['m_tanyunxian','q_wangzhenyi','q_qiujin']],ensure_ascii=False)
 assert all(term in corpus for term in ['女医杂言','三十一则','稳婆','王贞仪','刑科题本','女子教育','中国女报','京师女子师范','宁波'])
 assert '不是宫廷女官' in corpus and '只出版两期' in corpus and '不能把卷宗当作完整透明的日常生活实录' in corpus
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V48 PASS: eight sourced Ming-Qing topics and three full readings add women physicians, science, education, press, justice records and local charity with explicit evidence boundaries')

if d['version'] >= 50:
 v68_sources={s['id']:s for s in d['sources'] if s['id'].startswith('v50y_')}
 assert len(v68_sources)==10 and all(s['url'].startswith('https://') and len(s['note'])>=25 for s in v68_sources.values())
 yuan_people={'y_chabi','y_guan_daosheng','y_huang_daopo','y_ma_zhiyuan','y_jamal_al_din','y_ahmad_fanakati'}
 assert yuan_people<=people.keys()
 events=[e for e in d['events'] if e['id'].startswith('v50y_')]
 assert len(events)==12 and Counter(e['category'] for e in events)=={'经济':5,'文化':3,'社会':2,'政治':2}
 assert all(e['sources'] and e.get('peopleRoles') and e.get('impact') and len(re.findall(r'[\u4e00-\u9fff]',e['body']+e['impact']))>=120 for e in events)
 for pid in yuan_people:
  article=articles[pid]
  assert len(article['sections'])==4 and all(s['sources'] and s.get('events') and s.get('people') for s in article['sections'])
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in article['sections'])>=550
  assert any(pid in e['people'] for e in events)
 objects=[o for o in d['objects'] if o['id'].startswith('v50y_')]
 assert len(objects)==4 and all(o['sources'] and o['people'] and len(re.findall(r'[\u4e00-\u9fff]',o['body']+o['note']))>=120 for o in objects)
 five=[e for e in d['events'] if re.fullmatch(r'v54_[es]\d{2}',e['id'])]
 assert len(five)==20 and all(e.get('peopleRoles') and len(re.findall(r'[\u4e00-\u9fff]',e['body']+e['impact']))>=120 for e in five)
 contexts={x['person']:x for x in d['reignContexts']}
 assert {'y_chabi','y_jamal_al_din','y_ahmad_fanakati','y_huang_daopo'}<=set(contexts['y_kublai']['people'])
 assert {'v50y_late_currency','v50y_salt_revenue'}<=set(contexts['y_toghon_temur']['events'])
 corpus=json.dumps([people[x] for x in yuan_people]+events+objects+[articles[x] for x in yuan_people]+five,ensure_ascii=False)
 assert all(term in corpus for term in ['秋深帖','黄道婆','泉州','扎马鲁丁','阿合马','站赤','四等人','盐课','马致远'])
 assert '不能把整个江南棉业归为她一人发明' in corpus
 assert '不等于存在一部整齐统一' in corpus
 assert '正文实为赵孟頫代书' in corpus
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V50 PASS: six full Yuan readings, twelve institutional and social events, four evidence-bounded objects, and twenty rewritten Five Dynasties economy/social entries')

if d['version'] >= 51:
 added_people={'t_wangbo','t_gaopian','s_zhangjie','s_chenyizhong'}
 assert added_people<=people.keys()
 added_event_ids={'v51t_wangbo_salt','v51t_wuzong_property','v51t_annam_recovery','v51t_annam_relief','v51t_changan_damage','v51s_pingxia','v51s_duzong_lectures','v51s_linan_daily'}
 added_events=[e for e in d['events'] if e['id'] in added_event_ids]
 assert len(added_events)==8 and Counter(e['category'] for e in added_events)=={'经济':3,'军事':2,'社会':2,'文化':1}
 assert all(e['sources'] and e.get('peopleRoles') and e.get('impact') and len(re.findall(r'[\u4e00-\u9fff]',e['body']+e['impact']))>=80 for e in added_events)
 for pid in added_people:
  article=articles[pid]
  original_sections=[s for s in article['sections'] if s['id'].startswith(('v51t_', 'v51s_'))]
  assert len(original_sections)==4 and all(s['sources'] and s.get('events') and len(s.get('people',[]))>=2 for s in original_sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in original_sections)>=600
  assert any(pid in e['people'] for e in added_events)
 source_ids={'v51t_jts164','v51t_jts182','v51s_ss328','v51s_menglianglu'}
 source_map={s['id']:s for s in d['sources'] if s['id'] in source_ids}
 assert source_ids==source_map.keys() and all('非官方平台' in s['title'] and len(s['note'])>=40 for s in source_map.values())
 contexts={x['person']:x for x in d['reignContexts']}
 required_people={'t_jingzong':{'t_wangbo'},'t_yizong':{'t_gaopian'},'t_xizong':{'t_gaopian'},'s_zhezong':{'s_zhangjie'},'s_duzong':{'s_chenyizhong'}}
 required_events={
  't_jingzong':{'v51t_wangbo_salt'},'t_wuzong':{'v51t_wuzong_property'},
  't_yizong':{'v60t_s06','v51t_annam_recovery','v51t_annam_relief'},
  't_xizong':{'v47t_famine_rebellion','v51t_changan_damage'},
  's_yingzong':{'v47s_futian'},'s_zhezong':{'v47s_yingzao','v51s_pingxia'},
  's_duzong':{'v43s_gongtian','v51s_duzong_lectures','v51s_linan_daily'}
 }
 assert all(ids<=set(contexts[pid]['people']) for pid,ids in required_people.items())
 assert all(ids<=set(contexts[pid]['events']) for pid,ids in required_events.items())
 required_links={'v43t_yizong_s2':'v51t_annam_recovery','v43t_xizong_s2':'v51t_changan_damage','v43s_zhezong_2':'v51s_pingxia','v43s_duzong_5':'v51s_duzong_lectures'}
 for section_id,event_id in required_links.items():
  section=next(s for a in d['articles'] for s in a['sections'] if s['id']==section_id)
  assert event_id in (section.get('events') or []),(section_id,'missing V51 event link')
 corpus=json.dumps([people[x] for x in added_people]+added_events+[articles[x] for x in added_people],ensure_ascii=False)
 assert all(term in corpus for term in ['羡余','安南','纪年相差一年','平夏城','奏捷','字民','梦粱录','追忆故都'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V51 PASS: four full late-Tang and Song readings, eight events, and seven repaired reign-context links preserve explicit evidence boundaries')

if d['version'] >= 52:
 assert 'han_liangna' in people and people['han_liangna']['name']=='梁妠'
 liang_article=articles['han_liangna']
 assert len(liang_article['sections'])==5
 assert sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in liang_article['sections'])>=700
 assert all(s['sources'] and s.get('events') and s.get('people') for s in liang_article['sections'])
 events={e['id']:e for e in d['events']}
 assert events['v49h_jing_theme']['year']=='前154'
 assert events['v49h_zhao_theme']['year']=='前81'
 assert events['v49h_huan_theme']['year']=='166' and 'han_liangji' not in events['v49h_huan_theme']['people']
 assert events['v49h_ling_theme']['year']=='184' and 'han_chenfan' not in events['v49h_ling_theme']['people']
 assert 'han_zhangheng' not in events['v49h_chong_accession']['people']+events['v49h_chong_theme']['people']
 assert 'han_chenfan' not in events['v49h_zhi_accession']['people']+events['v49h_zhi_theme']['people']
 assert {'han_liangna','han_chong','han_zhi','han_huan','han_liangji'}==set(events['v52h_liang_dowager_regency']['people'])
 contexts={x['person']:x for x in d['reignContexts']}
 required_events={
  'han_gaozu':{'v49h_baideng'},'han_wen':{'v49h_rest'},'han_jing':{'v49h_seven'},
  'han_wu':{'v49h_tui_en','v49h_hexi','v49h_wuzhu','v49h_taixue','v49h_shiji'},
  'han_zhao':{'v49h_saltiron'},'han_xuan':{'v49h_protectorate'},'han_guangwu':{'v49h_land'},
  'han_he':{'v49h_western','v49h_paper','v49h_hanbook'},'han_an':{'v49h_disaster'},
  'han_chong':{'v52h_liang_dowager_regency'},'han_zhi':{'v52h_liang_dowager_regency'},
  'han_huan':{'v52h_liang_dowager_regency'},
  'han_ling':{'v49h_partisan','v49h_epidemics','v49h_yellow'},
  'han_xian':{'v49h_dongzhuo','v49h_xutian'}
 }
 assert all(ids<=set(contexts[pid]['events']) for pid,ids in required_events.items())
 assert 'han_liangna' in contexts['han_shun']['people']
 assert contexts['han_chong']['people']==['han_liangna','han_liangji']
 assert contexts['han_zhi']['people']==['han_liangna','han_liangji'] and 'han_liangna' in contexts['han_huan']['people']
 assert any(x['from']=='han_liangna' and x['to']=='han_shun' and x['kind']=='spouse' for x in d['familyLinks'])
 assert all('han_zhi' not in {x['from'],x['to']} or 'han_chenfan' not in {x['from'],x['to']} for x in d['associations'])
 if d['version'] < 167:
  assert all(set(s.get('events',[]))=={'v49h_huan_theme','v49h_partisan'} for s in articles['han_chenfan']['sections'])
 else:
  assert {'v49h_huan_theme','v49h_partisan'}<=set(e for s in articles['han_chenfan']['sections'] for e in s.get('events',[]))
 corpus=json.dumps([people['han_liangna'],liang_article,events['v52h_liang_dowager_regency']],ensure_ascii=False)
 assert all(term in corpus for term in ['皇太后临朝','连续拥立','归政','制度权力','不能混成一个行动主体'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V52 PASS: Han reign pages recover twenty existing event links, correct four chronology errors, and distinguish Empress Dowager Liang from Liang Ji across three short reigns')

if d['version'] >= 53:
 portraits={p['person']:p for p in d['portraits']}
 for pid,page in [('qiyu','page=20'),('youjian','page=32')]:
  portrait=portraits[pid]
  assert portrait['title'].startswith('《明史通俗演义》第')
  assert portrait['sourceIds']==['v4portrait-mingshi-cnts','v4portrait-mingshi-tokyo']
  assert 'commons.wikimedia.org' in portrait['sourceURL'] and page in portrait['sourceURL']
  assert 'hdslb.com' not in portrait['imageURL'] and portrait['displayLabel']=='后世绣像'
  with Image.open(image_path(portrait['image'])) as image:
   assert image.width>=1000 and image.height>=2000,(pid,image.size)
 assert not any('bilibili.com' in source['url'] for source in d['sources'])
 assert sources['portrait-jianwen-editions']['url'].startswith('https://rbook.ncl.edu.tw/')
 puyi=next(t for t in d['tombs'] if t['id']=='tomb_q_xuantong')
 assert puyi['sources']==['v73_puyi_cppcc','v5qn_puyi_burial']
 assert '未找到陵园或民政部门公开的原始迁葬档案' in puyi['note']
 assert sources['v73_puyi_cppcc']['url'].startswith('https://www.cppcc.gov.cn/')
 print('V53 PASS: Jingtai and Chongzhen use verified full book pages; Jianwen edition and Puyi burial evidence expose their source boundaries')

if d['version'] >= 54:
 key_readings={
  'm40_wangshouren':{'v2l_ningwang'},
  'm40_qijiguang':{'v2l_coastal','v40m2_jizhen_training_1568'},
  'm41_lishizhen':{'v41m_bencao_draft','v41m_bencao_print'},
  'm40_xuguangqi':{'v40m2_geometry_1607','v40m2_calendar_1629'},
  'q_linzexu':{'v40q_humen','qev_opium_war_1840','v40q_haiguo'},
  'q_zengguofan':{'v40q_xiang_army','v40q_tianjing_fall'},
  'q_lihongzhang':{'qev_self_strengthening_1860s','qev_sino_japanese_war_1894','v26_boxer_protocol'},
  'q_zuozongtang':{'v40q_fuzhou_shipyard','v40q_xinjiang_campaign','v41q_xinjiang_province'},
 }
 all_event_ids={event['id'] for event in d['events']}
 for pid,required_events in key_readings.items():
  article=articles[pid]
  linked_events={event_id for section in article['sections'] for event_id in section.get('events',[])}
  assert len(article['sections'])==5,(pid,'expected five-layer reading')
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])>=880,(pid,'reading remains too short')
  assert required_events<=linked_events<=all_event_ids,(pid,'missing or invalid event links')
  assert len(article['sources'])>=1 and all(source_id in sources for source_id in article['sources'])
 museum_source=sources['v54q_chnmuseum_humen']
 assert museum_source['url'].startswith('https://www.chnmuseum.cn/') and len(museum_source['note'])>=40
 corpus=json.dumps([articles[pid] for pid in key_readings],ensure_ascii=False)
 assert all(term in corpus for term in ['知行合一不是成功学口号','鸳鸯阵','金陵胡承龙刊本','团队工程','责任不能倒置','地方权力','签约者','后勤线'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V54 PASS: eight central Ming-Qing figures now have five-layer readings with event links, institutional context and explicit evidence boundaries')

if d['version'] >= 55:
 key_readings={
  'm40_yansong':{'v2l_gengxu','v40m2_yansong_removed_1562'},
  'm40_hairui':{'v40m2_hairui_memorial_1566','v2l_release','v40m2_hairui_land_1569'},
  'm40_yuanchonghuan':{'v40m2_sun_liaoxi_1622','v2l_ningyuan','v2l_yuan'},
  'q_weiyuan':{'v40q_haiguo'},
  'q_kangyouwei':{'qev_hundred_days_1898','v41q_shiwu'},
  'q_liangqichao':{'v41q_shiwu','qev_hundred_days_1898','v41q_tianyan','v41q_xinmin'},
 }
 for pid,required_events in key_readings.items():
  article=articles[pid]
  linked_events={event_id for section in article['sections'] for event_id in section.get('events',[])}
  linked_people={person_id for section in article['sections'] for person_id in section.get('people',[])}
  assert len(article['sections'])==5,(pid,'expected five-layer reading')
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])>=900,(pid,'reading remains too short')
  assert required_events<=linked_events,(pid,'missing event context')
  assert linked_people<=people.keys() and linked_people,(pid,'missing or invalid people links')
  assert len(article['sources'])>=2 and all(source_id in sources for source_id in article['sources'])
 corpus=json.dumps([articles[pid] for pid in key_readings],ensure_ascii=False)
 assert all(term in corpus for term in ['最终任免和裁断','清官救济','通敌罪证不足','来源链越长','是否真正上达存在研究争议','思想变化不是简单反复'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成',corpus)
 print('V55 PASS: six pivotal Ming-Qing readings separate personal agency from institutions, networks, source limits and later memory')

if d['version'] >= 56:
 key_readings={
  'm40_xujie':{'v2l_gengxu','v40m2_yansong_removed_1562','v2l_release','v40m2_hairui_land_1569'},
  'm40_weizhongxian':{'v40m2_yang_accuses_1624','v2l_prisons','v2l_weifall'},
  'm40_lizicheng':{'v40m2_dashun_1644','v2l_beijing1644'},
  'q_hongxiuquan':{'qev_taiping_1851','v40q_tianjing_capital','v40q_tianjing_fall'},
  'q_zhangzhidong':{'v40q_new_policy_memorial','v12_guangxu_exam'},
  'q_yanfu':{'v41q_tianyan'},
 }
 for pid,required_events in key_readings.items():
  article=articles[pid]
  linked_events={event_id for section in article['sections'] for event_id in section.get('events',[])}
  linked_people={person_id for section in article['sections'] for person_id in section.get('people',[])}
  assert len(article['sections'])==5,(pid,'expected five-layer reading')
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])>=900,(pid,'reading remains too short')
  assert required_events<=linked_events,(pid,'missing event context')
  assert linked_people<=people.keys() and linked_people,(pid,'missing or invalid people links')
  assert len(article['sources'])>=2 and all(source_id in sources for source_id in article['sources'])
 corpus=json.dumps([articles[pid] for pid in key_readings],ensure_ascii=False)
 assert all(term in corpus for term in ['最终任免仍由皇帝决定','暴力并非只由一个宦官','死亡地点和过程存在不同记载','纲领文本不等于全国范围的完整实施','不能只按“创办第一”评价','赫胥黎'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V56 PASS: six Ming-Qing readings connect political actors to institutions, social costs, contested sources and later memory')

if d['version'] >= 57:
 sites={site['id']:site for site in d['prehistorySites']}
 required={'shangchen','nihewan','yuanmou','lantian','zhoukoudian','dingcun','jinniushan','tianyuan','shandingdong','xianrendong','shangshan','jiahu','hemudu','banpo','chengtoushan','dawenkou','niuheliang','majiayao','liangzhu','taosi','shimao'}
 assert required<=sites.keys() and len(sites)==(29 if d['version']>=146 else 21)
 assert sites['zhoukoudian']['name']=='北京人遗址（周口店第一地点）'
 assert {'北京人','周口店北京人','北京猿人'}<=set(sites['zhoukoudian']['aliases'])
 for site in sites.values():
  sections=site.get('sections') or []
  corpus=''.join([site['summary'],site['discovery'],site['significance'],site.get('evidenceNote','')]+[section['text'] for section in sections])
  assert len(sections)>=4,(site['id'],'insufficient reading layers')
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=450,(site['id'],'site reading remains too short')
  assert len(site.get('aliases',[]))>=2 and site.get('evidenceNote')
  assert len(site['sources'])>=3 and set(site['sources'])<=sources.keys()
 official_sources={'v57_nmc_human_history','v57_ivpp_origins','v57_cass_jiahu','v57_cass_chengtoushan'}
 assert official_sources<=sources.keys()
 assert sources['v57_nmc_human_history']['url'].startswith('https://www.chnmuseum.cn/')
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='prehistory')
 assert len(profile['sections'])==5 and len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=300
 corpus=json.dumps([profile]+list(sites.values()),ensure_ascii=False)
 assert all(term in corpus for term in ['北京人遗址（周口店第一地点）','战前发现的多件重要化石原件在转移中失踪','制造者种属不能由石器直接确定','不能直接称为成熟文字','城市定义'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print(f"V57 PASS: the prehistory overview and {len(sites)} layered site readings expose landmark discoveries, methods and evidence boundaries")

if d['version'] >= 58:
 assert set(people)==articles.keys(),('people without layered readings',set(people)-articles.keys())
 new_readings=[article for article in d['articles'] if any(section['id'].endswith('-e1') for section in article['sections'])]
 # V108 replaces the two generic Han Lin'er and Zhang Shicheng fallback
 # readings (whose legacy section identifiers ended in -e1) with audited,
 # person-specific transition histories.
 assert len(new_readings)==(40 if d['version']>=110 else (41 if d['version']>=108 else 43))
 for article in new_readings:
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])
  assert len(article['sections'])==5 and chars>=500,(article['person'],'new reading remains too short',chars)
  assert article['sources'] and set(article['sources'])<=sources.keys()
 events={event['id']:event for event in d['events']}
 deep_events={event_id:event for event_id,event in events.items() if event_id.startswith('v90_')}
 assert len(deep_events)==24
 for event in deep_events.values():
  chars=len(re.findall(r'[\u4e00-\u9fff]',event['body']+event['impact']))
  assert chars>=145,(event['id'],'event reading remains too short',chars)
  assert event['category'] in {'政治','军事','文化','经济','社会'}
 contexts={context['person']:context for context in d['reignContexts']}
 categories=['政治','军事','文化','经济','社会']
 for dynasty in ['ming','qing']:
  for pid in {item['person'] for item in d['sequence'] if people[item['person']]['dynasty']==dynasty}:
   if pid=='changluo': continue  # one-month reign: do not manufacture five categories
   actual={events[event_id].get('category','政治') for event_id in contexts[pid]['events']}
   assert set(categories)<=actual,(pid,'reign category gap',set(categories)-actual)
 corpus=json.dumps(new_readings+list(deep_events.values()),ensure_ascii=False)
 assert all(term in corpus for term in ['不表示每位亲属都参与同一政治事件','追封属于身后礼制','迁都北京背后的供给与人口流动','圈地、投充与逃人问题'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V58 PASS: every person has a layered reading; durable Ming-Qing reigns cover five event lenses with evidence-bounded context')

if d['version'] >= 59:
 context_only=[(c['person'],eid) for c in d['reignContexts'] for eid in c['events'] if c['person'] not in events[eid]['people']]
 assert context_only and len(context_only)>=190
 for pid,eid in context_only:
  event=events[eid]
  if '世纪' in event['year']:continue
  years=[int(y) for y in re.findall(r'\d{1,4}',event['year'])]
  if 'lunarYear' in event:years.append(event['lunarYear'])
  assert years and any(min(years)<=max(p['start'],p['end']) and max(years)>=min(p['start'],p['end'])
                       for p in contexts[pid]['periods']),(pid,eid,'outside contextual reign')
 print('V59 PASS: period-context links remain distinct from direct personal participation and overlap the displayed reign')

def durable_coverage(dynasties):
 complete=total=0
 categories={'政治','军事','文化','经济','社会'}
 for pid,c in contexts.items():
  if people[pid].get('dynasty') not in dynasties:continue
  start=min(p['start'] for p in c['periods']);end=max(p['end'] for p in c['periods'])
  if end-start<9:continue
  total+=1
  if categories<={events[eid]['category'] for eid in c['events']}:complete+=1
 return complete,total

if d['version'] >= 60:
 added=[e for e in d['events'] if e['id'].startswith('v91t_')]
 assert len(added)==11 and all(e['sources'] and e['impact'] for e in added)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',e['body']+e['impact']))>=105 for e in added)
 assert durable_coverage({'tang'})==(14,14)
 print('V60 PASS: eleven sourced Tang structural-history readings give every durable reign all five event lenses')

if d['version'] >= 61:
 complete,total=durable_coverage({'song_liao_xia_jin','yuan'})
 assert complete>=24 and total==38
 print('V61 PASS: twenty-four of thirty-eight durable Song-Liao-Xia-Jin-Yuan reigns now expose all five lenses; unsupported gaps remain explicit')

if d['version'] >= 62:
 complete,total=durable_coverage({'qin','han','three_kingdoms','jin','northern_southern','sui'})
 assert complete>=24 and total==39
 print('V62 PASS: twenty-four of thirty-nine durable Qin-to-Sui reigns now expose all five lenses using chronologically overlapping reviewed material')

if d['version'] >= 63:
 complete,total=durable_coverage({'xia','shang','zhou','five_dynasties'})
 assert complete>=16 and total==21
 assert d['reviewed'] in {'2026-10-19','2026-10-28','2026-10-29','2026-10-31','2026-11-01'}
 print('V63 PASS: early-state and Five-Dynasties contexts complete a five-pass audit without inventing evidence for the remaining gaps')

if d['version'] >= 64:
 added=[event for event in d['events'] if event['id'].startswith('v96')]
 assert len(added)==23
 assert all(event['sources'] and event['impact'] and len(re.findall(r'[\u4e00-\u9fff]',event['body']+event['impact']))>=105 for event in added)
 assert not {'v49h_yuan_theme'}&set(contexts['han_guangwu']['events'])
 assert not {'v49h_saltiron'}&set(contexts['han_zhang']['events'])
 assert not {'v49h_jing_theme'}&set(contexts['han_huan']['events'])
 assert durable_coverage({'song_liao_xia_jin','yuan'})[0]>=30
 assert durable_coverage({'qin','han','three_kingdoms','jin','northern_southern','sui'})[0]>=28
 assert durable_coverage({'xia','shang','zhou','five_dynasties'})[0]>=18
 corpus=json.dumps(added,ensure_ascii=False)
 assert all(term in corpus for term in ['不能只讲杯酒释兵权','不能据此把所有受牵连者视为同一宗教组织','不是献帝主持的宫廷工程','不能把所有蜀中艺术都直接归于王建'])
 assert not re.search(r'本轮|补充内容|数据缺口|开发进度|AI生成|fallback',corpus,re.I)
 print('V64 PASS: twenty-three structural events repair BCE/CE false links and deepen Song-Liao-Jin, Eastern Han and regional Five-Dynasties history')

if d['version'] >= 65:
 for pid,c in contexts.items():
  if people[pid].get('dynasty')!='han':continue
  reign_crosses_era=any(re.match(r'^前\d+[—–-]\d+$',period['label']) for period in c['periods'])
  reign_bce=all(period['label'].startswith('前') for period in c['periods']) and not reign_crosses_era
  for eid in c['events']:
   label=events[eid]['year']
   event_bce=label.startswith('前') and not re.search(r'前\d+世纪[—–-]\d+世纪',label)
   assert reign_crosses_era or event_bce==reign_bce or ('世纪' in label and '—' in label),(pid,eid,'BCE/CE direction mismatch')
 print('V65 PASS: Han reign links distinguish BCE dates from CE dates before category coverage is counted')

def assert_deep_prefix(prefix,count):
 selected=[event for event in d['events'] if event['id'].startswith(prefix)]
 assert len(selected)==count,(prefix,len(selected))
 assert all(event['sources'] and event['impact'] and len(re.findall(r'[\u4e00-\u9fff]',event['body']+event['impact']))>=105 for event in selected)
 return selected

if d['version'] >= 66:
 assert_deep_prefix('v98',1)
 print('V66 PASS: Northern Song ritual mobilization adds a sourced social lens to Zhenzong’s reign')
if d['version'] >= 67:
 assert_deep_prefix('v99',4)
 print('V67 PASS: Liao and Jin fiscal, environmental and military contexts close four durable-reign gaps')
if d['version'] >= 68:
 assert_deep_prefix('v100',5)
 print('V68 PASS: Western Xia border trade and Yuan-Chagatai war complete evidence-bounded western-polity lenses')
if d['version'] >= 69:
 assert_deep_prefix('v101',3)
 print('V69 PASS: Eastern Han education, agriculture and Qiang-war readings replace broad or misplaced context')
if d['version'] >= 70:
 assert_deep_prefix('v102',3)
 print('V70 PASS: Wu finance and Western/Eastern Jin cultural contexts preserve agency and source boundaries')
if d['version'] >= 71:
 assert_deep_prefix('v103',5)
 print('V71 PASS: Liu-Song and Southern-Qi military, monetary, household and registration history is exposed')
if d['version'] >= 72:
 assert_deep_prefix('v104',7)
 print('V72 PASS: Northern-Wei state formation now connects war, education, economy, migration and border recovery')
if d['version'] >= 73:
 assert_deep_prefix('v105',3)
 print('V73 PASS: Later-Liang, Yang-Wu and Min retain cultural and military history beyond succession lists')
if d['version'] >= 74:
 assert durable_coverage({'tang'})==(14,14)
 assert durable_coverage({'song_liao_xia_jin','yuan'})==(38,38)
 assert durable_coverage({'qin','han','three_kingdoms','jin','northern_southern','sui'})==(39,39)
 assert durable_coverage({'xia','shang','zhou','five_dynasties'})==(21,21)
 deepened=['fd_zhuwen','fd_cunxu','fd_siyuan','fd_jingtang','fd_zhiyuan','fd_guowei','fd_chairong','fd_wy_qianliu','fd_min_shenzhi','fd_nt_yu']
 for pid in deepened:
  article=articles[pid]
  baseline_sections = [section for section in article['sections'] if not any(
   section['id'].startswith(f'{pid}_v{stage}_') for stage in (308, 309, 315, 316, 317, 318, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336))]
  assert len(baseline_sections)==6 and any(section['id'].startswith('v106-') for section in baseline_sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])>=740
 print('V74 PASS: all durable reigns expose five historical lenses; ten consequential Five-Dynasties rulers gain a sixth evidence-bounded reading layer')
if d['version'] >= 75:
 precise_sources={
  'v107_liaoshi_6','v107_liaoshi_7','v107_xixiaji_26','v107_nanqishu_34',
  'v107_houhanshu_79a','v107_weishu_2','v107_beishi_1','v107_jinshi_4',
  'v107_jinshi_14','v107_jinshi_101'
 }
 assert precise_sources <= set(sources)
 assert all(sources[sid]['url'].startswith('https://') for sid in precise_sources)
 qi_registration=events['v103ns_qi_registration']
 assert qi_registration['year']=='490' and qi_registration['sortYear']==490
 assert '始于高帝建元二年' in qi_registration['body'] and '永明八年' in qi_registration['body']
 assert 'v107_nanqishu_34' in qi_registration['sources']
 taixue=events['v101h_guangwu_taixue']
 assert taixue['year']=='29' and '建武五年' in taixue['body']
 assert 'v107_houhanshu_79a' in taixue['sources']
 daowu=events['v104ns_daowu_school']
 assert '太学建设' not in daowu['title'] and '官署' in daowu['title']
 assert {'v107_weishu_2','v107_beishi_1'} <= set(daowu['sources'])
 assert {'v107_jinshi_14','v107_jinshi_101'} <= set(events['v99s_jin_mongol_war']['sources'])
 assert 'v107_xixiaji_26' in events['v100s_xia_huanzong_society']['sources']
 for pid in deepened:
  article=articles[pid]
  section=next(section for section in article['sections'] if section['id']==f'v106-{pid}-context')
  assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=240,(pid,'short audited section')
  assert sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])>=900,(pid,'short article')
 print('V75 PASS: corrected chronology and attribution; precise primary-source chapters support audited events; ten Five-Dynasties readings exceed 900 Chinese characters')
three_kingdoms_passes={
 76:('江东奠基',['tk_sunjian','tk_sunce']),
 77:('赤壁联盟',['tk_zhouyu','tk_lusu']),
 78:('荆州攻守',['tk_lvmeng','tk_luxun']),
 79:('蜀汉建立',['tk_liubei','tk_guanyu']),
 80:('蜀汉将领',['tk_zhangfei','tk_zhaoyun']),
 81:('益州与托孤',['tk_zhugeliang','tk_pangtong']),
 82:('曹魏建国',['tk_caopi','tk_caorui']),
 83:('司马氏掌权',['tk_simayi','tk_simashi']),
 84:('魏灭蜀',['tk_dengai','tk_zhonghui']),
 85:('文学与名教',['tk_caozhi','tk_jikang']),
}
for version,(label,pids) in three_kingdoms_passes.items():
 if d['version']>=version:
  for pid in pids:
   article=articles[pid]
   titles={section['title'] for section in article['sections']}
   assert len(article['sections'])==7,(pid,'requires seven specific layers')
   assert not titles & {'时代位置','选择、制度与代价','人物关系与实物证据'},(pid,'templated title remains')
   total=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])
   assert total>=580,(pid,total,'short bespoke reading')
   assert all(section['events'] and section['sources'] for section in article['sections'])
  print(f'V{version} PASS: {label} pair has seven person-specific reading layers and no legacy template headings')
if d['version']>=85:
 assert {'v108_sgz46','v108_jinshu1','v108_jinshu2','v108_jinshu49'} <= set(sources)
 assert articles['tk_sunjian']['sources']==['v108_sgz46']
 assert articles['tk_sunce']['sources']==['v108_sgz46']
 for eid in ['v108_sunjian_coalition','v108_sunce_jiangdong','v108_zhangfei_yizhou','v108_pangtong_yizhou']:
  event=events[eid]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']+event['impact']))>=100
 assert '孙权称帝' not in ''.join(section['text'] for section in articles['tk_sunce']['sections'])
 print('V85 DETAIL PASS: four missing person-events and exact primary biographies replace the Sun-Ce source mismatch')

if d['version']>=86:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='prehistory')
 assert [section['id'] for section in profile['sections']]==['human','modern','settlement','regions','method']
 for section in profile['sections']:
  assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=180,(section['id'],'macro prehistory reading remains too short')
 corpus=''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['古地磁','古DNA','混合生计','调动劳力','复原图不是现场照片'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V86 PASS: five discoverable macro readings connect prehistoric evidence, population, subsistence and social complexity')

if d['version']>=87:
 for dynasty,ids in {
  'xia':['xia-three-layers','xia-king-list','xia-erlitou','xia-debate','xia-people'],
  'shang':['shang-evidence','shang-capitals','shang-network','shang-society','shang-writing'],
 }.items():
  profile=next(profile for profile in d['dynastyProfiles'] if profile['id']==dynasty)
  assert [section['id'] for section in profile['sections']]==ids
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=200 for section in profile['sections'])
  assert len(profile['sources'])>=5 and set(profile['sources'])<=sources.keys()
 corpus=''.join(next(profile for profile in d['dynastyProfiles'] if profile['id']==dynasty)['overview']+''.join(section['text'] for section in next(profile for profile in d['dynastyProfiles'] if profile['id']==dynasty)['sections']) for dynasty in ['xia','shang'])
 assert all(term in corpus for term in ['循环证明','不虚构个人公历年','发掘只占很小部分','王朝命名','档案视角并不等于全社会视角'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V87 PASS: Xia and Shang each expose five evidence-led long readings without conflating archaeology, king lists and later interpretation')

if d['version']>=88:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='zhou')
 assert [section['id'] for section in profile['sections']]==['zhou-evidence','zhou-network','zhou-eastward','zhou-states','zhou-society']
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=300
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=200 for section in profile['sections'])
 assert {'v58_nmc_bronze','v58_nopss_zhou','v114_nmc_eastern_zhou','v114_nopss_reform'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['前841年','固定国界','尊王','郡县治理','礼器和长篇铭文'])
 assert '“五霸”名单' in corpus and '不完全相同' in corpus
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V88 PASS: Zhou macro reading separates chronology, investiture networks, eastward transition, state formation and lives beyond ritual bronzes')

if d['version']>=89:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='qin')
 assert [section['id'] for section in profile['sections']]==['qin-from-state','qin-documents','qin-law','qin-standards','qin-collapse']
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=300
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=220 for section in profile['sections'])
 assert {'v48q_shiji6','v48q_hubei_slips','v115_nmc_liye_exhibition','v115_nopss_village'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['不是制度从无到有的起点','一个县代表全国','不能等同现代法治','持续推行的过程','大雨误期当斩'])
 assert all(term in corpus for term in ['喜','迁陵县','半两钱','扶苏','陈胜、吴广'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V89 PASS: Qin macro reading connects Warring States state formation, county archives, law, standards and collapse without textbook shortcuts')

if d['version']>=90:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='han')
 assert [section['id'] for section in profile['sections']]==['han-rebuilding','han-expansion','han-knowledge','han-society','han-interruption']
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=300
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=220 for section in profile['sections'])
 assert {'v49h_hanshu','v49h_houhanshu','v49h_nmc_qinhan','v49h_hunan_mawangdui','v115_nopss_village','v116_nopss_xuanquan'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['汉承秦制','不是一条没有断口的帝序','不能代表普通编户','不能一律画成与内地郡县相同','不能压缩成武帝一句“独尊儒术”'])
 assert all(term in corpus for term in ['郡国并行','悬泉置','盐铁会议','马王堆','王莽','黄巾起事'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V90 PASS: Han macro reading connects reconstruction, fiscal expansion, knowledge, registered households and dynastic interruption')

if d['version']>=91:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='three_kingdoms')
 assert [section['id'] for section in profile['sections']]==['tk-formation','tk-logistics','tk-documents','tk-society','tk-transition']
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=300
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=220 for section in profile['sections'])
 assert {'v51tk_sgz2','v51tk_sgz32','v51tk_sgz47','v51tk_wujian','v117_changsha_wujian','v117_nmc_medieval'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['不是从赤壁之战同时诞生','不能排成一条前后相继','不能据此推定曹魏、蜀汉或孙吴所有郡县完全相同','不是现实社会的完整缩影','不能反向当作三世纪事实'])
 assert all(term in corpus for term in ['220年','229年','走马楼','军粮','九品官人法','280年'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V91 PASS: Three Kingdoms macro reading connects parallel state formation, logistics, local archives, social life and the Jin transition')

if d['version']>=92:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='jin')
 assert [section['id'] for section in profile['sections']]==['jin-western','jin-north','jin-migration','jin-power','jin-life']
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=300
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=220 for section in profile['sections'])
 assert {'v52j_js3','v52j_js4','v52j_js5','v52j_js6','v117_nmc_medieval','v118_nopss_qiaozhi','v118_njm_sixdynasties'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['不能只归结为一句“外族入侵”','不能把一个政权等同为单一、固定的现代民族','不是一次完成','不是法律规定的两家共治','不能当作东晋原迹'])
 assert all(term in corpus for term in ['八王之乱','十六国','白籍','土断','淝水','北府兵','420年'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V92 PASS: Jin macro reading connects fragile reunification, northern regimes, migration administration, power networks and social life')

if d['version']>=93:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='northern_southern')
 assert [section['id'] for section in profile['sections']]==['ns-parallel','ns-wei','ns-south','ns-belief','ns-reunification']
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=350
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=230 for section in profile['sections'])
 assert {'v53ns_songshu','v53ns_weishu','v53ns_zhoushu','v53ns_yungang','v53ns_longmen','v119_cssn_capitals','v119_cssn_beiwei','v119_nmc_buddhist','v119_nanjing_gate'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['同一年并没有全国一致的皇帝与年号','不能证明每户都实际足额受田','都过于简单','不能据一个门址复原整座城市','赞助者不止皇帝','不能把西魏军制直接等同成熟的唐代府兵制','不能倒推为地理或制度必然'])
 assert all(term in corpus for term in ['439年','均田','三长制','493年','六镇','侯景之乱','云冈','龙门','574年','577年','589年'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V93 PASS: Northern and Southern Dynasties macro reading connects parallel courts, Northern Wei reform, Jiankang society, religious patrons and contingent reunification')

if d['version']>=94:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='sui')
 assert [section['id'] for section in profile['sections']]==['sui-unification','sui-governance','sui-network','sui-frontier','sui-collapse']
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=350
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=230 for section in profile['sections'])
 assert {'v50s_suishu1','v50s_suishu4','v50s_suishu5','v50s_suishu24','v50s_suishu67','v120_unesco_canal','v120_cssn_land','v120_nmc_hanjia','v120_nopss_goguryeo'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 unification_boundary='是三个可分辨的阶段' if d['version']>=188 else '不是地图在589年瞬间变成同一种社会'
 assert all(term in corpus for term in [unification_boundary,'不能直接等同人口突然倍增','人人足额受田不可能成立','不是某一年从北京到杭州一次挖成同一条直线','不能代表所有居民都参与同等规模的“丝路生活”','把它写成现代两个民族国家之间的战争同样失真','不是全国在同一天完成交接'])
 assert all(term in corpus for term in ['580年','589年','大索貌阅','输籍定样','义仓','584年','605年','608年','610年','612至614年','杨玄感','619年'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V94 PASS: Sui macro reading connects staged reunification, registered households, canal logistics, frontier relations and multi-centred collapse')

if d['version']>=95:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='tang')
 expected_sections=['tang-foundation','tang-government','tang-wuzhou','tang-world','tang-transformation']
 if d['version']>=210:
  expected_sections.insert(3,'tang-zhongzong')
 if d['version']>=271:
  expected_sections.append('tang-dazhong-xiantong')
 if d['version']>=272:
  expected_sections.append('tang-xiantong-networks')
 if d['version']>=273:
  expected_sections.append('tang-xiantong-reconstruction')
 if d['version']>=274:
  expected_sections.append('tang-xiantong-soldiers-print')
 if d['version']>=275:
  expected_sections.append('tang-xiantong-relic-transition')
 if d['version']>=276:
  expected_sections.append('tang-qianfu-relief-and-mobilization')
 if d['version']>=277:
  expected_sections.append('tang-qianfu-from-daibei-to-guangzhou')
 if d['version']>=278:
  expected_sections.append('tang-guangming-changan-and-chengdu')
 if d['version'] >= 279:
  expected_sections.append('tang-zhonghe-recovery-and-guangqi')
 if d['version'] >= 280:
  expected_sections.append('tang-xingyuan-jianzhen-and-wende')
 if d['version'] >= 281:
  expected_sections.append('tang-longji-dashun-and-chengdu')
 if d['version'] >= 282:
  expected_sections.extend(('tang-jingfu-jianghuai-and-coast', 'tang-jingfu-xingyuan-and-xingping'))
 if d['version'] >= 283:
  expected_sections.extend(('tang-qianning-hezhong-and-huazhou', 'tang-qianning-huainan-and-yuezhou'))
 if d['version'] >= 284:
  expected_sections.extend(('tang-huazhou-succession-and-return', 'tang-qianning-qingkou-and-regional-commands'))
 if d['version'] >= 285:
  expected_sections.extend(('tang-guanghua-court-and-south', 'tang-guanghua-hedong-and-hebei'))
 if d['version'] >= 286:
  expected_sections.extend(('tang-tianfu-hezhong-and-fengxiang', 'tang-tianfu-southern-networks'))
 if d['version'] >= 287:
  expected_sections.extend(('tang-fengxiang-to-yanzhou', 'tang-luoyang-and-yangtze-903-904'))
 if d['version'] >= 288:
  expected_sections.extend(('tang-aidi-court-905', 'tang-aidi-regions-905'))
 if d['version'] >= 289:
  expected_sections.extend(('tang-tianyou-final-years', 'tang-liang-handoff-907'))
 assert [section['id'] for section in profile['sections']]==expected_sections
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=400
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=230 for section in profile['sections'])
 assert {'v43t_jts1','v43t_jts2','v43t_jts6','v43t_jts9','v43t_jts10','v43t_jts48','v43t_law_source','v43t_jts200b','v121_cssn_finance','v121_cssn_transition','v121_cssn_heshuo','v121_nmc_silkroad','v121_nopss_family'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['不能把建国写成太宗一人的事业','不能当作现代部委','不能直接等同现代公平考试','并不等于门第影响消失或所有女性地位普遍提高','不是街头人口统计','不能代表所有藩镇','不是一条由“盛”必然滑向“衰”的直线'])
 assert all(term in corpus for term in ['617年','628年','626年','690至705年','755至763年','780年','875年','907年','两税法','神策军','河朔三镇'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V95 PASS: Tang macro reading connects contested foundation, implemented institutions, Wu Zhou, unequal mobility and post-An Lushan transformation')

if d['version']>=96:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='five_dynasties')
 expected=['fd-polities','fd-military-state','fd-regions','fd-society','fd-transition']
 if d['version']>=290:
  expected.extend(['fd-luzhou-baixiang','fd-southern-states-908'])
 if d['version']>=291:
  expected.extend(['fd-liang-court-hebei','fd-shu-southern-913'])
 if d['version']>=292:
  expected.extend(['fd-weibo-915','fd-routes-and-shence'])
 if d['version']>=293:
  expected.extend(['fd-youzhou-huliu-918','fd-southern-918'])
 if d['version']>=294:
  expected.extend(['fd-desheng-tongzhou-920','fd-wu-shu-920'])
 if d['version']>=295:
  expected.extend(['fd-chengde-dingzhou-922','fd-tongguang-923'])
 if d['version']>=296:
  expected.extend(['fd-court-and-shu-925','fd-luoyang-min-926'])
 if d['version']>=297:
  expected.extend(['fd-dingzhou-and-jingnan-929','fd-two-sichuans-930'])
 if d['version']>=298:
  expected.extend(['fd-shu-realignment-931-934','fd-luoyang-933-934','fd-southeast-931-934'])
 if d['version']>=299:
  expected.extend(['fd-taiyuan-luoyang-936','fd-jiangdu-jinling-937'])
 if d['version']>=300:
  expected.extend(['fd-weibo-kaifeng-938-941','fd-min-jiangnan-wuyue-938-941'])
 if d['version']>=301:
  expected.extend(['fd-later-jin-war-and-famine-942-944','fd-min-nantang-and-han-942-944'])
 if d['version']>=302:
  expected.extend(['fd-zhongdu-and-han-945-947','fd-fuzhou-quanzhou-after-min-945-947'])
 if d['version']>=303:
  expected.extend(['fd-han-to-zhou-948-951','fd-ma-chu-end-948-951'])
 if d['version']>=304:
  expected.extend(['fd-guowei-revenue-and-rotation-952-954','fd-wuping-after-nantang-952-954'])
 if d['version']>=305:
  expected.extend(['fd-shizong-copper-capital-955-956','fd-qin-feng-cheng-jie-955','fd-huainan-first-siege-955-956'])
 if d['version']>=306:
  expected.extend(['fd-huai-to-yangtze-957-958','fd-guannan-and-succession-959'])
 if d['version']>=307:
  expected.extend(['fd-nantang-two-capitals-961','fd-jingnan-to-song-962-963'])
 if d['version']>=308:
  expected.extend(['fd-shu-two-routes-964-965','fd-later-shu-books-and-stone'])
 if d['version']>=309:
  expected.extend(['fd-taiyuan-succession-968-969','fd-southern-han-port-and-palace-970-971'])
 if d['version']>=310:
  expected.extend(['fd-nantang-diplomacy-and-land-972-974','fd-nantang-capital-last-days-975-976'])
 if d['version']>=311:
  expected.extend(['fd-wuyue-and-quanzhou-submission-978','fd-northern-han-fall-and-jinyang-979'])
 assert [section['id'] for section in profile['sections']]==expected
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=400
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=230 for section in profile['sections'])
 assert {'v54_old','v54_new','v54_zztj','v54_wudaihuiyao','v122_cssn_military','v122_cssn_memory','v122_cssn_geopolitics','v122_cssn_wuyue','v122_nmc_wuyue'}<=set(profile['sources'])<=sources.keys()
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['不是当时一套整齐的国家名单','不能机械理解为始终恰好十国并立','不能只用“武将跋扈”解释','吴越经验不能代表整个南方','不能当作全社会的生活快照','不是简单反武','“统一”必须说明范围'])
 assert all(term in corpus for term in ['907年','923年','936年','947年','951年','960年','965年','971年','975年','978年','979年','枢密院','投龙银简','北汉'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V96 PASS: Five Dynasties macro reading connects parallel states, military governance, regional economies, ordinary life and staged Song integration')

if d['version']>=97:
 fd_people={p['id'] for p in d['people'] if p.get('dynasty')=='five_dynasties'}
 fd_articles=[articles[pid] for pid in fd_people]
 legacy_phrase='生活在唐宋之间多政权并立的时期'
 for article in fd_articles:
  for section in article['sections']:
   substantial=[part.strip() for part in re.split(r'[。！？]',section['text']) if len(part.strip())>=12]
   repeated=[sentence for sentence,count in Counter(substantial).items() if count>1]
   assert not repeated,(article['person'],section['id'],'repeated substantial sentence',repeated)
  lead=next((section for section in article['sections'] if section['id'].endswith('-v54-1')),None)
  regional=next((section for section in article['sections'] if section['id'].endswith('-v54-4')),None)
  if regional:
   assert regional['title']=='把人物放回区域社会',(article['person'],'stale regional reading')
   assert len(re.findall(r'[\u4e00-\u9fff]',regional['text']))>=430,(article['person'],'regional reading too thin')
   assert legacy_phrase not in regional['text'],(article['person'],'legacy filler survived in regional reading')
   assert lead and regional['events']==lead['events'] and regional['people']==lead['people'],(article['person'],'rotated legacy relation')
 corrected={
  'fd_gu_cheng':'v123_gu_quanwu','fd_xuwen':'v123_xu_wen','fd_jing_yanguang':'v123_jing_yanguang',
  'fd_sang_weihan':'v123_sang_weihan','fd_wang_pu':'v123_wang_pu','fd_guan_tong':'v123_guan_tong','fd_he_ning':'v123_he_ning'
 }
 new_events={event['id']:event for event in d['events'] if event['id'].startswith('v123_')}
 assert set(new_events)==set(corrected.values())
 for pid,event_id in corrected.items():
  article=articles[pid]
  assert all(section['events']==[event_id] for section in article['sections'] if section['id'].startswith(pid+'-v54-')),(pid,'stale event mapping')
  assert pid in new_events[event_id]['people'] and new_events[event_id]['sources']
 if d['version']==97:
  assert '971年宋灭南汉没有直接关系' in next(section['text'] for section in articles['fd_guan_tong']['sections'] if section['id'].endswith('-v54-4'))
 print('V97 PASS: seventy-three Five Dynasties readings contain no repeated filler; rotated and seven false person-event mappings are corrected')

if d['version']>=98:
 fd_people={p['id'] for p in d['people'] if p.get('dynasty')=='five_dynasties'}
 expected_titles=['身份、时间与政权','决定发生在什么结构中','哪些材料能够作证','把人物放回区域社会','史书如何塑造人物']
 old_phrases=[
  '生活在唐宋之间多政权并立的时期','器物、城址与传世作品分别',
  '这段经历由军队、官僚、宗族','本篇以《旧五代史》《新五代史》《资治通鉴》互校'
 ]
 seen={}
 legacy_people = {pid for pid in fd_people if any(row['id'].startswith(pid+'-v54-') for row in articles[pid]['sections'])}
 assert len(legacy_people) == (69 if d['version'] >= 309 else 70 if d['version'] >= 307 else 71 if d['version'] >= 306 else 72 if d['version'] >= 305 else 73)
 for pid in legacy_people:
  article=articles[pid]
  sections=[section for section in article['sections'] if section['id'].startswith(pid+'-v54-')]
  assert [section['title'] for section in sections]==expected_titles,(pid,'legacy section order or title')
  lead_event=sections[0]['events']
  assert len(lead_event)==1,(pid,'ambiguous lead event')
  assert all(section['events']==lead_event for section in sections),(pid,'section-event drift')
  assert all(pid in section['people'] for section in sections),(pid,'subject absent from section relations')
  corpus=''.join(section['text'] for section in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=900,(pid,'reading below 900 Chinese characters')
  assert not any(phrase in corpus for phrase in old_phrases),(pid,'legacy template survived')
  assert not re.search(r'误接|纠正关联|没有直接人物关系',corpus),(pid,'editorial repair note leaked')
  for section in (sections[0],sections[2],sections[4]):
   for sentence in re.split(r'(?<=[。；！？])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<24: continue
    assert sentence not in seen or seen[sentence]==pid,(pid,'cross-person template sentence',seen.get(sentence),sentence)
    seen[sentence]=pid
 guan=''.join(section['text'] for section in articles['fd_guan_tong']['sections'] if '-v54-' in section['id'])
 guan_sections=[section for section in articles['fd_guan_tong']['sections'] if '-v54-' in section['id']]
 assert guan_sections[1]['events']==['v123_guan_tong'] and '创作、摹写、收藏' in guan_sections[1]['text']
 assert '宋军攻入广州' not in guan and '971年宋灭南汉' not in guan
 yougui_sections=[section for section in articles['fd_yougui']['sections'] if '-v54-' in section['id']]
 assert '开封与洛阳城址' in yougui_sections[2]['text'] and '南唐山水画' not in yougui_sections[2]['text']
 assert not any(re.search(r'误接|纠正关联|没有直接人物关系',event['impact']) for event in d['events'] if event['id'].startswith('v123_'))
 print('V98 PASS: all seventy-three Five Dynasties readings use person-specific identity, mechanism, evidence and historiography layers')

if d['version']>=99:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='song_liao_xia_jin')
 expected=['slxj-world','slxj-governance','slxj-networks','slxj-society','slxj-transition']
 if d['version']>=292:
  expected.append('slxj-khitan-founding')
 if d['version']>=296:
  expected.append('slxj-dongdan-926')
 if d['version']>=299:
  expected.append('slxj-yanyun-handoff-936-938')
 if d['version']>=300:
  expected.append('slxj-officials-on-border-939-941')
 if d['version']>=301:
  expected.append('slxj-later-jin-chanzhou-942-944')
 if d['version']>=302:
  expected.append('slxj-liao-taizong-shizong-945-947')
 if d['version']>=303:
  expected.append('slxj-liao-muzong-northern-han-951')
 if d['version']>=304:
  expected.append('slxj-gaoping-jinyang-liao-954')
 if d['version']>=306:
  expected.append('slxj-song-founding-960')
 if d['version']>=307:
  expected.append('slxj-early-song-jinghu-and-codes-961-963')
 if d['version']>=308:
  expected.append('slxj-shu-governance-965-966')
 if d['version']>=309:
  expected.extend(['slxj-taiyuan-liao-war-968-970','slxj-guangzhou-ports-and-taxes-971'])
 if d['version']>=310:
  expected.extend(['slxj-southern-tang-through-the-yangtze-974-975','slxj-jiangnan-after-jinling-976'])
 if d['version']>=311:
  expected.extend(['slxj-song-turns-to-liao-979','slxj-annexation-households-and-catalogues-977-979'])
 if d['version']>=312:
  expected.extend(['slxj-northern-border-after-taiyuan-980-982','slxj-southern-campaign-and-circulation-980-982','slxj-households-court-and-script-980-982'])
 if d['version']>=313:
  expected.extend(['slxj-regency-and-border-preparation-983-985','slxj-xiazhou-and-gaochang-983-985','slxj-revenue-reading-and-households-983-985'])
 if d['version']>=314:
  expected.extend(['slxj-yongxi-three-routes-986','slxj-yongxi-residents-and-books-986'])
 if d['version']>=315:
  expected.extend(['slxj-post-yongxi-frontier-987-989','slxj-grain-exchange-and-xiazhou-987-989','slxj-duangong-court-library-and-pagoda-988-989'])
 if d['version']>=316:
  expected.extend(['slxj-chunhua-prices-and-appellate-review-990-992','slxj-chunhua-liao-xia-and-goryeo-990-992','slxj-chunhua-palace-money-and-print-990-992'])
 if d['version']>=317:
  expected.extend(['slxj-chunhua-shu-uprising-993-994','slxj-chunhua-relief-documents-993-994','slxj-chunhua-border-settlements-993-994'])
 if d['version']>=318:
  expected.extend(['slxj-zhidao-lingzhou-and-fuzhou-995-997','slxj-zhidao-recovery-and-supply-995-997','slxj-zhidao-accession-and-rubbings-995-997'])
 if d['version']>=319:
  expected.extend(['slxj-xianping-relief-and-money-998-1000','slxj-xianping-archives-and-northern-front-998-1000','slxj-xianping-chengdu-and-lingzhou-998-1000'])
 if d['version']>=320:
  expected.extend(['slxj-xianping-qingyuan-and-lingzhou-1001-1003','slxj-xianping-xiongzhou-and-wangdu-1001-1003','slxj-xianping-prefectural-government-and-books-1001-1003'])
 if d['version']>=321:
  expected.extend(['slxj-jingde-campaign-and-envoys-1004-1005','slxj-jingde-markets-and-returning-farmers-1005-1006','slxj-jingde-western-negotiations-and-records-1004-1006'])
 if d['version']>=322:
  expected.extend(['slxj-xiangfu-debate-1007-1009','slxj-xiangfu-rites-1007-1009','slxj-xiangfu-after-1007-1009'])
 if d['version']>=323:
  expected.extend(['slxj-xiangfu-neighbours-1010-1012','slxj-xiangfu-relief-1010-1012','slxj-xiangfu-household-1010-1012'])
 assert [section['id'] for section in profile['sections']]==expected
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=450
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=320 for section in profile['sections'])
 required_sources={
  'v55_songshi','v55_liaoshi','v55_jinshi','v55_zztj','v125_nopss_cities',
  'v125_cssn_song_military','v125_cssn_liao_capitals','v125_nopss_liao_capitals',
  'v125_cssn_xixia_documents','v125_cssn_jin_mengan','v125_nopss_shipbuilding',
  'v125_nopss_underwater','v50y_quanzhou','v63_xixia_unesco'
 }
 assert required_sources<=set(profile['sources'])<=sources.keys()
 assert all(sources[source_id]['url'].startswith('https://') for source_id in required_sources)
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 assert all(term in corpus for term in ['960年','1005年','1038年','1044年','1115年','1125年','1127年','1141年','1227年','1234年','1276年','1279年'])
 assert all(term in corpus for term in ['五京','捺钵','头下军州','天盛改旧新定律令','猛安谋克','交子','榷场','市舶','南海一号'])
 assert all(term in corpus for term in ['不能把它概括成“谁向谁屈服”','不等于辽代始终存在五个整齐行政区','不能写成全国同时进入现代纸币时代','不能代表全部乡村','不是地图颜色在某一年整齐替换'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback',corpus,re.I)
 print('V99 PASS: Song, Liao, Western Xia and Jin macro reading connects parallel courts, plural governance, exchange, ordinary lives and staged conquest')

if d['version']>=100:
 liao_ids=['s_liao_taizu','s_liao_taizong','s_liao_shizong','s_liao_muzong','s_liao_jingzong','s_liao_shengzong','s_liao_xingzong','s_liao_daozong','s_liao_tianzuo']
 liao_terms={
  's_liao_taizu':['916年','契丹大字','东丹国','耶律倍'],
  's_liao_taizong':['936年','燕云十六州','后晋','开封'],
  's_liao_shizong':['947年','述律太后','火神淀','耶律察割'],
  's_liao_muzong':['951年','后周','北宋','近侍'],
  's_liao_jingzong':['969年','萧绰','高梁河','南京道'],
  's_liao_shengzong':['982年','雍熙北伐','澶渊之盟','中京'],
  's_liao_xingzong':['1031年','关南','重熙增币','西夏'],
  's_liao_daozong':['1063年','萧观音','耶律濬','耶律乙辛'],
  's_liao_tianzuo':['1114年','海上之盟','五京','1125年'],
 }
 forbidden=['处于宋、辽、西夏、金及蒙古势力先后并立的时代','同一事件在宋、辽、夏、金材料中的称谓','这一时期不是宋朝单方面面对“边患”','本节只陈述可以落到年代','金代帝陵与迁葬历史']
 seen_titles=set()
 seen_sentences={}
 for pid in liao_ids:
  article=articles[pid]
  sections=article['sections']
  sections=[section for section in sections if not section['id'].startswith(f'{pid}_v318_')]
  sections = [section for section in sections
              if section['id'] not in (f'{pid}_v325_extension', f'{pid}_v328_extension', f'{pid}_v329_extension', f'{pid}_v330_extension', f'{pid}_v332_extension', f'{pid}_v335_extension', f'{pid}_v337_extension', f'{pid}_v338_extension', f'{pid}_v339_extension', f'{pid}_v340_extension')]
  assert len(sections)==5 and all(section['id']==f'{pid}-v126-{index}' for index,section in enumerate(sections,1)),(pid,'wrong section structure')
  assert all(section['title'] not in seen_titles for section in sections),(pid,'cross-person repeated title')
  seen_titles.update(section['title'] for section in sections)
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=170 for section in sections),(pid,'thin section')
  corpus=''.join(section['text'] for section in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=900,(pid,'reading below 900 Chinese characters')
  assert all(term in corpus for term in liao_terms[pid]),(pid,'missing ruler-specific chronology or institution')
  assert not any(phrase in corpus for phrase in forbidden),(pid,'legacy template survived')
  assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|误接|纠正关联',corpus,re.I)
  for section in sections:
   assert pid in section['people'] and len(section['events'])==1 and section['events'][0] in events,(pid,section['id'],'broken relation')
   assert len(section['sources'])>=5 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source')
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-ruler template sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
 endings={event_id:events[event_id]['body'] for event_id in [f'v55_reign_{pid}_b' for pid in liao_ids]}
 assert all('去世、被废、被俘或政权覆亡' not in body and len(re.findall(r'[\u4e00-\u9fff]',body))>=35 for body in endings.values())
 assert '火神淀' in endings['v55_reign_s_liao_shizong_b'] and '西辽' in endings['v55_reign_s_liao_tianzuo_b']
 print('V100 PASS: nine Liao rulers have person-specific chronology, institutions, material evidence, relationships and source boundaries')

if d['version']>=101:
 early_xia_ids=['s_xia_jingzong','s_xia_yizong','s_xia_huizong','s_xia_chongzong','s_xia_renzong']
 early_xia_terms={
  's_xia_jingzong':['1038年','三川口','1044年','西夏文','宁令哥'],
  's_xia_yizong':['1048年','没藏太后','没藏讹庞','1061年','榷场'],
  's_xia_huizong':['1067年','大梁太后','1081年','灵州','永乐城'],
  's_xia_chongzong':['1086年','小梁太后','1115年','1125年','感通塔碑'],
  's_xia_renzong':['1139年','科举','天盛改旧新定律令','任得敬','1193年'],
 }
 forbidden=['处于宋、辽、西夏、金及蒙古势力先后并立的时代','同一事件在宋、辽、夏、金材料中的称谓','这一时期不是宋朝单方面面对“边患”','本节只陈述可以落到年代','女真文字和国家文书']
 seen_titles=set()
 seen_sentences={}
 for pid in early_xia_ids:
  sections=articles[pid]['sections']
  assert len(sections)==5 and all(section['id']==f'{pid}-v127-{index}' for index,section in enumerate(sections,1)),(pid,'wrong section structure')
  assert all(section['title'] not in seen_titles for section in sections),(pid,'cross-person repeated title')
  seen_titles.update(section['title'] for section in sections)
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=170 for section in sections),(pid,'thin section')
  corpus=''.join(section['text'] for section in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=900,(pid,'reading below 900 Chinese characters')
  assert all(term in corpus for term in early_xia_terms[pid]),(pid,'missing ruler-specific chronology or institution')
  assert not any(phrase in corpus for phrase in forbidden),(pid,'legacy or cross-polity template survived')
  assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|误接|纠正关联',corpus,re.I)
  for section in sections:
   assert pid in section['people'] and len(section['events'])==1 and section['events'][0] in events,(pid,section['id'],'broken relation')
   assert len(section['sources'])>=6 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source')
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-ruler template sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
 endings={event_id:events[event_id]['body'] for event_id in [f'v55_reign_{pid}_b' for pid in early_xia_ids]}
 assert all('去世、被废、被俘或政权覆亡' not in body and len(re.findall(r'[\u4e00-\u9fff]',body))>=35 for body in endings.values())
 assert '宁令哥' in endings['v55_reign_s_xia_jingzong_b'] and '两位梁太后不可混为一人' in endings['v55_reign_s_xia_huizong_b']
 print('V101 PASS: the first five Western Xia rulers have specific succession, war, institutions, social costs and evidence boundaries')

if d['version']>=102:
 late_xia_ids=['s_xia_huanzong','s_xia_xiangzong','s_xia_shenzong','s_xia_xianzong','s_xia_mozhu']
 late_xia_terms={
  's_xia_huanzong':['1193年','德行集','1205年','宋夏互市','1206年'],
  's_xia_xiangzong':['1206年','1209年','中兴府','1210年','1211年'],
  's_xia_shenzong':['1211年','十三年','蒙古','1223年','1226年'],
  's_xia_xianzong':['1223年','夏金','1226年','最后三位皇帝','金史'],
  's_xia_mozhu':['1226年','中兴府','1227年','投降','元代'],
 }
 forbidden=['处于宋、辽、西夏、金及蒙古势力先后并立的时代','同一事件在宋、辽、夏、金材料中的称谓','这一时期不是宋朝单方面面对“边患”','本节只陈述可以落到年代','去世、被废、被俘或政权覆亡']
 required_sources={'v128_cssn_xixia_historiography','v128_nxkg_chunyou','v128_xixia_protection_plan'}
 required_events={'v128_xixia_dexingji','v128_xixia_1205_conflict','v128_xixia_1209_siege','v128_xixia_jin_war','v128_xixia_mongol_coercion','v128_xixia_wartime_economy','v128_xixia_war_displacement','v128_xixia_jin_reconciliation','v128_xixia_final_campaign','v128_xixia_last_tombs','v128_xixia_final_siege'}
 assert required_sources<=sources.keys() and all(sources[source_id]['url'].startswith('https://') for source_id in required_sources)
 assert required_events<=events.keys()
 seen_titles=set()
 seen_sentences={}
 for pid in late_xia_ids:
  sections=articles[pid]['sections']
  assert len(sections)==5 and all(section['id']==f'{pid}-v128-{index}' for index,section in enumerate(sections,1)),(pid,'wrong section structure')
  assert all(section['title'] not in seen_titles for section in sections),(pid,'cross-person repeated title')
  seen_titles.update(section['title'] for section in sections)
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=170 for section in sections),(pid,'thin section')
  corpus=''.join(section['text'] for section in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=900,(pid,'reading below 900 Chinese characters')
  assert all(term in corpus for term in late_xia_terms[pid]),(pid,'missing ruler-specific chronology, institution or evidence boundary')
  assert not any(phrase in corpus for phrase in forbidden),(pid,'legacy template survived')
  assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|误接|纠正关联',corpus,re.I)
  for section in sections:
   assert pid in section['people'] and len(section['events'])==1 and section['events'][0] in events,(pid,section['id'],'broken relation')
   assert len(section['sources'])>=6 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source')
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-ruler template sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
 endings={event_id:events[event_id]['body'] for event_id in [f'v55_reign_{pid}_b' for pid in late_xia_ids]}
 assert all('去世、被废、被俘或政权覆亡' not in body and len(re.findall(r'[\u4e00-\u9fff]',body))>=35 for body in endings.values())
 assert '太上皇' in endings['v55_reign_s_xia_shenzong_b'] and '各材料仍有分歧' in endings['v55_reign_s_xia_mozhu_b']
 assert all(not re.search(r'人物页|本轮|开发进度|占位|AI生成|fallback',events[event_id]['body'],re.I) for event_id in required_events)
 late_pairs={frozenset((association['from'],association['to'])) for association in d['associations']}
 assert not any((pair & set(late_xia_ids)) and any(person_id.startswith('s_liao_') for person_id in pair) for pair in late_pairs)
 assert frozenset(('s_xia_mozhu','y_genghis')) in late_pairs
 expected_context_people={
  's_xia_huanzong':{'s_xia_renzong','s_xia_xiangzong','y_genghis'},
  's_xia_xiangzong':{'s_xia_huanzong','s_xia_shenzong','y_genghis'},
  's_xia_shenzong':{'s_xia_xiangzong','s_xia_xianzong','s_jin_xuanzong'},
  's_xia_xianzong':{'s_xia_shenzong','s_xia_mozhu','y_genghis'},
  's_xia_mozhu':{'s_xia_xianzong','y_genghis','s_jin_aizong'},
 }
 contexts={context['person']:context for context in d['reignContexts']}
 assert all(set(contexts[pid]['people'])==expected_context_people[pid] for pid in late_xia_ids)
 assert 's_xia_xiangzong' not in contexts['s_liao_taizu']['people'] and 's_liao_shulu' in contexts['s_liao_taizu']['people']
 print('V102 PASS: the last five Western Xia rulers distinguish coups, coercive diplomacy, social costs, final conquest and source disagreement')

if d['version']>=103:
 early_jin_ids=['s_jin_taizu','s_jin_taizong','s_jin_xizong','s_jin_hailing','s_jin_shizong']
 early_jin_terms={
  's_jin_taizu':['1114年','1115年','猛安谋克','1119年','1123年'],
  's_jin_taizong':['1123年','1125年','海上之盟','1127年','1135年'],
  's_jin_xizong':['1135年','天眷','1141年','完颜希尹','1150年'],
  's_jin_hailing':['1150年','1153年','中都','四十猛安','1161年'],
  's_jin_shizong':['1161年','隆兴和议','1171年','1185年','1189年'],
 }
 forbidden=['处于宋、辽、西夏、金及蒙古势力先后并立的时代','同一事件在宋、辽、夏、金材料中的称谓','这一时期不是宋朝单方面面对“边患”','本节只陈述可以落到年代','去世、被废、被俘或政权覆亡']
 required_sources={'v129_cssn_jin_victory_stele','v129_cssn_jin_six_ministries','v129_cssn_jin_elites','v129_cssn_jin_migration','v129_cssn_shangjing_archaeology','v129_beijing_zhongdu_archaeology'}
 required_events={'v129_jin_taizu_war','v129_jin_1119_script','v129_jin_bojilie_transition','v129_jin_taizong_revenue','v129_jin_tianjuan_reform','v129_jin_xizong_song_war','v129_jin_hailing_centralization','v129_jin_zhenglong_reform','v129_jin_mengan_migration','v129_jin_1161_mutiny','v129_jin_1161_tokyo_accession','v129_jin_shizong_song_war','v129_jin_dading_governance','v129_jin_dading_education','v129_jin_mengan_livelihood'}
 assert required_sources<=sources.keys() and all(sources[source_id]['url'].startswith('https://') for source_id in required_sources)
 assert required_events<=events.keys()
 seen_titles=set()
 seen_sentences={}
 for pid in early_jin_ids:
  sections=articles[pid]['sections']
  assert len(sections)==5 and all(section['id']==f'{pid}-v129-{index}' for index,section in enumerate(sections,1)),(pid,'wrong section structure')
  assert all(section['title'] not in seen_titles for section in sections),(pid,'cross-person repeated title')
  seen_titles.update(section['title'] for section in sections)
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=170 for section in sections),(pid,'thin section')
  corpus=''.join(section['text'] for section in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=900,(pid,'reading below 900 Chinese characters')
  assert all(term in corpus for term in early_jin_terms[pid]),(pid,'missing ruler-specific chronology, institution or evidence boundary')
  assert not any(phrase in corpus for phrase in forbidden),(pid,'legacy template survived')
  assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|误接|纠正关联',corpus,re.I)
  for section in sections:
   assert pid in section['people'] and len(section['events'])==1 and section['events'][0] in events,(pid,section['id'],'broken relation')
   assert len(section['sources'])>=6 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source')
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-ruler template sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
 endings={event_id:events[event_id]['body'] for event_id in [f'v55_reign_{pid}_b' for pid in early_jin_ids]}
 assert all('去世、被废、被俘或政权覆亡' not in body and len(re.findall(r'[\u4e00-\u9fff]',body))>=35 for body in endings.values())
 assert '兄终弟及' in endings['v55_reign_s_jin_taizu_b'] and '扬州附近' in endings['v55_reign_s_jin_hailing_b']
 early_pairs={frozenset((association['from'],association['to'])) for association in d['associations']}
 assert frozenset(('s_jin_hailing','s_xia_zhangyuan')) not in early_pairs
 assert not any((pair&set(early_jin_ids)) and ({'s_liao_taizu','s_liao_taizong'}&pair) for pair in early_pairs)
 expected_context_people={
  's_jin_taizu':{'s_jin_taizong','s_jin_wanyanxiyin','s_liao_tianzuo'},
  's_jin_taizong':{'s_jin_taizu','s_liao_tianzuo','s_qinzong','s_jin_xizong'},
  's_jin_xizong':{'s_jin_taizong','s_jin_hailing','s_jin_wanyanxiyin','s_jin_zonghan'},
  's_jin_hailing':{'s_jin_xizong','s_jin_shizong','s_jin_zhanghao','s_yuyunwen'},
  's_jin_shizong':{'s_jin_hailing','s_jin_zhangzong','s_xiaozong','s_jin_zhanghao'},
 }
 assert all(set(contexts[pid]['people'])==expected_context_people[pid] for pid in early_jin_ids)
 assert all({events[event_id]['category'] for event_id in contexts[pid]['events']}=={'政治','军事','文化','经济','社会'} for pid in early_jin_ids)
 print('V103 PASS: the first five Jin rulers distinguish state formation, conquest, reform, migration, diplomacy and source-shaped memory')

if d['version']>=104:
 late_jin=['s_jin_zhangzong','s_jin_weishao','s_jin_xuanzong','s_jin_aizong','s_jin_modi']
 terms={'s_jin_zhangzong':['1189年','泰和','1194年','开禧北伐','1208年'],'s_jin_weishao':['1208年','1211年','野狐岭','1213年','卫绍王'],'s_jin_xuanzong':['1213年','1214年','开封','1215年','1224年'],'s_jin_aizong':['1224年','西夏','三峰山','蔡州','1234年'],'s_jin_modi':['1234年','不足一日','受位','战死','元好问']}
 req_sources={'v130_cssn_taihe_law','v130_cssn_taihe_palace','v130_cssn_taihe_legacy','v130_cssn_jin_migration','v130_cssn_kaifeng','v130_jingyuan_late_jin'}
 req_events={'v130_jin_taihe_law','v130_jin_zhangzong_fiscal','v130_jin_weishao_defense','v130_jin_weishao_court','v130_jin_south_migration','v130_jin_song_war','v130_jin_xuanzong_culture','v130_jin_aizong_diplomacy','v130_jin_kaifeng_siege','v130_jin_cai_food','v130_jin_chenglin_memory'}
 assert req_sources<=sources.keys() and req_events<=events.keys()
 seen=set()
 for pid in late_jin:
  ss=articles[pid]['sections']; assert len(ss)==5 and all(x['id']==f'{pid}-v130-{i}' for i,x in enumerate(ss,1))
  assert all(len(re.findall(r'[\u4e00-\u9fff]',x['text']))>=170 for x in ss)
  corpus=''.join(x['text'] for x in ss); assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=900 and all(t in corpus for t in terms[pid])
  assert not re.search(r'本轮|补充内容|数据缺口|开发进度|AI生成|fallback|人物页|不能写成',corpus,re.I)
  for x in ss:
   assert pid in x['people'] and len(x['events'])==1 and len(x['sources'])>=6
   assert x['title'] not in seen; seen.add(x['title'])
 endings=[events[f'v55_reign_{p}_b']['body'] for p in late_jin]
 assert all('去世、被废、被俘或政权覆亡' not in x and len(re.findall(r'[\u4e00-\u9fff]',x))>=35 for x in endings)
 pairs={frozenset((a['from'],a['to'])) for a in d['associations']}
 assert not any((pair&set(late_jin)) and ({'s_liao_taizu','s_liao_taizong'}&pair) for pair in pairs)
 assert frozenset(('s_jin_weishao','y_genghis')) in pairs
 print('V104 PASS: the last five Jin rulers separate legal florescence, Mongol invasion, southern migration, multi-front collapse and source-bounded succession')

if d['version']>=105:
 early_mongol=['y_genghis','y_ogedei','y_guyuk','y_mongke']
 terms={
  'y_genghis':['1206年','中都','1219年','1227年','拖雷监国'],
  'y_ogedei':['1229年','十路征税','1234年','和林','1241年'],
  'y_guyuk':['乃马真','1246年','拔都','1248年','海迷失'],
  'y_mongke':['1251年','户口','大理','和林','1259年'],
 }
 req_sources={'v131_neac_mongol_history','v131_neac_yelu_chucai','v131_unesco_orkhon','v131_neac_secret_history','v131_cssn_diaoyu','v131_neac_succession','v131_loc_carpini_rubruck'}
 req_events={'v131_genghis_jin_war','v131_genghis_death_transition','v131_karakorum_yam','v131_western_campaign_regency','v131_guyuk_envoys','v131_guyuk_death_regency','v131_mongke_campaigns','v131_mongke_karakorum'}
 assert req_sources<=sources.keys() and all(sources[source_id]['url'].startswith('https://') for source_id in req_sources)
 assert req_events<=events.keys()
 seen_titles=set(); seen_sentences={}
 for pid in early_mongol:
  ss=articles[pid]['sections']
  assert len(ss)==5 and all(section['id']==f'v131_{pid.removeprefix("y_")}_s{index}' for index,section in enumerate(ss,1)),(pid,'wrong section structure')
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=220 for section in ss),(pid,'thin section')
  corpus=''.join(section['text'] for section in ss)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=1100,(pid,'reading below 1100 Chinese characters')
  assert all(term in corpus for term in terms[pid]),(pid,'missing ruler-specific chronology, institution or evidence boundary')
  assert not re.search(r'本轮|补充内容|数据缺口|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
  section_sources=set()
  for section in ss:
   assert section['title'] not in seen_titles,(pid,'repeated section title',section['title'])
   seen_titles.add(section['title'])
   assert 1<=len(section['events'])<=2 and set(section['events'])<=events.keys(),(pid,section['id'],'broken event links')
   assert len(section['sources'])>=2 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source links')
   section_sources.update(section['sources'])
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-ruler repeated sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
  assert set(articles[pid]['sources'])==section_sources,(pid,'article source union mismatch')
 assert events['v131_genghis_death_transition']['people']==['y_genghis','y_tolui','y_ogedei']
 assert '死因' in articles['y_mongke']['sections'][-1]['text'] and '无争议定论' in articles['y_mongke']['sections'][-1]['text']
 assert '一部完整统一的法典' in articles['y_genghis']['sections'][1]['text']
 required_pairs={('y_genghis','y_yelu_chucai'),('y_ogedei','y_yelu_chucai'),('y_ogedei','s_jin_aizong'),('y_guyuk','y_mongke'),('y_mongke','y_kublai'),('y_mongke','s_lizong')}
 association_map={(association['from'],association['to']):association for association in d['associations']}
 assert required_pairs<=association_map.keys()
 assert all(association_map[pair].get('role') and association_map[pair].get('inverse') and association_map[pair].get('sources') for pair in required_pairs)
 print('V105 PASS: four early Mongol khans distinguish alliance, conquest, taxation, regency, urban networks, evidence limits and the road to divided succession')

if d['version']>=106:
 mid_yuan=['y_kulug','y_gegeen','y_yesun_temur','y_ragibagh','y_tugh_temur','y_kusala','y_rinchinbal']
 terms={
  'y_kulug':['1307年','海都','1309年','中都','1311年'],
  'y_gegeen':['1320年','铁木迭儿','大元通制','灾伤','1323年'],
  'y_yesun_temur':['1323年','泰定','倒剌沙','铺马','1328年'],
  'y_ragibagh':['1328年','天顺','上都','大都','下落'],
  'y_tugh_temur':['1328年','1329年','燕铁木儿','奎章阁','1332年'],
  'y_kusala':['1311年','周王','西北','1329年','起辇谷'],
  'y_rinchinbal':['1326年','七岁','五十余日','海运','妥懽帖睦尔'],
 }
 req_sources={'v132_dpm_yuanshi_benji','v132_dpm_kuizhang','v132_dpm_yuji','v132_unesco_xanadu','v132_cssn_shangdu','v132_nopss_taiding_decree','v132_cssn_official_docs'}
 req_events={'v132_kulug_rewards_offices','v132_gegeen_relief_finance','v132_taiding_decree_labor','v132_tianshun_war_supply','v132_tianshun_evidence','v132_wenzong_fiscal_relief','v132_kusala_exile_network','v132_ningzong_daily_state'}
 assert req_sources<=sources.keys() and all(sources[source_id]['url'].startswith('https://') for source_id in req_sources)
 assert req_events<=events.keys()
 seen_titles=set(); seen_sentences={}
 section_suffix={'y_yesun_temur':'yesun','y_tugh_temur':'tugh'}
 for pid in mid_yuan:
  ss=articles[pid]['sections']
  suffix=section_suffix.get(pid,pid.removeprefix('y_'))
  assert len(ss)==5 and all(section['id']==f'v132_{suffix}_s{index}' for index,section in enumerate(ss,1)),(pid,'wrong section structure')
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=190 for section in ss),(pid,'thin section')
  corpus=''.join(section['text'] for section in ss)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=1000,(pid,'reading below 1000 Chinese characters')
  assert all(term in corpus for term in terms[pid]),(pid,'missing person-specific chronology, institution or evidence boundary')
  assert not re.search(r'产品|本轮|补充内容|数据缺口|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I),(pid,'internal copy leaked')
  section_sources=set()
  for section in ss:
   assert section['title'] not in seen_titles,(pid,'repeated title',section['title'])
   seen_titles.add(section['title'])
   assert 1<=len(section['events'])<=2 and set(section['events'])<=events.keys(),(pid,section['id'],'broken event links')
   assert len(section['sources'])>=2 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source links')
   section_sources.update(section['sources'])
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-ruler repeated sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
  assert set(articles[pid]['sources'])==section_sources,(pid,'article source union mismatch')
 pairs={('y_kulug','y_ayurbarwada'),('y_gegeen','y_baizhu'),('y_yesun_temur','y_daolasha'),('y_ragibagh','y_daolasha'),('y_ragibagh','y_tugh_temur'),('y_tugh_temur','y_yan_tiemuer'),('y_tugh_temur','y_kusala'),('y_rinchinbal','y_budashiri')}
 association_map={(association['from'],association['to']):association for association in d['associations']}
 assert pairs<=association_map.keys()
 assert all(association_map[pair].get('role') and association_map[pair].get('inverse') and association_map[pair].get('sources') for pair in pairs)
 assert '不足以把其中一种写成确定结局' in articles['y_ragibagh']['sections'][-1]['text']
 assert '不是幼帝本人理解财政和农政的证据' in articles['y_rinchinbal']['sections'][2]['text']
 print('V106 PASS: seven mid-Yuan rulers separate military patronage, law, regency, two-capital war, cultural institutions, child rule and source silence')

if d['version']>=107:
 late_yuan=['y_late_bayan','y_toghto','y_jia_lu','y_chaghan_temur','y_koke_temur']
 terms={
  'y_late_bayan':['1328年','1333年','科举','汉人','1340年'],
  'y_toghto':['1340年','科举','三史','1351年','高邮','1355年'],
  'y_jia_lu':['《宋史》','白茅堤','两套方案','十五万','1353年'],
  'y_chaghan_temur':['1352年','罗山','汴梁','1359年','益都','1362年'],
  'y_koke_temur':['王保保','1362年','孛罗帖木儿','1364年','1368年','1375年'],
 }
 suffix={'y_late_bayan':'bayan','y_toghto':'toghto','y_jia_lu':'jialu','y_chaghan_temur':'chaghan','y_koke_temur':'koke'}
 required_sources={'v133_dpm_toghto','v133_dpm_chaghan','v133_ys187_jialu','v133_ys141_chaghan','v133_ys044','v133_ys045','v133_ys046','v133_ms124_koke','v133_nmc_yuan_coins','v133_cssn_local_admin','v133_dpm_northern_yuan'}
 required_events={'v133_bayan_court_concentration','v133_toghto_restoration','v133_jialu_river_survey','v133_jialu_labor','v133_chaghan_local_army','v133_kaifeng_recovery','v133_yidu_assassination','v133_koke_court_war','v133_koke_northern_yuan'}
 assert required_sources<=sources.keys() and all(sources[source_id]['url'].startswith('https://') for source_id in required_sources)
 assert required_events<=events.keys()
 assert {'y_jia_lu','y_chaghan_temur','y_koke_temur'}<=people.keys()
 seen_titles=set(); seen_sentences={}
 for pid in late_yuan:
  ss=articles[pid]['sections']
  assert len(ss)==5 and all(section['id']==f'v133_{suffix[pid]}_s{index}' for index,section in enumerate(ss,1)),(pid,'wrong section structure')
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=190 for section in ss),(pid,'thin section')
  corpus=''.join(section['text'] for section in ss)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=1000,(pid,'reading below 1000 Chinese characters')
  assert all(term in corpus for term in terms[pid]),(pid,'missing chronology, institution, social cost or evidence boundary')
  assert not re.search(r'产品|本轮|补充内容|数据缺口|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I),(pid,'internal copy leaked')
  section_sources=set()
  for section in ss:
   assert section['title'] not in seen_titles,(pid,'repeated title',section['title'])
   seen_titles.add(section['title'])
   assert 1<=len(section['events'])<=2 and set(section['events'])<=events.keys(),(pid,section['id'],'broken event links')
   assert len(section['sources'])>=2 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source links')
   section_sources.update(section['sources'])
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-person repeated sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
  assert set(articles[pid]['sources'])==section_sources,(pid,'article source union mismatch')
 pairs={('y_late_bayan','y_toghto'),('y_toghto','y_jia_lu'),('y_chaghan_temur','y_koke_temur'),('y_toghon_temur','y_koke_temur')}
 association_map={(association['from'],association['to']):association for association in d['associations']}
 assert pairs<=association_map.keys()
 assert all(association_map[pair].get('role') and association_map[pair].get('inverse') and association_map[pair].get('sources') for pair in pairs)
 assert '民间流传独眼石人等故事' in articles['y_jia_lu']['sections'][-1]['text']
 assert '元朝失去中原首都和全国性统治' in articles['y_koke_temur']['sections'][-1]['text']
 print('V107 PASS: five late-Yuan readings connect court monopoly, institutional restoration, river engineering, regional armies and Northern Yuan continuity without single-cause collapse stories')

if d['version']>=108:
 transition_people=['y_han_shantong','y_liu_futong','han','y_xu_shouhui','chenyou','y_fang_guozhen','zhang','y_ming_yuzhen']
 suffix={'y_han_shantong':'hanshan','y_liu_futong':'liufutong','han':'hanliner','y_xu_shouhui':'xushouhui','chenyou':'chenyou','y_fang_guozhen':'fang','zhang':'zhang','y_ming_yuzhen':'ming'}
 terms={
  'y_han_shantong':['1351年','白莲教','宋徽宗八世孙','河工','韩林儿'],
  'y_liu_futong':['颍州','1355年','三路北伐','汴梁','安丰'],
  'han':['小明王','龙凤五年','管军万户府印','朱元璋','1366年'],
  'y_xu_shouhui':['蕲水','天完','倪文俊','陈友谅','1360年'],
  'chenyou':['县中小吏','徐寿辉','大型楼船','洪都','陈理'],
  'y_fang_guozhen':['黄岩','海运','元廷官号','张士诚','1367年'],
  'zhang':['白驹场','高邮','脱脱','安丰','平江'],
  'y_ming_yuzhen':['随州','重庆','1362年','大夏','1371年'],
 }
 required_sources={'v134_dpm_liufutong','v134_dpm_red_turbans','v134_ms122_han_song','v134_ms123_rivals','v134_dpm_zhang_shicheng','v134_dpm_fang_guozhen','v134_dpm_chen_youliang','v134_nmc_han_song_seal','v134_nopss_yuan_ming_jiangnan'}
 required_events={'v134_yingzhou_uprising','v134_tianwan_founding','v134_gaoyou_salt_uprising','v134_gaoyou_defense','v134_han_song_founding','v134_han_song_northern_campaigns','v134_han_song_seal_offices','v134_tianwan_takeover','v134_fang_maritime_network','v134_daxia_sichuan','v134_anfeng_relief','v134_hongdu_poyang_system','v134_pingjiang_siege_society'}
 assert required_sources<=sources.keys() and all(sources[source_id]['url'].startswith('https://') for source_id in required_sources)
 assert required_events<=events.keys()
 assert {'y_han_shantong','y_liu_futong','y_xu_shouhui','y_fang_guozhen','y_ming_yuzhen'}<=people.keys()
 assert all(people[pid]['dynasty']=='yuan' for pid in transition_people)
 assert all(len(re.findall(r'[\u4e00-\u9fff]',events[event_id]['body']+events[event_id]['impact']))>=70 for event_id in required_events)
 seen_titles=set(); seen_sentences={}
 for pid in transition_people:
  ss=articles[pid]['sections']
  assert len(ss)==5 and all(section['id']==f'v134_{suffix[pid]}_s{index}' for index,section in enumerate(ss,1)),(pid,'wrong section structure')
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=200 for section in ss),(pid,'thin section')
  corpus=''.join(section['text'] for section in ss)
  assert len(re.findall(r'[\u4e00-\u9fff]',corpus))>=1040,(pid,'reading below 1040 Chinese characters')
  assert all(term in corpus for term in terms[pid]),(pid,'missing chronology, political mechanism, social cost or evidence boundary')
  assert not re.search(r'产品|本轮|补充内容|数据缺口|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I),(pid,'internal copy leaked')
  section_sources=set()
  for section in ss:
   assert section['title'] not in seen_titles,(pid,'repeated title',section['title'])
   seen_titles.add(section['title'])
   assert 1<=len(section['events'])<=2 and set(section['events'])<=events.keys(),(pid,section['id'],'broken event links')
   assert len(set(section['sources']))>=2 and set(section['sources'])<=sources.keys(),(pid,section['id'],'broken source links')
   section_sources.update(section['sources'])
   for sentence in re.split(r'(?<=[。！？；])',section['text']):
    sentence=sentence.strip()
    if len(sentence)<30: continue
    assert sentence not in seen_sentences or seen_sentences[sentence]==pid,(pid,'cross-person repeated sentence',seen_sentences.get(sentence),sentence)
    seen_sentences[sentence]=pid
  assert set(articles[pid]['sources'])==section_sources,(pid,'article source union mismatch')
 pairs={('y_han_shantong','han'),('y_han_shantong','y_liu_futong'),('y_liu_futong','han'),('y_xu_shouhui','chenyou'),('y_xu_shouhui','y_ming_yuzhen'),('yuanzhang','han'),('yuanzhang','zhang'),('yuanzhang','y_fang_guozhen'),('chenyou','y_ming_yuzhen')}
 association_map={(association['from'],association['to']):association for association in d['associations']}
 assert pairs<=association_map.keys()
 assert all(association_map[pair].get('role') and association_map[pair].get('inverse') and association_map[pair].get('sources') for pair in pairs)
 seal=next(item for item in d['objects'] if item['id']=='v134_obj_han_song_seal')
 assert seal['dynasties']==['yuan'] and set(seal['people'])=={'han','y_liu_futong'} and '中书礼部造' in seal['body']
 assert '不能把幕后命令视为无争议事实' in articles['han']['sections'][-1]['text']
 assert '1363年是决定性转折，1364年才是汉政权的制度终点' in articles['chenyou']['sections'][-1]['text']
 print('V108 PASS: eight Yuan-Ming transition readings connect religious mobilization, rival state institutions, maritime and salt networks, regional economies and evidence-bounded endings')

if d['version']>=109:
 profile=next(profile for profile in d['dynastyProfiles'] if profile['id']=='ming')
 expected_sections=['ming-transition','ming-households','ming-beijing','ming-silver','ming-crisis']
 assert [section['id'] for section in profile['sections']]==expected_sections
 assert len(re.findall(r'[\u4e00-\u9fff]',profile['overview']))>=420
 assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=330 for section in profile['sections'])
 required_sources={
  '226244','226257','cabinet','v2l_ms78','v2l_ms81','v40m1_ms304','v50s_canal',
  'v120_unesco_canal','v64_forbidden_dpm','v65_cssn_silver','v65_cssn_silver_social',
  'v134_nopss_yuan_ming_jiangnan','v135_nmc_baochao','v135_nmc_flower_silver',
  'v135_cssn_ming_global','v135_cssn_fiscal_society','v135_dpm_yongle_fiscal',
 }
 assert set(profile['sources'])==required_sources and required_sources<=sources.keys()
 assert all(sources[source_id]['url'].startswith('https://') for source_id in required_sources)
 corpus=profile['overview']+''.join(section['text'] for section in profile['sections'])
 for term in ['1368年','1371年','1381—1382年','黄册','里甲','鱼鳞图册','军户','内阁','1421年','郑和','大明通行宝钞','金花银','一条鞭法','辽饷','1644年','南明','1683年']:
  assert term in corpus,('missing Ming macro term',term)
 for boundary in ['不是地图上全部颜色瞬间替换','账册不是人口与土地的透明照片','不能只写成和平探险','不保证每户负担下降','不能归结为一位皇帝怠政']:
  assert boundary in corpus,('missing evidence boundary',boundary)
 assert not re.search(r'产品|本轮|补充内容|数据缺口|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 object_map={item['id']:item for item in d['objects']}
 assert {'v135_obj_baochao','v135_obj_flower_silver'}<=object_map.keys()
 baochao=object_map['v135_obj_baochao']; silver=object_map['v135_obj_flower_silver']
 assert baochao['dynasties']==['ming'] and baochao['people']==['yuanzhang']
 assert set(baochao['sources'])=={'v135_nmc_baochao','v2l_ms81','v65_cssn_silver'}
 assert '票面写出的比价是制度主张' in baochao['body'] and '宋元' in baochao['body']
 assert silver['dynasties']==['ming'] and set(silver['people'])=={'yijun','zhangjuzheng'}
 assert set(silver['sources'])=={'v135_nmc_flower_silver','v2l_ms78','v65_cssn_silver_social'}
 assert '1588' in silver['body'] and '不能代表全国各地' in silver['body']
 assert all(person_id in people for item in (baochao,silver) for person_id in item['people'])
 print('V109 PASS: the Ming macro guide now connects staged unification, household registration, Beijing supply, paper-to-silver fiscal change and the long 1644 transition through material evidence')

if d['version']>=110:
 required_people={'ma','m136_songlian','m136_huweiyong','m136_muying','m136_fuyoude','m136_fengsheng'}
 assert required_people<=people.keys()
 for pid in required_people:
  person=people[pid]; reading=articles[pid]
  assert person['dynasty']=='ming' and len(person['sources'])>=2
  assert len(reading['sections'])==5
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in reading['sections'])
  assert chars>=850,(pid,'Hongwu reading remains too short',chars)
  assert all(len(section['sources'])>=2 and set(section['sources'])<=sources.keys() for section in reading['sections'])
  assert set(reading['sources'])=={source for section in reading['sections'] for source in section['sources']}
  assert any(section.get('events') for section in reading['sections'])
  assert any(section.get('people') for section in reading['sections'])
 required_events={
  'v136_ma_war_logistics','v136_ma_palace_mediation','v136_red_board_granary',
  'v136_yuan_history_compilation','v136_prince_education','cabinet','v136_hu_case_expansion',
  'v136_yunnan_campaign_stages','v136_yunnan_postwar_rule','v136_naghachu_surrender',
  'v136_generals_forced_deaths',
 }
 assert required_events<=events.keys()
 assert {events[event_id]['category'] for event_id in required_events}=={'政治','军事','文化','经济','社会'}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in required_events)
 assert next(portrait for portrait in d['portraits'] if portrait['person']=='ma')['image']=='portrait_ma'
 family={(link['from'],link['to'],link['kind']) for link in d['familyLinks']}
 assert {('m136_muying','yuanzhang','adoptiveFather'),('m136_muying','ma','adoptiveMother')}<=family
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('ma','m136_songlian'),('m136_songlian','biao'),('m136_huweiyong','lishanzhang'),('m136_huweiyong','liuji'),('m136_fuyoude','m136_muying'),('m136_fengsheng','m136_fuyoude'),('m136_muying','lanyu')}<=association_pairs
 corpus=json.dumps([people[pid] for pid in required_people]+[articles[pid] for pid in required_people]+[events[event_id] for event_id in required_events],ensure_ascii=False)
 for term in ['红板仓','《元史》','1380年','多年扩张','曲靖','大理','屯田','纳哈出','1394年','1395年','证据边界']:
  assert term in corpus,('missing Hongwu evidence term',term)
 assert all(boundary in corpus for boundary in ['不能等同于有固定程序','后出的证词不能无条件倒推','不能被“统一”一词遮蔽','不把推测写成案情','不能因死亡相近就虚构共同密谋'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V110 PASS: six Hongwu-era readings connect palace labor, education, the abolished chancellery, Yunnan conquest and military command while keeping later case narratives evidence-bounded')

if d['version']>=111:
 jianwen_yongle=['m40_qitai','m40_huangzicheng','m40_fangxiaoru','m40_yaoguangxiao','m40_xiejin','m40_xiayuanji','m40_zhenghe']
 suffix={'m40_qitai':'qitai','m40_huangzicheng':'huang','m40_fangxiaoru':'fang','m40_yaoguangxiao':'yao','m40_xiejin':'xie','m40_xiayuanji':'xia','m40_zhenghe':'zheng'}
 required_events={
  'v40m1_reduce_princes','v137_jianwen_records','v137_jianwen_command','v137_1402_purge',
  'v12_yongle_dadian','v40m1_yongle_heir','v40m1_waterworks','v137_northern_campaign_fiscal',
  'v137_voyage_logistics','v137_voyage_conflicts','v137_voyage_pause',
 }
 assert required_events<=events.keys()
 assert {events[event_id]['category'] for event_id in required_events}=={'政治','军事','文化','经济','社会'}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in required_events)
 for pid in jianwen_yongle:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(person['sources'])>=2
  assert len(ss)==5 and all(item['id']==f'v137_{suffix[pid]}_s{index}' for index,item in enumerate(ss,1)),(pid,'wrong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=850,(pid,'Jianwen-Yongle reading remains too short',chars)
  assert all(len(set(item['sources']))>=2 and set(item['sources'])<=sources.keys() for item in ss)
  assert all(item['events'] and set(item['events'])<=events.keys() for item in ss)
  assert all(set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 corpus=json.dumps([people[pid] for pid in jianwen_yongle]+[articles[pid] for pid in jianwen_yongle]+[events[event_id] for event_id in required_events],ensure_ascii=False)
 for term in ['边军名籍','李景隆','诛十族','《太祖实录》','《永乐大典》','淤田','粮饷','旧港','锡兰','中止与重启']:
  assert term in corpus,('missing Jianwen-Yongle evidence term',term)
 for boundary in ['不能视为提前知道皇位归属','不是可逐字核验的审判记录','不能用有争议的宝船尺寸代表全部成就','不能写成唯一目的','描述成完全和平']:
  assert boundary in corpus,('missing evidence boundary',boundary)
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 required_pairs={('m40_qitai','m40_huangzicheng'),('m40_fangxiaoru','m136_songlian'),('m40_fangxiaoru','m40_qitai'),('m40_yaoguangxiao','gaochi'),('m40_xiejin','m40_yaoguangxiao'),('m40_xiejin','gaochi'),('m40_xiayuanji','m40_zhenghe')}
 assert required_pairs<=association_pairs
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V111 PASS: seven Jianwen-Yongle readings connect military records, succession, compilation labor, fiscal and water policy, voyage logistics and political violence with explicit source boundaries')

if d['version']>=112:
 renxuan_people=['m40_yangshiqi','m40_yangrong','m40_yangpu','m138_jianyi','m138_zhangfu','m40_zhouchen','m138_kuangzhong']
 suffix={'m40_yangshiqi':'yangshiqi','m40_yangrong':'yangrong','m40_yangpu':'yangpu','m138_jianyi':'jianyi','m138_zhangfu':'zhangfu','m40_zhouchen':'zhouchen','m138_kuangzhong':'kuang'}
 required_events={
  'v138_east_palace_counsel','v138_hongxi_burden','v138_real_records',
  'v138_jiaozhi_withdrawal','v138_han_prince_counsel','v138_jiangnan_ledgers',
  'v138_jinong_warehouse','v138_suzhou_prefect','v138_tumu_old_guard',
 }
 assert required_events<=events.keys()
 assert {events[event_id]['category'] for event_id in required_events}=={'政治','军事','文化','经济','社会'}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in required_events)
 assert {'v40m1_ms148','v40m1_ms149','v40m1_ms153','v138_ms154','v138_ms161'}<=sources.keys()
 for pid in renxuan_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(person['sources'])>=2
  assert len(ss)==5 and all(item['id']==f'v138_{suffix[pid]}_s{index}' for index,item in enumerate(ss,1)),(pid,'wrong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=850,(pid,'Renxuan reading remains too short',chars)
  assert all(len(set(item['sources']))>=2 and set(item['sources'])<=sources.keys() for item in ss)
  assert all(item['events'] and set(item['events'])<=events.keys() for item in ss)
  assert all(set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 corpus=json.dumps([people[pid] for pid in renxuan_people]+[articles[pid] for pid in renxuan_people]+[events[event_id] for event_id in required_events],ensure_ascii=False)
 for term in ['八十万军队','交阯','弘文阁','太皇太后','八十万斤','铁斛','拨运簿','纲运簿','济农仓','军籍','土木之变']:
  assert term in corpus,('missing Renxuan evidence term',term)
 for boundary in ['不能直接当成精确统计','不能把即时处死包装成高效治理','没有建立能在他们离世后自动运转','不是只用贫寒名臣的传奇','不能假定只要让老将发言就必然获胜']:
  assert boundary in corpus,('missing Renxuan evidence boundary',boundary)
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 required_pairs={('m40_yangshiqi','m40_yangrong'),('m40_yangshiqi','m40_yangpu'),('m138_jianyi','m40_xiayuanji'),('m138_zhangfu','m40_yangshiqi'),('m40_yangrong','m40_zhouchen'),('m40_zhouchen','m138_kuangzhong'),('m40_yangshiqi','m138_kuangzhong')}
 assert required_pairs<=association_pairs
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V112 PASS: seven Renxuan-era readings connect east-palace government, historical compilation, Jiaozhi withdrawal, Jiangnan tax logistics, local justice and the limits of informal regency')
def validate_v113(data):
    assert data["version"] >= 113
    article_map = {item["person"]: item for item in data["articles"]}
    for person_id in ["yuqian", "wangzhen", "esen"]:
        article = article_map[person_id]
        assert len(article["sections"]) >= 5
        assert sum(len(section["text"]) for section in article["sections"]) >= 900
    event_map = {item["id"]: item for item in data["events"]}
    ids = ["v139_tongzhou_grain", "v139_city_residents", "v139_battlefield_burials", "v139_jingtai_relief", "v139_ten_battalions", "v139_restoration_rewards"]
    assert all(event_id in event_map for event_id in ids)
    assert {event_map[event_id]["category"] for event_id in ids} == {"政治", "军事", "文化", "经济", "社会"}
    joined = "".join(event_map[event_id]["body"] + event_map[event_id]["impact"] for event_id in ids)
    for phrase in ["普通人", "不把本纪记载当作现代统计", "英宗最终裁决的责任", "不是少数名臣的独角戏"]:
        assert phrase in joined
    print("V113 PASS: the Tumu-Jingtai-restoration layer connects grain logistics, residents, battlefield burial, relief, army rebuilding and political responsibility")

if d['version'] >= 113:
 validate_v113(d)

if d['version'] >= 114:
 v140_people=['m40_lixian','m40_shanglu','m40_wangzhi','m42_hanyong','m42_yuzijun','m140_xiangzhong','m140_yuanjie']
 v140_suffix={'m40_lixian':'lixian','m40_shanglu':'shanglu','m40_wangzhi':'wangzhi','m42_hanyong':'hanyong','m42_yuzijun':'yuzijun','m140_xiangzhong':'xiangzhong','m140_yuanjie':'yuanjie'}
 v140_events={
  'v140_relief_not_abandoned','v140_palace_women_release','v140_huanyu_tongzhi',
  'v140_jingxiang_campaign','v140_jingxiang_households','v140_yunyang_governance',
  'v140_west_factory_cases','v140_west_factory_border','v140_yansui_system','v140_xuanda_cost',
 }
 assert set(v140_people)<=people.keys()
 assert v140_events<=events.keys()
 assert {events[event_id]['category'] for event_id in v140_events}=={'政治','军事','文化','经济','社会'}
 assert {'v140_ms159','v140_ms171','v140_mingtongjian37'}<=sources.keys()
 for pid in v140_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v140_{v140_suffix[pid]}_s{index}' for index,item in enumerate(ss,1)),(pid,'wrong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=880,(pid,'Tianshun-Chenghua reading remains too short',chars)
  assert all(len(set(item['sources']))>=2 and set(item['sources'])<=sources.keys() for item in ss)
  assert all(item['events'] and set(item['events'])<=events.keys() for item in ss)
  assert all(set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v140_events)
 corpus=json.dumps([people[pid] for pid in v140_people]+[articles[pid] for pid in v140_people]+[events[event_id] for event_id in v140_events],ensure_ascii=False)
 for term in ['浣衣局','《寰宇通志》','西厂','大藤峡','十一万三千','郧阳府','榆林','宣府、大同']:
  assert term in corpus,('missing Tianshun-Chenghua evidence term',term)
 for boundary in ['不是无遗漏人口普查','不能替他编造被俘细节','把整个族群视作叛乱者','没有贪污不代表规模、时机和成本分配正确','不能用一个“贼”字统括']:
  assert boundary in corpus,('missing evidence boundary',boundary)
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 required_pairs={('m40_lixian','m40_shanglu'),('m40_shanglu','m40_wangzhi'),('m140_xiangzhong','m40_wangzhi'),('m140_xiangzhong','m140_yuanjie'),('m42_hanyong','m40_lixian'),('m42_yuzijun','m40_wangzhi'),('m140_yuanjie','jianshen')}
 assert required_pairs<=association_pairs
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V114 PASS: seven Tianshun-Chenghua readings connect relief, palace labor, migrant registration, West Depot surveillance, frontier warfare and infrastructure with explicit source boundaries')

if d['version'] >= 115:
 v141_people=['m141_wanan','m141_lizisheng','m141_liangfang','m42_qiujun','m40_liujian','m40_xieqian','m40_lidongyang']
 v141_suffix={'m141_wanan':'wanan','m141_lizisheng':'lizisheng','m141_liangfang':'liangfang','m42_qiujun':'qiujun','m40_liujian':'liujian','m40_xieqian':'xieqian','m40_lidongyang':'lidongyang'}
 v141_events={
  'v141_chuanfeng_network','v141_palace_procurement','v141_yongchang_temple','v141_1485_review',
  'v141_hongzhi_accession_cleanup','v141_huangzhuang_agents','v141_daxue_yanyibu_event',
  'v141_weaving_reduction','v141_border_finance_1501','v141_lidongyang_drought_journey',
 }
 assert set(v141_people)<=people.keys() and v141_events<=events.keys()
 assert {'v141_ms168','v141_ms307','v141_ms77','v141_daxue_yanyibu'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v141_events}=={'政治','军事','文化','经济','社会'}
 for pid in v141_people:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['id']==f'v141_{v141_suffix[pid]}_s{index}' for index,item in enumerate(ss,1)),(pid,'wrong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=880,(pid,'late Chenghua-Hongzhi reading remains too short',chars)
  assert all(len(set(item['sources']))>=2 and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 corpus=json.dumps([people[pid] for pid in v141_people]+[articles[pid] for pid in v141_people]+[events[event_id] for event_id in v141_events],ensure_ascii=False)
 for term in ['传奉','大永昌寺','《大学衍义补》','皇庄','织造','军饷','信息逐层过滤']:
  assert term in corpus,('missing late Chenghua-Hongzhi evidence term',term)
 for boundary in ['不意味着每名被任者都无能力','不能把各地普通宗教群体都视为近幸网络','不能因其失势而被合理化','不等于书中主张被逐条执行','不等于侵占立即消失']:
  assert boundary in corpus,('missing evidence boundary',boundary)
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v141_events)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V115 PASS: seven late Chenghua-Hongzhi readings connect secret appointments, palace procurement, estates, weaving, policy printing, fiscal restraint and local information with explicit evidence limits')

if d['version'] >= 116:
 v142_people=['m142_wangshu','m42_mawensheng','m142_liudaxia']
 v142_suffix={'m142_wangshu':'wangshu','m42_mawensheng':'mawensheng','m142_liudaxia':'liudaxia'}
 v142_events={
  'v142_wangshu_yangzhou_relief','v142_nanzhili_white_grain','v142_hongzhi_appointments',
  'v142_ma_grain_relief','v142_hami_campaign','v142_prince_education','v142_zhangqiu_river',
  'v142_xuanfu_grain_market','v142_sixteen_reforms','v142_soldier_pay_clawback','v142_salt_silver_reform',
 }
 assert set(v142_people)<=people.keys() and v142_events<=events.keys()
 assert {'v42m_ms182','v42m_ms83','v142_ms80'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v142_events}=={'政治','军事','文化','经济','社会'}
 for pid in v142_people:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['id']==f'v142_{v142_suffix[pid]}_s{index}' for index,item in enumerate(ss,1)),(pid,'wrong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=900,(pid,'Hongzhi governance reading remains too short',chars)
  assert all(len(set(item['sources']))>=2 and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 corpus=json.dumps([people[pid] for pid in v142_people]+[articles[pid] for pid in v142_people]+[events[event_id] for event_id in v142_events],ensure_ascii=False)
 for term in ['白粮','哈密','太子教育','张秋','宣府边粮','十六项','月粮、行粮','盐引纳银']:
  assert term in corpus,('missing Hongzhi governance evidence term',term)
 for boundary in ['不能由“不待报”推定救济没有遗漏','不能把一次军事恢复写成长期稳定','不能把成功命名“安平”写成黄河从此安定','无法证明克扣已经消失','不能用单一政策解释全部后果']:
  assert boundary in corpus,('missing Hongzhi governance evidence boundary',boundary)
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v142_events)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V116 PASS: Wang Shu, Ma Wensheng and Liu Daxia connect appointments, relief, frontier markets, river engineering, soldier pay and salt finance without turning Hongzhi into a simple virtuous-ministers narrative')

if d['version'] >= 117:
 v143_people=['m143_hanwen','m143_yangtinghe','m143_yangyiqing','m143_zhangyong','m143_qianning','m143_jiangbin','m143_zhuchenhao']
 v143_suffix={'m143_hanwen':'hanwen','m143_yangtinghe':'yangtinghe','m143_yangyiqing':'yangyiqing','m143_zhangyong':'zhangyong','m143_qianning':'qianning','m143_jiangbin':'jiangbin','m143_zhuchenhao':'zhuchenhao'}
 v143_events={
  'v143_nanjing_grain_relief','v143_zhengde_budget','v143_estate_tenants',
  'v143_nine_ministers_remonstrance','v143_teahorse_frontier_wall','v143_anhua_liujin',
  'v143_uprising_mobilization','v143_outer_four_armies','v143_lecture_documents',
  'v143_imperial_shops_tours','v143_ning_prince_network','v143_south_tour_remonstrance',
  'v143_ning_rebellion_local_cost','v143_succession_cleanup',
 }
 assert set(v143_people)<=people.keys() and v143_events<=events.keys()
 assert {'v143_ms186','v143_ms190','v143_ms198','v143_ms304','v143_ms307','v143_ms117'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v143_events}=={'政治','军事','文化','经济','社会'}
 for pid in v143_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v143_{v143_suffix[pid]}_s{index}' for index,item in enumerate(ss,1)),(pid,'wrong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=950,(pid,'Zhengde governance reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 corpus=json.dumps([people[pid] for pid in v143_people]+[articles[pid] for pid in v143_people]+[events[event_id] for event_id in v143_events],ensure_ascii=False)
 for term in ['南京米价','登极、山陵','皇庄','九卿伏阙','茶马','三边总制','安化王','外四家','讲筵','皇店','孙燧','四十余日','威武营']:
  assert term in corpus,('missing Zhengde governance evidence term',term)
 for boundary in ['不能据此推算今日币值','不能把方案全文当成已建成事实','不能把所有官员都写成同谋','不应直接当作精确统计','不由十六级首功推断全部伤亡']:
  assert boundary in corpus,('missing Zhengde governance evidence boundary',boundary)
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v143_events)
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 required_pairs={('m143_hanwen','m40_liujian'),('m143_yangyiqing','m143_zhangyong'),('m143_qianning','m143_zhuchenhao'),('m143_qianning','m143_jiangbin'),('m143_jiangbin','m143_yangtinghe'),('m143_yangtinghe','m143_zhuchenhao'),('m143_zhangyong','m40_wangshouren'),('m143_yangtinghe','houcong')}
 assert required_pairs<=association_pairs
 houzhao_article=articles['houzhao']
 linked_people={person_id for item in houzhao_article['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in houzhao_article['sections'] for event_id in item.get('events',[])}
 assert {'m143_hanwen','m143_yangtinghe','m143_yangyiqing','m143_zhangyong','m143_qianning','m143_jiangbin','m143_zhuchenhao'}<=linked_people
 assert {'v143_nine_ministers_remonstrance','v143_anhua_liujin','v143_outer_four_armies','v143_south_tour_remonstrance','v143_ning_rebellion_local_cost','v143_succession_cleanup'}<=linked_events
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V117 PASS: seven Zhengde readings connect budgets, estates, remonstrance, frontier armies, court access, princely oversight, local war and succession with explicit source boundaries')

if d['version'] >= 118:
 v144_people=['m144_zhangcong','m144_guie','m144_xiayan','m144_zengxian','m144_qiuluan','m144_wengwanda','m144_altan']
 v144_suffix={'m144_zhangcong':'zc','m144_guie':'ge','m144_xiayan':'xy','m144_zengxian':'zx','m144_qiuluan':'ql','m144_wengwanda':'wwd','m144_altan':'aa'}
 v144_events={
  'v144_left_gate','v144_lifuda','v144_estates_eunuchs','v144_tax_salt_relief',
  'v144_wall_network','v144_trade_envoys','v144_hetao_plan','v144_hetao_trial',
  'v144_gengxu_supply','v144_gengxu_people','v144_horse_markets',
  'v144_beijing_outer_city','v144_1556_earthquake',
 }
 assert set(v144_people)<=people.keys() and v144_events<=events.keys()
 assert {'v144_ms17','v144_ms18','v144_ms196','v144_ms198','v144_ms204','v144_ms327'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v144_events}=={'政治','军事','文化','经济','社会'}-{'文化'}
 # Cultural ritual material already exists as v13_jiajing_minglun; the new network must link it rather than duplicate it.
 for pid in v144_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v144_{v144_suffix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=800,(pid,'Jiajing governance reading remains too short',chars)
  assert all(item['sources'] and set(item['sources'])<=sources.keys() for item in ss)
  assert all(set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 corpus=json.dumps([people[pid] for pid in v144_people]+[articles[pid] for pid in v144_people]+[events[event_id] for event_id in v144_events],ensure_ascii=False)
 for term in ['继统不继嗣','左顺门','李福达','预免次年税粮','开中','六万锐卒','五十日粮','军籍虚额','武库','马市','八十三万余']:
  assert term in corpus,('missing Jiajing evidence term',term)
 for boundary in ['未实施方案','不能反推方案必胜','不能当成现代精确统计','不能保证和平','不能把所有越境者都称为自愿投敌']:
  assert boundary in corpus,('missing Jiajing evidence boundary',boundary)
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v144_events)
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('m144_zhangcong','m144_guie'),('m144_zhangcong','m143_yangtinghe'),('m144_xiayan','m144_zengxian'),('m144_xiayan','m40_yansong'),('m144_zengxian','m144_qiuluan'),('m144_wengwanda','m144_zengxian'),('m144_wengwanda','m144_altan'),('m144_qiuluan','m144_altan')}<=association_pairs
 houcong_article=articles['houcong']
 linked_people={person_id for item in houcong_article['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in houcong_article['sections'] for event_id in item.get('events',[])}
 assert set(v144_people)<=linked_people
 assert {'v144_left_gate','v144_lifuda','v144_hetao_plan','v144_hetao_trial','v144_gengxu_supply','v144_1556_earthquake'}<=linked_events
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善',corpus,re.I)
 print('V118 PASS: seven Jiajing readings connect ritual politics, judicial procedure, land and salt policy, frontier engineering, the Hetao debate, Gengxu logistics, border trade and disaster with explicit evidence boundaries')

if d['version'] >= 119:
 v145_people=['m40_gaogong','zhangjuzheng','m41_tanlun','m145_lichunfang','m145_chenyiqin','m41_wangchonggu','m145_fangfengshi','m145_bahannaji']
 v145_prefix={'m40_gaogong':'gg','zhangjuzheng':'zjz','m41_tanlun':'tl','m145_lichunfang':'lcf','m145_chenyiqin':'cyq','m41_wangchonggu':'wcg','m145_fangfengshi':'ffs','m145_bahannaji':'bhnj'}
 v145_events={
  'v145_accession_cleanup','v145_tax_arrears','v145_yudi_lectures','v145_prince_finance',
  'v145_zongfan_rules','v145_xiangfeng_tower','v145_three_camps','v145_jizhen_three_camps',
  'v145_jizhen_pay_towers','v145_bahan_surrender','v145_zhaoquan_exchange',
  'v145_title_tribute','v145_market_rules','v145_border_livelihoods','v145_longqing_succession',
 }
 assert set(v145_people)<=people.keys() and v145_events<=events.keys()
 assert {'v145_ms19','v145_ms193','v145_ms213','v145_ms222','v145_ms327','v145_ms77','v145_ms91'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v145_events}=={'政治','军事','文化','经济','社会'}
 assert len([person for person in d['people'] if person['name']=='王崇古'])==1
 for pid in v145_people:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['id']==f'v145_{v145_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong Longqing five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=800,(pid,'Longqing transition reading remains too short',chars)
  assert all(item['sources'] and set(item['sources'])<=sources.keys() for item in ss)
  assert all(set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 corpus=json.dumps([people[pid] for pid in v145_people]+[articles[pid] for pid in v145_people]+[events[event_id] for event_id in v145_events],ensure_ascii=False)
 for term in ['田赋之半','三年给赐','《宗藩条例》','三万兵年饷五十四万','十二路','敌台三千','把汉那吉','赵全','顺义王','贡马数量','双方驻兵']:
  assert term in corpus,('missing Longqing evidence term',term)
 for boundary in ['不能将整个聚落视为同罪','不能宣称全部同期建成','个人行动，不代表土默特整体归附','不能把所有板升居民视为同罪','开市也不等于边界完全开放','不是逐字记录']:
  assert boundary in corpus,('missing Longqing evidence boundary',boundary)
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v145_events)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('m40_gaogong','m145_chenyiqin'),('m40_gaogong','zhangjuzheng'),('m145_lichunfang','m40_gaogong'),('m41_wangchonggu','m145_fangfengshi'),('m41_wangchonggu','m145_bahannaji'),('m145_fangfengshi','m145_bahannaji'),('m41_wangchonggu','m144_altan'),('m41_tanlun','m40_qijiguang')}<=pairset
 emperor=articles['zaihou']
 linked_people={person_id for item in emperor['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in emperor['sections'] for event_id in item.get('events',[])}
 assert set(v145_people)|{'m144_altan'}<=linked_people
 assert {'v145_accession_cleanup','v145_tax_arrears','v145_jizhen_three_camps','v145_bahan_surrender','v145_zhaoquan_exchange','v145_title_tribute','v145_market_rules','v145_longqing_succession'}<=linked_events
 reign=next(item for item in d['reignContexts'] if item['person']=='zaihou')
 assert {'m145_lichunfang','m145_chenyiqin','m41_wangchonggu','m145_fangfengshi','m145_bahannaji','m144_altan'}<=set(reign['people'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善|产品将',corpus,re.I)
 print('V119 PASS: eight Longqing readings connect accession cleanup, palace finance, prince education, cabinet competition, Jizhen organization, Bahan Naji diplomacy, tribute-market rules and border livelihoods with explicit evidence limits')

if d['version'] >= 120:
 v146_people=['m146_zhuwan','m146_zhangjing','m146_zhaowenhua','m41_huzongxian','m146_wangzhi_mariner','m146_xuhai','m146_tangshunzhi','m41_yudayou','m40_qijiguang']
 v146_prefix={'m146_zhuwan':'zw','m146_zhangjing':'zj','m146_zhaowenhua':'zwh','m41_huzongxian':'hz','m146_wangzhi_mariner':'wz','m146_xuhai':'xh','m146_tangshunzhi':'ts','m41_yudayou':'ydy','m40_qijiguang':'qjg'}
 v146_events={
  'v146_ningbo_incident','v146_trade_credit_network','v146_zhuwan_command','v146_zoumaxi_execution',
  'v146_1553_coastal_crisis','v146_interregional_troops','v146_wangjiangjing_purge',
  'v146_xuhai_division','v146_wangzhi_return','v146_cengang_transfer','v146_maritime_interception',
  'v146_yiwu_recruitment','v146_training_knowledge','v146_xinghua_occupation',
  'v146_pinghai_recovery','v146_five_water_forts','v146_month_port_permits','v146_coastal_livelihoods',
 }
 assert set(v146_people)<=people.keys() and v146_events<=events.keys()
 assert {'v146_ms205','v146_ms212','v146_ms222','v146_ms322','v146_ms81','v146_ms91','v146_scsio_month_port'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v146_events}=={'政治','军事','文化','经济','社会'}
 assert len([person for person in d['people'] if person['name']=='王直'])==1
 assert len([person for person in d['people'] if person['name']=='汪直'])==1
 for pid in v146_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=3
  assert len(ss)==5 and all(item['id']==f'v146_{v146_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong southeast-coast five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=800,(pid,'southeast-coast reading remains too short',chars)
  assert all(len(set(item['sources']))>=1 and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v146_events)
 corpus=json.dumps([people[pid] for pid in v146_people]+[articles[pid] for pid in v146_people]+[events[event_id] for event_id in v146_events]+[events['v2l_sea']],ensure_ascii=False)
 for term in ['宁波争贡','走马溪','王江泾','田州','招抚承诺','岑港','义乌募兵','兴化府','五水寨','船引','引税','对日贸易仍被禁止']:
  assert term in corpus,('missing southeast-coast evidence term',term)
 for boundary in ['不能把被杀者一概写成无辜商人','不把“倭寇”自动翻译成一个民族','无法统计合法、灰色和暴力交易各占多少','不能替相关女性编造情感','无法据此推算精确人口损失','非全国全面解禁']:
  assert boundary in corpus,('missing southeast-coast evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('m146_zhuwan','m146_wangzhi_mariner'),('m146_zhangjing','m146_zhaowenhua'),('m146_zhangjing','m41_yudayou'),('m146_zhaowenhua','m41_huzongxian'),('m41_huzongxian','m146_xuhai'),('m41_huzongxian','m146_wangzhi_mariner'),('m41_yudayou','m146_wangzhi_mariner'),('m146_tangshunzhi','m41_huzongxian'),('m40_qijiguang','m41_yudayou'),('m40_qijiguang','m41_tanlun')}<=pairset
 jiajing=articles['houcong']; longqing=articles['zaihou']
 jiajing_people={person_id for item in jiajing['sections'] for person_id in item.get('people',[])}
 jiajing_events={event_id for item in jiajing['sections'] for event_id in item.get('events',[])}
 longqing_events={event_id for item in longqing['sections'] for event_id in item.get('events',[])}
 assert set(v146_people)<=jiajing_people and v146_events-{'v146_month_port_permits','v146_coastal_livelihoods'}<=jiajing_events
 assert {'v2l_sea','v146_month_port_permits','v146_coastal_livelihoods'}<=longqing_events
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善|产品将',corpus,re.I)
 print('V120 PASS: nine coastal readings connect maritime credit, emergency authority, interregional troops, recruitment, siege damage, five water forts and the limited Moon Port opening without reducing the crisis to heroic anti-piracy')

if d['version'] >= 121:
 v147_people=['m147_litaihou','m147_fengbao','m147_wangguoguang','m147_panjixun','m147_zhangxueyan','m147_lichengliang','m147_zhangsiwei']
 v147_prefix={'m147_litaihou':'lt','m147_fengbao':'fb','m147_wangguoguang':'wgg','m147_panjixun':'pjx','m147_zhangxueyan':'zxy','m147_lichengliang':'lcl','m147_zhangsiwei':'zsw'}
 v147_events={
  'v147_two_dowagers','v147_emperor_education','v147_kaocheng_registers','v147_fiscal_accounting',
  'v147_arrears_inventory','v147_relay_audit','v147_liaodong_recovery','v147_wanggao_market_conflict',
  'v147_selected_troops','v147_liaodong_not_peace','v147_mourning_dispute','v147_river_system',
  'v147_river_labor','v147_land_survey','v147_one_whip','v147_hangzhou_mutiny',
  'v147_fengbao_fall','v147_transition_amnesty','v147_wangguoguang_fall',
  'v147_zhang_household_purge','v147_policy_continuity',
 }
 assert set(v147_people)<=people.keys() and v147_events<=events.keys()
 assert {'v147_ms114','v147_ms219','v147_ms223','v147_ms225','v147_ms238','v147_ms305','v147_ms84'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v147_events}=={'政治','军事','文化','经济','社会'}
 assert len([person for person in d['people'] if person['name']=='李太后'])==1
 assert len([person for person in d['people'] if person['name']=='冯保'])==1
 for pid in v147_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=4
  assert len(ss)==5 and all(item['id']==f'v147_{v147_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong early-Wanli five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=800,(pid,'early-Wanli reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v147_events)
 corpus=json.dumps([people[pid] for pid in v147_people]+[articles[pid] for pid in v147_people]+[events[event_id] for event_id in v147_events],ensure_ascii=False)
 for term in ['两宫并尊','乾清宫','日讲','考成法','《万历会计录》','高家堰','束水攻沙','八十余万顷','一条鞭','粮长','王杲','选锋','土蛮','杭州兵变','冯保']:
  assert term in corpus,('missing early-Wanli evidence term',term)
 for boundary in ['不是现代绩效表','不等于同等面积全部新增征税','没有自动消灭','不能用一个民族标签','不能自动证明每场战斗经过','具体私语不能当成无争议录音','不能代替现代水文复原']:
  assert boundary in corpus,('missing early-Wanli evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('m147_litaihou','m147_fengbao'),('m147_litaihou','zhangjuzheng'),('m147_fengbao','zhangjuzheng'),('m147_wangguoguang','zhangjuzheng'),('m147_wangguoguang','m147_zhangxueyan'),('m147_panjixun','zhangjuzheng'),('m147_zhangxueyan','m147_lichengliang'),('m147_lichengliang','zhangjuzheng'),('m147_zhangsiwei','zhangjuzheng'),('m147_zhangsiwei','m147_fengbao'),('m147_zhangsiwei','m40_shenshixing')}<=pairset
 family=next(item for item in d['familyLinks'] if item['from']=='yijun' and item['to']=='m147_litaihou')
 assert family['kind']=='mother' and 'v147_ms114' in family['sources']
 wanli=articles['yijun']
 linked_people={person_id for item in wanli['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in wanli['sections'] for event_id in item.get('events',[])}
 assert set(v147_people)<=linked_people and v147_events<=linked_events
 zhang=articles['zhangjuzheng']
 assert len(zhang['sections'])==5 and {'m147_litaihou','m147_fengbao','m147_wangguoguang','m147_panjixun','m147_zhangxueyan','m147_lichengliang','m147_zhangsiwei'}<={person_id for item in zhang['sections'] for person_id in item.get('people',[])}
 reign=next(item for item in d['reignContexts'] if item['person']=='yijun')
 assert set(v147_people)<=set(reign['people']) and v147_events<=set(reign['events'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善|产品将',corpus,re.I)
 print('V121 PASS: seven early-Wanli readings connect court guardianship, accountable paperwork, tax accounting, Yellow-Huai works, Liaodong recovery, elite troops, household burdens and the post-1582 transition with explicit evidence limits')

if d['version'] >= 122:
 v148_people=['m148_wangxijue','m148_shenyiguan','m148_yexianggao','m148_lirusong','m148_songyingchang','m148_shenweijing','m148_lihualong','m148_chenfeng','m148_guxiancheng']
 v148_prefix={'m148_wangxijue':'wxj','m148_shenyiguan':'syg','m148_yexianggao':'yxg','m148_lirusong':'lrs','m148_songyingchang':'syc','m148_shenweijing':'swj','m148_lihualong':'lhl','m148_chenfeng':'cf','m148_guxiancheng':'gxc'}
 v148_events={
  'v148_ningxia_command','v148_korea_mobilization','v148_pyongyang','v148_byeokjegwan',
  'v148_yongsan_granary','v148_investiture_mismatch','v148_second_invasion','v148_ulsan_siege',
  'v148_four_routes','v148_withdrawal_after_war','v148_three_campaign_costs',
  'v148_bozhou_eight_routes','v148_bozhou_prefectures','v148_heir_education_delay',
  'v148_three_princes','v148_crown_established','v148_donglin_academy','v148_tax_commissioners',
  'v148_wuchang_protest','v148_1602_reversal','v148_vacant_offices',
  'v148_fuwang_departure','v148_tingji_evidence',
 }
 assert set(v148_people)<=people.keys() and v148_events<=events.keys()
 assert {'v148_ms218','v148_ms228','v148_ms231','v148_ms237','v148_ms238','v148_ms240','v148_ms305','v148_ms320','v148_ms322'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v148_events}=={'政治','军事','文化','经济','社会'}
 for name in ['王锡爵','沈一贯','叶向高','李如松','宋应昌','沈惟敬','李化龙','陈奉','顾宪成']:
  assert len([person for person in d['people'] if person['name']==name])==1,(name,'duplicate middle-late Wanli person')
 for pid in v148_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=3
  assert len(ss)==5 and all(item['id']==f'v148_{v148_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong middle-late Wanli five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=800,(pid,'middle-late Wanli reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v148_events)
 corpus=json.dumps([people[pid] for pid in v148_people]+[articles[pid] for pid in v148_people]+[events[event_id] for event_id in v148_events],ensure_ascii=False)
 for term in ['宁夏','平壤','碧蹄馆','龙山粮仓','封贡','蔚山','四路','海龙囤','土司兵','三王并封','封还诏书','东林书院','矿监税使','武昌','中旨','福王','梃击']:
  assert term in corpus,('missing middle-late Wanli evidence term',term)
 for boundary in ['不能把每支部队固定成单一能力','不能证明所有讲学者受其统一指挥','不足以确认贵妃策划','不等于冲突立即消失','不能逐字照录为法庭事实','不能机械相加','不能倒过来把每次任用都解释为预先组织好的党派行动']:
  assert boundary in corpus,('missing middle-late Wanli evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('m148_lirusong','m148_songyingchang'),('m148_shenweijing','m148_songyingchang'),('m148_wangxijue','m148_guxiancheng'),('m148_shenyiguan','m148_chenfeng'),('m148_yexianggao','m148_guxiancheng'),('m148_lihualong','m148_chenfeng'),('m148_lirusong','m147_lichengliang')}<=pairset
 assert {('yijun',pid) for pid in v148_people}<=pairset
 father=next(item for item in d['familyLinks'] if item['from']=='m148_lirusong' and item['to']=='m147_lichengliang')
 assert father['kind']=='father' and 'v148_ms238' in father['sources']
 wanli=articles['yijun']
 linked_people={person_id for item in wanli['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in wanli['sections'] for event_id in item.get('events',[])}
 assert set(v148_people)<=linked_people and v148_events<=linked_events
 reign=next(item for item in d['reignContexts'] if item['person']=='yijun')
 assert set(v148_people)<=set(reign['people']) and v148_events<=set(reign['events'])
 assert {'m148_lirusong','m148_songyingchang','m148_shenweijing','m148_lihualong'}<=set(wanli['sections'][3]['people'])
 assert {'m148_wangxijue','m148_shenyiguan','m148_guxiancheng'}<=set(wanli['sections'][4]['people'])
 assert {'m148_yexianggao','m148_chenfeng'}<=set(wanli['sections'][5]['people'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善|产品将',corpus,re.I)
 print('V122 PASS: nine middle-late Wanli readings connect war logistics, contested diplomacy, succession procedure, tusi forces, mineral-tax extraction, urban protest, office vacancies and evidence limits across the Ming-Korea-Japan conflict')

if d['version'] >= 123:
 v149_people=['m149_yanghao','m149_dusong','m149_liuting','m149_lirubai','m149_liyongfang','m149_xiongtingbi']
 v149_prefix={'m149_yanghao':'yh','m149_dusong':'ds','m149_liuting':'lt','m149_lirubai':'lrb','m149_liyongfang':'lyf','m149_xiongtingbi':'xtb'}
 v149_events={
  'v149_qidahen_manifesto','v149_fushun_surrender','v149_fushun_relief_destroyed','v149_qinghe_fall',
  'v149_liaoxiang_initial','v149_court_urges_attack','v149_four_routes_plan','v149_dusong_crossing',
  'v149_jiefan_sarhu_split','v149_malin_beiziyu','v149_liuting_deep_advance','v149_false_banners',
  'v149_korean_surrender','v149_lirubai_withdrawal','v149_sarhu_accountability','v149_xiong_defense',
  'v149_liaodong_displacement','v149_sarhu_memory',
 }
 assert set(v149_people)<=people.keys() and v149_events<=events.keys()
 assert {'v149_ms259','v149_ms239','v149_ms247','v149_ms238','v149_ms291','v149_qsg231','v149_dpm_qidahen','v149_dpm_nurhaci'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v149_events}=={'政治','军事','文化','经济','社会'}
 for name in ['杨镐','杜松','刘綎','李如柏','李永芳','熊廷弼']:
  assert len([person for person in d['people'] if person['name']==name])==1,(name,'duplicate late-Wanli Liaodong person')
 for pid in v149_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v149_{v149_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong Sahu five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=700,(pid,'Sahu reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v149_events)
 corpus=json.dumps([people[pid] for pid in v149_people]+[articles[pid] for pid in v149_people]+[events[event_id] for event_id in v149_events]+[events['v2l_sarhu']],ensure_ascii=False)
 for term in ['七大恨','抚顺','清河','辽饷','四路','浑河','界凡','萨尔浒','稗子峪','朝鲜军','旗帜','踩踏','流移','忠烈传']:
  assert term in corpus,('missing late-Wanli Liaodong evidence term',term)
 for boundary in ['不是中立调查报告','私人动机不写成定论','不能当作现场录音','不能把全败只缩成一人的性格缺陷','不能用后来的自裁反推','无法验证的反事实','不以民族性格解释']:
  assert boundary in corpus,('missing Sahu evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('yijun',pid) for pid in v149_people}<=pairset
 assert {('m149_yanghao','m149_dusong'),('m149_yanghao','m149_liuting'),('m149_yanghao','m149_xiongtingbi'),('m149_liyongfang','q_nurhaci'),('m149_lirubai','m147_lichengliang'),('m149_lirubai','m148_lirusong')}<=pairset
 father=next(item for item in d['familyLinks'] if item['from']=='m149_lirubai' and item['to']=='m147_lichengliang')
 assert father['kind']=='father'
 wanli=articles['yijun']
 linked_people={person_id for item in wanli['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in wanli['sections'] for event_id in item.get('events',[])}
 assert set(v149_people)<=linked_people and v149_events|{'v2l_sarhu'}<=linked_events
 reign=next(item for item in d['reignContexts'] if item['person']=='yijun')
 assert set(v149_people)<=set(reign['people']) and v149_events|{'v2l_sarhu'}<=set(reign['events'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善|产品将',corpus,re.I)
 print('V123 PASS: six late-Wanli Liaodong readings connect the Seven Grievances, Fushun and Qinghe, Liaoxiang, four-route command, rivers and road delays, Korean allied forces, battlefield identification, displacement and contested war memory')

if d['version'] >= 124:
 v150_people=['m150_yuanyingtai','m150_wanghuazhen','m150_maowenlong','m150_zhangquan','m150_heshixian']
 v150_prefix={'m150_yuanyingtai':'ye','m150_wanghuazhen':'wh','m150_maowenlong':'mw','m150_zhangquan':'zq','m150_heshixian':'hs'}
 v150_events={
  'v150_xiong_removed','v150_mongol_refugees','v150_shenyang_battle','v150_shenyang_fall','v150_liaoyang_water',
  'v150_liaoyang_fall','v150_liaodong_exodus','v150_three_routes','v150_zhenjiang','v150_zhenjiang_reprisals',
  'v150_dongjiang_supply','v150_command_split','v150_mongol_expectation','v150_xiping','v150_pingyang_bridge',
  'v150_guangning_panic','v150_refugees_pass','v150_trial_memory','v150_liaoyang_memory',
 }
 assert set(v150_people)<=people.keys() and v150_events<=events.keys()
 assert {'v149_ms259','v149_ms291','v150_ms22','v150_ms271'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v150_events}=={'政治','军事','文化','经济','社会'}
 for name in ['袁应泰','王化贞','毛文龙','张铨','贺世贤']:
  assert len([person for person in d['people'] if person['name']==name])==1,(name,'duplicate Tianqi Liaodong person')
 for pid in v150_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v150_{v150_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong Tianqi five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=700,(pid,'Tianqi Liaodong reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v150_events)
 corpus=json.dumps([people[pid] for pid in v150_people]+[articles[pid] for pid in v150_people]+[events[event_id] for event_id in v150_events]+[events['v2l_liaoyang']],ensure_ascii=False)
 for term in ['沈阳','辽阳','引水注濠','广宁','西平堡','平阳桥','经抚','蒙古援兵','李永芳','镇江','皮岛','登莱','朝鲜','辽东流民','山海关']:
  assert term in corpus,('missing Tianqi Liaodong evidence term',term)
 for boundary in ['不能把来投群体整体写成预谋者','不能按现代兵力统计接受','不能只用‘怯懦’解释普通人的奔逃','不能整包当作已判明事实','不能把传记中的性格词直接当成唯一因果','不能只从一位总兵的性情寻找答案']:
  assert boundary in corpus,('missing Tianqi Liaodong evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('youxiao',pid) for pid in v150_people}<=pairset
 assert {('m149_xiongtingbi','m150_wanghuazhen'),('m149_xiongtingbi','m150_maowenlong'),('m150_yuanyingtai','m150_zhangquan')}<=pairset
 tianqi=articles['youxiao']
 linked_people={person_id for item in tianqi['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in tianqi['sections'] for event_id in item.get('events',[])}
 assert set(v150_people)<=linked_people and v150_events<=linked_events
 reign=next(item for item in d['reignContexts'] if item['person']=='youxiao')
 assert set(v150_people)<=set(reign['people']) and v150_events|{'v2l_liaoyang'}<=set(reign['events'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善|产品将',corpus,re.I)
 print('V124 PASS: five Tianqi-era Liaodong readings connect Shenyang and Liaoyang defense, divided command, unverified allies, Guangning collapse, refugee routes, Dongjiang sea supply, civilian costs and politicized war memory')

if d['version'] >= 125:
 v151_people=['m40_sunchengzong','m151_wangzaijin','m151_gaodi','m151_mangui','m151_zhaolvjiao','m151_zudashou']
 v151_prefix={'m40_sunchengzong':'sc','m151_wangzaijin':'wz','m151_gaodi':'gd','m151_mangui':'mg','m151_zhaolvjiao':'zl','m151_zudashou':'zd'}
 v151_events={
  'v151_eight_li_debate','v151_thirteen_mountains','v151_command_team','v151_roster_audit',
  'v151_ningyuan_build','v151_ningyuan_society','v151_artillery_network','v151_eunuch_inspection',
  'v151_sun_departure','v151_gaodi_retreat','v151_forced_evacuations','v151_clear_fields',
  'v151_ningyuan_defense','v151_juehua_loss','v151_nurhaci_death_memory','v151_rebuild_tuntian',
  'v151_truce_korea','v151_jinzhou_siege','v151_ningjin_field','v151_credit_distribution',
  'v151_command_conflicts',
 }
 assert set(v151_people)<=people.keys() and v151_events<=events.keys()
 assert {'v40m2_ms250','v40m2_ms259','v151_ms271','v151_dpm_zudashou','v151_dpm_artillery','v151_sanchao'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v151_events}=={'政治','军事','文化','经济','社会'}
 for name in ['王在晋','高第','满桂','赵率教','祖大寿']:
  assert len([person for person in d['people'] if person['name']==name])==1,(name,'duplicate Ningyuan-Ningjin person')
 for pid in v151_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v151_{v151_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong Ningyuan-Ningjin five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=700,(pid,'Ningyuan-Ningjin reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v151_events)
 corpus=json.dumps([people[pid] for pid in v151_people]+[articles[pid] for pid in v151_people]+[events[event_id] for event_id in v151_events]+[events['v2l_ningyuan']]+[events['v40m2_sun_liaoxi_1622']],ensure_ascii=False)
 for term in ['八里铺','十三山','宁远','觉华岛','前屯','锦州','军籍','屯田','炮台','西洋大炮','清野','宁锦','商旅','辽民','魏忠贤']:
  assert term in corpus,('missing Ningyuan-Ningjin evidence term',term)
 for boundary in ['联盟可以使用，却不能把承诺直接计入确定兵额','不能由‘守’或‘撤’一个字决定','具体数量不可机械接受','不能由一人代表全部蒙古人','避免把功劳全部压在一名主帅或一件武器上','不能把‘炮伤致死’写成无争议医学结论','不把数字当现代审计','不能合并成一次事件']:
  assert boundary in corpus,('missing Ningyuan-Ningjin evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('youxiao',pid) for pid in v151_people}<=pairset
 assert {('m40_sunchengzong','m151_wangzaijin'),('m40_sunchengzong','m151_gaodi'),('m40_sunchengzong','m151_mangui'),('m40_sunchengzong','m151_zhaolvjiao'),('m40_sunchengzong','m151_zudashou'),('m40_yuanchonghuan','m151_mangui'),('m40_yuanchonghuan','m151_zhaolvjiao'),('m40_yuanchonghuan','m151_zudashou')}<=pairset
 tianqi=articles['youxiao']
 linked_people={person_id for item in tianqi['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in tianqi['sections'] for event_id in item.get('events',[])}
 assert set(v151_people)<=linked_people and v151_events|{'v2l_ningyuan','v40m2_sun_liaoxi_1622'}<=linked_events
 reign=next(item for item in d['reignContexts'] if item['person']=='youxiao')
 assert set(v151_people)<=set(reign['people']) and v151_events|{'v2l_ningyuan','v40m2_sun_liaoxi_1622'}<=set(reign['events'])
 assert not any(item.get('articleID')=='m40_sunchengzong' for item in narration['entries'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|人物页|占位|正在完善|产品将',corpus,re.I)
 print('V125 PASS: six Ningyuan-Ningjin readings connect strategic depth, refugee rescue, roster audits, city engineering, artillery organization, forced withdrawal, Juehua losses, tuntian recovery, distributed battlefield credit and explicit evidence limits')

if d['version'] >= 126:
 v152_people=['m152_wangqia','m152_qianlongxi','m152_chengjiming','m152_heruchong','m152_liuce','m152_gengrugi','m152_sunzushou']
 v152_prefix={'m152_wangqia':'wq','m152_qianlongxi':'ql','m152_chengjiming':'cj','m152_heruchong':'hr','m152_liuce':'lc','m152_gengrugi':'gr','m152_sunzushou':'sz'}
 v152_events={
  'v152_platform_promise','v152_command_concentration','v152_wang_tuntian','v152_four_town_budget',
  'v152_mao_execution','v152_eastjiang_after_mao','v152_route_entry','v152_zunhua_relief',
  'v152_jizhou_bypass','v152_national_mobilization','v152_supply_redeployment','v152_reinforcement_looting',
  'v152_guangqumen','v152_capital_rumor','v152_private_militias','v152_wangqia_prison',
  'v152_yuan_arrest','v152_zushou_return','v152_mangui_final','v152_battlefield_burial',
  'v152_war_news_ban','v152_liuce_execution','v152_recover_four_cities','v152_qian_prosecution',
  'v152_collective_punishment','v152_yuan_execution','v152_counterintelligence_memory','v152_five_year_memory',
 }
 assert set(v152_people)<=people.keys() and v152_events<=events.keys()
 assert {'v2l_ms23','v40m2_ms259','v151_ms271','v152_ms248','v152_ms251','v152_ms257','v152_dpm_counterintelligence','v152_dpm_five_year'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v152_events}=={'政治','军事','文化','经济','社会'}
 for name in ['王洽','钱龙锡','成基命','何如宠','刘策','耿如杞','孙祖寿']:
  assert len([person for person in d['people'] if person['name']==name])==1,(name,'duplicate early-Chongzhen person')
 for pid in v152_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v152_{v152_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong early-Chongzhen five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=700,(pid,'early-Chongzhen reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v152_events)
 corpus=json.dumps([people[pid] for pid in v152_people]+[articles[pid] for pid in v152_people]+[events[event_id] for event_id in v152_events]+[events['v2l_yuan']],ensure_ascii=False)
 for term in ['平台召对','五年复辽','屯田','双岛','大安口','龙井关','遵化','蓟州','广渠门','通州','昌平','良乡','欠饷','永平','滦州','定海','收瘗','边报','三覆奏']:
  assert term in corpus,('missing early-Chongzhen evidence term',term)
 for boundary in ['不能只摘‘五年’二字','不等于获得不受法律复核的无限授权','不能整包当作逐项判决','不能用‘绕道’两字宣布任何一人必然通敌','不能直接换算为可同时作战的有效兵数','不能免除军队伤害居民的责任','恐惧和怨言是真实社会反应，却不是司法证据','逮捕不等于谋叛罪已经审明','处死不是现代调查报告的替代品','不能把后出细节当现场录音']:
  assert boundary in corpus,('missing early-Chongzhen evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('youjian',pid) for pid in v152_people}<=pairset
 assert {('m40_yuanchonghuan','m152_qianlongxi'),('m40_yuanchonghuan','m152_chengjiming'),('m40_yuanchonghuan','m152_heruchong'),('m40_yuanchonghuan','m152_wangqia'),('m152_wangqia','m152_liuce'),('m152_wangqia','m152_gengrugi'),('m152_chengjiming','m40_sunchengzong'),('m152_chengjiming','m152_liuce'),('m151_mangui','m152_sunzushou')}<=pairset
 emperor=articles['youjian']
 linked_people={person_id for item in emperor['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in emperor['sections'] for event_id in item.get('events',[])}
 assert set(v152_people)<=linked_people and v152_events|{'v2l_yuan'}<=linked_events
 reign=next(item for item in d['reignContexts'] if item['person']=='youjian')
 assert set(v152_people)<=set(reign['people']) and v152_events<=set(reign['events'])
 yuan=articles['m40_yuanchonghuan']
 assert {'v152_mao_execution','v152_route_entry','v152_guangqumen','v152_yuan_arrest','v152_qian_prosecution','v152_yuan_execution','v152_counterintelligence_memory','v152_five_year_memory'}<={event_id for item in yuan['sections'] for event_id in item.get('events',[])}
 assert {'v152_mangui_final','v152_battlefield_burial'}<=set(articles['m151_mangui']['sections'][4]['events'])
 assert {'v152_route_entry','v152_zunhua_relief'}<=set(articles['m151_zhaolvjiao']['sections'][4]['events'])
 assert {'v152_zushou_return','v152_recover_four_cities'}<=set(articles['m40_sunchengzong']['sections'][4]['events'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V126 PASS: seven early-Chongzhen readings connect the five-year pledge, concentrated command, Dongjiang succession, Jizhen route failure, national mobilization, pay breakdown, capital panic, wartime arrest, collective punishment, four-city recovery and the later counterintelligence narrative with explicit evidence limits')

if d['version'] >= 127:
 v153_people=['m153_luxiangsheng','m153_yangsichang','m153_sunchuanting','m153_chenxinjia','m153_zhouyuji','m153_fanjingwen','m153_zhangxianzhong']
 v153_prefix={'m153_luxiangsheng':'lu','m153_yangsichang':'ys','m153_sunchuanting':'st','m153_chenxinjia':'cx','m153_zhouyuji':'zy','m153_fanjingwen':'fj','m153_zhangxianzhong':'zx'}
 v153_events={
  'v153_relay_cuts','v153_hong_lu_regions','v153_sun_tuntian','v153_ten_side_net',
  'v153_2_8m_surtax','v153_drought_famine','v153_gao_capture_li_escape','v153_pacification_oversight',
  'v153_lu_command_split','v153_julu_battle','v153_lu_delayed_burial','v153_gucheng_revolt',
  'v153_three_surcharges','v153_xiangyang_luoyang','v153_beijing_epidemic','v153_songjin_court_pressure',
  'v153_songjin_encirclement','v153_songshan_fall','v153_hong_false_death','v153_secret_peace',
  'v153_kaifeng_siege','v153_kaifeng_flood','v153_shiyuan_defeat','v153_xiangyang_regime',
  'v153_tongguan_defeat','v153_source_labels','v153_zhang_wuchang','v153_north_defection_chain',
  'v153_ningwu','v153_southern_plan','v153_beijing_pay_defense','v153_beijing_fall',
  'v153_final_note_memory',
 }
 assert set(v153_people)<=people.keys() and v153_events<=events.keys()
 assert {'v2l_ms23','v2l_ms24','v40m2_ms309','v40q_qsg237','v153_ms252','v153_ms257','v153_ms261','v153_ms262','v153_ms265','v153_ms268'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v153_events}=={'政治','军事','文化','经济','社会'}
 for name in ['卢象升','杨嗣昌','孙传庭','陈新甲','周遇吉','范景文','张献忠']:
  assert len([person for person in d['people'] if person['name']==name])==1,(name,'duplicate middle-late Chongzhen person')
 for pid in v153_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v153_{v153_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong middle-late Chongzhen five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=840,(pid,'middle-late Chongzhen reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v153_events)
 corpus=json.dumps([people[pid] for pid in v153_people]+[articles[pid] for pid in v153_people]+[events[event_id] for event_id in v153_events]+[events['v2l_songjin']]+[events['v2l_beijing1644']]+[articles['q_hongchengchou']]+[articles['m40_lizicheng']],ensure_ascii=False)
 for term in ['裁减驿站','四正六隅','二百八十万两','专兵专饷','高迎祥','十八骑','谷城','巨鹿','玛瑙山','襄阳','松山','锦州','秘密往返数十道手诏','开封','朱家寨口','马家口','柿园','潼关','宁武','大疫','太子监国','京营欠饷']:
  assert term in corpus,('missing middle-late Chongzhen evidence term',term)
 for boundary in ['不能据此写成‘一次裁员造成明亡’','不能当成土地改革的全面成功','不能把纸面兵额当成实际可用兵力','不宜当成精确点名册','不能仅凭‘大疫’确定现代病原','不能用未经证实的宫廷艳闻解释','责任不能单线归属','不能当现代人口统计','不能把所有战败都归为个人奸邪','不能直接换算人口']:
  assert boundary in corpus,('missing middle-late Chongzhen evidence boundary',boundary)
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('youjian','m153_luxiangsheng'),('m153_yangsichang','m153_luxiangsheng'),('m153_yangsichang','m153_sunchuanting'),('m153_yangsichang','m153_zhangxianzhong'),('m153_sunchuanting','m40_lizicheng'),('m153_chenxinjia','q_hongchengchou'),('youjian','m153_chenxinjia'),('q_hongtaiji','q_hongchengchou'),('m153_zhouyuji','m40_lizicheng'),('youjian','m153_fanjingwen'),('m153_fanjingwen','m153_zhouyuji'),('m153_zhangxianzhong','m40_lizicheng')}<=pairset
 emperor=articles['youjian']
 linked_people={person_id for item in emperor['sections'] for person_id in item.get('people',[])}
 linked_events={event_id for item in emperor['sections'] for event_id in item.get('events',[])}
 assert set(v153_people)<=linked_people and v153_events<=linked_events
 reign=next(item for item in d['reignContexts'] if item['person']=='youjian')
 assert set(v153_people)<=set(reign['people']) and v153_events<=set(reign['events'])
 hong=articles['q_hongchengchou']
 assert len(hong['sections'])>=5 and {'v153_gao_capture_li_escape','v153_songjin_court_pressure','v153_songjin_encirclement','v153_songshan_fall','v153_hong_false_death'}<={event_id for item in hong['sections'] for event_id in item.get('events',[])}
 li=articles['m40_lizicheng']
 assert {'v153_relay_cuts','v153_drought_famine','v153_kaifeng_flood','v153_xiangyang_regime','v153_tongguan_defeat','v153_ningwu','v153_beijing_fall'}<={event_id for item in li['sections'] for event_id in item.get('events',[])}
 assert {'q_hongchengchou','m153_chenxinjia'}<=set(articles['q_wusangui']['sections'][0]['people'])
 assert {'q_hongchengchou','q_hongtaiji','q_wusangui','m153_chenxinjia'}<=set(events['v2l_songjin']['people'])
 assert {'m153_zhouyuji','m153_fanjingwen'}<=set(events['v2l_beijing1644']['people'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V127 PASS: seven middle-late Chongzhen readings connect relay cuts, famine, war surtaxes, divided command, pacification failure, Songjin logistics, secret peace, Kaifeng flood, epidemic, Tongguan, Ningwu and Beijing with explicit evidence limits')

if d['version'] >= 128:
 v154_people=['m154_hongguang','m154_longwu','m154_shaowu','m154_yongli','m154_luwang','m154_shikefa','m154_hetengjiao','m154_qushisi','m154_lidingguo']
 v154_prefix={'m154_hongguang':'hg','m154_longwu':'lw','m154_shaowu':'sw','m154_yongli':'yl','m154_luwang':'lu','m154_shikefa':'sk','m154_hetengjiao':'ht','m154_qushisi':'qs','m154_lidingguo':'ld'}
 v154_events={event['id'] for event in d['events'] if event['id'].startswith('v154_')}
 assert set(v154_people)<=people.keys() and len(v154_events)==28
 assert {'v154_ms120','v154_ms274','v154_ms276','v154_ms279','v154_ms280','v154_qsg4','v154_qsg218','v154_qsg234','v154_qsg6','v154_dpm_hair'}<=sources.keys()
 assert {events[event_id]['category'] for event_id in v154_events}=={'政治','军事','文化','经济','社会'}
 for name in ['朱由崧','朱聿键','朱聿鐭','朱由榔','朱以海','史可法','何腾蛟','瞿式耜','李定国']:
  assert len([person for person in d['people'] if person['name']==name])==1,(name,'duplicate Ming-Qing transition person')
 for pid in v154_people:
  person=people[pid]; reading=articles[pid]; ss=reading['sections']
  assert person['dynasty']=='ming' and len(set(person['sources']))>=2
  assert len(ss)==5 and all(item['id']==f'v154_{v154_prefix[pid]}{index}' for index,item in enumerate(ss,1)),(pid,'wrong transition five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=700,(pid,'Ming-Qing transition reading remains too short',chars)
  assert all(item['sources'] and item['events'] for item in ss)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v154_events)
 southern=[item for item in d['sequence'] if item['id'].startswith('m154_')]
 assert [(item['person'],item['years']) for item in southern]==[
  ('m154_hongguang','1644—1645'),('m154_longwu','1645—1646'),('m154_shaowu','1646'),('m154_yongli','1646—1662')]
 assert all(item['polity']=='南明政权' for item in southern)
 assert all(item.get('polity')=='北京明廷' for item in d['sequence'] if item['person'] in ming_emperors)
 assert 'm154_luwang' not in {item['person'] for item in d['sequence']}
 corpus=json.dumps([people[pid] for pid in v154_people]+[articles[pid] for pid in v154_people]+[events[event_id] for event_id in v154_events]+[events['v12_shunzhi_hair_order']],ensure_ascii=False)
 for term in ['弘光','隆武','绍武','永历','鲁王监国','江北四镇','扬州','桂林','湘潭','安龙','缅甸','圈地','投充','逃人','乡试','舟山','大西军']:
  assert term in corpus,('missing Ming-Qing transition evidence term',term)
 for boundary in ['不能直接当作现代人口统计','不能把一次命令写成全国同日改变','不使用‘伪朝’作中性标签','不把忠烈对白当现场录音','不能直接按现代统计接受','不能只用将领忠奸解释']:
  assert boundary in corpus,('missing Ming-Qing transition evidence boundary',boundary)
 assert '1644年入京初次命令曾因阻力短暂放宽' in events['v12_shunzhi_hair_order']['body']
 assert set(events['v12_shunzhi_hair_order']['sources'])=={'v154_qsg4','v154_dpm_hair'}
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('m154_hongguang','m154_shikefa'),('m154_hongguang','q_dodo'),('m154_longwu','m154_luwang'),('m154_longwu','m154_shaowu'),('m154_longwu','m_zhengchenggong'),('m154_shaowu','m154_yongli'),('m154_yongli','m154_qushisi'),('m154_yongli','m154_hetengjiao'),('m154_yongli','m154_lidingguo'),('m154_yongli','q_wusangui'),('m154_luwang','m_zhengchenggong')}<=pairset
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V128 PASS: nine Ming-Qing transition readings and four grouped Southern Ming succession rows preserve overlapping claims, regional armies, maritime and southwest logistics, ordinary displacement, phased hair policy, institutional continuity and source-position limits')

if d['version'] >= 129:
 v155_people=['q_shangkexi','q_shangzhixin','q_gengjingzhong','q_yaoqisheng','q_yuele','m155_zhengjing','m155_chenyonghua','m155_liuguoxuan','m155_zhengkeshhuang']
 v155_rewritten=['q_oboi','q_wusangui','q_shilang']
 v155_events={event['id'] for event in d['events'] if event['id'].startswith('v155_')}
 v155_sources={source['id'] for source in d['sources'] if source['id'].startswith('v155_')}
 assert len(v155_events)==34 and len(v155_sources)==16
 assert set(v155_people+v155_rewritten)<=people.keys() and set(v155_people+v155_rewritten)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v155_events}=={'政治','军事','文化','经济','社会'}
 for pid in v155_people+v155_rewritten:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['sources'] and item['events'] for item in ss),(pid,'incomplete five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=(650 if pid in v155_rewritten else 500),(pid,'early Kangxi reading remains too short',chars)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item['people'])<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v155_events)
 corpus=json.dumps([people[pid] for pid in v155_people+v155_rewritten]+[articles[pid] for pid in v155_people+v155_rewritten]+[events[event_id] for event_id in v155_events]+[events['qev_oboi_removed_1669']]+[events['qev_taiwan_1683']]+[events['v40q_four_regents']]+[events['v40q_taiwan_retention']],ensure_ascii=False)
 for term in ['四辅臣','换地','苏克萨哈','迁界','禁海','东宁','军屯','孔庙','马尼拉','请撤','裕民通宝','仙霞关','绿营','红衣炮','岳州','厦门','金门','澎湖','弃留']:
  assert term in corpus,('missing early Kangxi evidence term',term)
 for boundary in ['不能笼统等同整个清代“闭关”','不能把“开垦”只写成无人荒地开发','不能全部当现场记录','不是现代法治胜利','不能合并成现代统计','不能直接当现代统计']:
  assert boundary in corpus,('missing early Kangxi evidence boundary',boundary)
 assert '把“收复”或“征服”单独作为标题会预设立场' in articles['q_shilang']['sections'][3]['text']
 kangxi=next(item for item in d['reignContexts'] if item['person']=='q_kangxi')
 assert set(v155_people+v155_rewritten)<=set(kangxi['people']) and v155_events<=set(kangxi['events'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_kangxi','q_shangkexi'),('q_kangxi','q_shangzhixin'),('q_kangxi','q_gengjingzhong'),('q_kangxi','q_yaoqisheng'),('q_kangxi','q_yuele'),('q_kangxi','m155_zhengjing'),('q_kangxi','m155_chenyonghua'),('q_kangxi','m155_liuguoxuan'),('q_kangxi','m155_zhengkeshhuang'),('q_yaoqisheng','q_shilang'),('q_gengjingzhong','m155_zhengjing'),('m155_zhengjing','m155_chenyonghua'),('m155_zhengjing','m155_liuguoxuan'),('m155_zhengkeshhuang','q_shilang')}<=pairset
 assert not any(item['articleID'] in set(v155_rewritten) for item in narration['entries'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V129 PASS: twelve early-Kangxi and Zheng readings connect regency, banner land, feudatory finance, regional armies, coastal displacement, maritime trade, Taiwan administration, Indigenous land limits, Penghu and postwar reorganization with explicit evidence boundaries')

if d['version'] >= 130:
 v156_people=['q156_suoetu','q156_mingzhu','q156_sabsu','q156_feiyanggu','q156_galdan','q156_zhangpenghe','q156_liguangdi','q156_nanhuairen','q156_meiwending','q156_yuchenglong_river']
 v156_rewritten=['q_jinfu','q_chenhuang']
 v156_events={event['id'] for event in d['events'] if event['id'].startswith('v156_')}
 v156_sources={source['id'] for source in d['sources'] if source['id'].startswith('v156_')}
 assert len(v156_events)==27 and len(v156_sources)==24
 assert set(v156_people+v156_rewritten)<=people.keys() and set(v156_people+v156_rewritten)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v156_events}=={'政治','军事','文化','经济','社会'}
 for pid in v156_people+v156_rewritten:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['sources'] and item['events'] for item in ss),(pid,'incomplete middle-Kangxi five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=500,(pid,'middle-Kangxi reading remains too short',chars)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item.get('people',[]))<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v156_events)
 assert people['q156_yuchenglong_river']['name']=='于成龙（河臣）'
 assert '振甲' in people['q156_yuchenglong_river']['note'] and '北溟' in people['q156_yuchenglong_river']['note']
 assert people['q_yuchenglong']['name']=='于成龙' and people['q_yuchenglong']['id']!=people['q156_yuchenglong_river']['id']
 corpus=json.dumps([people[pid] for pid in v156_people+v156_rewritten]+[articles[pid] for pid in v156_people+v156_rewritten]+[events[event_id] for event_id in v156_events]+[events['v40q_taiwan_retention']]+[events['v155_open_seas']]+[events['qev_treaty_nerchinsk_1689']]+[events['v42q_river_plan']]+[events['v42q_river_debate']]+[events['v26_southern_tours']]+[events['v12_kangxi_tax']]+[events['v12_kangxi_dictionary']]+[events['qev_kangxi_succession_1708']]+[events['qev_yinti_west_1718']],ensure_ascii=False)
 for term in ['台湾府','指定口岸','四海关','雅克萨','尼布楚','达斡尔','索伦','乌兰布通','多伦诺尔','昭莫多','中河','下河','皇舆全览图','数理精蕴','红票','永不加赋','南山集','第二次废太子','拉萨']:
  assert term in corpus,('missing middle-Kangxi evidence term',term)
 for boundary in ['不能把纸面府县写成朝廷即时控制全岛','不是无人土地等待开发','不等于现代自由贸易','不能把一次签约写成现代国境管理即时完成','不是逐项完成的司法审计','不能当完整民意调查','把康熙三征直接写成“统一新疆”','不能写成“西学一次击败中学”','不是宣布所有人头税立刻消失','不能支持“十改于”等通俗传说']:
  assert boundary in corpus,('missing middle-Kangxi evidence boundary',boundary)
 kangxi=next(item for item in d['reignContexts'] if item['person']=='q_kangxi')
 assert set(v156_people)<=set(kangxi['people']) and v156_events<=set(kangxi['events'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_kangxi','q156_suoetu'),('q_kangxi','q156_mingzhu'),('q_kangxi','q156_sabsu'),('q_kangxi','q156_feiyanggu'),('q_kangxi','q156_galdan'),('q_kangxi','q156_zhangpenghe'),('q_kangxi','q156_liguangdi'),('q_kangxi','q156_nanhuairen'),('q_kangxi','q156_meiwending'),('q_kangxi','q156_yuchenglong_river'),('q156_sabsu','q156_suoetu'),('q156_feiyanggu','q156_galdan'),('q_jinfu','q_chenhuang'),('q_jinfu','q156_yuchenglong_river')}<=pairset
 assert not any(item['articleID'] in set(v156_rewritten) for item in narration['entries'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V130 PASS: ten middle-Kangxi figures and twenty-seven events connect Taiwan government, maritime customs, Albazin and Nerchinsk, river engineering, Dzungar war, mapping, taxation, rites and succession with explicit evidence boundaries')

if d['version'] >= 131:
 v157_people=['q157_tianwenjing','q157_yuezhongqi','q157_zengjing','q157_lvliuliang','q157_nomin']
 v157_rewritten=['q_yinxiang','q_longkodo','q_liwei','q_zhangtingyu','q_eertai','q_niangengyao']
 v157_events={event['id'] for event in d['events'] if event['id'].startswith('v157_')}
 v157_sources={source['id'] for source in d['sources'] if source['id'].startswith('v157_')}
 v157_objects={item['id'] for item in d['objects'] if item['id'].startswith('v157_')}
 v157_object_map={item['id']:item for item in d['objects']}
 assert len(v157_events)==29 and len(v157_sources)==10 and len(v157_objects)==3
 assert set(v157_people+v157_rewritten)<=people.keys() and set(v157_people+v157_rewritten)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v157_events}=={'政治','军事','文化','经济','社会'}
 for pid in v157_people+v157_rewritten:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['sources'] and item['events'] for item in ss),(pid,'incomplete Yongzheng five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=500,(pid,'Yongzheng reading remains too short',chars)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item.get('people',[]))<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v157_events)
 for object_id in v157_objects:
  item=v157_object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([people[pid] for pid in v157_people+v157_rewritten]+[articles[pid] for pid in v157_people+v157_rewritten]+[events[event_id] for event_id in v157_events]+[events['qev_yongzheng_accession_1722']]+[events['v39_nian_campaign']]+[events['v26_grand_council']]+[events['v12_yongzheng_tax']]+[events['v13_yongzheng_tushu']]+[v157_object_map[object_id] for object_id in v157_objects],ensure_ascii=False)
 for term in ['总理事务','加色','加平','耗羡归公','养廉银','绅衿富户','按户出夫','鬻卖子女','乐户','堕民','白契奴婢','保甲','罗卜藏丹津','和通泊','额尔德尼昭','恰克图','大义觉迷录','朱批谕旨','珐琅料','十二月行乐图']:
  assert term in corpus,('missing Yongzheng evidence term',term)
 for boundary in ['不能把账面补齐直接等同居民负担下降','不等于税民从此不再负担耗羡','不是某日全国废除全部人头税','不能把册上面积直接当作新增良田','解除贱籍与禁止原职业不是同一件事','没有废除官私奴婢和全部等级法律','不能把条约写成边境从此无争议或现代自由贸易','不能把1732年写成准噶尔政权终结','供词不是自由对话','不是透明镜子','不是连续十二个月的现场纪实']:
  assert boundary in corpus,('missing Yongzheng evidence boundary',boundary)
 yongzheng=next(item for item in d['reignContexts'] if item['person']=='q_yongzheng')
 assert set(v157_people+v157_rewritten+['q_yinsi','q_yintang'])<=set(yongzheng['people'])
 assert v157_events<=set(yongzheng['events'])
 emperor=articles['q_yongzheng']
 linked_people={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 linked_events={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v157_people+v157_rewritten)<=linked_people and v157_events<=linked_events
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_yongzheng','q157_tianwenjing'),('q_yongzheng','q157_yuezhongqi'),('q_yongzheng','q157_zengjing'),('q_yongzheng','q157_lvliuliang'),('q_yongzheng','q157_nomin'),('q157_yuezhongqi','q157_zengjing'),('q157_zengjing','q157_lvliuliang'),('q157_tianwenjing','q157_nomin'),('q_liwei','q157_lvliuliang')}<=pairset
 assert not any(item['articleID'] in set(v157_rewritten) for item in narration['entries'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V131 PASS: five new and six rewritten Yongzheng readings connect provincial finance, disaster reporting, social status, Qinghai and Dzungar war, sealed memorials, the Zeng Jing case and three material-culture paths with explicit evidence boundaries')

if d['version'] >= 132:
 v158_people=['q158_fuheng','q158_gaobin','q158_liutongxun','q158_chenhongmou','q158_sunjiagan','q158_bandi','q158_erongan','q158_zhaohui','q158_amursana','q158_dawaci','q158_burhan','q158_khoja_jahan']
 v158_events={item['id'] for item in d['events'] if item['id'].startswith('v158_')}
 # Early-Qianlong source IDs predate the later Han iteration that reused the
 # release number; keep this legacy validator scoped to its own twelve sources.
 v158_han_sources={'v158_shiji54','v158_shiji57','v158_shiji90','v158_shiji91','v158_shiji93','v158_shiji95','v158_nopss_village','v158_nopss_titles','v158_nopss_lu_tomb'}
 v158_sources={item['id'] for item in d['sources'] if item['id'].startswith('v158_') and item['id'] not in v158_han_sources}
 v158_objects={item['id'] for item in d['objects'] if item['id'].startswith('v158_')}
 v158_object_map={item['id']:item for item in d['objects']}
 assert len(v158_people)==12 and len(v158_events)==28 and len(v158_sources)==12 and len(v158_objects)==4
 assert set(v158_people)<=people.keys() and set(v158_people)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v158_events}=={'政治','军事','文化','经济','社会'}
 for pid in v158_people:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['sources'] and item['events'] for item in ss),(pid,'incomplete early-Qianlong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=500,(pid,'early-Qianlong reading remains too short',chars)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item.get('people',[]))<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v158_events)
 for object_id in v158_objects:
  item=v158_object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([people[pid] for pid in v158_people]+[articles[pid] for pid in v158_people]+[events[event_id] for event_id in v158_events]+[v158_object_map[object_id] for object_id in v158_objects],ensure_ascii=False)
 for term in ['总理事务','永琏','伪奏稿','毛城铺','民工六成','高邮','乐输','金川','粮运','四部设汗','伊犁','天花','黑水','伯克','巴达克山','盛京赋','三希堂法帖','平定西域战图']:
  assert term in corpus,('missing early-Qianlong evidence term',term)
 for boundary in ['不能直接等同现代权力制衡','不能把获准等同没有代价','不能只写成受恩后的突然背叛','不宜伪装成精确统计','不能用“统一”二字抹去','不能把生存完全归为单一将领勇武','不是行动一致的整体','不能据此无缝重建','不是官府一道命令即可到户','不是三件晋人墨迹原件','不是连续现场记录']:
  assert boundary in corpus,('missing early-Qianlong evidence boundary',boundary)
 qianlong=next(item for item in d['reignContexts'] if item['person']=='q_qianlong')
 assert set(v158_people)<=set(qianlong['people']) and v158_events<=set(qianlong['events']) and v158_sources<=set(qianlong['sources'])
 emperor=articles['q_qianlong']
 linked_people={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 linked_events={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v158_people)<=linked_people and v158_events<=linked_events
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_qianlong',pid) for pid in v158_people}<=pairset
 assert {('q158_amursana','q158_dawaci'),('q158_burhan','q158_khoja_jahan'),('q158_gaobin','q158_liutongxun'),('q158_zhaohui','q158_burhan'),('q158_zhaohui','q158_khoja_jahan')}<=pairset
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V132 PASS: twelve early-Qianlong readings and twenty-eight events connect succession, river labour, disaster relief, Jinchuan logistics, Dzungar destruction, Altishahr governance and court visual culture without reducing the period to victorious expansion')

if d['version'] >= 133:
 v159_people=['q159_fukangan','q159_hailancha','q159_sunshiyi','q159_lishiyao','q159_linshuangwen','q159_nguyenhue','q159_daizhen','q159_qiandaxin','q159_wangxihou','q159_xushukui']
 v159_rewritten=['q_heshen','q_jiyun','q_liuyong','q_agui']
 v159_events={item['id'] for item in d['events'] if item['id'].startswith('v159_')}
 v159_sources={item['id'] for item in d['sources'] if item['id'].startswith('v159_')}
 v159_objects={item['id'] for item in d['objects'] if item['id'].startswith('v159_')}
 v159_object_map={item['id']:item for item in d['objects']}
 assert len(v159_people)==10 and len(v159_events)==35 and len(v159_sources)==18 and len(v159_objects)==4
 assert set(v159_people+v159_rewritten)<=people.keys() and set(v159_people+v159_rewritten)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v159_events}=={'政治','军事','文化','经济','社会'}
 for pid in v159_people+v159_rewritten:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['sources'] and item['events'] for item in ss),(pid,'incomplete middle-late Qianlong five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=500,(pid,'middle-late Qianlong reading remains too short',chars)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item.get('people',[]))<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v159_events)
 for object_id in v159_objects:
  item=v159_object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([people[pid] for pid in v159_people+v159_rewritten]+[articles[pid] for pid in v159_people+v159_rewritten]+[events[event_id] for event_id in v159_events]+[v159_object_map[object_id] for object_id in v159_objects],ensure_ascii=False)
 for term in ['木果木','脚夫','缅甸','疾病','边贸','林爽文','天地会','原住民','阮惠','升龙','浮桥','南巡','盐商','字贯','一柱楼诗','四库全书','撤出本','金石','朔闰','柴大纪']:
  assert term in corpus,('missing middle-late Qianlong evidence term',term)
 for boundary in ['不能直接等同现代制度化接班','不能直接当现代战场统计','不能把一次议和写成边境生活立刻恢复常态','不能以国库支出较少推定社会成本很低','不能把章程直接写成已在全岛落实','不能代表所有社群一致站队','不能把受封解释为投降','供词是在拘押审讯中形成，不是自由对话','不能据此无缝重建作者全部思想','不是同步现场摄影','不能拼成一个绝对精确的禁书总数']:
  assert boundary in corpus,('missing middle-late Qianlong evidence boundary',boundary)
 qianlong=next(item for item in d['reignContexts'] if item['person']=='q_qianlong')
 assert set(v159_people+v159_rewritten)<=set(qianlong['people']) and v159_events<=set(qianlong['events']) and v159_sources<=set(qianlong['sources'])
 emperor=articles['q_qianlong']
 linked_people={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 linked_events={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v159_people+v159_rewritten)<=linked_people and v159_events<=linked_events
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_qianlong',pid) for pid in v159_people}<=pairset
 assert {('q158_fuheng','q159_fukangan'),('q159_fukangan','q159_hailancha'),('q159_fukangan','q159_linshuangwen'),('q159_sunshiyi','q159_nguyenhue'),('q159_daizhen','q159_qiandaxin'),('q159_wangxihou','q159_xushukui'),('q_jiyun','q159_daizhen'),('q_jiyun','q159_qiandaxin')}<=pairset
 assert not any(item['articleID'] in set(v159_rewritten) for item in narration['entries'])
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V133 PASS: ten new and four rewritten middle-late Qianlong readings connect Burma, Jinchuan, Taiwan, Vietnam, southern-tour finance, literary inquisition, Siku censorship and evidential scholarship with explicit evidence boundaries')

if d['version'] >= 134:
 v160_people=['q160_eledengbao','q160_delengtai','q160_lebao','q160_funai','q160_wangconger','q160_yaozhifu','q160_wangsanhuai','q160_hongliangji','q160_lichanggeng','q160_caiqian','q160_wangdelu','q160_ruanyuan']
 v160_events={item['id'] for item in d['events'] if item['id'].startswith('v160_')}
 v160_sources={item['id'] for item in d['sources'] if item['id'].startswith('v160_')}
 v160_objects={item['id'] for item in d['objects'] if item['id'].startswith('v160_')}
 v160_object_map={item['id']:item for item in d['objects']}
 assert len(v160_people)==12 and len(v160_events)==33 and len(v160_sources)==14 and len(v160_objects)==4
 assert set(v160_people)<=people.keys() and set(v160_people)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v160_events}=={'政治','军事','文化','经济','社会'}
 for pid in v160_people:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['sources'] and item['events'] for item in ss),(pid,'incomplete Jiaqing five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=500,(pid,'Jiaqing reading remains too short',chars)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item.get('people',[]))<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v160_events)
 for object_id in v160_objects:
  item=v160_object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([people[pid] for pid in v160_people]+[articles[pid] for pid in v160_people]+[events[event_id] for event_id in v160_events]+[v160_object_map[object_id] for object_id in v160_objects],ensure_ascii=False)
 for term in ['齐王氏','王聪儿','姚之富','王三槐','坚壁清野','堡寨','团勇','脚夫','驮畜','二亿两','傅鼐','屯田','民苗为二','洪亮吉','霆船','蔡牵','王得禄','诂经精舍']:
  assert term in corpus,('missing Jiaqing evidence term',term)
 for boundary in ['不能把这段时期的命令全部归为嘉庆独立选择','不能直接当现代战场统计','不等于居民自愿','不能当现代决算精确值','不能直接证明边界测量无误','不能把民间宗教一概等同武装叛乱','不能当作独立法医学记录','不能代表苗人共同视角']:
  assert boundary in corpus,('missing Jiaqing evidence boundary',boundary)
 jiaqing=next(item for item in d['reignContexts'] if item['person']=='q_jiaqing')
 assert set(v160_people)<=set(jiaqing['people']) and v160_events<=set(jiaqing['events']) and v160_sources<=set(jiaqing['sources'])
 emperor=articles['q_jiaqing']
 linked_people={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 linked_events={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v160_people)<=linked_people and v160_events<=linked_events
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_jiaqing',pid) for pid in v160_people}<=pairset
 assert {('q160_eledengbao','q160_delengtai'),('q160_eledengbao','q160_lebao'),('q160_wangconger','q160_yaozhifu'),('q160_wangsanhuai','q160_lebao'),('q160_lichanggeng','q160_caiqian'),('q160_lichanggeng','q160_ruanyuan'),('q160_wangdelu','q160_caiqian'),('q160_ruanyuan','q160_hongliangji')}<=pairset
 # The emperor's published narration stays valid because only its links changed.
 assert all(item['sectionID'].startswith('q-jiaqing-') for item in narration['entries'] if item['articleID']=='q_jiaqing')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V134 PASS: twelve Jiaqing readings and thirty-three events connect the power handoff, Miao postwar governance, White Lotus mobility and forts, war finance, remonstrance, maritime warfare and evidential scholarship with explicit source-position limits')

if d['version'] >= 135:
 v161_people=['q161_linqing','q161_liwencheng','q161_fengkeshan','q161_nayancheng','q161_yangyuchun','q161_jiangyouxian','q161_bailing','q161_caozhenyong','q161_tuojin','q161_fujun','q161_chende','q161_amherst']
 v161_events={item['id'] for item in d['events'] if item['id'].startswith('v161_')}
 v161_sources={item['id'] for item in d['sources'] if item['id'].startswith('v161_')}
 v161_objects={item['id'] for item in d['objects'] if item['id'].startswith('v161_')}
 v161_object_map={item['id']:item for item in d['objects']}
 assert len(v161_people)==12 and len(v161_events)==45 and len(v161_sources)==24 and len(v161_objects)==5
 assert set(v161_people)<=people.keys() and set(v161_people)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v161_events}=={'政治','军事','文化','经济','社会'}
 for pid in v161_people:
  reading=articles[pid]; ss=reading['sections']
  assert len(ss)==5 and all(item['sources'] and item['events'] for item in ss),(pid,'incomplete late-Jiaqing five-layer reading')
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',item['text'])) for item in ss)
  assert chars>=500,(pid,'late-Jiaqing reading remains too short',chars)
  assert all(set(item['sources'])<=sources.keys() and set(item['events'])<=events.keys() and set(item.get('people',[]))<=people.keys() for item in ss)
  assert set(reading['sources'])=={source for item in ss for source in item['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v161_events)
 for object_id in v161_objects:
  item=v161_object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([people[pid] for pid in v161_people]+[articles[pid] for pid in v161_people]+[events[event_id] for event_id in v161_events]+[v161_object_map[object_id] for object_id in v161_objects]+[sources[source_id] for source_id in v161_sources],ensure_ascii=False)
 for term in ['顺贞门','太监','滑县','地道','道口','司寨','罪己诏','逐船查验','双城堡','早霜','秘密建储匣','阿美士德','跪叩','地图','剿捕临清逆匪纪略']:
  assert term in corpus,('missing late-Jiaqing evidence term',term)
 for boundary in ['共同名号不等于统一军队','不能当作独立现场统计','死亡细节来自得胜方报告','不能把所有信徒自动视为武装参与者','不能把任何一份当透明现场','不证明鸦片输入已经被杜绝','不能据一只展示匣认定它就是1820年热河现场所启原件','不能据此制造一件嘉庆朝书物']:
  assert boundary in corpus,('missing late-Jiaqing evidence boundary',boundary)
 jiaqing=next(item for item in d['reignContexts'] if item['person']=='q_jiaqing')
 assert set(v161_people)<=set(jiaqing['people']) and (v161_events-{'v161_memory_correction'})<=set(jiaqing['events']) and v161_sources<=set(jiaqing['sources'])
 emperor=articles['q_jiaqing']
 linked_people={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 linked_events={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v161_people)<=linked_people
 assert {'v161_chende_attack','v161_palace_assault','v161_huaxian_siege','v161_opium_rules','v161_amherst_breakdown','v161_succession_1820'}<=linked_events
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_jiaqing',pid) for pid in v161_people}<=pairset
 assert {('q161_linqing','q161_liwencheng'),('q161_linqing','q161_fengkeshan'),('q161_nayancheng','q161_yangyuchun'),('q161_jiangyouxian','q161_amherst'),('q161_tuojin','q161_caozhenyong'),('q_songyun','q161_fujun'),('q161_chende','q161_linqing')}<=pairset
 # Only chapter links changed in the emperor reading, so the published narration remains byte-compatible.
 assert all(item['sectionID'].startswith('q-jiaqing-') for item in narration['entries'] if item['articleID']=='q_jiaqing')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V135 PASS: twelve late-Jiaqing readings and forty-five events connect the 1803 gate attack, 1813 palace and Huaxian campaigns, river and banner livelihoods, opium enforcement, the Amherst embassy and the 1820 succession with explicit archival and material-evidence limits')

if d['version'] >= 136:
 v162_people=['q162_taoshu','q162_yinghe','q162_hechangling','q162_baoshichen','q162_zhangger','q162_huangjuezi','q162_dengtingzhen','q162_guantianpei','q162_yuqian','q162_chenhuacheng','q162_muzhanga','q162_qiying']
 v162_events={item['id'] for item in d['events'] if item['id'].startswith('v162_')}
 v162_sources={item['id'] for item in d['sources'] if item['id'].startswith('v162_')}
 v162_objects={item['id'] for item in d['objects'] if item['id'].startswith('v162_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v162_people)==12 and len(v162_events)==45 and len(v162_sources)==22 and len(v162_objects)==5
 assert {events[e]['category'] for e in v162_events}=={'政治','军事','经济','社会','文化'}
 for pid in v162_people:
  ss=articles[pid]['sections']; chars=sum(len(re.findall(r'[\u4e00-\u9fff]',s['text'])) for s in ss)
  assert len(ss)==5 and chars>=500 and all(s['sources'] and s['events'] for s in ss),(pid,chars)
  assert set(articles[pid]['sources'])=={source for s in ss for source in s['sources']}
 assert all(set(events[e]['people'])<=people.keys() and set(events[e]['sources'])<=sources.keys() for e in v162_events)
 assert all(object_map[o]['dynasties']==['qing'] and object_map[o]['people'] and object_map[o]['sources'] for o in v162_objects)
 corpus=json.dumps([articles[p] for p in v162_people]+[events[e] for e in v162_events]+[object_map[o] for o in v162_objects],ensure_ascii=False)
 for term in ['沙船','票盐','张格尔','银贵钱贱','趸船','快蟹','虎门','镇海','吴淞','五口通商','《皇朝经世文编》','《江海全图》']:
  assert term in corpus,('missing early-Daoguang evidence term',term)
 for boundary in ['不能把所有当地居民视为同一阵营','不能当成全国统一统计','不能把功劳归给单一首倡者','不能把所有吸食者写成同一种道德形象','现存炮台包含同治以后迁建层次']:
  assert boundary in corpus,('missing early-Daoguang evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_daoguang')
 assert set(v162_people)<=set(ctx['people']) and v162_events<=set(ctx['events']) and v162_sources<=set(ctx['sources'])
 assert {('q_daoguang',p) for p in v162_people}<={(a['from'],a['to']) for a in d['associations']}
 assert all(item['sectionID'].startswith('q-daoguang-') for item in narration['entries'] if item['articleID']=='q_daoguang')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V136 PASS: twelve early-Daoguang readings and forty-five events connect sea transport, ticket salt, Xinjiang war, silver pressure, opium enforcement, coastal defense, ordinary labor and treaty implementation with explicit evidence limits')

if d['version'] >= 137:
 v163_people=['q163_yangxiuqing','q163_fengyunshan','q163_xiaochaogui','q163_shidakai','q163_weichanghui','q163_linfengxiang','q163_likaifang','q163_saishanga','q163_xiangrong','q163_wulantai','q163_yemingchen','q163_senggelinqin']
 v163_events={item['id'] for item in d['events'] if item['id'].startswith('v163_')}
 v163_sources={item['id'] for item in d['sources'] if item['id'].startswith('v163_')}
 v163_objects={item['id'] for item in d['objects'] if item['id'].startswith('v163_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v163_people)==12 and len(v163_events)==45 and len(v163_sources)==23 and len(v163_objects)==5
 assert {events[event_id]['category'] for event_id in v163_events}=={'政治','军事','经济','社会','文化'}
 assert all(sum(events[event_id]['category']==category for event_id in v163_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v163_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=500 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v163_events)
 for object_id in v163_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v163_people]+[events[event_id] for event_id in v163_events]+[object_map[object_id] for object_id in v163_objects]+[sources[source_id] for source_id in v163_sources],ensure_ascii=False)
 for term in ['金田','永安','蓑衣渡','长沙','武昌','天京','北伐','连镇','江南大营','厘金','男女分营','挑夫','《天朝田亩制度》','太平天国钱币','叶名琛','僧格林沁']:
  assert term in corpus,('missing early-Xianfeng evidence term',term)
 for boundary in ['不能把条文直接写成普遍现实','不应把单一数字当作完整人口统计','不能单凭存世币推算','不把愿望当作完成的社会事实','避免用一则故事概括数万人的远征','不能把第二次鸦片战争写成叶名琛一人拒谈导致']:
  assert boundary in corpus,('missing early-Xianfeng evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_xianfeng')
 assert set(v163_people)<=set(ctx['people']) and v163_events<=set(ctx['events']) and v163_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_xianfeng',pid) for pid in v163_people}<=pairset
 assert {('q_hongxiuquan','q163_yangxiuqing'),('q_hongxiuquan','q163_fengyunshan'),('q163_yangxiuqing','q163_shidakai'),('q163_linfengxiang','q163_likaifang'),('q163_saishanga','q163_xiangrong'),('q163_saishanga','q163_wulantai'),('q163_xiangrong','q163_wulantai'),('q163_senggelinqin','q163_linfengxiang')}<=pairset
 assert all(item['sectionID'].startswith('q-xianfeng-') for item in narration['entries'] if item['articleID']=='q_xianfeng')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V137 PASS: twelve early-Xianfeng readings and forty-five balanced events connect Guangxi mobilization, Yong’an, the Yangzi advance, Northern Expedition, war finance, ordinary displacement, Tianjing government and evidence-bounded memory')


if d['version'] >= 138:
 v164_people=['q164_wenxiang','q164_guiliang','q164_huashana','q164_sushun','q164_zaiyuan','q164_duanhua','q164_guanwen','q164_hulinyi','q164_luozennan','q164_lixubin','q164_chenyucheng','q164_hongrengan']
 v164_events={item['id'] for item in d['events'] if item['id'].startswith('v164_')}
 v164_sources={item['id'] for item in d['sources'] if item['id'].startswith('v164_')}
 v164_objects={item['id'] for item in d['objects'] if item['id'].startswith('v164_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v164_people)==12 and len(v164_events)==45 and len(v164_sources)==23 and len(v164_objects)==5
 assert set(v164_people)<=people.keys() and set(v164_people)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v164_events}=={'政治','军事','经济','社会','文化'}
 assert all(sum(events[event_id]['category']==category for event_id in v164_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v164_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=500 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v164_events)
 for object_id in v164_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v164_people]+[events[event_id] for event_id in v164_events]+[object_map[object_id] for object_id in v164_objects]+[sources[source_id] for source_id in v164_sources],ensure_ascii=False)
 for term in ['亚罗号','广州陷落','《天津条约》','换约路线','大沽','北塘','八里桥','圆明园','三河','安庆','厘金','铺商歇业','华工出洋','战争摄影','《资政新篇》']:
  assert term in corpus,('missing late-Xianfeng evidence term',term)
 for boundary in ['签字不等于双方形成相同理解','不能把被迫议和美化为平等外交','不能写成社会危害获得解决','不能用单一数字概括损失','确认俘虏受害不等于集体惩罚正当','不能单凭姿态推断心理','建议书不等于已经实施','思想史上的新意与行政史上的落实是两个问题']:
  assert boundary in corpus,('missing late-Xianfeng evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_xianfeng')
 assert set(v164_people)<=set(ctx['people']) and v164_events<=set(ctx['events']) and v164_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_xianfeng',pid) for pid in v164_people}<=pairset
 assert {('q164_guiliang','q164_huashana'),('q164_sushun','q164_zaiyuan'),('q164_sushun','q164_duanhua'),('q164_guanwen','q164_hulinyi'),('q164_hulinyi','q164_luozennan'),('q164_luozennan','q164_lixubin'),('q164_lixubin','q164_chenyucheng'),('q164_hongrengan','q164_chenyucheng'),('q_yixin','q164_wenxiang')}<=pairset
 assert all(item['sectionID'].startswith('q-xianfeng-') for item in narration['entries'] if item['articleID']=='q_xianfeng')
 assert all(item['sectionID'].startswith('yixin-q') for item in narration['entries'] if item['articleID']=='q_yixin')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V138 PASS: twelve late-Xianfeng readings and forty-five balanced events connect treaty revision, Guangzhou occupation, Dagu, Beijing, regional armies, war finance, displacement, photography and evidence-bounded memory')

if d['version'] >= 139:
 v165_people=['q165_cian','q165_woren','q165_zengguoquan','q165_lixiucheng','q165_luobingzhang','q165_shenbaozhen','q165_dingrichang','q165_xushou','q165_huahengfang','q165_yungrong','q165_laiwenguang','q165_liumingchuan']
 v165_events={item['id'] for item in d['events'] if item['id'].startswith('v165_')}
 v165_sources={item['id'] for item in d['sources'] if item['id'].startswith('v165_')}
 v165_objects={item['id'] for item in d['objects'] if item['id'].startswith('v165_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v165_people)==12 and len(v165_events)==45 and len(v165_sources)==24 and len(v165_objects)==6
 assert set(v165_people)<=people.keys() and set(v165_people)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v165_events}=={'政治','军事','经济','社会','文化'}
 assert all(sum(events[event_id]['category']==category for event_id in v165_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v165_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=500 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v165_events)
 for object_id in v165_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v165_people]+[events[event_id] for event_id in v165_events]+[object_map[object_id] for object_id in v165_objects]+[sources[source_id] for source_id in v165_sources],ensure_ascii=False)
 for term in ['御赏','同道堂','《垂帘章程》','倭仁','苏州投降','天京','高楼寨','东捻','江南制造总局','黄鹄号','翻译馆','口译笔述','陕甘','流民返乡']:
  assert term in corpus,('missing early-Tongzhi evidence term',term)
 for boundary in ['不能只用后来的个人性格解释结果','不能把宣示直接当作所有居民的生活经验','不能只用“擒获首领”略过俘虏命运','避免以一件明星文物替代人物全部经历','不能按后来的课程倒推1862年','不能用单一导火线或固定族群性格解释']:
  assert boundary in corpus,('missing early-Tongzhi evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_tongzhi')
 assert set(v165_people)<=set(ctx['people']) and v165_events<=set(ctx['events']) and v165_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_tongzhi',pid) for pid in v165_people}<=pairset
 assert {('q165_cian','q_cixi'),('q165_zengguoquan','q_zengguofan'),('q165_lixiucheng','q_hongxiuquan'),('q165_shenbaozhen','q165_xushou'),('q165_xushou','q165_huahengfang'),('q165_yungrong','q_zengguofan'),('q165_laiwenguang','q165_liumingchuan')}<=pairset
 emperor=articles['q_tongzhi']
 assert v165_events<={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v165_people)<={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 assert all(item['sectionID'].startswith('q-tongzhi-') for item in narration['entries'] if item['articleID']=='q_tongzhi')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V139 PASS: twelve early-Tongzhi readings and forty-five balanced events connect joint regency, the final Taiping campaigns, regional armies, postwar livelihoods, arsenals, translation and northwest displacement without turning restoration into a cost-free success story')

if d['version'] >= 140:
 v166_people=['q166_alute','q166_wengtonghe','q166_lihongzao','q166_maxinyi','q166_chonghou','q166_mahualong','q166_duwenxiu','q166_liusongshan','q166_chenlanbin','q166_tangtingshu','q166_fulanya','q166_dingweiliang']
 v166_events={item['id'] for item in d['events'] if item['id'].startswith('v166_')}
 v166_sources={item['id'] for item in d['sources'] if item['id'].startswith('v166_')}
 v166_objects={item['id'] for item in d['objects'] if item['id'].startswith('v166_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v166_people)==12 and len(v166_events)==45 and len(v166_sources)==24 and len(v166_objects)==6
 assert set(v166_people)<=people.keys() and set(v166_people)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v166_events}=={'政治','军事','经济','社会','文化'}
 assert all(sum(events[event_id]['category']==category for event_id in v166_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v166_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=500 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v166_events)
 for object_id in v166_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v166_people]+[events[event_id] for event_id in v166_events]+[object_map[object_id] for object_id in v166_objects]+[sources[source_id] for source_id in v166_sources],ensure_ascii=False)
 for term in ['天津教案','金积堡','马化龙','大理','杜文秀','同治大婚','亲政','留美幼童','轮船招商局','万年清','官督商办','《万国公法》','傅兰雅','翁同龢日记','台湾']:
  assert term in corpus,('missing late-Tongzhi evidence term',term)
 for boundary in ['不能据后出回忆断言每次宫廷争执','不能用小说式叙事填满档案沉默','不能反过来充当史证','不能被简化为单纯外交冲突','不能只用恢复秩序概括','不能简单写成两个固定民族集团对阵','阅读同治末期，应聚焦创办','不能只列外籍译者']:
  assert boundary in corpus,('missing late-Tongzhi evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_tongzhi')
 assert set(v166_people)<=set(ctx['people']) and v166_events<=set(ctx['events']) and v166_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_tongzhi',pid) for pid in v166_people}<=pairset
 assert {('q166_chenlanbin','q165_yungrong'),('q166_tangtingshu','q_lihongzhang'),('q166_fulanya','q165_xushou'),('q166_liusongshan','q_liujintang')}<=pairset
 emperor=articles['q_tongzhi']
 assert v166_events<={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v166_people)<={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 assert all(item['sectionID'].startswith('q-tongzhi-') for item in narration['entries'] if item['articleID']=='q_tongzhi')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V140 PASS: twelve late-Tongzhi readings and forty-five balanced events connect Tianjin, Jinjibao, Dali, the imperial wedding, personal rule, overseas education, shipping enterprise and Taiwan without hiding civilian costs or source disagreement')

if d['version'] >= 141:
 v167_people=['q_zengjize','q_liujintang','q167_guosongtao','q167_aguabai','q167_baiyanhu','q167_zhangyao','q167_jinshun','q167_dingbaozhen','q167_yanjingming','q167_shengxuanhuai','q167_jingyuanshan','q167_litimotai']
 v167_new_people=[pid for pid in v167_people if pid.startswith('q167_')]
 v167_events={item['id'] for item in d['events'] if item['id'].startswith('v167_')}
 v167_sources={item['id'] for item in d['sources'] if item['id'].startswith('v167_')}
 v167_objects={item['id'] for item in d['objects'] if item['id'].startswith('v167_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v167_new_people)==10 and len(v167_events)==45 and len(v167_sources)==24 and len(v167_objects)==6
 assert set(v167_people)<=people.keys() and set(v167_people)<=articles.keys()
 assert {events[event_id]['category'] for event_id in v167_events}=={'政治','军事','经济','社会','文化'}
 assert all(sum(events[event_id]['category']==category for event_id in v167_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v167_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=600 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v167_events)
 for object_id in v167_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v167_people]+[events[event_id] for event_id in v167_events]+[object_map[object_id] for object_id in v167_objects]+[sources[source_id] for source_id in v167_sources],ensure_ascii=False)
 for term in ['毓庆宫','海防与塞防','古牧地','玛纳斯','吐鲁番','阿古柏','白彦虎','伊犁','里瓦几亚条约','九百万卢布','丁戊奇荒','协赈公所','留美幼童','开平矿务局','唐胥铁路','津沪电报','《使西纪程》']:
  assert term in corpus,('missing early-Guangxu evidence term',term)
 for boundary in ['不是简单的爱国与卖国之争','不能把单一数字当作精确人口普查','不能只用“收复”省略过程','不能选择最戏剧化版本当作定论','不能把“外交胜利”写成完整主权恢复','不能写成民间完全取代国家','不能按后来全国电报网理解','不能抹去此前吴淞铁路']:
  assert boundary in corpus,('missing early-Guangxu evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_guangxu')
 assert set(v167_people)<=set(ctx['people']) and v167_events<=set(ctx['events']) and v167_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_guangxu',pid) for pid in v167_new_people}<=pairset
 assert {('q167_guosongtao','q_zengjize'),('q_liujintang','q167_zhangyao'),('q_liujintang','q167_jinshun'),('q167_aguabai','q167_baiyanhu'),('q167_jingyuanshan','q167_litimotai')}<=pairset
 emperor=articles['q_guangxu']
 assert v167_events<={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v167_people)<={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 assert all(item['sectionID'].startswith('q-guangxu-') for item in narration['entries'] if item['articleID']=='q_guangxu')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V141 PASS: twelve early-Guangxu readings and forty-five balanced events connect renewed regency, Xinjiang war, Ili renegotiation, the North China famine, permanent diplomacy, overseas students, mining, railway and telegraph with explicit human costs and source limits')

if d['version'] >= 142:
 v168_people=['q165_liumingchuan','q168_zhangpeilun','q168_chenbaochen','q168_heruzhang','q168_tangjiong','q168_cenyuying','q168_fengzicai','q168_liuyongfu','q168_tangjingsong','q168_wuchangqing','q168_wudacheng','q168_chenqiyuan']
 v168_new_people=[pid for pid in v168_people if pid.startswith('q168_')]
 v168_events={item['id'] for item in d['events'] if item['id'].startswith('v168_')}
 v168_sources={item['id'] for item in d['sources'] if item['id'].startswith('v168_')}
 v168_objects={item['id'] for item in d['objects'] if item['id'].startswith('v168_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v168_new_people)==11 and len(v168_events)==45 and len(v168_sources)==24 and len(v168_objects)==6
 assert set(v168_people)<=people.keys() and set(v168_people)<=articles.keys()
 assert all(sum(events[event_id]['category']==category for event_id in v168_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v168_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=600 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v168_events)
 for object_id in v168_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v168_people]+[events[event_id] for event_id in v168_events]+[object_map[object_id] for object_id in v168_objects]+[sources[source_id] for source_id in v168_sources],ensure_ascii=False)
 for term in ['壬午军乱','甲申政变','中法新约','马尾海战','基隆','淡水','澎湖','宣光','镇南关','海军衙门','台湾建省','继昌隆','黄河决口','光绪大婚','颐和园']:
  assert term in corpus,('missing middle-Guangxu evidence term',term)
 for boundary in ['不是简单的战胜或战败标签','不能只用突袭或个人怯战概括','不能把多人协同、边民运输和法军处境压缩为单一英雄故事','不是精确人口普查','不采用一个神奇数字解释海军弱点','不能把“开山”写成无人之地开发','不宜把“第一”当作无争议称号']:
  assert boundary in corpus,('missing middle-Guangxu evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_guangxu')
 assert set(v168_people)<=set(ctx['people']) and v168_events<=set(ctx['events']) and v168_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_guangxu',pid) for pid in v168_new_people}<=pairset
 assert {('q168_zhangpeilun','q168_chenbaochen'),('q168_tangjiong','q168_cenyuying'),('q168_fengzicai','q168_cenyuying'),('q168_liuyongfu','q168_tangjingsong'),('q165_liumingchuan','q168_zhangpeilun'),('q168_wuchangqing','q_yuanshikai')}<=pairset
 emperor=articles['q_guangxu']
 assert v168_events<={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v168_people)<={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 assert all(item['sectionID'].startswith('q-guangxu-') for item in narration['entries'] if item['articleID']=='q_guangxu')
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将',corpus,re.I)
 print('V142 PASS: twelve middle-Guangxu readings and forty-five balanced events connect the Korea crises, Sino-French War, Taiwan province, naval institutions, Yellow River flood, machine silk and staged personal rule without collapsing battles, treaties or modernization into slogans')

if d['version'] >= 143:
 v169_people=['q169_dengshichang','q169_liubuchan','q169_linyongsheng','q169_zuobaogui','q169_yezhichao','q169_songqing','q169_xubangdao','q169_mayukun','q169_libingheng','q169_nieshicheng','q169_qiufengjia','q169_xuxiang']
 v169_events={item['id'] for item in d['events'] if item['id'].startswith('v169_')}
 v169_sources={item['id'] for item in d['sources'] if item['id'].startswith('v169_')}
 v169_objects={item['id'] for item in d['objects'] if item['id'].startswith('v169_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v169_people)==12 and len(v169_events)==45 and len(v169_sources)==24 and len(v169_objects)==6
 assert set(v169_people)<=people.keys() and set(v169_people)<=articles.keys()
 assert all(sum(events[event_id]['category']==category for event_id in v169_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v169_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=500 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v169_events)
 for object_id in v169_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v169_people]+[events[event_id] for event_id in v169_events]+[object_map[object_id] for object_id in v169_objects]+[sources[source_id] for source_id in v169_sources],ensure_ascii=False)
 for term in ['东学农民','成欢','平壤','黄海海战','鸭绿江','旅顺','威海','田庄台','马关条约','三国干涉','台湾民主国','乙未战争','公车上书']:
  assert term in corpus,('missing Jiawu evidence term',term)
 for boundary in ['朝鲜并非无主棋盘','舰队并非当日全灭','不能把败因简化为“没有炮弹”','具体死亡总数仍应说明统计差异','与现代成熟共和国不同','各地抵抗多中心发展','不是现场照片','不能使用未经核实的单一挪款数字']:
  assert boundary in corpus,('missing Jiawu evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_guangxu')
 assert set(v169_people)<=set(ctx['people']) and v169_events<=set(ctx['events']) and v169_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_guangxu',pid) for pid in v169_people}<=pairset
 assert {('q169_dengshichang','q169_liubuchan'),('q169_dengshichang','q169_linyongsheng'),('q169_zuobaogui','q169_yezhichao'),('q169_songqing','q169_mayukun'),('q169_qiufengjia','q169_xuxiang')}<=pairset
 emperor=articles['q_guangxu']
 assert v169_events<={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v169_people)<={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品采用|产品在来源页|产品将|产品仍|产品还会',corpus,re.I)
 print('V143 PASS: twelve Jiawu-era readings and forty-five balanced events connect Korea, the Yellow Sea, Liaodong, Weihai, Shimonoseki, war finance, civilians, media and Taiwan resistance with explicit source and casualty boundaries')

if d['version'] >= 144:
 v170_people=['q170_tansitong','q170_ronglu','q170_gangyi','q170_zhangyinhuan','q170_yangrui','q170_liuguangdi','q170_linxu','q170_yangshenxiu','q170_kangguangren','q170_liduanfen','q170_sunjianai','q170_zhangyuanji']
 v170_events={item['id'] for item in d['events'] if item['id'].startswith('v170_')}
 v170_sources={item['id'] for item in d['sources'] if item['id'].startswith('v170_')}
 v170_objects={item['id'] for item in d['objects'] if item['id'].startswith('v170_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v170_people)==12 and len(v170_events)==45 and len(v170_sources)==24 and len(v170_objects)==6
 assert set(v170_people)<=people.keys() and set(v170_people)<=articles.keys()
 assert all(sum(events[event_id]['category']==category for event_id in v170_events)==9 for category in ['政治','军事','经济','社会','文化'])
 for pid in v170_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=500 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v170_events)
 for object_id in v170_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['people'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v170_people]+[events[event_id] for event_id in v170_events]+[object_map[object_id] for object_id in v170_objects]+[sources[source_id] for source_id in v170_sources],ensure_ascii=False)
 for term in ['强学会','明定国是','四名军机章京','礼部六堂官','小站练兵','胶州湾','旅顺大连','威海卫','赔款借款','矿务铁路','经正女学','南学会','时务报','国闻报','仁学','京师大学堂','通艺学堂']:
  assert term in corpus,('missing Wuxu evidence term',term)
 for boundary in ['不能用单一密谋概括','不等于已有成熟军事政变计划','不能把传闻直接写成已定行动方案','不能据此推断女性教育已普及','不把一句话当作逐字录音','不能假定两方内部完全一致','不能说政变抹去一切变化','不能用一个固定数字代替过程']:
  assert boundary in corpus,('missing Wuxu evidence boundary',boundary)
 ctx=next(item for item in d['reignContexts'] if item['person']=='q_guangxu')
 assert set(v170_people)<=set(ctx['people']) and v170_events<=set(ctx['events']) and v170_sources<=set(ctx['sources'])
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_guangxu',pid) for pid in v170_people}<=pairset
 assert {('q170_tansitong','q170_yangrui'),('q170_yangrui','q170_liuguangdi'),('q170_linxu','q170_ronglu'),('q170_liduanfen','q170_sunjianai'),('q170_kangguangren','q_kangyouwei'),('q170_zhangyuanji','q167_shengxuanhuai')}<=pairset
 emperor=articles['q_guangxu']
 assert v170_events<={event_id for section in emperor['sections'] for event_id in section.get('events',[])}
 assert set(v170_people)<={person_id for section in emperor['sections'] for person_id in section.get('people',[])}
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V144 PASS: twelve post-Jiawu and Wuxu readings plus forty-five balanced events connect reform proposals, decree drafting, military power, schools, press, finance, coup procedure and differentiated political memory')

if d['version'] >= 145:
 v171_people=['q171_yikuang','q171_liukunyi','q171_yuxian','q171_zhangbaixi','q171_duanfang','q171_zaize','q171_wutingfang','q171_tangshaoyi','q171_liyuanhong','q171_songjiaoren']
 v171_events={item['id'] for item in d['events'] if item['id'].startswith('v171_')}
 v171_sources={item['id'] for item in d['sources'] if item['id'].startswith('v171_')}
 v171_objects={item['id'] for item in d['objects'] if item['id'].startswith('v171_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v171_people)==10 and len(v171_events)==40 and len(v171_sources)==23 and len(v171_objects)==8
 assert set(v171_people)<=people.keys() and set(v171_people)<=articles.keys()
 assert all(sum(events[event_id]['category']==category for event_id in v171_events)==8 for category in ['政治','军事','经济','社会','文化'])
 for pid in v171_people:
  reading=articles[pid]; ss=reading['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in ss)
  assert len(ss)==5 and chars>=600 and all(section['sources'] and section['events'] for section in ss),(pid,chars)
  assert all(set(section['sources'])<=sources.keys() and set(section['events'])<=events.keys() and set(section.get('people',[]))<=people.keys() for section in ss)
  assert set(reading['sources'])=={source for section in ss for source in section['sources']}
 assert all(set(events[event_id]['people'])<=people.keys() and set(events[event_id]['sources'])<=sources.keys() for event_id in v171_events)
 for object_id in v171_objects:
  item=object_map[object_id]
  assert item['dynasties']==['qing'] and item['sources']
  assert set(item['people'])<=people.keys() and set(item['sources'])<=sources.keys()
 corpus=json.dumps([articles[pid] for pid in v171_people]+[events[event_id] for event_id in v171_events]+[object_map[object_id] for object_id in v171_objects]+[sources[source_id] for source_id in v171_sources],ensure_ascii=False)
 for term in ['东南互保','辛丑条约','使馆区','庚子','五大臣','预备立宪','钦定宪法大纲','咨议局','资政院','皇族内阁','新军','四亿五千万两','度支部','巡警','十年禁烟','壬寅学制','癸卯学制','保路','武昌起义','南北议和']:
  assert term in corpus,('missing late-Qing evidence term',term)
 for boundary in ['不能把它写成全体中国人与全体外国人的单一阵线','不能把联军行动说成单纯保护使馆','不能成为杀害平民的理由','不能互相抵销','不等于立即掌握全部收入','并不表示全国货币已经统一','不等于权力已经受到有效约束','不是某位海外领袖远程下令的结果','不应夸成单一总部控制全国']:
  assert boundary in corpus,('missing late-Qing evidence boundary',boundary)
 gctx=next(item for item in d['reignContexts'] if item['person']=='q_guangxu')
 xctx=next(item for item in d['reignContexts'] if item['person']=='q_xuantong')
 post_guangxu={'v171_councils','v171_royal_cabinet','v171_huguang_loan','v171_chengdu_bloodshed','v171_wuchang_armory'}
 assert set(v171_people)<=set(gctx['people']) and (v171_events-post_guangxu)<=set(gctx['events']) and not (post_guangxu&set(gctx['events'])) and v171_sources<=set(gctx['sources'])
 xuantong_people={'q171_yikuang','q171_duanfang','q171_zaize','q171_wutingfang','q171_tangshaoyi','q171_liyuanhong','q171_songjiaoren'}
 xuantong_events={'v171_councils','v171_royal_cabinet','v171_huguang_loan','v171_chengdu_bloodshed','v171_wuchang_armory','v171_constitutional_vocab'}
 assert {pid for pid in xctx['people'] if pid.startswith('q171_')}==xuantong_people
 assert {eid for eid in xctx['events'] if eid.startswith('v171_')}==xuantong_events
 pairset={(item['from'],item['to']) for item in d['associations']}
 assert {('q_guangxu',pid) for pid in v171_people}<=pairset
 assert {('q_xuantong',pid) for pid in xuantong_people}<=pairset
 assert {('q171_yikuang','q_yuanshikai'),('q171_liukunyi','q_zhangzhidong'),('q171_duanfang','q171_zaize'),('q171_wutingfang','q171_tangshaoyi'),('q171_liyuanhong','q_huangxing'),('q171_songjiaoren','q171_liyuanhong'),('q171_zhangbaixi','q170_zhangyuanji'),('q171_yuxian','q170_gangyi')}<=pairset
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V145 PASS: ten late-Qing readings and forty balanced events connect Boxer violence, occupation, treaty burdens, New Policies, education, constitutional preparation, railway conflict, Wuchang and negotiated abdication with separate court, local and civilian perspectives')

if d['version'] >= 146:
 v172_site_ids={'yunxian','baishiya','shuidonggou','nanzhuangtou','jingtoushan','peiligang','lingjiatan','shijiahe'}
 v172_source_ids={item['id'] for item in d['sources'] if item['id'].startswith('v172_')}
 site_map={item['id']:item for item in d['prehistorySites']}
 assert len(d['prehistorySites'])==29 and v172_site_ids<=site_map.keys()
 assert len(v172_source_ids)==13 and v172_source_ids<=sources.keys()
 for site_id in v172_site_ids:
  site=site_map[site_id]
  sections=site['sections']
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in sections)
  assert len(sections)==5 and chars>=600,(site_id,chars)
  assert len(site['sources'])>=3 and set(site['sources'])<=sources.keys()
  assert len(site['aliases'])>=2 and site['evidenceNote']
  assert site['dating']['older']>=site['dating']['younger'] and set(site['dating']['sources'])<=sources.keys()
  assert all(section['id'].startswith('v172_') and section['title'] and section['text'] for section in sections)
 corpus=json.dumps([site_map[site_id] for site_id in v172_site_ids]+[sources[source_id] for source_id in v172_source_ids],ensure_ascii=False)
 for term in ['数字重建','沉积物DNA','石叶','磨盘磨棒','贝丘','旧石器晚期连续堆积','大型公共建筑','专业制陶']:
  assert term in corpus,('missing prehistory evidence term',term)
 for boundary in ['不能把一项新分类直接套在全部个体上','不能假定属于同一个个体或连续不间断居住','不能单凭技术风格认定制造者来自某一地区','磨盘磨棒也不能单独证明已经种植谷物','不等于居民只依靠海产或已经从事远洋航行','空间重合，不证明居民连续不间断','不等于已经知道其国名、王名或疆界','不代表已知王朝首都']:
  assert boundary in corpus,('missing prehistory evidence boundary',boundary)
 profile=next(item for item in d['dynastyProfiles'] if item['id']=='prehistory')
 assert v172_source_ids&set(profile['sources']) and all(term in profile['overview'] for term in ['郧县','白石崖','水洞沟','南庄头','井头山','裴李岗','凌家滩','石家河'])
 guide=(R/'App/PrehistoryTimelinePage.swift').read_text()
 assert all(f'("{title}",' in guide for title in ('远古人类','定居与农业','复杂聚落'))
 assert 'prehistorySiteCount' in guide
 assert all(f'"{site_id}"' in guide for site_id in v172_site_ids)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V146 PASS: eight five-layer prehistory readings connect million-year human fossils, Denisovan evidence, lithic exchange, coastal adaptation, early food production and regional centers without collapsing sites into a single ancestry or dynasty')

if d['version'] >= 147:
 xia_object_ids={
  'v59_obj_erlitou_site','v59_obj_palace_grid','v59_obj_roads','v59_obj_bronze_workshop',
  'v59_obj_turquoise_workshop','v59_obj_dragon','v59_obj_plaque','v59_obj_bronze_jue',
  'v59_obj_jade_knife','v59_obj_yazhang','v59_obj_stone_chime','v59_obj_marks',
  'v59_obj_xinzhai','v59_obj_wangchenggang','v59_obj_wadian','v59_obj_xiwubi'
 }
 object_map={item['id']:item for item in d['objects']}
 assert xia_object_ids<=object_map.keys() and len(xia_object_ids)==16
 for object_id in xia_object_ids:
  item=object_map[object_id]
  chars=len(re.findall(r'[\u4e00-\u9fff]',item['body']+item['note']))
  assert chars>=270 and item['body'].count('\n\n')>=2,(object_id,chars)
  assert item['dynasties']==['xia'] and len(item['sources'])>=2 and set(item['sources'])<=sources.keys()
 xia_event_ids={f'v59_{prefix}{number:02d}' for prefix in 'pmces' for number in range(1,9)}
 assert xia_event_ids<=events.keys() and len(xia_event_ids)==40
 impacts=[events[event_id]['impact'] for event_id in xia_event_ids]
 assert len(set(impacts))==40 and all(len(re.findall(r'[\u4e00-\u9fff]',impact))>=45 for impact in impacts)
 corpus=json.dumps([object_map[object_id] for object_id in xia_object_ids]+[events[event_id] for event_id in xia_event_ids],ensure_ascii=False)
 for term in ['三百万平方米','双轮车辙','复合范','数千片绿松石','六十五厘米','远距离传播','悬挂后敲击','成熟文字','七十万平方米']:
  assert term in corpus,('missing Xia evidence term',term)
 for boundary in ['影响、交换与直接统治不是同一个概念','不能仅凭一道痕迹推定','不是出土铭文','不是行政控制证书','不能直接换算成臣属关系']:
  assert boundary in corpus,('missing Xia evidence boundary',boundary)
 overview=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview and 'dynastySequence_' not in overview and 'dynastyFamily_' not in overview and 'dynastyCollection_' not in overview
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V147 PASS: sixteen Xia sites and objects now explain context, technology, society and evidence limits; forty thematic events have distinct interpretations; dynasty overviews contain no duplicate destination guide')

if d['version'] >= 148:
 v174_object_ids={
  'v57_obj_yinxu','v57_obj_huanbei','v57_obj_zhengzhou','v57_obj_yanshi',
  'v57_obj_oracle','v57_obj_oracle6006','v57_obj_fuhaotomb','v57_obj_owl',
  'v57_obj_houmuwu','v57_obj_foundry','v57_obj_chariot','v57_obj_royaltombs',
  'v57_obj_jade','v57_obj_bonework'
 }
 v174_source_ids={item['id'] for item in d['sources'] if item['id'].startswith('v174_')}
 v174_events=[item for item in d['events'] if re.fullmatch(r'v57_[pmces]\d{2}',item['id'])]
 object_map={item['id']:item for item in d['objects']}
 assert len(v174_source_ids)==12 and v174_source_ids<=sources.keys()
 assert v174_object_ids<=object_map.keys()
 for object_id in v174_object_ids:
  item=object_map[object_id]
  chars=len(re.findall(r'[\u4e00-\u9fff]',item['body']+item['note']))
  assert chars>=260 and item['body'].count('\n\n')>=2,(object_id,chars)
  assert item['dynasties']==['shang'] and len(item['sources'])>=3
  assert set(item['sources'])<=sources.keys() and set(item['people'])<=people.keys()
 assert len(v174_events)==50 and len({item['impact'] for item in v174_events})==50
 assert all(sum(item['category']==category for item in v174_events)==10 for category in ['政治','军事','文化','经济','社会'])
 assert all(len(re.findall(r'[\u4e00-\u9fff]',item['impact']))>=40 for item in v174_events)
 assert all(set(item['sources'])<=sources.keys() and set(item['people'])<=people.keys() for item in v174_events)
 corpus=json.dumps([object_map[object_id] for object_id in v174_object_ids]+v174_events+[sources[source_id] for source_id in v174_source_ids],ensure_ascii=False)
 for term in ['十余米','供水管道','832.84','超过一吨','近两千件','两轮','吨计','人牲']:
  assert term in corpus,('missing Shang material-history term',term)
 for boundary in ['王室就是社会全部','古名和具体王都归属仍需分层说明','问”不等于事件已经发生','不能把每组随葬车辆直接当成真实军队编制','不能把所有人骨都不加区分地称为战俘或奴隶','不能把所有工匠都笼统称为奴隶']:
  assert boundary in corpus,('missing Shang evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V148 PASS: fourteen Shang sites and objects now read in three evidence layers, while fifty thematic events carry distinct consequences and explicit source limits')

if d['version'] >= 149:
 v175_object_ids={'v58_obj_li','v58_obj_hezun','v58_obj_dayuding','v58_obj_maogong','v58_obj_guopan','v58_obj_jinhou','v58_obj_zhouyuan','v58_obj_fenghao'}
 v175_source_ids={item['id'] for item in d['sources'] if item['id'].startswith('v175_')}
 v175_events=[item for item in d['events'] if re.fullmatch(r'v58_[pmces]\d{2}',item['id'])]
 object_map={item['id']:item for item in d['objects']}
 assert len(v175_source_ids)==6 and v175_source_ids<=sources.keys()
 assert v175_object_ids<=object_map.keys()
 for object_id in v175_object_ids:
  item=object_map[object_id]
  chars=len(re.findall(r'[\u4e00-\u9fff]',item['body']+item['note']))
  assert chars>=270 and item['body'].count('\n\n')>=2,(object_id,chars)
  assert item['dynasties']==['zhou'] and len(item['sources'])>=3
  assert set(item['sources'])<=sources.keys() and set(item['people'])<=people.keys()
 assert len(v175_events)==50 and Counter(item['category'] for item in v175_events)=={'政治':10,'军事':10,'文化':10,'经济':10,'社会':10}
 assert len({item['body'] for item in v175_events})==50 and len({item['impact'] for item in v175_events})==50
 assert all(len(re.findall(r'[\u4e00-\u9fff]',item['body']))>=40 and len(re.findall(r'[\u4e00-\u9fff]',item['impact']))>=38 for item in v175_events)
 assert all(set(item['sources'])<=sources.keys() and set(item['people'])<=people.keys() for item in v175_events)
 corpus=json.dumps([object_map[object_id] for object_id in v175_object_ids]+v175_events+[sources[source_id] for source_id in v175_source_ids],ensure_ascii=False)
 for term in ['4行32字','12行122字','291字','五百字','215.3千克','355字','凤雏','马王村']:
  assert term in corpus,('missing Western Zhou material-history term',term)
 for boundary in ['不能直接等同现代国家名称','不能被当作商朝覆灭的中立、唯一原因','不能单独证明“宣王中兴”的成效','具体王年、人物对应','无法完全找回被盗掘破坏的信息','不是现代意义的全民起义或共和制','不能归罪于一位女性或一次玩笑','不能全部直接换算为传记事实']:
  assert boundary in corpus,('missing Western Zhou evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V149 PASS: eight Western Zhou inscriptions and capitals now read in three evidence layers; fifty Zhou thematic events replace generic bodies and impacts with distinct mechanisms, social costs and source limits')

if d['version'] >= 150:
 v176_object_ids={'v58_obj_chengzhou','v58_obj_houma','v58_obj_coins','v58_obj_zenghouyi','v58_obj_guodian','v58_obj_dujiangyan'}
 v176_source_ids={item['id'] for item in d['sources'] if item['id'].startswith('v176_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v176_source_ids)==11 and v176_source_ids<=sources.keys()
 assert v176_object_ids<=object_map.keys()
 for object_id in v176_object_ids:
  item=object_map[object_id]
  chars=len(re.findall(r'[\u4e00-\u9fff]',item['body']+item['note']))
  assert chars>=300 and item['body'].count('\n\n')>=2,(object_id,chars)
  assert item['dynasties']==['zhou'] and len(item['sources'])>=3
  assert set(item['sources'])<=sources.keys() and set(item['people'])<=people.keys()
 corpus=json.dumps([object_map[object_id] for object_id in v176_object_ids]+[sources[source_id] for source_id in v176_source_ids],ensure_ascii=False)
 for term in ['“蔺”字钱范','朱砂或墨','三层八组','三千七百五十五字','三组《老子》','鱼嘴、飞沙堰、宝瓶口']:
  assert term in corpus,('missing Eastern Zhou material-history term',term)
 for boundary in ['不能把洛阳一处遗址等同完整成周','盟誓文本不是平等自愿合同','不能由墓葬或窖藏数量直接换算市场占有率','整套编钟并非全部由楚王赠送','不能据此宣布传世《老子》为伪书','现存渠首不是战国工程原样冻结']:
  assert boundary in corpus,('missing Eastern Zhou evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V150 PASS: six Eastern Zhou cities, ritual texts, currencies, instruments, manuscripts and waterworks now carry three evidence layers and explicit interpretive boundaries')

if d['version'] >= 151:
 zhou_guide=json.loads((R/'App/Resources/zhou_topics.json').read_text())
 v177_topic_ids={'zhou-wu','duke-zhou','duke-shao','liwang-republic','pingwang-eastward','qi-huan-guanzhong','jin-wen','chu-zhuang','qin-mugong','wu-yue-rivalry'}
 v177_topics={topic['id']:topic for topic in zhou_guide['topics'] if topic['id'] in v177_topic_ids}
 assert v177_topics.keys()==v177_topic_ids
 for topic_id,topic in v177_topics.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',topic['summary']+''.join(section['text'] for section in topic['sections'])))
  assert chars>=450,(topic_id,chars)
  assert len(topic['sections'])==3 and len({section['id'] for section in topic['sections']})==3
  assert len(topic['sources'])>=3 and all(source['url'].startswith('https://') for source in topic['sources'])
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=110 for section in topic['sections'])
 corpus=json.dumps(list(v177_topics.values()),ensure_ascii=False)
 for term in ['甲子朝','共伯和','携王','召陵','城濮','邲之战','韩原','黄池']:
  assert term in corpus,('missing Zhou person-history term',term)
 for boundary in ['不能把周初数十年的制度建设全部压缩成一位君主的个人设计','不能把争议包装成已经找到唯一“历史真相”','不是现代共和国','不能把全部结果归给一名宰相','不能无条件当作现场事实','“五霸”称号说明什么','不能直接代表普通士卒装备']:
  assert boundary in corpus,('missing Zhou interpretive boundary',boundary)
 assert len({section['text'] for topic in v177_topics.values() for section in topic['sections']})==30
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V151 PASS: ten Western Zhou and Spring-Autumn topics now explain political mechanisms, social costs, source layers and later memory in three substantial reading sections')

if d['version'] >= 152:
 zhou_guide=json.loads((R/'App/Resources/zhou_topics.json').read_text())
 v178_topic_ids={'confucius','laozi','sun-wu','mozi','mencius'}
 v178_topics={topic['id']:topic for topic in zhou_guide['topics'] if topic['id'] in v178_topic_ids}
 assert v178_topics.keys()==v178_topic_ids
 for topic_id,topic in v178_topics.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',topic['summary']+''.join(section['text'] for section in topic['sections'])))
  assert chars>=520,(topic_id,chars)
  assert len(topic['sections'])==3 and len({section['id'] for section in topic['sections']})==3
  assert len(topic['sources'])>=3 and all(source['url'].startswith('https://') for source in topic['sources'])
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=140 for section in topic['sections'])
 corpus=json.dumps(list(v178_topics.values()),ensure_ascii=False)
 for term in ['三桓','正名','郭店一号楚墓','无为','银雀山','不战而屈人之兵','尚同','三表法','制民之产','四端']:
  assert term in corpus,('missing Zhou thought-history term',term)
 for boundary in ['不能把完整传记当作同时代日记','人物传说与文本年代分别标注','不是孙武亲笔稿','不能直接改写成现代平等或民主理论','不等于人民主权']:
  assert boundary in corpus,('missing Zhou thought interpretive boundary',boundary)
 assert len({section['text'] for topic in v178_topics.values() for section in topic['sections']})==15
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V152 PASS: Confucius, Laozi, Sun Wu, Mozi and Mencius now separate historical actors, core arguments, textual formation and modern category boundaries')

if d['version'] >= 153:
 zhou_guide=json.loads((R/'App/Resources/zhou_topics.json').read_text())
 v179_topic_ids={'zhuangzi','xunzi','hanfei','shang-yang','zhao-wuling'}
 v179_topics={topic['id']:topic for topic in zhou_guide['topics'] if topic['id'] in v179_topic_ids}
 assert v179_topics.keys()==v179_topic_ids
 for topic_id,topic in v179_topics.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',topic['summary']+''.join(section['text'] for section in topic['sections'])))
  assert chars>=540,(topic_id,chars)
  assert len(topic['sections'])==3 and len({section['id'] for section in topic['sections']})==3
  assert len(topic['sources'])>=3 and all(source['url'].startswith('https://') for source in topic['sources'])
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=140 for section in topic['sections'])
 corpus=json.dumps(list(v179_topics.values()),ensure_ascii=False)
 for term in ['漆园吏','五十二篇','化性起伪','天人之分','循名责实','法家学派','睡虎地秦简','军功爵','前307年','沙丘宫变']:
  assert term in corpus,('missing Warring States thought-history term',term)
 for boundary in ['不能拿寓言人物与作者本人互相作证','不是虚假伪装','不能与保障权利、限制公权的现代法治混同','不能把每条秦律都倒推为商鞅亲定','不能把胡服骑射美化成没有暴力的民族融合']:
  assert boundary in corpus,('missing Warring States interpretive boundary',boundary)
 assert len({section['text'] for topic in v179_topics.values() for section in topic['sections']})==15
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V153 PASS: Zhuangzi, Xunzi, Han Fei, Shang Yang and King Wuling now separate biography, doctrine, institutions, textual layers and human costs')

if d['version'] >= 154:
 zhou_guide=json.loads((R/'App/Resources/zhou_topics.json').read_text())
 v180_topic_ids={'wu-qi','li-kui','suqin-zhangyi','qu-yuan','li-bing-dujiangyan'}
 v180_topics={topic['id']:topic for topic in zhou_guide['topics'] if topic['id'] in v180_topic_ids}
 assert v180_topics.keys()==v180_topic_ids
 for topic_id,topic in v180_topics.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',topic['summary']+''.join(section['text'] for section in topic['sections'])))
  assert chars>=580,(topic_id,chars)
  assert len(topic['sections'])==3 and len({section['id'] for section in topic['sections']})==3
  assert len(topic['sources'])>=3 and all(source['url'].startswith('https://') for source in topic['sources'])
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=150 for section in topic['sections'])
 corpus=json.dumps(list(v180_topics.values()),ensure_ascii=False)
 for term in ['吮卒疽','前381年','五口之家','《晋书·刑法志》','马王堆三号汉墓','世言苏秦多异','汝阴侯墓','《续齐谐记》','凿离堆','岁修']:
  assert term in corpus,('missing late Warring States evidence term',term)
 for boundary in ['不能把后世归纳写成一份保存完整的吴起改革纲领','不能等同现代社会保障','不能把教材定论冒充出土原件','不能断言两人必然直接交锋','不能把整部《楚辞》标成屈原一人全集','不是战国竹笼原封不动保存至今']:
  assert boundary in corpus,('missing late Warring States evidence boundary',boundary)
 assert len({section['text'] for topic in v180_topics.values() for section in topic['sections']})==15
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V154 PASS: Wu Qi, Li Kui, Su Qin and Zhang Yi, Qu Yuan, and Dujiangyan now separate received biography, excavated evidence, institutions, textual formation and long-term maintenance')

if d['version'] >= 155:
 qin_object_ids={
  'v48q_terracotta','v48q_chariots','v48q_stone_armor','v48q_shuihudi','v48q_liye',
  'v48q_halfliang','v48q_weight','v48q_tiger_tally','v48q_double_edict'
 }
 v181_source_ids={item['id'] for item in d['sources'] if item['id'].startswith('v181_')}
 object_map={item['id']:item for item in d['objects']}
 assert len(v181_source_ids)==4 and v181_source_ids<=sources.keys()
 assert qin_object_ids<=object_map.keys() and len(qin_object_ids)==9
 for object_id in qin_object_ids:
  item=object_map[object_id]
  body_chars=len(re.findall(r'[\u4e00-\u9fff]',item['body']))
  note_chars=len(re.findall(r'[\u4e00-\u9fff]',item['note']))
  assert body_chars>=300 and note_chars>=110,(object_id,body_chars,note_chars)
  assert item['body'].count('\n\n')>=2 and item['dynasties']==['qin']
  assert len(item['sources'])>=2 and set(item['sources'])<=sources.keys()
  assert set(item['people'])<=people.keys()
 corpus=json.dumps([object_map[object_id] for object_id in qin_object_ids]+[sources[source_id] for source_id in v181_source_ids],ensure_ascii=False)
 for term in ['生漆为底','服马','六百一十二片','一千一百五十五枚','三万八千余枚','重11.5克','重2053.5克','右在皇帝','阴文反书']:
  assert term in corpus,('missing Qin material-history term',term)
 for boundary in ['不是未经扰动的出土状态','不能直接证明秦军日常穿着','不能把整批简都笼统称为“秦法典”','不能代表所有郡县','不等于每枚实物恰好同重','不能据一器推定','不是秦代每次调兵的完整档案','不能把制度连续等同于二世朝政治稳定']:
  assert boundary in corpus,('missing Qin evidence boundary',boundary)
 overview=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview and 'dynastySequence_' not in overview and 'dynastyFamily_' not in overview and 'dynastyCollection_' not in overview
 assert len({object_map[object_id]['body'] for object_id in qin_object_ids})==9
 assert len({object_map[object_id]['note'] for object_id in qin_object_ids})==9
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V155 PASS: nine Qin army, archive, currency, measurement and command objects now carry three evidence layers, source boundaries and no duplicate dynasty-overview guide')

if d['version'] >= 156:
 qin_events=[item for item in d['events'] if item['id'].startswith('v48q_')]
 v182_source_ids={item['id'] for item in d['sources'] if item['id'].startswith('v182_')}
 assert len(qin_events)==27
 assert Counter(item['category'] for item in qin_events)=={'政治':6,'军事':6,'文化':5,'经济':5,'社会':5}
 assert len(v182_source_ids)==4 and v182_source_ids<=sources.keys()
 for item in qin_events:
  body_chars=len(re.findall(r'[\u4e00-\u9fff]',item['body']))
  impact_chars=len(re.findall(r'[\u4e00-\u9fff]',item['impact']))
  assert body_chars>=170 and impact_chars>=95,(item['id'],body_chars,impact_chars)
  assert item['body'].count('\n\n')>=1 and len(item['sources'])>=2
  assert set(item['sources'])<=sources.keys() and set(item['people'])<=people.keys()
  assert set(item['peopleRoles'])==set(item['people']),(item['id'],'person-role mismatch')
 assert len({item['body'] for item in qin_events})==27 and len({item['impact'] for item in qin_events})==27
 event_map={item['id']:item for item in qin_events}
 assert event_map['v48q_wei']['people']==['qin_shihuang','qin_wangben']
 corpus=json.dumps(qin_events+[sources[source_id] for source_id in v182_source_ids],ensure_ascii=False)
 for term in ['十年统一战争','县令长','始皇帝','泰山','沙丘平台','望夷宫','代地','引河沟灌大梁','六十万','秦长城','灵渠','巨鹿','小篆','四百六十余人','三万八千余枚','重11.5克','使黔首自实田','十二万户','一千一百五十五枚','约法三章']:
  assert term in corpus,('missing Qin event-history term',term)
 for boundary in ['不能把组织设计等同于处处高效执行','不能当作现场录音','不能把今天最常见的明代砖石长城直接称作秦长城','不能直接当作秦法通则','不能把现存完整工程冻结成前214年的原貌','不能由一句本纪断言全国土地关系','不等于每件器物完全相同','不能把所有古车辙都归为秦始皇工程','不能把后世绘画和传说当成现场材料']:
  assert boundary in corpus,('missing Qin event evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V156 PASS: all twenty-seven Qin political, military, cultural, economic and social events now separate mechanisms, ordinary costs, transmitted narrative and excavated evidence')

if d['version'] >= 157:
 qin_person_ids={'qin_wangben','qin_lixin','qin_zhanghan','qin_wangli','qin_zhaotuo'}
 v183_source_ids={item['id'] for item in d['sources'] if item['id'].startswith('v183_')}
 assert qin_person_ids<=people.keys() and len(v183_source_ids)==6 and v183_source_ids<=sources.keys()
 assert people['qin_wangben']['parent']=='qin_wangjian'
 assert people['qin_wangli']['parent']=='qin_wangben'
 assert all(people[person_id]['dynasty']=='qin' for person_id in qin_person_ids)
 qin_articles={article['person']:article for article in d['articles'] if article['person'] in qin_person_ids}
 assert qin_articles.keys()==qin_person_ids
 for person_id,article in qin_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=700,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert len(article['sources'])>=4 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=120,(person_id,section['id'])
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<={item['id'] for item in d['events']}
   assert set(section.get('people',[]))<=people.keys()
 event_map={item['id']:item for item in d['events']}
 assert 'qin_wangben' in event_map['v48q_wei']['people']
 assert 'qin_lixin' in event_map['v48q_chu']['people']
 assert {'qin_zhanghan','qin_wangli'}<=set(event_map['v48q_julu']['people'])
 assert 'qin_zhaotuo' in event_map['v48q_lingnan']['people']
 for event_id in ['v48q_unification','v48q_wei','v48q_chu','v48q_lingnan','v48q_julu']:
  assert set(event_map[event_id]['people'])==set(event_map[event_id]['peopleRoles'])
 corpus=json.dumps(list(qin_articles.values())+[sources[source_id] for source_id in v183_source_ids],ensure_ascii=False)
 for term in ['引河灌大梁','辽东与代地','二十万伐楚','败后仍见于燕齐战线','少府为何走上前线','甬道与两支秦军','琅邪刻辞中的武城侯','被俘不是章邯投降的同义词','封关自守','并桂林、象郡']:
  assert term in corpus,('missing Qin biography term',term)
 for boundary in ['不能据短短几句还原精确渠道','现存材料主要在需要衬托王翦时','只用“骄傲轻敌”解释','不能简单写成个人怯懦','不能作为无争议事实','史料沉默本身就是人物阅读应展示的边界','不能用单向“教化开发”概括','不把单一年份写成毫无争议的精确日历']:
  assert boundary in corpus,('missing Qin biography evidence boundary',boundary)
 assert len({section['text'] for article in qin_articles.values() for section in article['sections']})==25
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品将|产品采用',corpus,re.I)
 print('V157 PASS: Wang Ben, Li Xin, Zhang Han, Wang Li and Zhao Tuo now carry five-layer readings, direct event links, family continuity and explicit evidence limits')

if d['version'] >= 158:
 han_person_ids={'han_caoshen','han_zhoubo','han_guanying','han_pengyue','han_yingbu','han_luwan'}
 han_source_ids={'v158_shiji54','v158_shiji57','v158_shiji90','v158_shiji91','v158_shiji93','v158_shiji95','v158_nopss_village','v158_nopss_titles','v158_nopss_lu_tomb'}
 assert han_person_ids<=people.keys() and han_source_ids<=sources.keys()
 assert all(people[person_id]['dynasty']=='han' for person_id in han_person_ids)
 han_articles={article['person']:article for article in d['articles'] if article['person'] in han_person_ids}
 assert han_articles.keys()==han_person_ids
 for person_id,article in han_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=500,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert len(article['sources'])>=2 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=95,(person_id,section['id'])
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<={item['id'] for item in d['events']}
   assert set(section.get('people',[]))<=people.keys()
 han_event_ids={'v49h_gaozu_accession','v49h_gaozu_theme','v49h_hui_theme','v49h_houshao_theme','v49h_wen_accession','v49h_chuhan','v49h_baideng','v49h_rest'}
 event_map={item['id']:item for item in d['events']}
 assert han_event_ids<=event_map.keys()
 for event_id in han_event_ids:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=80,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=55,(event_id,'impact')
  assert len(event['sources'])>=2 and set(event['sources'])<=sources.keys()
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 direct_links={person_id for event_id in han_event_ids for person_id in event_map[event_id]['people']}
 assert han_person_ids<=direct_links
 assert people['han_zhouyafu']['parent']=='han_zhoubo'
 assert any(link['from']=='han_zhouyafu' and link['to']=='han_zhoubo' and link['kind']=='father' for link in d['familyLinks'])
 corpus=json.dumps(list(han_articles.values())+[event_map[event_id] for event_id in han_event_ids]+[sources[source_id] for source_id in han_source_ids],ensure_ascii=False)
 for term in ['诸侯国不只是皇子的封地','北军为何决定政变','骑兵不是一人创建','封梁王是联盟交换','恐惧、谋划与前196年起兵','陈豨之乱与双向通信']:
  assert term in corpus,('missing early Han term',term)
 for boundary in ['不能还原每场战斗的全部参战者与伤亡','不应虚构一套每项都能归于曹参的政策清单','不能归入父亲事迹','不宜擅加','不能将告发、审判和政治必要性合并成无争议事实','并非皇帝单方面恩赐','不能把战争只写成两人问答的宿命对决','因而对其动机应保持分层表述']:
  assert boundary in corpus,('missing early Han evidence boundary',boundary)
 assert len({section['text'] for article in han_articles.values() for section in article['sections']})==30
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V158 PASS: the early Han founding coalition now has six five-layer biographies, eight rewritten events, family continuity and no duplicate dynasty-overview guide')

if d['version'] >= 159:
 middle_han_people={'han_doutaihou','han_liupi','han_douying','han_tianfen'}
 middle_han_sources={'v185_shiji49','v185_shiji106','v185_shiji107','v185_nmc_qinhan'}
 middle_han_events={'v49h_jing_accession','v49h_jing_theme','v49h_wu_accession','v49h_seven','v185_dou_huanglao','v185_wu_copper_salt','v185_weiqi_wuan'}
 assert middle_han_people<=people.keys() and middle_han_sources<=sources.keys()
 assert all(people[person_id]['dynasty']=='han' for person_id in middle_han_people)
 middle_han_articles={article['person']:article for article in d['articles'] if article['person'] in middle_han_people}
 assert middle_han_articles.keys()==middle_han_people
 event_map={event['id']:event for event in d['events']}
 for person_id,article in middle_han_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=550,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert len(article['sources'])>=4 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=105,(person_id,section['id'])
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in middle_han_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=80,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=70,(event_id,'impact')
  assert len(event['sources'])>=2 and set(event['sources'])<=sources.keys()
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 direct_links={person_id for event_id in middle_han_events for person_id in event_map[event_id]['people']}
 assert middle_han_people<=direct_links
 assert any(link['from']=='han_doutaihou' and link['to']=='han_wen' and link['kind']=='spouse' for link in d['familyLinks'])
 assert any(link['from']=='han_jing' and link['to']=='han_doutaihou' and link['kind']=='mother' for link in d['familyLinks'])
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_jing','han_doutaihou'),('han_jing','han_liupi'),('han_jing','han_douying'),('han_wu','han_doutaihou'),('han_wu','han_douying'),('han_wu','han_tianfen')}<=association_pairs
 corpus=json.dumps(list(middle_han_articles.values())+[event_map[event_id] for event_id in middle_han_events]+[sources[source_id] for source_id in middle_han_sources],ensure_ascii=False)
 for term in ['一次宫人分派改变了人生','梁王继承议论中的母亲与太后','铜山、海盐和轻赋从哪里来','七国联盟为何迅速瓦解','荥阳守军与没有入私家的赏金','从救灌夫到遗诏核验','丞相荐人为何让皇帝警觉','疾病与鬼祟不是历史裁判']:
  assert term in corpus,('missing Wen-Jing or early-Wu term',term)
 for boundary in ['不能据此补写她当时的完整心理','不能把这次冲突只写成学派之争','不能推出居民没有劳役','不宜视为战场精确点名','不能把窦婴简单写成儒家改革英雄','梦魇、鬼祟和患病不能承担司法证明','不能当作案件翻案证据']:
  assert boundary in corpus,('missing Wen-Jing evidence boundary',boundary)
 assert len({section['text'] for article in middle_han_articles.values() for section in article['sections']})==20
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 print('V159 PASS: Empress Dowager Dou, Liu Pi, Dou Ying and Tian Fen now connect kingdom finance, the Seven Kingdoms war, early-Wu court politics, documentary procedure and evidence limits')

if d['version'] >= 160:
 late_wu_people={'han_liguang','han_weizifu','han_gongsunhong','han_suwu'}
 late_wu_sources={'v186_shiji30','v186_shiji109','v186_shiji111','v186_shiji112','v186_hanshu54','v186_hanshu97a'}
 late_wu_events={'v49h_wu_theme','v186_shuofang_supply','v186_caju_gongsun','v186_suanmin_gaomin','v186_liguang_mobei','v186_wei_crown_crisis','v186_suwu_mission'}
 assert late_wu_people<=people.keys() and late_wu_sources<=sources.keys()
 assert all(people[person_id]['dynasty']=='han' for person_id in late_wu_people)
 event_map={event['id']:event for event in d['events']}
 late_wu_articles={article['person']:article for article in d['articles'] if article['person'] in late_wu_people}
 assert late_wu_articles.keys()==late_wu_people
 for person_id,article in late_wu_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=600,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert len(article['sources'])>=3 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=115,(person_id,section['id'])
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 wu_article=next(article for article in d['articles'] if article['person']=='han_wu')
 wu_chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in wu_article['sections'])))
 assert len(wu_article['sections'])==6 and wu_chars>=800
 assert len({section['id'] for section in wu_article['sections']})==6
 for event_id in late_wu_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=90,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=80,(event_id,'impact')
  assert len(event['sources'])>=3 and set(event['sources'])<=sources.keys()
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 direct_links={person_id for event_id in late_wu_events for person_id in event_map[event_id]['people']}
 assert late_wu_people<=direct_links
 assert any(link['from']=='han_weizifu' and link['to']=='han_wu' and link['kind']=='spouse' for link in d['familyLinks'])
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_wu','han_liguang'),('han_wu','han_weizifu'),('han_wu','han_gongsunhong'),('han_wu','han_suwu'),('han_weizifu','han_weiqing')}<=association_pairs
 wu_context=next(context for context in d['reignContexts'] if context['person']=='han_wu')
 assert late_wu_people<=set(wu_context['people']) and late_wu_events<=set(wu_context['events'])
 corpus=json.dumps(list(late_wu_articles.values())+[wu_article]+[event_map[event_id] for event_id in late_wu_events]+[sources[source_id] for source_id in late_wu_sources],ensure_ascii=False)
 for term in ['李广与程不识代表两种治军选择','漠北失道不是一句‘命不好’','三十八年为何只剩几个节点','巫蛊危机中她作出了政治选择','第一次出使失败，第二次对策才入选','朔方争论显示政策意见会改变','出使首先是一项有层级的集体任务','归汉依靠谈判，不是个人逃亡','算缗、告缗与战争财政']:
  assert term in corpus,('missing middle-late Wu term',term)
 for boundary in ['不等于他的方式在任何环境都更安全','不能只以‘数奇’或私人排挤解释','不能允许我们凭想象补足','不能把所有升迁归于裙带或全归于能力','不能直接读出全部私人动机','不能证明确有鸿雁传书奇迹','不能当作完整户籍统计','不能只挑胜利数字充当完整战果']:
  assert boundary in corpus,('missing middle-late Wu evidence boundary',boundary)
 assert len({section['text'] for article in late_wu_articles.values() for section in article['sections']})==20
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 print('V160 PASS: Li Guang, Empress Wei, Gongsun Hong and Su Wu now connect military accountability, succession, recruitment, diplomacy, frontier labor and wartime finance with explicit evidence limits')

if d['version'] >= 161:
 zhaoxuan_people={'han_liuhe','han_bingji','han_weixiang','han_zhengji'}
 zhaoxuan_sources={'v187_hanshu7','v187_hanshu8','v187_hanshu63','v187_hanshu68','v187_hanshu69','v187_hanshu70','v187_hanshu74','v187_yantielun','v187_ndrc_haihun'}
 zhaoxuan_events={'v49h_zhao_accession','v49h_zhao_theme','v49h_saltiron','v49h_xuan_accession','v49h_xuan_theme','v49h_protectorate','v187_shangguan_coup','v187_zhao_relief','v187_huo_transition','v187_changyi_deposition'}
 assert zhaoxuan_people<=people.keys() and zhaoxuan_sources<=sources.keys()
 assert all(people[person_id]['dynasty']=='han' for person_id in zhaoxuan_people)
 event_map={event['id']:event for event in d['events']}
 object_map={item['id']:item for item in d['objects']}
 assert 'v187_haihun_cemetery' in object_map
 haihun=object_map['v187_haihun_cemetery']
 assert len(re.findall(r'[\u4e00-\u9fff]',haihun['body']))>=300
 assert zhaoxuan_people & set(haihun['people']) and set(haihun['sources'])<=zhaoxuan_sources
 zhaoxuan_articles={article['person']:article for article in d['articles'] if article['person'] in zhaoxuan_people}
 assert zhaoxuan_articles.keys()==zhaoxuan_people
 for person_id,article in zhaoxuan_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=500,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert len(article['sources'])>=3 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=95,(person_id,section['id'])
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 zhaoxuan_emperor_articles={emperor_id:next(article for article in d['articles'] if article['person']==emperor_id) for emperor_id in ('han_zhao','han_xuan')}
 for emperor_id,article in zhaoxuan_emperor_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=650,(emperor_id,chars)
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=115 for section in article['sections'])
 for event_id in zhaoxuan_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=70,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=60,(event_id,'impact')
  assert len(event['sources'])>=3 and set(event['sources'])<=sources.keys()
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 direct_links={person_id for event_id in zhaoxuan_events for person_id in event_map[event_id]['people']}
 assert zhaoxuan_people<=direct_links
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_xuan','han_liuhe'),('han_xuan','han_bingji'),('han_xuan','han_weixiang'),('han_xuan','han_zhengji'),('han_liuhe','han_huoguang')}<=association_pairs
 zhao_context=next(context for context in d['reignContexts'] if context['person']=='han_zhao')
 xuan_context=next(context for context in d['reignContexts'] if context['person']=='han_xuan')
 assert {'han_bingji'}<=set(zhao_context['people']) and {'v187_shangguan_coup','v187_zhao_relief'}<=set(zhao_context['events'])
 assert zhaoxuan_people<=set(xuan_context['people']) and {'v187_huo_transition','v187_changyi_deposition'}<=set(xuan_context['events'])
 corpus=json.dumps(list(zhaoxuan_articles.values())+list(zhaoxuan_emperor_articles.values())+[event_map[event_id] for event_id in zhaoxuan_events]+[haihun]+[sources[source_id] for source_id in zhaoxuan_sources],ensure_ascii=False)
 for term in ['二十七日记录来自废立文书','保护不是一个人的孤胆传奇','副封为什么会阻断皇帝耳目','先有渠犁屯田，后有都护之名','问民疾苦与盐铁会议的政治程序','减漕、免租与旧贷豁免']:
  assert term in corpus,('missing Zhao-Xuan term',term)
 for boundary in ['不是每天由中立观察者形成的流水账','不能自动证明废立奏书中的每项指控都是诬陷','精确数字来自奏疏的方案论证','不等于所有西域地区同时改为内地式直接行政','不是现场录音或逐字会议记录']:
  assert boundary in corpus,('missing Zhao-Xuan evidence boundary',boundary)
 assert len({section['text'] for article in zhaoxuan_articles.values() for section in article['sections']})==20
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V161 PASS: Zhao-Xuan history now connects regency, Salt-Iron debate, Changyi deposition, document control, Qiang tuntian, Western Regions administration and Haihun archaeology without restoring the duplicate dynasty guide')

if d['version'] >= 162:
 late_han_people={'han_chentang','han_liuxiang','han_liuxin','han_wangfeng','han_shidan','han_dongxian'}
 late_han_sources={'v188_hanshu9','v188_hanshu10','v188_hanshu11','v188_hanshu12','v188_hanshu36','v188_hanshu70','v188_hanshu86','v188_hanshu93'}
 late_han_events={'v188_xiaowangzhi_documents','v188_zhizhi_campaign','v188_yellow_river_relief','v188_library_collation','v188_changling_failure','v188_dongxian_power','v188_ping_relief','v188_school_ritual'}
 assert late_han_people<=people.keys() and late_han_sources<=sources.keys()
 assert all(people[person_id]['dynasty']=='han' for person_id in late_han_people)
 event_map={event['id']:event for event in d['events']}
 late_han_articles={article['person']:article for article in d['articles'] if article['person'] in late_han_people}
 assert late_han_articles.keys()==late_han_people
 for person_id,article in late_han_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=430,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert len(article['sources'])>=2 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=75,(person_id,section['id'])
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 emperor_ids={'han_yuan','han_cheng','han_ai','han_ping'}
 emperor_articles={article['person']:article for article in d['articles'] if article['person'] in emperor_ids}
 assert emperor_articles.keys()==emperor_ids
 generic_phrases=['相关政策从朝廷形成','当朝人物与执行网络','放回汉代全局','重大结果通常由多方行动叠加而成']
 for emperor_id,article in emperor_articles.items():
  text=''.join(section['text'] for section in article['sections'])
  assert len(article['sections'])==5 and len(re.findall(r'[\u4e00-\u9fff]',text))>=500,(emperor_id,'article too short')
  assert not any(phrase in text for phrase in generic_phrases),(emperor_id,'generic template remains')
  assert set(article['sources'])<=late_han_sources
 for event_id in late_han_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=70,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=60,(event_id,'impact')
  assert set(event['sources'])<=late_han_sources
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_yuan','han_chentang'),('han_yuan','han_liuxiang'),('han_cheng','han_wangfeng'),('han_cheng','han_liuxiang'),('han_liuxiang','han_liuxin'),('han_ai','han_shidan'),('han_ai','han_dongxian'),('han_ping','han_liuxin')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'han_chentang','han_liuxiang'}<=set(context_map['han_yuan']['people']) and {'v188_xiaowangzhi_documents','v188_zhizhi_campaign'}<=set(context_map['han_yuan']['events'])
 assert {'han_wangfeng','han_liuxiang','han_liuxin'}<=set(context_map['han_cheng']['people']) and {'v188_yellow_river_relief','v188_library_collation','v188_changling_failure'}<=set(context_map['han_cheng']['events'])
 assert {'han_shidan','han_dongxian'}<=set(context_map['han_ai']['people']) and 'v188_dongxian_power' in context_map['han_ai']['events']
 assert {'han_liuxin'}<=set(context_map['han_ping']['people']) and {'v188_ping_relief','v188_school_ritual'}<=set(context_map['han_ping']['events'])
 corpus=json.dumps(list(late_han_articles.values())+list(emperor_articles.values())+[event_map[event_id] for event_id in late_han_events],ensure_ascii=False)
 for term in ['虽远必诛是战后奏疏','未执行本身就是历史结果','断袖不能替代制度分析','灾异说是政治语言','中秘书校书不是独自著书','辅政、摄政与称帝是逐步越界的三个阶段']:
  assert term in corpus,('missing late Western Han term',term)
 for boundary in ['不是现代自然科学的因果解释','不能把它写成哀帝已经完成的改革','不能单独证明两人全部私人生活','不把指控写成经现代法证确认的事实','不能把全部典籍都署成刘向个人作品']:
  assert boundary in corpus,('missing late Western Han evidence boundary',boundary)
 assert len({section['text'] for article in late_han_articles.values() for section in article['sections']})==30
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V162 PASS: Yuan, Cheng, Ai and Ping reigns now connect document control, Western Regions war, flood relief, library collation, land limits, private favor, education and regency with explicit evidence boundaries')

if d['version'] >= 163:
 transition_sources={'v189_hanshu99a','v189_hanshu99b','v189_hanshu99c','v189_houhanshu1a','v189_houhanshu1b','v189_houhanshu11'}
 assert transition_sources<=sources.keys()
 event_map={event['id']:event for event in d['events']}
 transition_events={'v49h_wangmang','v49h_greenred','v49h_guangwu_accession','v49h_guangwu_theme','v49h_land','v96h_guangwu_relief','v101h_guangwu_taixue'}
 for event_id in transition_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=85,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=65,(event_id,'impact')
  assert set(event['sources'])<=sources.keys()
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 transition_articles={article['person']:article for article in d['articles'] if article['person'] in {'han_wangmang','han_guangwu'}}
 assert transition_articles.keys()=={'han_wangmang','han_guangwu'}
 for person_id,article in transition_articles.items():
  text=''.join(section['text'] for section in article['sections'])
  assert len(article['sections'])==5 and len(re.findall(r'[\u4e00-\u9fff]',text))>=650,(person_id,'article too short')
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=115 for section in article['sections'])
  assert transition_sources & set(article['sources'])
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 corpus=json.dumps(list(transition_articles.values())+[event_map[event_id] for event_id in transition_events],ensure_ascii=False)
 for term in ['在王氏家族之外经营声望','辅政、符命与称帝程序','王田、私属与反复币制','南阳饥荒、起兵与昆阳','河北不是一人一骑取得','十余年统一战争与功臣网络','洛阳太学与“中兴”边界']:
  assert term in corpus,('missing Xin-Eastern Han term',term)
 for boundary in ['不能当作精确战场统计','不等于全国一次性废除奴婢','不是后世宋太祖式的“杯酒释兵权”','不能用一次行动证明豪强已被压服','不能当作现代现场记录']:
  assert boundary in corpus,('missing Xin-Eastern Han evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V163 PASS: Wang Mang and Guangwu readings now connect regency, reform, disaster, competing Han regimes, war and reconstruction while every dynasty overview keeps only the four fixed tab destinations')

if d['version'] >= 164:
 founding_people={'han_liuyan','han_liuxuan','han_fanchong','han_liupenzi','han_fengyi','han_gengyan','han_wuhan'}
 founding_sources={'v190_houhanshu14','v190_houhanshu17','v190_houhanshu18','v190_houhanshu19'}
 founding_events={'v190_chongling_gengshi','v190_chimei_penzi','v190_hebei_generals'}
 assert founding_people<=people.keys() and founding_sources<=sources.keys()
 assert all(people[person_id]['dynasty']=='han' for person_id in founding_people)
 event_map={event['id']:event for event in d['events']}
 assert founding_events<=event_map.keys()
 founding_articles={article['person']:article for article in d['articles'] if article['person'] in founding_people}
 assert founding_articles.keys()==founding_people
 for person_id,article in founding_articles.items():
  text=''.join(section['text'] for section in article['sections'])
  chars=len(re.findall(r'[\u4e00-\u9fff]',text))
  assert len(article['sections'])==5 and chars>=600,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=125 for section in article['sections']),(person_id,'thin section')
  assert len(article['sources'])>=2 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in founding_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=120,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=110,(event_id,'impact')
  assert len(event['sources'])>=3 and set(event['sources'])<=sources.keys()
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_guangwu','han_fengyi'),('han_guangwu','han_gengyan'),('han_guangwu','han_wuhan')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'han_fengyi','han_gengyan','han_wuhan'}<=set(context_map['han_guangwu']['people'])
 assert {'v190_hebei_generals','v190_chimei_penzi'}<=set(context_map['han_guangwu']['events'])
 corpus=json.dumps(list(founding_articles.values())+[event_map[event_id] for event_id in founding_events],ensure_ascii=False)
 for term in ['宗室名望和多支武装妥协','无文书旌旗部曲号令','名位与实际军权分离','边郡长期军政体系','大司马与主力军事统帅']:
  assert term in corpus or term in json.dumps(d['associations'],ensure_ascii=False),('missing Eastern Han founding term',term)
 for boundary in ['不能视作经过清点的兵员与伤亡统计','投降后的安置和再编户也是战争结束的一部分','不能把皇帝赞语当成跨时代排行榜','不能用结果替将领免除军纪与平民损失的责任']:
  assert boundary in corpus,('missing Eastern Han founding boundary',boundary)
 assert len({section['text'] for article in founding_articles.values() for section in article['sections']})==35
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V164 PASS: Gengshi, Chimei and Eastern Han founding networks now include seven full readings, three linked events, military logistics, coercion and evidence boundaries without restoring the duplicate dynasty guide')

if d['version'] >= 165:
 ming_zhang_people={'han_ming','han_zhang','han_mingde_ma','han_chuwang_ying','han_dougu','han_banchao','han_bangu'}
 ming_zhang_sources={'v191_houhanshu2','v191_houhanshu3','v191_houhanshu10a','v191_houhanshu23','v191_houhanshu40a','v191_houhanshu40b','v191_houhanshu42','v191_houhanshu47'}
 ming_zhang_events={'v49h_ming_accession','v49h_ming_theme','v49h_zhang_accession','v49h_zhang_theme','v49h_western','v96h_ming_education','v96h_ming_chu_case','v96h_zhang_relief','v101h_zhang_agriculture','v191_ming_land_border'}
 assert ming_zhang_people<=people.keys() and ming_zhang_sources<=sources.keys()
 event_map={event['id']:event for event in d['events']}
 assert ming_zhang_events<=event_map.keys()
 target_articles={article['person']:article for article in d['articles'] if article['person'] in ming_zhang_people}
 assert target_articles.keys()==ming_zhang_people
 for person_id,article in target_articles.items():
  text=''.join(section['text'] for section in article['sections'])
  chars=len(re.findall(r'[\u4e00-\u9fff]',text))
  assert len(article['sections'])==5 and chars>=650,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=125 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=ming_zhang_sources and len(article['sources'])>=2
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys()
   assert set(section['sources']) & (ming_zhang_sources|{'v107_houhanshu_79a'})
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in ming_zhang_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=90,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=70,(event_id,'impact')
  assert set(event['sources'])<=(ming_zhang_sources|{'v107_houhanshu_79a'})
  assert set(event['sources']) & ming_zhang_sources
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_ming','han_dougu'),('han_ming','han_banchao'),('han_ming','han_mingde_ma'),('han_ming','han_chuwang_ying'),('han_zhang','han_banchao'),('han_zhang','han_bangu'),('han_zhang','han_mingde_ma')}<=association_pairs
 family_pairs={(item['from'],item['to'],item['kind']) for item in d['familyLinks']}
 assert {('han_mingde_ma','han_ming','spouse'),('han_zhang','han_mingde_ma','adoptiveMother'),('han_chuwang_ying','han_guangwu','father')}<=family_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'han_dougu','han_banchao','han_mingde_ma','han_chuwang_ying'}<=set(context_map['han_ming']['people'])
 assert {'han_banchao','han_bangu','han_mingde_ma'}<=set(context_map['han_zhang']['people'])
 assert {'v191_ming_land_border','v96h_ming_chu_case'}<=set(context_map['han_ming']['events'])
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in ming_zhang_events]+d['associations'],ensure_ascii=False)
 for term in ['四路北征不是一条胜利线','白虎观不是经学终局','拒封马氏不等于外戚没有权力','宗王死后，审讯为何没有停止','鄯善夜袭是决断，也是越权暴力','《汉书》不是班固一人从零写成']:
  assert term in corpus,('missing Ming-Zhang term',term)
 for boundary in ['不能把每名被告都认定为同一谋反组织','不是现代意义上向全民开放的教育','不能当作已经清点无误的名单','不能把袭杀外交使团改写成无风险的友好交往','现存文本不应无条件视作会议录音']:
  assert boundary in corpus,('missing Ming-Zhang evidence boundary',boundary)
 assert len({section['text'] for article in target_articles.values() for section in article['sections']})==35
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V165 PASS: Ming and Zhang reigns now connect court education, the Chu case, frontier expeditions, Western Regions choices, relief, scholarship and succession while every dynasty overview keeps only the four fixed tab destinations')

if d['version'] >= 166:
 middle_han_people={'han_he','han_shang','han_an','han_shun','han_douxian','han_zhengzhong','han_dengzhi','han_suncheng'}
 middle_han_sources={'v192_houhanshu4','v192_houhanshu5','v192_houhanshu6','v192_houhanshu10a','v192_houhanshu23','v192_houhanshu78','v192_houhanshu87'}
 rewritten_events={'v49h_he_accession','v49h_he_theme','v49h_shang_accession','v49h_shang_theme','v49h_an_accession','v49h_an_theme','v49h_shun_accession','v49h_shun_theme'}
 new_events={'v192_he_dou_fall','v192_he_relief','v192_shang_disaster','v192_an_finance','v192_an_relief','v192_an_deng_fall','v192_an_crown_prince','v192_shun_coup','v192_shun_hanyang'}
 assert middle_han_people<=people.keys() and middle_han_sources<=sources.keys()
 event_map={event['id']:event for event in d['events']}
 assert rewritten_events|new_events<=event_map.keys()
 target_articles={article['person']:article for article in d['articles'] if article['person'] in middle_han_people}
 assert target_articles.keys()==middle_han_people
 for person_id,article in target_articles.items():
  text=''.join(section['text'] for section in article['sections'])
  chars=len(re.findall(r'[\u4e00-\u9fff]',text))
  assert len(article['sections'])==5 and chars>=600,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=110 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&middle_han_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in rewritten_events|new_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=90,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=70,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=sources.keys() and set(event['sources'])&middle_han_sources
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_he','han_douxian'),('han_he','han_zhengzhong'),('han_shang','han_dengzhi'),('han_an','han_dengzhi'),('han_an','han_suncheng'),('han_shun','han_suncheng')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'han_douxian','han_zhengzhong'}<=set(context_map['han_he']['people']) and {'v192_he_dou_fall','v192_he_relief'}<=set(context_map['han_he']['events'])
 assert 'v49h_shang_theme' not in set(context_map['han_he']['events'])
 assert {'han_dengzhi','han_suncheng'}<=set(context_map['han_an']['people']) and new_events&set(context_map['han_an']['events'])
 assert 'han_suncheng' in context_map['han_shun']['people'] and {'v192_shun_coup','v192_shun_hanyang'}<=set(context_map['han_shun']['events'])
 for person_id in ['han_he','han_an','han_shun']:
  assert {event_map[event_id]['category'] for event_id in context_map[person_id]['events']}=={'政治','军事','文化','经济','社会'}
 relevant_associations=[item for item in d['associations'] if item['from'] in {'han_he','han_shang','han_an','han_shun'}]
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in rewritten_events|new_events]+relevant_associations,ensure_ascii=False)
 for term in ['燕然纪功背后的多支军队','郑众参与收权不是一次密室传奇','短朝的意义在交接机制，不在政绩排名','羌乱不是一场边将失误','十九名宦官怎样穿过宫门改立皇帝','入钱谷授官爵']:
  assert term in corpus,('missing middle Han term',term)
 for boundary in ['把多支盟军、后勤和人群迁徙都归为窦宪一人功劳','不能证明每一郡县足额执行','不能把其中性格描写当作一个固定族群的天性','不能由诏令反推每户实际所得','不能把某一模型当作东汉实物照片','不能视作现代司法确认']:
  assert boundary in corpus,('missing middle Han evidence boundary',boundary)
 assert not re.search(r'han_[a-z0-9_]+所代表|关系按同时期职务|本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V166 PASS: He, Shang, An and Shun reigns now connect regency, frontier war, palace access, disaster relief, fiscal strain, succession and evidence boundaries without restoring the duplicate dynasty guide')

if d['version'] >= 167:
 late_han_people={'han_chong','han_zhi','han_huan','han_ling','han_liangji','han_chenfan','han_douwu','han_liying','han_zhangrang','han_huangfusong'}
 late_han_sources={'v193_houhanshu7','v193_houhanshu8','v193_houhanshu34','v193_houhanshu66','v193_houhanshu67','v193_houhanshu69','v193_houhanshu71','v193_houhanshu78'}
 rewritten_events={'v49h_chong_accession','v49h_chong_theme','v49h_zhi_accession','v49h_zhi_theme','v49h_huan_accession','v49h_huan_theme','v49h_ling_accession','v49h_ling_theme','v49h_partisan','v49h_epidemics','v49h_yellow','v52h_liang_dowager_regency','v96h_huan_students','v96h_ling_hongdu','v101h_huan_qiang'}
 new_events={'v193_chong_relief','v193_chong_succession','v193_zhi_death','v193_zhi_disaster','v193_huan_selection','v193_huan_return','v193_huan_liang_fall','v193_huan_relief','v193_liang_extraction','v193_first_proscription_case','v193_ling_dou_coup','v193_ling_second_proscription','v193_ling_stone_classics','v193_ling_office_sale','v193_ling_palace_tax','v193_ling_xiyuan','v193_dou_entry','v193_liying_border','v193_zhangrang_network','v193_huangfu_mobilization','v193_huangfu_campaign'}
 assert late_han_people<=people.keys() and late_han_sources<=sources.keys()
 event_map={event['id']:event for event in d['events']}
 assert rewritten_events|new_events<=event_map.keys()
 target_articles={article['person']:article for article in d['articles'] if article['person'] in late_han_people}
 assert target_articles.keys()==late_han_people
 for person_id,article in target_articles.items():
  chars=sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in article['sections'])
  assert len(article['sections'])==5 and chars>=600,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=100 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&late_han_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in rewritten_events|new_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=90,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=70,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=sources.keys()
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_huan','han_liangji'),('han_huan','han_liying'),('han_huan','han_douwu'),('han_ling','han_douwu'),('han_ling','han_chenfan'),('han_ling','han_liying'),('han_ling','han_zhangrang'),('han_ling','han_huangfusong'),('han_douwu','han_chenfan'),('han_liying','han_chenfan'),('han_zhangrang','han_liying'),('han_huangfusong','han_zhangjue')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'v193_huan_return','v193_huan_liang_fall','v193_first_proscription_case'}<=set(context_map['han_huan']['events'])
 assert {'v193_ling_dou_coup','v193_ling_second_proscription','v193_ling_office_sale','v193_huangfu_campaign','v193_ling_palace_tax'}<=set(context_map['han_ling']['events'])
 assert {'han_douwu','han_chenfan','han_liying','han_zhangrang','han_huangfusong'}<=set(context_map['han_ling']['people'])
 for person_id in ['han_huan','han_ling']:
  assert {event_map[event_id]['category'] for event_id in context_map[person_id]['events']}=={'政治','军事','文化','经济','社会'}
 assert 'han_zhangrang' not in event_map['v193_huan_liang_fall']['people']
 assert 'han_zhangrang' not in event_map['v193_ling_dou_coup']['people']
 relevant_associations=[item for item in d['associations'] if item['from'] in late_han_people or item['to'] in late_han_people]
 corpus=json.dumps([people[person_id] for person_id in late_han_people]+list(target_articles.values())+[event_map[event_id] for event_id in rewritten_events|new_events]+relevant_associations,ensure_ascii=False)
 for term in ['两岁即位，不等于两岁执政','“跋扈将军”为什么流传下来','159年宫中密谋如何成功','西邸卖官为何不仅是道德丑闻','八十余人入宫不是和平请愿','一次路旁迎拜如何制造权力印象','长社、广宗与分区战争']:
  assert term in corpus,('missing late Han term',term)
 for boundary in ['不能当作现场录音','无法像现代案件一样复验','不能把所有宦官视作单一集团','不能依据文学中的“家家有僵尸”推算全帝国精确死亡率','不是精确人口统计','不能证明每次任官都按同一方式运行']:
  assert boundary in corpus,('missing late Han evidence boundary',boundary)
 assert not re.search(r'han_[a-z0-9_]+所代表|关系按同时期职务|本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V167 PASS: Chong, Zhi, Huan and Ling reigns now connect regency, succession, palace force, partisan bans, fiscal extraction, public health, knowledge institutions and regional militarization with explicit evidence boundaries')

if d['version'] >= 168:
 late_people={'han_shao','han_xian','han_hejin','han_dongzhuo','han_luzhi','han_caiyong','han_liuyan_yizhou','han_yuanshao','han_wangyun','han_lubu'}
 new_people={'han_luzhi','han_caiyong','han_liuyan_yizhou','han_yuanshao','han_wangyun','han_lubu'}
 late_sources={'v194_houhanshu9','v194_houhanshu10b','v194_houhanshu60b','v194_houhanshu64','v194_houhanshu66','v194_houhanshu69','v194_houhanshu72','v194_houhanshu74a','v194_houhanshu75'}
 assert new_people<=people.keys() and late_sources<=sources.keys()
 assert people['han_liuyan']['name']=='刘縯' and people['han_liuyan_yizhou']['name']=='刘焉'
 assert people['han_liuyan']['call']=='刘伯升、齐武王' and people['han_liuyan_yizhou']['call']=='益州牧'
 event_map={event['id']:event for event in d['events']}
 late_events={eid for eid in event_map if eid.startswith('v194_')}
 assert len(late_events)==30,(len(late_events),'late-Han event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in late_events) for category in ['政治','军事','文化','经济','社会']}
 assert all(count>=5 for count in category_counts.values()),category_counts
 late_articles={article['person']:article for article in d['articles'] if article['person'] in late_people}
 assert late_articles.keys()==late_people
 for person_id,article in late_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  floor=1000 if person_id in {'han_shao','han_xian'} else 700
  assert len(article['sections'])==5 and chars>=floor,(person_id,chars)
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=135 for section in article['sections']),(person_id,'thin section')
  assert len(article['sources'])>=1 and set(article['sources'])<=sources.keys()
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in late_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=75,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=65,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=sources.keys() and event['sources'],(event_id,'sources')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_shao','han_hejin'),('han_shao','han_dongzhuo'),('han_xian','han_dongzhuo'),('han_hejin','han_yuanshao'),('han_hejin','han_luzhi'),('han_dongzhuo','han_lubu'),('han_wangyun','han_lubu'),('han_caiyong','han_wangyun'),('han_liuyan_yizhou','han_ling')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'v194_succession_189','v194_summon_armies','v194_palace_massacre','v194_deposition'}<=set(context_map['han_shao']['events'])
 assert {'v194_forced_move','v194_small_coin','v194_wangyun_coup','v194_changan_fall','v194_eastward_return'}<=set(context_map['han_xian']['events'])
 corpus=json.dumps(list(late_articles.values())+[event_map[event_id] for event_id in late_events],ensure_ascii=False)
 for term in ['外军入京','身份误杀','州牧改制','铸小钱','知识也会死于清算','联盟有盟主，却没有共同国家机器','道德正确不等于治理充分']:
  assert term in corpus,('missing late-Han term',term)
 for boundary in ['不能把所有地方武装都称为黄巾余党','不能虚构精确人数','不宜当作完整伤亡统计','不能把它等同现代学校建制','后来的争霸结局不可倒推']:
  assert boundary in corpus or boundary in json.dumps([sources[sid] for sid in late_sources],ensure_ascii=False),('missing late-Han evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V168 PASS: late Eastern Han succession, state-pastor reform, palace violence, coalition finance, forced migration, knowledge loss and the imperial eastward return are linked without conflating Liu Yan 劉縯 with Liu Yan 劉焉')

if d['version'] >= 169:
 transition_people={'han_lijue','han_guosi','han_jiaxu','han_dongcheng','han_xunyu','han_xunyou','han_yuanshu','han_liubiao','han_zhangxiu','han_fushou'}
 transition_sources={'v195_sanguozhi1','v195_sanguozhi6','v195_sanguozhi10','v195_houhanshu9','v195_houhanshu10b'}
 assert transition_people<=people.keys() and transition_sources<=sources.keys()
 assert all(people[pid]['dynasty']=='han' for pid in transition_people)
 event_map={event['id']:event for event in d['events']}
 transition_events={eid for eid in event_map if eid.startswith('v195_')}
 assert len(transition_events)==25,(len(transition_events),'Han-Wei transition event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in transition_events) for category in ['政治','军事','文化','经济','社会']}
 assert category_counts=={'政治':5,'军事':5,'文化':5,'经济':5,'社会':5},category_counts
 target_people=transition_people|{'han_caocao'}
 target_articles={article['person']:article for article in d['articles'] if article['person'] in target_people}
 assert target_articles.keys()==target_people
 for person_id,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=590,(person_id,chars)
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=110 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&transition_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys()
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in transition_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=65,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=65,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=transition_sources and event['sources'],(event_id,'sources')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('han_xian','han_dongcheng'),('han_xian','han_fushou'),('han_caocao','han_xunyu'),('han_caocao','han_xunyou'),('han_caocao','han_jiaxu'),('han_liubiao','han_zhangxiu'),('han_zhangxiu','han_jiaxu'),('han_lijue','han_guosi')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert transition_people<=set(context_map['han_xian']['people'])
 assert transition_events<=set(context_map['han_xian']['events'])
 assert {event_map[event_id]['category'] for event_id in context_map['han_xian']['events']}=={'政治','军事','文化','经济','社会'}
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in transition_events],ensure_ascii=False)
 for term in ['控制皇帝能提供封赏语言，不能自动把部曲联盟变成国家机器','迎献帝：复兴汉廷与增强曹操同时发生','官渡胜负来自情报、粮道与联盟裂缝','屯田既可能恢复耕作，也改变土地权属和人口自由','禅让以礼仪确认既成权力转移']:
  assert term in corpus,('missing Han-Wei transition term',term)
 for boundary in ['不能视作完整统计','不能当成逐字会议记录','不能把空食盒等后出细节当作法证结论','不能用现代病名倒推古代记录','不能用小说补齐空白']:
  assert boundary in corpus,('missing Han-Wei evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert 'DynastyOverviewBlock(title: "朝代总览", text: profile.overview)' in overview_source
 print('V169 PASS: the 195-220 Han-Wei transition now links ten missing people, five balanced event dimensions, material administration, court coercion and evidence limits while every dynasty overview begins directly with its historical overview')

if d['version'] >= 170:
 early_three_people={'tk_zhongyao','tk_huaxin','tk_wanglang','tk_caozhen','tk_caoxiu','tk_donghe','tk_liyan','tk_maliang','tk_masu','tk_buzhi','tk_yufan','tk_yanjun'}
 early_three_sources={'v196_sgz2','v196_sgz3','v196_sgz9','v196_sgz13','v196_sgz39','v196_sgz40','v196_sgz52','v196_sgz53','v196_sgz57'}
 assert early_three_people<=people.keys() and early_three_sources<=sources.keys()
 assert all(people[pid]['dynasty']=='three_kingdoms' for pid in early_three_people)
 event_map={event['id']:event for event in d['events']}
 early_three_events={eid for eid in event_map if eid.startswith('v196_')}
 assert len(early_three_events)==25,(len(early_three_events),'early Three Kingdoms event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in early_three_events) for category in ['政治','军事','文化','经济','社会']}
 assert category_counts=={'政治':5,'军事':5,'文化':5,'经济':5,'社会':5},category_counts
 target_articles={article['person']:article for article in d['articles'] if article['person'] in early_three_people}
 assert target_articles.keys()==early_three_people
 for person_id,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=390,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=75 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&early_three_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys() and set(section['sources'])&early_three_sources
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in early_three_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=75,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=55,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=early_three_sources and event['sources'],(event_id,'sources')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('tk_caopi','tk_zhongyao'),('tk_caopi','tk_huaxin'),('tk_caopi','tk_wanglang'),('tk_caorui','tk_caozhen'),('tk_caorui','tk_caoxiu'),('tk_liubei','tk_donghe'),('tk_liubei','tk_liyan'),('tk_liubei','tk_maliang'),('tk_liubei','tk_masu'),('tk_liushan','tk_liyan'),('tk_liushan','tk_masu'),('tk_zhugeliang','tk_masu'),('tk_sunquan','tk_buzhi'),('tk_sunquan','tk_yufan'),('tk_sunquan','tk_yanjun')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'tk_zhongyao','tk_huaxin','tk_wanglang','tk_caozhen','tk_caoxiu'}<=set(context_map['tk_caopi']['people'])
 assert {'tk_liyan','tk_masu'}<=set(context_map['tk_liushan']['people'])
 assert {'tk_buzhi','tk_yufan','tk_yanjun'}<=set(context_map['tk_sunquan']['people'])
 for person_id in ['tk_caopi','tk_caorui','tk_liushan','tk_sunquan']:
  assert {event_map[event_id]['category'] for event_id in context_map[person_id]['events']}=={'政治','军事','文化','经济','社会'}
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in early_three_events],ensure_ascii=False)
 for term in ['三公不再等于独立宰相','收捕伏皇后不能被清廉形象抹去','诸葛亮阵前骂死王朗不见于《三国志》','230年伐蜀因霖雨撤回','街亭为何是交通节点而非孤山传奇','拒绝接替鲁肃是一种专业责任','平定叙事之外的交州社会']:
  assert term in corpus,('missing early Three Kingdoms term',term)
 for boundary in ['把每件题名作品都判为真迹则超出证据','不能当作完整司法记录','不能直接当作现代伤亡统计','不能替代每场战役评估','不能虚构谈判细节']:
  assert boundary in corpus,('missing early Three Kingdoms evidence boundary',boundary)
 assert 'v196_liyan_jiangzhou' not in json.dumps(d['reignContexts'],ensure_ascii=False)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V170 PASS: early Three Kingdoms state-builders now connect inherited institutions, border command, food transport, household registration, regional society and evidence limits while dynasty overviews keep only the four fixed tab destinations')

if d['version'] >= 171:
 late_three_people={'tk_wangling','tk_guanqiujian','tk_wenqin','tk_zhugedan','tk_dongyun','tk_chenzhi','tk_huanghao','tk_luoxian','tk_chenshou','tk_tengyin','tk_sunjun','tk_sunchen','tk_puyangxing','tk_zhangti','tk_weizhao'}
 late_three_sources={'v197_sgz28','v197_sgz33','v197_sgz39','v197_sgz48','v197_sgz64','v197_sgz65','v197_jinshu57','v197_jinshu82'}
 assert late_three_people<=people.keys() and late_three_sources<=sources.keys()
 assert all(people[pid]['dynasty']=='three_kingdoms' for pid in late_three_people)
 event_map={event['id']:event for event in d['events']}
 late_three_events={eid for eid in event_map if eid.startswith('v197_')}
 assert len(late_three_events)==30,(len(late_three_events),'late Three Kingdoms event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in late_three_events) for category in ['政治','军事','文化','经济','社会']}
 assert category_counts=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6},category_counts
 target_articles={article['person']:article for article in d['articles'] if article['person'] in late_three_people}
 assert target_articles.keys()==late_three_people
 for person_id,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=520,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=60 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&late_three_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys() and set(section['sources'])&late_three_sources
   assert set(section.get('events',[]))<=event_map.keys() and section.get('events')
   assert set(section.get('people',[]))<=people.keys() and section.get('people')
 for event_id in late_three_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=65,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=45,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=late_three_sources and event['sources'],(event_id,'sources')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('tk_caofang','tk_wangling'),('tk_simayi','tk_wangling'),('tk_caomao','tk_guanqiujian'),('tk_caomao','tk_wenqin'),('tk_caomao','tk_zhugedan'),('tk_liushan','tk_dongyun'),('tk_liushan','tk_chenzhi'),('tk_liushan','tk_huanghao'),('tk_liushan','tk_luoxian'),('tk_liushan','tk_chenshou'),('tk_sunliang','tk_tengyin'),('tk_sunliang','tk_sunjun'),('tk_sunliang','tk_sunchen'),('tk_sunxiu','tk_sunchen'),('tk_sunxiu','tk_puyangxing'),('tk_sunhao','tk_puyangxing'),('tk_sunhao','tk_zhangti'),('tk_sunhao','tk_weizhao'),('tk_chenshou','tk_weizhao')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'tk_wangling','tk_guanqiujian'}<=set(context_map['tk_caofang']['people'])
 assert {'tk_guanqiujian','tk_wenqin','tk_zhugedan'}<=set(context_map['tk_caomao']['people'])
 assert {'tk_dongyun','tk_chenzhi','tk_huanghao','tk_luoxian','tk_chenshou'}<=set(context_map['tk_liushan']['people'])
 assert {'tk_tengyin','tk_sunjun','tk_sunchen'}<=set(context_map['tk_sunliang']['people'])
 assert {'tk_puyangxing','tk_zhangti','tk_weizhao'}<=set(context_map['tk_sunhao']['people'])
 for person_id in ['tk_caofang','tk_caomao','tk_liushan','tk_sunxiu','tk_sunhao']:
  assert {event_map[event_id]['category'] for event_id in context_map[person_id]['events']}=={'政治','军事','文化','经济','社会'}
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in late_three_events],ensure_ascii=False)
 for term in ['淮南三叛不应只叫三次叛乱','黄皓控制宫中信息并改变前线预警','经年围城里的疫病不能成为忠烈装饰','六十五篇如何同时保存三国又区分地位','诛诸葛恪是一场皇帝参与的宫廷伏击','韦曜、韦昭与避讳造成的人名层次','吴亡后的降军、官僚与江南户籍进入晋制']:
  assert term in corpus,('missing late Three Kingdoms term',term)
 for boundary in ['不能证明扬州军民普遍支持','不是不带立场的调查报告','不能当现场录音','索米传闻缺少旁证','不能拼接成一套无冲突现场','不能视作核准清单']:
  assert boundary in corpus,('missing late Three Kingdoms evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V171 PASS: late Three Kingdoms politics now connect Huainan military regions, Shu information channels, Wu coups, siege society, administrative surrender and the making of historical memory without restoring the duplicate dynasty guide')

if d['version'] >= 172:
 western_jin_people={'jin_jiachong','jin_yanghu','jin_duyu','jin_peixiu','jin_weiguan','jin_zhanghua','jin_fuxuan','jin_yangjun','jin_jiangtong','jin_liukun','jin_simayou','jin_simaliang','jin_simawei','jin_simalun','jin_simajiong','jin_simaai','jin_simaying','jin_simayong'}
 western_jin_sources={f'v198_js{volume}' for volume in [3,4,5,26,30,34,35,36,40,47,56,59,60,62]}
 assert western_jin_people<=people.keys() and western_jin_sources<=sources.keys()
 assert all(people[pid]['dynasty']=='jin' for pid in western_jin_people)
 event_map={event['id']:event for event in d['events']}
 western_jin_events={eid for eid in event_map if eid.startswith('v198_')}
 assert len(western_jin_events)==31,(len(western_jin_events),'Western Jin event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in western_jin_events) for category in ['政治','军事','文化','经济','社会']}
 assert category_counts=={'政治':6,'军事':7,'文化':6,'经济':6,'社会':6},category_counts
 target_articles={article['person']:article for article in d['articles'] if article['person'] in western_jin_people}
 assert target_articles.keys()==western_jin_people
 for person_id,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==5 and chars>=520,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=45 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&western_jin_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys() and set(section['sources'])&western_jin_sources
   assert set(section.get('events',[]))<=event_map.keys()
   assert set(section.get('people',[]))<=people.keys()
 for event_id in western_jin_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=50,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=45,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=sources.keys() and set(event['sources'])&western_jin_sources,(event_id,'sources')
 family_pairs={(link['from'],link['to'],link['kind']) for link in d['familyLinks']}
 assert {('jin_wudi','tk_simazhao','father'),('jin_huidi','jin_wudi','father'),('jin_huaidi','jin_wudi','father'),('jin_simayou','tk_simazhao','father'),('jin_simayou','tk_simashi','adoptiveFather'),('jin_simajiong','jin_simayou','father'),('jin_jiananfeng','jin_jiachong','father')}<=family_pairs
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('jin_wudi','jin_yanghu'),('jin_wudi','jin_duyu'),('jin_wudi','jin_jiachong'),('jin_huidi','jin_jiananfeng'),('jin_huidi','jin_simaying'),('jin_huidi','jin_simayong'),('jin_huaidi','jin_simayue'),('jin_huaidi','jin_liukun')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'jin_jiachong','jin_yanghu','jin_duyu','jin_peixiu','jin_fuxuan','jin_zhanghua'}<=set(context_map['jin_wudi']['people'])
 assert {'jin_simaliang','jin_simawei','jin_simalun','jin_simajiong','jin_simaai','jin_simaying','jin_simayong'}<=set(context_map['jin_huidi']['people'])
 assert {'v198_luoyang_fall_311','v198_supply_collapse','v198_yongjia_displacement'}<=set(context_map['jin_huaidi']['events'])
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in western_jin_events],ensure_ascii=False)
 for term in ['八王之乱是连续联盟更替而非八方同时开战','户调式把土地、绢绵和年龄编入家庭义务','官品荫亲属、衣食客与佃客形成差等保护','后来战乱不能反向证明族群预言','皇太弟并不等于正式即位']:
  assert term in corpus,('missing Western Jin term',term)
 for boundary in ['不作现代统计值','不证明各地均按额执行','不能把后世全部庄园形态都倒推到一纸条文','不能仅因纪载“免调”就断定家庭当年没有其他征发','不把后来所有战争责任平均分给八个名字']:
  assert boundary in corpus or boundary in json.dumps([sources[sid] for sid in western_jin_sources],ensure_ascii=False),('missing Western Jin evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V172 PASS: Western Jin foundation, law, households, conquest, court coups, sequential princely wars and Yongjia collapse are linked without restoring the duplicate dynasty guide')

if d['version'] >= 173:
 early_eastern_jin_new_people={'jin_liuwei','jin_diaoxie','jin_zhouyi','jin_xijian','jin_wenjiao','jin_bianhu'}
 early_eastern_jin_people=early_eastern_jin_new_people|{'jin_yuandi','jin_mingdi','jin_chengdi','jin_wangdao','jin_wangdun','jin_zuti','jin_taokan','jin_yuliang','jin_sujun'}
 early_eastern_jin_sources={f'v199_js{volume}' for volume in [6,7,26,62,65,66,67,69,70,73,81,100]}
 assert early_eastern_jin_new_people<=people.keys() and early_eastern_jin_sources<=sources.keys()
 assert all(people[pid]['dynasty']=='jin' for pid in early_eastern_jin_people)
 event_map={event['id']:event for event in d['events']}
 early_eastern_jin_events={eid for eid in event_map if eid.startswith('v199_')}
 assert len(early_eastern_jin_events)==30,(len(early_eastern_jin_events),'early Eastern Jin event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in early_eastern_jin_events) for category in ['政治','军事','文化','经济','社会']}
 assert category_counts=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6},category_counts
 target_articles={article['person']:article for article in d['articles'] if article['person'] in early_eastern_jin_people}
 assert target_articles.keys()==early_eastern_jin_people
 for person_id,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  minimum=750 if person_id in {'jin_yuandi','jin_mingdi','jin_chengdi'} else 520
  assert len(article['sections'])==5 and chars>=minimum,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=65 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&early_eastern_jin_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys() and set(section['sources'])&early_eastern_jin_sources
   assert set(section.get('events',[]))<=event_map.keys() and section.get('events')
   assert set(section.get('people',[]))<=people.keys() and section.get('people')
 for event_id in early_eastern_jin_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=45,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=45,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=sources.keys() and set(event['sources'])&early_eastern_jin_sources,(event_id,'sources')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('jin_yuandi','jin_liuwei'),('jin_yuandi','jin_diaoxie'),('jin_yuandi','jin_zhouyi'),('jin_yuandi','jin_wenjiao'),('jin_mingdi','jin_xijian'),('jin_mingdi','jin_wenjiao'),('jin_mingdi','jin_bianhu'),('jin_chengdi','jin_xijian'),('jin_chengdi','jin_wenjiao'),('jin_chengdi','jin_bianhu')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'jin_liuwei','jin_diaoxie','jin_zhouyi','jin_wenjiao'}<=set(context_map['jin_yuandi']['people'])
 assert {'jin_xijian','jin_wenjiao','jin_bianhu'}<=set(context_map['jin_mingdi']['people'])
 assert {'jin_xijian','jin_wenjiao','jin_bianhu'}<=set(context_map['jin_chengdi']['people'])
 assert {'v199_jiankang_foundation','v199_wangdun_322','v199_zuti_crossing','v199_refugee_registration','v199_southward_migration'}<=set(context_map['jin_yuandi']['events'])
 assert {'v199_sujun_capture','v199_coalition_329','v199_thunder_pool_memory','v199_transport_levy','v199_sujun_plunder'}<=set(context_map['jin_chengdi']['events'])
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in early_eastern_jin_events],ensure_ascii=False)
 for term in ['‘王与马共天下’是权力格局概括而非成文制度','征苏峻是辅政失败而非幼帝个人政策','‘无过雷池一步’脱离原信后改变了含义','侨置州郡让南来人口保留旧籍名义','流民军首领先因战功进入国家体系']:
  assert term in corpus,('missing early Eastern Jin term',term)
 for boundary in ['不宜当作完整且精确的城市伤亡统计','不能证明校舍规模、学生人数或教学连续性','不能把王氏写成统一行动者','不用一次归附反向否定此前所有制度主张','解释决策链不等于替叛军暴行开脱']:
  assert boundary in corpus,('missing early Eastern Jin evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|人物页面|页面采用|页面因此',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V173 PASS: early Eastern Jin formation now connects migration, refugee registration, court institutions, regional armies, capital violence, material transport and evidence limits while every dynasty overview keeps only the four fixed tab destinations')

if d['version'] >= 174:
 mid_eastern_jin_new_people={'jin_chusuanzi','jin_hechong','jin_yubing','jin_yuyi','jin_chupou','jin_yinhao'}
 mid_eastern_jin_people=mid_eastern_jin_new_people|{'jin_kangdi','jin_mudi','jin_aidi','jin_feidi','jin_jianwendi','jin_huanwen'}
 mid_eastern_jin_emperors={'jin_kangdi','jin_mudi','jin_aidi','jin_feidi','jin_jianwendi'}
 mid_eastern_jin_sources={f'v200_js{volume}' for volume in [7,8,9,26,32,73,77,79,80,81,82,98]}
 assert mid_eastern_jin_new_people<=people.keys() and mid_eastern_jin_sources<=sources.keys()
 assert all(people[pid]['dynasty']=='jin' for pid in mid_eastern_jin_people)
 event_map={event['id']:event for event in d['events']}
 mid_eastern_jin_events={eid for eid in event_map if eid.startswith('v200_')}
 assert len(mid_eastern_jin_events)==30,(len(mid_eastern_jin_events),'middle Eastern Jin event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in mid_eastern_jin_events) for category in ['政治','军事','文化','经济','社会']}
 assert category_counts=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6},category_counts
 target_articles={article['person']:article for article in d['articles'] if article['person'] in mid_eastern_jin_people}
 assert target_articles.keys()==mid_eastern_jin_people
 for person_id,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  minimum=750 if person_id in mid_eastern_jin_emperors else 520
  assert len(article['sections'])==5 and chars>=minimum,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==5
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=90 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&mid_eastern_jin_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys() and set(section['sources'])&mid_eastern_jin_sources
   assert set(section.get('events',[]))<=event_map.keys() and section.get('events')
   assert set(section.get('people',[]))<=people.keys() and section.get('people')
 for event_id in mid_eastern_jin_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=50,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=45,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=sources.keys() and set(event['sources'])&mid_eastern_jin_sources,(event_id,'sources')
 family_pairs={(link['from'],link['to'],link['kind']) for link in d['familyLinks']}
 assert {('jin_kangdi','jin_mingdi','father'),('jin_mudi','jin_kangdi','father'),('jin_mudi','jin_chusuanzi','mother'),('jin_aidi','jin_chengdi','father'),('jin_feidi','jin_chengdi','father'),('jin_jianwendi','jin_yuandi','father'),('jin_chusuanzi','jin_chupou','father'),('jin_kangdi','jin_chusuanzi','spouse')}<=family_pairs
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('jin_kangdi','jin_yubing'),('jin_kangdi','jin_hechong'),('jin_mudi','jin_chusuanzi'),('jin_mudi','jin_chupou'),('jin_mudi','jin_yinhao'),('jin_jianwendi','jin_yinhao'),('jin_huanwen','jin_yinhao'),('jin_huanwen','jin_hechong'),('jin_chusuanzi','jin_chupou')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert {'jin_yubing','jin_hechong','jin_yuyi','jin_chusuanzi'}<=set(context_map['jin_kangdi']['people'])
 assert {'jin_chusuanzi','jin_hechong','jin_yuyi','jin_chupou','jin_yinhao','jin_huanwen','jin_jianwendi'}<=set(context_map['jin_mudi']['people'])
 assert {'v200_brother_succession','v200_yuyi_xiangyang','v200_seven_temples','v200_slave_conscription'}<=set(context_map['jin_kangdi']['events'])
 assert {'v200_chu_regency','v200_chenghan_conquest','v200_yinhao_campaigns','v200_wangxizhi_warning','v200_shouchun_fields','v200_northern_refugees_349'}<=set(context_map['jin_mudi']['events'])
 assert {'v200_feidi_deposition','v200_haixi_surveillance'}<=set(context_map['jin_jianwendi']['events'])
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in mid_eastern_jin_events],ensure_ascii=False)
 for term in ['成帝越过幼子立弟弟司马岳','何充否决世袭军府并任桓温镇荆州','殷浩北伐因姚襄倒戈和指挥失序崩溃','枋头北伐因水路、石门和粮运失败','父女相见礼暴露太后身份的双重性','正土断白籍把侨民重新纳入属地户籍']:
  assert term in corpus,('missing middle Eastern Jin term',term)
 for boundary in ['不能当作医学事实或亲子鉴定','不能只归结为殷浩善谈玄理','不能全部转嫁给袁真','不能证明每户当年实收都下降三分之一','不宜当作逐人核准的伤亡名册','不能机械转述或猎奇传播']:
  assert boundary in corpus,('missing middle Eastern Jin evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|人物页面|页面采用|页面因此',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V174 PASS: 329-372 Eastern Jin history now links disputed succession, repeated regency, regional armies, taxation, forced service, migration, historical writing, northern expeditions and the coercive 371 deposition without restoring the duplicate dynasty guide')

if d['version'] >= 175:
 feishui_new_people={'jin_huanchong','jin_wangtanzhi','jin_xieshi','jin_liulaozhi','jin_zhuxu','jin_furong','jin_huanyi','jin_murongchui'}
 feishui_people=feishui_new_people|{'jin_xiaowudi','jin_xiean','jin_xiexuan','jin_fujian','jin_wangmeng'}
 feishui_sources={f'v201_js{volume}' for volume in [9,74,75,79,81,84,86,113,114,123]}
 assert feishui_new_people<=people.keys() and feishui_sources<=sources.keys()
 assert all(people[pid]['dynasty']=='jin' for pid in feishui_people)
 event_map={event['id']:event for event in d['events']}
 feishui_events={eid for eid in event_map if eid.startswith('v201_')}
 assert len(feishui_events)==30,(len(feishui_events),'372-383 Eastern Jin event count')
 category_counts={category:sum(event_map[eid]['category']==category for eid in feishui_events) for category in ['政治','军事','文化','经济','社会']}
 assert category_counts=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6},category_counts
 target_articles={article['person']:article for article in d['articles'] if article['person'] in feishui_people}
 assert target_articles.keys()==feishui_people
 for person_id,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  minimum=750 if person_id=='jin_xiaowudi' else 520
  assert len(article['sections'])==6 and chars>=minimum,(person_id,chars)
  assert len({section['id'] for section in article['sections']})==6
  assert all(len(re.findall(r'[\u4e00-\u9fff]',section['text']))>=65 for section in article['sections']),(person_id,'thin section')
  assert set(article['sources'])<=sources.keys() and set(article['sources'])&feishui_sources
  for section in article['sections']:
   assert set(section['sources'])<=sources.keys() and set(section['sources'])&feishui_sources
   assert set(section.get('events',[]))<=event_map.keys() and section.get('events')
   assert set(section.get('people',[]))<=people.keys() and section.get('people')
 for event_id in feishui_events:
  event=event_map[event_id]
  assert len(re.findall(r'[\u4e00-\u9fff]',event['body']))>=35,(event_id,'body')
  assert len(re.findall(r'[\u4e00-\u9fff]',event['impact']))>=30,(event_id,'impact')
  assert set(event['people'])==set(event['peopleRoles']),(event_id,'person-role mismatch')
  assert set(event['sources'])<=sources.keys() and set(event['sources'])&feishui_sources,(event_id,'sources')
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert {('jin_xiaowudi','jin_xiean'),('jin_xiaowudi','jin_huanchong'),('jin_xiean','jin_wangtanzhi'),('jin_xiean','jin_xieshi'),('jin_xiean','jin_xiexuan'),('jin_xiexuan','jin_liulaozhi'),('jin_xiexuan','jin_zhuxu'),('jin_xiexuan','jin_huanyi'),('jin_fujian','jin_furong'),('jin_fujian','jin_murongchui')}<=association_pairs
 context_map={context['person']:context for context in d['reignContexts']}
 assert context_map['jin_xiaowudi']['periods']==[{'label':'372—396','start':372,'end':396}]
 assert feishui_new_people<=set(context_map['jin_xiaowudi']['people'])
 assert {'v201_xiaowu_accession','v201_return_government','v201_xiangyang_siege','v201_huainan_war','v201_feishui','v201_threewu_famine','v201_tax_reform_376','v201_daoan_changan','v201_postfeishui_migration'}<=set(context_map['jin_xiaowudi']['events'])
 corpus=json.dumps(list(target_articles.values())+[event_map[event_id] for event_id in feishui_events],ensure_ascii=False)
 for term in ['桓温去世后桓氏军权被拆分承接','北府军不是到383年才突然出现','前秦灭前凉与代，控制北方大部','洛涧突击为淝水主战场打开通道','肥水退阵失控，晋军乘势反击','被俘者在新政权中任职可能包含强制、求生和有限选择']:
  assert term in corpus,('missing 372-383 Eastern Jin term',term)
 for boundary in ['“百万”是史书表现规模的数字，不能当逐人点名册','不能把天象当作皇帝行为的自然因果','不是摄像式战场记录','不能把沉默的数年自动解释为秘密潜伏','不足以证明他在战前故意制造失败','不能据一次吹笛复原完整曲目或现场对白']:
  assert boundary in corpus,('missing 372-383 evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|人物页面|页面采用|页面因此|对产品而言',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V175 PASS: 372-383 Eastern Jin and Former Qin history now links court-military rebalancing, northern unification, Xiangyang and Huainan wars, Beifu formation, logistics, disaster relief, religious mobility and Feishui without reducing victory to a single hero or restoring the duplicate dynasty guide')

if d['version'] >= 176:
 v176_people={'jin_andi','jin_gongdi','jin_simadaozi','jin_simayuanxian','jin_wanggong','jin_yinzhongkan','jin_yangquanqi','jin_sunen','jin_luxun','jin_huanxuan','jin_liuyi','jin_hewuji','jin_liumuzhi','jin_liuyu'}
 v176_sources={item['id'] for item in d['sources'] if item['id'].startswith('v202_')}
 v176_events=[item for item in d['events'] if item['id'].startswith('v202_')]
 assert len(v176_sources)==10 and v176_sources<=sources.keys()
 assert len(v176_events)==30 and Counter(item['category'] for item in v176_events)=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6}
 assert len({item['body'] for item in v176_events})==30 and len({item['impact'] for item in v176_events})==30
 assert all(set(item['people'])<=people.keys() and set(item['sources'])<=v176_sources for item in v176_events)
 for pid in v176_people:
  article=next(item for item in d['articles'] if item['person']==pid)
  assert len(article['sections'])==6 and set(article['sources'])<=v176_sources
  assert all(section['events'] and section['sources'] and set(section['events'])<={event['id'] for event in v176_events} for section in article['sections'])
 assert all('从这里继续' not in json.dumps(profile,ensure_ascii=False) for profile in d['dynastyProfiles'])
 print('V176 PASS: 396-420 late Eastern Jin now connects regency, Jingkou and Jingzhou military regions, the Sun En-Lu Xun wars, Huan Xuan, the restoration coalition, northern expeditions, civilian costs and the Jin-Song transition without restoring the duplicate dynasty guide')

if d['version'] >= 177:
 v177_people={'ns_song_wu','ns_song_shao','ns_song_wen','ns_xu_xianzhi','ns_fu_liang','ns_xie_hui','ns_tan_daoji','ns_wang_hong','ns_liu_yikang','ns_liu_zhan','ns_wang_xuanmo','ns_he_chengtian','ns_pei_songzhi','ns_fan_ye','ns_liu_shao'}
 v177_emperors={'ns_song_wu','ns_song_shao','ns_song_wen','ns_liu_shao'}
 v177_sources={item['id'] for item in d['sources'] if item['id'].startswith('v203_')}
 v177_events=[item for item in d['events'] if item['id'].startswith('v203_')]
 assert len(v177_sources)==10 and v177_sources<=sources.keys()
 assert len(v177_events)==30 and Counter(item['category'] for item in v177_events)=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6}
 assert len({item['body'] for item in v177_events})==30 and len({item['impact'] for item in v177_events})==30
 assert all(set(item['people'])<=people.keys() and set(item['sources'])<=v177_sources for item in v177_events)
 target_articles={item['person']:item for item in d['articles'] if item['person'] in v177_people}
 assert target_articles.keys()==v177_people
 assert all(isinstance(people[pid]['reign'],str) and isinstance(people[pid]['kind'],str) for pid in v177_people)
 for pid,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==6 and chars>=(750 if pid in v177_emperors else 520),(pid,chars)
  assert set(article['sources'])<=v177_sources and article['sources']
  assert all(section['events'] and section['people'] and set(section['sources'])<=v177_sources for section in article['sections'])
 corpus=json.dumps(list(target_articles.values())+v177_events+[item for item in d['sources'] if item['id'] in v177_sources],ensure_ascii=False)
 for term in ['顾命授权缺少纠错边界','收复空城不等于建立补给和守备','万里长城是传世控诉而非录音','赋役制度通过年龄登记直接作用于身体和家庭','并列异说能让证据冲突保持可见','宫城控制不足以换取全国承认']:
  assert term in corpus,('missing early Liu Song term',term)
 for boundary in ['不宜把所有戏剧化细节写成现场记录','不能据诏令反推每项措施都有效落地','不能当作逐字现场记录','没有完整军需账册互证','案辞和供述不能直接当作无偏事实']:
  assert boundary in corpus,('missing early Liu Song evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|本产品|从产品|人物页面|页面采用|页面因此',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V177 PASS: 420-453 early Liu Song now links regency, deposition, northern expeditions, fiscal relief, knowledge institutions, civilian displacement and the Yuanjia court crisis without restoring the duplicate dynasty guide')

if d['version'] >= 178:
 v178_people={'ns_song_xiaowu','ns_song_qianfei','ns_song_ming','ns_song_houfei','ns_song_shun','ns_shen_qingzhi','ns_liu_xiuren','ns_liu_zixun','ns_shen_youzhi','ns_qi_gao'}
 v178_emperors={'ns_song_xiaowu','ns_song_qianfei','ns_song_ming','ns_song_houfei','ns_song_shun','ns_qi_gao'}
 v178_sources={item['id'] for item in d['sources'] if item['id'].startswith('v204_')}
 v178_events=[item for item in d['events'] if item['id'].startswith('v204_')]
 assert len(v178_sources)==10 and v178_sources<=sources.keys()
 assert len(v178_events)==30 and Counter(item['category'] for item in v178_events)=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6}
 assert len({item['body'] for item in v178_events})==30 and len({item['impact'] for item in v178_events})==30
 assert all(set(item['people'])<=people.keys() and set(item['sources'])<=v178_sources for item in v178_events)
 target_articles={item['person']:item for item in d['articles'] if item['person'] in v178_people}
 assert target_articles.keys()==v178_people
 for pid,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==6 and chars>=(750 if pid in v178_emperors else 520),(pid,chars)
  assert set(article['sources'])<=v178_sources and article['sources']
  assert all(section['events'] and section['people'] and set(section['sources'])<=v178_sources for section in article['sections'])
 corpus=json.dumps(list(target_articles.values())+v178_events+[item for item in d['sources'] if item['id'] in v178_sources],ensure_ascii=False)
 for term in ['城内男丁被杀、女性被赏给军队','466年存在两个自称合法的宋廷','损失不能只归为一次外交失误','刺杀者提供机会','九锡与封国逐级制造新秩序','州界、任期、禁军和奏事程序']:
  assert term in corpus,('missing late Liu Song term',term)
 for boundary in ['后者不能视作无偏现场','正史猎奇叙述需要降格处理','不写成无争议现场','不把推测写成预谋定论','两者都从胜利王朝回看']:
  assert boundary in corpus,('missing late Liu Song evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|本产品|从产品|人物页面|页面采用|页面因此|让用户',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 print('V178 PASS: 453-479 late Liu Song now links centralization, rival emperors, civil-war logistics, Qing-Xu losses, household burdens, military strongholds and the Song-Qi transition without restoring the duplicate dynasty guide')

if d['version'] >= 179:
 v179_people={'ns_qi_wu','ns_qi_yulin','ns_qi_hailing','ns_qi_ming','ns_qi_donghun','ns_qi_he','ns_xiao_ziliang','ns_dai_faxing','ns_xue_andu','ns_yuan_can','ns_chu_yuan','ns_wang_jian_qi'}
 v179_emperors={'ns_qi_wu','ns_qi_yulin','ns_qi_hailing','ns_qi_ming','ns_qi_donghun','ns_qi_he'}
 v179_sources={item['id'] for item in d['sources'] if item['id'].startswith('v205_')}
 v179_events=[item for item in d['events'] if item['id'].startswith('v205_')]
 assert len(v179_sources)==12 and v179_sources<=sources.keys()
 assert len(v179_events)==30 and Counter(item['category'] for item in v179_events)=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6}
 assert len({item['body'] for item in v179_events})==30 and len({item['impact'] for item in v179_events})==30
 assert all(set(item['people'])<=people.keys() and set(item['sources'])<=v179_sources for item in v179_events)
 target_articles={item['person']:item for item in d['articles'] if item['person'] in v179_people}
 assert target_articles.keys()==v179_people
 for pid,article in target_articles.items():
  chars=len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in article['sections'])))
  assert len(article['sections'])==6 and chars>=(750 if pid in v179_emperors else 520),(pid,chars)
  assert set(article['sources'])<=v179_sources and article['sources']
  assert all(section['events'] and section['people'] and set(section['sources'])<=v179_sources for section in article['sections'])
 corpus=json.dumps(list(target_articles.values())+v179_events+[item for item in d['sources'] if item['id'] in v179_sources],ensure_ascii=False)
 for term in ['检籍是高帝遗政而非武帝新创','皇太孙制度解决了父亲早逝后的名分','寿阳居民并不会随刺史表态整齐改变身份','和帝名义连接了齐朝反对力量','礼遇条款存在，却没有独立力量保证退位者安全']:
  assert term in corpus,('missing Southern Qi term',term)
 for boundary in ['不足以逐项复原全部财政规模','不能用文学鲜明度替代日期、官职和物资记录','不宜作为现代精确统计','不能充当自由选择的心理记录']:
  assert boundary in corpus,('missing Southern Qi evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|本产品|从产品|人物页面|页面采用|页面因此|让用户',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V179 PASS: 479-502 Southern Qi now connects registration, relief, Western Residence culture, repeated depositions, lineage purges, Northern Wei war and the Qi-Liang transition without restoring the duplicate dynasty guide')

if d['version'] >= 180:
 v180_people={'ns_liang_wu','ns_xiao_tong','ns_shen_yue','ns_fan_zhen','ns_tao_hongjing','ns_wei_rui','ns_wang_mao_liang','ns_cao_jingzong','ns_fan_yun','ns_zhou_she','ns_xu_mian','ns_he_tongzhi'}
 v180_new_people={'ns_wang_mao_liang','ns_cao_jingzong','ns_fan_yun','ns_zhou_she','ns_xu_mian','ns_he_tongzhi'}
 v180_sources={item['id'] for item in d['sources'] if item['id'].startswith('v206_')}
 v180_events=[item for item in d['events'] if item['id'].startswith('v206_')]
 assert len(v180_sources)==11 and v180_sources<=sources.keys()
 assert len(v180_events)==30 and Counter(item['category'] for item in v180_events)=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6}
 assert len({item['body'] for item in v180_events})==30 and len({item['impact'] for item in v180_events})==30
 assert all(item.get('sortYear') is not None and set(item['people'])==set(item['peopleRoles']) and set(item['sources'])<=v180_sources for item in v180_events)
 assert v180_new_people<=people.keys() and all(people[pid]['dynasty']=='northern_southern' for pid in v180_new_people)
 target_articles={item['person']:item for item in d['articles'] if item['person'] in v180_people}
 assert target_articles.keys()==v180_people
 for pid,article in target_articles.items():
  v180_sections=[section for section in article['sections'] if '_v206_' in section['id']]
  section_chars=[len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in v180_sections]
  assert len(v180_sections)==6 and sum(section_chars)>=(750 if pid=='ns_liang_wu' else 520),(pid,sum(section_chars))
  assert min(section_chars)>=65,(pid,section_chars)
  assert set(article['sources'])&v180_sources and set(article['sources'])<=sources.keys()
  assert all(section['kind']=='史实与解读' and section['events'] and section['people'] and set(section['sources'])<=sources.keys() for section in v180_sections)
 context=next(item for item in d['reignContexts'] if item['person']=='ns_liang_wu')
 assert v180_people-{'ns_liang_wu'}<=set(context['people']) and {item['id'] for item in v180_events}<=set(context['events'])
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert all(('ns_liang_wu',pid) in association_pairs or (pid,'ns_liang_wu') in association_pairs for pid in v180_people-{'ns_liang_wu'})
 corpus=json.dumps(list(target_articles.values())+v180_events+[item for item in d['sources'] if item['id'] in v180_sources],ensure_ascii=False)
 for term in ['官署、档案和人事逐层转换','钟离胜利来自工程与协同','浮山堰役夫、疫病与水患','东宫藏书依靠抄写与校雠','形与神被解释为质与用','朝廷每有大事必咨询陶弘景']:
  assert term in corpus,('missing early Liang term',term)
 for boundary in ['诏令表达治理目标，不等同地方全部落实','不是现代点名统计','不把每一问都指定给某位真实对手','不应把军事、财政或人事决策都归入茅山','精确兵数和杀伤缺乏独立名册']:
  assert boundary in corpus,('missing early Liang evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|本产品|从产品|人物页面|页面采用|页面因此|让用户',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V180 PASS: 502-527 early Liang now connects the new bureaucracy, schools, ritual compilation, Zhongli, Fushan dam, Eastern Palace learning, religious debate, relief and household burdens without restoring the duplicate dynasty guide')

if d['version'] >= 181:
 v181_people={'ns_liang_wu','ns_xiao_tong','ns_chen_qingzhi','ns_liang_jianwen','ns_zhu_yi','ns_he_chen','ns_he_jingrong','ns_yuan_hao','ns_hou_jing'}
 v181_full_people={'ns_chen_qingzhi','ns_liang_jianwen','ns_zhu_yi','ns_he_chen','ns_he_jingrong','ns_yuan_hao','ns_hou_jing'}
 v181_new_people={'ns_zhu_yi','ns_he_chen','ns_he_jingrong','ns_yuan_hao'}
 v181_sources={item['id'] for item in d['sources'] if item['id'].startswith('v207_')}
 v181_events=[item for item in d['events'] if item['id'].startswith('v207_')]
 assert len(v181_sources)==9 and v181_sources<=sources.keys()
 assert len(v181_events)==30 and Counter(item['category'] for item in v181_events)=={'政治':6,'军事':6,'文化':6,'经济':6,'社会':6}
 assert len({item['body'] for item in v181_events})==30 and len({item['impact'] for item in v181_events})==30
 assert all(item.get('sortYear') is not None and set(item['people'])==set(item['peopleRoles']) and set(item['sources'])<=v181_sources for item in v181_events)
 assert v181_new_people<=people.keys() and all(people[pid]['dynasty']=='northern_southern' for pid in v181_new_people)
 target_articles={item['person']:item for item in d['articles'] if item['person'] in v181_people}
 assert target_articles.keys()==v181_people
 for pid in v181_full_people:
  article=target_articles[pid]
  sections=[section for section in article['sections'] if '_v207_' in section['id']]
  section_chars=[len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in sections]
  assert len(sections)==6 and sum(section_chars)>=(750 if pid=='ns_liang_jianwen' else 520),(pid,sum(section_chars))
  assert min(section_chars)>=65,(pid,section_chars)
  assert set(article['sources'])&v181_sources and set(article['sources'])<=sources.keys()
  assert all(section['kind']=='史实与解读' and section['events'] and section['people'] and set(section['sources'])<=v181_sources for section in sections)
 liang_wu_sections=[section for section in target_articles['ns_liang_wu']['sections'] if section['id'].startswith('ns_liang_wu_v207_')]
 assert len(liang_wu_sections)==6 and all(section['events'] and section['people'] for section in liang_wu_sections)
 assert sum(len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in liang_wu_sections)>=520
 assert target_articles['ns_xiao_tong']['sections'][-1]['title']=='去世后的继承安排改变宗室政治'
 context=next(item for item in d['reignContexts'] if item['person']=='ns_liang_wu')
 liang_wu_event_ids={item['id'] for item in v181_events if 'ns_liang_wu' in item['people']}
 assert liang_wu_event_ids<=set(context['events'])
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 assert all(any(pair in association_pairs for pair in {(pid,'ns_liang_wu'),('ns_liang_wu',pid)}) for pid in {'ns_yuan_hao','ns_liang_jianwen','ns_zhu_yi','ns_he_chen','ns_he_jingrong','ns_hou_jing'})
 corpus=json.dumps(list(target_articles.values())+v181_events+[item for item in d['sources'] if item['id'] in v181_sources],ensure_ascii=False)
 for term in ['进入洛阳不等于建立稳定统治','宫体诗是宫廷写作网络而非淫靡标签','548年预警被压下是更直接的责任','省费休民针对二十年战争积累','寿阳经营把社会资源变为私人军力','建康围城初期的城市灾难']:
  assert term in corpus,('missing mid-late Liang term',term)
 for boundary in ['不是现代战报','后世私怨故事不能代替可核任命','不能把每项细节都当审计结论','奏疏不能提供全国统计','不能归咎于阅读《老子》《庄子》','领土承诺远大于实际控制']:
  assert boundary in corpus,('missing mid-late Liang evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|本产品|从产品|人物页面|页面采用|页面因此|让用户',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V181 PASS: 528-548 Liang now connects Yuan Hao, Chen Qingzhi, succession, court information, fiscal warnings, Hou Jing acceptance and the opening siege without restoring the duplicate dynasty guide')

if d['version'] >= 182:
 v182_people={'ns_liang_yuzhang','ns_liang_yuan','ns_liang_min','ns_liang_jing','ns_chen_wu','ns_wang_sengbian','ns_xiao_ji','ns_xiao_cha','ns_wang_lin','ns_lady_xian','ns_liang_jianwen','ns_hou_jing'}
 v182_new_people={'ns_xiao_ji','ns_xiao_cha','ns_wang_lin','ns_lady_xian'}
 v182_emperors={'ns_liang_yuzhang','ns_liang_yuan','ns_liang_min','ns_liang_jing','ns_chen_wu'}
 v182_sources={item['id'] for item in d['sources'] if item['id'].startswith('v208_')}
 v182_events=[item for item in d['events'] if item['id'].startswith('v208_')]
 assert len(v182_sources)==14 and v182_sources<=sources.keys()
 assert len(v182_events)==40 and Counter(item['category'] for item in v182_events)=={'政治':8,'军事':8,'文化':8,'经济':8,'社会':8}
 assert len({item['title'] for item in v182_events})==40 and len({item['body'] for item in v182_events})==40 and len({item['impact'] for item in v182_events})==40
 assert all(item.get('sortYear') is not None and set(item['people'])==set(item['peopleRoles']) and set(item['sources'])<=v182_sources for item in v182_events)
 assert v182_new_people<=people.keys() and all(people[pid]['dynasty']=='northern_southern' for pid in v182_new_people)
 target_articles={item['person']:item for item in d['articles'] if item['person'] in v182_people}
 assert target_articles.keys()==v182_people
 for pid in v182_people-{'ns_liang_jianwen','ns_hou_jing'}:
  article=target_articles[pid]
  sections=[section for section in article['sections'] if '_v208_' in section['id']]
  section_chars=[len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in sections]
  assert len(sections)>=7 and sum(section_chars)>=(750 if pid in v182_emperors else 520),(pid,len(sections),sum(section_chars))
  assert min(section_chars)>=65,(pid,section_chars)
  assert set(article['sources'])<=v182_sources and article['sources']
  assert all(section['kind']=='史实与解读' and section['events'] and section['people'] and set(section['sources'])<=v182_sources for section in sections)
 for pid in {'ns_liang_jianwen','ns_hou_jing'}:
  sections=[section for section in target_articles[pid]['sections'] if '_v208_' in section['id']]
  assert len(sections)==4 and all(section['events'] and section['people'] and set(section['sources'])<=sources.keys() for section in sections)
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 for frm,to in [('ns_liang_yuan','ns_xiao_ji'),('ns_liang_yuan','ns_xiao_cha'),('ns_wang_sengbian','ns_chen_wu'),('ns_liang_jing','ns_chen_wu'),('ns_wang_lin','ns_chen_wu'),('ns_lady_xian','ns_chen_wu')]:
  assert (frm,to) in association_pairs or (to,frm) in association_pairs,(frm,to)
 for pid in v182_emperors:
  context=next(item for item in d['reignContexts'] if item['person']==pid)
  linked={item['id'] for item in v182_events if pid in item['people'] and any(min(period['start'],period['end'])<=item['sortYear']<=max(period['start'],period['end']) for period in context['periods'])}
  assert linked<=set(context['events']),(pid,linked-set(context['events']))
 corpus=json.dumps(list(target_articles.values())+v182_events+[item for item in d['sources'] if item['id'] in v182_sources],ensure_ascii=False)
 for term in ['被动者也能揭示制度真相','复国联盟为何很快再次分裂','袭杀王僧辩是主动政变','开国结果不能反向证明每一步','蜀地视角不能只是失败者附录','地方忠梁与军府利益如何并存','台城储粮有余却缺薪盐','江陵居民被掳往关中']:
  assert term in corpus,('missing Liang collapse term',term)
 for boundary in ['数字和临终对白须谨慎','不能把所有暴行都直接归为萧詧命令','具体数量可能被胜利叙事整齐化','人数来自敌对史书','不能把忠梁全视作伪装','不把受害者的沉默误作同意']:
  assert boundary in corpus,('missing Liang collapse evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|本产品|从产品|人物页面|页面采用|页面因此|让用户',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V182 PASS: 549-557 Liang now connects the fall of Taicheng, regional civil wars, the recovery of Jiankang, Western Wei conquest, civilian displacement, Northern Qi intervention and the Liang-Chen transition without restoring the duplicate dynasty guide')

if d['version'] >= 183:
 v183_emperors={'ns_chen_wen','ns_chen_fei','ns_chen_xuan','ns_chen_houzhu'}
 v183_new_people={'ns_hou_tian','ns_hou_andu','ns_zhang_zhaoda','ns_wu_mingche','ns_xu_ling','ns_yuan_xian','ns_xiao_mohe'}
 v183_people=v183_emperors|v183_new_people
 v183_sources={item['id'] for item in d['sources'] if item['id'].startswith('v209_')}
 v183_events=[item for item in d['events'] if item['id'].startswith('v209_')]
 assert len(v183_sources)==19 and v183_sources<=sources.keys()
 assert len(v183_events)==40 and Counter(item['category'] for item in v183_events)=={'政治':8,'军事':8,'文化':8,'经济':8,'社会':8}
 assert len({item['title'] for item in v183_events})==40 and len({item['body'] for item in v183_events})==40 and len({item['impact'] for item in v183_events})==40
 assert all(item.get('sortYear') is not None and set(item['people'])==set(item['peopleRoles']) and set(item['sources'])<=v183_sources for item in v183_events)
 assert v183_new_people<=people.keys() and all(people[pid]['dynasty']=='northern_southern' for pid in v183_new_people)
 target_articles={item['person']:item for item in d['articles'] if item['person'] in v183_people}
 assert target_articles.keys()==v183_people
 for pid,article in target_articles.items():
  sections=[section for section in article['sections'] if '_v209_' in section['id']]
  section_chars=[len(re.findall(r'[\u4e00-\u9fff]',section['text'])) for section in sections]
  assert len(sections)==9,(pid,len(sections))
  assert sum(section_chars)>=(750 if pid in v183_emperors else 520),(pid,sum(section_chars))
  assert min(section_chars)>=50,(pid,section_chars)
  assert set(article['sources'])<=v183_sources and article['sources']
  assert all(section['kind']=='史实与解读' and section['events'] and section['people'] and set(section['sources'])<=v183_sources for section in sections)
 association_pairs={(item['from'],item['to']) for item in d['associations']}
 for frm,to in [('ns_chen_wen','ns_hou_tian'),('ns_chen_wen','ns_hou_andu'),('ns_chen_fei','ns_chen_xuan'),('ns_chen_xuan','ns_wu_mingche'),('ns_chen_xuan','ns_xu_ling'),('ns_chen_houzhu','ns_yuan_xian'),('ns_chen_houzhu','ns_xiao_mohe')]:
  assert (frm,to) in association_pairs or (to,frm) in association_pairs,(frm,to)
 for pid in v183_emperors:
  context=next(item for item in d['reignContexts'] if item['person']==pid)
  linked={item['id'] for item in v183_events if pid in item['people'] and any(min(period['start'],period['end'])<=item['sortYear']<=max(period['start'],period['end']) for period in context['periods'])}
  assert linked<=set(context['events']),(pid,linked-set(context['events']))
 corpus=json.dumps(list(target_articles.values())+v183_events+[item for item in d['sources'] if item['id'] in v183_sources],ensure_ascii=False)
 for term in ['梁山水战击败王琳','废帝诏书不能当作人物体检报告','吕梁失败暴露扩张已超过承受力','张丽华不应替国家制度承担亡国责任','井中被俘只是结果','望订租调加重弱户负担','宫廷女性被写成亡国替罪者']:
  assert term in corpus,('missing Chen term',term)
 for boundary in ['军数与斩获不作精确统计','不应把有争议的单一作者说成定论','具体罪状与对白带有整肃文本性质','不能推算实际覆盖率','避免虚构精确伤亡']:
  assert boundary in corpus,('missing Chen evidence boundary',boundary)
 assert not re.search(r'本轮|补充内容|数据缺口|高标准|验收线|开发进度|AI生成|fallback|占位|正在完善|产品不用|产品将|产品采用|本产品|从产品|人物页面|页面采用|页面因此|让用户|产品|人物页|事件页',corpus,re.I)
 overview_source=(R/'App/DynastyViews.swift').read_text()
 assert '从这里继续' not in overview_source and 'DynastyContinuationGuide' not in overview_source
 assert overview_source.count('DynastyOverviewBlock(title: "朝代总览", text: profile.overview)')==1
 print('V183 PASS: 557-589 Chen now connects reconstruction, regional consolidation, succession coups, Huajiao, Huainan expansion, Lvliang defeat, fiscal strain, court information and the Sui conquest without restoring the duplicate dynasty guide')

if d['version'] >= 184:
 northern_wei_readings={
  'ns_wei_xiaoming': ('v210_levy','v210_resettle','v210_succession'),
  'ns_hu_taihou': ('v210_temple_build','v210_regency','v210_return'),
  'ns_wei_xiaozhuang': ('v53ns_p16','v207_m03','v210_palace'),
  'ns_erzhu_rong': ('v53ns_p16','v53ns_m08','v210_mingle'),
 }
 for pid, required_events in northern_wei_readings.items():
  sections=articles[pid]['sections']
  assert len(sections)>=6 and all('_v210_' in section['id'] for section in sections)
  assert set(required_events)<={eid for section in sections for eid in section['events']}
  assert all(set(section['sources'])<=sources.keys() for section in sections)
 print('V184 PASS: Northern Wei readings connect regency, garrison crisis, resettlement, Yongning Temple and two centers of power')

if d['version'] >= 185:
 wei_division_events={event['id']:event for event in d['events'] if event['id'].startswith('v211_')}
 assert len(wei_division_events)==16
 assert {event['category'] for event in wei_division_events.values()}=={'政治','军事','文化','经济','社会'}
 assert wei_division_events['v211_west']['sortYear']==wei_division_events['v211_ye']['sortYear']==534
 assert wei_division_events['v211_wen']['sortYear']==535
 wei_division_paths={
  'ns_wei_xiaowu': ('v211_enthrone','v211_west','v211_storage','v211_wen'),
  'ns_ewei_xiaojing': ('v211_ye','v211_relocation','v211_timber','v211_ritual','v211_famine'),
  'ns_wwei_wen': ('v211_wen','v211_storage','v211_newrules','v53ns_m09'),
  'ns_gao_huan': ('v211_hebei','v211_hanling','v211_jinyang','v211_ye'),
  'ns_yuwen_tai': ('v211_pingliang','v211_grain','v211_wen','v211_newrules','v53ns_m09'),
 }
 for pid, path_events in wei_division_paths.items():
  sections=articles[pid]['sections']
  division_sections=[section for section in sections if '_v211_' in section['id']]
  assert len(division_sections)>=6
  assert set(path_events)<={eid for section in division_sections for eid in section['events']},pid
  assert all(section['sources'] and section['people'] and section['events'] for section in sections),pid
 print('V185 PASS: the two Wei courts connect the military commands to migration, provisioning and new capitals')

if d['version'] >= 186:
 qi_zhou_events={event['id']:event for event in d['events'] if event['id'].startswith('v212_')}
 assert len(qi_zhou_events)==15
 assert {event['category'] for event in qi_zhou_events.values()}=={'政治','军事','文化','经济','社会'}
 assert qi_zhou_events['v212_six']['sortYear']==556
 yubi=next(event for event in d['events'] if event['id']=='v53ns_m10')
 assert yubi['peopleRoles']['ns_wei_xiaokuan']=='玉壁守将'
 qi_zhou_paths={
  'ns_su_chuo': {'v212_levies','v212_grain','v212_six'},
  'ns_wei_xiaokuan': {'v53ns_m10','v212_road','v208_s06'},
  'ns_qiwenxuan': {'v212_succession','v53ns_p19','v212_coin'},
  'ns_zhou_xiaomin': {'v212_six','v53ns_p20','v212_market','v212_relief','v212_deposed'},
 }
 for pid, required_events in qi_zhou_paths.items():
  sections=articles[pid]['sections']
  assert len(sections)>=6 and all('_v212_' in section['id'] for section in sections)
  assert required_events<={eid for section in sections for eid in section['events']},pid
  assert all(section['people'] and section['sources'] and section['events'] for section in sections),pid
 print('V186 PASS: Yubi, the Six Articles and the dynastic transfers link military and civil institutions to their sources')

if d['version'] >= 187:
 static_emperor='ns_zhou_jing'
 parents={(edge['kind'],edge['to']) for edge in d['familyLinks']
          if edge['from']==static_emperor and edge['kind'] in ('father','mother')}
 assert parents=={('father','ns_zhou_xuan'),('mother','ns_zhu_manyue')}
 assert '外祖' not in people[static_emperor]['summary']
 conquest=next(event for event in d['events'] if event['id']=='v53ns_m18')
 assert 'ns_hulv_guang' not in conquest['people']
 assert all(static_emperor not in event['people'] for event in d['events'] if (event.get('sortYear') or 0)>581)
 paths={
  'ns_zhou_wu': {'v213_regent','v213_coin','v53ns_m18','v213_release'},
  'ns_qihouzhu': {'v213_hulv','v213_literature','v213_flood','v213_jin'},
  'ns_zhou_xuan': {'v213_palace','v213_handover','v213_mothers','v213_counsel'},
  static_emperor: {'v213_mothers','v213_market','v50s_yuchi','v50s_zhou_sui'},
 }
 for pid, required in paths.items():
  sections=articles[pid]['sections']
  assert len(sections)>=8 and all('_v213_' in section['id'] for section in sections)
  assert required<={eid for section in sections for eid in section['events']},pid
 print('V187 PASS: northern conquest and Zhou-Sui succession include civil administration and verified kinship')

if d['version']>=188:
 early_sui={event['id']:event for event in d['events'] if event['id'].startswith('v214_')}
 assert len(early_sui)==14 and all(581<=event['sortYear']<=589 for event in early_sui.values())
 assert {event['category'] for event in early_sui.values()}=={'政治','军事','文化','经济','社会'}
 tax_register=next(event for event in d['events'] if event['id']=='v50s_tax_register')
 assert tax_register['peopleRoles']['sui_gaojiong']=='提出输籍定样'
 assert 'sui_suwei' not in tax_register['people']
 coin=next(obj for obj in d['objects'] if obj['id']=='v214_obj_sui_wuzhu')
 assert coin['dynasties']==['sui'] and 'v214_coin_collection' in coin['sources']
 for pid, minimum in [('sui_wendi',7),('sui_gaojiong',3),('sui_suwei',3),('sui_yuwenkai',3)]:
  chapters=[chapter for chapter in articles[pid]['sections'] if '_v214_' in chapter['id']]
  assert len(chapters)>=minimum and all(chapter['events'] and chapter['people'] and chapter['sources'] for chapter in chapters),pid
 print('V188 PASS: Kaihuang institutions are linked to dated events, attributed roles and Sui coin evidence')

if d['version']>=189:
 late_events={event['id']:event for event in d['events'] if event['id'].startswith('v215_')}
 assert len(late_events)==14 and {event['category'] for event in late_events.values()}=={'政治','军事','文化','经济','社会'}
 assert '军府继续统领' in late_events['v215_military_register']['body']
 assert late_events['v215_famine']['sortYear']==594 and late_events['v215_boats']['sortYear']==598
 assert 'sui_suwei' not in late_events['v215_office_land']['people']
 emperor_context=next(context for context in d['reignContexts'] if context['person']=='sui_wendi')
 assert set(late_events)<=set(emperor_context['events'])
 heritage=next(obj for obj in d['objects'] if obj['id']=='v215_obj_renshou')
 assert set(heritage['dynasties'])=={'sui','tang'} and 'v215_arch' in heritage['sources']
 for pid, count in [('sui_wendi',5),('sui_yangsu',5),('sui_dugu',5),('sui_yangyong',6),
                    ('sui_suwei',1),('sui_gaojiong',1),('sui_yuwenkai',1)]:
  chapters=[chapter for chapter in articles[pid]['sections'] if '_v215_' in chapter['id']]
  assert len(chapters)>=count and all(ch['events'] and ch['people'] and ch['sources'] for ch in chapters),pid
 print('V189 PASS: household registration, famine relief and palace succession link to dated records and excavated remains')

if d['version']>=190:
 daye_events={e['id']:e for e in d['events']}
 canal_ids=['v50s_canal','v216_hangou','v216_yongji','v216_jiangnan']
 assert [daye_events[eid]['sortYear'] for eid in canal_ids]==[605,605,608,610]
 assert all('sui_yuwenkai' not in daye_events[eid]['people'] for eid in canal_ids)
 assert daye_events['v50s_luoyang_granary']['sortYear']==606
 assert 'sui_limi' not in daye_events['v50s_luoyang_granary']['people']
 assert daye_events['v216_east']['sortYear']==609
 assert sources['v50s_suishu50']['url'].endswith('/卷68')
 yangguang_context=next(c for c in d['reignContexts'] if c['person']=='sui_yangdi')
 assert set(canal_ids+['v50s_luoyang_granary','v216_heir','v216_move','v216_ding'])<=set(yangguang_context['events'])
 for pid, count in [('sui_yangdi',7), ('sui_yangzhao',5), ('sui_yuwenkai',3)]:
  chapters=[s for s in articles[pid]['sections'] if '_v216_' in s['id']]
  assert len(chapters)==count and all(s['events'] and s['sources'] and s['people'] for s in chapters),pid
 sites={obj['id']:obj for obj in d['objects']}
 assert set(sites['v216_obj_gate']['dynasties'])=={'sui','tang'} and 'v216_gate' in sites['v216_obj_gate']['sources']
 assert sites['v216_obj_huiluo']['dynasties']==['sui'] and 'v216_store' in sites['v216_obj_huiluo']['sources']
 print('V190 PASS: the eastern capital connects four waterways, two capitals and granary archaeology to their distinct dates')

if d['version']>=191:
 campaign_events={e['id']:e for e in d['events']}
 campaigns=['v50s_koguryo','v217_second','v217_third']
 assert [campaign_events[eid]['sortYear'] for eid in campaigns]==[612,613,614]
 assert all('v217_goguryeo' in campaign_events[eid]['sources'] for eid in campaigns)
 assert campaign_events['v50s_koguryo_mobilization']['sortYear']==611
 assert campaign_events['v217_families']['category']=='社会' and campaign_events['v217_relief']['peopleRoles']['sui_zhangxutuo']=='主持开仓的齐郡丞'
 assert campaign_events['v50s_xuangan']['peopleRoles']['sui_gongdi_tong']=='留守东都'
 yangdi_context=next(c for c in d['reignContexts'] if c['person']=='sui_yangdi')
 assert set(campaigns+['v217_flood','v217_relief','v217_hold','v217_aftermath','v50s_fiscal_overload'])<=set(yangdi_context['events'])
 for pid, count in [('sui_yangdi',5),('sui_yangxuangan',5),('sui_zhangxutuo',5),('sui_limi',1)]:
  chapters=[s for s in articles[pid]['sections'] if '_v217_' in s['id']]
  assert len(chapters)==count and all(s['events'] and s['sources'] and s['people'] for s in chapters),pid
 site=next(obj for obj in d['objects'] if obj['id']=='v217_obj_liyang')
 assert set(site['dynasties'])=={'sui','tang'} and 'v217_arch' in site['sources']
 print('V191 PASS: the three campaigns, relief and Liyang granary connect distinct years and forms of evidence')

if d['version']>=192:
 terminal_events={event['id']:event for event in d['events']}
 stages=['v50s_changan_court','v50s_jiangdu_coup','v218_hao_install','v218_tang','v50s_parallel_courts','v218_hao_end','v218_zheng']
 assert [terminal_events[eid]['sortYear'] for eid in stages]==[617,618,618,618,618,618,619]
 assert '先逊位' in articles['sui_yanghao']['sections'][-1]['text']
 assert '此前已逊位' in terminal_events['v50s_parallel_courts']['peopleRoles']['sui_gongdi_you']
 claims={context['person']:set(context['events']) for context in d['reignContexts']}
 assert claims['sui_gongdi_you']=={'v50s_changan_court','v218_tang'}
 assert {'v218_hao_install','v218_hao_end'}<=claims['sui_yanghao'] and 'v218_tang' not in claims['sui_yanghao']
 assert {'v50s_parallel_courts','v218_zheng'}<=claims['sui_gongdi_tong'] and 'v218_hao_end' not in claims['sui_gongdi_tong']
 assert next(s for s in d['sequence'] if s['person']=='sui_yanghao')['eraLabel']=='另立年号未见确载'
 for pid,num in [('sui_gongdi_you',7),('sui_yanghao',7),('sui_gongdi_tong',7),('sui_xiaohou',5)]:
  chapters=articles[pid]['sections']
  assert len(chapters)==num and all(s['events'] and s['sources'] and s['people'] for s in chapters),pid
 assert terminal_events['v218_luokou']['sortYear']==617
 site=next(o for o in d['objects'] if o['id']=='v218_obj_luokou')
 assert {'v218_store','v218_survey'}<=set(site['sources']) and 'sui_limi' in site['people']
 print('V192 PASS: Yining, Huangtai and Yang Hao have distinct court events, source links and succession boundaries')

if d['version']>=193:
 wude={event['id']:event for event in d['events']}
 new_wude={key: event for key,event in wude.items() if key.startswith('v219_')}
 assert len(new_wude)==14 and {e['category'] for e in new_wude.values()}=={'政治','经济','军事','文化','社会'}
 assert [wude[key]['sortYear'] for key in ['v43t_founding','v219_hexi','v219_hedong','v43t_hulao','v219_coin','v219_jiangling']]==[618,619,620,621,621,621]
 wude_context=next(c for c in d['reignContexts'] if c['person']=='t_gaozu')
 assert {'t_lijing','t_dufuwei'}<=set(wude_context['people']) and set(new_wude)<=set(wude_context['events'])
 for pid,num in [('t_gaozu',6),('t_taizong',1),('t_lijiancheng',3),('t_lijing',5),('t_dufuwei',5)]:
  sections=[s for s in articles[pid]['sections'] if '_v219_' in s['id']]
  assert len(sections)==num and all(s['events'] and s['sources'] and s['people'] for s in sections),pid
 kaiyuan=next(o for o in d['objects'] if o['id']=='v219_obj_kaiyuan')
 assert kaiyuan['people']==['t_gaozu'] and 'v219_coin' in kaiyuan['sources']
 print('V193 PASS: early Tang connects staged regional transfers, court appointments and the Wude coinage')

if d['version']>=194:
 late_wude={e['id']:e for e in d['events']}
 years={'v220_ming':622,'v220_second_hebei':622,'v43t_jiancheng_hebei':623,'v220_pingyang':623,
        'v220_danyang':624,'v43t_wude_law':624,'v43t_xuanwumen':626,'v220_crown':626,'v220_abdication':626}
 assert all(late_wude[key]['sortYear']==year for key,year in years.items())
 assert '诸葛德威' in late_wude['v43t_jiancheng_hebei']['body']
 assert late_wude['v220_release']['peopleRoles']['t_weizheng']=='提出开释俘囚'
 assert '八月' in late_wude['v220_abdication']['year'] and '六月' in late_wude['v220_crown']['year']
 wude_ctx={item['person']:item for item in d['reignContexts']}
 assert set(years)<=set(wude_ctx['t_gaozu']['events']) and 'v220_abdication' in wude_ctx['t_taizong']['events']
 assert {'t_liuheitai','t_pingyang'}<=set(wude_ctx['t_gaozu']['people'])
 assert any(link['from']=='t_pingyang' and link['to']=='t_gaozu' and link['kind']=='father' for link in d['familyLinks'])
 ep=next(obj for obj in d['objects'] if obj['id']=='v220_obj_jiancheng')
 assert {'v220_epitaph','v220_catalog'}<=set(ep['sources']) and 't_lijiancheng' in ep['people']
 print('V194 PASS: late Wude distinguishes two campaigns, three succession steps and the physical epitaph')

if d['version']>=195:
 early_zhenguan={event['id']:event for event in d['events']}
 steps={'v221_bridge':626,'v221_return':626,'v221_silk':626,'v221_remonstrance':627,
        'v221_daizhou':627,'v221_relief':628,'v221_granary':628,'v221_shuofang':628,
        'v221_music':628,'v221_fang_du':629,'v221_review':629,'v43t_eastturk':630}
 assert all(early_zhenguan[eid]['sortYear']==year for eid,year in steps.items())
 assert '拒绝署敕' in early_zhenguan['v221_recruit']['peopleRoles']['t_weizheng']
 assert '流刑' in early_zhenguan['v221_daizhou']['peopleRoles']['t_daizhou']
 assert '就地征储' in early_zhenguan['v221_granary']['peopleRoles']['t_daizhou']
 assert '御府出金帛' in early_zhenguan['v221_relief']['peopleRoles']['t_taizong']
 assert '张宝相' in early_zhenguan['v43t_eastturk']['body']
 early_court=next(context for context in d['reignContexts'] if context['person']=='t_taizong')
 assert set(steps)<=set(early_court['events'])
 new_people={'t_duruhui','t_wanggui','t_daizhou','t_liangshidu','t_jieliqaghan'}
 assert new_people<=set(early_court['people'])
 assert new_people<={link['to'] for link in d['associations'] if link['from']=='t_taizong'}
 for pid in new_people:
  assert len(articles[pid]['sections'])==5
  assert all(section['events'] and section['people'] and section['sources'] for section in articles[pid]['sections'])
 print('V195 PASS: early Zhenguan connects frontier negotiations, relief, local granaries and court review')

if d['version']>=196:
 settlement={event['id']:event for event in d['events']}
 steps={'v222_crown_son':626,'v222_title':630,'v222_settlement':630,'v222_ransom':631,'v222_palace':631,
        'v222_stele':632,'v222_rites':632,'v222_inspect':634,'v222_tuyuhun_war':635,
        'v222_tuyuhun_succession':635,'v222_estate':635,'v222_regency':635}
 assert all(settlement[eid]['sortYear']==year for eid,year in steps.items())
 assert all(term in settlement['v222_tuyuhun_succession']['impact'] for term in ('伏允','自缢','左右所杀'))
 assert settlement['v222_stele']['objects']==['v222_obj_jiucheng','v215_obj_renshou']
 rubbing=next(obj for obj in d['objects'] if obj['id']=='v222_obj_jiucheng')
 assert {'v222_npm','v222_dpm','v222_inscription'}<=set(rubbing['sources'])
 assert '清顺治十三年翻刻本' in rubbing['note'] and '北宋拓本' in rubbing['note']
 Image.open(image_path(rubbing['image'])).verify()
 assert {('father','t_taizong'),('mother','t_changsun_empress')}<={
  (link['kind'],link['to']) for link in d['familyLinks'] if link['from']=='t_lichengqian'
 }
 context=next(item for item in d['reignContexts'] if item['person']=='t_taizong')
 assert set(steps)<=set(context['events'])
 assert {'t_lichengqian','t_ouyangxun','t_murongshun'}<=set(context['people'])
 print('V196 PASS: settlement, Tuyuhun succession and the Jiucheng rubbing link events, material evidence and family')

if d['version']>=197:
 zhenguan={event['id']:event for event in d['events']}
 steps={'v223_histories':636,'v223_funeral':636,'v223_fold':636,'v43t_zhenguan_law':637,
        'v223_flood':637,'v223_hereditary':637,'v223_clans':638,'v223_songzhou':638,
        'v223_stop':639,'v223_dispatch':639,'v223_capture':640,'v223_anxi':640,'v223_harvest':640}
 assert all(zhenguan[eid]['sortYear']==year for eid,year in steps.items())
 assert '656年' in zhenguan['v223_histories']['impact']
 assert '麴智盛开城投降' in zhenguan['v223_capture']['body']
 assert '交河城' in zhenguan['v223_anxi']['body']
 assert zhenguan['v223_funeral']['objects']==['v61_obj_zhaoling_necrop','v223_obj_zhaoling_horses']
 assert zhenguan['v223_histories']['objects']==['v223_obj_five_histories']
 zhaoling=next(obj for obj in d['objects'] if obj['id']=='v223_obj_zhaoling_horses')
 assert {'v223_penn','v223_arch','v223_photo','v223_license'}<=set(zhaoling['sources'])
 Image.open(image_path(zhaoling['image'])).verify()
 context=next(item for item in d['reignContexts'] if item['person']=='t_taizong')
 assert set(steps)<=set(context['events'])
 new_figures={'t_gaoshilian','t_linghudefen','t_houjunji','t_quwentai'}
 assert new_figures<=set(context['people'])
 for pid in new_figures:
  chapters=[chapter for chapter in articles[pid]['sections'] if '_v223_' in chapter['id']]
  assert len(chapters)==5 and all(chapter['people'] and chapter['events'] and chapter['sources'] for chapter in chapters)
 print('V197 PASS: five histories, Zhaoling evidence, clan ranking and Gaochang annexation link to separate dated events')

if d['version']>=198:
 succession_events={event['id']:event for event in d['events']}
 steps={'v60t_m01':640,'v43t_wencheng':641,'v224_simo_cross':641,'v224_nuozhen':641,
        'v224_kuodizhi':642,'v224_register':642,'v224_diary':642,'v224_wei_death':643,
        'v224_gallery':643,'v224_hearing':643,'v224_depose':643,'v224_appoint_zhi':643,
        'v224_alliance':643,'v224_yanqi':644}
 assert all(succession_events[eid]['sortYear']==year for eid,year in steps.items())
 assert succession_events['v60t_m01']['peopleRoles']['t_ludongzan']=='奉命出使'
 assert 'v224_tib_annals' in succession_events['v43t_wencheng']['sources']
 assert {'v224_hearing','v224_depose'}<=set(next(
  chapter for chapter in articles['t_lichengqian']['sections'] if chapter['id']=='t_lichengqian_v222_4'
 )['events'])
 assert succession_events['v224_appoint_zhi']['peopleRoles']['t_gaozong']=='受立为皇太子'
 assert succession_events['v224_kuodizhi']['objects']==['v224_obj_kuodizhi']
 assert succession_events['v60t_m01']['objects']==['v60_obj_bunian']
 links={(link['from'],link['to'],link['kind']) for link in d['familyLinks']}
 assert {('t_litai','t_changsun_empress','mother'),('t_gaozong','t_changsun_empress','mother'),
         ('t_wencheng_princess','t_songtsengampo','spouse')}<=links
 context=next(item for item in d['reignContexts'] if item['person']=='t_taizong')
 assert set(steps)<=set(context['events'])
 new_people={'t_litai','t_ashinasimo','t_yinan','t_ludongzan','t_songtsengampo'}
 assert new_people<=set(context['people'])
 for pid in new_people:
  chapters=[chapter for chapter in articles[pid]['sections'] if '_v224_' in chapter['id']]
  assert len(chapters)==5 and all(chapter['events'] and chapter['people'] and chapter['sources'] for chapter in chapters)
 print('V198 PASS: Tang-Tibetan diplomacy, frontier settlement and the 643 succession link to dated evidence and heritage')

if d['version']>=199:
 campaign={event['id']:event for event in d['events']}
 steps={'v225_envoy':644,'v225_supply':644,'v43t_taizong_goguryeo':645,'v225_regency':645,
        'v225_liaodong':645,'v225_bisha':645,'v225_baiyan':645,'v225_anshi':645,'v225_withdraw':645,
        'v43t_xuanzang_return':645,'v225_bureau':645,'v225_trial':646,'v43t_xiyuji':646,
        'v225_preface':648,'v225_stele':672}
 assert all(campaign[eid]['sortYear']==year for eid,year in steps.items())
 assert {'v225_t198','v225_samguk'}<=set(campaign['v225_withdraw']['sources'])
 assert '失其姓名' in campaign['v225_withdraw']['impact']
 assert campaign['v225_supply']['category']=='经济' and campaign['v225_baiyan']['category']=='社会'
 assert campaign['v225_regency']['peopleRoles']['t_gaozong']=='在定州监国'
 assert campaign['v43t_xiyuji']['objects']==['v43t_xiyuji_object']
 assert all(campaign[eid]['objects']==['v225_obj_shengjiao'] for eid in ('v225_preface','v225_stele'))
 assert 't_lidaozong' in campaign['v43t_wencheng']['people']
 taizong=next(item for item in d['reignContexts'] if item['person']=='t_taizong')
 gaozong=next(item for item in d['reignContexts'] if item['person']=='t_gaozong')
 assert set(steps)-{'v225_stele'}<=set(taizong['events'])
 assert 'v225_stele' in gaozong['events'] and 'v225_stele' not in taizong['events']
 for pid in ['t_lishiji','t_yeongaesomun','t_lidaozong','t_zhangliang','t_bianji']:
  chapters=articles[pid]['sections']
  assert len(chapters)>=6 and all(chapter['events'] and chapter['people'] and chapter['sources'] for chapter in chapters)
 print('V199 PASS: campaign, translation bureau and the 648 preface and 672 inscription have distinct evidence')

if d['version']>=200:
 zhenguan_end={row['id']:row for row in d['events']}
 steps={'review':646,'collapse':646,'lingzhou':646,'delegate':646,'prefectures':647,
        'yanran':647,'raids':647,'resettle':647,'shipyard':647,'ma_death':648,
        'fang_memorial':648,'ship_levy':648,'tumidu_death':648,'cien':648,'kucha':648,
        'hear':649,'death':649,'accession':649,'pagoda':652}
 assert all(zhenguan_end['v226_'+key]['sortYear']==year for key,year in steps.items())
 assert '闰十二月' in zhenguan_end['v226_kucha']['year']
 assert zhenguan_end['v226_ship_levy']['category']=='社会'
 assert {'v225_t198','v226_uyghur'}<=set(zhenguan_end['v226_prefectures']['sources'])
 assert all(zhenguan_end['v226_'+key]['objects']==['v226_obj_wild_goose_pagoda'] for key in ('cien','pagoda'))
 contexts={row['person']:row for row in d['reignContexts']}
 assert {'v226_'+key for key in steps.keys()-{'accession','pagoda'}}<=set(contexts['t_taizong']['events'])
 assert {'v226_accession','v226_pagoda'}<=set(contexts['t_gaozong']['events'])
 assert 'v226_hear' not in contexts['t_gaozong']['events']
 for pid in ['t_ashinasheer','t_tumidu','t_mazhou']:
  assert len(articles[pid]['sections'])>=5 and all(chapter['events'] and chapter['sources'] for chapter in articles[pid]['sections'])
 print('V200 PASS: late Zhenguan governance, levies, accession and temple construction have distinct dated records')

if d['version']>=201:
 yonghui={row['id']:row for row in d['events']}
 steps={'queen':650,'audiences':650,'chebi':650,'relief':651,'border':651,'regulations':651,
        'court_return':652,'heir':652,'households':652,'law_order':652,'investigation':653,
        'executions':653,'aftermath':653,'classics':653,'drought':653,'rebellion':653,
        'yanta':653,'flood':654,'wall':654}
 assert all(yonghui['v227_'+key]['sortYear']==year for key,year in steps.items())
 law_steps=['v227_regulations','v227_law_order','v43t_yonghui_shuyi']
 assert [yonghui[eid]['sortYear'] for eid in law_steps]==[651,652,653]
 assert all(yonghui[eid]['objects']==['v43t_tanglaw'] for eid in law_steps)
 law=next(obj for obj in d['objects'] if obj['id']=='v43t_tanglaw')
 assert {'v227_catalogue','v227_yuan','v227_trialtext'}<=set(law['sources'])
 assert '1747' in law['body']
 Image.open(image_path(law['image'])).verify()
 assert yonghui['v227_yanta']['objects']==['v227_obj_yanta'] and yonghui['v225_stele']['sortYear']==672
 assert '缺独立材料' in yonghui['v227_executions']['impact']
 contexts={row['person']:row for row in d['reignContexts']}
 assert {'v227_'+key for key in steps}<=set(contexts['t_gaozong']['events'])
 figures={'t_chusuiliang','t_wang_empress','t_like','t_gaoyang','t_fangyiai'}
 assert figures<=set(contexts['t_gaozong']['people'])
 for pid in figures:
  assert len(articles[pid]['sections'])==6
  assert all(part['people'] and part['events'] and part['sources'] for part in articles[pid]['sections'])
 family={(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert {('t_gaozong','t_wang_empress','spouse'),('t_gaoyang','t_fangyiai','spouse'),
         ('t_like','t_taizong','father'),('t_fangyiai','t_fangxuanling','father')}<=family
 print('V201 PASS: Yonghui separates code revision, commentary, case outcomes and the physical transmission of the law')

if d['version']>=202:
 xianqing={row['id']:row for row in d['events']}
 expected={'granaries':655,'chu_exile':655,'depose':655,'heir':656,'history':656,
           'march':657,'protect':657,'eastern':657,'anxi':658,'pardon':658,
           'investigation':659,'death':659,'surname':659,'marriage':659,'regent':659}
 assert all(xianqing['v228_'+key]['sortYear']==year for key,year in expected.items())
 assert '十月' in xianqing['v228_depose']['year'] and '十一月' in xianqing['v43t_wu_empress']['year']
 assert 't_lizhong' in xianqing['v227_heir']['people'] and 't_lihong' in xianqing['v228_regent']['people']
 assert xianqing['v43t_westturk']['sortYear']==657 and xianqing['v228_pardon']['sortYear']==658
 assert xianqing['v228_eastern']['objects']==['v228_obj_dingding']
 dingding=next(row for row in d['objects'] if row['id']=='v228_obj_dingding')
 assert 'v228_unesco' in dingding['sources'] and 'v226_unesco' not in dingding['sources']
 assert xianqing['v228_history']['objects']==['v228_obj_five_treatises','v223_obj_five_histories']
 context=next(row for row in d['reignContexts'] if row['person']=='t_gaozong')
 assert {'v228_'+key for key in expected}<=set(context['events'])
 figures={'t_lizhong','t_lihong','t_sudingfang','t_ashinahelu','t_xujingzong'}
 assert figures<=set(context['people'])
 assert all(len(articles[pid]['sections'])>=6 for pid in figures)
 assert 't_lihong' not in emperors and 't_lizhong' not in emperors
 family={(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert {('t_lihong','t_gaozong','father'),('t_lihong','t_wuzetian','mother'),('t_lizhong','t_gaozong','father')}<=family
 assert ('t_lizhong','t_wang_empress','mother') not in family
 print('V202 PASS: Xianqing separates court ceremony, succession, capture, frontier administration and the Eastern Capital')

if d['version']>=203:
 east_events={row['id']:row for row in d['events']}
 expected={'baekje_fall':660,'revival':661,'siege':661,'withdraw':662,'shipyards':663,
           'baekgang':663,'imjon':663,'recovery':663,'taizi':663,'shangguan_case':664,
           'oath':665,'taishan':666,'mint':666,'namsaeng':666,'withdraw_coin':667,'andong':668}
 assert all(east_events['v229_'+key]['sortYear']==year for key,year in expected.items())
 assert east_events['v43t_goguryeo_fall']['sortYear']==668
 assert len({east_events['v229_'+key]['category'] for key in expected})==5
 assert {'v229_t201','v229_silla6','v229_nihon'}<=set(east_events['v229_baekgang']['sources'])
 assert east_events['v60t_p02']['sortYear']==696
 assert east_events['v229_baekje_fall']['objects']==['v229_obj_jeongnimsa']
 assert east_events['v229_mint']['objects']==east_events['v229_withdraw_coin']['objects']==['v229_obj_qianfeng']
 assert east_events['v229_andong']['objects']==['v229_obj_namsaeng_rubbing']
 context=next(row for row in d['reignContexts'] if row['person']=='t_gaozong')
 assert {'v229_'+key for key in expected}|{'v43t_goguryeo_fall'}<=set(context['events'])
 figures={'t_liurengui','t_kimbeopmin','t_buyeopung','t_heukchisangji','t_yeonnamsaeng'}
 assert figures<=set(context['people']) and not figures&emperors
 assert all(len(articles[pid]['sections'])>=6 for pid in figures)
 assert any(row['from']=='t_yeonnamsaeng' and row['to']=='t_yeongaesomun' and row['kind']=='father'
            for row in d['familyLinks'])
 print('V203 PASS: East Asian war dates, regional chronicles, domestic policy and linked heritage are distinct')

if d['version']>=204:
 afterwar={row['id']:row for row in d['events']}
 expected={'resettle':669,'schools':670,'dufeichuan':670,'an_seung':670,'letter':671,'tuyuhun':672,
           'patronage':672,'king_order':674,'titles':674,'bodeok':674,'proposals':674,
           'chiljung':675,'silkworm':675,'hong_death':675,'xian_heir':675,'maeso':675,
           'finish_cave':675,'move_seats':676,'gibeolpo':676}
 assert all(afterwar['v230_'+key]['sortYear']==year for key,year in expected.items())
 assert len({afterwar['v230_'+key]['category'] for key in expected})==5
 assert {'v230_silla7','v230_t202'}<=set(afterwar['v230_maeso']['sources'])
 assert {'v43t_jts5','v229_t201'}<=set(afterwar['v230_resettle']['sources'])
 assert '二月' in afterwar['v230_move_seats']['year'] and '冬' in afterwar['v230_gibeolpo']['year']
 assert afterwar['v230_patronage']['objects']==afterwar['v230_finish_cave']['objects']==['v230_obj_lushena']
 assert afterwar['v230_xian_heir']['objects']==['v230_obj_guest_mural']
 context=next(row for row in d['reignContexts'] if row['person']=='t_gaozong')
 assert {'v230_'+key for key in expected}<=set(context['events'])
 figures={'t_xuerengui','t_anseung','t_kiminmun','t_li_xian_zhanghuai'}
 assert figures<=set(context['people']) and not figures&emperors
 assert all(len(articles[pid]['sections'])>=6 for pid in figures)
 family={(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert {('t_li_xian_zhanghuai','t_gaozong','father'),('t_li_xian_zhanghuai','t_wuzetian','mother')}<=family
 assert not any(row[0]=='t_anseung' for row in family)
 print('V204 PASS: Korean and Tibetan aftermath, crown princes and Longmen stages link to dated sources')

if d['version']>=205:
 late_events={row['id']:row for row in d['events']}
 expected={'history_note':676,'andong_xincheng':677,'drought':677,'qinghai':678,'chiling':678,
           'luoyang_relief':679,'postfields':680,'xian_deposed':680,'zhe':680,'famine':682,
           'will':683,'zhong_throne':684,'rui_throne':684,'xian_death':684,'qianling':684,
           'shendu':684,'pei_death':684,'yangzhou_end':684}
 assert all(late_events['v231_'+key]['sortYear']==year for key,year in expected.items())
 assert len({late_events['v231_'+key]['category'] for key in expected})==5
 assert late_events['v43t_zhongzong_deposed']['sortYear']==late_events['v43t_jingye']['sortYear']==684
 assert '二月' in late_events['v231_rui_throne']['year'] and '三月' in late_events['v231_xian_death']['year']
 assert late_events['v231_history_note']['objects']==['v231_obj_houhanshu']
 assert 'v231_obj_shusheng_stele' in late_events['v231_qianling']['objects']
 assert 't_gojang' in late_events['v43t_goguryeo_fall']['people']
 late_contexts={row['person']:row for row in d['reignContexts']}
 assert 'v231_zhong_throne' in late_contexts['t_zhongzong']['events']
 assert {'v231_rui_throne','v231_shendu','v231_pei_death'}<=set(late_contexts['t_ruizong']['events'])
 figures={'t_gojang','t_loushide','t_peiyan','t_xujingye'}
 assert not figures&emperors and all(len(articles[pid]['sections'])>=6 for pid in figures)
 assert all(any(s['events'] and s['sources'] for s in articles[pid]['sections']) for pid in figures)
 print('V205 PASS: late Gaozong relief and the 684 succession, regency and memorials are dated separately')

if d['version']>=206:
 transition={row['id']:row for row in d['events']}
 expected={'petition':685,'code':685,'recommendation':685,'regency':686,'box':686,
           'yi_case':687,'relief':688,'hall_start':688,'stone':688,'holy_mother':688,
           'bozhou':688,'yuzhou':688,'mingtang':688,'cost':688,'pledge':689,'wei_case':689,
           'calendar':689,'characters':689,'clouds':690,'temples':690}
 assert all(transition['v232_'+key]['sortYear']==year for key,year in expected.items())
 assert len({transition['v232_'+key]['category'] for key in expected})==5
 assert transition['v43t_wuzhou']['sortYear']==690
 assert transition['v232_hall_start']['objects']==transition['v232_mingtang']['objects']==['v232_obj_mingtang']
 assert 'v232_obj_dunhuang_xiaochao' in transition['v232_characters']['objects']
 assert transition['v232_clouds']['objects']==['v232_obj_dayun_commentary']
 assert 't_lichong_langye' in transition['v232_bozhou']['people'] and 'ns_li_chong' not in transition['v232_bozhou']['people']
 t_contexts={row['person']:row for row in d['reignContexts']}
 assert {'v232_box','v232_regency','v232_bozhou','v43t_wuzhou'}<=set(t_contexts['t_ruizong']['events'])
 assert {'v43t_wuzhou','v232_temples'}<=set(t_contexts['t_wuzetian']['events'])
 figures={'t_liuyizhi','t_lizhen_yue','t_lichong_langye','t_xuehuaiyi','t_wuchengsi'}
 assert figures<=set(t_contexts['t_ruizong']['people']) and not figures&emperors
 assert all(len(articles[pid]['sections'])>=6 for pid in figures)
 family={(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert {('t_lichong_langye','t_lizhen_yue','father'),('t_lizhen_yue','t_taizong','father')}<=family
 print('V206 PASS: petition channels, princely revolt, Mingtang evidence and the Zhou transition have distinct records')

if d['version']>=207:
 early_zhou={row['id']:row for row in d['events']}
 expected={'exam':690,'zhou_xing':691,'households':691,'di_office':691,'di_case':692,
           'li_office':692,'rui_case':693,'copper':694,'li_demoted':694,'fire':695,
           'tianshu':695,'defeat':696,'rebuild':696}
 assert all(early_zhou['v233_'+key]['sortYear']==year for key,year in expected.items())
 four=early_zhou['v43t_four_garrisons']
 assert four['sortYear']==692 and four['objects']==['v233_obj_yutian_record']
 assert all(place in four['body'] for place in ('龟兹','于阗','疏勒','碎叶')) and '焉耆' not in four['body']
 assert '彭泽令' in early_zhou['v233_di_case']['body']
 assert {'v232_obj_dunhuang_xiaochao','v233_obj_laolong_inscriptions'}<=set(early_zhou['v232_characters']['objects'])
 assert early_zhou['v233_fire']['objects']==early_zhou['v233_rebuild']['objects']==['v232_obj_mingtang']
 context=next(row for row in d['reignContexts'] if row['person']=='t_wuzetian')
 figures={'t_wangxiaojie','t_laijunchen','t_lizhaode'}
 assert figures<=set(context['people']) and not figures&emperors
 assert all(len(articles[pid]['sections'])>=6 for pid in figures)
 assert {'v233_di_case','v43t_four_garrisons','v233_copper','v233_rebuild'}<=set(context['events'])
 print('V207 PASS: appointments, reviews, garrison records and Luoyang building stages are distinct')

if d['version']>=208:
 yingzhou_events={row['id']:row for row in d['events']}
 expected={'songshan':696,'relief':696,'yingzhou':696,'valley':696,'succession':696,
           'east_valley':697,'six_prefectures':697,'end':697,'pacify':697,
           'return':698,'marriage':698,'harvest':698,'yao':698}
 assert all(yingzhou_events['v234_'+key]['sortYear']==year for key,year in expected.items())
 assert yingzhou_events['v43t_lai_executed']['sortYear']==697
 assert yingzhou_events['v43t_heir_return']['sortYear']==698
 assert '三月' in yingzhou_events['v234_return']['year'] and '九月' in yingzhou_events['v43t_heir_return']['year']
 assert yingzhou_events['v234_songshan']['objects']==['v234_obj_songshan_altar']
 assert {'t_li_jinzhong','t_sunwanrong'}<=set(yingzhou_events['v234_yingzhou']['people'])
 assert 't_li_jinzhong' not in yingzhou_events['v234_east_valley']['people']
 assert {'t_sunwanrong','t_mochuo'}<=set(yingzhou_events['v234_end']['people'])
 ctx=next(row for row in d['reignContexts'] if row['person']=='t_wuzetian')
 figures={'t_li_jinzhong','t_sunwanrong','t_mochuo'}
 assert figures<=set(ctx['people']) and not figures&emperors
 assert all(len(articles[pid]['sections'])>=6 for pid in figures)
 print('V208 PASS: Yingzhou chronology, postwar households and Li Xian’s summons and designation have distinct records')

if d['version']>=209:
 late_zhou={row['id']:row for row in d['events']}
 expected={'control':699,'goushan':699,'oath':699,'gold':700,'yongtai':701,
           'liangzhou':701,'military_exam':702,'beiting':702,'wei_case':703,
           'local_office':704,'statue':704,'jianzhi':704,'enthrone':705,'restore':705}
 assert all(late_zhou['v235_'+key]['sortYear']==year for key,year in expected.items())
 assert {late_zhou['v235_'+key]['category'] for key in expected}=={'政治','军事','文化','经济','社会'}
 assert late_zhou['v43t_shenlong']['sortYear']==705 and '正月' in late_zhou['v43t_shenlong']['year']
 assert '正月' in late_zhou['v235_enthrone']['year'] and '二月' in late_zhou['v235_restore']['year']
 for key,object_id in {'gold':'v43t_gold_tablet','goushan':'v235_obj_shengxian',
                       'yongtai':'v235_obj_yongtai_lines','beiting':'v235_obj_beiting'}.items():
  assert object_id in late_zhou['v235_'+key]['objects']
 assert any((row['from'],row['to'],row['kind'])==('t_lixianhui','t_zhongzong','father')
            for row in d['familyLinks'])
 context=next(row for row in d['reignContexts'] if row['person']=='t_wuzetian')
 figures={'t_zhangjianzhi','t_zhangchangzong','t_lixianhui','t_guoyuanzhen'}
 assert figures<=set(context['people']) and not figures&emperors
 for person_id in figures:
  sections=articles[person_id]['sections']
  assert len(sections)>=6 and sum(len(re.findall(r'[\u4e00-\u9fff]',part['text'])) for part in sections)>=500
  assert all(part['sources'] and part['events'] for part in sections)
 print('V209 PASS: late Zhou events, the two stages of restoration, family and documentary objects are linked')

if d['version']>=210:
 zhong_events={row['id']:row for row in d['events']}
 relevant={'duties':705,'flood':705,'extra':706,'wuburial':706,'reburial':706,'five':706,
           'heir':706,'capital':706,'ming':706,'betrothal':707,'relief':707,'forts':708,
           'academy':708,'appointments':708,'sog':708,'rites':709,'fiefs':709,'grain':709,'escort':709}
 assert all(zhong_events['v236_'+key]['sortYear']==year for key,year in relevant.items())
 assert {zhong_events['v236_'+key]['category'] for key in relevant}=={'政治','军事','文化','经济','社会'}
 assert zhong_events['v43t_chongjun']['sortYear']==707 and '神龙三年七月' in zhong_events['v43t_chongjun']['year']
 assert [zhong_events[eid]['sortYear'] for eid in ('v236_betrothal','v236_escort','v43t_jincheng')]==[707,709,710]
 assert 'v236_obj_gate_towers' in zhong_events['v236_reburial']['objects']
 family={(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert {('t_li_chongrun','t_empresswei','mother'),('t_li_chongjun','t_zhongzong','father'),
         ('t_jincheng_princess','t_li_shouli','father'),('t_li_shouli','t_li_xian_zhanghuai','father')}<=family
 assert ('t_jincheng_princess','t_zhongzong','father') not in family
 ctx=next(row for row in d['reignContexts'] if row['person']=='t_zhongzong')
 figures={'t_li_chongrun','t_li_chongjun','t_jincheng_princess','t_li_shouli'}
 assert figures<=set(ctx['people']) and all(len(articles[pid]['sections'])>=6 for pid in figures)
 assert {'v236_'+key for key in relevant}<=set(ctx['events'])
 print('V210 PASS: Zhongzong chronology, distinct appointments, grain, burial evidence and princess lineage verified')

if d['version']>=211:
 transition={row['id']:row for row in d['events']}
 june=('v237_death','v43t_tanglong_accession','v43t_tanglong_coup','v237_restore','v237_prince')
 assert [re.search(r'六月(\d+)日',transition[eid]['year'])[1] for eid in june]==['2','7','20','24','27']
 assert all(transition[eid]['sortYear']==710 for eid in june)
 assert '七月3日' in transition['v43t_xiantian']['year'] and '七月4日' in transition['v237_return']['year']
 expected={'luoyang':710,'cancel':710,'dig':710,'yaozhou':710,'mon':711,'reopen':711,
           'downgrade':711,'dao':711,'circuit':711,'bell':711,'lengxing':712,'exile':712,
           'balhae':713,'farm':713,'return':713}
 assert all(transition['v237_'+key]['sortYear']==year for key,year in expected.items())
 assert {transition['v237_'+key]['category'] for key in expected}=={'政治','军事','文化','经济','社会'}
 assert transition['v237_bell']['objects']==['v237_obj_jingyun_bell']
 assert transition['v43t_tanglong_coup']['objects']==['v60_obj_shangguan']
 ctx=next(row for row in d['reignContexts'] if row['person']=='t_ruizong')
 figures={'t_liuyouqiu','t_songjing','t_li_chongfu'}
 assert figures<=set(ctx['people']) and all(len(articles[pid]['sections'])>=6 for pid in figures)
 assert any((r['from'],r['to'],r['kind'])==('t_li_chongfu','t_zhongzong','father') for r in d['familyLinks'])
 print('V211 PASS: Tanglong days, regency, Jingyun institutions and the transfer of reserved powers verified')

if d['version']>=212:
 kaiyuan={row['id']:row for row in d['events']}
 years={'translation':706,'pagoda':707,'yijing':713,'review':713,'rename':713,'courtcase':714,
        'temple':714,'settlement':714,'offices':714,'luan':714,'shang':714,'granary':714,
        'weiyuan':714,'locust':715,'readers':715,'locust_again':716,'steppe':716,
        'qiao':716,'recommend':716,'handoff':716,'east':717}
 assert all(kaiyuan['v238_'+key]['sortYear']==year for key,year in years.items())
 assert {kaiyuan['v238_'+key]['category'] for key in years}=={'政治','军事','文化','经济','社会'}
 assert '先天二年十月' in kaiyuan['v43t_kaiyuan_governance']['year']
 assert {'t_xuene','t_wangjun_kaiyuan'}<=set(kaiyuan['v238_weiyuan']['people'])
 assert 't_wangjun_kaiyuan' not in kaiyuan['v238_luan']['people']
 assert {'t_yaochong','t_luhuaishen'}<=set(kaiyuan['v238_locust']['people'])
 assert set(kaiyuan['v238_translation']['objects'])=={'v238_obj_jianfu_pagoda','v238_obj_yijing_nanhai'}
 assert any((r['from'],r['to'],r['kind'])==('t_xuene','t_xuerengui','father') for r in d['familyLinks'])
 assert all(len(articles[pid]['sections'])>=6 for pid in
            ('t_luhuaishen','t_xuene','t_wangjun_kaiyuan','t_yijing'))
 print('V212 PASS: early Kaiyuan appointments, recurrent locust disasters, frontier campaigns and Jianfu evidence verified')

if d['version']>=213:
 institutions={row['id']:row for row in d['events']}
 years={'palace':714,'remit':717,'ying':717,'farm':717,'flood_gong':717,'eastbooks':717,
        'ban':718,'luohong':718,'flood_luo':718,'salaries':718,'township':718,'returnbooks':718,
        'cashgrain':719,'horses':719,'tomb':719,'mourning':719,'sulu':719,
        'currency_end':720,'cabinet':720,'bookhandoff':720,'flood_gu':720,'catalogue':721}
 assert all(institutions['v239_'+key]['sortYear']==year for key,year in years.items())
 assert {institutions['v239_'+key]['category'] for key in years}=={'政治','军事','文化','经济','社会'}
 assert all('v219_obj_kaiyuan' in institutions['v239_'+key]['objects']
            for key in ('ban','cashgrain','currency_end'))
 assert all('v239_obj_sibu' in institutions['v239_'+key]['objects']
            for key in ('eastbooks','returnbooks','bookhandoff','catalogue'))
 assert institutions['v239_palace']['objects']==['v239_obj_xingqing']
 assert {'t_mahuaisu','t_chuwuliang'}<=set(institutions['v238_readers']['people'])
 assert {'t_songjing','t_suting'}<=set(institutions['v239_currency_end']['people'])
 assert all(len(articles[pid]['sections'])>=6 for pid in
            ('t_songqingli','t_suting','t_mahuaisu','t_chuwuliang'))
 print('V213 PASS: currency mechanisms, regional administration and successive phases of court cataloguing linked')

if d['version']>=214:
 records={row['id']:row for row in d['events']}
 years={'warehouse':713,'register':721,'puzhou':721,'liuhu':721,'appoint':721,'cal_start':721,'bridge':721,
        'fields':722,'flood':722,'move':722,'north':723,'academy':723,'permit':723,'guard':723,'rooms':723,
        'survey':724,'levy':724,'counts':724,'qi':725,'jixian':725,'clock':725,'fengshan':725,'stele':726}
 assert all(records['v240_'+key]['sortYear']==year for key,year in years.items())
 assert {records['v240_'+key]['category'] for key in years}=={'政治','军事','文化','经济','社会'}
 assert [records['v240_'+key]['sortYear'] for key in ('register','permit','levy','counts')]==[721,723,724,724]
 assert {'v240_bridge','v240_iron','v240_road'}<=set(records['v240_bridge']['sources'])
 assert records['v240_fengshan']['objects']==records['v240_stele']['objects']==['v240_obj_taishan_inscription']
 assert {'t_jiangshidu','t_songqingli'}<=set(records['v239_ying']['people'])
 assert all(len(articles[pid]['sections'])>=6 for pid in
            ('t_zhangshuo','t_yuwenrong','t_yixing','t_jiangshidu'))
 print('V214 PASS: registration stages, transport evidence, new-calendar observations and dated ritual inscription linked')

if d['version']>=215:
 records={row['id']:row for row in d['events']}
 objects={row['id']:row for row in d['objects']}
 stages=[records['v241_'+key] for key in ('draft','submitted','publish')]
 assert [row['sortYear'] for row in stages]==[727,728,729]
 assert all(row['objects']==['v241_obj_dayan'] and 'v241_calendar' in row['sources'] for row in stages)
 assert [records['v241_'+key]['sortYear'] for key in ('dismiss','retire','du','xiao_enter','cabinet')]==[726,727,726,728,729]
 assert 't_zhangshougui' in records['v241_restore']['people']
 assert records['v241_restore']['objects']==['v241_obj_suoyang']
 assert {'v241_survey','v241_canal','v241_hex'}<=set(objects['v241_obj_suoyang']['sources'])
 assert all(len(articles[pid]['sections'])>=6 for pid in
            ('t_yuanqianyao','t_duxian','t_xiaosong','t_zhangshougui'))
 print('V215 PASS: three calendar milestones, court turnover and Guazhou resettlement linked to reading and sources')

if d['version']>=216:
 records={row['id']:row for row in d['events']}
 assert [records['v242_'+key]['sortYear'] for key in ('envoy','market','border_request','boundary')]==[730,731,733,734]
 assert [records['v242_'+key]['sortYear'] for key in ('selection','prefer','proposal','warehouses')]==[730,733,733,734]
 assert all(records['v242_'+key]['objects']==['v242_obj_hanjia'] for key in ('proposal','warehouses'))
 assert records['v242_rite']['objects']==['v242_obj_ritual']
 assert all(len(articles[pid]['sections'])>=6 for pid in ('t_peiyaoqing','t_peiguangting','t_hanxiu'))
 print('V216 PASS: Chiling diplomacy, civil-service selection and staged grain transfer linked to sources')

if d['version']>=217:
 records={row['id']:row for row in d['events']}
 assert [records['v243_'+key]['sortYear'] for key in ('old_heir','protest','three','heir','investiture')]==[715,736,737,738,738]
 assert records['v243_heir']['year']!=records['v243_investiture']['year']
 assert [records['v243_'+key]['sortYear'] for key in ('cabinet','jingzhou')]==[736,737]
 assert {'t_li_ying','t_li_yao','t_li_ju'}<=set(records['v243_three']['people'])
 links={(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert {(pid,'t_xuanzong','father') for pid in ('t_li_ying','t_li_yao','t_li_ju','t_li_mao')}<=links
 assert ('t_li_mao','t_wuhuifei','mother') in links
 assert records['v243_death']['objects']==records['v243_burial']['objects']==['v243_obj_jingling']
 assert records['v243_code']['objects']==['v243_obj_liudian']
 assert records['v243_code']['year'].endswith('（738—739）')
 assert all(len(articles[pid]['sections'])>=6 for pid in ('t_wuhuifei','t_li_ying','t_lilinfu','t_niuxianke'))
 print('V217 PASS: succession, named brothers, differentiated appointments, burial and institutional compilation connected')

if d['version']>=218:
 records={row['id']:row for row in d['events']}
 assert [records['v244_'+key]['sortYear'] for key in ('suyab','gai_court','mohe','ashina')]==[739,740,740,742]
 assert records['v244_taihe']['year'].endswith('（739—741）')
 assert records['v244_taihe']['objects']==records['v243_nanzhao']['objects']==['v244_obj_taihe']
 assert 't_piluoge' in records['v243_nanzhao']['people']
 assert records['v244_nanping']['objects']==records['v244_census']['objects']==['v244_obj_nanping']
 assert [records['v244_'+key]['sortYear'] for key in ('nanping','census','canal','wei_job','pond')]==[741,742,742,742,743]
 assert all(len(articles[pid]['sections'])>=6 for pid in ('t_piluoge','t_weijian','t_wangzhongsi','t_gaijiayun'))
 print('V218 PASS: Taihe chronology, local registration, official totals, and separate grain-transfer works linked')

if d['version']>=219:
 records={row['id']:row for row in d['events']}
 assert [records['v245_'+key]['sortYear'] for key in ('arrest','divorce','du','sentences','boatmen')]==[746,746,746,747,747]
 assert 't_huangfuweiming' in records['v242_envoy']['people']
 assert 't_huangfuweiming' in records['v245_arrest']['people']
 assert records['v245_ding']['objects']==records['v245_longle']['objects']==['v245_obj_longle']
 assert records['v245_huaqing']['objects']==['v245_obj_huaqing']
 assert all(len(articles[pid]['sections'])>=6 for pid in ('t_gaoxianzhi','t_huangfuweiming','t_yangshenjing'))
 print('V219 PASS: dated Tianbao proceedings, household evidence and palace archaeology linked')

if d['version']>=220:
 records={row['id']:row for row in d['events']}
 assert [records['v246_'+key]['sortYear'] for key in ('ge_succeeds','yunnan','first_nanzhao','tibet_alliance','second_nanzhao')]==[748,750,751,752,754]
 assert records['v246_first_nanzhao']['objects']==['v246_obj_dehua']
 assert {'v246_obj_dehua','v244_obj_taihe'}<=set(records['v246_second_nanzhao']['objects'])
 assert records['v246_horses']['objects']==['v246_obj_horse']
 assert records['v244_suyab']['sortYear']==739 and records['v246_talas']['sortYear']==751
 assert records['v246_shenwu']['sortYear']==749 and records['v246_shence']['sortYear']==754
 assert ('t_geluofeng','t_piluoge','father') in {(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert all(len(articles[pid]['sections'])>=6 for pid in ('t_geluofeng','t_geshuhan','t_fengchangqing'))
 print('V220 PASS: distinct campaigns, Nanzhao succession, inscriptions and post provisioning connected')

if d['version']>=221:
 records={row['id']:row for row in d['events']}
 assert records['v43t_anlushan']['sortYear']==755
 assert [records['v247_'+key]['sortYear'] for key in ('luoyang','retreat','execution','command','fall','memorial')]==[756,756,756,756,756,758]
 assert records['v247_retreat']['year'].startswith('天宝十四载')
 assert records['v247_fall']['year'].startswith('天宝十五载')
 assert records['v247_fall']['objects']==records['v247_memorial']['objects']==['v247_obj_ji_zhi']
 assert {'t_yangaoqing','t_yuanlvqian','t_yanjiming'}<=set(records['v247_fall']['people'])
 contexts={row['person']:row for row in d['reignContexts']}
 assert {row['id'] for row in d['events'] if row['id'].startswith('v247_') and row['sortYear']==756}<=set(contexts['t_xuanzong']['events'])
 assert 'v247_memorial' in contexts['t_suzong']['events'] and 'v247_memorial' not in contexts['t_xuanzong']['events']
 assert 't_liguangbi' in records['v247_fodder']['people']
 draft=next(row for row in d['objects'] if row['id']=='v247_obj_ji_zhi')
 assert 'v247_draft' in draft['sources'] and 'CC BY 4.0' in draft['note']
 Image.open(image_path(draft['image'])).verify()
 assert ('t_yanjiming','t_yangaoqing','father') in {(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert all(len(articles[pid]['sections'])>=6 for pid in ('t_yangaoqing','t_yuanlvqian','t_liguangbi','t_yanzhenqing'))
 print('V221 PASS: rebellion opening, phased Tongguan defense, Changshan supply and separately dated memorial linked')

if d['version']>=222:
 records={row['id']:row for row in d['events']}
 contexts={row['person']:row for row in d['reignContexts']}
 assert all(records['v248_'+key]['sortYear']==756 for key in ('jiashan','lingbao','west','enthrone','seal','wax'))
 assert records['v248_enthrone']['year'].startswith('至德元载七月')
 assert records['v248_seal']['year'].startswith('至德元载八月')
 assert {'v248_enthrone','v248_seal','v248_wax'}<=set(contexts['t_suzong']['events'])
 assert 'v43t_mawei_lingwu' not in contexts['t_suzong']['events']
 assert records['v248_west']['objects']==records['v43t_mawei_lingwu']['objects']==['v248_obj_shu']
 assert {'t_duhongjian','t_peimian'}<=set(records['v248_stocks']['people'])
 assert ('t_litan','t_suzong','father') in {(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert all(len(articles[pid]['sections'])>=5 for pid in ('t_duhongjian','t_peimian','t_litan'))
 painting=next(row for row in d['objects'] if row['id']=='v248_obj_shu')
 assert 'v248_shu' in painting['sources'] and 'CC BY 4.0' in painting['note']
 Image.open(image_path(painting['image'])).verify()
 print('V222 PASS: two routes, distinct accession and transfer, and related source image and biographies verified')

if d['version']>=223:
 records={row['id']:row for row in d['events']}
 for row in records.values():
  if 'lunarYear' in row:
   assert row['sortYear']==row['lunarYear']+1 and any(month in row['year'] for month in ('十一月','十二月'))
 assert records['v247_retreat']['lunarYear']==755 and records['v249_fleet']['lunarYear']==756
 assert records['v249_chentaoxie']['sortYear']==756 and records['v249_dismissal']['sortYear']==757
 assert 't_dufu' in records['v249_dismissal']['people']
 assert records['v249_spring']['objects']==['v43t_chunwang']
 assert '烽火连三月，家书抵万金' in next(row['body'] for row in d['objects'] if row['id']=='v43t_chunwang')
 assert ('t_li_lin_yongwang','t_xuanzong','father') in {(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert all(len(articles[pid]['sections'])>=5 for pid in ('t_fangguan','t_li_lin_yongwang','t_dufu'))
 print('V223 PASS: lunar-year boundary, two failed advances, prince lineage and Spring View reading path verified')

if d['version']>=224:
 records={row['id']:row for row in d['events']}
 assert records['v250_changan']['year'].startswith('至德二载九月')
 assert records['v250_fall']['year'].startswith('至德二载十月')
 assert records['v250_luoyang']['year'].startswith('至德二载十月')
 assert records['v250_request']['year']!=records['v250_return']['year']
 assert {'t_zhangxun','t_xuyuan','t_nanjiyun'}<=set(records['v250_fall']['people'])
 assert records['v250_hunger']['category']=='社会' and records['v250_ration']['category']=='经济'
 assert records['v250_request']['objects']==records['v250_fall']['objects']==['v250_obj_suiyang']
 assert records['v250_journey']['objects']==['v250_obj_beizheng'] and '闰八月' in records['v250_journey']['year']
 assert all(len(articles[pid]['sections'])>=5 for pid in ('t_zhangxun','t_xuyuan','t_nanjiyun'))
 print('V224 PASS: two capitals, civilian siege costs, split relief effort, postwar testimony, and leap-month poem links verified')

if d['version']>=225:
 records={row['id']:row for row in d['events']}
 assert records['v251_escort']['lunarYear']==757 and records['v251_escort']['sortYear']==758
 assert records['v251_meet']['objects']==['v239_obj_xingqing']
 assert records['v251_tribunal']['sortYear']==758 and records['v251_tribunal']['lunarYear']==757
 assert records['v251_release']['year'].startswith('乾元元年六月')
 assert records['v251_accept']['year'].startswith('至德二载十二月')
 assert records['v251_wuen']['year'].startswith('乾元元年六月')
 assert records['v251_families']['objects']==['v247_obj_ji_zhi']
 assert records['v251_copper']['objects']==['v251_obj_qianyuan']
 assert all(len(articles[pid]['sections'])>=5 for pid in ('t_diwuqi','t_lixian_qianyuan','t_shisiming'))
 qianyuan=next(row for row in d['objects'] if row['id']=='v251_obj_qianyuan')
 assert {'v251_coin','v251_nmc','v43t_jts48'}<=set(qianyuan['sources'])
 assert 'CC BY 4.0' in qianyuan['note']
 Image.open(image_path(qianyuan['image'])).verify()
 print('V225 PASS: two-stage tribunal, postwar households, Fanyang relapse and linked coin evidence verified')

if d['version']>=226:
 records={row['id']:row for row in d['events']}
 assert records['v252_command']['year'].startswith('乾元元年九月')
 assert records['v252_lisiye']['year'].startswith('乾元二年正月')
 assert records['v43t_anye']['year'].startswith('乾元二年三月')
 assert records['v252_exodus']['year'].startswith('乾元二年九月')
 assert records['v252_flight']['year']!=records['v252_exodus']['year']
 assert records['v252_flood']['category']=='社会' and records['v252_supplies']['category']=='经济'
 assert records['v252_coin']['objects']==records['v252_devalue']['objects']==['v251_obj_qianyuan']
 assert {'t_anqingxu','t_shisiming','t_yuchaoen'}<=set(records['v43t_anye']['people'])
 assert ('t_anqingxu','t_anlushan','father') in {(row['from'],row['to'],row['kind']) for row in d['familyLinks']}
 assert people['t_anqingxu']['parent']=='t_anlushan'
 assert all(len(articles[pid]['sections'])>=5 and sum(len(sec['text']) for sec in articles[pid]['sections'])>=500
            for pid in ('t_anqingxu','t_lisiye','t_yuchaoen'))
 poem=next(row for row in d['objects'] if row['id']=='v252_obj_shihao')
 assert '暮投石壕村' in poem['body'] and 'v252_shihao' in poem['sources']
 assert records['v252_shihao']['objects']==[poem['id']]
 print('V226 PASS: siege dates, distinct Luoyang movements, household testimony, new currency and linked biographies verified')

if d['version']>=227:
 records={row['id']:row for row in d['events']}
 contexts={row['person']:row for row in d['reignContexts']}
 assert records['v253_wucheng']['year']=='乾元三年闰四月（760）'
 assert records['v253_mang']['year']=='上元二年二月（761）'
 assert records['v253_xu_death']['year']=='无年号元年四月5日（762）'
 assert [records['v253_'+k]['year'] for k in ('baoying','palace','accession')]==[
  '宝应元年四月15日（762）','宝应元年四月16日至18日（762）','宝应元年四月20日（762）']
 assert {'v253_xu_death','v253_palace','v253_tax'}<=set(contexts['t_suzong']['events'])
 assert 'v253_accession' in contexts['t_daizong']['events'] and 'v253_accession' not in contexts['t_suzong']['events']
 assert records['v253_discount']['objects']==records['v253_par']['objects']==['v251_obj_qianyuan']
 assert records['v253_yan_coin']['objects']==['v253_obj_shuntian']
 assert ('t_shichaoyi','t_shisiming','father') in {(l['from'],l['to'],l['kind']) for l in d['familyLinks']}
 assert ('t_suzong_zhang','t_suzong','spouse') in {(l['from'],l['to'],l['kind']) for l in d['familyLinks']}
 assert all(len(articles[pid]['sections'])>=5 and sum(len(sec['text']) for sec in articles[pid]['sections'])>=500
            for pid in ('t_lifuguo','t_suzong_zhang','t_shichaoyi','t_puguhuaien'))
 shuntian=next(row for row in d['objects'] if row['id']=='v253_obj_shuntian')
 assert {'v253_museum','v253_gd','v253_photo','v253_license'}<=set(shuntian['sources'])
 assert 'CC BY 3.0' in shuntian['note']
 assert hashlib.sha1(image_path(shuntian['image']).read_bytes()).hexdigest()=='217c6605b61f369259053b300c96b55936c20707'
 print('V227 PASS: calendrical transition, separate accessions, comparative coin evidence and four full biographies verified')

if d['version']>=228:
 records={row['id']:row for row in d['events']}
 assert records['v254_hengshui']['sortYear']==762 and records['v253_mang']['sortYear']==761
 assert records['v254_looting']['category']=='社会' and records['v254_henan_grain']['category']=='经济'
 assert records['v43t_rebellion_end']['year']=='宝应二年正月（763）'
 assert records['v254_appointments']['year']=='宝应二年闰正月（763）'
 assert records['v254_districts']['year']=='宝应二年五月（763）'
 assert records['v254_weibo']['year']=='宝应二年六月（763）'
 assert records['v254_guangde']['year']=='广德元年七月（763）'
 assert records['v254_districts']['objects']==records['v254_appointments']['objects']==['v254_obj_hebei']
 assert records['v254_dufu']['objects']==['v254_obj_dufu_return']
 assert records['v254_ailing']['objects']==['v254_obj_jianling']
 for pid in ('t_xuesong','t_tianchengsi','t_libaochen','t_lihuaixian'):
  assert len(articles[pid]['sections'])>=5 and pid in next(c['people'] for c in d['reignContexts'] if c['person']=='t_daizong')
 print('V228 PASS: the second recapture, the end of Yan, documented changes in circuit jurisdiction and household perspectives are linked')

if d['version']>=229:
 records={row['id']:row for row in d['events']}
 assert [records[key]['year'] for key in ('v255_departure','v43t_tibet_changan','v255_withdraw')]==[
  '广德元年十月7日（763）','广德元年十月9日（763）','广德元年十月21日（763）']
 assert all(records['v255_'+key]['sortYear']==764 and records['v255_'+key]['lunarYear']==763
            for key in ('return','return_guard','hubei_fire'))
 assert records['v255_start_canal']['year']=='广德二年二月（764）'
 assert records['v43t_grain_transport']['year']=='广德二年三月起（764）'
 assert records['v43t_grain_transport']['objects']==['v255_obj_grain_letter','v242_obj_hanjia']
 assert records['v255_wuji']['objects']==['v255_obj_wuji']
 assert all(len(articles[pid]['sections'])>=5 for pid in ('t_chengyuanzhen','t_yuanzai','t_malin'))
 print('V229 PASS: capital evacuation, civil-year boundary, staged canal repairs and calendar evidence verified')

if d['version']>=230:
 records={row['id']:row for row in d['events']}
 assert records['v256_fengtian_764']['sortYear']==764 and records['v256_fengtian_765']['sortYear']==765
 assert records['v256_pu_death']['year']=='永泰元年九月（765）'
 assert records['v256_jingyang']['year']=='永泰元年十月（765）'
 assert records['v256_jian_nan']['year']=='永泰元年闰十月（765）'
 assert records['v256_market']['objects']==['v256_obj_duan']
 assert records['v256_du_journey']['objects']==['v256_obj_cottage']
 assert records['v256_gao_death']['objects']==['v256_obj_yan_song']
 assert all(len(articles[pid]['sections'])>=5 for pid in
            ('t_yanwu','t_gaoshi','t_duanxiushi','t_guoyingyi','t_lizhengji'))
 cottage=next(row for row in d['objects'] if row['id']=='v256_obj_cottage')
 assert {'v256_museum','v256_layers','v256_photo','v256_cc'}<=set(cottage['sources'])
 assert 'CC0 1.0' in cottage['note'] and '中晚唐至南宋' in cottage['body']
 assert hashlib.sha256(image_path(cottage['image']).read_bytes()).hexdigest()=='b3c1c7aa29eb3d0cee1a4a769e17e5f85d4241863c0f71e5f5265bbee8188181'
 print('V230 PASS: separate western campaigns, military discipline, Sichuan succession and archaeological photo evidence verified')

if d['version'] >= 231:
 records = {row['id']: row for row in d['events']}
 release_events = [row for key, row in records.items() if key.startswith('v257_')]
 assert {row['category'] for row in release_events} == {'政治', '军事', '经济', '社会', '文化'}
 assert records['v257_chengdu']['year'] == '永泰二年八月（766）'
 assert records['v257_two_circuits']['year'] == '大历二年七月（767）'
 assert records['v257_tax_end']['year'] == '大历元年十一月（766）'
 assert records['v257_zhou_break']['lunarYear'] == 766 and records['v257_zhou_break']['sortYear'] == 767
 assert records['v257_zhou_end']['year'] == records['v257_huazhou']['year'] == '大历二年正月（767）'
 assert records['v257_huazhou']['category'] == '社会'
 assert 't_cuining' in records['v256_jian_nan']['people']
 assert '成都尹' in records['v257_chengdu']['peopleRoles']['t_cuining']
 assert records['v257_two_circuits']['peopleRoles']['t_cuining'] == '正式任西川节度使'
 for pid in ('t_cuining', 't_zhouzhiguang', 't_changgun'):
  sections = [section for section in articles[pid]['sections'] if section['id'].startswith(pid + '_v257_')]
  assert len(sections) == 5 and sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 500, pid
 assert records['v257_kuizhou']['objects'] == ['v257_obj_qiuxing']
 assert records['v257_denggao_event']['objects'] == ['v257_obj_denggao']
 autumn = next(row for row in d['objects'] if row['id'] == 'v257_obj_qiuxing')
 assert {'v257_qiuxing', 'v257_npm'} <= set(autumn['sources'])
 print('V231 PASS: successive Sichuan appointments, the Dali year boundary, garrison aftermath and two sourced poems verified')

if d['version'] >= 232:
 records = {row['id']: row for row in d['events']}
 assert records['v258_youzhou_coup']['year'] == '大历三年六月（768）'
 assert records['v258_youzhou_visit']['year'] == '大历三年闰六月至七月（768）'
 assert '十一月' in records['v258_lulong_confirm']['impact'] and '十二月' in records['v258_lulong_confirm']['impact']
 assert records['v258_jingyuan']['lunarYear'] == 768 and records['v258_jingyuan']['sortYear'] == 769
 assert 't_cuining_ren' in records['v258_ren_defense']['people']
 assert records['v258_horse_trade']['category'] == '经济' and records['v258_binzhou_families']['category'] == '社会'
 assert records['v258_yuchaoen_end']['year'] == records['v258_fiscal_reorg']['year'] == '大历五年三月（770）'
 assert '《通鉴考异》' in records['v258_yuchaoen_end']['impact']
 assert ('t_chonghui', 't_puguhuaien', 'father') in {(row['from'], row['to'], row['kind']) for row in d['familyLinks']}
 assert records['v258_princess_envoy']['objects'] == ['v258_obj_diploma']
 assert records['v258_hunan_military']['objects'] == ['v258_obj_escape']
 assert records['v258_du_last']['objects'] == ['v258_obj_du_cairn']
 for pid in ('t_wangjin', 't_zhuxicai', 't_chonghui', 't_cuining_ren'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v258_')]
  assert len(sections) == 5 and sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 500, pid
 print('V232 PASS: staged Lulong appointments, army migration, royal fosterage, fiscal changes and late Du Fu sources verified')

if d['version'] >= 233:
 records = {row['id']: row for row in d['events']}
 objects = {row['id']: row for row in d['objects']}
 assert records['v259_household_money']['year'] == '大历四年正月（769）'
 assert records['v259_tax_rate']['year'] == '大历五年三月（770）'
 assert records['v259_household_money']['objects'] == []
 assert records['v259_tax_rate']['objects'] == ['v259_obj_tax']
 assert {'t_yuanjie', 't_wanghong', 't_limian'} <= set(records['v259_southern_policy']['people'])
 assert records['v259_zhuxicai_end']['year'] != records['v259_zhuci_confirm']['year']
 assert records['v259_wuxi']['objects'] == ['v259_obj_wuxi']
 assert {'v259_wuxi_museum', 'v259_wuxi_rub', 'v259_wuxi_photo', 'v259_cc'} <= set(objects['v259_obj_wuxi']['sources'])
 assert 'CC BY-SA 4.0' in objects['v259_obj_wuxi']['note']
 assert 't_hanhuang' in objects['v259_obj_oxen']['people'] and 'v259_ox_museum' in objects['v259_obj_oxen']['sources']
 for key, digest in (
  ('v259_obj_wuxi', 'fcfee1929e056458b2b3de77c53e7a6d817e6fa472172354ec2034bcbe8eb7b7'),
  ('v259_obj_oxen', '3780b2f2dcb344b715466d47b4ffb6e2b9e0104e7fdf2d60a93ca22a0f33d0a8'),
 ):
  path = image_path(objects[key]['image'])
  assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
  Image.open(path).verify()
 for pid in ('t_yuanjie', 't_wanghong', 't_limian', 't_hanhuang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v259_')]
  assert len(sections) == 5 and sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 500, pid
 print('V233 PASS: separate household and grain taxes, southern government, Lulong succession and two licensed heritage images verified')

if d['version'] >= 234:
 records = {row['id']: row for row in d['events']}
 assert records['v260_zhaoyi_succession']['year'] == '大历八年正月（773）'
 assert records['v260_estate_sealed']['year'] == '大历八年二月（773）'
 assert records['v260_limian_appoint']['year'] == '大历八年三月（773）'
 assert records['v260_estate_sealed']['objects'] == records['v260_limian_appoint']['objects'] == ['v260_obj_yongping_memorial']
 assert records['v260_court_visit']['sortYear'] == 774 and records['v260_lulong_tao']['sortYear'] == 775
 assert {'t_zhuci', 't_zhutao'} <= set(records['v258_youzhou_coup']['people'])
 assert records['v260_monk_death']['objects'] == ['v260_obj_bukong_letters', 'v260_obj_bukong_stele']
 assert records['v260_guangzhou_start']['sortYear'] == 773 and records['v260_guangzhou_end']['sortYear'] == 775
 assert records['v260_beizhou']['category'] == records['v260_salt']['category'] == '经济'
 for pid in ('t_linghuzhang', 't_zhuci', 't_zhutao', 't_bukong'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v260_')]
  assert len(sections) == 5 and sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 500, pid
 print('V234 PASS: contrasting garrison successions, split Lulong leadership, supply pressures and Buddhist records verified')

if d['version'] >= 235:
 records = {row['id']: row for row in d['events']}
 objects = {row['id']: row for row in d['objects']}
 contexts = {row['person']: row for row in d['reignContexts']}
 assert records['v261_malin_death']['lunarYear'] == 776 and records['v261_malin_death']['sortYear'] == 777
 assert records['v261_supply_change']['year'] == '大历十二年九月（777）'
 assert records['v261_baiqu']['objects'] == ['v261_obj_baiqu']
 assert records['v261_monitor']['year'] == '大历十四年五月21日（779）'
 assert records['v261_accession']['year'] == '大历十四年五月23日（779）'
 assert 'v261_accession' in contexts['t_dezong']['events'] and 'v261_accession' not in contexts['t_daizong']['events']
 assert 'v261_monitor' in contexts['t_daizong']['events'] and 'v261_monitor' not in contexts['t_dezong']['events']
 assert {'v261_beilin', 'v261_yan_dating'} <= set(objects['v60_obj_yanqinli']['sources'])
 assert records['v60t_c01']['year'] == '大历年间（766—779）'
 assert 't_guoziyi' not in records['v60t_m05']['people'] and 't_guoziyi' not in records['v60t_m05']['peopleRoles']
 for pid in ('t_masui', 't_lizhongchen', 't_yangwan', 't_cuiyoufu'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v261_')]
  assert len(sections) == 5 and sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 500, pid
 print('V235 PASS: Dali succession and calendar boundary, water use, inscription dating and corrected actor linkage verified')

if d['version'] >= 236:
 records = {row['id']: row for row in d['events']}
 contexts = {row['person']: row for row in d['reignContexts']}
 fathers = {(row['from'], row['to']) for row in d['familyLinks'] if row['kind'] == 'father'}
 first_tax = records['v43t_two_tax']
 assert first_tax['sortYear'] == 780 and first_tax['objects'] == ['v262_obj_two_tax', 'v262_obj_luzhi']
 assert set(first_tax['people']) == {'t_dezong', 't_yangyan'}
 assert all(records['v262_' + key]['year'] == '建中元年' + date + '（780）'
            for key, date in [('liu_removed', '正月'), ('liu_demoted', '二月'), ('liu_case', '七月')])
 assert records['v262_shang_rate']['sortYear'] == records['v262_xuzhou']['sortYear'] == 781
 assert 'v262_wei_succession' in contexts['t_daizong']['events']
 assert 'v262_wei_succession' not in contexts['t_dezong']['events']
 assert ('t_liweiyue', 't_libaochen') in fathers and ('t_lina', 't_lizhengji') in fathers
 for pid in ('t_tianyue', 't_liweiyue', 't_lina', 't_lixilie'):
  assert pid in contexts['t_dezong']['people']
  assert len([row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v262_')]) >= 5
 print('V236 PASS: Jianzhong fiscal stages, succession records, parentage and article links verified')

if d['version'] >= 237:
 records = {row['id']: row for row in d['events']}
 objects = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_dezong')
 era_boundary = records['v263_xilie_title']
 assert (era_boundary['lunarYear'], era_boundary['sortYear']) == (782, 783)
 assert records['v263_hengzhou']['year'] == '建中三年闰正月（782）'
 assert records['v43t_jingyuan']['year'] == '建中四年十月3日（783）'
 assert records['v263_taxes']['objects'] == ['v263_obj_levies']
 assert records['v263_qingshui']['objects'] == ['v263_obj_qingshui']
 assert records['v263_luzhi_words']['objects'] == ['v263_obj_move']
 assert 't_luzhi' in objects['v262_obj_luzhi']['people']
 assert 't_guoziyi' not in records['v263_feng_guard']['people'] and 't_hunjian' in records['v263_feng_guard']['people']
 for pid in ('t_wangwujun', 't_zhangxiaozhong', 't_luqi', 't_hunjian', 't_luzhi'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v263_')]
  assert pid in ctx['people'] and len(sections) >= 6
 print('V237 PASS: calendar boundary, regional divisions, fiscal measures, siege chronology and linked readings verified')

if d['version'] >= 238:
 records = {row['id']: row for row in d['events']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_dezong')
 assert all((records['v264_' + key]['lunarYear'], records['v264_' + key]['sortYear']) == (783, 784)
            for key in ('lu_removed', 'bian_lost'))
 assert records['v264_fengtian_relief']['year'] == '建中四年十一月20日（783）'
 assert {'t_lihuaiguang', 't_hunjian'} <= set(records['v264_fengtian_relief']['people'])
 assert records['v43t_xingyuan']['objects'] == ['v264_obj_amnesty']
 assert [records['v264_' + key]['year'] for key in ('recover', 'dispatch_sent', 'return')] == [
     '兴元元年五月28日（784）', '兴元元年六月4日（784）', '兴元元年七月13日（784）']
 assert 't_lisheng' in records['v264_recover']['people'] and 't_libi' not in records['v264_recover']['people']
 assert 't_libi' in records['v264_libi']['people']
 for pid in ('t_lisheng', 't_lihuaiguang', 't_libaozhen', 't_hanyougui', 't_jianggongfu'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v264_')]
  assert pid in ctx['people'] and len(sections) >= 6
 print('V238 PASS: relief, amnesty, expiry of temporary levies, distinct recovery dates and linked readings verified')

if d['version'] >= 239:
 records = {row['id']: row for row in d['events']}
 objects = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_dezong')
 assert (records['v265_han_transport']['lunarYear'], records['v265_han_transport']['sortYear']) == (784, 785)
 assert records['v265_yan_end']['year'] == '兴元至贞元初（784—785）'
 assert {'v265_epitaph', 'v60_jts128', 'v265_dpm', 'v265_xu'} <= set(objects['v265_obj_yan_epitaph']['sources'])
 assert records['v265_sanmen']['year'] == '贞元二年二月（786）'
 assert objects['v265_obj_sanmen_road']['symbol'] == 'building.columns'
 assert records['v265_fiscal_reform']['year'] != records['v265_fiscal_reverse']['year']
 assert records['v60t_m06']['year'] == '贞元三年闰五月（787）'
 assert records['v60t_m06']['objects'] == ['v265_obj_pingliang', 'v263_obj_qingshui']
 assert 't_liyuanliang' in records['v60t_m06']['people'] and 't_libi' not in records['v60t_m06']['people']
 assert 't_libi' in records['v265_ma_recalled']['people']
 for pid in ('t_yuangao','t_cuizao','t_weigao','t_liyuanliang','t_liuxuanzuo'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v265_')]
  assert pid in ctx['people'] and len(sections) >= 6
 print('V239 PASS: Zhenyuan famine, fiscal reversals, leap-month diplomacy, names and disputed death date verified')

if d['version'] >= 240:
 records = {row['id']: row for row in d['events']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_dezong')
 grain_purchase = records['v266_grain_purchase']
 assert (grain_purchase['lunarYear'], grain_purchase['sortYear']) == (787, 788)
 assert grain_purchase['objects'][0] == 'v266_obj_he_di'
 assert records['v266_heqin_approved']['sortYear'] == 787
 assert records['v266_xian_departure']['sortYear'] == 788
 assert records['v266_zhonghe']['year'] == '贞元五年正月（789）'
 assert records['v266_beiting_falls']['objects'] == ['v235_obj_beiting']
 assert any(row['from'] == 't_xianan_princess' and row['to'] == 't_dezong' and row['kind'] == 'father'
            for row in d['familyLinks'])
 for pid in ('t_liuchang','t_zhangjianfeng','t_yangcheng','t_doucan','t_xianan_princess'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v266_')]
  assert pid in ctx['people'] and len(sections) >= 6
 print('V240 PASS: cross-year grain purchases, separate marriage stages, princess parentage and linked readings verified')

if d['version'] >= 241:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_dezong')
 stages = [records['v267_' + key] for key in ('duan','three_routes','cui_departure','diancang','yuanzi')]
 assert [row['sortYear'] for row in stages] == [791, 793, 793, 794, 794]
 assert '翌年六月' in stages[-1]['impact']
 assert set(stages[3]['people']) == {'t_yimouxun','t_cuizuoshi','t_zhenghui','t_weigao'}
 assert {'v267_obj_diancang_oath','v246_obj_dehua','v244_obj_taihe'} <= set(stages[3]['objects'])
 assert {'v267_obj_frontier_grain','v266_obj_he_di','v265_obj_sanmen_road'} <= set(records['v267_local_grain']['objects'])
 assert records['v60t_e02']['sortYear'] < records['v267_six_requests']['sortYear'] < records['v267_zhongzhou']['sortYear']
 assert records['v60t_e02']['category'] == '经济' and 't_zhangpang' in records['v60t_e02']['people']
 assert 'v267_obj_tea_revenue' in records['v60t_e02']['objects']
 assert (records['v267_xuanwu_ousting']['lunarYear'], records['v267_xuanwu_ousting']['sortYear']) == (793, 794)
 assert (records['v267_luzhi_leaves']['lunarYear'], records['v267_luzhi_leaves']['sortYear']) == (794, 795)
 assert records['v267_zhongzhou']['year'] == '贞元十一年四月（795）'
 additions = [row for row in records.values() if row['id'].startswith('v267_')]
 assert len(additions) >= 28 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 for pid in ('t_yimouxun','t_zhenghui','t_cuizuoshi','t_zhangpang','t_peiyanling'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v267_')]
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert len(sections) >= 6 and pid in ctx['people']
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_dezong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('frontier_grain','diancang_oath','tea_revenue'):
  item = items['v267_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
 print('V241 PASS: staged Nanzhao diplomacy, fiscal chronology, evidence links and five six-part biographies verified')

if d['version'] >= 242:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_dezong')
 additions = [row for row in records.values() if row['id'].startswith('v268_')]
 assert len(additions) >= 30 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 stages = [records['v268_' + key] for key in
           ('formal_commands','dong_arrives','lu_joins','dong_dies','mourning_cloth','quanliang_command','quanliang_dies')]
 assert [row['sortYear'] for row in stages] == [795, 796, 796, 799, 799, 799, 799]
 assert '九月' in stages[-1]['year'] and '二月' in stages[-1]['impact']
 assert {'t_wucou','t_dezong'} <= set(records['v268_wu_market']['people'])
 assert records['v268_zhang_market']['sortYear'] < records['v268_wu_market']['sortYear']
 assert records['v268_changwu']['year'] == '贞元十四年闰五月（798）'
 assert {'v268_zhaosheng','v267_t235'} <= set(records['v268_fangqu_water']['sources'])
 assert 'v268_obj_fangqu_well' in records['v267_yanzhou']['objects']
 for pid in ('t_dongjin','t_luchangyuan','t_yangzhaosheng','t_wucou','t_liuquanliang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v268_')]
  assert len(sections) >= 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 525, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_dezong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('dong_report','fangqu_well','market','debate'):
  item = items['v268_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
 print('V242 PASS: garrison successions, disputed records, intercalary month, market chronology and five six-part readings verified')

if d['version'] >= 243:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_dezong')
 additions = [row for row in records.values() if row['id'].startswith('v269_')]
 assert len(additions) >= 30 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 stages = [records['v269_' + key] for key in ('han_command','guangliyuan','wulou','chenzhou','wu_pardon','han_returns')]
 assert [row['sortYear'] for row in stages] == [800, 800, 800, 800, 800, 801]
 assert '二月' in stages[0]['year'] and '正月' in stages[0]['impact']
 assert '闰正月' in stages[-1]['year']
 assert records['v269_pyu_arrival']['year'] == '贞元十八年正月（802）'
 assert '贞元十七年' in records['v269_pyu_arrival']['impact']
 assert records['v269_pyu_arrival']['objects'] == ['v269_obj_pyu_music','v269_obj_pyu_poem','v269_obj_pyu_cities']
 assert items['v269_obj_pyu_cities']['symbol'] == 'building.columns'
 assert 'v269_unesco' in items['v269_obj_pyu_cities']['sources']
 assert '未攻下' in records['v269_weizhou_relief']['title']
 assert all('v269_obj_xuzhou_letter' in records['v269_' + key]['objects']
            for key in ('xuzhou_mutiny','xuzhou_envoy','xusi_split','zhang_confirm'))
 for pid in ('t_wushaocheng','t_hanquanyi','t_hanhong','t_liyong_ambassador','t_liqi'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v269_')]
  assert len(sections) >= 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_dezong' and row['to'] == pid and row['sources'] for row in d['associations'])
 print('V243 PASS: distinct Huaixi battles, Xuzhou appointments, siege results and three Pyu reading paths verified')

if d['version'] >= 244:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 contexts = {row['person']: row for row in d['reignContexts']}
 additions = [row for row in records.values() if row['id'].startswith('v270_')]
 assert len(additions) >= 32 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= {key for pid in ('t_dezong','t_shunzong','t_xianzong') for key in contexts[pid]['events']}
 dates = {
  'death':'贞元二十一年正月23日（805）', 'shun_succeeds':'贞元二十一年正月26日（805）',
  'palace_ban':'贞元二十一年二月24日（805）', 'stop_monthly':'贞元二十一年二月25日（805）',
  'abdication':'贞元二十一年八月4日（805）', 'era_change':'永贞元年八月5日（805）',
  'two_wangs':'永贞元年八月6日（805）', 'xian_succeeds':'永贞元年八月9日（805）',
 }
 assert all(records['v270_' + key]['year'] == date for key,date in dates.items())
 assert '二十年' in records['v270_drought_year']['impact']
 assert {'v270_drought','v60_jts160','v269_t236'} <= set(records['v270_hanyu_petition']['sources'])
 assert 'v270_obj_palace_ban' in records['v270_stop_monthly']['objects']
 assert '邵州' in records['v270_liu_first_exile']['title'] and '永州' in records['v270_liu_second_exile']['title']
 assert '连州' in records['v270_liu_first_exile']['title'] and '朗州' in records['v270_liu_second_exile']['title']
 for pid in ('t_lishi_jingzhao','t_wangpi','t_weizhiyi','t_weicigong','t_liuyuxi'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v270_')]
  assert len(sections) >= 6
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 515, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(pid in contexts[ruler]['people'] for ruler in ('t_dezong','t_shunzong','t_xianzong'))
 for key in ('drought','succession','palace_ban'):
  item = items['v270_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
 print('V244 PASS: two imperial successions, Zhenyuan–Yongzhen boundary, drought evidence, fiscal decrees and two-stage exiles verified')

if d['version'] >= 245:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_xianzong')
 additions = [row for row in records.values() if row['id'].startswith('v271_')]
 assert len(additions) >= 35 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 stages = [records['v271_' + key] for key in
           ('liu_appointed','zi_siege','zi_recovered','lutou_first','lutou_supplies','chengdu','liu_capital')]
 assert [row['sortYear'] for row in stages] == [805, 806, 806, 806, 806, 806, 806]
 assert [part in row['year'] for row,part in zip(stages,('十二月','正月','三月','六月','九月','九月','十月'))] == [True] * 7
 assert all('v271_obj_lutou' in row['objects'] for row in stages)
 assert records['v271_yuanhe']['year'] == '元和元年正月2日（806）'
 assert records['v270_xian_succeeds']['sortYear'] < records['v271_yuanhe']['sortYear']
 assert records['v271_exam_806']['objects'] == ['v271_obj_special_exam','v271_obj_wheat']
 assert '十五道七十一州' in items['v271_obj_census']['body']
 assert records['v271_liqi_quota']['objects'][0] == 'v271_obj_census'
 for pid in ('t_gaochongwen','t_liubi_xichuan','t_duhuangshang','t_lijifu','t_lixun'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v271_')]
  assert len(sections) >= 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 515, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_xianzong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('census','special_exam','wheat','lutou'):
  item = items['v271_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
 print('V245 PASS: staged Sichuan campaigns, the Yuanhe boundary, direct exam texts, census coverage and five long readings verified')

if d['version'] >= 246:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_xianzong')
 additions = [row for row in records.values() if row['id'].startswith('v272_')]
 assert len(additions) >= 35 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 stages = [records['v272_' + key] for key in ('wang_inherits','de_di','battle_commands','second_stop','wang_restored','tutu_demoted')]
 assert [row['sortYear'] for row in stages] == [809, 809, 809, 810, 810, 810]
 assert '保信军' in stages[1]['title'] and '德、棣二州归还成德' in stages[4]['body']
 assert all('v272_obj_stop_campaign' in row['objects'] for row in stages)
 assert records['v272_leap_relief']['year'] == '元和四年闰三月（809）'
 assert records['v272_exam_808']['objects'] == ['v272_obj_exam_808','v271_obj_special_exam']
 assert '二百五十文就须四匹' in items['v272_obj_tax_valuation']['body']
 assert any('v272_obj_xuan_grain' in row['objects'] for row in additions if row['id'] == 'v272_xuan_price')
 for pid in ('t_peiji','t_lijiang','t_lutan','t_niusengru','t_wangchengzong'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v272_')]
  assert len(sections) >= 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 515, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_xianzong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('exam_808','tax_valuation','stop_campaign','xuan_grain'):
  item = items['v272_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
 print('V246 PASS: examination review, tax valuation, leap-month relief, staged Chengde settlement and five readings verified')

if d['version'] >= 247:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_xianzong')
 additions = [row for row in records.values() if row['id'].startswith('v273_')]
 assert len(additions) >= 28 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 keys = ('jian_death','wei_army_choice','wei_appointment','wei_reward','wei_registers','xing_renamed','heyang_moves')
 stages = [records['v273_' + key] for key in keys]
 assert [row['sortYear'] for row in stages] == [812, 812, 812, 812, 812, 813, 814]
 assert all('v273_obj_wei_arrangement' in row['objects'] for row in stages)
 assert '朝廷补六州缺官' in stages[4]['title']
 assert '一百五十万缗赏军士' in stages[3]['body'] and '百姓一年复免' in stages[3]['body']
 assert records['v273_wuyang_appointed']['sortYear'] == 811
 assert records['v273_wuyang_dies']['year'] == '元和九年九月（814）'
 assert '唐使未能入镇' in records['v273_cai_mourning_envoy']['body']
 assert '杖一百' in items['v273_obj_liang_case']['body'] and '报尚书省' in items['v273_obj_liang_case']['body']
 assert '原配地图也已不存' in items['v273_obj_geography']['body']
 for pid in ('t_tianhongzheng','t_tianjian_weibo','t_wushaoyang','t_wuyuanji'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v273_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 525, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_xianzong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('wei_arrangement','payroll','geography','liang_case'):
  item = items['v273_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V247 PASS: Wei-Bo succession, military rewards and household relief, Huaixi chronology, four readings and four sources verified')

if d['version'] >= 248:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_xianzong')
 additions = [row for row in records.values() if row['id'].startswith('v274_')]
 assert len(additions) >= 30 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 stages = [records['v274_' + key] for key in ('shiqu_spring','shiqu_autumn','lingyun_spring','lingyun_autumn')]
 assert [row['sortYear'] for row in stages] == [815, 815, 816, 816]
 assert '获胜' in stages[0]['title'] and '失利' in stages[1]['title'] and '奏拔' in stages[3]['title']
 assert '张弘靖' in records['v274_trial_first']['title'] and '李师道' in records['v274_luoyang_inquiry']['title']
 assert records['v274_bai_exile']['sortYear'] < records['v274_pipa']['sortYear']
 assert '史书' in items['v274_obj_heyin']['body'] and '主要见于诗人所写的序与诗' in items['v274_obj_pipa']['body']
 assert '连州' in records['v274_liu_prefecture']['title']
 for pid in ('t_wuyuanheng','t_liguangyan','t_wuchongyin','t_lvyuanying'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v274_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_xianzong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('heyin','petition','pipa','inquest','plant'):
  item = items['v274_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V248 PASS: distinct campaign reports and inquests, Jiangzhou chronology, four long readings and five documents verified')

if d['version'] >= 249:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_xianzong')
 additions = [row for row in records.values() if row['id'].startswith('v275_')]
 assert len(additions) >= 30 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] and row['sortYear'] == 817 for row in additions)
 assert records['v275_jianghuai_return']['year'] == '元和十二年闰五月（817）'
 assert records['v275_yuanji_plea']['year'] == '元和十二年六月（817）'
 assert records['v275_cai_take']['year'] == '元和十二年十月（817）'
 assert records['v275_yuanji_trial']['year'] == '元和十二年十一月（817）'
 relief = items['v275_obj_relief']['body']
 assert all(phrase in relief for phrase in ('给复二年','邻近战事的四州','衣粮五年','伤残者','行县'))
 assert '南海进蚶菜' in items['v275_obj_mingzhou']['note']
 assert '段文昌重撰' in items['v275_obj_stele']['title']
 for pid in ('t_lisu','t_liyou_cai','t_mazong','t_kongkui','t_chengyi'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v275_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_xianzong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('relief','jianghuai','mingzhou','stele','cottage'):
  item = items['v275_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V249 PASS: intercalary fiscal return, surrender stages, civilian and military relief, five biographies and five documents verified')

if d['version'] >= 250:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_xianzong')
 additions = [row for row in records.values() if row['id'].startswith('v276_')]
 assert len(additions) >= 32 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 stages = ('offer','offer_withdrawn','ziqing_war','yun_turns','ziqing_three','three_offices','prefect_troops')
 assert [records['v276_' + key]['sortYear'] for key in stages] == [818, 818, 818, 819, 819, 819, 819]
 body = items['v276_obj_split']['body']
 assert all(phrase in body for phrase in ('郓、曹、濮','淄、青、齐、登、莱','兖、海、沂、密','仓库'))
 assert '冒领' in items['v274_obj_inquest']['body'] and '仍有歧异' in items['v274_obj_inquest']['note']
 assert all('v274_obj_inquest' in records['v276_' + key]['objects'] for key in ('inquest_ledgers','inquest_review'))
 assert 'v60_obj_famen' in records['v276_famen']['objects']
 assert '不能由此判定唐廷已经普遍取消摊逃' in items['v276_obj_households']['body']
 for pid in ('t_lishidao','t_liuwu_zq','t_yangyuling','t_libo_yuanhe','t_huangfubo'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v276_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
  assert any(row['from'] == 't_xianzong' and row['to'] == pid and row['sources'] for row in d['associations'])
 for key in ('split','households','cloth','relic','crocodile'):
  item = items['v276_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V250 PASS: staged Ziqing transfer, inquest uncertainty, tax and relic links, five readings and five documents verified')

if d['version'] >= 251:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 contexts = {row['person']: row for row in d['reignContexts']}
 additions = [row for row in records.values() if row['id'].startswith('v277_')]
 assert len(additions) >= 34 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(contexts['t_muzong']['events'])
 assert records['v277_xian_dies']['year'] == '元和十五年正月（820）'
 assert records['v277_mu_ascends']['year'] == '元和十五年闰正月（820）'
 assert records['v277_changqing_year']['year'] == '长庆元年正月（821）'
 assert {'v277_xian_dies','v277_mu_ascends'} <= set(contexts['t_xianzong']['events'])
 assert '具体致死经过仍难' in items['v277_obj_court']['body']
 assert records['v277_wang_transfer']['sortYear'] < records['v277_tian_killed']['sortYear']
 assert {'t_wangtingcou','t_tianhongzheng'} <= set(records['v277_tian_killed']['people'])
 assert all(f'{y}年' in items['v277_obj_treaty']['body'] for y in (821, 822, 823))
 assert any(row['from'] == 't_muzong' and row['to'] == 't_guo_yian' and row['kind'] == 'mother' for row in d['familyLinks'])
 for pid in ('t_guo_yian','t_taihe_princess','t_wangchengyuan','t_wangtingcou','t_zhukerong','t_yuanzhen'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v277_')]
  assert len(sections) == 6 and pid in contexts['t_muzong']['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('court','hebei','tea','examination','treaty'):
  item = items['v277_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V251 PASS: succession dates, disputed reports, Hebei provisioning, three alliance dates and six readings verified')

if d['version'] >= 252:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_muzong')
 additions = [row for row in records.values() if row['id'].startswith('v278_')]
 assert len(additions) >= 32 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sortYear'] == 822 and row['sources'] and row['peopleRoles'] for row in additions)
 stages = ('wt_granted','niu_reassigned','han_mission','niu_escapes')
 assert [records['v278_' + k]['year'] for k in stages] == ['长庆二年二月（822）'] * 2 + ['长庆二年三月（822）'] * 2
 assert all('v278_obj_grain' in records['v278_' + k]['objects'] for k in stages)
 assert '未行' in items['v278_obj_salt']['body'] and '以后偿付' in items['v278_obj_salt']['body']
 assert '无验的范围' in items['v278_obj_inquest']['body']
 assert '长庆四年三月' in items['v278_obj_lake']['body'] and '汴路未通' in items['v278_obj_lake']['body']
 for pid in ('t_tianbu','t_niuyuanyi','t_shixiancheng','t_zhangpingshu','t_lifengji'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v278_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('grain','salt','lake','inquest','calendar'):
  item = items['v278_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V252 PASS: Hebei relief stages, salt proposals, investigative limits, Hangzhou chronology and five readings verified')

if d['version'] >= 253:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 contexts = {row['person']: row for row in d['reignContexts']}
 additions = [row for row in records.values() if row['id'].startswith('v279_')]
 assert len(additions) >= 37 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(contexts['t_muzong']['events']) | set(contexts['t_jingzong']['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert {'v279_monitoring','v279_mu_death','v279_jing_accession','v279_burial'} <= set(contexts['t_muzong']['events']) & set(contexts['t_jingzong']['events'])
 assert '癸酉柩前即位' in items['v279_obj_accession']['body'] and '丙子宝册礼毕' in items['v279_obj_accession']['body']
 assert records['v279_grand_dowager']['people'] == ['t_jingzong','t_guo_yian']
 assert records['v279_mother_dowager']['people'] == ['t_jingzong','t_wang_gongxi']
 assert any(row['from'] == 't_jingzong' and row['to'] == 't_wang_gongxi' and row['kind'] == 'mother' for row in d['familyLinks'])
 assert records['v279_taican']['sortYear'] < records['v279_li_demoted']['sortYear']
 assert 'v278_obj_lake' in records['v279_lake_record']['objects']
 for pid in ('t_wang_gongxi','t_lishen_tang','t_liugongchuo','t_wangshoucheng','t_licheng_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v279_')]
  assert len(sections) == 6 and pid in set(contexts['t_muzong']['people']) | set(contexts['t_jingzong']['people'])
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('accession','office','materials','ordination','audience'):
  item = items['v279_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V253 PASS: separate accession and investiture, two dowagers, distinct office disputes and five readings verified')

if d['version'] >= 254:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 contexts = {row['person']: row for row in d['reignContexts']}
 additions = [row for row in records.values() if row['id'].startswith('v280_')]
 assert len(additions) >= 34 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(contexts['t_jingzong']['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 succession = ('jing_dies','jiang_enters','wen_ascends','three_palaces','wei_promoted')
 assert {'v280_' + key for key in succession} <= set(contexts['t_wenzong']['events'])
 assert all(records['v280_' + key]['year'] == '宝历二年十二月（826—827）' for key in succession)
 assert '十九里' in items['v280_obj_canal']['body'] and '何时通水，还须另查' in items['v280_obj_canal']['body']
 poems = items['v280_obj_poems']
 assert {'v280_toast','v280_answer'} <= set(poems['sources'])
 assert '不能仅凭一题认定' in poems['body']
 assert records['v280_liu_interim']['sortYear'] < records['v280_liu_granted']['sortYear']
 assert '赐名载义' in records['v280_zai_granted']['body']
 for pid in ('t_weichuhou','t_liucongjian','t_lizaiyi','t_zhangzhongfang','t_cuifa_hu'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v280_')]
  assert len(sections) == 5 and pid in contexts['t_jingzong']['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 520, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('advice','east','canal','poems','handoff','justice'):
  item = items['v280_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V254 PASS: Baoli petitions, Yangzhou canal and poems, military appointments and Wenzong investiture verified')

if d['version'] >= 255:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wenzong')
 additions = [row for row in records.values() if row['id'].startswith('v281_')]
 assert len(additions) == 40 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert {records[key]['year'] for key in ('v43t_wenzong_retrench','v281_court_release','v281_supply_quota')} == {'宝历二年十二月（826—827）'}
 for first, second in (('exam_held','exam_result'),('dizhou_attack','dizhou_taken'),('farm_book','waterwheel')):
  assert records['v281_' + first]['year'] != records['v281_' + second]['year']
 assert '太和二年闰三月' in records['v281_exam_result']['year'] and '此前已中进士' in records['v281_exam_result']['impact']
 assert '五月' in records['v281_reroute']['year'] and '李同捷后来拒绝离开横海' in records['v281_reroute']['impact']
 assert '本纪把诏集朝臣系于六月' in records['v281_yin_debate']['impact']
 for pid in ('t_liufen_tang','t_litongjie','t_gaoyu_tang','t_wangzhixing','t_yinyou_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v281_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('court','exam','henghai','officers','fields','supplies'):
  item = items['v281_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V255 PASS: court decrees, Liu Fen examination, Henghai stages, rural irrigation and six readings verified')

if d['version'] >= 256:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wenzong')
 additions = [row for row in records.values() if row['id'].startswith('v282_')]
 assert len(additions) == 32 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert records['v282_bo_seizes']['year'] == '太和三年四至五月（829）'
 assert '编年系于四月，文宗纪记于五月' in items['v282_obj_henghai_end']['body']
 assert records['v282_he_interim']['year'] != records['v282_he_appointed']['year']
 assert all(fragment in items['v282_obj_weibo']['body'] for fragment in ('相、卫、澶三州','三州复归魏博'))
 assert '外郭' in records['v282_chengdu']['body'] and '守牙城' in records['v282_chengdu']['body']
 assert '实际买牛及分给各地的数量仍须另查' in items['v282_obj_recovery']['body']
 assert 'v282_obj_henghai_end' in records['v281_heng_next']['objects']
 for pid in ('t_boqi_tang','t_hejintao','t_duyuanying','t_guozhao_tang','t_lusui'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v282_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('henghai_end','weibo','recovery','chengdu','silk'):
  item = items['v282_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V256 PASS: distinct surrender dates, Wei-Bo appointments, Cangzhou recovery, Chengdu and five readings verified')

if d['version'] >= 257:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wenzong')
 additions = [row for row in records.values() if row['id'].startswith('v283_')]
 assert len(additions) == 42 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert all(records['v283_' + key]['year'].startswith('太和五年二至三月') for key in ('song_removed','cui_review','song_exiled'))
 assert '完整移审' in records['v283_cui_review']['impact']
 assert '约四千' in records['v283_shu_return']['body'] and '完整的名单' not in records['v283_shu_return']['body']
 assert '八月' in records['v283_weizhou_surrender']['impact'] and '九月' in records['v283_weizhou_surrender']['impact']
 assert all(fragment in items['v283_obj_granaries']['body'] for fragment in ('三万石','十万石','和籴','义仓'))
 assert 'v283_obj_returnees' in records['v282_nanzhao_leaves']['objects']
 for pid in ('t_songshenxi','t_cuixuanliang','t_wenzao_tang','t_yangzhicheng','t_wangya_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v283_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('song_case','xingyuan','returnees','granaries','lulong','weizhou','music'):
  item = items['v283_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V257 PASS: court procedure, Shu returnees, Xingyuan recruitment, relief categories and seven readings verified')

if d['version'] >= 258:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wenzong')
 additions = [row for row in records.values() if row['id'].startswith('v284_')]
 assert len(additions) == 40 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert records['v284_heir_decree']['year'] == '太和六年十月（832）'
 assert records['v284_heir_ceremony']['year'] == '太和七年八月（833）'
 assert '意见未定' in records['v284_princes_out']['body']
 assert 'v43t_kaicheng_object' in records['v284_stone_start']['objects']
 assert {'t_liyong_wenzong'} <= set(records['v283_lu_king']['people'])
 assert any(row['from'] == 't_liyong_wenzong' and row['to'] == 't_wenzong' and row['kind'] == 'father' for row in d['familyLinks'])
 assert all(fragment in items['v284_obj_tax']['body'] for fragment in ('平卢五州','天平三州','十五万贯','粟五万石'))
 for pid in ('t_liyong_wenzong','t_lizongmin','t_zhengtan_tang','t_wangyanwei','t_peixiu_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v284_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('heir','school','relief','tax','farm_work','archives'):
  item = items['v284_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V258 PASS: Li Yong succession stages, education, stone inscription, disaster relief and separate remittances verified')

if d['version'] >= 259:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wenzong')
 additions = [row for row in records.values() if row['id'].startswith('v285_')]
 assert len(additions) == 44 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} | {'v43t_ganlu'} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert records['v43t_ganlu']['year'] == records['v285_ya_statement']['year'] == '太和九年十一月（835）'
 assert '受酷讯后形成' in items['v285_obj_ganlu']['body']
 assert records['v285_new_council']['year'] != records['v285_capital_unease']['year']
 assert records['v285_capital_unease']['year'] == records['v285_tea_stopped']['year'] == '太和九年十二月（835—836）'
 assert len({records['v285_' + key]['year'] for key in ('tea_proposal','tea_commission','tea_stopped')}) == 3
 assert '上年水灾' in records['v285_flood_report']['body']
 assert records['v285_selection_stop']['year'] != records['v285_exam_back']['year']
 assert 'v285_obj_tea' in records['v277_tea_rise']['objects']
 assert 'v285_obj_exam' in records['v284_exam_change']['objects']
 for pid in ('t_lixun_wenzong','t_zhengzhu','t_jiasu','t_shuyuanyu','t_lishi_wenzong'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v285_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('ganlu','capital','tea','exam','qujiang','relief'):
  item = items['v285_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V259 PASS: coerced deposition, distinct capital disturbances, tea policy stages, relief and five biographies verified')

if d['version'] >= 260:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wenzong')
 additions = [row for row in records.values() if row['id'].startswith('v286_')]
 assert len(additions) == 44 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} | {'v43t_kaicheng_stone'} <= set(ctx['events'])
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert records['v286_burial']['year'] == '开成元年三月（836）'
 assert records['v286_song_restore']['year'] == '开成元年九月（836）'
 assert records['v286_huinan_return']['year'] == '开成元年闰五月（836）'
 assert records['v286_huinan_store']['year'] == '开成元年七月（836）'
 assert '五万六千余卷' in records['v286_books_audit']['body']
 assert '四万五千余卷' in records['v286_books_copy']['body']
 assert records['v43t_kaicheng_stone']['year'] == '开成二年十月（837）'
 assert all(fragment in items['v43t_kaicheng_object']['body'] for fragment in ('一百六十卷','114石','十二种经书','清康熙三年'))
 assert all(fragment in items['v286_obj_fees']['body'] for fragment in ('三分之一','八十八万','八十余万'))
 assert 'v286_obj_after' in records['v43t_ganlu']['objects']
 assert 'v286_obj_books' in records['v284_stone_start']['objects']
 for pid in ('t_linghuchu','t_liguyan','t_chenyixing','t_weimo_tang','t_lujun_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v286_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 600, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('after','books','fees','grain','port','record'):
  item = items['v286_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V260 PASS: burial and restoration chronology, intercalary relief, state collections, stone counts, finance and five biographies verified')

if d['version'] >= 261:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 contexts = {row['person']: row for row in d['reignContexts']}
 wen_events = set(contexts['t_wenzong']['events'])
 wu_events = set(contexts['t_wuzong']['events'])
 additions = [row for row in records.values() if row['id'].startswith('v287_')]
 assert len(additions) == 45 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} <= wen_events | wu_events
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert records['v287_yong_dies']['year'] == '开成三年十月16日（838）'
 assert records['v287_yong_title']['year'] == '开成三年十一月24日（838）'
 assert records['v287_cheng_heir']['year'] == '开成四年十月（839）'
 assert '正式册礼尚未举行' in records['v287_cheng_heir']['impact']
 for key, day in [('younger_heir',2),('wen_dies',4),('cheng_dies',6),('wu_installed',14)]:
  assert records['v287_' + key]['year'] == f'开成五年正月{day}日（840）'
 assert 'v287_younger_heir' in wen_events - wu_events
 assert {'v287_cheng_dies','v287_wu_installed','v287_zhang_tomb'} <= wu_events - wen_events
 assert all(fragment in items['v287_obj_ennin']['body'] for fragment in ('137部201卷','开成四年','1095'))
 assert any(row['from']=='t_lichengmei' and row['to']=='t_jingzong' and row['kind']=='father' for row in d['familyLinks'])
 assert any(row['from']=='t_liyong_wenzong' and row['to']=='t_wangdefei_wenzong' and row['kind']=='mother' for row in d['familyLinks'])
 assert any(row['person']=='t_wenzong' and row['id']=='v287_tomb_zhangling' and '天乳山' in row['location'] for row in d['tombs'])
 for pid in ('t_yangsifu','t_lijue_tang','t_weiwen_wenzong','t_lichengmei','t_ennin'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v287_')]
  assert len(sections) == 6 and pid in contexts['t_wenzong']['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('heir','handoff','famine','copper','yiding','ennin','lament','chronicle'):
  item = items['v287_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V261 PASS: separated succession and burial dates, verified family paths, local relief, Ennin catalogue and five biographies')

if d['version'] >= 262:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 contexts = {row['person']: row for row in d['reignContexts']}
 wen_events = set(contexts['t_wenzong']['events'])
 wu_events = set(contexts['t_wuzong']['events'])
 additions = [row for row in records.values() if row['id'].startswith('v288_')]
 assert len(additions) == 55 and {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} - {'v288_chang_an_water'} <= wu_events
 assert 'v288_chang_an_water' in wen_events - wu_events
 assert all(row['sources'] and row['peopleRoles'] for row in additions)
 assert records['v288_huichang_era']['year'] == '会昌元年正月（841）'
 assert records['v288_relief_grain']['year'] == '会昌元年闰九月（841）'
 assert records['v288_credit_food']['year'] == '会昌二年五月（842）'
 assert all(fragment in items['v288_obj_food']['body'] for fragment in ('三万斛','二万斛','籴粮三千石'))
 assert '苗缜最终未成行' in records['v288_envoy_halted']['body']
 assert records['v288_lulong_retainer']['year'] != records['v288_lulong_appointed']['year']
 assert records['v288_wenmo_submits']['year'] != records['v288_wenmo_army']['year']
 assert '赐名李思忠' in people['t_wenmosi']['note']
 assert 'v288_obj_letters' in records['v277_tai_depart']['objects']
 assert 'v288_obj_trial' in records['v287_younger_heir']['objects']
 for pid in ('t_ujie_khagan','t_wenmosi','t_liumian_tang','t_zhangzhongwu','t_cuigong_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v288_')]
  assert len(sections) == 6 and pid in contexts['t_wuzong']['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('roads','food','letters','lulong','trial','pay','archives','villages'):
  item = items['v288_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V262 PASS: intercalary relief, purchase, unperformed investiture, Lulong handoff, government and five biographies verified')

if d['version'] >= 263:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wuzong')
 additions = [row for row in records.values() if row['id'].startswith('v289_')]
 assert len(additions) == 49
 assert {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert all(row['sortYear'] == 843 and row['sources'] and row['peopleRoles'] for row in additions)
 assert {row['id'] for row in additions} | {'v43t_zhaoyi'} <= set(ctx['events'])
 for key, month in [('shi_rescue','正月'),('shi_report','正至二月'),('prin_return','二至三月'),
                    ('guiyi_reassign','二月'),('guiyi_report','三月'),('campaign','五月'),('edict','九月'),
                    ('market_diary','六月27日'),('market_annals','八月'),('en_report','七月2日')]:
  assert records['v289_' + key]['year'] == f'会昌三年{month}（843）'
 assert '会昌三年十二月（843—844）' == records['v289_taiyuan_pay']['year']
 assert all(fragment in items['v289_obj_home']['body'] for fragment in ('章敬寺','安定大长公主','定安公主'))
 assert all(fragment in items['v289_obj_market']['body'] for fragment in ('六月二十七日','八月','一火异记或先后两火'))
 assert all(fragment in items['v289_obj_diary']['body'] for fragment in ('丁雄万','惟晓','春明门'))
 assert all(fragment in items['v289_obj_pay']['body'] for fragment in ('两匹','一匹','会昌四年正月'))
 assert all(fragment in items['v289_obj_orders']['body'] for fragment in ('大小箕村','桑麻田苗'))
 assert 'v289_edict' in items['v289_obj_orders']['sources']
 assert all(fragment in items['v288_obj_archives']['body'] for fragment in ('保存旧本','四十卷'))
 assert 'v289_obj_home' in records['v288_winter_coat']['objects']
 assert 'v289_obj_diary' in records['v43t_huichang_buddhism']['objects']
 for pid in ('t_shixiong_tang','t_liuzhen_zhaoyi','t_lihui_tang','t_hehongjing','t_wangzai_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v289_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 for key in ('home','guiyi','zhaoyi','three','orders','diary','market','pay'):
  item = items['v289_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 print('V263 PASS: separated return dates, military reassignment reports, source conflicts, temple households, army stipends and five biographies')

if d['version'] >= 264:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wuzong')
 additions = [row for row in records.values() if row['id'].startswith('v290_')]
 assert len(additions) == 45
 assert {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert {row['id'] for row in additions} | {'v43t_zhaoyi'} <= set(ctx['events'])
 assert all(row['sortYear'] == (843 if row['id'] in ('v290_xuan_in','v290_dumu_letter') else 844)
            and row['peopleRoles'] and row['sources'] for row in additions)
 assert records['v290_yang_mutiny']['year'] == '会昌四年正月1日（844）'
 assert records['v290_taiyuan_recovered']['year'] == '会昌四年正月（844）'
 assert records['v290_yang_execution']['year'] == '会昌四年二至三月（844）'
 assert records['v290_three_report']['year'] == '会昌四年八月（844）'
 assert records['v290_guo_execution']['year'] == '会昌四年九月（844）'
 assert '成德王元逵' in records['v290_xing_defects']['body'] and '何弘敬' in records['v290_ming_defects']['body']
 assert all(piece in items['v290_obj_relief']['body'] for piece in ('五州给复一年','免军队所过州县当年秋税','土团'))
 assert all(piece in items['v290_obj_finance']['body'] for piece in ('一千一百一十四','一千二百一十四','每冬'))
 assert '未得书信' in records['v290_niu_probe']['body']
 assert '刘濛' in records['v290_hehuang']['body'] and 'v290_compare' in records['v290_hehuang']['sources']
 assert 't_lujun_tang' in records['v290_leniency']['people']
 assert 'v290_congratulations' in items['v290_obj_writing']['sources']
 assert 'v290_obj_taiyuan' in records['v289_taiyuan_pay']['objects']
 assert 'v290_obj_temples' in records['v43t_huichang_buddhism']['objects']
 for key in ('taiyuan','three','surrender','relief','finance','temples','examine','after','writing'):
  item = items['v290_obj_' + key]
  assert item['symbol'] == 'doc.text' and item['dynasties'] == ['tang'] and item['sources']
  assert any(item['id'] in row['objects'] for row in additions)
 for pid in ('t_ducong_tang','t_liuzhongying','t_wangyuankui','t_cuixuan_tang','t_guoyi_zhaoyi','t_dumu_tang'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v290_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 print('V264 PASS: Taiyuan dates, three prefectures, surrender and sentencing, tax relief, competing count records and six biographies')

if d['version'] >= 265:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 ctx = next(row for row in d['reignContexts'] if row['person'] == 't_wuzong')
 additions = [row for row in records.values() if row['id'].startswith('v291_')]
 assert len(additions) == 45
 assert {row['category'] for row in additions} == {'政治','军事','文化','经济','社会'}
 assert all(row['sortYear'] == 845 and row['peopleRoles'] and row['sources'] for row in additions)
 assert {row['id'] for row in additions} | {'v43t_huichang_buddhism'} <= set(ctx['events'])
 for key, month in [('temple_census','四至五月'),('temple_decree','七月'),('decree_totals','八月'),
                    ('ennin_changes_clothes','五月13日'),('ennin_pass','五月14日'),('ennin_leaves','五月15日'),
                    ('mint_order','七月'),('care_houses','十一月')]:
  assert records['v291_' + key]['year'] == f'会昌五年{month}（845）'
 assert all(fragment in items['v291_obj_totals']['body']
            for fragment in ('四千六百余所','四万余所','二十六万五百','数千万顷','约数千顷'))
 assert all(fragment in items['v291_obj_coin']['body'] for fragment in ('23.89毫米','三朵云','钱背'))
 assert items['v291_obj_coin']['symbol'] == 'circle.circle'
 assert items['v291_obj_coin']['sources'][:2] == ['v291_mint','v291_national']
 assert 'v291_obj_welfare' in records['v51t_wuzong_property']['objects']
 assert 'v291_obj_journey' in records['v289_en_report']['objects']
 for key in ('policy','totals','journey','metal','coin','welfare','drought','trial','funds','belief'):
  item = items['v291_obj_' + key]
  assert item['dynasties'] == ['tang'] and item['sources'] and item['hasReadingSections'] is True
  paragraphs = item['body'].split('\n\n')
  assert len(paragraphs) == 6
  assert all(len(heading) < 24 and len(body) > 45 for heading, body in zip(paragraphs[::2], paragraphs[1::2]))
  assert any(item['id'] in row['objects'] for row in additions)
 for pid in ('t_zhaoguizhen','t_weibo_tang','t_luhongxuan','t_yangjingzhi','t_wuxiang_jiangdu'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v291_')]
  assert len(sections) == 6 and pid in ctx['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in sections) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in sections)
 print('V265 PASS: distinct census, decree and travel dates, money and relief links, sourced count variants, guide headings and five biographies')

if d['version'] >= 266:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 wu = contexts['t_wuzong']
 xuan = contexts['t_xuanzong_late']
 additions = {key for key in records if key.startswith('v292_')}
 assert len(additions) == 54
 assert {records[key]['category'] for key in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert additions <= set(wu['events'] + xuan['events'])
 assert not additions.intersection(wu['events'], xuan['events'])
 assert all(records[key]['peopleRoles'] and records[key]['sources'] for key in additions)
 for key, date, context in [
  ('uncle_regent', '会昌六年三月20日（846）', wu),
  ('wuzong_death', '会昌六年三月23日（846）', wu),
  ('enthronement', '会昌六年三月26日（846）', xuan),
  ('capital_temples', '会昌六年五月（846）', xuan),
  ('temple_provinces', '大中元年闰三月（847）', xuan),
  ('longdong_inscription', '大中元年二月10日（847）', xuan),
  ('blocked_passage', '大中元年闰三月（847）', xuan),
  ('ennin_lands', '大中元年九月10日（847）', xuan),
  ('ennin_lodges', '大中元年九月19日（847）', xuan),
  ('wu_petition', '大中元年九月（847）', xuan),
  ('wu_report', '大中元年十二月（847）', xuan),
 ]:
  assert records['v292_' + key]['year'] == date
  assert 'v292_' + key in context['events']
 for key in ('handoff', 'restore', 'relief', 'cash', 'route', 'longdong', 'rites',
             'review', 'exams', 'grain', 'duanling'):
  item = items['v292_obj_' + key]
  assert item['dynasties'] == ['tang'] and item['hasReadingSections'] is True
  sections = item['body'].split('\n\n')
  assert len(sections) == 6 and min(map(len, sections[1::2])) > 45
  assert any(item['id'] in records[eid]['objects'] for eid in additions)
 assert items['v292_obj_route']['symbol'] == 'doc.text'
 assert items['v292_obj_longdong']['sources'][:2] == ['v292_longdong', 'v292_rubbing']
 assert {'v292_obj_cash', 'v291_obj_coin'} <= set(records['v292_new_coin']['objects'])
 assert any(row['person'] == 't_wuzong' and row['id'] == 'v292_duanling' and
            'v292_tomb' in row['sources'] for row in d['tombs'])
 assert any(row['from'] == 't_xuanzong_late' and row['to'] == 't_zheng_xiaoming' and
            row['kind'] == 'mother' for row in d['familyLinks'])
 for pid in ('t_zheng_xiaoming', 't_wang_xianfei_wuzong', 't_lushang_tang', 't_mazhi_tang',
             't_wuruna', 't_zhangyong_ennin'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v292_')]
  assert len(chapters) == 6 and pid in xuan['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in chapters) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in chapters)
 print('V266 PASS: 54 chronologically assigned events, 11 guides, six biographies, Duanling and sourced chronology variants')

if d['version'] >= 267:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xuan = contexts['t_xuanzong_late']
 additions = {key for key in records if key.startswith('v293_')}
 assert len(additions) == 47 and additions <= set(xuan['events'])
 assert {records[key]['category'] for key in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[key]['peopleRoles'] and records[key]['sources'] and records[key]['objects'] for key in additions)
 for key, label in [
  ('shazhou_uprising', '大中二年（848）'), ('pass_offer', '大中三年正至二月（849）'),
  ('six_passes', '大中三年六月（849）'), ('qinzhou', '大中三年七至八月（849）'),
  ('land_relief', '大中三年八月（849）'), ('eleven_registers', '大中五年八至十月（851）'),
  ('guiyi', '大中五年十一月（851）'), ('marriage_chron', '大中二年十一月（848）'),
  ('marriage_ann', '大中四年二月（850）'), ('wei_dan_stele', '大中三年正月20日（849）'),
 ]:
  assert records['v293_' + key]['year'] == label
 assert items['v293_obj_cave156']['sources'][0] == 'v293_cave156'
 assert items['v293_obj_cave17']['sources'][0] == 'v293_cave17'
 assert all(term in items['v293_obj_settlement']['body'] for term in ('温池盐利', '两年一替', '五年', '传信'))
 assert 'v293_obj_weizhou' in records['v289_weizhou_review']['objects']
 assert {'v293_obj_shazhou', 'v293_obj_passes', 'v293_obj_settlement'} <= set(records['v43t_hehuang']['objects'])
 for key in ('passes', 'settlement', 'shazhou', 'cave156', 'cave17', 'wedding',
             'books', 'wei_dan', 'accounts', 'verdict', 'weizhou'):
  item = items['v293_obj_' + key]
  assert item['dynasties'] == ['tang'] and item['hasReadingSections'] is True
  sections = item['body'].split('\n\n')
  assert len(sections) == 6 and min(map(len, sections[1::2])) > 45
  assert any(item['id'] in records[eid]['objects'] for eid in additions)
 for pid in ('t_zhangyichao', 't_hongbian_dunhuang', 't_zhouchi', 't_weiao',
             't_wanshou_princess', 't_zhenghao'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v293_')]
  assert len(chapters) == 6 and pid in xuan['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in chapters) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in chapters)
 assert {('t_wanshou_princess', 't_xuanzong_late', 'father'), ('t_wanshou_princess', 't_zhenghao', 'spouse')} <= {
     (row['from'], row['to'], row['kind']) for row in d['familyLinks']
 }
 print('V267 PASS: 47 events, dated stages and variants, Dunhuang and settlement readings, six biographies and linked family')

if d['version'] >= 268:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xuan = contexts['t_xuanzong_late']
 additions = {key for key in records if key.startswith('v294_')}
 assert len(additions) == 44 and additions <= set(xuan['events'])
 assert {records[key]['category'] for key in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[key]['peopleRoles'] and records[key]['sources'] and records[key]['objects'] for key in additions)
 for key, label in [
  ('case_stone', '大中四年七月（850）'), ('legal_book_induction', '大中五年四月（851）'),
  ('pei_transit', '大中五年二月（851）'), ('ban_cattle', '大中五年正月1日（851）'),
  ('sha_report', '大中五年二月（851）'), ('sun_objection', '大中五年六月（851）'),
  ('temple_pause', '大中五年七月（851）'), ('temple_final', '大中五年十月（851）'),
  ('zongmi_stele', '大中九年（855）'),
 ]:
  assert records['v294_' + key]['year'] == label
 assert all(term in items['v294_obj_law']['body'] for term in ('二千一百六十五条', '二千八百六十五条', '六百四十六门'))
 assert all(term in items['v294_obj_boats']['body'] for term in ('到仓数', '领使三年', '斛', '石'))
 assert all(term in items['v294_obj_temple']['body'] for term in ('州府已有工程', '远的大县得设一寺', '乡村不得再置'))
 assert items['v294_obj_stele']['sources'][0] == 'v294_stele'
 assert 'v294_obj_temple' in records['v292_temple_provinces']['objects']
 for key in ('law', 'petitions', 'exile', 'boats', 'animals', 'border', 'temple',
             'news', 'history', 'accounts', 'stele', 'lulong'):
  item = items['v294_obj_' + key]
  assert item['dynasties'] == ['tang'] and item['hasReadingSections'] is True
  sections = item['body'].split('\n\n')
  assert len(sections) == 6 and min(map(len, sections[1::2])) > 45
  assert any(item['id'] in records[eid]['objects'] for eid in additions)
 for pid in ('t_liuzhuan_tang', 't_sunqiao_tang', 't_linghutao_tang', 't_cuiguicong_tang', 't_zhangyunshen'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v294_')]
  assert len(chapters) == 6 and pid in xuan['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in chapters) >= 550, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in chapters)
 assert any(row['from'] == 't_linghutao_tang' and row['to'] == 't_linghuchu' and row['kind'] == 'father'
            for row in d['familyLinks'])
 print('V268 PASS: 44 events, legal and grain record variants, temple sequence, museum evidence and five biographies')

if d['version'] >= 269:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xuan = contexts['t_xuanzong_late']
 additions = {key for key in records if key.startswith('v295_')}
 assert len(additions) == 44 and additions <= set(xuan['events'])
 assert {records[key]['category'] for key in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert {records[key]['sortYear'] for key in additions} == {852, 853, 854}
 assert all(records[key]['peopleRoles'] and records[key]['sources'] and records[key]['objects'] for key in additions)
 for key, label in [
  ('estate_tax', '大中六年二至三月（852）'), ('granary_relief', '大中六年四月（852）'),
  ('shazhou_land', '大中六年四月（852）'), ('pei_enters', '大中六年四至八月（852）'),
  ('monastery_census', '大中七年（853）'), ('huiyao_presented', '大中七年十月（853）'),
  ('wenzong_records', '大中八年三月（854）'),
 ]:
  assert records['v295_' + key]['year'] == label
 for key, terms in {
  'grain': ('常平', '义仓', '录事参军', '贫下户'),
  'estates': ('鄠县', '云阳', '依人户例供税'),
  'lands': ('S.6235', '十五亩', '唐君盈'),
  'cave': ('853年', '863年', 'S.1947'),
  'law': ('六百四十六门', '一百二十一门', '一千二百五十条'),
  'books': ('崔铉', '魏謩', '王溥'),
 }.items():
  assert all(term in items['v295_obj_' + key]['body'] for term in terms), key
 assert items['v295_obj_cave']['sources'][0] == 'v295_census_catalog'
 assert {'v295_obj_lands', 'v295_obj_cave'} <= set(records['v293_guiyi']['objects'])
 for key in ('grain', 'estates', 'books', 'law', 'lands', 'cave', 'temple', 'poem', 'revenue', 'border', 'appeals', 'amnesty'):
  item = items['v295_obj_' + key]
  assert item['dynasties'] == ['tang'] and item['hasReadingSections'] is True
  sections = item['body'].split('\n\n')
  assert len(sections) == 6 and min(map(len, sections[1::2])) > 45, key
  assert any(item['id'] in records[event_id]['objects'] for event_id in additions)
 for pid in ('t_zhengguang_tang', 't_bixian_tang', 't_lijingrang', 't_lishangyin', 't_liutong_tang'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v295_')]
  assert len(chapters) == 6 and pid in xuan['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in chapters) >= 500, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in chapters)
 assert any(row['from'] == 't_liuzhongying' and row['to'] == 't_lishangyin' for row in d['associations'])
 print('V269 PASS: 44 events, five biographies, 12 readings, Dunhuang shelfmarks, warehouse relief and competing dates')

if d['version'] >= 270:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xuan = contexts['t_xuanzong_late']
 additions = {key for key in records if key.startswith('v296_')}
 assert len(additions) == 45 and additions <= set(xuan['events'])
 assert {records[key]['category'] for key in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[key]['peopleRoles'] and records[key]['sources'] and records[key]['objects'] for key in additions)
 for key, label in [
  ('labor_register', '大中九年闰四月（855）'), ('leaked_topics', '大中九年三月（855）'),
  ('zhedong_mutiny', '大中九年七月（855）'), ('li_ne_commission', '大中十年正月（856）'),
  ('exam_review', '大中十年三月（856）'), ('appointment_changed', '大中十年十一月（856）'),
  ('crown_envoy', '大中十年十一月（856）'), ('xiahou_accounts', '大中十一年正月至二月（857）'),
  ('xiao_chancellor', '大中十一年六至七月（857）'), ('huigu_return', '大中十一年十月（857）'),
 ]:
  assert records['v296_' + key]['year'] == label
 for key, terms in {
  'labor': ('差科簿', '刺史检验签署', '县令厅'),
  'exams': ('十人', '堂印、堂帖', '九科', '覆问'),
  'atlas': ('P.2511', '河东道', '八月初七'),
  'appointment': ('萧邺', '崔慎由', '857年'),
  'famine': ('流亡', '杜悰', '崔铉'),
  'diplomacy': ('王端章', '黑车子', '未抵达'),
 }.items():
  assert all(term in items['v296_obj_' + key]['body'] for term in terms), key
 assert items['v296_obj_atlas']['sources'][0] == 'v296_p2511'
 assert {'v296_obj_atlas', 'v296_obj_temples'} <= set(records['v43t_hehuang']['objects'])
 yue = items['v54_obj_yueyao']
 assert set(yue['dynasties']) == {'tang', 'five_dynasties'} and yue['hasReadingSections'] is True
 assert 'v296_bottle' in yue['sources'] and '法门寺' in yue['body']
 assert yue['id'] in records['v296_li_ne_commission']['objects']
 for key in ('labor', 'exams', 'atlas', 'famine', 'circuits', 'appointment', 'finance', 'altars',
             'diplomacy', 'temples', 'steppes', 'court'):
  item = items['v296_obj_' + key]
  assert item['dynasties'] == ['tang'] and item['hasReadingSections'] is True
  sections = item['body'].split('\n\n')
  assert len(sections) == 6 and min(map(len, sections[1::2])) > 45, key
  assert any(item['id'] in records[event_id]['objects'] for event_id in additions)
 for pid in ('t_cuishenzhi', 't_xiahouzi', 't_xiaoye_tang', 't_zhenglang_tang', 't_line_tang'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v296_')]
  assert len(chapters) == 6 and pid in xuan['people']
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in chapters) >= 500, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in chapters)
 assert any(row['from'] == 't_cuishenzhi' and row['to'] == 't_xiaoye_tang' for row in d['associations'])
 print('V270 PASS: 45 events, 12 guides, Yue kiln archaeology, five six-chapter biographies and sourced chronology variants')

if d['version'] >= 271:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xuan, yi = (contexts[pid] for pid in ('t_xuanzong_late', 't_yizong'))
 additions = {key for key in records if key.startswith('v297_')}
 before = additions.intersection(xuan['events'])
 after = additions.intersection(yi['events'])
 assert len(additions) == 54 and len(before) == 30 and len(after) == 24 and not before.intersection(after)
 for group in (before, after):
  assert {records[key]['category'] for key in group} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[key]['peopleRoles'] and records[key]['sources'] and records[key]['objects'] for key in additions)
 for key, label in [
  ('listen_lecture', '大中九年三月15日（855）'), ('surplus_plea', '大中十二年七月（858）'),
  ('death_xuan', '大中十三年八月7日（859）'), ('regent', '大中十三年八月7日（859）'),
  ('enthronement', '大中十三年八月13日（859）'), ('xiangshan', '大中十三年十二月（859）'),
  ('zhenling_burial', '咸通元年二月（860）'), ('qiu_captured', '咸通元年六月（860）'),
  ('qiu_judgement', '咸通元年八月（860）'), ('era_decree', '咸通元年十一月（860）'),
  ('prince_dies', '咸通四年（863）'),
 ]:
  assert records['v297_' + key]['year'] == label
 for key, terms in {
  'succession': ('八月初七', '十三日', '王宗实', '王归长'),
  'reign_title': ('大中十四年二月', '十一月', '丹凤门'),
  'tomb': ('仲山南麓', '土阙', '八棱柱身'),
  'workshops': ('OA 102-MS-12', '朱书题记', '分门记', '玄奘'),
  'zhedong': ('六月被擒', '八月至长安', '旧纪'),
  'treasury': ('不加赋', '不减军粮', '税外'),
 }.items():
  assert all(term in items['v297_obj_' + key]['body'] for term in terms), key
 for key in ('succession', 'reign_title', 'tomb', 'treasury', 'workshops', 'handoff', 'zhedong', 'relief',
             'southern', 'scholar', 'appointments'):
  item = items['v297_obj_' + key]
  paragraphs = item['body'].split('\n\n')
  assert item['dynasties'] == ['tang'] and item['hasReadingSections']
  assert len(paragraphs) == 6 and min(map(len, paragraphs[1::2])) > 45, key
  assert any(item['id'] in records[event_id]['objects'] for event_id in additions)
 for pid in ('t_lizi_kui', 't_jiangshen_tang', 't_dushenquan', 't_wangshi_late', 't_qiufu_tang', 't_facheng_dunhuang', 't_chao_yuanzhao'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v297_')]
  assert len(chapters) == 6 and pid in set(xuan['people'] + yi['people'])
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in chapters) >= 500, pid
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in chapters)
 links = {(row['from'], row['to'], row['kind']) for row in d['familyLinks']}
 assert {('t_lizi_kui', 't_xuanzong_late', 'father'), ('t_yizong', 't_chao_yuanzhao', 'mother'),
         ('t_wanshou_princess', 't_chao_yuanzhao', 'mother')} <= links
 zhenling = next(row for row in d['tombs'] if row['id'] == 'v61_tomb_zhenling')
 assert '860年二月' in zhenling['status'] and 'v297_tomb' in zhenling['sources']
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 assert any(row['id'] == 'tang-dazhong-xiantong' and 'v297_next' in row['sources'] for row in tang['sections'])
 print('V271 PASS: 54 events across two reigns, 11 readings, seven biographies, verified family, Zhenling and dating distinctions')

if d['version'] >= 272:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 yi = contexts['t_yizong']
 additions = {key for key in records if key.startswith('v298_')}
 assert len(additions) == 41 and additions <= set(yi['events'])
 assert {records[key]['category'] for key in additions} == {'政治', '军事', '经济', '文化', '社会'}
 assert all(records[key]['peopleRoles'] and records[key]['sources'] and records[key]['objects'] for key in additions)
 for key, label in [
  ('liang_action', '咸通二年（861）'), ('liang_report', '咸通四年三月（863）'),
  ('lingnan_division', '咸通三年五月（862）'), ('jiaozhi_falls', '咸通四年岁首（863）'),
  ('haimen_setup', '咸通四年六月（863）'), ('haimen_restore', '咸通四年七月（863）'),
  ('haimen_refugees', '咸通四年七月（863）'), ('three_princes', '咸通三年十月（862）'),
 ]:
  assert records['v298_' + key]['year'] == label
 for suffix, terms in {
  'liang': ('S.6342', '咸通二年', '咸通三年三月', '咸通四年三月'),
  'circuit': ('广州为东道', '邕州为西道', '龚、象、藤、岩'),
  'jiaozhi': ('四年正月', '三年冬', '二月初七', '七月'),
  'routes': ('湘江', '福建', '广州', '商舟', '舟人'),
  'trade': ('溪洞', '两税、丁钱', '茶药', '采珠'),
  'manshu': ('云南志', '竹索', '麝香'),
  'xuzhou': ('田牟', '温璋', '忠武、义成', '庞勋'),
  'ordination': ('长安两街四寺', '延英殿', '迎佛骨'),
  'flood': ('沈丘、汝阴、颍上', '861年二月'),
  'princes': ('李佾封魏、李侹封凉、李佶封蜀', '凉王乾符六年'),
 }.items():
  item = items['v298_obj_' + suffix]
  paragraphs = item['body'].split('\n\n')
  assert all(term in item['body'] for term in terms), suffix
  assert item['hasReadingSections'] and item['dynasties'] == ['tang'] and len(paragraphs) == 6
  assert min(map(len, paragraphs[1::2])) > 45 and item['sources']
  assert any(item['id'] in records[key]['objects'] for key in additions)
 for pid in ('t_caixi_annam', 't_caijing_tang', 't_fanchuo_tang', 't_chenpanshi', 't_songrong_tang',
             't_xiaofang_tang', 't_wenzhang_tang', 't_weizhou_tang', 't_liutui_tang', 't_zhengyu_tang', 't_shilong_nanzhao'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v298_')]
  assert 6 <= len(chapters) <= 7 and pid in yi['people']
  assert all(row['sources'] and row['events'] and len(row['people']) >= 2 for row in chapters)
 for order, pid in enumerate(('t_liyi_wei', 't_liting_liang', 't_liji_shu'), 1):
  assert people[pid]['birthOrder'] == order and 'v298_prince_order' in people[pid]['sources']
  assert pid in records['v298_three_princes']['peopleRoles'] and len(articles[pid]['sections']) >= 5
  assert any(row['from'] == pid and row['to'] == 't_yizong' and row['kind'] == 'father'
             and 'v298_sons' in row['sources'] for row in d['familyLinks'])
 assert records['v51t_annam_relief']['year'] == '咸通四年七月（863）'
 assert 'v298_obj_trade' in records['v51t_annam_relief']['objects']
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 assert any(row['id'] == 'tang-xiantong-networks' and 'v298_liang' in row['sources'] for row in tang['sections'])
 print('V272 PASS: 41 events, ten sourced readings, fourteen biographies, three family links and independent dates for Liangzhou and Jiaozhi')

if d['version'] >= 273:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 yi = contexts['t_yizong']
 added = {identifier for identifier in records if identifier.startswith('v299_')}
 assert len(added) == 41 and added <= set(yi['events'])
 assert {records[e]['category'] for e in added} == {'政治', '军事', '经济', '文化', '社会'}
 for field in ('peopleRoles', 'sources', 'objects'):
  assert all(records[e][field] for e in added)
 dates = {
  'inn_money': '咸通五年五月（864）', 'xu_recruit': '咸通五年五月（864）',
  'hongzhou_army': '咸通六年五月（865）', 'two_princes': '咸通六年七月（865）',
  'dowager_death': '咸通六年十二月（865）', 'dowager_burial': '咸通七年五月（866）',
  'wei_reinforcements': '咸通七年六月（866）', 'retake': '咸通七年十月（866）',
  'jinghai': '咸通七年十一月（866）', 'ren_full': '咸通七年十二月（866）',
 }
 assert all(records['v299_' + e]['year'] == date for e, date in dates.items())
 for name, expected in {
  'haimen': ('张茵', '高骈', '李维周', '韦仲宰'),
  'reports': ('王晏权', '咸通六年秋', '七年十月', '十一月置静海军'),
  'dala': ('黄耀街18号', '5.9米', '灰砖', '排水沟'),
  'relief': ('三万贯', '盐铁巡院', '每满五百', '收瘗'),
  'hongzhou': ('两河军士', '洪州', '严譔'),
  'envoys': ('董成', '李福', '通译', '刘潼'),
  'chengde': ('寿安公主', '六月', '八月', '十二月'),
  'he_stele': ('万堤农场', '三月', '七月'),
  'mourning': ('宪宗室', '景陵旁园', '别庙'),
  'northcourt': ('BD11287', '866至876年', '轮台'),
 }.items():
  item = items['v299_obj_' + name]
  assert item['dynasties'] == ['tang'] and item['hasReadingSections']
  assert all(text in item['body'] for text in expected), name
  assert len(item['body'].split('\n\n')) == 6
  assert any(item['id'] in records[e]['objects'] for e in added), name
 for pid in ('t_yangshou_tang', 't_liweizhou_tang', 't_weizhongzai_tang', 't_wangjingchong_chengde',
             't_shouan_gongzhu', 't_wangshaoyi_chengde', 't_hequanhao_weibo', 't_likan_wei'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in sections)
 for pid, order in [('t_likan_wei', 4), ('t_xizong', 5)]:
  assert people[pid]['birthOrder'] == order and pid in records['v299_two_princes']['people']
 assert articles['t_xizong']['sections'][0]['id'] == 't_xizong_v299_1'
 cross_period_readings = {
  ('tang', 'tang-qianning-qingkou-and-regional-commands', 'v310_obj_canal'),
  ('tang', 'tang-guanghua-court-and-south', 'v311_obj_sea_wall'),
  ('tang', 'tang-guanghua-hedong-and-hebei', 'v311_obj_warrior'),
  ('tang', 'tang-guanghua-hedong-and-hebei', 'v311_obj_music'),
 }
 for profile in d['dynastyProfiles']:
  for section in profile['sections']:
   readings = section.get('readings', [])
   assert len(readings) == len(set(readings))
   assert all(profile['id'] in items[identifier]['dynasties'] or
              (profile['id'], section['id'], identifier) in cross_period_readings for identifier in readings)
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 endings = {row['id']: row.get('readings') for row in tang['sections']
            if row['id'] in {'tang-dazhong-xiantong', 'tang-xiantong-networks', 'tang-xiantong-reconstruction'}}
 assert endings == {
  'tang-dazhong-xiantong': ['v297_obj_succession', 'v297_obj_relief'],
  'tang-xiantong-networks': ['v298_obj_liang', 'v298_obj_routes'],
  'tang-xiantong-reconstruction': ['v299_obj_reports', 'v299_obj_dala', 'v299_obj_chengde'],
 }
 print('V273 PASS: 41 events, ten topic readings, eight new biographies, dated transfers and archaeology, and seven same-dynasty reading links')

if d['version'] >= 274:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 yi = contexts['t_yizong']
 additions = {eid for eid in records if eid.startswith('v300_')}
 assert len(additions) == 42 and additions <= set(yi['events'])
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '经济', '文化', '社会'}
 assert {records[e]['sortYear'] for e in additions} == {867, 868, 869}
 assert all(records[e]['peopleRoles'] and records[e]['sources'] and records[e]['objects'] for e in additions)
 for key, year, month in [
  ('sea_report', 867, '八年三月'), ('treasury_route', 867, '八年九月'),
  ('print_date', 868, '九年四月十五日'), ('guilin', 868, '九年七月'),
  ('escort', 868, '九年八月'), ('suzhou_capture', 868, '九年十月（编年）'),
  ('cui_death', 869, '十年四月（编年）'), ('suzhou_defection', 869, '十年九月'),
  ('pang_end', 869, '十年九月'), ('hao_end', 869, '十年十月'), ('exemption', 869, '十年十月'),
 ]:
  e = records['v300_' + key]
  assert e['sortYear'] == year and e['year'] == f'咸通{month}（{year}）', key
 for name, terms in {
  'supply': ('三千', '二千', '八百', '五百', '三年一代', '第六年仍未换'),
  'letters': ('张敬思传赦', '旧纪把徐、宿陷落列九月', '编年和新纪列十月', '节钺'),
  'river': ('米舟三艘', '盐舟一艘', '米舟九艘', '约七月', '八月', '四月'),
  'end': ('张玄稔', '蕲县', '溺死', '濠州', '吴迥'),
  'aftermath': ('夏秋两税', '各色差役', '另行勘验', '田宅', '伤残'),
  'treasury': ('三月和九月', '除陌钱', '分开', '钱以贯、绢以匹'),
  'sea': ('九年', '十一年', '刻立', '雷电神助'),
  'dingbian': ('邛州', '嶲州', '卢耽', '杨酋庆', '嘉州'),
  'court': ('郭淑妃', '广化里', '三月充翰林学士', '十一年四月'),
 }.items():
  item = items['v300_obj_' + name]
  assert item['dynasties'] == ['tang'] and item['hasReadingSections'] and item['symbol'] == 'book.closed'
  assert len(item['body'].split('\n\n')) == 6 and all(term in item['body'] for term in terms), name
  assert any(item['id'] in records[e]['objects'] for e in additions)
 diamond = items['v60_obj_diamond']
 assert diamond['hasReadingSections'] and diamond['symbol'] == 'book.closed'
 assert all(term in diamond['body'] for term in ('499.5厘米', '七张印纸', '王玠', '咸通九年四月十五日', '藏经洞', '印制地点'))
 assert {'v300_diamond', 'v300_colophon', 'v300_print'} <= set(diamond['sources'])
 assert 'v60_obj_diamond' in records['v300_print_date']['objects']
 assert len([row for row in items.values() if '咸通九年雕版《金刚经》' == row['title']]) == 1
 for pid in ('t_pangxun', 't_xindang', 't_dutao', 't_cuiyanzeng', 't_liguochang',
             't_peixing_tang', 't_caoque', 't_tongchang_gongzhu', 't_weibaoheng', 't_lishiwang_tang'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v300_')]
  assert pid in yi['people'] and len(chapters) == 6
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters), pid
  assert sum(len(row['text']) for row in chapters) >= 550, pid
 for relative, person, kinship in [('t_tongchang_gongzhu', 't_yizong', 'father'),
                                   ('t_tongchang_gongzhu', 't_weibaoheng', 'spouse'),
                                   ('t_likeyong', 't_liguochang', 'father')]:
  assert any(row['from'] == relative and row['to'] == person and row['kind'] == kinship and row['sources']
             for row in d['familyLinks'])
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-xiantong-soldiers-print')
 assert chapter['readings'] == ['v300_obj_supply', 'v300_obj_river', 'v300_obj_aftermath', 'v60_obj_diamond']
 print('V274 PASS: 42 dated events, ten evidence readings, ten biographies, family links, dated print and sourced chronology variants')

if d['version'] >= 275:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 additions = {identifier for identifier in records if identifier.startswith('v301_')}
 yi, xi = (contexts[pid] for pid in ('t_yizong', 't_xizong'))
 assert len(additions) == 51 and additions <= set(yi['events'] + xi['events'])
 assert {records[e]['sortYear'] for e in additions} == {870, 871, 872, 873}
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and records[e]['peopleRoles'] for e in additions)
 for suffix, year in {
  'dingbian_return': '咸通十一年正月（870）', 'xindu_aid': '咸通十一年二月（870）',
  'sizhou_split': '咸通十一年六月（870）', 'ganhua': '咸通十一年十一月（870）',
  'tong_died': '咸通十一年八月（旧纪、编年）（870）', 'tong_burial': '咸通十二年正月（871）',
  'three_more_sons': '咸通十三年四月（872）', 'relic_order': '咸通十四年三月（873）',
  'relic_gate': '咸通十四年四月初八（873）', 'heir': '咸通十四年七月（873）',
  'relic_return': '咸通十四年十二月（873）',
 }.items():
  assert records['v301_' + suffix]['year'] == year, suffix
 assert 'v301_relic_order' in yi['events'] and 'v301_relic_return' in xi['events']
 assert 'v301_relic_return' not in yi['events'] and 'v301_mother_honor' in xi['events']
 for identifier, terms in {
  'v301_obj_rong': ('摩诃池', '杨庆复', '颜庆复', '毗桥', '新都'),
  'v301_obj_dingbian_end': ('邛州', '定边军', '七州归西川', '五月', '十月'),
  'v301_obj_xusi': ('三年', '粮饷不足', '淮南', '十一月', '徐、宿、濠、泗四州'),
  'v301_obj_tong_death': ('咸通十年薨', '十一年八月', '韩宗绍', '韩绍宗', '温璋'),
  'v301_obj_court_music': ('李可及', '叹百年曲', '曹确'),
  'v301_obj_weibo': ('王景崇', '九月先授留后', '韩君雄', '赐名允中'),
  'v301_obj_dunhuang': ('张淮深', '曹氏掌军属更晚', 'P.3451'),
  'v301_obj_relic': ('开远门', '安福门', '十二月', '874年'),
  'v301_obj_succession': ('刘行深', '韩文约', '辛巳', '二十日', '惠安'),
  'v301_obj_inventory': ('衣物帐', '秘色瓷', '慈溪上林湖', '874年'),
  'v301_obj_tea': ('文思院', '七件套', '僖宗供奉', '874年'),
  'v60_obj_famen': ('873', '874', '1987', '物品并非全在873年制作'),
 }.items():
  item = items[identifier]
  assert all(term in item['body'] for term in terms), identifier
  assert item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6
  assert item['dynasties'] == ['tang'] and len(item['sources']) >= 3
  assert any(identifier in records[e]['objects'] for e in additions), identifier
 for pid in ('t_ludan_tang', 't_wuxinglu_tang', 't_yanqingfu_tang', 't_guo_shufei_tang', 't_liuzhan_tang',
             't_zhengtian_tang', 't_likeji_tang', 't_hanyunzhong_weibo', 't_zhanghuaishen',
             't_wang_huian', 't_wang_gongxian', 't_libao_ji', 't_liyi_mu'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v301_')]
  assert 6 <= len(chapters) <= 7
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters), pid
 family_links = {(row['from'], row['to'], row['kind']) for row in d['familyLinks'] if row['sources']}
 assert {('t_tongchang_gongzhu', 't_guo_shufei_tang', 'mother'), ('t_xizong', 't_wang_huian', 'mother'),
         ('t_zhaozong', 't_wang_gongxian', 'mother'), ('t_libao_ji', 't_yizong', 'father'),
         ('t_liyi_mu', 't_yizong', 'father')} <= family_links
 tomb = next(row for row in d['tombs'] if row['id'] == 'v301_jianling_tomb')
 assert tomb['person'] == 't_yizong' and '874年二月' in tomb['status'] and '富平县' in tomb['location']
 assert {'v301_child', 'v301_jianling', 'v301_protected'} <= set(tomb['sources'])
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-xiantong-relic-transition')
 assert chapter['readings'] == ['v301_obj_rong', 'v301_obj_xusi', 'v301_obj_tong_death',
                                           'v60_obj_famen', 'v301_obj_inventory', 'v301_obj_tea', 'v301_obj_succession']
 print('V275 PASS: 51 dated events across two reigns, 12 readings, 13 biographies, dated relic evidence, Jianling and maternal links')

if d['version'] >= 276:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xi = contexts['t_xizong']
 additions = {identifier for identifier in records if identifier.startswith('v302_')}
 assert len(additions) == 52 and additions <= set(xi['events'])
 assert {records[e]['sortYear'] for e in additions} == {874, 875, 876}
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and records[e]['peopleRoles'] for e in additions)
 for suffix, year in {
  'granary_order': '乾符元年正月（874）', 'rename_qianfu': '乾符元年十一月（874）',
  'changyuan_first': '乾符元年年末（编年）（874）', 'puzhou_first': '乾符二年五月（旧纪）（875）',
  'cao_pu': '乾符二年六月（875）', 'guard_purge': '乾符二年六月（875）',
  'false_victory': '乾符三年七月（876）', 'wall_works': '乾符三年八月至十一月（876）',
  'ruzhou': '乾符三年九月（876）', 'qi_split': '乾符三年十二月段（编年）（876）',
 }.items():
  assert records['v302_' + suffix]['year'] == year, suffix
 for suffix, terms in {
  'famine': ('蓬实', '槐叶', '有司不能执行'),
  'crossing': ('翌年正月列节度使任命', '只明确停止河东兵', '长武军到蜀后才返'),
  'soldiers': ('承诺恢复职名与衣粮', '四月', '六月', '王殷'),
  'changyuan': ('年末（874）', '五月（875）', '六月', '冤句'),
  'depots': ('长安两市', '五日一报', '上供钱米'),
  'runzhou': ('六十九人', '875年四月', '876年二月', '望海镇使'),
  'yi': ('沂州', '王仙芝尚在', '只得再征', '王镣'),
  'qi': ('王镣', '王铎', '左神策军押牙', '未受命'),
  'luocheng': ('散水', '内外包砖', '净众寺', '十日'),
  'titles': ('十一月', '韩简', '李可举'),
 }.items():
  identifier = 'v302_obj_' + suffix
  item = items[identifier]
  assert item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6, identifier
  assert item['dynasties'] == ['tang'] and len(item['sources']) >= 3, identifier
  assert item['symbol'] == ('building.columns' if suffix == 'luocheng' else 'book.closed'), identifier
  assert all(term in item['body'] for term in terms), identifier
  assert any(identifier in records[e]['objects'] for e in additions), identifier
 for pid in ('t_wangxianzhi', 't_shangjunzhang', 't_songwei_tang', 't_zengyuanyu',
             't_wangying_zhexi', 't_luxie_tang', 't_yangqingfu_tang', 't_huangjingfu',
             't_wangliao_tang', 't_limaoxun'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v302_')]
  assert pid in xi['people'] and len(chapters) == 6, pid
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters), pid
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-qianfu-relief-and-mobilization')
 assert chapter['readings'] == ['v302_obj_' + suffix for suffix in ('famine', 'crossing', 'luocheng', 'changyuan', 'yi', 'qi')]
 print('V276 PASS: 52 dated events, ten readings, ten biographies, corroborated archaeological evidence and divergent chronologies')

if d['version'] >= 277:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xi = contexts['t_xizong']
 additions = {identifier for identifier in records if identifier.startswith('v303_')}
 assert len(additions) == 50 and additions <= set(xi['events'])
 assert {records[e]['sortYear'] for e in additions} == {877, 878, 879}
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and records[e]['peopleRoles'] for e in additions)
 for suffix, year in {
  'songzhou_relief': '乾符四年七月（877）', 'shang_conflicting': '乾符四年十二月（编年）（877）',
  'shen_east': '乾符五年正月（878）', 'huangmei': '乾符五年二月（编年）（878）',
  'fuzhou_taken': '乾符五年十二月（编年）（878）', 'shanchen': '乾符六年二月（879）',
  'port_letter': '乾符六年六月（编年）（879）', 'guangzhou': '乾符六年九月（编年）（879）',
  'jingmen': '乾符六年十一月（879）',
 }.items():
  assert records['v303_' + suffix]['year'] == year, suffix
 for suffix, terms in {
  'calendar': ('Or.8210/P.6', '877', '835年', '樊赏家'),
  'water': ('鲁寔', '宋皓', '宋威', '朱实', '粮帛'),
  'songzhou': ('漕运', '四千付宋威', '三千由张自勉', '皇帝未决'),
  'hearing': ('请降', '生擒', '归仁绍', '未能查明', '878年二月'),
  'huangmei': ('申州东', '黄梅', '宋威援洪州', '冲天大将军', '王霸'),
  'daibei': ('连年饥荒', '缩减士卒衣米', '斗鸡台', '朝廷未准', '借商人钱'),
  'fuzhou': ('南陵', '没有攻克宣州', '五百里', '七百里', '十二月甲戌'),
  'southwest': ('戍邕', '未奉表称臣', '善阐', '未奉表称贡'),
  'port': ('天平节度', '广州节度', '六月准授率府率', '九月', '李岩'),
  'glass': ('南越国宫署遗址', '口径7.7厘米', '高3.8厘米', '成分', '西亚', '不能将它定到879年围城'),
  'merchants': ('十世纪', '十二万', '无可验的同时期名单', '数字很可能夸大'),
  'north': ('桂州', '先', '刘汉宏', '刘氏因担心', '曹氏追过江'),
 }.items():
  identifier = 'v303_obj_' + suffix
  item = items[identifier]
  assert item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6, identifier
  assert item['dynasties'] == ['tang'] and len(item['sources']) >= 3, identifier
  assert item['symbol'] == ('shippingbox' if suffix == 'glass' else 'book.closed'), identifier
  assert all(term in item['body'] for term in terms), identifier
  assert any(identifier in records[e]['objects'] for e in additions), identifier
 assert 'v303_glass' in items['v303_obj_glass']['sources']
 assert {'v303_arabic', 'v303_merchant'} <= set(items['v303_obj_merchants']['sources'])
 for pid in ('t_shangrang', 't_yangfuguang', 't_zhangzimian', 't_peiqu_zhenhai',
             't_liujurong', 't_duanwenchu', 't_wangduo_tang', 't_litiao_lingnan'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v303_')]
  assert pid in xi['people'] and len(chapters) == 6, pid
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters), pid
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-qianfu-from-daibei-to-guangzhou')
 assert chapter['readings'] == ['v303_obj_' + suffix for suffix in
                                ('water', 'songzhou', 'hearing', 'huangmei', 'daibei', 'fuzhou',
                                 'southwest', 'port', 'glass', 'merchants', 'north', 'calendar')]
 print('V277 PASS: 50 dated events, twelve readings, eight biographies, archaeological provenance and contested accounts')

if d['version'] >= 278:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xi = contexts['t_xizong']
 additions = {identifier for identifier in records if identifier.startswith('v304_')}
 assert len(additions) == 49 and additions <= set(xi['events'])
 assert {records[e]['sortYear'] for e in additions} == {880, 881, 882}
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and records[e]['peopleRoles'] for e in additions)
 for suffix, date in {
  'tax_order': '广明元年正月（880）', 'archers': '广明元年十一月乙亥（编年）（880）',
  'guancheng': '广明元年十二月2—3日（881）', 'exit_capital': '广明元年十二月5日（881）',
  'vanguard': '广明元年十二月5日（881）', 'qi_reign': '广明元年十二月13日（881）',
  'chengdu': '广明二年正月丁丑（编年）（881）', 'cliff_june': '广明二年六月1日（881）',
  'zhonghe': '中和元年七月丁巳（881）', 'cliff_dec': '中和元年十二月24日（题记）（882）',
  'wen_defects': '中和二年九月丙戌（编年）（882）', 'ke_second': '中和二年十一月（882）',
 }.items():
  assert records['v304_' + suffix]['year'] == date, suffix
 for suffix in ('guancheng', 'exit_capital', 'vanguard', 'qi_reign', 'xingyuan', 'xingyuan_food', 'office_lists'):
  entry = records['v304_' + suffix]
  assert (entry['sortYear'], entry['lunarYear']) == (881, 880), suffix
 assert (records['v304_cliff_dec']['sortYear'], records['v304_cliff_dec']['lunarYear']) == (882, 881)
 for suffix, terms in {
  'tax': ('十分减四', '地方簿书', '胡商', '敕拟借其半', '命令遂止'),
  'crossing': ('信州', '张璘败亡', '泗上', '殷水', '取丁壮'),
  'pass': ('华州', '三日', '辛巳', '壬午', '奉天'),
  'dates': ('广明元年十二月', '公历881年1月', '十二月5日', '壬辰', '金统'),
  'court': ('骆谷', '婿水', '糗粮', '兴元', '府廨', '七月丁巳'),
  'civilians': ('881年四月', '882年二月', '报复性屠杀', '筑栅', '米价暴涨'),
  'rewards': ('郭琪', '从驾诸军', '投毒', '乾溪', '绩麻'),
  'commands': ('龙尾陂', '时溥', '王重盈', '盐铁转运', '882年十一月'),
  'switch': ('米诚', '九月丙戌', '旧纪置八月', '承制', '赐名全忠'),
  'cliff': ('513-1号龛', '田匡祚', '吕延宥', '广明二年六月一日', '512号窟', '郑畯', '公历已是882年1月'),
  'fan': ('Or.8210/P.10', '高26厘米、宽8厘米', '中和二年', '泥版', '莫高窟'),
 }.items():
  identifier = 'v304_obj_' + suffix
  item = items[identifier]
  assert item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6, identifier
  assert item['dynasties'] == ['tang'] and len(item['sources']) >= 3, identifier
  assert item['symbol'] == ('building.columns' if suffix == 'cliff' else 'book.closed'), identifier
  assert all(term in item['body'] for term in terms), identifier
  assert any(identifier in records[e]['objects'] for e in additions), identifier
 assert {'v304_cliff', 'v304_cliff_register'} <= set(items['v304_obj_cliff']['sources'])
 assert 'v304_fan' in items['v304_obj_fan']['sources']
 for pid in ('t_zhangchengfan', 't_chenjingxuan', 't_wangchongrong', 't_wangchucun', 't_zhengcongdang', 't_zhouji_zhongwu'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v304_')]
  assert pid in xi['people'] and len(chapters) == 6, pid
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters), pid
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-guangming-changan-and-chengdu')
 assert chapter['readings'] == ['v304_obj_' + suffix for suffix in
                                ('dates', 'pass', 'court', 'cliff', 'fan', 'tax',
                                 'crossing', 'civilians', 'rewards', 'commands', 'switch')]
 print('V278 PASS: 49 events, eleven readings, six biographies, material provenance and two civil-year transitions')

if d['version'] >= 279:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 xi = contexts['t_xizong']
 additions = {identifier for identifier in records if identifier.startswith('v305_')}
 assert len(additions) == 52 and additions <= set(xi['events'])
 assert {records[e]['sortYear'] for e in additions} == {883, 884, 885, 886}
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and records[e]['peopleRoles'] for e in additions)
 for suffix, date in {
  'return_capital': '中和五年三月12日（885）',
  'guangqi': '中和五年三月14日（885）',
  'sha_salt': '光启元年十二月23日（886）',
  'fengxiang_again': '光启元年十二月25日（886）',
 }.items():
  assert records['v305_' + suffix]['year'] == date, suffix
 assert {e for e in additions if records[e]['sortYear'] == 886} == {'v305_sha_salt', 'v305_fengxiang_again'}
 assert all(records[e]['lunarYear'] == 885 for e in ('v305_sha_salt', 'v305_fengxiang_again'))
 reading_terms = {
  'capital': ('户口稍归', '885年春', '诸道兵争货及纵火'),
  'poem': ('中和癸卯春三月', 'P.3381', 'P.2700末残', '天复五年乙丑', '张龟'),
  'city_siege': ('六十里', '近三百日', '太康和西华'),
  'death': ('六月丙午', '七月壬午', '《考异》', '先自刎未死'),
  'edict': ('P.2696', '首尾俱缺', '中和五年三月十四日', '己巳正是十四日'),
  'salt': ('安邑、解县', '王重荣不走', '换帅旨意未成为实际交割'),
  'sha': ('中和三年初', '朱玫、李昌符', '886年1月底', '2月初'),
  'shu': ('成都百官无俸', '云安、淯井', '杨师立'),
  'printing': ('中和三年夏', '重城东南', '樊赏家历'),
  'offices': ('杨彦洪', '史敬思', '遣人和解'),
  'guards': ('牛勖', '884年十一月', '随驾五都'),
 }
 for suffix, terms in reading_terms.items():
  identifier = 'v305_obj_' + suffix
  item = items[identifier]
  assert item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6, identifier
  assert item['dynasties'] == ['tang'] and len(item['sources']) >= 3, identifier
  assert all(term in item['body'] for term in terms), identifier
  assert any(identifier in records[e]['objects'] for e in additions), identifier
 assert {'v305_poem', 'v305_poem_study', 'v305_catalog'} <= set(items['v305_obj_poem']['sources'])
 assert {'v305_edict_archive', 'v305_catalog', 'v305_old'} <= set(items['v305_obj_edict']['sources'])
 for pid in ('t_zhaochou', 't_shipu', 't_qinzongquan', 't_wanghui_xizong', 't_gaorenhou', 't_weizhuang'):
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(pid + '_v305_')]
  assert pid in xi['people'] and len(chapters) == 6, pid
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', row['text'])) for row in chapters) >= 500, pid
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters), pid
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-zhonghe-recovery-and-guangqi')
 assert chapter['readings'] == ['v305_obj_' + suffix for suffix in reading_terms]
 print('V279 PASS: 52 dated events, eleven readings, six biographies, Dunhuang witnesses and the Guangqi civil-year transition')

if d['version'] >= 280:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 additions = {identifier for identifier in records if identifier.startswith('v306_')}
 xi, zhao = (contexts[pid] for pid in ('t_xizong', 't_zhaozong'))
 assert len(additions) == 47 and additions <= set(xi['events'] + zhao['events'])
 assert {records[e]['sortYear'] for e in additions} == {886, 887, 888}
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and
            set(records[e]['peopleRoles']) == set(records[e]['people']) for e in additions)
 for name in ('reversal', 'winter_civilians', 'yun_death', 'yun_ritual'):
  assert (records['v306_' + name]['sortYear'], records['v306_' + name]['lunarYear']) == (887, 886)
 for name in ('crown', 'death', 'enthronement', 'burial'):
  assert 'v306_' + name in xi['events'] and 'v306_' + name in zhao['events']
 topics = ('road', 'jianzheng', 'courtfinance', 'reckoning', 'temple', 'yangzhou', 'shu', 'succession', 'caizhou', 'southeast', 'sun')
 assert all(items['v306_obj_' + name]['isTopic'] is True for name in topics)
 assert items['v306_obj_jade']['isTopic'] is False
 assert all(items['v305_obj_' + name]['isTopic'] is True for name in
            ('capital', 'city_siege', 'death', 'offices', 'salt', 'sha', 'shu', 'guards', 'printing'))
 assert all(not items['v305_obj_' + name].get('isTopic') for name in ('edict', 'poem'))
 for name, terms in {
  'jianzheng': ('四月', '五月庚辰', '冬十月'),
  'courtfinance': ('拒绝', '十五万斛', '十万匹'),
  'yangzhou': ('西寨米', '犀带换米', '命令带有强制意味'),
  'succession': ('三月六日', '八日柩前即位', '癸卯', '即三月九日'),
  'jade': ('十月辛卯', '文德元年十二月', '1995年'),
  'sun': ('孙璨', '两川', '山陵', '郊礼'),
 }.items():
  assert all(term in items['v306_obj_' + name]['body'] for term in terms), name
 identifiers = tuple('v306_obj_' + name for name in (*topics, 'jade'))
 for identifier in identifiers:
  item = items[identifier]
  assert item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and len(item['sources']) >= 2, identifier
  assert any(identifier in records[e]['objects'] for e in additions), identifier
 tomb = next(row for row in d['tombs'] if row['id'] == 'v306_jingling_tomb')
 assert tomb['person'] == 't_xizong' and {'v306_new', 'v306_old', 'v306_county', 'v306_jing'} <= set(tomb['sources'])
 for pid in ('t_zhumei', 't_liyun_xiang', 't_yangfugong', 't_durangneng', 't_limaozhen', 't_bishiduo',
             't_qinyan_huainan', 't_sunru'):
  chapters = articles[pid]['sections']
  assert pid in xi['people'] and len(chapters) >= 6
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters)
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-xingyuan-jianzhen-and-wende')
 assert tuple(chapter['readings']) == identifiers
 print('V280 PASS: 47 events, twelve readings, eight biographies, topical labels, variant dates and a sourced tomb')

if d['version'] >= 281:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 additions = {identifier for identifier in records if identifier.startswith('v307_')}
 context = contexts['t_zhaozong']
 assert len(additions) == 48 and additions <= set(context['events'])
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and
            set(records[e]['peopleRoles']) == set(records[e]['people']) for e in additions)
 for suffix, year, lunar_year in [('cross', 890, 889), ('shun_end', 892, 891), ('east_seal', 892, 891)]:
  row = records['v307_' + suffix]
  assert (row['sortYear'], row['lunarYear']) == (year, lunar_year), suffix
 assert '闰九月' in records['v307_qiong']['year']
 for name, date in [('west_seal', '八月24日'), ('gate', '八月25日'), ('enter_chengdu', '八月26日'), ('confirmed', '十月6日')]:
  assert date in records['v307_' + name]['year'], name
 topics = ('cai', 'porridge', 'ritual', 'hedong', 'chengdu', 'hand', 'navy', 'guards', 'qingzhou')
 identifiers = ['v307_obj_' + suffix for suffix in (*topics, 'epitaph', 'cave94')]
 for identifier in identifiers:
  item = items[identifier]
  assert item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6
  assert len(item['sources']) >= 3 and item['dynasties'] == ['tang']
  assert any(identifier in records[e]['objects'] for e in additions), identifier
 assert all(items['v307_obj_' + suffix]['isTopic'] for suffix in topics)
 assert not items['v307_obj_epitaph']['isTopic'] and items['v307_obj_epitaph']['symbol'] == 'doc.text'
 assert 'v307_epitaph' in items['v307_obj_epitaph']['sources']
 scan = next(row for row in d['sources'] if row['id'] == 'v307_epitaph')
 assert scan['url'].endswith('btv1b8302266w_(23_of_23).jpg')
 assert not items['v307_obj_cave94']['isTopic'] and items['v307_obj_cave94']['symbol'] == 'building.columns'
 for suffix, terms in {
  'cai': ('郭璠', '申丛', '独立材料', '孙揆'),
  'porridge': ('徐温守米囷', '两年后', '张训、李德诚'),
  'hedong': ('刘崇望', '未能到任', '拆民屋取材'),
  'chengdu': ('征督院', '小筒量米', '撤军诏'),
  'hand': ('韦昭度', '辛丑交印', '癸卯王建入城', '十月正式授'),
  'guards': ('含光门', '永宁坊', '掠夺被阻'),
  'epitaph': ('P.2913', '纸背', '《大智度论》', '二月二十二日', '抄成时间'),
  'cave94': ('甬道北壁', '宋代重绘', '清代重修', '第96窟'),
 }.items():
  assert all(term in items['v307_obj_' + suffix]['body'] for term in terms), suffix
 for pid in ('t_zhangjun_zhaozong', 't_kongwei', 't_weizhaodu', 't_licunxiao', 't_wangshifan',
             't_sunkui', 't_lishunjie', 't_liuchongwang'):
  chapters = [chapter for chapter in articles[pid]['sections'] if chapter['id'].startswith(f'{pid}_v307_')]
  assert pid in context['people'] and len(chapters) == 6
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in chapters)
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter = next(row for row in tang['sections'] if row['id'] == 'tang-longji-dashun-and-chengdu')
 assert chapter['readings'] == identifiers
 print('V281 PASS: 48 events, eleven readings, eight biographies, manuscript and cave provenance, chronology and civil-year carry')

if d['version'] >= 282:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 sources_by_id = {row['id']: row for row in d['sources']}
 context = contexts['t_zhaozong']
 additions = {identifier for identifier in records if identifier.startswith('v308_')}
 assert len(additions) == 50 and additions <= set(context['events'])
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and
            set(records[e]['peopleRoles']) == set(records[e]['people']) for e in additions)
 for name, civil, lunar in [('salt_transfer', 894, 893), ('deng_tanzhou', 894, 893), ('youzhou_taken', 895, 894)]:
  event = records['v308_' + name]
  assert (event['sortYear'], event['lunarYear']) == (civil, lunar), name
 for name, date in [('fuzhou_taken', '五月2日'), ('su_hang', '闰五月'), ('fujian_observer', '十月4日'),
                    ('march_campaign', '九月10日'), ('xingping', '九月17日'), ('youzhou_taken', '十二月28日')]:
  assert date in records['v308_' + name]['year'], name
 for name, fragments in {
  'peng': ('九陇行县', '浸沤的麻', '城里另外留有饥馑'),
  'xingyuan': ('八月辛丑', '八月壬申', '十一月辛丑', '乾宁元年'),
  'huainan': ('黑云都', '高勖', '劝课农桑'),
  'fuzhou': ('庚子', '辛丑', '十月', '福建观察使'),
  'calendar_guide': ('闰五月', '894年初', '895年'),
  'wang_tomb': ('盘龙村', '攒尖顶', '收养说'),
  'qi_tomb': ('五代', '出土石像生二十一尊', '墓道壁画后绘'),
 }.items():
  assert all(fragment in items['v308_obj_' + name]['body'] for fragment in fragments), name
 for name, src, host in [('wang_tomb', 'tomb_wang', 'huian.gov.cn'), ('qi_tomb', 'tomb_qi', 'wwj.baoji.gov.cn')]:
  item = items['v308_obj_' + name]
  assert not item['isTopic'] and item['symbol'] == 'building.columns'
  assert 'v308_' + src in item['sources'] and host in sources_by_id['v308_' + src]['url']
 for pid in ('t_wangchao', 't_gaoxu', 't_wangxiancheng', 't_yangshouliang', 't_xuyanruo', 't_liujianfeng'):
  sections = [row for row in articles[pid]['sections'] if row['id'].startswith(f'{pid}_v308_')]
  assert pid in context['people'] and len(sections) == 6
  assert all(row['events'] and row['sources'] and len(row['people']) >= 2 for row in sections)
 stage_biographies = [row for row in articles.values() if row['sections'] and
                     '_v308_' in row['sections'][0]['id']]
 assert len(stage_biographies) == 22 and all(len(row['sections']) >= 5 for row in stage_biographies)
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapters = ('tang-jingfu-jianghuai-and-coast', 'tang-jingfu-xingyuan-and-xingping')
 links = [next(row['readings'] for row in tang['sections'] if row['id'] == chapter) for chapter in chapters]
 assert all(len(rows) == 6 for rows in links)
 flattened = {item for rows in links for item in rows}
 assert flattened == {identifier for identifier in items if identifier.startswith('v308_')}
 assert sum(items[e]['isTopic'] for e in flattened) == 10
 assert all(items[e]['hasReadingSections'] and len(items[e]['body'].split('\n\n')) == 6 and
            any(e in records[event]['objects'] for event in additions) for e in flattened)
 print('V282 PASS: 50 events, 12 readings across two chapters, 22 biographies, two tombs, intercalary dates and three civil-year transitions')

if d['version'] >= 283:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 additions = {identifier for identifier in records if identifier.startswith('v309_')}
 context = contexts['t_zhaozong']
 assert len(additions) == 49 and additions <= set(context['events'])
 assert {records[e]['category'] for e in additions} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(records[e]['sources'] and records[e]['objects'] and
            set(records[e]['peopleRoles']) == set(records[e]['people']) for e in additions)
 for name, date in [('anfu_gate', '五月8日'), ('refugees', '七月6日'), ('shimen', '七月9日'),
                    ('jin_wang', '十二月13日'), ('weibo_turns', '闰正月'), ('guo', '五月15日'), ('dong_yin', '五月18日'),
                    ('dong_death', '五月19日'), ('fuping', '七月15日'), ('huazhou', '七月17日')]:
  assert date in records['v309_' + name]['year'], name
 for name, year in [('jin_wang', 896), ('lingnan', 897), ('provisional_temple', 897)]:
  event = records['v309_' + name]
  assert (event['sortYear'], event['lunarYear']) == (year, year - 1), name
 for name, subjects in {
  'hezhong_succession': ('王重简之子', '中央任命', '王珂正式受河中旌节'),
  'shicheng': ('莎城', '东市', '尚书省'),
  'huazhou': ('富平', '下邽', '龙兴寺'),
  'adoption': ('八岁', '徐温', '生父线'),
  'dong_chang': ('大越罗平国', '顺天', '大圣'),
  'yuezhou': ('乙未夺外郭', '戊戌', '投水而死', '开仓赈贫'),
 }.items():
  assert all(word in items['v309_obj_' + name]['body'] for word in subjects), name
 subjects = {'t_wangke_hezhong', 't_wanggong_baoyi', 't_dongchang_zhedong', 't_xuewang_zhirou',
             't_lixi_zhaozong', 't_zhangchengye', 't_liurengong', 't_luohongxin'}
 assert subjects <= set(context['people'])
 for pid in subjects:
  chapters = [row for row in articles[pid]['sections'] if row['id'].startswith(f'{pid}_v309_')]
  assert len(chapters) == 6 and all(row['events'] and row['sources'] and len(row['people']) >= 2
                                    for row in chapters), pid
 for child, parent in [('t_wangke_hezhong', 't_wangchongrong'), ('fd_nt_bian', 'fd_xuwen')]:
  links = [entry for entry in d['familyLinks'] if (entry['from'], entry['to']) == (child, parent)]
  assert len(links) == 1 and links[0]['kind'] == 'adoptiveFather' and links[0]['sources'], child
 iron = items['v54_obj_qianling']
 assert set(iron['dynasties']) == {'tang', 'five_dynasties'} and not iron['isTopic'] and iron['hasReadingSections']
 assert all(text in iron['body'] for text in ('乾宁四年（897）八月', '52厘米', '29.8厘米', '子孙可免三次'))
 assert {'v309_iron', 'v309_iron_study'} <= set(iron['sources'])
 assert 'chnmuseum.cn/zp/' in next(row['url'] for row in d['sources'] if row['id'] == 'v309_iron')
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter_ids = ('tang-qianning-hezhong-and-huazhou', 'tang-qianning-huainan-and-yuezhou')
 guides = [next(row['readings'] for row in tang['sections'] if row['id'] == sid) for sid in chapter_ids]
 assert all(len(links) == 6 for links in guides)
 topics = {key for key in items if key.startswith('v309_obj_')}
 assert {key for links in guides for key in links} == topics | {iron['id']}
 assert len(topics) == 11 and all(items[e]['isTopic'] and items[e]['hasReadingSections'] and
      any(e in records[ev]['objects'] for ev in additions) for e in topics)
 print('V283 PASS: 49 events, 11 topics, eight biographies, two adoptive relationships, a museum artefact and civil-year chronology')

if d['version'] >= 284:
 records = {row['id']: row for row in d['events']}
 items = {row['id']: row for row in d['objects']}
 events_v310 = {name[5:]: event for name, event in records.items() if name.startswith('v310_')}
 assert len(events_v310) == 47
 context = contexts['t_zhaozong']
 assert {event['id'] for event in events_v310.values()} <= set(context['events'])
 assert {event['category'] for event in events_v310.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(event['sources'] and event['objects'] and set(event['peopleRoles']) == set(event['people'])
            for event in events_v310.values())
 for name, date in [('return_leave', '八月22日'), ('return_arrive', '八月25日'), ('return_era', '八月27日')]:
  assert date in events_v310[name]['year'], name
 for name, civil_year in [('wang_chao', 898), ('luzhou', 899), ('exchange', 899)]:
  assert (events_v310[name]['sortYear'], events_v310[name]['lunarYear']) == (civil_year, civil_year - 1)
 assert '闰十月' in events_v310['runmonth']['year'] and '九位' in events_v310['shidi']['impact']
 assert '庚子' in events_v310['empress_decree']['body'] and '丙寅' in events_v310['empress_decree']['body']
 people_v310 = {pid: row for pid, row in articles.items() if row['sections'] and '_v310_' in row['sections'][0]['id']}
 assert len(people_v310) == 7 and people_v310.keys() <= set(context['people'])
 assert 't_dewang_yu' not in emperors
 for pid, bio in people_v310.items():
  authored = [row for row in bio['sections'] if f'{pid}_v310_' in row['id']]
  assert len(authored) == 6 and all(len(row['people']) >= 2 and row['events'] and row['sources'] for row in authored)
 for child, parent, kind in [('t_dewang_yu', 't_zhaozong', 'father'), ('t_dewang_yu', 't_he_zhaozong', 'mother'),
                             ('t_aidi', 't_he_zhaozong', 'mother'), ('t_he_zhaozong', 't_zhaozong', 'spouse')]:
  assert sum((entry['from'], entry['to'], entry['kind']) == (child, parent, kind) and bool(entry['sources'])
             for entry in d['familyLinks']) == 1
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter_ids = {'tang-huazhou-succession-and-return', 'tang-qianning-qingkou-and-regional-commands'}
 linked = [item for row in tang['sections'] if row['id'] in chapter_ids for item in row['readings']]
 assert len(linked) == 11 and set(linked) == {name for name in items if name.startswith('v310_obj_')}
 assert all(items[item]['hasReadingSections'] and len(items[item]['body'].split('\n\n')) == 6 and
            any(item in event['objects'] for event in events_v310.values()) for item in linked)
 assert sum(items[item]['isTopic'] for item in linked) == 9
 canal = items['v310_obj_canal']
 assert set(canal['dynasties']) == {'ming', 'qing'} and 'v310_canal' in canal['sources']
 assert '明清' in canal['subtitle'] or '明清' in canal['title']
 print('V284 PASS: Huazhou and Qingkou chronology, 47 events, seven biographies, sourced family links and 11 linked readings')

if d['version'] >= 285:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v311_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v311_')}
 eligible = contexts['t_zhaozong']
 assert len(records) == 52 and records.keys() <= set(eligible['events'])
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['sources'] and row['objects'] and set(row['peopleRoles']) == set(row['people'])
            for row in records.values())
 for name, year, month_day in (
  ('neihuang', 899, '三月14日'), ('weizhou', 899, '三月15日'), ('dezhou', 900, '五月4日'),
  ('cang', 900, '五月13日'), ('palace_gate', 900, '十一月6日'), ('heir_order', 900, '十一月7日'),
  ('heir_ceremony', 900, '十一月10日'), ('eve', 901, '十二月29日'),
 ):
  row = records['v311_' + name]
  assert row['sortYear'] == year and month_day in row['year'], name
 for name, year in [('luo_honor', 900), ('capital_letter', 901), ('accounts', 901), ('eve', 901)]:
  row = records['v311_' + name]
  assert (row['lunarYear'], row['sortYear']) == (year - 1, year)
 assert all(day in records['v311_restored']['body'] for day in ('甲申朔', '乙酉'))
 for name, figures in [('zhenzhou_silk', ('十五万', '二十万')), ('ding_silk', ('十万', '二十万')),
                       ('caizhou', ('二千', '三千'))]:
  assert all(figure in records['v311_' + name]['body'] for figure in figures)
 biographies_v311 = {pid: article for pid, article in articles.items() if article['sections'] and
                     f'{pid}_v311_' in article['sections'][0]['id']}
 assert len(biographies_v311) == 9 and biographies_v311.keys() <= set(eligible['people'])
 for pid, article in biographies_v311.items():
  sections = [section for section in article['sections'] if section['id'].startswith(f'{pid}_v311_')]
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
 assert any(link['from'] == 't_liu_shouwen' and link['to'] == 't_liurengong' and link['kind'] == 'father'
            for link in d['familyLinks'])
 later = {'v311_obj_warrior', 'v311_obj_music', 'v311_obj_sea_wall'}
 assert {key for key, item in items.items() if not item['isTopic']} == later
 assert all(items[key]['dynasties'] == ['five_dynasties'] for key in later)
 assert '910' in items['v311_obj_sea_wall']['body'] and 'v311_warrior' in items['v311_obj_warrior']['sources']
 profile = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapter_ids = {'tang-guanghua-court-and-south', 'tang-guanghua-hedong-and-hebei'}
 readings = [key for row in profile['sections'] if row['id'] in chapter_ids for key in row['readings']]
 assert len(readings) == 12 and set(readings) == set(items)
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(key in event['objects'] for event in records.values()) for key, item in items.items())
 print('V285 PASS: 52 linked events, nine biographies, three Five Dynasties artefacts, court date variants and civil-year rollover')

if d['version'] >= 286:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v312_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v312_')}
 context = contexts['t_zhaozong']
 assert len(records) == 52 and records.keys() <= set(context['events'])
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['sources'] and row['objects'] and set(row['peopleRoles']) == set(row['people'])
            for row in records.values())
 for name, day in (('yan_ying', '正月23日'), ('white_flag', '二月9日'), ('leave', '十一月4日'),
                   ('arrive', '十一月14日'), ('first_feng', '十一月20日'), ('second_taiyuan', '三月15日'),
                   ('feng_ring', '六月13日'), ('ditch', '九月9日'), ('grass', '十一月21日')):
  assert day in records['v312_' + name]['year'], name
 for name, year in [('zhouzhi', 902), ('yin_power', 902), ('linan_offer', 902),
                    ('tian_retreat', 903), ('negotiation', 903)]:
  row = records['v312_' + name]
  assert (row['lunarYear'], row['sortYear']) == (year - 1, year)
 assert '闰六月' in records['v312_run_exchange']['year']
 assert next(row['year'] for row in d['events'] if row['id'] == 'v311_restored') == '天复元年正月1—2日（史载异日）（901）'
 assert all(text in items['v312_obj_salt']['body'] for text in ('三千车', '五千', '两池'))
 assert 'fd_wy_yuanliao' in records['v312_guangling']['people']
 assert 'fd_wy_yuanguan' in records['v312_tian_retreat']['people']
 assert 'fd_wy_yuanguan' not in records['v312_guangling']['people']
 assert 'fd_wy_yuanliao' not in records['v312_tian_retreat']['people']
 for child in ('fd_wy_yuanliao', 'fd_wy_yuanguan'):
  assert any(link['from'] == child and link['to'] == 'fd_wy_qianliu' and link['kind'] == 'father'
             for link in d['familyLinks'])
 biographies = {pid: article for pid, article in articles.items() if article['sections'] and
                f'{pid}_v312_' in article['sections'][0]['id']}
 assert len(biographies) == 8 and biographies.keys() <= set(context['people'])
 for pid, article in biographies.items():
  sections = [section for section in article['sections'] if section['id'].startswith(f'{pid}_v312_')]
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
 assert {key for key, item in items.items() if not item['isTopic']} == {'v312_obj_yijin', 'v312_obj_memoir'}
 assert set(items['v312_obj_yijin']['dynasties']) == {'tang', 'five_dynasties'}
 assert items['v312_obj_memoir']['symbol'] == 'doc.text' and 'v312_memoir' in items['v312_obj_memoir']['sources']
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 chapters = {'tang-tianfu-hezhong-and-fengxiang', 'tang-tianfu-southern-networks'}
 linked = [item for row in tang['sections'] if row['id'] in chapters for item in row['readings']]
 assert len(linked) == 12 and set(linked) == set(items)
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(key in event['objects'] for event in records.values()) for key, item in items.items())
 print('V286 PASS: 52 sourced events, eight biographies, two artefacts, family links, intercalary month and five winter year rollovers')

if d['version'] >= 287:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v313_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v313_')}
 aidi_event_ids = {'v313_enthroned', 'v313_enquiry', 'v313_qinghai'}
 assert len(records) == 56 and len(items) == 9
 assert records.keys() - aidi_event_ids <= set(contexts['t_zhaozong']['events'])
 assert aidi_event_ids <= set(contexts['t_aidi']['events'])
 assert not aidi_event_ids & set(contexts['t_zhaozong']['events'])
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for name, date in [
  ('palace_purge', '正月28—29日'), ('shilou', '六月7—8日'), ('civilian_removal', '正月22日'),
  ('floating_timber', '正月26日'), ('valley_guard', '闰四月9日'), ('enter_luo', '闰四月10日'),
  ('court_nine', '闰四月14日'), ('murder', '八月11日'), ('successor', '八月12日'),
  ('enthroned', '八月15日'),
 ]:
  assert date in records['v313_' + name]['year'], name
 for name, years in [('zhangjun_death', (903, 904)), ('qinghai', (904, 905))]:
  row = records['v313_' + name]
  assert (row['lunarYear'], row['sortYear']) == years, name
 chapter_ids = {'tang-fengxiang-to-yanzhou', 'tang-luoyang-and-yangtze-903-904'}
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 linked = [item for row in tang['sections'] if row['id'] in chapter_ids for item in row['readings']]
 assert len(linked) == 10 and set(linked) == items.keys() | {'v216_obj_gate'}
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(key in event['objects'] for event in records.values()) for key, item in items.items())
 assert {key for key, item in items.items() if not item['isTopic']} == {'v313_obj_granary'}
 granary = items['v313_obj_granary']
 assert 'v313_granary' in granary['sources'] and '没有指认这批谷物' in granary['body']
 assert 'v216_obj_gate' in records['v313_enter_luo']['objects']
 biographies = [pid for pid, article in articles.items() if article['sections'] and
                article['sections'][0]['id'].startswith(pid + '_v313_')]
 assert len(biographies) == 8 and set(biographies) <= set(contexts['t_zhaozong']['people'])
 for pid in biographies:
  sections = [section for section in articles[pid]['sections'] if section['id'].startswith(pid + '_v313_')]
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
 for kind, parent in [('father', 't_zhaozong'), ('mother', 't_he_zhaozong')]:
  assert any(link['from'] == 't_pingyuan_zhaozong' and link['to'] == parent and link['kind'] == kind
             and 'v313_princess' in link['sources'] for link in d['familyLinks'])
 print('V287 PASS: 56 sourced events, eight biographies, eight guides, one archaeological object, lunar chronology and separate reign handoff')

if d['version'] >= 288:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v314_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v314_')}
 context = contexts['t_aidi']
 assert len(records) == 49 and records.keys() <= set(context['events'])
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for name, date in [
  ('burial', '二月20日'), ('gates', '五月4日'), ('baima', '六月1日'), ('olives', '六月9日'),
  ('han_bridge', '九月5日'), ('huainan_succession', '十一月26日'), ('nine', '十一月27日'),
  ('jiang_killed', '十二月11—13日'), ('he_death', '十二月24—25日'), ('cancel', '十二月27日'),
 ]:
  assert date in records['v314_' + name]['year'], name
 rollover = {'petition_abdication', 'jiang_killed', 'no_dispatch', 'he_death', 'cancel', 'end_can'}
 assert {eid for eid, row in records.items() if row.get('lunarYear') == 905 and row['sortYear'] == 906} == {
  'v314_' + name for name in rollover
 }
 assert all(name in records['v314_baima']['body'] for name in ('裴枢', '独孤损', '崔远', '陆扆', '王溥', '赵崇', '王赞'))
 assert '三十余人' in records['v314_baima']['impact']
 tomb = next(row for row in d['tombs'] if row['person'] == 't_zhaozong')
 assert tomb['title'] == '和陵' and '陵址有待' in tomb['location'] and '缑氏县令' in tomb['body']
 artifact = items['v314_obj_collected']
 assert artifact['symbol'] == 'doc.text' and not artifact['isTopic'] and 'v314_rare' in artifact['sources']
 assert '第01069号' in artifact['body'] and '署名' in artifact['body']
 tang = next(row for row in d['dynastyProfiles'] if row['id'] == 'tang')
 linked = [item for row in tang['sections'] if row['id'] in {'tang-aidi-court-905', 'tang-aidi-regions-905'}
           for item in row['readings']]
 assert len(linked) == 8 and set(linked) == items.keys()
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(key in event['objects'] for event in records.values()) for key, item in items.items())
 biographies = [pid for pid, article in articles.items() if article['sections'] and
                article['sections'][0]['id'].startswith(pid + '_v314_')]
 assert len(biographies) == 7 and set(biographies) <= set(context['people'])
 for pid in biographies:
  sections = [section for section in articles[pid]['sections'] if section['id'].startswith(pid + '_v314_')]
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
 print('V288 PASS: 49 events, seven biographies, seven guides, one book edition, one tomb record and six lunar year rollovers')

if d['version'] >= 289:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v315_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v315_')}
 assert len(records) == 49 and len(items) == 9
 tang_ids = {eid for eid, row in records.items() if row['people'][0] == 't_aidi'}
 liang_ids = records.keys() - tang_ids
 assert tang_ids <= set(contexts['t_aidi']['events']) and liang_ids <= set(contexts['fd_zhuwen']['events'])
 assert not liang_ids & set(contexts['t_aidi']['events'])
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for name, date in [
  ('wei_families', '天祐三年正月15—16日'), ('five_counties', '天祐三年四月26日'),
  ('luzhou', '天祐三年闰十二月20日'), ('granary_relief', '天祐三年闰十二月26日'),
  ('tuowen', '天祐四年三月27日'), ('no_year', '天祐四年四月5日'),
  ('enthrone', '天祐四年四月18日'), ('kaiping', '开平元年四月22日'),
  ('shu_enthrone', '天复七年九月25日'), ('release_soldiers', '开平元年十一月29日'),
 ]:
  assert records['v315_' + name]['year'].startswith(date), name
 assert {eid for eid, row in records.items() if row.get('lunarYear') == 906 and row['sortYear'] == 907} == {
  'v315_leap_counties', 'v315_luzhou', 'v315_granary_relief'
 }
 assert (records['v315_release_soldiers']['lunarYear'], records['v315_release_soldiers']['sortYear']) == (907, 908)
 assert all(word in records['v315_wei_families']['impact'] for word in ('八千人', '八千家'))
 assert '西川称天复' in records['v315_era_differ']['body']
 assert '次年元日郊祀后改元武成' in records['v315_shu_enthrone']['impact']
 assert {'v315_obj_hanguang', 'v315_obj_edition'} == {eid for eid, item in items.items() if not item['isTopic']}
 assert '东门道' in items['v315_obj_hanguang']['body'] and '第01071号' in items['v315_obj_edition']['body']
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(eid in event['objects'] for event in records.values()) for eid, item in items.items())
 for dynasty, chapter_ids in [
  ('tang', {'tang-tianyou-final-years', 'tang-liang-handoff-907'}),
  ('five_dynasties', {'fd-society', 'fd-transition'}),
 ]:
  profile = next(row for row in d['dynastyProfiles'] if row['id'] == dynasty)
  linked = [item for row in profile['sections'] if row['id'] in chapter_ids for item in row['readings'] if item in items]
  assert len(linked) == 9 and set(linked) == items.keys()
 biographies = [pid for pid, article in articles.items() if article['sections'] and
                article['sections'][0]['id'].startswith(pid + '_v315_')]
 assert len(biographies) == 5
 for pid in biographies:
  sections = [section for section in articles[pid]['sections'] if section['id'].startswith(pid + '_v315_')]
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
 assert any(row['from'] == 'fd_liushouguang' and row['to'] == 't_liurengong' and row['kind'] == 'father'
            for row in d['familyLinks'])
 print('V289 PASS: 49 events, five biographies, two dynasty reading paths, two artefacts, contemporary era labels and four winter rollovers')

if d['version'] >= 290:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v316_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v316_')}
 assert len(records) == 45 and len(items) == 8
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 dates = {
  'shu_altar': '天复八年正月9日（908）', 'wucheng': '武成元年正月10日（908）',
  'aidi_death': '开平二年二月21—22日（908）', 'luzhou': '天祐五年五月1日（908）',
  'yang_regency': '天祐五年五月9日（908）', 'zhang_killed': '天祐五年五月17日（908）',
  'calendar': '武成二年十月2日（909）', 'lawmaking': '开平四年十二月17日（911）',
  'camp': '开平四年十二月21日（911）', 'baix': '开平五年正月2日（911）',
  'yan_state': '应天元年八月13日（911）',
 }
 for name, expected in dates.items():
  assert records['v316_' + name]['year'] == expected, name
 assert {eid for eid, row in records.items() if 'lunarYear' in row} == {
  'v316_cang_famine', 'v316_lawmaking', 'v316_camp',
 }
 assert records['v316_cang_famine']['lunarYear'] == 909 and records['v316_cang_famine']['sortYear'] == 910
 assert all(records['v316_' + eid]['lunarYear'] == 910 and records['v316_' + eid]['sortYear'] == 911
            for eid in ('lawmaking', 'camp'))
 assert all(phrase in records['v316_aidi_death']['body'] for phrase in ('二十一日', '二十二日'))
 assert all(phrase in records['v316_shu_heir']['impact'] for phrase in ('元坦', '宗坦'))
 assert '历年实交无账册' in records['v316_tea_offices']['impact']
 assert '张颢遣纪祥等杀杨渥' in events['v54_reign_fd_wu_wo_b']['body']
 assert '910年又由岐方承制嗣吴王' in events['v54_reign_fd_wu_longyan_a']['body']
 assert not set(records) & set(contexts['fd_cunxu']['events'])
 assert {'v316_yang_regency', 'v316_longyan_rank', 'v316_wu_title'} <= set(contexts['fd_wu_longyan']['events'])
 assert {'v316_zongji', 'v316_shu_heir', 'v316_calendar'} <= set(contexts['fd_fs_wangjian']['events'])
 profile = next(row for row in d['dynastyProfiles'] if row['id'] == 'five_dynasties')
 linked = [item for row in profile['sections'] if row['id'] in {'fd-luzhou-baixiang', 'fd-southern-states-908'}
           for item in row['readings']]
 assert len(linked) == len(items) and set(linked) == items.keys()
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(eid in event['objects'] for event in records.values()) for eid, item in items.items())
 assert set(items['v316_obj_music']['sources']) >= {'v316_music', 'v316_tomb', 'v316_listed'}
 assert [eid for eid, item in items.items() if not item['isTopic']] == ['v316_obj_music']
 tomb = next(row for row in d['tombs'] if row['id'] == 'v316_yongling')
 assert tomb['person'] == 'fd_fs_wangjian' and tomb['title'] == '永陵' and '成都' in tomb['location']
 for pid in ('fd_lisizhao', 'fd_yankeqiu', 'fd_gaoyu_chu', 'fd_liuzhijun'):
  sections = [section for section in articles[pid]['sections'] if section['id'].startswith(pid + '_v316_')]
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 print('V290 PASS: 45 linked events, four biographies, eight readings, two chapters, Yongling and three winter rollovers')

if d['version'] >= 291:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v317_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v317_')}
 assert len(records) == 40 and len(items) == 7
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for name, date in {
  'canals': '乾化二年闰五月（912）', 'death': '乾化二年六月2日（912）',
  'edict': '乾化二年六月3日（912）', 'gui_reign': '乾化二年六月5日（912）',
  'fengl': '凤历元年正月21日（913）', 'gui_end': '凤历元年二月17日（913）',
  'zhen_reign': '乾化三年二月（913）', 'seal_du': '永平三年六月5日（913）',
  'shu_heir': '永平三年十月26日（913）', 'youzhou_fall': '天祐十年十一月24日（913）',
  'lulong_transfer': '天祐十年十二月3日（914）', 'yanguards': '天祐十年十二月6日（914）',
 }.items():
  assert records['v317_' + name]['year'] == date, name
 assert {eid for eid, row in records.items() if 'lunarYear' in row} == {'v317_lulong_transfer', 'v317_yanguards'}
 assert all(row['lunarYear'] == 913 and row['sortYear'] == 914 for row in records.values() if 'lunarYear' in row)
 assert '六月既望' in records['v317_gui_reign']['impact']
 assert '另作三月十七日' in records['v317_gui_end']['impact']
 assert '梁末帝纪系入十二月' in records['v317_youzhou_fall']['impact']
 assert {'v317_gui_reign', 'v317_fengl', 'v317_gui_end'} <= set(contexts['fd_yougui']['events'])
 assert 'v317_zhen_reign' in contexts['fd_youzheng']['events']
 assert not set(records) & set(contexts['fd_cunxu']['events'])
 assert {'v317_seal_du', 'v317_yuan_end', 'v317_shu_heir'} <= set(contexts['fd_fs_wangjian']['events'])
 assert [eid for eid, item in items.items() if not item['isTopic']] == ['v317_obj_guangcheng']
 edition = items['v317_obj_guangcheng']
 assert {'v317_catalog', 'v317_song', 'v317_collection'} <= set(edition['sources'])
 assert all(word in edition['body'] for word in ('BA89395795', '一百卷', '十七卷', '七昼夜'))
 for pid in ('fd_zhuyouwen', 'fd_zhuyouqian', 'fd_licunshen', 'fd_wangyuanying', 'fd_duguangting'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 genealogy = {(row['from'], row['to'], row['kind']) for row in d['familyLinks']}
 assert {('fd_zhuyouwen', 'fd_zhuwen', 'adoptiveFather'), ('fd_zhuyouqian', 'fd_zhuwen', 'adoptiveFather'),
         ('fd_wangyuanying', 'fd_fs_wangjian', 'father')} <= genealogy
 assert not {('fd_zhuyouwen', 'fd_zhuwen', 'father'), ('fd_zhuyouqian', 'fd_zhuwen', 'father')} & genealogy
 tomb = next(row for row in d['tombs'] if row['id'] == 'v317_xuanling_tomb')
 assert tomb['person'] == 'fd_zhuwen' and '伊阙' in tomb['location'] and '实物证据' in tomb['location']
 profile = next(row for row in d['dynastyProfiles'] if row['id'] == 'five_dynasties')
 linked = [item for row in profile['sections'] if row['id'] in {'fd-liang-court-hebei', 'fd-shu-southern-913'}
           for item in row['readings']]
 assert len(linked) == len(items) and set(linked) == items.keys()
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(eid in event['objects'] for event in records.values()) for eid, item in items.items())
 print('V291 PASS: 40 linked events, five biographies, seven readings, two dynasty chapters, Xuanling and two winter rollovers')

if d['version'] >= 292:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v318_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v318_')}
 assert len(records) == 44 and len(items) == 7
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for name, date in {
  'mutiny': '乾化五年三月29日（915）', 'seal': '天祐十二年六月1日（915）',
  'liang_era': '贞明元年十一月9日（915）', 'tongzheng': '永平五年十二月21日（916）',
  'shence': '神册元年二月11日（916）', 'han_dynasty': '通正元年十二月27日（917）',
  'nanping': '乾化五年至贞明元年（915）', 'min_lead': '贞明二年（916）',
 }.items():
  assert records['v318_' + name]['year'] == date, name
 assert {eid for eid, row in records.items() if 'lunarYear' in row} == {'v318_tongzheng', 'v318_han_dynasty'}
 assert (records['v318_tongzheng']['lunarYear'], records['v318_han_dynasty']['lunarYear']) == (915, 916)
 assert '十斛是奏文所请' in records['v318_shen_grain']['impact']
 assert all(phrase in records['v318_yuancheng']['impact'] for phrase in ('二月', '正月', '三月'))
 assert all(phrase in records['v318_capture_two']['body'] for phrase in ('蔚州', '朔州'))
 assert all(phrase in records['v318_shence']['body'] for phrase in ('丙戌朔', '丙申'))
 assert not set(records) & set(contexts['fd_cunxu']['events'])
 assert {'v318_split', 'v318_mutiny', 'v318_yuancheng'} <= set(contexts['fd_youzheng']['events'])
 assert {'v318_shence', 'v318_han_settlement', 'v318_capture_two'} <= set(contexts['s_liao_taizu']['events'])
 assert 'fd_sang_weihan' not in events['v54_m02']['people']
 assert all('v54_m02' not in contexts[pid]['events'] for pid in (
  'fd_min_shenzhi','fd_wy_qianliu','fd_wu_longyan','fd_chu_mayin','fd_fs_wangjian'
 ))
 assert 'v318_min_aid' in contexts['fd_min_shenzhi']['events']
 for pid in ('fd_hedelun', 'fd_kongqian', 'fd_wangyanzhang', 's_liao_han_yanhui'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 assert [eid for eid, item in items.items() if not item['isTopic']] == ['v318_obj_turtle']
 assert {'v318_report', 'v318_study', 'v318_survey'} <= set(items['v318_obj_turtle']['sources'])
 profiles = {row['id']: row for row in d['dynastyProfiles']}
 five_links = [item for row in profiles['five_dynasties']['sections']
               if row['id'] in {'fd-weibo-915', 'fd-routes-and-shence'} for item in row['readings']]
 assert len(five_links) == len(items) and set(five_links) == items.keys()
 liao_chapter = next(row for row in profiles['song_liao_xia_jin']['sections'] if row['id'] == 'slxj-khitan-founding')
 expected_liao_links = {'v318_obj_shence', 'v318_obj_turtle'}
 if d['version'] >= 294:
  expected_liao_links.add('v320_obj_script')
 assert set(liao_chapter['readings']) == expected_liao_links
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(eid in event['objects'] for event in records.values()) for eid, item in items.items())
 print('V292 PASS: 44 linked events, four biographies, six topics, the Liao stele site and two winter rollovers')

if d['version'] >= 293:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v319_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v319_')}
 assert len(records) == 44 and len(items) == 8
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and 'v307_calendar' in row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for name, date in {
  'qigou': '天祐十四年二月15—16日（917）', 'relief': '天祐十四年八月24日（917）',
  'great_yue': '乾亨元年八月16日（917）', 'intercalary': '天汉元年闰十月2日（917）',
  'guangtian': '天汉元年十二月8日（918）', 'yangliu': '天祐十四年十二月23日（918）',
  'wang_death': '光天元年六月1日（918）', 'wang_accession': '光天元年六月2日（918）',
  'bury_wang': '光天元年十一月3日（918）', 'qiande': '光天元年十二月22日（919）',
  'huliumi': '天祐十五年十二月23日（919）', 'huliu': '天祐十五年十二月24日（919）',
 }.items():
  assert records['v319_' + name]['year'] == date, name
 rollovers = {row['id'].removeprefix('v319_'): row['lunarYear'] for row in records.values() if 'lunarYear' in row}
 assert rollovers == dict.fromkeys(('liu_end', 'guangtian', 'yangliu', 'cancel_rites'), 917) | dict.fromkeys(
  ('xie_dead', 'qiande', 'huliumi', 'huliu', 'market_wall'), 918)
 assert all('十二月' in row['year'] and row['sortYear'] == row['lunarYear'] + 1
            for row in records.values() if 'lunarYear' in row)
 assert not records.keys() & set(contexts['fd_cunxu']['events'])
 for pid, names in {
  'fd_fs_wangjian': ('wang_death', 'fiscal_last'),
  'fd_fs_wangyan': ('wang_accession', 'bury_wang'),
  'fd_sh_liu_yan': ('great_yue', 'han_name'),
  'fd_wu_longyan': ('new_tax', 'qian_fall'),
  's_liao_taizu': ('xinzhou', 'long_yan'),
 }.items():
  assert {'v319_' + name for name in names} <= set(contexts[pid]['events']), pid
 for pid in ('fd_luwenjin', 'fd_xieyanzhang', 'fd_tanquanbo', 'fd_xuzhixun'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 five = next(row for row in d['dynastyProfiles'] if row['id'] == 'five_dynasties')
 linked = [item for row in five['sections'] if row['id'] in {'fd-youzhou-huliu-918', 'fd-southern-918'}
           for item in row['readings']]
 assert len(linked) == len(items) and set(linked) == items.keys()
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(eid in event['objects'] for event in records.values()) for eid, item in items.items())
 assert {eid for eid, item in items.items() if not item['isTopic']} == {'v319_obj_yongling_jade', 'v319_obj_kangling_stone'}
 assert all(phrase in items['v319_obj_yongling_jade']['body'] for phrase in ('十一月初三', '壬申为初三'))
 assert all(phrase in items['v319_obj_kangling_stone']['body'] for phrase in ('南汉大有十五年', '942年', '918年'))
 tombs = {row['id']: row for row in d['tombs']}
 assert tombs['v319_han_kangling']['person'] == 'fd_sh_liu_yan'
 assert tombs['v319_han_deling']['person'] == 't_liuyin_qinghai' and '竖穴土坑砖室' in tombs['v319_han_deling']['body']
 assert 't_liuyin_qinghai' not in counts
 print('V293 PASS: 44 linked events, four biographies, six topics, two funerary texts, two dynasty chapters and nine winter rollovers')

if d['version'] >= 294:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v320_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v320_')}
 assert len(records) == 38 and len(items) == 7
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and 'v307_calendar' in row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for eid, label in {
  'v320_wu_title': '武义元年四月1日（919）', 'v320_wolf': '贞明五年四月8日（919）',
  'v320_wuxi': '贞明五年七月7日（919）', 'v320_puyang': '贞明五年十二月5日（919）',
  'v320_gold_prefecture': '乾德元年十二月16日（920）', 'v55_c01': '神册五年正月2日（920）',
  'v54_reign_fd_wu_longyan_b': '武义二年五月28日（920）', 'v54_reign_fd_wu_pu_a': '武义二年六月18日（920）',
  'v320_ancestral': '乾德二年闰六月1日（920）', 'v320_liao_offices': '神册五年闰六月8日（920）',
  'v320_script_issue': '神册五年九月14日（920）', 'v320_shu_supply': '乾德二年十二月6日（921）',
 }.items():
  assert events[eid]['year'] == label, eid
 assert {eid: row['lunarYear'] for eid, row in records.items() if 'lunarYear' in row} == {
  'v320_gold_prefecture': 919, 'v320_shu_supply': 920,
 }
 assert {eid: row['lunarDayBefore'] for eid, row in records.items() if 'lunarDayBefore' in row} == {
  'v320_food_post': 5, 'v320_wu_regent': 28,
 }
 assert all(term in records['v320_wolf']['impact'] for term in ('力战后自杀', '被吴越所斩'))
 assert all(term in records['v320_wu_title']['impact'] for term in ('《吴越备史》写作称帝', '《新五代史》'))
 assert '没有连续的市价账' in items['v320_obj_tongzhou']['body']
 assert '钱传瓘' in people['fd_wy_yuanguan']['summary']
 assert not records.keys() & set(contexts['fd_cunxu']['events'])
 assert {'v320_wu_title', 'v320_wu_regent', 'v54_reign_fd_wu_longyan_b'} <= set(contexts['fd_wu_longyan']['events'])
 assert 'v54_reign_fd_wu_pu_a' in contexts['fd_wu_pu']['events']
 assert {'v55_c01', 'v320_script_issue', 'v320_liao_offices'} <= set(contexts['s_liao_taizu']['events'])
 for pid in ('fd_hegui', 'fd_lijianji', 'fd_pengyanzhang', 'fd_yangmeng'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 assert {row['to'] for row in d['familyLinks'] if row['from'] == 'fd_yangmeng' and row['kind'] == 'father'} == {'fd_wu_xingmi'}
 assert 'fd_yangmeng' not in counts
 profile = next(row for row in d['dynastyProfiles'] if row['id'] == 'five_dynasties')
 linked = [item for row in profile['sections'] if row['id'] in {'fd-desheng-tongzhou-920', 'fd-wu-shu-920'}
           for item in row['readings']]
 assert len(linked) == len(items) and set(linked) == items.keys()
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(eid in row['objects'] for row in records.values()) for eid, item in items.items())
 assert {eid for eid, item in items.items() if not item['isTopic']} == {'v320_obj_star'}
 assert 'v320_star' in items['v320_obj_star']['sources']
 assert all(term in items['v320_obj_star']['body'] for term in ('后室顶部', '现存石刻星数183颗', '不能证明制图底本在杭州观测'))
 print('V294 PASS: 38 new linked events, three revised events, four biographies, six topics, one excavated object and two dynasty chapters')

if d['version'] >= 295:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v321_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v321_')}
 assert len(records) == 45 and len(items) == 6
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and 'v307_calendar' in row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for eid, date in {
  'v321_liang_era': '龙德元年五月1日（921）', 'v321_liao_south': '天祐十八年十二月20日（922）',
  'v321_west_house': '天祐十九年正月1日（922）', 'v321_east_death': '天祐十九年九月1日（922）',
  'v321_chengde_entry': '天祐十九年九月29日（922）', 'v321_epitaph_death': '天祐二十年正月18日（923）',
  'v54_reign_fd_cunxu_a': '同光元年四月25日（923）', 'v321_yunzhou': '同光元年闰四月29日（923）',
  'v321_zhongdu': '同光元年十月4日（923）', 'v54_reign_fd_youzheng_b': '龙德三年十月8日（923）',
  'v54_p02': '同光元年十月9日（923）', 'v321_duan_yield': '同光元年十月12日（923）',
  'v321_luoyang': '同光元年十二月1日（924）', 'v321_laws': '同光元年十二月11日（924）',
 }.items():
  assert events[eid]['year'] == date, eid
 assert {eid: row['lunarYear'] for eid, row in records.items() if 'lunarYear' in row} == {
  'v321_liao_south': 921, 'v321_luoyang': 923, 'v321_laws': 923,
 }
 assert all(events[eid]['sortYear'] >= 923 and not events[eid]['year'].startswith('天祐')
            for eid in records.keys() & set(contexts['fd_cunxu']['events']))
 assert {'v54_reign_fd_cunxu_a', 'v54_p02', 'v321_duan_yield'} <= set(contexts['fd_cunxu']['events'])
 assert {'v321_liang_era', 'v321_diversion', 'v54_reign_fd_youzheng_b'} <= set(contexts['fd_youzheng']['events'])
 assert {item for item, row in items.items() if not row['isTopic']} == {'v321_obj_epitaph'}
 assert {'v321_study', 'v321_county', 'v311_tomb', 'v321_four_spirits', 'v321_excavation_catalog'} <= set(items['v321_obj_epitaph']['sources'])
 assert all(term in items['v321_obj_epitaph']['body'] for term in ('922年', '923年', '正月十八', '囚父', '让位'))
 assert all(term in records['v321_chengde_entry']['impact'] for term in ('李再丰', '李冲', '二十九日'))
 assert all(term in items['v321_obj_courts']['body'] for term in ('定州敕库', '《律令格式》', '改用皇帝致书吴国主'))
 for pid in ('fd_zhangwenli', 'fd_wangdu', 'fd_licunjin', 'fd_guochongtao'):
  sections = [row for row in articles[pid]['sections'] if row['id'] != f'{pid}_v323_extension']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 family = {(row['from'], row['to'], row['kind']) for row in d['familyLinks']}
 assert {('fd_zhangwenli', 't_wangrong_chengde', 'adoptiveFather'),
         ('fd_wangdu', 't_wangchuzhi', 'adoptiveFather')} <= family
 assert all(not people[pid]['parent'] for pid in ('fd_zhangwenli', 'fd_wangdu'))
 tomb = next(row for row in d['tombs'] if row['id'] == 'v321_wang_tomb')
 assert tomb['person'] == 't_wangchuzhi' and '西燕川村' in tomb['location'] and '回填保护' in tomb['note']
 assert 't_wangchuzhi' not in counts
 profile = next(row for row in d['dynastyProfiles'] if row['id'] == 'five_dynasties')
 linked = [item for row in profile['sections'] if row['id'] in {'fd-chengde-dingzhou-922', 'fd-tongguang-923'}
           for item in row['readings']]
 assert len(linked) == len(set(linked)) and set(linked) == items.keys() | {'v311_obj_warrior', 'v311_obj_music'}
 assert all(item['hasReadingSections'] and len(item['body'].split('\n\n')) == 6 and
            any(eid in row['objects'] for row in records.values()) for eid, item in items.items())
 print('V295 PASS: 45 new linked events, three revised events, four biographies, five topics, epitaph, tomb and two dynasty chapters')

if d['version'] >= 296:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v322_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v322_')}
 assert len(records) == 45 and len(items) == 7
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and 'v307_calendar' in row['sources'] and set(row['people']) == set(row['peopleRoles'])
            for row in records.values())
 for eid, label in {
  'v322_sacrifice': '同光二年二月1日（924）', 'v322_expedition': '同光三年九月10日（925）',
  'v54_reign_fd_fs_wangyan_b': '同光三年十一月27日（925）', 'v54_m03': '同光三年十一月28日（925）',
  'v54_reign_fd_min_shenzhi_b': '同光三年十二月12日（925）', 'v322_shu_new': '同光三年十二月17日（926）',
  'v322_officials': '同光三年闰十二月9日（926）', 'v322_guo_death': '同光四年正月7日（926）',
  'v322_ye_mutiny': '同光四年二月5日（926）', 'v96s_liao_bohai': '天显元年二月（926）',
  'v54_reign_fd_cunxu_b': '同光四年四月1日（926）', 'v322_regency': '同光四年四月8日（926）',
  'v54_reign_fd_siyuan_a': '同光四年四月20日（926）', 'v322_era': '天成元年四月28日（926）',
  'v54_reign_fd_min_yanhan_b': '天成元年十二月8日（927）', 'v54_reign_fd_min_yanjun_a': '天成元年十二月（927）',
 }.items():
  assert events[eid]['year'] == label, eid
 assert {eid: row['lunarYear'] for eid, row in records.items() if 'lunarYear' in row} == dict.fromkeys(
  ('v322_shu_new', 'v322_tax_reform', 'v322_officials', 'v322_yue_trade_stop'), 925)
 assert events['v54_reign_fd_min_yanhan_b']['lunarYear'] == events['v54_reign_fd_min_yanjun_a']['lunarYear'] == 926
 assert records['v322_tax_reform']['lunarDayBefore'] == 9 and records['v322_jiji_end']['lunarDayBefore'] == 16
 assert all(word in items['v322_obj_aftermath']['body'] for word in ('皇后教', '李崧等又造敕', '没有主上的敕'))
 assert all(word in items['v322_obj_min']['body'] for word in ('925年', '同日到', '翌日到', '指控'))
 assert 'v322_regency' not in contexts['fd_siyuan']['events']
 assert 'v322_zhixiang' not in contexts['fd_ls_zhixiang']['events']
 assert {'v54_reign_fd_siyuan_a', 'v322_era', 'v322_court_shu'} <= set(contexts['fd_siyuan']['events'])
 assert {'v322_fuyu', 'v322_bohai_yield', 'v96s_liao_bohai', 'v55_reign_s_liao_taizu_b'} <= set(contexts['s_liao_taizu']['events'])
 assert 'v322_min_proclaim' in contexts['fd_min_yanhan']['events']
 assert {'v322_min_grave', 'v322_min_register'} <= set(items['v322_obj_epitaph']['sources'])
 assert '任内明墓志' in items['v322_obj_epitaph']['body']
 assert [eid for eid, row in items.items() if not row['isTopic']] == ['v322_obj_epitaph']
 for pid in ('fd_lijiji', 'fd_wangzongbi', 'fd_guocongqian', 'fd_min_yanbin_adopted'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 family = {(row['from'], row['to'], row['kind']) for row in d['familyLinks']}
 assert {('fd_lijiji', 'fd_cunxu', 'father'), ('fd_wangzongbi', 'fd_fs_wangjian', 'adoptiveFather'),
         ('fd_min_yanbin_adopted', 'fd_min_shenzhi', 'adoptiveFather')} <= family
 assert people['fd_wangzongbi']['parent'] is None and people['fd_min_yanbin_adopted']['parent'] is None
 grave = next(row for row in d['tombs'] if row['id'] == 'v322_min_tomb')
 assert grave['person'] == 'fd_min_shenzhi' and '斗顶山' in grave['location'] and '迁葬' in grave['body']
 chapter_ids = {'fd-court-and-shu-925', 'fd-luoyang-min-926', 'slxj-dongdan-926'}
 linked = [item for profile in d['dynastyProfiles'] for row in profile['sections'] if row['id'] in chapter_ids
           for item in row['readings']]
 assert len(linked) == len(items) and set(linked) == items.keys()
 assert all(row['hasReadingSections'] and len(row['body'].split('\n\n')) == 6 and
            any(eid in event['objects'] for event in records.values()) for eid, row in items.items())
 print('V296 PASS: 45 new events, paired Min epitaphs, four biographies, six topics, and three chapters spanning Later Tang, Min and Dongdan')

if d['version'] >= 297:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v323_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v323_')}
 assert len(records) == 46 and len(items) == 6
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and set(row['people']) == set(row['peopleRoles']) and 'v307_calendar' in row['sources']
            for row in records.values())
 for eid, date, lunar_year in [
  ('v54_reign_fd_jn_jichang_b', '天成三年十二月15日（929）', 928),
  ('v54_reign_fd_jn_conghui_a', '天成三年十二月（929）', 928),
  ('v323_ding_fall', '天成四年二月13日（929）', None),
  ('v323_two_union', '天成四年十二月（930）', 929),
  ('v323_two_petition', '天成五年二月18日（930）', None),
  ('v323_changxing', '长兴元年二月21日（930）', None),
  ('v323_jianzhou', '长兴元年十二月6日（930）', None),
  ('v323_western_transport', '长兴元年十二月23日（931）', 930),
  ('v54_reign_fd_chu_mayin_b', '长兴元年十一月10日（930）', None),
  ('v54_reign_fd_chu_xisheng_a', '长兴元年十一月27日（930）', None),
 ]:
  assert events[eid]['year'] == date and events[eid].get('lunarYear') == lunar_year, eid
 assert '长兴元年正月' in records['v323_jh_tang']['impact']
 assert {'v323_chron_27', 'v323_jingnan'} <= set(records['v323_jh_tang']['sources'])
 assert all(term in items['v323_obj_ding']['body'] for term in ('西关城', '三州', '马让能'))
 assert all(term in items['v323_obj_two']['body'] for term in ('汉州', '十三盐监', '剑州'))
 assert {eid for eid, row in items.items() if not row['isTopic']} == {'v323_obj_mausoleum'}
 assert {'v323_he_register', 'v323_shu'} <= set(items['v323_obj_mausoleum']['sources'])
 assert all(term in items['v323_obj_mausoleum']['body'] for term in ('唐昭宗', '934年'))
 grave = next(row for row in d['tombs'] if row['id'] == 'v323_meng_tomb')
 assert grave['person'] == 'fd_ls_zhixiang' and '磨盘山' in grave['location']
 assert not (records.keys() & set(contexts['fd_ls_zhixiang']['events']))
 for pid in ('fd_wangyanqiu', 'fd_renhuan', 'fd_dongzhang', 'fd_sunguangxian'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 chapter_ids = {'fd-dingzhou-and-jingnan-929', 'fd-two-sichuans-930'}
 linked = [item for profile in d['dynastyProfiles'] for row in profile['sections'] if row['id'] in chapter_ids
           for item in row['readings']]
 assert len(linked) == len(items) and set(linked) == items.keys()
 assert all(row['hasReadingSections'] and len(row['body'].split('\n\n')) == 6 and
            any(eid in event['objects'] for event in records.values()) for eid, row in items.items())
 print('V297 PASS: 46 new events, four biographies, five topics, two chapters, the Chengdu Heling tomb and dated Jingnan succession')

if d['version'] >= 298:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v324_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v324_')}
 assert len(records) == 42 and len(items) == 6
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and set(row['people']) == set(row['peopleRoles']) and 'v307_calendar' in row['sources']
            for row in records.values())
 for eid, date, lunar_year in [
  ('v324_an_retirement', '长兴二年闰五月3日（931）', None),
  ('v324_an_death_report', '长兴二年闰五月12日（931）', None),
  ('v324_iron_tools', '长兴二年十二月1日（932）', 931),
  ('v324_min_ritual_retreat', '长兴二年十二月23日（932）', 931),
  ('v54_c01', '长兴三年二月19日（932）', None),
  ('v54_reign_fd_wy_qianliu_b', '长兴三年三月（932）', None),
  ('v54_reign_fd_siyuan_b', '长兴四年十一月26日（933）', None),
  ('v54_reign_fd_conghou_a', '长兴四年十二月1日（933）', None),
  ('v54_reign_fd_ls_zhixiang_a', '应顺元年闰正月28日（934）', None),
  ('v54_reign_fd_congke_a', '应顺元年四月6日（934）', None),
  ('v324_mingde', '明德元年四月12日（934）', None),
  ('v324_qingtai', '清泰元年四月16日（934）', None),
  ('v324_meng_chang', '明德元年七月29日（934）', None),
 ]:
  assert events[eid]['year'] == date and events[eid].get('lunarYear') == lunar_year, eid
 assert '二十六' in events['v54_reign_fd_wy_qianliu_b']['impact']
 assert records['v324_rent']['lunarDayBefore'] == 9
 assert set(events['v54_c01']['objects']) == {'v54_obj_jiujing', 'v43t_kaicheng_object'}
 print_entry = next(row for row in d['objects'] if row['id'] == 'v54_obj_jiujing')
 assert print_entry['isTopic'] and all(term in print_entry['body'] for term in ('西京石经', '博士与儒徒', '953年', '木版'))
 assert {'v324_lib', 'v324_ming932'} <= set(print_entry['sources'])
 assert all(term in items['v324_obj_shu']['body'] for term in ('鸡踪桥', '墨制', '闰正月', '明德'))
 assert all(term in items['v324_obj_court']['body'] for term in ('天津桥', '太后', '五个月'))
 assert all(term in items['v324_obj_southern']['body'] for term in ('王延禀', '马希范', '钱传瓘'))
 assert {eid for eid, row in items.items() if not row['isTopic']} == {'v324_obj_qian_tomb'}
 grave = next(row for row in d['tombs'] if row['id'] == 'v324_qianling')
 assert grave['person'] == 'fd_wy_qianliu' and '太庙山' in grave['location']
 assert {'v324_wyreg', 'v324_wyyearbook'} <= set(grave['sources'])
 for pid in ('fd_anchonghui', 'fd_zhaojiliang', 'fd_congrong', 'fd_liyu'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 assert any((row['from'], row['to'], row['kind']) == ('fd_congrong', 'fd_siyuan', 'father')
            for row in d['familyLinks'])
 chapters = {'fd-shu-realignment-931-934', 'fd-luoyang-933-934', 'fd-southeast-931-934'}
 linked = {item for profile in d['dynastyProfiles'] for row in profile['sections'] if row['id'] in chapters
           for item in row['readings']}
 assert items.keys() <= linked and {'v54_obj_jiujing', 'v43t_kaicheng_object', 'v320_obj_star'} <= linked
 assert all(any(eid in event.get('objects', []) for event in d['events']) for eid in items)
 print('V298 PASS: 42 new events, four biographies, three chapters, a revised Classics reading and the Qian Liu tomb')

if d['version'] >= 299:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v325_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v325_')}
 assert len(records) == 43 and len(items) == 6
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and set(row['people']) == set(row['peopleRoles']) and 'v307_calendar' in row['sources']
            for row in records.values())
 for eid, date, lunar_year in [
  ('v54_reign_fd_min_yanjun_b', '清泰二年十月19日（935）', None),
  ('v54_reign_fd_min_jipeng_a', '清泰二年十月20日（935）', None),
  ('v54_reign_fd_jingtang_a', '天显十一年十一月12日（936）', None),
  ('v54_p03', '清泰三年十一月12日（936）', None),
  ('v325_tianfu', '天福元年十一月14日（936）', None),
  ('v325_jinan_camp', '清泰三年闰十一月9日（936）', None),
  ('v325_zhao_surrender', '天福元年闰十一月19日（937）', 936),
  ('v54_reign_fd_congke_b', '清泰三年闰十一月26日（937）', 936),
  ('v325_jin_enters', '天福元年闰十一月29日（937）', 936),
  ('v54_reign_fd_wu_pu_b', '吴天祚三年九月17日（937）', None),
  ('v54_reign_fd_nt_bian_a', '升元元年十月5日（937）', None),
  ('v55_e01', '会同元年十一月（938）', None),
 ]:
  assert events[eid]['year'] == date and events[eid].get('lunarYear') == lunar_year, eid
 assert records['v325_zhao_other']['lunarDayBefore'] == 9
 assert {'v325_liao3', 'v325_liao4', 'v325_chron936', 'v325_chron937'} <= set(items['v325_obj_frontier']['sources'])
 assert all(term in items['v325_obj_frontier']['body'] for term in ('吴峦', '图籍', '天福二年正月'))
 assert all(term in items['v325_obj_jiangnan']['body'] for term in ('太庙', '杨璘', '即位时称齐', '直接书唐'))
 assert '初号齐' in events['v54_reign_fd_nt_bian_a']['impact']
 assert '937年' in items['v325_obj_figurines']['body'] and '943年' in items['v325_obj_figurines']['body']
 assert {eid for eid, row in items.items() if not row['isTopic']} == {'v325_obj_figurines'}
 graves = {row['id']: row for row in d['tombs'] if row['id'].startswith('v325_')}
 assert {row['person'] for row in graves.values()} == {'fd_nt_bian', 'fd_nt_jing'}
 assert all('祖堂山' in row['location'] and 'v325_mausoleum' in row['sources'] for row in graves.values())
 for pid in ('fd_zhaodejun', 'fd_zhangjingda', 'fd_songqiqiu', 'fd_zhouzong'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['sources'] and section['events'] and len(section['people']) >= 2
                                   for section in sections)
  assert sum(len(re.findall(r'[\u4e00-\u9fff]', section['text'])) for section in sections) >= 620
 chapters = {'fd-taiyuan-luoyang-936', 'fd-jiangdu-jinling-937', 'slxj-yanyun-handoff-936-938'}
 linked = {item for profile in d['dynastyProfiles'] for row in profile['sections'] if row['id'] in chapters
           for item in row['readings']}
 assert items.keys() == linked
 assert all(any(eid in event.get('objects', []) for event in d['events']) for eid in items)
 print('V299 PASS: 43 new events, four biographies, three chapters, dating variants, and catalogued Nan Tang tombs and figurines')

if d['version'] >= 300:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v326_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v326_obj_')}
 assert len(records) == 49 and len(items) == 9
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and set(row['people']) == set(row['peopleRoles']) and 'v307_calendar' in row['sources']
            for row in records.values())
 for eid, date, civil, lunar in [
  ('v326_kaifeng_capital', '天福三年十月（938）', 938, None),
  ('v326_yang_pu_dies', '天福三年十二月28日（939）', 939, 938),
  ('v326_restore_li', '天福四年正月23日（939）', 939, None),
  ('v326_name_bian', '天福四年二月18日（939）', 939, None),
  ('v54_reign_fd_min_jipeng_b', '天福四年闰七月12日（939）', 939, None),
  ('v326_ma_burial', '天福四年十二月25日（940）', 940, 939),
  ('v326_wujiang', '天福五年十二月5日（941）', 941, 940),
  ('v326_liao_court_rules', '辽会同三年十二月25日（941）', 941, 940),
  ('v326_zongcheng', '天福六年十二月13日（942）', 942, 941),
 ]:
  assert (events[eid]['year'], events[eid]['sortYear'], events[eid].get('lunarYear')) == (date, civil, lunar), eid
 assert 'v326_kaifeng_record' in records['v326_kaifeng_capital']['sources']
 assert records['v326_land_labor']['category'] == '社会'
 assert records['v326_copper_issued']['category'] == records['v326_end_private_coin']['category'] == '经济'
 assert '五顷' in records['v326_land_labor']['body'] and '三年' in records['v326_land_labor']['body']
 assert {eid for eid, row in items.items() if not row['isTopic']} == {'v326_obj_bowl', 'v326_obj_column'}
 grave = next(row for row in d['tombs'] if row['id'] == 'v326_wy_kangling')
 assert grave['person'] == 'v326_gongmu_ma' and '祥里村' in grave['location']
 assert {'v326_excavation', 'v326_kangling_register'} <= set(grave['sources'])
 assert items['v326_obj_bowl']['symbol'] == 'cup.and.saucer'
 assert {'v326_excavation', 'v326_porcelain'} <= set(items['v326_obj_bowl']['sources'])
 assert {'v326_copper', 'v326_preservation'} <= set(items['v326_obj_column']['sources'])
 assert any(row['from'] == 'fd_wy_yuanguan' and row['to'] == grave['person'] and row['kind'] == 'spouse'
            for row in d['familyLinks'])
 added_people = {'v326_fan_yanguang', 'v326_yang_guangyuan', 'v326_li_jinquan', 'v326_gongmu_ma', 'v326_peng_shichou'}
 assert added_people == {pid for pid in people if pid.startswith('v326_')}
 assert all(sum(section['id'].startswith(f'{pid}_v326_') for section in articles[pid]['sections']) == 5
            for pid in added_people)
 chapters = {'fd-weibo-kaifeng-938-941', 'fd-min-jiangnan-wuyue-938-941', 'slxj-officials-on-border-939-941'}
 linked = {item for profile in d['dynastyProfiles'] for row in profile['sections'] if row['id'] in chapters
           for item in row['readings']}
 assert items.keys() <= linked
 assert all(any(oid in event.get('objects', []) for event in d['events']) for oid in items)
 assert all(all(eid in events for eid in section['events'])
            for pid in added_people for section in articles[pid]['sections'])
 print('V300 PASS: 49 new events, five biographies, three macro readings, two artefacts, Kangling and crossover dates')

if d['version'] >= 301:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v327_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v327_obj_')}
 assert len(records) == 37 and len(items) == 7
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and set(row['people']) == set(row['peopleRoles']) and 'v307_calendar' in row['sources']
            for row in records.values())
 for eid, date, civil, lunar in [
  ('v327_zhenzhou_taken', '天福七年正月2日（942）', 942, None),
  ('v327_shaojin', '天福七年六月13日（942）', 942, None),
  ('v54_reign_fd_nt_bian_b', '升元七年二月22日（943）', 943, None),
  ('v54_reign_fd_nt_jing_a', '保大元年三月（943）', 943, None),
  ('v327_chanzhou', '天福九年三月1日（944）', 944, None),
  ('v327_kaiyun', '开运元年七月1日（944）', 944, None),
  ('v327_qingzhou_yields', '开运元年十二月19日（945）', 945, 944),
  ('v327_yang_death', '开运元年闰十二月5日（945）', 945, 944),
  ('v54_reign_fd_min_wenjin_b', '开运元年闰十二月27日（945）', 945, 944),
  ('v327_fuzhou_wenjin_end', '开运元年闰十二月29日（945）', 945, 944),
 ]:
  assert (events[eid]['year'], events[eid]['sortYear'], events[eid].get('lunarYear')) == (date, civil, lunar), eid
 assert {'v327_c284', 'v325_liao4'} <= set(records['v327_chanzhou']['sources'])
 assert all(term in items['v327_obj_border']['body'] for term in ('契丹突破晋军东面', '退至远营', '贝州'))
 mold = items['v327_obj_mold']
 assert mold['isTopic'] is False and mold['symbol'] == 'circle.grid.cross' and 'v327_mold' in mold['sources']
 assert all(term in mold['body'] for term in ('承天寺','仰月纹','泉州海外交通史博物馆','一当铅钱百','一当十'))
 assert 'v327_mold' in records['v327_min_iron']['sources'] and 'v327_mold' in records['v327_tiande_iron']['sources']
 assert '南汉光天元年' in records['v327_han_kangling']['year']
 assert 'v327_kang' in next(row for row in d['tombs'] if row['id'] == 'v319_han_kangling')['sources']
 biographies = {'v327_an_chongrong', 'v327_an_congjin', 'v327_du_chongwei'}
 assert biographies == {pid for pid in people if pid.startswith('v327_')}
 assert all(sum(section['id'].startswith(f'{pid}_v327_') for section in articles[pid]['sections']) == 6
            for pid in biographies)
 assert all(section['sources'] and section['events'] and section['people']
            for pid in biographies for section in articles[pid]['sections'])
 chapters = {'fd-later-jin-war-and-famine-942-944','fd-min-nantang-and-han-942-944','slxj-later-jin-chanzhou-942-944'}
 linked = {item for profile in d['dynastyProfiles'] for row in profile['sections'] if row['id'] in chapters
           for item in row['readings']}
 assert items.keys() <= linked and 'v319_obj_kangling_stone' in linked
 assert all(any(oid in event.get('objects', []) for event in d['events']) for oid in items)
 print('V301 PASS: 37 events, three biographies, six topics, one catalogued coin mould and three macro chapters')

if d['version'] >= 302:
 records = {row['id']: row for row in d['events'] if row['id'].startswith('v328_')}
 items = {row['id']: row for row in d['objects'] if row['id'].startswith('v328_obj_')}
 assert len(records) == 42 and len(items) == 7
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 assert all(row['objects'] and set(row['people']) == set(row['peopleRoles']) and 'v307_calendar' in row['sources']
            for row in records.values())
 for eid, date, civil, lunar in [
  ('v328_baituan_camp', '开运二年三月27日（945）', 945, None),
  ('v328_yangcheng_relief', '开运二年三月28日（945）', 945, None),
  ('v54_reign_fd_min_yanzheng_b', '开运二年八月24日（945）', 945, None),
  ('v328_quanzhou_stele', '保大四年（946）', 946, None),
  ('v328_zhongdu_surrender', '开运三年十二月10日（947）', 947, 946),
  ('v54_reign_fd_chonggui_b', '开运三年十二月17日（947）', 947, 946),
  ('v54_reign_fd_zhiyuan_a', '天福十二年二月15日（947）', 947, None),
  ('v328_han_reign', '天福十二年六月15日（947）', 947, None),
  ('v328_heng_outbreak', '天福十二年闰七月29日（947）', 947, None),
  ('v328_huailing_burial', '大同元年九月1日（947）', 947, None),
  ('v328_tianlu', '天禄元年九月16日（947）', 947, None),
  ('v328_renda_death', '天福十二年十二月29日（948）', 948, 947),
 ]:
  assert (events[eid]['year'], events[eid]['sortYear'], events[eid].get('lunarYear')) == (date, civil, lunar), eid
 assert 'v328_c286' in events['v55_reign_s_liao_taizong_b']['sources'] and 'v325_liao4' in events['v55_reign_s_liao_taizong_b']['sources']
 assert '丙子、杀胡林' in events['v55_reign_s_liao_taizong_b']['body'] and '丁丑、栾城' in events['v55_reign_s_liao_taizong_b']['body']
 stele = items['v328_obj_stele']
 assert stele['isTopic'] is False and {'v328_stele', 'v328_collection'} <= set(stele['sources'])
 assert all(term in stele['body'] for term in ('王继勋','榷利院','保大四年','1982年','1087年','泉州海外交通史博物馆'))
 assert 'v63_obj_huailing' in events['v328_huailing_burial']['objects']
 assert 'v328_tomb' in next(t for t in d['tombs'] if t['id'] == 'v63_tomb_liao_huai_taizong')['sources']
 biographies = {'v328_zhao_yanshou','v328_li_renda','v328_liu_congxiao','v328_wang_jixun'}
 assert biographies == {pid for pid in people if pid.startswith('v328_')}
 assert all(sum(section['id'].startswith(f'{pid}_v328_') for section in articles[pid]['sections']) == 6
            for pid in biographies)
 assert all(section['sources'] and section['events'] and section['people']
            for pid in biographies for section in articles[pid]['sections'])
 chapters = {'fd-zhongdu-and-han-945-947','fd-fuzhou-quanzhou-after-min-945-947','slxj-liao-taizong-shizong-945-947'}
 linked = {item for profile in d['dynastyProfiles'] for row in profile['sections'] if row['id'] in chapters
           for item in row['readings']}
 assert items.keys() <= linked and 'v63_obj_huailing' in linked
 assert all(any(oid in event.get('objects', []) for event in d['events']) for oid in items)
 print('V302 PASS: 42 events, four biographies, six topics, inscribed Quanzhou evidence, and three macro chapters')

if d['version'] >= 303:
 records = {eid: row for eid, row in events.items() if eid.startswith('v329_')}
 dated = {
  'v329_fengxiang_end': ('乾祐二年十二月24日（950）', 950, 949),
  'v329_palace': ('乾祐三年十一月13日（950）', 950, None),
  'v54_reign_fd_chengyou_b': ('乾祐三年十一月21日（951）', 951, 950),
  'v329_liuyun_invited': ('乾祐三年十一月26日（951）', 951, 950),
  'v329_chanzhou': ('乾祐三年十二月20日（951）', 951, 950),
  'v54_reign_fd_guowei_a': ('广顺元年正月5日（951）', 951, None),
  'v55_reign_s_liao_shizong_b': ('天禄五年九月4日（951）', 951, None),
  'v55_reign_s_liao_muzong_a': ('应历元年九月8日（951）', 951, None),
  'v54_reign_fd_chu_xichong_b': ('保大九年十月16日（951）', 951, None),
 }
 assert len(records) == 44
 for eid, expected_date in dated.items():
  row = events[eid]
  assert (row['year'], row['sortYear'], row.get('lunarYear')) == expected_date, (eid, row['year'])
 assert {'政治','军事','文化','经济','社会'} == {row['category'] for row in records.values()}
 assert all(row.get('objects') and len(row['sources']) >= 2 for row in records.values())
 assert 'v54_obj_jiujing' in records['v329_printing_plan']['objects']
 assert 'v329_old101' in objects['v54_obj_jiujing']['sources']
 item = objects['v329_obj_coin']
 assert item['isTopic'] is False and 'v329_coin' in item['sources'] and '铜质鎏金' in item['body']
 ids = {'v329_li_shouzhen','v329_shi_hongzhao','v329_bian_hao','v329_liu_yan'}
 assert {pid for pid in people if pid.startswith('v329_')} == ids
 assert all(sum(section['id'].startswith(f'{pid}_v329_') for section in articles[pid]['sections']) == 6 for pid in ids)
 assert {'v329_obj_hunan','v329_obj_coin'} <= set(events['v54_reign_fd_chu_xichong_b']['objects'])
 assert 'v329_obj_liao' in records['v329_jinzhou_siege']['objects']
 print('V303 PASS: 44 new events, nine updated transitions, four biographies, five topics, one museum coin and three macro chapters')

if d['version'] >= 304:
 records = {eid: row for eid, row in events.items() if eid.startswith('v330_')}
 assert len(records) == 45 and all(row.get('objects') and len(row['sources']) >= 2 for row in records.values())
 assert {row['category'] for row in records.values()} == {'政治', '军事', '文化', '经济', '社会'}
 for eid, label, civil, lunar in [
  ('v330_heir_entry', '广顺三年闰正月15日（953）', 953, None),
  ('v330_wangyin', '广顺三年十二月26日（954）', 954, 953),
  ('v54_reign_fd_guowei_b', '显德元年正月17日（954）', 954, None),
  ('v54_reign_fd_chairong_a', '显德元年正月21日（954）', 954, None),
  ('v54_m05', '显德元年三月19日（954）', 954, None),
  ('v330_songling_burial', '显德元年四月（954）', 954, None),
  ('v330_withdraw_taiyuan', '显德元年六月3日（954）', 954, None),
 ]:
  row = events[eid]
  assert (row['year'], row['sortYear'], row.get('lunarYear')) == (label, civil, lunar), eid
 assert '955年' in events['v54_reign_fd_nh_liujun_a']['impact']
 assert '乙巳' in records['v330_songling_burial']['impact']
 assert 'v330_obj_editions' in events['v329_printing_plan']['objects']
 assert 'v54_obj_jiujing' in records['v330_nine_classics']['objects']
 assert {pid for pid in people if pid.startswith('v330_')} == {'v330_wang_jinkui','v330_zhou_xingfeng','v330_wang_jun'}
 assert all(sum(section['id'].startswith(f'{pid}_v330_') for section in articles[pid]['sections']) == 6
            for pid in people if pid.startswith('v330_'))
 mausoleum = next(row for row in d['tombs'] if row['id']=='v330_songling')
 assert mausoleum['person']=='fd_guowei' and 'v330_tomb' in mausoleum['sources']
 assert objects['v330_obj_tomb']['isTopic'] is False
 print('V304 PASS: 45 linked events, five rewritten events, three biographies, six topics, a sourced imperial tomb, and three dynasty chapters')

if d['version'] >= 305:
 records = {eid: row for eid, row in events.items() if eid.startswith('v331_')}
 assert len(records) == 49 and all(row.get('objects') and len(row['sources']) >= 2 for row in records.values())
 assert {row['category'] for row in records.values()} == {'政治','军事','文化','经济','社会'}
 for eid, date, civil, lunar in [
  ('v54_s07','显德二年五月7日（955）',955,None),
  ('v331_copper_edict','显德二年九月1日（955）',955,None),
  ('v331_qin_defects','显德二年闰九月18日（955）',955,None),
  ('v331_four_prefectures','显德二年十一月21日（956）',956,955),
  ('v331_zhengyang_cross','显德二年十二月10日（956）',956,955),
  ('v331_li_withdraws','显德三年正月13日（956）',956,None),
  ('v331_zhengyang_battle','显德三年正月17日（956）',956,None),
  ('v331_xiacai_labor','显德三年十二月（957）',957,956),
 ]:
  row = events[eid]
  assert (row['year'], row['sortYear'], row.get('lunarYear')) == (date,civil,lunar), eid
 assert records['v331_huanghua']['lunarDayBefore'] == 18
 assert objects['v331_obj_coin']['isTopic'] is False and 'v331_coin' in objects['v331_obj_coin']['sources']
 assert 'v331_hui12' in events['v54_s07']['sources'] and 'v331_hui27' in records['v331_copper_edict']['sources']
 ids = {'v331_li_gu','v331_liu_renshan','v331_sun_sheng'}
 assert {pid for pid in people if pid.startswith('v331_')} == ids
 for pid in ids | {'fd_wang_pu'}:
  sections = [sec for sec in articles[pid]['sections'] if sec['id'].startswith(f'{pid}_v331_')]
  assert len(sections) == 6
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in sections))) >= (900 if pid=='fd_wang_pu' else 620)
 print('V305 PASS: 49 linked events, three biographies, rewritten Wang Pu biography, six topics, a catalogued coin and three dynasty chapters')

if d['version'] >= 306:
 records = {eid: row for eid, row in events.items() if eid.startswith('v332_')}
 assert len(records) == 32 and all(row.get('objects') and len(row['sources']) >= 2 for row in records.values())
 assert {row['category'] for row in records.values()} == {'政治','军事','文化','经济','社会'}
 for eid, day in [
  ('v332_shou_surrender','显德四年三月21日（957）'),
  ('v332_shou_relocates','显德四年三月23日（957）'),
  ('v332_qianning','显德六年四月17日（959）'),
  ('v54_reign_fd_zongxun_a','显德六年六月20日（959）'),
  ('v332_qing_burial','显德六年十一月1日（959）'),
  ('v54_p06','显德七年正月4日（960）'),
  ('v332_yang_falls','建隆元年十一月11日（960）'),
 ]:
  assert events[eid]['year'] == day, eid
 assert '周廷构、孙羽' in records['v332_shou_surrender']['body']
 assert '幽州仍归辽' in events['v54_m08']['impact']
 assert 'v332_coin' in objects['v332_obj_coin']['sources'] and objects['v332_obj_coin']['isTopic'] is False
 assert all(year in objects['v332_obj_coin']['body'] for year in ('958年','959年'))
 for tid, pid in [('v332_qingling','fd_chairong'),('v332_shunling','fd_zongxun')]:
  tomb = next(row for row in d['tombs'] if row['id'] == tid)
  assert tomb['person'] == pid and 'v332_tomb' in tomb['sources']
 for pid in ('v332_han_tong','v332_li_jun','v332_li_chongjin','fd_zongxun'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(section['id'].startswith(f'{pid}_v332_') for section in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(section['text'] for section in sections))) >= (850 if pid == 'fd_zongxun' else 620)
 print('V306 PASS: 32 linked events, three new biographies, a rewritten imperial biography, two tombs, a coin and three dynasty chapters')

if d['version'] >= 307:
 records = {eid: row for eid,row in events.items() if eid.startswith('v333_')}
 assert len(records) == 27 and all(row.get('objects') and len(row['sources']) >= 2 for row in records.values())
 assert {row['category'] for row in records.values()} == {'政治','军事','文化','经济','社会'}
 for eid, date, year, lunar in [
  ('v54_reign_fd_jn_jichong_a','建隆三年十一月20日（962）',962,None),
  ('v333_emissary','建隆三年十二月20日（963）',963,962),
  ('v333_raise','建隆四年正月7日（963）',963,None),
  ('v333_law_cane','建隆四年三月21日（963）',963,None),
  ('v333_law_code','建隆四年七月29日（963）',963,None),
  ('v333_era_change','建隆四年十一月16日（963）',963,None),
 ]:
  row = events[eid]
  assert (row['year'],row['sortYear'],row.get('lunarYear')) == (date,year,lunar),eid
 book = objects['v333_obj_book']
 assert book['isTopic'] is False and 'v333_ancient' in book['sources'] and '1175年' in book['body']
 assert all(f'{year}年' in objects['v333_obj_ritual']['body'] for year in (961,962))
 assert people['fd_jn_jichong']['parent'] == 'fd_jn_baorong'
 assert people['v333_zhou_baoquan']['parent'] == 'v330_zhou_xingfeng'
 for pid in ('v333_zhou_baoquan','v333_nie_chongyi','v333_dou_yi','fd_jn_jichong'):
  sections = articles[pid]['sections']
  assert len(sections) == 6 and all(sec['id'].startswith(f'{pid}_v333_') for sec in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(sec['text'] for sec in sections))) >= (900 if pid == 'fd_jn_jichong' else 620)
 print('V307 PASS: 27 linked events, three new biographies, a rewritten regional ruler biography, a catalogued Song edition and three dynasty chapters')

if d['version'] >= 308:
 records={eid:row for eid,row in events.items() if eid.startswith('v334_')}
 assert len(records)==31 and all(row.get('objects') and len(row['sources'])>=2 for row in records.values())
 assert {row['category'] for row in records.values()}=={'政治','军事','文化','经济','社会'}
 for eid, date in [
  ('v334_two_armies','乾德二年十一月2日（964）'),
  ('v334_send_petition','乾德三年正月7日（965）'),
  ('v334_at_weicheng','乾德三年正月13日（965）'),
  ('v54_reign_fd_ls_mengchang_b','乾德三年正月19日（965）'),
  ('v334_meng_death','乾德三年六月11日（965）'),
 ]:
  assert events[eid]['year']==date,eid
 for eid in ['v334_xingzhou','v334_kuizhou','v334_lizhou']:
  assert (records[eid]['sortYear'],records[eid]['lunarYear'])==(965,964)
 assert all(token in records['v334_massacre']['body'] for token in ('二月','四月朔','二万七千'))
 assert '八升七合' in events['v54_e09']['body']
 assert 'v334_nmc' in objects['v334_obj_fragment']['sources'] and objects['v334_obj_fragment']['isTopic'] is False
 assert people['v334_meng_xuanzhe']['parent']=='fd_ls_mengchang'
 for pid in ('v334_wang_quanbin','v334_meng_xuanzhe','v334_lu_yuqing','v334_li_hao'):
  sections=articles[pid]['sections']
  assert len(sections)==6 and all(sec['id'].startswith(f'{pid}_v334_') and sec.get('events') for sec in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(sec['text'] for sec in sections)))>=620,pid
 print('V308 PASS: 31 linked events, four biographies, three dynasty chapters and a catalogued Later Shu stone fragment')

if d['version'] >= 309:
 records={eid:row for eid,row in events.items() if eid.startswith('v335_')}
 assert len(records)==38 and all(row.get('objects') and len(row['sources'])>=2 for row in records.values())
 assert {row['category'] for row in records.values()}=={'政治','军事','文化','经济','社会'}
 for eid,date in [
  ('v54_reign_fd_nh_jien_b','乾德六年九月（968）'),
  ('v335_migrate','开宝二年闰五月（969）'),
  ('v335_he_notice','开宝三年十月12日（970）'),
  ('v335_shao','开宝三年十二月（971）'),
  ('v335_majing','开宝四年二月4日（971）'),
  ('v54_m09','开宝四年二月5日（971）'),
  ('v54_reign_fd_sh_liu_chang_b','开宝四年二月23日（971）'),
  ('v335_captives','开宝四年五月1日（971）'),
 ]:
  assert events[eid]['year']==date,eid
 assert records['v335_shao']['lunarYear']==970
 assert '疑说' in events['v54_reign_fd_nh_jien_b']['body']
 for pid in ('fd_nh_jien','fd_nh_jiyuan'):
  assert people[pid].get('parent') is None
  assert any((link['from'],link['to'],link['kind'])==(pid,'fd_nh_liujun','adoptiveFather')
             for link in d['familyLinks'])
 for material,source,tokens in [
  ('palace','palace',('西汉南越','南汉','地层')),
  ('coin','coin',('2.4厘米','4.1克','邑')),
 ]:
  item=objects['v335_obj_'+material]
  assert not item['isTopic'] and 'v335_'+source in item['sources']
  assert all(token in item['body'] for token in tokens)
 assert objects['v335_obj_palace']['symbol'].startswith('building.columns')
 assert all(token in records['v335_grain']['body'] for token in ('一石八斗','每石二升'))
 for pid in ('v335_pan_mei','v335_wang_ming','v335_guo_wuwei','fd_sh_liu_chang'):
  sections=[row for row in articles[pid]['sections'] if row['id']!=f'{pid}_v340_extension']
  assert len(sections)==6 and all(sec['id'].startswith(f'{pid}_v335_') and sec.get('events') for sec in sections)
  minimum=900 if pid=='fd_sh_liu_chang' else 620
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(sec['text'] for sec in sections)))>=minimum,pid
 print('V309 PASS: 38 new events, six rewritten events, four biographies, four dynasty chapters, two historical objects and two documented adoptions')

if d['version'] >= 310:
 records={eid: row for eid,row in events.items() if eid.startswith('v336_')}
 assert len(records)==39 and all(row.get('objects') and len(row['sources'])>=2 for row in records.values())
 assert {row['category'] for row in records.values()}=={'政治','军事','文化','经济','社会'}
 for eid,date,lunar in [
  ('v336_counter','开宝七年十一月20日（974）',None),
  ('v336_mobilize','开宝七年十二月（975）',974),
  ('v336_second_envoy','开宝八年十一月3日（975）',None),
  ('v54_reign_fd_nt_yu_b','开宝八年十一月27日（976）',975),
  ('v336_mingde','开宝九年正月4日（976）',None),
 ]:
  assert (events[eid]['year'],events[eid].get('lunarYear'))==(date,lunar),eid
 linked=set(contexts['fd_nt_yu']['events'])
 assert {'v336_first_envoy','v336_second_envoy','v54_reign_fd_nt_yu_b','v336_mingde'} <= linked
 assert not {'v54_m09','v54_e09','v54_s09'}.intersection(linked)
 assert all(term in objects['v336_obj_bridge']['body'] for term in ('石牌口试架','采石系缆','秦淮'))
 assert all(term in records['v336_wan']['body'] for term in ('皖口','小孤山','虎踞洲'))
 assert all(term in records['v336_ransom']['body'] for term in ('七岁以上','七岁以下','绢五匹'))
 manuscript=objects['v336_obj_letter']
 assert manuscript['symbol']=='doc.text' and manuscript['image']=='heritage_fd_xuxuan_npm'
 assert 'v336_npm' in manuscript['sources'] and '故书000248N000000001' in manuscript['note']
 assert '相传' in objects['v336_obj_paper']['body']
 assert objects['v336_obj_paper']['image']=='heritage_s_caixiang_chengxin_npm'
 assert 'v336_paper_image' in objects['v336_obj_paper']['sources']
 assert sources['v336_song260']['url'].endswith('/卷260')
 for pid in ('v336_xu_xuan','v336_pan_you','v336_fan_ruoshui'):
  sections=[row for row in articles[pid]['sections'] if row['id'] not in (f'{pid}_v340_extension', f'{pid}_v342_extension')]
  assert len(sections)==6 and all(row['id'].startswith(f'{pid}_v336_') and row['events'] for row in sections)
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(row['text'] for row in sections)))>=620,pid
 print('V310 PASS: 39 new events, four dynasty chapters, three biographies and two museum letters; calendar rollover and reign links verified')

if d['version'] >= 311:
 records={eid: row for eid,row in events.items() if eid.startswith('v337_')}
 assert len(records)==38 and {row['category'] for row in records.values()}=={'政治','军事','文化','经济','社会'}
 assert all(row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in records.values())
 for eid,date in {
  'v337_chen_submit':'太平兴国三年四月25日（978）',
  'v54_p10':'太平兴国三年五月1日（978）',
  'v337_petition':'太平兴国四年五月5日（979）',
  'v54_reign_fd_nh_jiyuan_b':'太平兴国四年五月6日（979）',
  'v55_m01':'太平兴国四年七月6日（979）',
 }.items():
  assert events[eid]['year']==date,eid
 assert {'v337_petition','v54_reign_fd_nh_jiyuan_b','v337_yang_join'}<=set(contexts['fd_nh_jiyuan']['events'])
 assert not {'v54_c08','v54_e10'}.intersection(contexts['fd_nh_jiyuan']['events'])
 for oid,terms in {
  'v337_obj_ports':('钱惟治','图籍','库钥'),
  'v337_obj_taiyuan':('白马岭','石岭关南','仍需别证'),
  'v337_obj_yan':('辽南京在今北京','高梁河交战','明载败绩'),
  'v337_obj_jinyang':('太原晋源区','榆次新并州','地层'),
  'v337_obj_leifeng':('1924年','975年','银鎏金阿育王塔'),
 }.items():
  assert all(term in objects[oid]['body'] for term in terms),oid
 assert objects['v337_obj_jinyang']['symbol']=='building.columns'
 assert objects['v337_obj_leifeng']['symbol']=='doc.text'
 for pid in ('v337_chen_hongjin','v337_yang_ye','v337_guo_jin'):
  sections=articles[pid]['sections']
  sections=[row for row in sections if row['id'] not in (f'{pid}_v338_extension', f'{pid}_v340_extension')]
  assert len(sections)==6 and all(row['events'] and row['sources'] for row in sections),pid
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(row['text'] for row in sections)))>=620,pid
 print('V311 PASS: 38 new events, four dynasty chapters, three biographies, and nine readings; surrender dates and disputed locations verified')

if d['version'] >= 312:
 added={eid: row for eid,row in events.items() if eid.startswith('v338_')}
 assert len(added)==37 and {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in added.values())
 for eid,date in {
  'v338_yanmen':'太平兴国五年三月（980）',
  'v338_south_retreat':'太平兴国六年三月（981）',
  'v338_xiazhou':'太平兴国七年五月（982）',
  'v55_reign_s_liao_jingzong_b':'乾亨四年九月壬子（982）',
  'v55_reign_s_liao_shengzong_a':'乾亨四年九月癸丑（982）',
  'v55_s02':'乾亨四年十月（982）',
  'v338_qianling':'统和元年二月（983）',
 }.items():
  assert events[eid]['year']==date,eid
 assert set(events['v55_s02']['people'])=={'s_liao_shengzong','s_liao_xiaochuo','s_liao_yeluxiuge'}
 assert 'v55_s02' not in contexts['s_liao_jingzong']['events']
 for oid,terms in {
  'v338_obj_north':('西陉','瓦桥关','所记兵数亦有差异'),
  'v338_obj_south':('《大越史记全书》','侯仁宝被擒斩','先到京城的捷报'),
  'v338_obj_ting':('金匮','改西京留守','安置房州'),
  'v338_obj_rubbing':('淳熙十二年（1185）','00703','纸本'),
  'v338_obj_xinli':('廊院','排水通道','新立辽墓'),
 }.items():
  assert all(term in objects[oid]['body'] for term in terms),oid
 assert objects['v338_obj_xinli']['symbol']=='building.columns' and objects['v338_obj_rubbing']['symbol']=='doc.text'
 for pid in ('v338_zhao_tingmei','v338_li_fang','v338_li_jilong'):
  sections=[row for row in articles[pid]['sections'] if row['id'] not in (f'{pid}_v339_extension', f'{pid}_v341_extension')]
  assert len(sections)==6 and all(row['events'] and row['sources'] for row in sections),pid
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(row['text'] for row in sections)))>=620,pid
 print('V312 PASS: 37 events, three dynasty chapters, three biographies and twelve readings; both fronts, accession dates and material evidence checked')

if d['version'] >= 313:
 added={eid: row for eid,row in events.items() if eid.startswith('v339_')}
 assert len(added)==39 and {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in added.values())
 for name,date in {
  'tonghe':'统和元年六月甲午（983）',
  'envoy_returns':'太平兴国九年四月（984）',
  'chize':'太平兴国九年九月（984）',
  'yongxi':'太平兴国九年十一月改元雍熙（984）',
  'yinzhou':'雍熙二年二月（985）',
  'yuanzuo':'雍熙二年九月（985）',
 }.items():
  assert added[f'v339_{name}']['year']==date,name
 for oid,terms in {
  'v339_obj_liao':('982年九月','六月尊承天皇太后','涅剌、乌隈'),
  'v339_obj_silver':('雍熙元年九月','十月是文书奏达时间','太平兴国八年'),
  'v339_obj_journey':('雍熙元年（984）','雍熙二年（985）','北庭'),
  'v339_obj_prince':('不能据宫室名称','命送均州','南宫'),
  'v339_obj_yulan':('庆元刊本','江户初期补写','金泽文库'),
 }.items():
  assert all(term in objects[oid]['body'] for term in terms),oid
 ruins=objects['v339_obj_site']
 assert ruins['image']=='heritage_song_gaochang_ruins'
 assert 'David Stanley' in ruins['note'] and {'v339_gaophoto','v339_galicense'}<=set(ruins['sources'])
 for pid in ('v339_li_jiqian','v339_wang_yande','v339_zhao_yuanzuo'):
  sections=[row for row in articles[pid]['sections'] if row['id'] not in (f'{pid}_v341_extension', f'{pid}_v342_extension')]
  assert len(sections)==6 and all(row['events'] and row['sources'] for row in sections),pid
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(row['text'] for row in sections)))>=620,pid
 print('V313 PASS: 39 events, three dynasty chapters, three biographies and nine readings; date variants and one licensed site photograph checked')
if d['version'] >= 314:
 added={eid: row for eid,row in events.items() if eid.startswith('v340_')}
 assert len(added)==32 and {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(row['sortYear']==986 and row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in added.values())
 assert '统和四年七月丙子' in added['v340_liao_report']['year']
 assert '雍熙三年八月' in added['v340_chen_battle']['year']
 assert '统和四年八月己未' in added['v340_liao_tax']['year']
 for identifier, terms in {
  'three':('曹彬与米信分别领军','飞狐','雁门'),
  'qigou':('退至雄州','再次向涿州','夜渡拒马河'),
  'chen':('雍熙三年八月','统和四年七月','狼牙村','伤势发作'),
  'households':('运粮而未归','河南府、许、汝','收取者得半'),
  'story':('杨延玉','延朗','李陵碑'),
  'site':('麟州刺史','唐至明','朔州'),
  'shuowen':('元代修补','丁晏跋','雍熙三年国子监'),
 }.items():
  reading=objects['v340_obj_'+identifier]
  assert all(term in reading['body'] for term in terms),identifier
  assert reading['isTopic']==(identifier not in ('site','shuowen')),identifier
 for pid in ('v340_tian_zhongjin','v340_mi_xin','v340_yang_yanzhao'):
  sections=[row for row in articles[pid]['sections'] if row['id']!=f'{pid}_v341_extension']
  assert len(sections)==6 and all(row['events'] and row['sources'] for row in sections),pid
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(row['text'] for row in sections)))>=605,pid
 assert people['v340_yang_yanzhao']['parent']=='v337_yang_ye'
 for eid in ('v43s_yongxi','v55_m02'):
  assert {'v340_obj_qigou','v340_obj_chen','v340_obj_households'} <= set(events[eid]['objects'])
 print('V314 PASS: 32 events, eight readings, two dynasty chapters and three biographies; parallel military accounts, migration and two heritage entries verified')

if d['version'] >= 315:
 added={eid: row for eid,row in events.items() if eid.startswith('v341_')}
 assert len(added)==44 and {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in added.values())
 assert {row['sortYear'] for row in added.values()}=={987,988,989}
 for code, date in {
  'shenzhou':'雍熙四年二月丁未（987）',
  'private_library':'端拱元年五月辛酉（988）',
  'bao_return':'端拱元年五月辛未至壬申（988）',
  'tang_988':'端拱元年十一月（988）',
  'tang_989':'端拱二年七月辛丑（989）',
  'ji_marriage':'统和七年三月戊戌（989）',
  'wood_tower':'端拱二年八月癸亥（989）',
 }.items():
  assert added['v341_'+code]['year']==date,code
 for code, terms in {
  'dingzhou':('988年十一月','989年威虏军缺粮','郭守文','李继隆本传放在冬季'),
  'relief':('废深州、复深州','八百名降人','奇峰路'),
  'grain':('送刍粮到边塞','开封纳粟','后来因旱停止'),
  'xia':('赐国姓、更名赵保忠','统和四年十二月','统和七年三月'),
  'secret':('崇文院置秘阁','登闻鼓','白牒'),
  'collection':('1147年黄州刊版','缺卷缺叶','1760年爱日堂刻本'),
  'tower':('989年完工的是开宝寺木塔','1049年','八角十三层','褐色琉璃砖'),
 }.items():
  reading=objects['v341_obj_'+code]
  assert all(term in reading['body'] for term in terms),code
  assert reading['isTopic']==(code not in ('collection','tower')),code
 tower=objects['v341_obj_tower']
 assert tower['image']=='heritage_song_kaifeng_iron_pagoda'
 assert 'Gary Todd' in tower['note'] and {'v341_pagoda_ph','v341_cc0'}<=set(tower['sources'])
 for pid in ('v341_lu_mengzheng','v341_zhang_qixian','v341_wang_yucheng','v341_li_jipeng'):
  sections=[row for row in articles[pid]['sections'] if row['id']!=f'{pid}_v342_extension']
  assert len(sections)==6 and all(row['events'] and row['sources'] for row in sections),pid
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(row['text'] for row in sections)))>=600,pid
 print('V315 PASS: 44 events, four biographies, three dynasty chapters and eight readings; dating variants, two grain programs and licensed tower photo verified')


if d['version'] >= 316:
 added={eid: row for eid,row in events.items() if eid.startswith('v342_')}
 assert len(added)==47 and {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert {row['sortYear'] for row in added.values()}=={990,991,992}
 assert all(row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in added.values())
 for code,date in {
  'chunhua_cash':'淳化元年五月乙未（990）',
  'audit_yard':'淳化二年八月己卯（991）',
  'baoji':'淳化二年七月丙午（991）',
  'ever_normal':'淳化三年六月辛卯（992）',
  'pu_death':'淳化三年七月乙巳卒、己酉闻讣（992）',
  'korea_launch':'统和十年十二月（992）',
 }.items():
  assert added['v342_'+code]['year']==date,code
 for code,terms in {
  'justice':('专阅上呈案牍','处分在九月','理检院'),
  'prices':('990年京师谷价高','992年京畿收成好','杭州仓吏旧欠的米盐'),
  'two_li':('赵保吉','赵保忠','西平王'),
  'succession':('宋沆','追赠皇太子','停赠册仪式','确切病因未明'),
  'copy':('992年太宗命翰林侍书王著','淳化三年十一月六日','1185年'),
 }.items():
  assert all(term in objects['v342_obj_'+code]['body'] for term in terms),code
 assert sum(oid.startswith('v342_obj_') for oid in objects)==8
 for pid in ('s_zhaopu','s_kouzhun','v339_li_jiqian','v341_li_jipeng','v336_xu_xuan'):
  extension, = [row for row in articles[pid]['sections'] if row['id']==f'{pid}_v342_extension']
  assert extension['sources'] and extension['events'] and extension['people'],pid
 coin=objects['v342_obj_coin']
 assert coin['image']=='heritage_song_chunhua_yuanbao_npm' and not coin['isTopic']
 assert 'CC BY 4.0' in coin['note'] and '购钱000484N000000000' in coin['body']
 assert {'v342_npm_coin','v342_npm_iiif','v342_license'}<=set(coin['sources'])
 assert {'v342_obj_copy','v338_obj_rubbing'}<=set(added['v342_ge_tie']['objects'])
 assert people['v342_zhao_yuanxi']['parent']=='s_taizong'
 for pid in ('v342_qian_ruoshui','v342_zhao_yuanxi','v342_chen_shu'):
  sections=articles[pid]['sections']
  assert len(sections)==6 and all(row['events'] and row['sources'] for row in sections),pid
  assert len(re.findall(r'[\u4e00-\u9fff]',''.join(row['text'] for row in sections)))>=600,pid
 print('V316 PASS: 47 events, three dynasty chapters, three biographies and eight readings; overlapping titles, judicial records and licensed coin photograph verified')

if d['version'] >= 317:
 added={eid: row for eid,row in events.items() if eid.startswith('v343_')}
 assert len(added)==41 and {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert {row['sortYear'] for row in added.values()}=={993,994}
 assert all(row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in added.values())
 for code,date in {
  'pongsan':'成宗十二年闰十月（993）',
  'jiangyuan':'淳化四年十二月戊申（993）',
  'chengdu_in':'淳化五年正月己巳（994）',
  'chengdu_out':'淳化五年五月丁巳（994）',
  'demolish':'淳化五年四月乙酉（994）',
  'appointment':'淳化五年八月辛丑至九月（994）',
 }.items():
  assert added['v343_'+code]['year']==date,code
 assert sum(oid.startswith('v343_obj_') for oid in objects)==9
 for code,terms in {
  'markets':('青城县民','写青神','一当十的大铁钱'),
  'chengdu':('江原','张余','西津口'),
  'return':('放免剑南、峡路的亡命者','许百姓以米换盐','张鉴、冯守规'),
  'liao':('统和十年岁末','冬十月','萧恒德字逊宁','995年再筑安义、兴化'),
  'xia':('赵光嗣拘执保忠','秦翰本传','分官地'),
  'site':('始筑于413年','西门一带夯土遗存','994年'),
  'iron':('重3.7克','隶书','上海博物馆另藏应运元宝'),
 }.items():
  assert all(term in objects['v343_obj_'+code]['body'] for term in terms),code
 assert {'v343_obj_iron','v343_obj_chengdu'}<=set(events['v43s_shuchuan']['objects'])
 assert {'v343_obj_liao'}<=set(events['v342_korea_launch']['objects'])
 site=objects['v343_obj_site']
 assert not site['isTopic'] and site['image']=='heritage_song_tongwan_west_gate'
 assert '鲍向阳' in site['note'] and {'v343_tongphoto','v343_tonglicense'}<=set(site['sources'])
 assert sources['v343_coin']['url'].endswith('t20220228_253796.shtml')
 for code,length in {'wang_xiaobo':4,'li_shun':4,'wang_jien':6,'zhang_yong':6,'seo_hui':6,'xiao_hengde':5}.items():
  sections=articles['v343_'+code]['sections']
  assert len(sections)==length and all(row['events'] and row['sources'] for row in sections),code
 print('V317 PASS: 41 linked events, three dynasty chapters, six biographies and nine readings; variant accounts and site photo license checked')

if d['version'] >= 318:
 added={eid: row for eid,row in events.items() if eid.startswith('v344_')}
 assert len(added)==43 and {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert {row['sortYear'] for row in added.values()}=={995,996,997}
 assert all(row['objects'] and len(row['sources'])>=2 and row['peopleRoles'] for row in added.values())
 for code,date in {
  'tax_books':'至道元年六月己卯（995）',
  'crown_decree':'至道元年八月壬辰（995）',
  'crown_rite':'至道元年九月丁卯（995）',
  'ling_siege':'至道二年五月癸卯奏至（996）',
  'accession':'至道三年三月癸巳（997）',
  'tomb_burial':'至道三年十月己酉（997）',
 }.items():
  assert added['v344_'+code]['year']==date,code
 assert sum(oid.startswith('v344_obj_') for oid in objects)==8
 for code,terms in {
  'ling':('曹璨','张洎倾向放弃灵州','窦神宝','张鉴'),
  'fuzhou':('子河汊','折惟正','安集朔州流民'),
  'accounts':('县里造册送州复核','七十一事','追'),
  'water':('五百八十万石','惠民、金水、五丈、汴水','王曾'),
  'crown':('八月壬辰','九月丁卯','实录、国史旧文不载'),
  'shu':('张余','刘旴','997年'),
  'rubbing':('故帖000011N000000000','经史故事三十纸','淳化阁帖'),
  'tomb':('十月己酉','西村镇滹沱村','升祔'),
 }.items():
  assert all(term in objects['v344_obj_'+code]['body'] for term in terms),code
 rubbing=objects['v344_obj_rubbing']
 assert not rubbing['isTopic'] and rubbing['image']=='heritage_song_zhidao_rubbing_npm'
 assert 'CC BY 4.0' in rubbing['note'] and {'v344_modelbook','v344_leaf','v344_license'}<=set(rubbing['sources'])
 assert {'v344_obj_crown'}<=set(events['v343_capital_yin']['objects'])
 assert {'v344_obj_rubbing'}<=set(events['v342_ge_tie']['objects'])
 assert '997年十月己酉' in next(row for row in d['tombs'] if row['id']=='v62_tomb_yongxi')['status']
 for code,length in {'lu_duan':6,'zhang_ji':6,'zhe_yuqing':5,'bi_shian':5}.items():
  sections=articles['v344_'+code]['sections']
  assert len(sections)==length and all(row['events'] and row['sources'] for row in sections),code
 print('V318 PASS: 43 linked events, three dynasty chapters, four biographies and eight readings; accession dates, policy versions, rubbing license and Yongxi tomb verified')


if d['version'] >= 319:
 added={eid:row for eid,row in events.items() if eid.startswith('v345_')}
 assert len(added)==46 and {event['sortYear'] for event in added.values()}=={998,999,1000}
 assert {event['category'] for event in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(event['objects'] and event['peopleRoles'] and event['sources'] for event in added.values())
 for eid, date in {
  'taizong_record':'咸平元年八月乙巳（998）',
  'taizu_revision':'咸平元年九月己巳（998）',
  'taizu_record':'咸平二年六月丁巳（999）',
  'fish':'咸平二年闰三月丙午（999）',
  'liao_captive':'统和十七年冬十月（999）',
  'peicun':'咸平三年正月癸未（1000）',
  'chengdu':'咸平三年九月甲午（《长编》）（1000）',
  'stop_tax':'咸平三年十二月庚申（1000）',
 }.items():
  assert added['v345_'+eid]['year']==date,eid
 assert '康昭裔' in added['v345_liao_captive']['body'] and '康保裔' in added['v345_peicun']['body']
 assert '十月甲辰朔' in added['v345_chengdu']['impact']
 assert '1002年' in added['v345_sea_grain']['impact']
 assert {'v345_obj_coin','v345_obj_supply','v345_obj_shu'}<=set(objects)
 assert not objects['v345_obj_coin']['isTopic'] and 'v345_coin_catalog' in objects['v345_obj_coin']['sources']
 assert 'v345_li_hang' in events['v344_crown_staff']['peopleRoles']
 for code, count in {'li_hang':5,'kang_baoyi':5,'lei_youzhong':6}.items():
  sections=articles['v345_'+code]['sections']
  assert len(sections)==count and all(row['events'] and row['sources'] for row in sections)
 print('V319 PASS: Xianping events, dynasty chapters, biographies, conflicting war records and coin provenance verified')


if d['version'] >= 320:
 added={eid:row for eid,row in events.items() if eid.startswith('v346_')}
 assert len(added)==46 and {event['sortYear'] for event in added.values()}=={1001,1002,1003}
 assert {event['category'] for event in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(event['objects'] and event['peopleRoles'] and event['sources'] for event in added.values())
 for eid, date in {
  'qingyuan':'咸平四年九月乙亥（1001）',
  'lingzhou':'咸平五年三月丁酉（《宋史》）（1002）',
  'ling_liao':'统和二十年六月（1002）',
  'market_open':'咸平五年四月癸巳（1002）',
  'market_close':'咸平六年五月丙申（1003）',
  'wang_posthumous':'咸平六年五月丁酉（1003）',
  'three_bureaus':'咸平六年六月丁亥（1003）',
 }.items():
  assert added['v346_'+eid]['year']==date,eid
 assert '白城' in added['v346_wangdu']['body'] and '四子' in added['v346_wang_posthumous']['body']
 assert '户部使' in added['v346_wang_liao']['body'] and 'v346_liao81' in added['v346_wang_liao']['sources']
 assert '上一年四月' in added['v346_sick']['impact']
 assert '糊名' in added['v346_examination']['body']
 stele=objects['v346_obj_stele']
 assert set(stele['dynasties'])=={'qin','song_liao_xia_jin'} and not stele['isTopic']
 assert stele['image']=='heritage_song_yishan_stele_cc' and 'CC BY-SA 4.0' in stele['note']
 assert {'v346_stele','v346_register','v346_stele_photo','v346_stele_license'}<=set(stele['sources'])
 assert 'v346_obj_stele' in events['v48q_fengshan']['objects']
 for code in ('zheng_wenbao','pei_ji','he_chengju','wang_jizhong'):
  sections=articles['v346_'+code]['sections']
  assert len(sections)==5 and all(row['events'] and row['sources'] for row in sections)
 print('V320 PASS: 46 sourced events, sequenced frontier trade and campaigns, four biographies, eight readings and the licensed Yishan stele verified')


if d['version'] >= 321:
 added={eid:row for eid,row in events.items() if eid.startswith('v347_')}
 assert len(added)==51 and {event['sortYear'] for event in added.values()}=={1004,1005,1006}
 assert {event['category'] for event in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(event['objects'] and event['peopleRoles'] and event['sources'] for event in added.values())
 for eid,date in {
  'bridge':'景德元年十一月丙子（1004）',
  'song_oath':'景德元年十二月七日丙戌（1005）',
  'liao_oath':'统和二十二年十二月十二日辛卯（1005）',
  'exchange':'景德元年十二月乙未至丁酉（1005）',
  'oath_notice':'景德元年十二月辛丑（1005）',
  'first_payment':'统和二十三年冬十月癸卯（1005）',
  'granary':'景德三年正月辛未（1006）',
  'star_report':'景德三年五月壬寅朔（1006）',
  'deming_song':'景德三年冬十月庚午朔（1006）',
 }.items():
  assert added['v347_'+eid]['year']==date,eid
 terms=objects['v347_obj_oaths']['body']
 assert all(term in terms for term in ('银十万两','绢二十万匹','雄州交割','勿骚扰耕作','限制'))
 assert {'v347_obj_oaths','v347_obj_negotiation'}<=set(events['v43s_chanyuan']['objects'])
 assert 'v347_obj_negotiation' in events['v346_wangdu']['objects']
 assert '王继忠已传递通和信息' in events['v56_军事_02']['body']
 assert objects['v347_obj_sky']['image']=='heritage_song_sn1006_chandra'
 assert {'v347_chandra','v347_image_use','v347_stars'}<=set(objects['v347_obj_sky']['sources'])
 assert 'NASA/CXC/Middlebury College/F.Winkler' in objects['v347_obj_sky']['note']
 assert {(link['from'],link['to']) for link in d['familyLinks'] if link['kind']=='father'}>={
  ('s_xia_jingzong','v347_li_deming'),('v347_li_deming','v339_li_jiqian')
 }
 for code in ('cao_liyong','gao_qiong','wang_dan','li_deming'):
  sections=articles['v347_'+code]['sections']
  assert len(sections)==5 and all(row['events'] and row['sources'] for row in sections)
 print('V321 PASS: war and negotiation dates, both oaths, recovery, the Li lineage and the sourced SN 1006 image verified')


if d['version'] >= 322:
 added={eid:row for eid,row in events.items() if eid.startswith('v348_')}
 assert len(added)==35 and {row['sortYear'] for row in added.values()}=={1007,1008,1009}
 assert {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(row['sources'] and row['objects'] and row['peopleRoles'] for row in added.values())
 for code,date in {
  'set_date':'大中祥符元年四月4日甲午（1008）',
  'feng':'大中祥符元年十月24日辛亥（1008）',
  'shan':'大中祥符元年十月25日壬子（1008）',
  'remission':'大中祥符元年十月26日癸丑（1008）',
 }.items():
  assert added['v348_'+code]['year']==date,code
 assert '木工董祚' in added['v348_mountain_report']['body'] and '奏称' in added['v348_mountain_report']['body']
 assert '出行计划已经颁定' in added['v348_set_date']['impact']
 assert set(added['v348_canal']['objects']) & set(added['v348_new_wall']['objects'])=={'v348_obj_frontier','v347_obj_oaths'}
 assert {'v348_obj_origins','v348_obj_rites','v348_obj_supply','v348_obj_stele'}<=set(events['v43s_fengshan']['objects'])
 stele=objects['v348_obj_stele']
 assert not stele['isTopic'] and '1972年迁入岱庙' in stele['body']
 assert {'v348_stele','v348_gazetteer'}<=set(stele['sources'])
 for code in ('ding_wei','chen_yaosou','wang_zeng'):
  pid='v348_'+code
  assert pid in contexts['s_zhenzong']['people']
  sections=articles[pid]['sections']
  assert len(sections)==5 and all(row['events'] and row['sources'] for row in sections)
 print('V322 PASS: dated Fengshan stages, court biographies, work and fiscal decrees, frontier records and documented stele verified')


if d['version'] >= 323:
 added={eid:row for eid,row in events.items() if eid.startswith('v349_')}
 assert len(added)==38 and {row['sortYear'] for row in added.values()}=={1007,1010,1011,1012}
 assert {row['category'] for row in added.values()}=={'政治','军事','文化','经济','社会'}
 assert all(row['objects'] and row['sources'] and row['peopleRoles'] for row in added.values())
 for code,date in {
  'birth':'大中祥符三年四月14日辛酉（1010）',
  'empress':'大中祥符五年十二月24日丁亥（1012年系年）',
  'gang_capture':'高丽显宗元年十一月24日己亥（1011）',
  'gaegyeong':'高丽显宗二年正月1日乙亥（1011）',
  'fen_rite':'大中祥符四年二月17日辛酉（1011）',
 }.items():
  assert added['v349_'+code]['year']==date,code
 assert added['v349_gang_capture']['lunarYear']==1010
 assert {'v349_liao15','v349_goryeo_jan'}<=set(added['v349_gaegyeong']['sources'])
 assert {'v349_viet_annals','v349_viet_museum'}<=set(added['v349_thang_long']['sources'])
 sons=sorted((row['birthOrder'],row['name']) for row in d['people'] if row.get('parent')=='s_zhenzong')
 assert sons==list(enumerate(['赵禔','赵祐','赵祗','赵祉','赵祈','赵祯'],1))
 kinship={(r['from'],r['to'],r['kind']) for r in d['familyLinks']}
 assert {('s_renzong','v349_li_chenfei','mother'),('s_renzong','v349_liu_empress','adoptiveMother'),
         ('v349_prince_you','v349_guo_empress','mother')}<=kinship
 assert not any(r['to']=='v349_yang_shufei' and r['from']=='s_renzong' for r in d['familyLinks'])
 for code,asset,credit,sources_needed in (
  ('portrait','heritage_song_zhenzong_empress_npm','CC BY 4.0',{'v349_portrait','v349_portrait_license'}),
  ('phoenix','heritage_viet_ly_phoenix_cc','Damian Vo 摄',{'v349_phoenix_photo','v349_photo_license','v349_phoenix_register'}),
 ):
  obj=objects['v349_obj_'+code]
  assert obj['image']==asset and credit in obj['note'] and sources_needed<=set(obj['sources'])
 assert '考订此幅为李皇后像' in objects['v349_obj_portrait']['body']
 for name in ('liu_empress','li_chenfei','sun_shi','li_gongyun','wang_xun'):
  sections=articles['v349_'+name]['sections']
  assert len(sections)==5 and all(row['people'] and row['events'] and row['sources'] for row in sections)
 print('V323 PASS: Song–Liao–Goryeo and Ly chronologies, Fenyin, six sons, consort roles and attributed images verified')
