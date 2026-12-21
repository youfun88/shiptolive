#!/usr/bin/env python3
"""Preview of the redesigned home page (spec ShiptoLive_Website_Redesign_AI_Spec.md, 2026-12-21, P0 S01-S10).

Writes /new/index.html (zh) and /en/new/index.html (en). Standalone on purpose: its own header, footer and CSS
(scripts/new-home/home.css, inlined), so the shared v2 build and every other page stay untouched.
Preview only: noindex, nofollow; not in sitemap.xml or llms.txt; not linked from any other page.
Run from the repo root: python3 scripts/new-home/build.py .
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
BASE = 'https://www.shiptolive.com'
IMG = '/assets/v2/img'
W = IMG + '/work'
CAL = 'https://calendly.com/yufansapp/20min'
LINE_URL = 'https://line.me/R/ti/p/@shiptolive'
FB_URL = 'https://www.facebook.com/profile.php?id=61596770232687'
IG_URL = 'https://www.instagram.com/shiptolive_tw/'
LI_URL = 'https://www.linkedin.com/company/shiptolive/'

MARK = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="20" y="16" width="38" height="12" rx="6" fill="currentColor"/><rect x="6" y="36" width="31" height="12" rx="6" fill="currentColor"/><circle cx="49" cy="42" r="7.5" fill="#E76229"/></svg>'
CARET = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARR = '<span class="arr" aria-hidden="true">→</span>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M7.5 12.3l3 3 6-6.3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LINE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3C6.5 3 2 6.6 2 11.1c0 4 3.6 7.4 8.4 8 .3.1.8.2.9.5.1.3.1.7 0 1l-.1.9c0 .3-.2 1 .9.5s5.9-3.5 8-6c1.5-1.6 2.2-3.2 2.2-4.9C22 6.6 17.5 3 12 3zM8.3 13.4H6.3c-.3 0-.5-.2-.5-.5V9c0-.3.2-.5.5-.5s.5.2.5.5v3.4h1.5c.3 0 .5.2.5.5s-.2.5-.5.5zm2.1-.5c0 .3-.2.5-.5.5s-.5-.2-.5-.5V9c0-.3.2-.5.5-.5s.5.2.5.5v3.9zm4.8 0c0 .2-.1.4-.3.5h-.2c-.2 0-.3-.1-.4-.2l-2-2.7v2.4c0 .3-.2.5-.5.5s-.5-.2-.5-.5V9c0-.2.1-.4.3-.5h.2c.2 0 .3.1.4.2l2 2.7V9c0-.3.2-.5.5-.5s.5.2.5.5v3.9zm3.2-2.5c.3 0 .5.2.5.5s-.2.5-.5.5h-1.5v.9h1.5c.3 0 .5.2.5.5s-.2.5-.5.5h-2c-.3 0-.5-.2-.5-.5V9c0-.3.2-.5.5-.5h2c.3 0 .5.2.5.5s-.2.5-.5.5h-1.5v.9h1.5z"/></svg>'


def ico(d):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'


I_CODE = ico('<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5.5l-3 13"/>')
I_WEB = ico('<rect x="3" y="4.5" width="18" height="15" rx="2"/><path d="M3 9h18M6.5 6.8h.01M9 6.8h.01"/>')
I_LINK = ico('<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8 7.3l2.8 8.4M16 7.3l-2.8 8.4M8.5 6h7"/>')
I_AI = ico('<path d="M12 3.5l1.9 4.6 4.6 1.9-4.6 1.9L12 16.5l-1.9-4.6L5.5 10l4.6-1.9z"/><path d="M18.5 15.5l.8 1.9 1.9.8-1.9.8-.8 1.9-.8-1.9-1.9-.8 1.9-.8z"/>')
I_RD = ico('<path d="M9 3.5h6M10 3.5v5.2L5 18a1.8 1.8 0 0 0 1.6 2.5h10.8A1.8 1.8 0 0 0 19 18l-5-9.3V3.5"/><path d="M7.5 14.5h9"/>')
I_FULL = ico('<path d="M4 7h16M4 12h16M4 17h10"/><circle cx="18.5" cy="17" r="2"/>')
I_TEAM = ico('<circle cx="8" cy="8.5" r="3"/><circle cx="16.5" cy="9.5" r="2.5"/><path d="M2.5 19.5c.6-3.3 2.9-5 5.5-5s4.9 1.7 5.5 5M14 15c.8-.6 1.6-.9 2.5-.9 2.2 0 4 1.5 4.5 4.4"/>')
I_GLOBE = ico('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.3 2.4 3.4 5.2 3.4 8.5s-1.1 6.1-3.4 8.5c-2.3-2.4-3.4-5.2-3.4-8.5S9.7 5.9 12 3.5z"/>')

# Abstract feature visuals for services that have no public screenshot yet (spec 2.3 allows them). No text, no data.
V_CRM = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#F4F6F8"/>
<rect x="28" y="22" width="264" height="140" rx="10" fill="#fff" stroke="#E1E6EB"/>
<rect x="28" y="22" width="64" height="140" rx="10" fill="#131C26"/><rect x="82" y="22" width="10" height="140" fill="#131C26"/>
<rect x="40" y="38" width="38" height="6" rx="3" fill="#E76229"/><rect x="40" y="56" width="32" height="5" rx="2.5" fill="#53606D"/><rect x="40" y="70" width="36" height="5" rx="2.5" fill="#53606D"/><rect x="40" y="84" width="28" height="5" rx="2.5" fill="#53606D"/>
<rect x="106" y="36" width="80" height="8" rx="4" fill="#192630"/><rect x="232" y="34" width="46" height="14" rx="7" fill="#B84C1D"/>
<g fill="#E1E6EB"><rect x="106" y="62" width="172" height="1"/><rect x="106" y="86" width="172" height="1"/><rect x="106" y="110" width="172" height="1"/><rect x="106" y="134" width="172" height="1"/></g>
<g fill="#C9D2DB"><circle cx="114" cy="74" r="6"/><circle cx="114" cy="98" r="6"/><circle cx="114" cy="122" r="6"/><circle cx="114" cy="146" r="6"/>
<rect x="128" y="71" width="60" height="6" rx="3"/><rect x="128" y="95" width="48" height="6" rx="3"/><rect x="128" y="119" width="66" height="6" rx="3"/><rect x="128" y="143" width="52" height="6" rx="3"/></g>
<g><rect x="222" y="69" width="40" height="11" rx="5.5" fill="#E3F3E8"/><rect x="222" y="93" width="40" height="11" rx="5.5" fill="#FFF1EA"/><rect x="222" y="117" width="40" height="11" rx="5.5" fill="#E3F3E8"/><rect x="222" y="141" width="40" height="11" rx="5.5" fill="#EEF1F4"/></g></svg>'''
V_INT = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#F4F6F8"/>
<g fill="none" stroke="#C9D2DB" stroke-width="2"><path d="M86 46 C130 46 128 90 160 90"/><path d="M86 90 H160"/><path d="M86 134 C130 134 128 90 160 90"/><path d="M160 90 C192 90 190 52 234 52"/><path d="M160 90 C192 90 190 128 234 128"/></g>
<g fill="#E76229"><circle cx="118" cy="56" r="3"/><circle cx="124" cy="90" r="3"/><circle cx="200" cy="66" r="3"/></g>
<g fill="#fff" stroke="#E1E6EB"><rect x="30" y="30" width="56" height="32" rx="8"/><rect x="30" y="74" width="56" height="32" rx="8"/><rect x="30" y="118" width="56" height="32" rx="8"/><rect x="234" y="36" width="58" height="32" rx="8"/><rect x="234" y="112" width="58" height="32" rx="8"/></g>
<g fill="#9AA7B4"><rect x="40" y="43" width="30" height="6" rx="3"/><rect x="40" y="87" width="36" height="6" rx="3"/><rect x="40" y="131" width="26" height="6" rx="3"/><rect x="244" y="49" width="36" height="6" rx="3"/><rect x="244" y="125" width="30" height="6" rx="3"/></g>
<circle cx="160" cy="90" r="26" fill="#131C26"/><path d="M150 84h20M150 90h20M150 96h12" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><circle cx="172" cy="96" r="3.5" fill="#E76229"/></svg>'''
V_AI = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#F4F6F8"/>
<g fill="none" stroke="#C9D2DB" stroke-width="2"><path d="M74 44 C120 44 120 90 150 90"/><path d="M74 90 H150"/><path d="M74 136 C120 136 120 90 150 90"/><path d="M196 90 H226"/></g>
<circle cx="56" cy="44" r="18" fill="#06C755"/><path d="M48 44h16M48 39h10" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="56" cy="90" r="18" fill="#0866FF"/><path d="M47 94l6-7 5 4 6-6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="56" cy="136" r="18" fill="#C13584"/><rect x="47" y="127" width="18" height="18" rx="5" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="56" cy="136" r="4" fill="none" stroke="#fff" stroke-width="2.2"/>
<rect x="150" y="66" width="46" height="48" rx="12" fill="#131C26"/><path d="M173 77l2.6 6.4 6.4 2.6-6.4 2.6L173 95l-2.6-6.4-6.4-2.6 6.4-2.6z" fill="#E76229"/>
<rect x="226" y="52" width="70" height="76" rx="10" fill="#fff" stroke="#E1E6EB"/>
<g fill="#C9D2DB"><rect x="238" y="66" width="46" height="6" rx="3"/><rect x="238" y="80" width="38" height="6" rx="3"/><rect x="238" y="94" width="44" height="6" rx="3"/></g>
<circle cx="244" cy="113" r="5" fill="#E3F3E8"/><path d="M241.5 113l1.8 1.8 3.4-3.6" fill="none" stroke="#2C7A4B" stroke-width="1.6" stroke-linecap="round"/><rect x="254" y="110" width="28" height="6" rx="3" fill="#E1E6EB"/></svg>'''


def img(src, w, h, alt, cls='', lazy=True, sizes=None, srcset=None, high=False):
    a = [f'src="{src}"', f'width="{w}"', f'height="{h}"', f'alt="{alt}"']
    if srcset:
        a.append(f'srcset="{srcset}"')
    if sizes:
        a.append(f'sizes="{sizes}"')
    if cls:
        a.append(f'class="{cls}"')
    if high:
        a.append('fetchpriority="high"')
    elif lazy:
        a.append('loading="lazy"')
    a.append('decoding="async"')
    return '<img ' + ' '.join(a) + '>'


T = {
 'zh': dict(
  lang='zh-Hant', path='/new/', other='/en/new/', other_lab='EN', other_full='English version', pre='',
  title='夏裕科技 Ship to Live｜客製化軟體開發、企業系統整合、網站建置與 AI SEO',
  desc='夏裕科技是一間具自主研發能力的資訊軟體公司，提供客製化軟體開發、網站與 App 建置、企業系統整合、流程自動化及 AI SEO 服務，協助台灣與國際企業實現數位轉型與商業成長。',
  brand='夏裕科技', brand_sub='SHIP TO LIVE', home_lab='夏裕科技 首頁', skip='跳到主要內容', menu='選單',
  n_svc='服務與解決方案', n_prod='自主研發產品', n_case='成功案例', n_ins='技術觀點', n_about='關於我們', n_contact='聯絡我們',
  p_engine='夏裕 AI 曝光引擎', p_engine_s='AI 搜尋分析與品牌能見度管理平台', p_tally_s='律師與顧問的工時與請款系統', p_tada_s='社群互動的習慣養成 App', p_all='產品總覽',
  kicker='SOFTWARE · DIGITAL SOLUTIONS · AI',
  h1='<span class="nb">以科技驅動</span><span class="nb">企業成長。</span>',
  sub='從客製化軟體、網站建置、企業系統整合，到 AI 應用與數位成長，打造符合企業需求的完整科技解決方案。',
  b_proj='討論您的專案', b_svc='探索服務',
  hv_alt='夏裕科技開發的線上合約簽署系統（電腦版）與 Tally 計時 App（手機版）畫面', hv_note='畫面為示意資料',
  entries=[('軟體與系統開發', '#svc-software', I_CODE), ('網站與數位平台', '#svc-web', I_WEB), ('系統整合與自動化', '#svc-integration', I_LINK), ('AI 應用與搜尋優化', '#svc-ai', I_AI)],
  e_tag='自主研發旗艦產品', e_h2='夏裕 AI 曝光引擎', e_q='當客戶開始問 AI，您的品牌會被推薦嗎？',
  e_desc='掌握品牌在 ChatGPT、Gemini 等 AI 搜尋平台的能見度，了解競爭對手表現，找出網站優化方向。',
  e_feats=['AI 品牌曝光檢測', '競爭同業分析', '網站優化建議', '持續追蹤與成效報告'],
  e_b1='免費 AI 曝光檢測', e_b2='了解 AI 曝光引擎',
  e_alt='夏裕 AI 曝光引擎的每月檢測後台：被點名與被引用次數、各次檢測趨勢與各 AI 助理結果（範例公司，示意資料）', e_note='畫面為示意資料，以「範例公司」呈現',
  s_h2='專為企業打造的科技解決方案', s_lede='從數位平台到企業營運系統，以技術支持每一階段的商業發展。', s_cta='了解服務',
  svcs=[
   ('svc-software', '客製化軟體開發', 'Custom Software Development', '依照企業實際需求，設計及開發管理系統、App 與商業應用軟體。', '企業管理系統・App・會員平台', '/software/'),
   ('svc-web', '網站設計與數位平台', 'Web & Digital Platforms', '建立兼具品牌形象、使用體驗及商業效益的專業網站與數位平台。', '企業網站・多語系網站・會員平台', '/website/'),
   ('svc-crm', '企業系統與 CRM', 'Business Systems & CRM', '整合客戶、業務、內容及內部營運資料，提升企業管理效率。', 'CRM・CMS・營運管理後台', '/crm/'),
   ('svc-integration', '系統整合與流程自動化', 'System Integration & Automation', '串接不同系統與資料來源，減少重複作業及人工處理流程。', 'API 串接・資料整合・工作流程', '/software/#items'),
   ('svc-ai', 'AI 應用與智慧客服', 'AI Solutions & Intelligent Support', '將 AI 技術導入企業日常營運、客戶服務及資料處理。', 'LINE AI 客服・社群客服・AI 工作流程', '/line-ai/'),
   ('svc-seo', 'AI SEO 與數位成長', 'AI SEO & Digital Growth', '提升品牌在搜尋引擎與 AI 搜尋平台中的能見度，創造更多商業機會。', 'SEO・GEO・AEO・品牌曝光', '/seo-aeo-geo/'),
  ],
  v_alts=['Tadapop App 營運後台：用戶、挑戰、回報與閃退狀況', 'Azure Waves Realty 網站首頁，由夏裕科技設計建置', None, None, None, 'AI 曝光引擎的聲量占比趨勢圖，範例公司與匿名同業比較（示意資料）'],
  demo='示意資料',
  p_h2='我們不只開發軟體，也打造自己的產品。', p_lede='從產品構想、系統架構、介面設計到正式上線，我們將技術轉化為實際運作的數位產品。',
  p_flag='旗艦產品', p_cta='探索產品', p_all_cta='查看所有產品',
  prods=[
   ('夏裕 AI 曝光引擎', 'AI 搜尋分析與品牌能見度管理平台', '/ai-visibility-engine/', '夏裕 AI 曝光引擎後台畫面：每月檢測趨勢與各 AI 助理結果（示意資料）'),
   ('Tally', '專為律師及專業顧問打造的工時與請款系統', 'https://www.tallybillable.com/', 'Tally 官網：給律師與顧問的計時與請款 App'),
   ('Tadapop', '結合社群互動與目標管理的習慣養成 App', 'https://tadapop.app/', 'Tadapop 官網：和朋友一起養成習慣的 App'),
  ],
  w_h2='用技術解決真實的商業問題。', w_lede='探索我們如何將商業需求轉化為網站、系統與數位產品。', w_cta='查看更多作品', w_go='查看網站', w_go_int='了解軟體開發',
  cases=[
   ('客戶專案・網站', 'Jeanify（Jean Riley）', '聖地牙哥房地產經紀人網站，房源、社區介紹與聯絡入口集中在一個品牌網站。', 'https://www.soldbyjean.com/', 'jean', 'Jeanify：聖地牙哥房地產經紀人 Jean Riley 的網站首頁'),
   ('客戶專案・網站', 'SHX 夏裕企業顧問', 'ESG 企業訓練網站，課程與顧問服務清楚分類。', 'https://www.shxtraining.com/', 'shx', 'SHX 夏裕企業顧問：ESG 企業訓練網站首頁'),
   ('內部系統・軟體', '線上合約簽署系統', '線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。', '/software/#work', 'con', '線上合約簽署系統：甲乙雙方簽名與用印畫面（示意資料）'),
  ],
  logos_lab='合作客戶',
  why_h2='<span class="nb">不只是技術供應商，</span><span class="nb">更是企業的長期</span><span class="nb">科技合作夥伴。</span>', why_cta='認識夏裕科技',
  whys=[(I_RD, '自主研發能力', '從系統架構、軟體開發到產品上線，具備自主研發及維護能力。'),
        (I_FULL, '完整技術服務', '從需求分析、介面設計、開發部署到後續維護，提供完整技術支援。'),
        (I_TEAM, '跨領域專業團隊', '結合軟體工程、AI 技術、系統架構、視覺設計及數位行銷。'),
        (I_GLOBE, '國際化服務經驗', '以台北為基地，提供中英文服務，支援台灣及歐美市場的客戶。')],
  pr_h2='從想法到上線，讓每一步更清楚。',
  steps=[('需求分析與專案規劃', 'Discovery & Planning', '了解目標及現有系統，確認專案範圍。'),
         ('系統架構與介面設計', 'Architecture & Design', '規劃功能、資料及使用體驗。'),
         ('軟體開發與系統整合', 'Development & Integration', '分階段開發、驗證與確認進度。'),
         ('系統測試與正式上線', 'Testing & Launch', '完成功能測試、部署及交付。'),
         ('維護支援與持續優化', 'Support & Improvement', '依需求持續改善與擴充。')],
  ins_h2='技術觀點', ins_cta='探索所有文章', ins_hub='/ai-search/',
  arts=[('AI SEO', 'AI SEO 是什麼？兩種意思一次說清楚，以及怎麼開始', '/ai-search/what-is-ai-seo/', 'what-is-ai-seo', '2026-12-05', '2026 年 12 月 5 日', '一個人在筆記型電腦上打字'),
        ('網站設計', '網站設計公司怎麼選？簽約前先看這 7 件事', '/website/web-design-company/', 'web-design-company', '2026-12-11', '2026 年 12 月 11 日', '木桌上的筆電和桌上型螢幕，螢幕上開著網站'),
        ('AI 客服', 'LINE AI 客服的 Q&A 怎麼寫？讓 AI 答對客人的 7 個寫法', '/line-ai/qa-writing/', 'line-ai-qa-writing', '2026-12-19', '2026 年 12 月 19 日', 'LINE AI 客服 Q&A 撰寫文章的封面圖')],
  a_h='有新的科技專案構想？', a_p='無論是網站、App、企業系統或數位轉型，讓我們一起討論最適合您的解決方案。', a_b='預約專案諮詢',
  b_h='想知道 AI 會不會推薦您？', b_p='取得免費 AI 曝光檢測報告，了解品牌目前的曝光狀況及優先改善方向。', b_b='免費 AI 曝光檢測',
  f_company='夏裕科技股份有限公司 Ship to Live', f_lines=['統一編號 90173045', '總部：台北・服務台灣與歐美', '母公司：QY LLC（美國加州聖地牙哥）'],
  motto=['敢想。', '敢作。', '敢創新。'], f_svc='服務與解決方案', f_prod='自主研發產品', f_more='公司', f_contact='聯絡方式',
  f_line='LINE 官方帳號', f_book='預約免費諮詢', f_privacy='隱私權政策', f_lang='English version',
  fab='加 LINE 好友，用 LINE 聯絡我們', preview_note='改版預覽頁',
 ),
 'en': dict(
  lang='en', path='/en/new/', other='/new/', other_lab='中文', other_full='中文版', pre='/en',
  title='Ship to Live | Software Development, Digital Solutions & AI Technology',
  desc='Ship to Live is a Taipei-based software and technology company delivering custom software development, web and mobile solutions, system integration, automation, and AI-powered digital growth services.',
  brand='Ship to Live', brand_sub='夏裕科技 · TAIPEI', home_lab='Ship to Live home', skip='Skip to content', menu='Menu',
  n_svc='Services & Solutions', n_prod='Our Products', n_case='Case Studies', n_ins='Insights', n_about='About', n_contact='Contact Us',
  p_engine='AI Visibility Engine', p_engine_s='AI search analytics & brand visibility platform', p_tally_s='Time tracking & billing for professionals', p_tada_s='Social habit-building app', p_all='All Products',
  kicker='SOFTWARE · DIGITAL SOLUTIONS · AI',
  h1='Technology That Drives Business Forward.',
  sub='From custom software, websites and business system integration to AI solutions and digital growth, we build technology around your business needs.',
  b_proj='Discuss Your Project', b_svc='Explore Our Services',
  hv_alt='Screens built by Ship to Live: an online contract signing system on desktop and the Tally time tracking app on a phone', hv_note='Sample data shown',
  entries=[('Software & Systems', '#svc-software', I_CODE), ('Web & Digital Platforms', '#svc-web', I_WEB), ('Integration & Automation', '#svc-integration', I_LINK), ('AI & Search Optimization', '#svc-ai', I_AI)],
  e_tag='In-house Flagship Product', e_h2='Ship to Live AI Visibility Engine', e_q='When customers ask AI, will they discover your brand?',
  e_desc="Understand your brand's visibility across AI search platforms, compare competitors and identify opportunities to improve your website.",
  e_feats=['Brand Visibility Analysis', 'Competitor Insights', 'Website Recommendations', 'Ongoing Monitoring & Reports'],
  e_b1='Free AI Visibility Check', e_b2='Explore the AI Visibility Engine',
  e_alt='AI Visibility Engine monthly check dashboard: how often AI assistants name and cite the business, the trend across checks and per-assistant results (sample company, sample data, Chinese interface)', e_note='Sample data for a sample company (Chinese interface)',
  s_h2='Technology Solutions Built for Your Business.', s_lede='From digital platforms to business operations systems, technology that supports every stage of growth.', s_cta='Explore Service',
  svcs=[
   ('svc-software', 'Custom Software Development', '', 'Build business applications, mobile apps and management systems tailored to your operations.', 'Business Systems · Apps · Membership Platforms', '/en/software/'),
   ('svc-web', 'Web & Digital Platforms', '', 'Create websites and digital platforms that balance brand identity, usability and business goals.', 'Corporate Websites · Multilingual Sites · Member Platforms', '/en/website/'),
   ('svc-crm', 'Business Systems & CRM', '', 'Connect customer, sales, content and operational information to streamline business management.', 'CRM · CMS · Admin Portals', '/en/crm/'),
   ('svc-integration', 'System Integration & Automation', '', 'Connect systems and data sources to reduce repetitive tasks and manual workflows.', 'APIs · Data Integration · Workflows', '/en/software/#items'),
   ('svc-ai', 'AI Solutions & Intelligent Support', '', 'Bring AI into daily operations, customer support and data processing.', 'LINE AI Support · Social Messaging · AI Workflows', '/en/line-ai/'),
   ('svc-seo', 'AI SEO & Digital Growth', '', 'Improve brand visibility in traditional and AI search to support digital growth.', 'SEO · GEO · AEO · Brand Visibility', '/en/seo-aeo-geo/'),
  ],
  v_alts=['Tadapop Mission Control: the live operations dashboard for the app', 'Azure Waves Realty website, designed and built by Ship to Live', None, None, None, 'AI Visibility Engine share-of-voice trend for a sample company against anonymized competitors (sample data)'],
  demo='Sample data',
  p_h2="We don't just build software. We build our own products.", p_lede='From concept and architecture to interface design and launch, we turn technology into working digital products.',
  p_flag='Flagship', p_cta='Explore Product', p_all_cta='View All Products',
  prods=[
   ('AI Visibility Engine', 'AI Search Analytics & Brand Visibility Platform', '/en/ai-visibility-engine/', 'AI Visibility Engine dashboard: monthly check trend and per-assistant results (sample data)'),
   ('Tally', 'Time Tracking & Billing for Legal and Professional Services', 'https://www.tallybillable.com/', 'Tally website: a billable time and invoicing app for lawyers and consultants'),
   ('Tadapop', 'Social Habit-Building App', 'https://tadapop.app/', 'Tadapop website: a habit app you use with friends'),
  ],
  w_h2='Technology That Solves Real Business Problems.', w_lede='Explore how we turn business needs into websites, systems and digital products.', w_cta='View More Work', w_go='Visit website', w_go_int='About custom software',
  cases=[
   ('Client project · Website', 'Jeanify (Jean Riley)', 'A San Diego real estate website that brings listings, neighborhood guides and contact into one brand site.', 'https://www.soldbyjean.com/', 'jean', 'Jeanify: home page of San Diego Realtor Jean Riley'),
   ('Client project · Website', 'SHX Corporate Consulting', 'An ESG corporate training website with courses and consulting services clearly organized.', 'https://www.shxtraining.com/', 'shx', 'SHX Corporate Consulting: ESG corporate training website home page'),
   ('Internal system · Software', 'Online contract signing', 'Online signatures, company seals and a signing record; the full contract is emailed once both sides sign.', '/en/software/#work', 'con', 'Online contract signing system: both parties sign and apply seals (sample data)'),
  ],
  logos_lab='Clients',
  why_h2='More Than a Technology Provider. Your Long-Term Technology Partner.', why_cta='About Ship to Live',
  whys=[(I_RD, 'In-house Product Development', 'From system architecture and software development to product launch, we develop and maintain our own products.'),
        (I_FULL, 'End-to-End Technology Services', 'From requirements analysis and interface design to development, deployment and ongoing maintenance, we provide complete technical support.'),
        (I_TEAM, 'Cross-disciplinary Expertise', 'We combine software engineering, AI technology, system architecture, visual design and digital marketing.'),
        (I_GLOBE, 'International Service Experience', 'Based in Taipei, we work in Chinese and English and support clients in Taiwan, Europe and North America.')],
  pr_h2='From Idea to Launch, a Clear Process.',
  steps=[('Discovery & Planning', '', 'Understand your goals and current systems, and confirm the project scope.'),
         ('Architecture & Design', '', 'Plan the features, data and user experience.'),
         ('Development & Integration', '', 'Build in stages, verify each one and confirm progress.'),
         ('Testing & Launch', '', 'Complete functional testing, deployment and handover.'),
         ('Support & Improvement', '', 'Keep improving and extending the system as your needs grow.')],
  ins_h2='Technology Insights', ins_cta='Explore Insights', ins_hub='/en/ai-search/',
  arts=[('AI SEO', 'What is AI SEO? The two meanings, and how to get started', '/en/ai-search/what-is-ai-seo/', 'what-is-ai-seo', '2026-12-05', 'Dec 5, 2026', 'A person typing on a laptop'),
        ('Website design', 'How to choose a web design company: 7 things to check before you sign', '/en/website/web-design-company/', 'web-design-company', '2026-12-11', 'Dec 11, 2026', 'A laptop and a desktop monitor on a wooden desk, a website open on the screen'),
        ('AI customer service', 'How do you write Q&A for a LINE AI customer service assistant? 7 rules', '/en/line-ai/qa-writing/', 'line-ai-qa-writing', '2026-12-19', 'Dec 19, 2026', 'Cover image for the article on writing Q&A for LINE AI customer service')],
  a_h='Have a Technology Project in Mind?', a_p="Whether you're planning a website, an app or a new business system, let's discuss the right solution for you.", a_b='Discuss Your Project',
  b_h='Curious Whether AI Can Find Your Brand?', b_p='Get a free AI visibility check and understand your current visibility and next steps.', b_b='Free AI Visibility Check',
  f_company='Ship to Live (夏裕科技股份有限公司)', f_lines=['Taiwan tax ID 90173045', 'Headquartered in Taipei, serving Taiwan, Europe and North America', 'Parent company: QY LLC, San Diego, California'],
  motto=['Dare to think.', 'Dare to build.', 'Dare to innovate.'], f_svc='Services & Solutions', f_prod='Our Products', f_more='Company', f_contact='Contact',
  f_line='LINE Official Account', f_book='Book a free consultation', f_privacy='Privacy policy', f_lang='中文版',
  fab='Add us on LINE to chat', preview_note='Redesign preview',
 ),
}

SVC_VIS = [('tadapop-admin', 640, 400), ('azw', 640, 400), V_CRM, V_INT, V_AI, ('eng-trend-sm', 630, 240)]
LOGOS = [('jeanify', 299, 132, 54, 'Jeanify (Jean Riley, San Diego Realtor)'), ('tiva', 576, 132, 46, '台灣智匯願景協會 TIVA'),
         ('realgifts', 651, 107, 30, 'RealGifts'), ('shx', 353, 132, 44, 'SHX 夏裕企業顧問'),
         ('giftme', 442, 132, 36, 'gift.me'), ('stupid', 350, 132, 46, '笨蛋工作室 Stupid Particle')]


def ext(href):
    return ' target="_blank" rel="noopener"' if href.startswith('http') else ''


def page(lang):
    t = T[lang]
    pre = t['pre']
    url = BASE + t['path']
    contact = f'{pre}/#contact'
    check = f'{pre}/ai-visibility-engine/#check'
    engine = f'{pre}/ai-visibility-engine/'
    about = f'{pre}/about/'
    cases_href = f'{pre}/website/#work'
    products_href = f'{pre}/software/#work'
    zh = lang == 'zh'
    css = (HERE / 'home.css').read_text()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{};>])\s*', r'\1', css).replace(';}', '}')

    # nav pieces
    svc_links = ''.join(f'<a href="{s[5]}">{s[1]}<small>{s[2] if zh else ""}</small></a>' if zh else f'<a href="{s[5]}">{s[1]}</a>' for s in t['svcs'])
    prod_menu = (f'<a class="m-feat" href="{engine}"><img src="{W}/eng2-card.webp" width="640" height="400" alt="" loading="lazy" decoding="async"><span><b>{t["p_engine"]}</b><small>{t["p_engine_s"]}</small></span></a>'
                 f'<a href="https://www.tallybillable.com/" target="_blank" rel="noopener">Tally<small>{t["p_tally_s"]}</small></a>'
                 f'<a href="https://tadapop.app/" target="_blank" rel="noopener">Tadapop<small>{t["p_tada_s"]}</small></a>'
                 f'<a class="m-all" href="{products_href}">{t["p_all"]} {ARR}</a>')
    header = f'''<a class="skip" href="#main">{t['skip']}</a>
<header class="hdr" id="top">
  <div class="wrap">
    <a class="brand" href="{t['path']}" aria-label="{t['home_lab']}">{MARK}<span>{t['brand']}<small>{t['brand_sub']}</small></span></a>
    <nav class="nav" aria-label="{t['menu']}">
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="dd-svc">{t['n_svc']}{CARET}</button><div class="menu menu-svc" id="dd-svc">{svc_links}</div></div>
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="dd-prod">{t['n_prod']}{CARET}</button><div class="menu" id="dd-prod">{prod_menu}</div></div>
      <a href="{cases_href}">{t['n_case']}</a>
      <a href="{t['ins_hub']}">{t['n_ins']}</a>
      <a href="{about}">{t['n_about']}</a>
      <a class="lang" href="{t['other']}" lang="{'en' if zh else 'zh-Hant'}" hreflang="{'en' if zh else 'zh-Hant'}" aria-label="{t['other_full']}">{t['other_lab']}</a>
      <a class="btn btn-primary" href="{contact}">{t['n_contact']}</a>
    </nav>
    <a class="m-lang" href="{t['other']}" lang="{'en' if zh else 'zh-Hant'}" hreflang="{'en' if zh else 'zh-Hant'}" aria-label="{t['other_full']}">{t['other_lab']}</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="{t['menu']}"><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav" hidden>
  <div class="grp"><button type="button" aria-expanded="false" aria-controls="m-svc">{t['n_svc']}{CARET}</button><div class="sub" id="m-svc" hidden>{svc_links}</div></div>
  <div class="grp"><button type="button" aria-expanded="false" aria-controls="m-prod">{t['n_prod']}{CARET}</button><div class="sub" id="m-prod" hidden><a class="feat" href="{engine}">{t['p_engine']}<small>{t['p_engine_s']}</small></a><a href="https://www.tallybillable.com/" target="_blank" rel="noopener">Tally<small>{t['p_tally_s']}</small></a><a href="https://tadapop.app/" target="_blank" rel="noopener">Tadapop<small>{t['p_tada_s']}</small></a><a href="{products_href}">{t['p_all']}</a></div></div>
  <a class="row" href="{cases_href}">{t['n_case']}</a>
  <a class="row" href="{t['ins_hub']}">{t['n_ins']}</a>
  <a class="row" href="{about}">{t['n_about']}</a>
  <a class="row" href="{LINE_URL}" target="_blank" rel="noopener">{t['f_line']} @shiptolive</a>
  <div class="m-cta"><a class="btn btn-primary" href="{contact}">{t['n_contact']}</a><a class="btn btn-ghost" href="{check}">{t['e_b1']}</a></div>
</div>'''

    # S01
    entries = ''.join(f'<a class="entry" href="{h}"><span class="ic">{i}</span><span>{n}</span><span class="arr" aria-hidden="true">→</span></a>' for n, h, i in t['entries'])
    s01 = f'''<section class="hero dark" aria-labelledby="h1">
  <div class="wrap">
    <div class="hero-g">
      <div>
        <p class="kicker">{t['kicker']}</p>
        <h1 id="h1">{t['h1']}</h1>
        <p class="sub">{t['sub']}</p>
        <div class="btns"><a class="btn btn-primary" href="{contact}">{t['b_proj']} {ARR}</a><a class="btn btn-ghost" href="#services" data-focus="services-h">{t['b_svc']}</a></div>
      </div>
      <figure class="hv" style="margin:0">
        <div class="frame"><div class="bar" aria-hidden="true"><i></i><i></i><i></i><span>admin.shiptolive.com</span></div>{img(W + '/con-desktop.webp', 1200, 750, t['hv_alt'], lazy=False, high=True, srcset=W + '/con-card.webp 640w, ' + W + '/con-desktop.webp 1200w', sizes='(max-width: 1023px) 88vw, 620px')}</div>
        <div class="phone">{img(W + '/tally-phone.webp', 480, 1069, '', lazy=False, sizes='(max-width: 767px) 27vw, 180px')}</div>
        <figcaption class="demo-tag">{t['hv_note']}</figcaption>
      </figure>
    </div>
    <nav class="entries" aria-label="{t['n_svc']}">{entries}</nav>
  </div>
</section>'''

    # S02
    feats = ''.join(f'<li>{CHECK}<span>{f}</span></li>' for f in t['e_feats'])
    s02 = f'''<section class="sec muted" id="ai-engine" aria-labelledby="eng-h">
  <div class="wrap eng">
    <div class="rv">
      <span class="tag-f">{t['e_tag']}</span>
      <h2 class="h2" id="eng-h">{t['e_h2']}</h2>
      <p class="q">{t['e_q']}</p>
      <p class="desc">{t['e_desc']}</p>
      <ul class="feats">{feats}</ul>
      <div class="btns"><a class="btn btn-primary" href="{check}">{t['e_b1']} {ARR}</a><a class="btn btn-ghost" href="{engine}">{t['e_b2']}</a></div>
    </div>
    <figure class="rv">
      <div class="frame"><div class="bar" aria-hidden="true"><i></i><i></i><i></i><span>admin.shiptolive.com</span></div>{img(W + '/eng2-desktop.webp', 1200, 750, t['e_alt'], srcset=W + '/eng2-card.webp 640w, ' + W + '/eng2-desktop.webp 1200w', sizes='(max-width: 1023px) 92vw, 680px')}</div>
      <figcaption class="demo-tag">{t['e_note']}</figcaption>
    </figure>
  </div>
</section>'''

    # S03
    cards = []
    for (sid, name, en, d, pts, href), vis, alt in zip(t['svcs'], SVC_VIS, t['v_alts']):
        if isinstance(vis, tuple):
            f, w, h = vis
            tag = f'<span class="demo-tag">{t["demo"]}</span>' if f.startswith('eng') else ''
            v = img(f'{W}/{f}' + ('-card.webp' if not f.endswith('-sm') else '.webp'), w, h, alt, sizes='(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px') + tag
        else:
            v = vis
        en_line = f'<p class="en" lang="en">{en}</p>' if en else ''
        cards.append(f'<li id="{sid}"><article class="svc"><div class="vis">{v}</div><div class="body"><h3>{name}</h3>{en_line}<p class="d">{d}</p><p class="pts">{pts}</p>'
                     f'<a class="tlink" href="{href}" aria-label="{t["s_cta"]}：{name}">{t["s_cta"]} {ARR}</a></div></article></li>' if zh else
                     f'<li id="{sid}"><article class="svc"><div class="vis">{v}</div><div class="body"><h3>{name}</h3><p class="d">{d}</p><p class="pts">{pts}</p>'
                     f'<a class="tlink" href="{href}" aria-label="{t["s_cta"]}: {name}">{t["s_cta"]} {ARR}</a></div></article></li>')
    s03 = f'''<section class="sec" id="services" aria-labelledby="services-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="services-h" tabindex="-1">{t['s_h2']}</h2><p class="lede">{t['s_lede']}</p></div>
    <ul class="svc-grid">{''.join(cards)}</ul>
  </div>
</section>'''

    # S04
    pv = [f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{W}/eng2-card.webp"><img src="{W}/eng-anim.webp" width="960" height="600" alt="{t["prods"][0][3]}" loading="lazy" decoding="async"></picture><span class="demo-tag">{t["demo"]}</span>',
          img(W + '/tally-card.webp', 640, 400, t['prods'][1][3], sizes='(max-width: 767px) 92vw, 400px'),
          img(W + '/tadapop-card.webp', 640, 400, t['prods'][2][3], sizes='(max-width: 767px) 92vw, 400px')]
    # Tally and Tadapop logos are wordmarks that already spell the name, so the logo is the heading (alt = name).
    pmark = [f'<span class="mk">{MARK}</span>', ('tally', 338), ('tadapop', 576)]
    prods = ''
    for i, ((n, d, href, _), v, mk) in enumerate(zip(t['prods'], pv, pmark)):
        flag = f'<span class="flag">{t["p_flag"]}</span>' if i == 0 else ''
        sep = '：' if zh else ': '
        nm = f'{mk}<h3>{n}</h3>' if i == 0 else f'<h3 class="logo-h"><img src="{IMG}/clients/{mk[0]}.webp" width="{mk[1]}" height="132" alt="{n}" loading="lazy" decoding="async"></h3>'
        prods += (f'<li><article class="prod{" feat" if i == 0 else ""}"><div class="vis">{v}</div><div class="body"><div class="nm">{nm}{flag}</div><p>{d}</p>'
                  f'<a class="tlink" href="{href}"{ext(href)} aria-label="{t["p_cta"]}{sep}{n}">{t["p_cta"]} {ARR}</a></div></article></li>')
    s04 = f'''<section class="sec muted" id="products" aria-labelledby="prod-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="prod-h">{t['p_h2']}</h2><p class="lede">{t['p_lede']}</p></div>
    <ul class="prod-grid">{prods}</ul>
    <div class="sec-foot"><a class="btn btn-ghost" href="{products_href}">{t['p_all_cta']} {ARR}</a></div>
  </div>
</section>'''

    # S05
    cs = ''
    for i, (cat, n, d, href, key, alt) in enumerate(t['cases']):
        go = t['w_go_int'] if key == 'con' else t['w_go']
        tag = f'<span class="demo-tag">{t["demo"]}</span>' if key == 'con' else ''
        src = f'{W}/{key}-desktop.webp' if i == 0 else f'{W}/{key}-card.webp'
        wh = (1200, 750) if i == 0 else (640, 400)
        srcset = f"{W}/{key}-card.webp 640w, {W}/{key}-desktop.webp 1200w"
        if key == 'con':  # the hero already shows the full contract screen; the case card uses the close-up crop
            src, wh, srcset = f'{W}/con-mobile.webp', (720, 450), None
        cs += (f'<li><a class="case" href="{href}"{ext(href)}><div class="vis">{img(src, *wh, alt, srcset=srcset, sizes="(max-width: 767px) 92vw, 640px" if srcset else None)}{tag}</div>'
               f'<div class="body"><span class="cat">{cat}</span><h3>{n}</h3><p>{d}</p><span class="go">{go} {ARR}</span></div></a></li>')
    logos = ''.join(f'<li><img src="{IMG}/clients/{k}.webp" width="{w}" height="{h}" style="--h:{hh}px" alt="{a}" loading="lazy" decoding="async"></li>' for k, w, h, hh, a in LOGOS)
    s05 = f'''<section class="sec" id="work" aria-labelledby="work-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="work-h">{t['w_h2']}</h2><p class="lede">{t['w_lede']}</p></div>
    <ul class="work-grid">{cs}</ul>
    <div class="sec-foot"><a class="btn btn-ghost" href="{cases_href}">{t['w_cta']} {ARR}</a></div>
    <div class="logos"><p id="logos-h">{t['logos_lab']}</p><ul aria-labelledby="logos-h">{logos}</ul></div>
  </div>
</section>'''

    # S06
    whys = ''.join(f'<li class="rv"><span class="ic">{i}</span><h3>{h}</h3><p>{p}</p></li>' for i, h, p in t['whys'])
    s06 = f'''<section class="sec muted" id="why-us" aria-labelledby="why-h">
  <div class="wrap why">
    <div class="rv"><h2 class="h2" id="why-h">{t['why_h2']}</h2><div class="btns"><a class="btn btn-ghost" href="{about}">{t['why_cta']} {ARR}</a></div></div>
    <ul class="why-list">{whys}</ul>
  </div>
</section>'''

    # S07
    steps = ''.join(f'<li><h3>{h}{f"<span class=en lang=en>{en}</span>" if en else ""}</h3><p>{p}</p></li>' for h, en, p in t['steps'])
    s07 = f'''<section class="sec" id="process" aria-labelledby="proc-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="proc-h">{t['pr_h2']}</h2></div>
    <ol class="steps rv">{steps}</ol>
  </div>
</section>'''

    # S08
    arts = ''.join(f'<li><a class="art" href="{href}"><img src="{IMG}/ai-search/{k}-sm.webp" srcset="{IMG}/ai-search/{k}-sm.webp 800w, {IMG}/ai-search/{k}.webp 1600w" sizes="(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px" width="800" height="420" alt="{alt}" loading="lazy" decoding="async">'
                   f'<div class="body"><p class="meta"><b>{cat}</b><time datetime="{iso}">{dt}</time></p><h3>{h}</h3></div></a></li>'
                   for cat, h, href, k, iso, dt, alt in t['arts'])
    s08 = f'''<section class="sec muted" id="insights" aria-labelledby="ins-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="ins-h">{t['ins_h2']}</h2></div>
    <ul class="ins-grid">{arts}</ul>
    <div class="sec-foot"><a class="btn btn-ghost" href="{t['ins_hub']}">{t['ins_cta']} {ARR}</a></div>
  </div>
</section>'''

    # S09
    s09 = f'''<section class="sec" id="contact-options" aria-label="{t['n_contact']}">
  <div class="wrap dual">
    <div class="cta-b cta-a rv"><h2>{t['a_h']}</h2><p>{t['a_p']}</p><a class="btn btn-primary" href="{contact}">{t['a_b']} {ARR}</a></div>
    <div class="cta-b cta-ai rv"><h2>{t['b_h']}</h2><p>{t['b_p']}</p><a class="btn btn-light" href="{check}">{t['b_b']} {ARR}</a></div>
  </div>
</section>'''

    # S10
    fsvc = ''.join(f'<a href="{s[5]}">{s[1]}</a>' for s in t['svcs'])
    motto = ('' if zh else ' ').join(f'<span>{m}</span>' for m in t['motto'])
    foot = f'''<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div><span class="fb">{MARK}<span>{t['brand']}</span></span><br>{t['f_company']}<br>{'<br>'.join(t['f_lines'])}<p class="motto">{motto}</p></div>
      <nav aria-label="{t['f_svc']}"><b class="h">{t['f_svc']}</b>{fsvc}</nav>
      <nav aria-label="{t['f_prod']}"><b class="h">{t['f_prod']}</b><a href="{engine}">{t['p_engine']}</a><a href="https://www.tallybillable.com/" target="_blank" rel="noopener">Tally</a><a href="https://tadapop.app/" target="_blank" rel="noopener">Tadapop</a><a href="{products_href}">{t['p_all']}</a></nav>
      <nav aria-label="{t['f_more']}"><b class="h">{t['f_more']}</b><a href="{cases_href}">{t['n_case']}</a><a href="{t['ins_hub']}">{t['n_ins']}</a><a href="{about}">{t['n_about']}</a><a href="{pre}/privacy/">{t['f_privacy']}</a></nav>
      <div class="cl"><b class="h">{t['f_contact']}</b><a href="mailto:yufan@shiptolive.com">yufan@shiptolive.com</a><a href="{LINE_URL}" target="_blank" rel="noopener">{t['f_line']} @shiptolive</a><a href="{contact}">{t['n_contact']}</a><a href="{CAL}" target="_blank" rel="noopener">{t['f_book']}</a><a href="{check}">{t['e_b1']}</a></div>
    </div>
    <div class="legal"><span>© 2026 {t['f_company']}</span><a href="{t['other']}" lang="{'en' if zh else 'zh-Hant'}">{t['f_lang']}</a></div>
  </div>
</footer>
<a class="line-fab" href="{LINE_URL}" target="_blank" rel="noopener" aria-label="{t['fab']}">{LINE_ICON}</a>'''

    js = (HERE / 'home.js').read_text()
    alt_zh, alt_en = BASE + T['zh']['path'], BASE + T['en']['path']
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="zh-Hant" href="{alt_zh}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<meta name="theme-color" content="#131C26">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{t['brand']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/img/og-{lang}.png?v=1">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-5W92T6J80C');
addEventListener('load',function(){{setTimeout(function(){{var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id=G-5W92T6J80C';document.head.appendChild(s);}},1500);}});</script>
<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" href="{W}/con-desktop.webp" imagesrcset="{W}/con-card.webp 640w, {W}/con-desktop.webp 1200w" imagesizes="(max-width: 1023px) 88vw, 620px" fetchpriority="high">
<style>{css}</style>
<script src="https://admin.shiptolive.com/stl-track.js" data-site="shiptolive" defer></script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zwgr2nrmix");</script>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
{header}
<main id="main">
{s01}
{s02}
{s03}
{s04}
{s05}
{s06}
{s07}
{s08}
{s09}
</main>
{foot}
<script>{js}</script>
</body>
</html>
'''


if __name__ == '__main__':
    for lang in ('zh', 'en'):
        out = ROOT / T[lang]['path'].strip('/') / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang))
        print('wrote', out)
