"""/new/crm/ and /en/new/crm/: 企業系統與 CRM / Business Systems & CRM (spec 5).
Spec v1.2 5.1/5.2: the CMS section leads with business benefits (定稿 copy); Payload CMS is secondary technical detail
(技術架構 H3, security section, comparison table, FAQ). Never a headline.
Copy reused from the live page (scripts/v2/bodies/{zh,en}/crm.html): Payload CMS, CRM selection, integrations,
security facts and the CMS / CRM comparison (vendor facts compiled November 2026, as on the live page).
The en FAQ is a translation of the zh FAQ (the live en page has no FAQ); every fact in it is on the live en page.
"""
from common import *

SLUG = 'crm'

C = {
 'zh': dict(
  title='企業管理系統客製化、CRM 與網站後台（CMS）建置｜夏裕科技',
  desc='夏裕科技依您的營運流程客製企業管理系統：內部系統、客戶管理（CRM）、會員與預約管理、網站後台（CMS），資料集中、權限分開設定。也協助挑選與串接 HubSpot、Zoho 等 CRM。總部台北，依專案報價。',
  crumbs=['服務與解決方案', '企業系統與 CRM'],
  h1='企業管理系統與 CRM', svc='企業系統與 CRM', en='Business Systems & CRM',
  sub='整合客戶、業務、內容及內部營運資料，提升企業管理效率。',
  lede='夏裕科技依企業的營運流程客製管理系統，包含內部系統、客戶管理系統（CRM）和網站後台（CMS）。會員、詢問表單和客戶資料集中在同一個後台，網站內容也能自己改，不用每次找工程師。',
  mock=dict(alt='示意畫面：在網站後台發布最新消息「週年慶活動開跑」，手機上的網站同步出現這則消息', bar='admin.yourcompany.com', side=['首頁 Banner', '最新消息', '商品', '門市據點', '網站設定'], on=1, l1='標題', v1='週年慶活動開跑', l2='發布日期', v2='2026-12-01 10:00',
            pub='發布', done='✓ 已發布', site='最新消息', cards=[('週年慶活動開跑', '2026-12-01'), ('新品上市', '2026-11-20')]),
  fit_h2='適合這些情況',
  fit=['每次改 Banner、最新消息都要找工程師。', '客戶資料分散在 LINE、Email 和門市，沒有地方集中看。', '想換掉舊後台，但資料太多不敢搬。', '員工共用一組帳號，誰改了什麼不知道。'],
  ops_h2='客製化管理系統：依您的流程設計', ops_lede='我們做過許多企業的內部系統。會員管理、客戶資料、預約與服務管理，都依您的營運流程設計。以下是我們自己每天在用的系統。',
  ops=[dict(key='tadapop-admin', cat='內部系統', name='Tadapop 營運後台', desc='App 的營運後台：每天多少人在用、新用戶有沒有留下來、系統有沒有出錯，打開就知道。', demo=True),
       dict(key='eng2', cat='自有產品', name='夏裕 AI 曝光引擎客戶後台', desc='客戶登入就能看到檢測結果。', alt='夏裕 AI 曝光引擎客戶後台（示意資料）', demo=True),
       dict(key='con', cat='內部系統', name='線上合約簽署系統', desc='簽署紀錄集中管理，雙方簽完自動寄出完整合約。', alt='線上合約簽署系統（示意資料）', demo=True)],
  ops_more=('了解客製化軟體開發', '@software'), hub_more=('了解系統整合與流程自動化', '@system-integration'), steps_h2='從想法到上線，讓每一步更清楚。',
  cta1='討論您的後台需求', cta2='預約免費諮詢',
  hero_cap='示範畫面：在後台改好按發布，網站馬上更新（示意資料）',
  items_h2='網站後台與 CRM 服務項目', items_lede='從網站後台、資料搬家、帳號權限，到 CRM 導入與串接。',
  items=[
   dict(icon='edit', h='網站後台建置', p='依您網站的內容設計後台：Banner、最新消息、商品、門市據點、網站設定，欄位名稱都用您平常的說法。'),
   dict(icon='move', h='舊網站資料搬家', p='把舊後台的文章、圖片、商品和門市整批搬過來，不用一筆一筆重打。'),
   dict(icon='user', h='員工帳號與權限', p='每位員工一個帳號。誰能發布、誰只能存草稿、誰能改網站設定，都能分開設定。'),
   dict(icon='db', h='CRM 挑選與導入', p='依您的客戶在哪裡（LINE、Email、門市）推薦合適的 CRM，協助開通與資料匯入。'),
   dict(icon='link', h='系統串接', p='網站表單、LINE 官方帳號、CRM 與夏裕 AI 曝光引擎互相串接，資料不用手動搬。', link=('系統整合與流程自動化', '@system-integration')),
   dict(icon='train', h='教育訓練與維護', p='交付時教員工怎麼用，上線後負責主機、備份、更新與問題排除。'),
  ],
  why_h2='具備擴充能力的企業內容管理與後台系統',
  why_lede='我們依據企業的營運需求，規劃及建置客製化網站後台與內容管理系統，讓企業能夠自主管理網站內容、客戶資料及營運資訊，並保留未來功能擴充與系統整合的彈性。',
  why=[
   dict(icon='edit', h='自主內容管理', p='無須具備程式開發能力，即可更新網站內容。'),
   dict(icon='tool', h='客製化管理介面', p='依照企業營運需求設計後台功能。'),
   dict(icon='lock', h='權限與資料管理', p='依不同使用者角色設定管理權限。'),
   dict(icon='link', h='系統整合與擴充', p='支援 API 串接、第三方服務及未來功能擴充。'),
   dict(icon='refresh', h='長期維護與技術支援', p='配合企業發展持續調整系統。'),
  ],
  tech_h3='技術架構',
  tech_p='依據專案需求，我們採用 Payload CMS 等現代化內容管理技術，結合客製化軟體開發，打造符合企業需求的數位管理平台。',
  tech_fine='以 Payload CMS 為例：開源（MIT 授權），免軟體授權費；後台與網站同一套 Next.js 程式，不必另架後台主機；支援草稿、預覽與版本紀錄；內建 API；內容存在您自己的資料庫，換廠商也能完整帶走。',
  hub_h2='一個後台，串起所有工具', hub_lede='後台內建 API。內容改一次，網站、LINE、CRM 都同步，不用複製貼上。',
  hub=dict(core='企業後台', core_sub='CMS／CRM', left=['網站', 'LINE 官方帳號', '網站表單'], right=['CRM 客戶管理', 'AI 曝光引擎', 'POS／ERP'],
           label='一個後台，串起所有工具：網站、LINE 官方帳號、網站表單、CRM 客戶管理、AI 曝光引擎、POS／ERP'),
  sec_h2='後台資料安全嗎？', sec_lede='安全的做法，是讓每個環節都有把關。以下是我們常用的 Payload CMS 內建的保護，加上我們會幫您做的。',
  sec=[
   dict(icon='code', h='程式碼公開', p='Payload 是開源軟體，程式碼放在 GitHub 上，全世界的開發者都能檢查、回報問題。'),
   dict(icon='lock', h='密碼不存明碼', p='密碼加密後才儲存（PBKDF2 加鹽雜湊），連我們也看不到員工的密碼。'),
   dict(icon='user', h='防止猜密碼', p='同一個帳號連續輸錯 5 次，會自動鎖定 10 分鐘。'),
   dict(icon='eye', h='權限細到每個欄位', p='每種內容、甚至每個欄位，都能設定誰可以看、誰可以改。'),
   dict(icon='tool', h='外掛少，漏洞少', p='WordPress 網站常見的資安問題多半來自外掛。Payload 的功能直接寫在系統裡，需要裝的第三方外掛少很多。'),
   dict(icon='refresh', h='全程加密連線與更新', p='後台、網站與資料庫之間都走加密連線。我們定期更新套件、套用安全修補，並設定資料備份。'),
  ],
  sec_note='老實說，沒有任何系統能保證百分之百安全。帳號管理也很重要：每人一組帳號、離職就停用、不共用密碼，這些我們都會幫您設定好。',
  opt_h2='還有哪些選擇？', opt_lede='技術依專案需求選用，不是每一家都適合同一套。以下是我們常幫客戶比較的選項，依您的情況建議。',
  cms_h3='網站後台（CMS）', crm_h3='客戶管理（CRM）', pick='我們推薦',
  head=['名稱', '類型', '適合', '費用', '要注意的地方'],
  cms=[
   ['Payload CMS@pick', '開源，架在自己的主機', '想要網站快、後台好用、之後要串接其他系統', '軟體免費，付主機費', '需要工程師建置與維護'],
   ['WordPress', '開源，最普及', '部落格、預算有限、要自己找現成佈景', '軟體免費，付主機與外掛費', '外掛多，要定期更新，否則容易有資安問題'],
   ['Strapi', '開源，獨立後台', '已經有前端團隊、只需要內容 API', '軟體免費，付主機費', '後台與網站分兩套，要多維護一台主機'],
   ['Sanity', '雲端代管', '不想管主機、多人同時編輯', '有免費方案，超過用量或人數再付費', '內容存在 Sanity 的雲端'],
  ],
  crm=[
   ['HubSpot CRM', '國際通用 CRM', 'B2B、用 Email 和表單經營客戶', '有免費方案，進階功能另收費', '行銷自動化等進階功能費用較高'],
   ['Zoho CRM', '國際通用 CRM', '中小企業、業務團隊追案', '有免費方案（人數有限），付費方案依人數計費', '功能多，第一次設定要花時間'],
   ['漸強 CRESCLAB', '台灣 LINE 會員經營', '客人主要在 LINE、要做會員綁定、集點、分眾推播', '洽廠商報價', 'LINE 訊息費另計'],
   ['Omnichat', '全通路對話與會員', 'LINE、Facebook、網站客服都要整合在一起', '洽廠商報價，依聯絡人數與帳號數計費', 'LINE、WhatsApp 的 API 與訊息費另計'],
  ],
  opt_note='費用與方案以各家官網為準（2026 年 11 月整理）。CRM 的訂閱費由您直接付給廠商，我們不從中加價，只收導入與串接費用。',
  faq=[
   ('公司什麼時候該換成自己的管理系統？', '當資料散在好幾份 Excel 和 LINE 對話裡、同一筆資料要重複輸入，或現成軟體要您改變流程才能用的時候。如果現有工具只是彼此沒接起來，先做系統整合通常就夠。'),
   ('客製管理系統該找哪種公司？', '找會先了解您的流程、再談功能的軟體開發公司。簽約前確認四件事：功能範圍寫清楚、分階段看得到可操作的版本、資料和原始碼歸誰、上線後誰維護。'),
   ('CMS 和 CRM 有什麼不同？', 'CMS 管網站內容，例如 Banner、最新消息、商品和門市；CRM 管客戶，例如會員資料、聯絡紀錄和行銷名單。很多企業兩個都需要，我們可以讓兩邊互相串接。'),
   ('後台安全嗎？', 'Payload 是 MIT 授權的開源軟體，程式碼公開。密碼以 PBKDF2 加鹽雜湊儲存，連續輸錯 5 次會鎖定 10 分鐘，每種內容、甚至每個欄位都能設定誰可以看、誰可以改。沒有系統是百分之百安全，我們也會協助管理帳號、權限與更新。'),
   ('不會寫程式的員工也能用嗎？', '可以。後台是中文介面，像填表單一樣更新內容，圖片上傳後自動壓縮。交付時我們會做教育訓練。'),
   ('舊網站的資料可以搬過來嗎？', '可以。文章、圖片、商品和門市資料都能整批搬入，不用一筆一筆重打。'),
   ('費用怎麼算？', '採用 Payload CMS 時，軟體本身免授權費。建置依內容種類與搬家的資料量報價，上線後另有主機與維護月費。CRM 的訂閱費由您直接付給 CRM 廠商，我們收導入與串接費用。'),
  ],
  form_h2='想讓員工自己更新網站，或把客戶資料集中管理？',
  form_intro='告訴我們目前的網站、後台用起來哪裡不方便、有沒有在用 CRM，我們將於 1–2 個工作天內回覆。確認範圍、時程與費用後再開始，依專案報價。',
  form_ph='您的網站網址、現在怎麼更新內容、想改善的地方',
 ),
 'en': dict(
  title='Custom Management Systems, CRM and Website CMS | Ship to Live',
  desc='Ship to Live builds website admin panels (CMS) and customer management systems around how your business runs: your team updates banners, news, products, store locations and SEO themselves, with drafts, version history and per-field permissions, and customer data sits in one place. We also help you pick and connect a CRM (HubSpot, Zoho, Crescendo Lab, Omnichat). Quoted per project.',
  crumbs=['Services & Solutions', 'Business Systems & CRM'],
  h1='Management Systems & CRM', svc='Business Systems & CRM', en='',
  sub='Connect customer, sales, content and operational information to streamline business management.',
  lede='Ship to Live builds management systems around how your company runs: internal systems, customer management (CRM) and website admin panels (CMS). Your team updates the website without a developer, and members, inquiry forms and customer records sit in the same admin.',
  mock=dict(alt='Sample screen: a news post, Anniversary sale is on, is published in the website admin and appears on the site on a phone', bar='admin.yourcompany.com', side=['Banners', 'News', 'Products', 'Stores', 'Settings'], on=1, l1='Title', v1='Anniversary sale is on', l2='Publish date', v2='2026-12-01 10:00',
            pub='Publish', done='✓ Published', site='Latest news', cards=[('Anniversary sale is on', '2026-12-01'), ('New arrivals', '2026-11-20')]),
  fit_h2='When it fits',
  fit=['Every banner or news update needs a developer.', 'Customer details are spread across LINE, email and the store.', "You want off an old admin, but there's too much data to move by hand.", 'Staff share one login and nobody knows who changed what.'],
  ops_h2='Custom management systems, built around your workflow', ops_lede='We have built internal systems for many companies. Membership, customer records, booking and service management are designed around how you operate. These are systems we use ourselves every day.',
  ops=[dict(key='tadapop-admin', cat='Internal system', name='Tadapop Admin', desc='The admin behind the app: daily users, whether new users stay, and any errors, all in one place.', demo=True),
       dict(key='eng2', cat='Our product', name='AI Visibility Engine client dashboard', desc='Clients sign in to see their check results.', alt='AI Visibility Engine client dashboard (sample data, Chinese interface)', demo=True),
       dict(key='con', cat='Internal system', name='Online contract signing', desc='Signing records in one place; the full contract is emailed once both sides sign.', alt='Online contract signing system (sample data)', demo=True)],
  ops_more=('About custom software development', '@software'), hub_more=('About System Integration & Automation', '@system-integration'), steps_h2='From Idea to Launch, a Clear Process.',
  cta1='Talk about your admin panel', cta2='Book a free consultation',
  hero_cap='Demo: edit in the admin, press Publish, the site updates (sample data)',
  items_h2='What we do', items_lede='Admin panels, content migration, accounts and permissions, CRM setup and integration.',
  items=[
   dict(icon='edit', h='Admin panel build', p='An admin shaped around your content: banners, news, products, store locations and site settings, labeled the way your team talks.'),
   dict(icon='move', h='Content migration', p='Posts, images, products and stores move over in bulk from your old admin. Nobody retypes anything.'),
   dict(icon='user', h='Accounts and permissions', p='One account per person. Who can publish, who can only save drafts, who can change site settings.'),
   dict(icon='db', h='CRM selection and setup', p='We recommend a CRM based on where your customers are (LINE, email, in store), then set it up and import your data.'),
   dict(icon='link', h='Integrations', p='Website forms, LINE Official Account, your CRM and the AI Visibility Engine talk to each other. No copying data by hand.', link=('System Integration & Automation', '@system-integration')),
   dict(icon='train', h='Training and support', p='We train your team at handover, then look after hosting, backups, updates and fixes.'),
  ],
  why_h2='Scalable Business Content Management &amp; Admin Systems',
  why_lede='We design and build custom admin interfaces and content management systems around your business needs, enabling your team to manage website content, customer information and operational data while retaining flexibility for future features and integrations.',
  why=[
   dict(icon='edit', h='Independent Content Management', p='Update website content without programming expertise.'),
   dict(icon='tool', h='Custom Admin Interfaces', p='Design management features around your business operations.'),
   dict(icon='lock', h='Access &amp; Data Management', p='Configure access permissions for different user roles.'),
   dict(icon='link', h='System Integration &amp; Scalability', p='Support API integrations, third-party services and future enhancements.'),
   dict(icon='refresh', h='Ongoing Maintenance &amp; Technical Support', p='Adapt your systems as your business evolves.'),
  ],
  tech_h3='Technology Architecture',
  tech_p='We select modern content management technologies such as Payload CMS based on project requirements and combine them with custom software development to build digital management platforms tailored to your business.',
  tech_fine='Taking Payload CMS as an example: open source (MIT licensed) with no license fee; admin and site run on the same Next.js code, so there is no separate admin server; drafts, preview and version history; a built-in API; and content lives in your own database, so it all comes with you if you switch vendors.',
  hub_h2='One admin, connected to everything', hub_lede='The admin has an API built in. Change content once and the site, LINE and your CRM stay in sync. No copy and paste.',
  hub=dict(core='Admin', core_sub='CMS / CRM', left=['Website', 'LINE Official Account', 'Web forms'], right=['CRM', 'AI Visibility Engine', 'POS / ERP'],
           label='One admin, connected to everything: website, LINE Official Account, web forms, CRM, AI Visibility Engine, POS / ERP'),
  sec_h2='Is your admin data secure?', sec_lede='Security comes from checks at every layer. Here is what Payload CMS, which we often use, has built in, plus what we set up for you.',
  sec=[
   dict(icon='code', h='Open code', p='Payload is open source on GitHub. Developers worldwide can read it and report problems.'),
   dict(icon='lock', h='No plain-text passwords', p='Passwords are salted and hashed with PBKDF2 before they are stored. Even we cannot see them.'),
   dict(icon='user', h='Stops password guessing', p='Five wrong passwords in a row lock the account for 10 minutes.'),
   dict(icon='eye', h='Permissions down to each field', p='Every content type, and every field, can have its own rules for who can read and who can edit.'),
   dict(icon='tool', h='Fewer plugins, fewer holes', p='Most WordPress security problems come from plugins. Payload builds features into the system, so far fewer third-party add-ons are needed.'),
   dict(icon='refresh', h='Encrypted connections and updates', p='Admin, site and database talk over encrypted connections. We apply updates and security patches regularly and set up backups.'),
  ],
  sec_note='To be honest, no system is 100% secure. Account hygiene matters too: one account per person, switch it off when someone leaves, never share passwords. We set this up with you.',
  opt_h2='Other options', opt_lede='We choose the technology per project; no single tool is right for everyone. These are the options we usually compare with clients.',
  cms_h3='Website admin (CMS)', crm_h3='Customer management (CRM)', pick='Our pick',
  head=['Name', 'Type', 'Good for', 'Cost', 'Watch out for'],
  cms=[
   ['Payload CMS@pick', 'Open source, self-hosted', 'Fast sites, an easy admin, connecting other systems later', 'Free software, you pay hosting', 'Needs a developer to build and maintain'],
   ['WordPress', 'Open source, most common', 'Blogs, tight budgets, ready-made themes', 'Free software, you pay hosting and plugins', 'Many plugins that need regular updates, or security suffers'],
   ['Strapi', 'Open source, separate admin', 'Teams that already have a front end and only need a content API', 'Free software, you pay hosting', 'Admin and site are separate, one more server to run'],
   ['Sanity', 'Hosted', 'No servers to manage, many editors at once', 'Free plan, paid by usage or seats beyond it', "Content lives in Sanity's cloud"],
  ],
  crm=[
   ['HubSpot CRM', 'General CRM', 'B2B, customers reached by email and forms', 'Free plan, advanced features paid', 'Marketing automation tiers get expensive'],
   ['Zoho CRM', 'General CRM', 'Small businesses, sales teams tracking deals', 'Free plan for a few users, paid plans per seat', 'Many features, first setup takes time'],
   ['Crescendo Lab (漸強)', 'LINE membership (Taiwan)', 'Customers mainly on LINE: member linking, points, segmented broadcasts', 'Quote from vendor', 'LINE message fees are extra'],
   ['Omnichat', 'Omnichannel chat and members', 'LINE, Facebook and website chat in one place', 'Quote from vendor, by contacts and seats', 'LINE and WhatsApp API and message fees are extra'],
  ],
  opt_note='Prices and plans are set by each vendor; check their sites (compiled November 2026). You pay CRM subscriptions to the vendor directly. We add no markup and charge only for setup and integration.',
  faq=[
   ('When does a company need its own management system?', 'When data is spread across spreadsheets and chat threads, the same record is typed in more than once, or off-the-shelf software forces you to change how you work. If your current tools are fine but not connected, integration is usually enough.'),
   ('What kind of company should build it?', 'A software company that studies your workflow before talking about features. Before signing, check four things: a written feature scope, working versions at each stage, who owns the data and source code, and who maintains it after launch.'),
   ('What is the difference between a CMS and a CRM?', 'A CMS manages website content, such as banners, news, products and store locations. A CRM manages customers, such as member records, contact history and marketing lists. Many businesses need both, and we can connect the two.'),
   ('Is the admin secure?', 'Payload is MIT-licensed open source with public code. Passwords are salted and hashed with PBKDF2, five wrong passwords in a row lock the account for 10 minutes, and every content type and field can have its own read and edit rules. No system is 100% secure, so we also help you manage accounts, permissions and updates.'),
   ('Can staff who do not code use it?', 'Yes. Updating content feels like filling in a form, and uploaded images are compressed automatically. We train your team at handover.'),
   ('Can our old site content move over?', 'Yes. Posts, images, products and store locations move over in bulk. Nobody retypes anything.'),
   ('How is it priced?', 'When we use Payload CMS, the software itself has no license fee. The build is quoted by content types and how much data moves over, and hosting and support are a monthly fee after launch. You pay CRM subscriptions to the vendor directly; we charge for setup and integration.'),
  ],
  form_h2='Want your team to update the site, or your customer data in one place?',
  form_intro='Share your site, what is hard about updating it today, and whether you use a CRM. We reply within 1–2 business days. We agree scope, timeline and price before we start.',
  form_ph='Your site, how you update it today, what you want to improve',
 ),
}


from home import T as HOME_T

CSS = """
.tech h3{font-size:17px;font-weight:750;margin:0 0 6px}
.tech .fine{margin-top:8px}
.cms{position:relative;padding:0 0 30px}
.cms .frame{width:88%}
.cms-app{display:grid;grid-template-columns:30% 1fr;min-height:300px;background:#fff;font-size:14px;color:var(--color-text)}
.cms-side{list-style:none;margin:0;padding:16px 10px;background:#131C26;display:grid;align-content:start;gap:4px}
.cms-side li{padding:8px 10px;border-radius:8px;color:#C9D2DB;font-size:13px;font-weight:600}
.cms-side li.on{background:rgba(231,98,41,.18);color:#FFB38A}
.cms-main{padding:18px 20px;display:grid;align-content:start;gap:6px}
.cms-lbl{font-size:12px;font-weight:700;color:var(--color-muted-text);margin-top:6px}
.cms-in{border:1.5px solid #CBD3DB;border-radius:8px;padding:8px 10px;font-weight:600;font-size:14px}
.cms-in.m{color:var(--color-muted-text);font-weight:500}
.cms-img{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}.cms-img span{aspect-ratio:4/3;border-radius:6px;background:#EEF1F4}
.cms-act{display:flex;align-items:center;gap:10px;margin-top:10px}
.cms-pub{background:var(--color-action);color:#fff;border-radius:999px;padding:6px 16px;font-weight:700;font-size:13px}
.cms-ok{color:#1E7A45;font-weight:700;font-size:13px}
.cms-ph{position:absolute;right:0;bottom:0;width:30%;background:#fff;border:5px solid #0B1118;border-radius:20px;padding:22px 10px 12px;box-shadow:0 24px 50px rgba(0,0,0,.45);color:var(--color-text)}
.cms-ph b{display:block;font-size:12.5px;line-height:1.35}
.cms-ph .cms-t{display:block;margin:0 0 8px;font-size:13px;font-weight:700}
.cms-ph .c{display:grid;gap:4px;padding:8px;border:1px solid var(--color-border);border-radius:8px;margin-top:6px}
.cms-ph .c i{display:block;aspect-ratio:16/9;border-radius:5px;background:#FFE3D4}
.cms-ph .c:nth-of-type(2) i{background:#E3EEF7}
.cms-ph small{font-size:11px;color:var(--color-muted-text)}
.cms-ph .c.new{border-color:var(--color-brand)}
@media (max-width:767px){.cms .frame{width:94%}.cms-app{min-height:0;font-size:12px}.cms-side li{font-size:11px;padding:6px}.cms-main{padding:12px}.cms-img{display:none}.cms-ph{width:38%;padding:16px 6px 8px;border-width:4px}.cms-ph .c:nth-of-type(2){display:none}}
"""


def mock(m):
    side = ''.join(f'<li{" class=on" if i == m["on"] else ""}>{x}</li>' for i, x in enumerate(m['side']))
    cards = ''.join(f'<div class="c{" new" if i == 0 else ""}"><i></i><b>{h}</b><small>{d}</small></div>' for i, (h, d) in enumerate(m['cards']))
    app = (f'<div class="cms-app"><ul class="cms-side">{side}</ul><div class="cms-main"><div class="cms-lbl">{m["l1"]}</div><div class="cms-in">{m["v1"]}</div>'
           f'<div class="cms-lbl">{m["l2"]}</div><div class="cms-in m">{m["v2"]}</div><div class="cms-img"><span></span><span></span><span></span></div>'
           f'<div class="cms-act"><span class="cms-pub">{m["pub"]}</span><span class="cms-ok">{m["done"]}</span></div></div></div>')
    return f'<div class="cms" role="img" aria-label="{m["alt"]}">{frame(app, bar=m["bar"])}<div class="cms-ph"><b class="cms-t">{m["site"]}</b>{cards}</div></div>'


def _rows(rows, pick):
    return [[r[0].replace('@pick', f'<span class="pick">{pick}</span>')] + r[1:] for r in rows]


def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    hero_vis = mock(c['mock'])
    items = cap_grid([dict(it, link=(it['link'][0], u(it['link'][1]))) if it.get('link') else it for it in c['items']])
    h = c['hub']
    ops = case_grid([case_card(o['cat'], o['name'], o['desc'], tada_admin(lang) if o['key'] == 'tadapop-admin' else contract_still(lang) if o['key'] == 'con' else engine_still(lang) if o['key'] == 'eng2' else shot(o['key'], o['alt'], sizes='(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px'),
                               demo=t['demo'] if o.get('demo') else '') for o in c['ops']], cols=3)
    options = (f'<h3 class="h3-sub rv">{c["cms_h3"]}</h3>' + table(c['head'], _rows(c['cms'], c['pick']), c['cms_h3'])
               + f'<h3 class="h3-sub rv">{c["crm_h3"]}</h3>' + table(c['head'], _rows(c['crm'], c['pick']), c['crm_h3'])
               + f'<p class="fine rv">{c["opt_note"]}</p>')
    faq_html, faq_ld = faq_section(lang, c['faq'], muted=True)
    tech = (f'<div class="note tech rv"><h3>{c["tech_h3"]}</h3><p>{c["tech_p"]}</p><p class="fine">{c["tech_fine"]}</p></div>')
    sections = [
        section('ops', c['ops_h2'], ops, lede=c['ops_lede'], muted=True, foot=btn(c['ops_more'][0], u(c['ops_more'][1]), 'ghost', arrow=True)),
        section('fit', c['fit_h2'], check_list(c['fit'], cols=2)),
        section('items', c['items_h2'], items, lede=c['items_lede'], muted=True),
        section('cms', c['why_h2'], cap_grid(c['why'], cols=5) + tech, lede=c['why_lede']),
        section('connect', c['hub_h2'], hub(h['core'], h['core_sub'], h['left'], h['right'], h['label']), lede=c['hub_lede'], muted=True,
                foot=tlink(c['hub_more'][0], u(c['hub_more'][1]))),
        section('security', c['sec_h2'], cap_grid(c['sec']) + note(f'<p>{c["sec_note"]}</p>'), lede=c['sec_lede']),
        section('options', c['opt_h2'], options, lede=c['opt_lede'], muted=True),
        section('process', c['steps_h2'], steps(HOME_T[lang]['steps'])),
        faq_html,
        line_band(lang),
        project_form(lang, c['form_h2'], c['form_intro'], 'crm', c['form_ph'],
                     extra=related(lang, ['website', 'software', 'system-integration', 'ai-solutions']), muted=False),
    ]
    svc_ld = {'@type': 'Service', '@id': BASE + href(lang, SLUG) + '#service', 'name': c['svc'], 'serviceType': 'Custom management systems, CMS and CRM setup', 'url': BASE + href(lang, SLUG),
              'provider': ORG_REF}
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['cta1'], '#contact', 'primary')] + ([line_link(lang, c['svc'])] if lang == 'zh' else []) + [(c['cta2'], CAL, 'ghost')],
                      visual=hero_vis, caption=c['hero_cap'], sections=sections, ld=[svc_ld, faq_ld], css=CSS)
