# Market validation (India): (A) WhatsApp listing-to-sheet tool for real estate brokers, (B) WhatsApp document-collection bot for CA firms

Research date: December 2026. Method notes: web search only. Direct page fetches failed for several hosts in this session (caclubindia.com, khoj.me, brokerbook.in, thecglab.com, propsite.in were not reachable), so some product details come from search-result summaries of those pages, not from reading the page myself. Many sources are vendor marketing, and they are flagged as such. No Reddit threads from r/CAIndia or r/IndianRealEstate came up in searches.

## Q1. How many potential buyers are there?

### Takeaway
(A) About 1.06 lakh RERA-registered agents in 2025, but the full broker population (mostly unregistered) is estimated at 2 to 20 lakh, which is a very wide and weak range. (B) About 1 lakh registered CA firms and about 1.55 to 1.6 lakh full-time practising CAs (2025). That is a well-defined, countable market.

### Cited Findings
**A: Brokers**
- RERA-registered agents rose from 27,073 (2018) to 105,712 (2025 YTD), a 19% growth figure. This is an eXp Realty India study based on MoHUA data. — [The Realty Today](https://therealtytoday.com/news/trending/indias-rera-registered-real-estate-agents-grow-19-in-2025-cross-100000-mark-exp-realty-india-report/); [Construction World](https://www.constructionworld.in/latest-construction-news/real-estate-news/rera-agent-base-grows-19--in-india/91852)
- Knight Frank-NAREDCO: about 1 lakh agents registered under RERA as of mid-2025 — [Knight Frank report PDF](https://content.knightfrank.com/research/3037/documents/en/reras-reign-charting-real-estate-growth-post-2016-2025-12387.pdf); [The Realty Today](https://therealtytoday.com/news/market-insights/knight-frank-study-highlights-reras-impact-15-lakh-consumer-complaints-addressed-1-lakh-agents-registered-and-record-private-equity-investments-in-housing-sector/)
- One page cites 1,28,063 agents on the central RERA portal. The date is unknown and the figure is unverified. — [Actowiz](https://www.actowizsolutions.com/pan-india-rera-broker-density-report-registered-agents-state-city.php)
- MahaRERA has 50,673 registered agents, but only 31,980 are active and 18,693 have been deregistered. Konkan (the Mumbai region) has 21,050. Maharashtra alone is about half the national RERA agent base. — [ghar.tv](https://www.ghar.tv/blog/article_maharera-hits-50000-agent-registrations-but-37-no-longer-active_2813.html); [SiliconIndia](https://www.siliconindia.com/realestate/news/maharera-registers-over-50000-real-estate-agents-in-eight-years-nid-236121.html)
- Estimates of the total broker count (organised and unorganised) vary widely: about 2 lakh in the top 10 cities (attributed to the Times of India), 5 to 9 lakh nationally (IndiaFilings), and about 20 lakh (RE/MAX India). — [IndiaFilings](https://www.indiafilings.com/learn/rera-registration-brokers); [360 Realtors](https://www.360realtors.com/blog/post/more-organization-set-to-follow-in-the-indian-real-estate-brokerage-space-blid540) (older data, possibly 2017–2018)

**B: CA firms**
- ICAI membership was 4,23,105 as of 1 April 2025. Of these, 1,54,552 practise full time, 7,013 part time and 2,61,539 are not in practice. — [JurisHour](https://www.jurishour.in/columns/india-has-around-4-23-lakh-active-ca/)
- As of 28 Feb 2025, 159,557 members held a Certificate of Practice (39.14% of 407,629). — [TaxConcept](https://taxconcept.net/icai/statistics-of-icai-members-students-firms-till-28th-february-2025/)
- Registered firms in 2025: 98,967 in total, made up of 68,125 proprietary firms, 27,051 partnerships/LLPs and 3,791 sole practitioners. — [Careers360](https://finance.careers360.com/articles/icai-student-and-member-report-2025)
- About 1,00,138 registered CA firms employing 1,83,642 professionals (around October 2025, secondary source). — [The Finance Story](https://thefinancestory.com/mid-sized-indian-ca-firms-employing-20-percent-audit-workforce)

### Inferences
- (A) The realistic paying market is likely the RERA-registered, active, metro-based brokers (Mumbai/MMR, Pune, Bengaluru, NCR, Hyderabad), roughly 60k to 1 lakh. The long tail of unregistered brokers is large but probably hard to monetise.
- (B) Most CA firms (about 69% proprietary) are small, which fits a cheap, simple tool. Each firm handles dozens to hundreds of clients, so a per-client checklist creates real recurring volume.

### Gaps
- No official count of total brokers, and no NAR-India membership number was found.
- No breakdown of CA firms by client count or by GST-return workload.

## Q2. Evidence of the pain

### Takeaway
(B) The pain is clearly described: chasing monthly documents is widely discussed, and one forum thread reportedly puts it at 30–40% of monthly effort. (A) The pain (inventory scattered across dozens to 150+ WhatsApp groups) is plausible and is the premise of several new tools, but nearly all the evidence is vendor marketing. I found no independent Reddit or LinkedIn evidence.

### Cited Findings
**A: Brokers**
- Most Indian brokerages share new listings in WhatsApp groups. Listings end up scattered across groups and spreadsheets, which a vendor links to missed deals and double bookings. (Vendor source.) — [EasyBrokerage blog](https://easybrokerage.in/blog/real-estate-inventory-management-software-india)
- Broker and channel-partner networks rely heavily on WhatsApp to share inventory with hundreds of brokers, and private groups share inventory before it goes public. (Promotional guide, 2026.) — [TapJoin guide](https://tapjoin.live/guides/real-estate-whatsapp-groups-india)
- One tool claims to read 150+ broker groups for a single agent, which suggests the message volume involved (vendor claim). — [MoBrain](https://mobrain.space/)
- A South Mumbai brokerage case study (Elite SP Realtors) describes a tool that reads selected groups in read-only mode, plus Gmail and flyer images, catches reposts and flags price changes. The page is undated and probably vendor marketing. — [The CG Lab](https://thecglab.com/whatsapp-broker-groups-ai-database/)
- Thousands of public real estate WhatsApp group links are listed in directories, which shows how widely groups are used, though not how painful they are. — [whatsgroup.in](https://www.whatsgroup.in/real-estate-whatsapp-group-links/)

**B: CA firms**
- A CA Club India forum thread, "How do you collect documents/invoices from clients every month?", reportedly says document collection can take up to 30–40% of monthly effort. (I saw this only in a search summary; the page could not be fetched.) — [CAclubindia forum](https://www.caclubindia.com/forum/how-do-you-collect-documents-invoices-from-clients-every-month--615026.asp)
- A TaxGuru guide describes the common manual setup: one WhatsApp group per client, a junior who sweeps the groups twice a day, a naming convention and a shared Drive. — [TaxGuru](https://taxguru.in/chartered-accountant/automating-client-document-collection-whatsapp-ca-firm-guide.html)
- ICAI's own AI use-case library lists document-collection automation, including a Telegram-bot DMS for CA firms. That shows practitioners are building their own fixes. — [ICAI AI use case 265](https://ai.icai.org/usecases_details.php?id=265); [ICAI AI use case 199](https://ai.icai.org/usecases_details.php?id=199)
- A vendor quotes a firm: "Every month we message each client for invoices, bank statements and payroll data. Half of them send it the day before the deadline." — [Vedlink AI](https://www.vedlink-ai.com/blog/whatsapp-for-ca-accountants-document-collection-due-date-reminders)
- A vendor case study claims documents took 14 days to arrive with phone/email chasing and 3 days with WhatsApp, and that 22–32% of returns were filed in the last 48 hours. These are unverified marketing figures. — [RichAutomate](https://richautomate.in/blog/whatsapp-ca-tax-gst-firms-india-2026)
- n8n has a public workflow template, "Send TDS, GST and ROC compliance reminders via WhatsApp, Sheets and GPT-4o-mini". It tracks missing documents and counts reminders, which shows DIY demand. — [n8n](https://n8n.io/workflows/20031-send-tds-gst-and-roc-compliance-reminders-via-whatsapp-sheets-and-gpt-4o-mini/)

### Inferences
- (B) The pain is real, recurring every month and tied to statutory deadlines (GSTR-1/3B, TDS), which makes for a strong "hair on fire" signal.
- (A) The pain is real but episodic. Brokers may value it, but the evidence is thin and comes mostly from tool sellers.

### Gaps
- No Reddit threads from r/CAIndia or r/IndianRealEstate were found, and no independent survey quantifies either pain.

## Q3. Existing competitors (India and global), prices and features

### Takeaway
(A) A small, very new crop of Indian tools already parses WhatsApp group dumps into inventory (Khoj, Broker Book, MoBrain, PropSite, Estavik), at ₹400–1,200/month. Broader broker CRMs cost ₹2,600–16,000+/month. (B) The space is crowded: Vyapar TaxOne (formerly Suvit, acquired by Vyapar in Dec 2025), Turia, CABot, Vider, Vedlink, RichAutomate and others already offer WhatsApp document collection and reminders, often bundled into practice management software for about ₹7,000–14,000/year.

### Cited Findings
**A: Brokers (listing parsing and inventory)**
- **Khoj (khoj.me):** takes listings parsed from broker WhatsApp groups. Because business numbers cannot join groups, users export a chat as a ZIP and send it to Khoj; QR/link group connection is "coming soon". Pricing: Khoj Assistant ₹400/month, Khoj AI ₹600/month (own WhatsApp number, 10 hot-lead alerts), Khoj Agency AI ₹1,200/month (50 alerts). New agencies start free, and referrals add 3 free months. — [Khoj](https://khoj.me/) (via search summary)
- **Broker Book:** an AI feature turns pasted WhatsApp dumps into structured listings with confidence scoring, and it understands local units (bigha, gaj, nali). It also has a Play Store app. No pricing was found. — [Broker Book](https://brokerbook.in/); [Google Play](https://play.google.com/store/apps/details?id=com.aaravsharma0001.brokerbook&hl=en)
- **MoBrain:** "Groups to Inventory", reads 150+ broker groups. No pricing was found. — [MoBrain](https://mobrain.space/)
- **PropSite / Property Snaps:** turn WhatsApp property messages into listing pages (Property Snaps uses Gemini Flash). — [PropSite](https://propsite.in/); [GitHub PropFolio](https://github.com/DeepakSinghN/PropFolio)
- **PropAI (Peerlist project):** reads live WhatsApp group conversations to build an inventory. It is unclear whether this is a live product. — [Peerlist](https://peerlist.io/vishalojha_me/project/propai-live)
- **Estavik:** an Android property app and CRM for brokers (Tamil Nadu). It shares properties on WhatsApp as links or PDFs without the owner's number. Registered as a sole proprietorship in June 2025. — [YourStory](https://yourstory.com/companies/estavik)
- **BrokerDost:** an Indian brokerage CRM with WhatsApp. Free tier covers 20 leads/month and 1 project; paid tiers are ₹6,249 and ₹16,249/month (introductory, plus GST). — [BrokerDost brochure](https://vdquuagoljxwbraktpar.supabase.co/storage/v1/object/public/bulbul-artifacts/s1-brokerdost-brochure-v20.pdf)
- **BrokerBrain:** inventory and lead management plus AI-drafted WhatsApp messages; free private beta, INR pricing. — [BrokerBrain](https://brokerbrain.pages.dev/pricing/)
- **Sell.Do (developer-focused CRM):** per active user per month, minimum 5 users. About $34.99/user/month on aggregators, and ₹2,599–3,499/user/month per one secondary source. Demo-led sales. — [Sell.Do pricing](https://www.sell.do/pricing); [Capterra](https://www.capterra.com/p/151826/Sell-Do/); [Prospeo](https://prospeo.io/s/selldo-pricing-reviews-pros-and-cons)
- **Generic WhatsApp AI agents for real estate inquiries:** AiSensy, Go4whatsup, Com.Bot (Surat), Kommo, SleekFlow. They answer inbound leads but do not parse group inventory. — [AiSensy](https://aisensy.com/whatsapp-ai-agent-library/property-enquiry-agent); [Go4whatsup](https://www.go4whatsup.com/india/ai-agent-for-real-estate/); [Com.Bot](https://completeaitraining.com/news/combot-launches-ai-chatbot-for-real-estate-listings/)
- **Global/GCC:** BT-AI Broker Terminal (WhatsApp-only property intelligence), Brokly ($149/month), Waichatt ($180/month). — [Gulf News](https://gulfnews.com/business/corporate-news/bt-ai-broker-terminal-launches-whatsapp-only-global-real-estate-intelligence-for-discreet-investor-access-1.500253856); [Brokly](https://brokly.co/en); [Capterra Waichatt](https://www.capterra.com/p/10050684/Waichatt/)
- **Portal side:** NoBroker uses the Gupshup WhatsApp API for owner listing uploads, cutting listing time from 3 days to 6 minutes. Brongo (Bengaluru) is a broker aggregator that runs on WhatsApp Business. — [Gupshup](https://gupshup.io/resources/?p=18804); [WhatsApp Brongo story](https://www.whatsapp.com/stories/business/India/brongo)

**B: CA firms (WhatsApp document collection and reminders)**
- **Vyapar TaxOne (formerly Suvit):** includes WhatsApp document collection ("Suvit Chat"), Tally auto-mapping, practice management and GST reconciliation. Price: Unlimited plan ₹7,000/year offer (list ₹14,000; ₹10,000 elsewhere), plus GST; 7-day trial. Acquired and renamed by Vyapar in December 2025. Its prices are inconsistent across sources. — [AI Accountant](https://www.aiaccountant.com/blog/vyapar-taxone-pricing); [Capterra](https://www.capterra.com/p/10031523/Suvit/); [Suvit Chat](https://suvit.io/suvit-chat); [TaxOne WhatsApp doc automation](https://taxone.vyapar.com/post/whatsapp-document-automation)
- **Turia (Bengaluru CA ERP):** native official WhatsApp Business API, GST/TDS reminders, shared inbox. Basic plan ₹6,999/year plus 18% GST (up to 5 users); 7-day trial. — [Turia pricing](https://turia.in/pricing/); [IndiaCSR](https://indiacsr.in/turia-launches-whatsapp-automation-software-for-ca/)
- **CABot (MageComp):** WhatsApp bot for client queries, ITR/GST reminders and document delivery in English, Hindi and Gujarati. Self-reported "100+ CA firms". — [CABot](https://cabot.magecomp.com/)
- **Vider (ATOM):** WhatsApp and email client reminders for CA firms. — [Vider](https://vider.in/whatsapp-email-automation-client-reminders-atom-ca-firms.html)
- **Others pitching WhatsApp to CAs:** Vedlink AI, RichAutomate ("₹0 fee" API), AiBotick, Scratchboard, AiSensy, and 1associate (positioned as a Zoho Practice/TaxDome alternative). — [Vedlink](https://www.vedlink-ai.com/blog/whatsapp-for-ca-accountants-document-collection-due-date-reminders); [RichAutomate](https://richautomate.in/blog/best-whatsapp-business-api-for-ca-firms-india-2026); [AiBotick](https://aibotick.com/blog/whatsapp-for-ca-firms/); [Scratchboard](https://scratchboard.cloud/marketplace/accounting-practice); [AiSensy](https://m.aisensy.com/blog/whatsapp-for-ca-tax-consultants/); [1associate](https://1associate.io/compare/zoho-practice-alternative)
- **TaxDome (global):** no India/INR pricing. About $800/year Essentials and $1,000/user/year Pro. — [Capterra TaxDome](https://www.capterra.com/p/186749/TaxDome/); [ca-practice-management-software.in](https://ca-practice-management-software.in/best-software-for-chartered-accountants/)
- 2026 "top 10 CA practice management software" lists exist, which signals a mature category. — [Turia blog](https://turia.in/blog/ca-practice-management-software/top-10-practice-management-software-for-ca-firms-in-india-2026/); [hidesc](https://hidesc.com/blog/top-10-practice-management-software-chartered-accountants-2026/)

### Inferences
- (A) This is an emerging niche. Several tiny players launched in 2025–26, none has visible traction, and pricing has settled around ₹400–1,200/month.
- (B) A standalone WhatsApp document-collection bot competes with bundled suites that already include the feature for about ₹600–1,200/month equivalent. It would need to be cheaper, simpler or more specialised, for example in Hindi/Gujarati, Tally-ready file naming, or bank-statement-to-Excel conversion.

### Gaps
- Compddy pricing was not found. Karbon was not researched (it is US-focused with no India pricing seen).
- Play Store install and review counts could not be retrieved for any app.
- No funding or traction data (Inc42/Entrackr) was found for Khoj, Broker Book, MoBrain or CABot.

## Q4. Competition level and the gap for a tiny WhatsApp-first tool

### Takeaway
(A) Medium and rising: there are few players and all are new, so the gap is in execution and distribution (city-by-city broker communities, buyer-requirement matching, dedupe). It is constrained by WhatsApp's technical limits on reading groups. (B) High: the gap is narrow and limited to sub-segments such as solo CAs, tax practitioners and accountants who are not CAs, regional-language clients, or a "no software, just WhatsApp + Google Sheet" offer.

### Cited Findings
- Business numbers on the official API cannot join groups, so Khoj has users export chats as ZIPs. — [Khoj](https://khoj.me/) (via search summary)
- Group-reading tools describe "read-only" access to selected groups. (The method is not disclosed; it is likely WhatsApp Web/personal-account linking.) — [The CG Lab](https://thecglab.com/whatsapp-broker-groups-ai-database/)
- CA suites already bundle WhatsApp document collection and reminders: TaxOne, Turia, CABot, Vider. — sources in Q3

### Inferences
- (A) A tiny tool could differentiate with: automatic buyer-requirement matching ("3BHK Andheri West under 2.5 Cr"), dedupe and price-change tracking, a Google Sheet export, and Hinglish/local-unit parsing. Each of these appears in parts across competitors, but none seems dominant.
- (A) Note that reading personal-account groups through unofficial automation risks account bans (see Q7).
- (B) A tiny standalone tool would have to sell on "set up in 10 minutes, ₹299–499/month, no practice management migration". The risk is that larger suites absorb it.

### Gaps
- No market-share data exists for any player in either niche.

## Q5. Willingness to pay and typical price points

### Takeaway
Both segments do pay for software, but at low price points. (A) ₹400–1,200/month for group-parsing tools, and ₹2,600–16,000/month for full CRMs aimed at larger brokerages and developers. (B) About ₹7,000–14,000/year for full CA suites with WhatsApp built in, so a standalone bot likely needs to cost ₹3,000–6,000/year or less (inference).

### Cited Findings
- Khoj: ₹400/₹600/₹1,200 per month, free start, referral months. — [Khoj](https://khoj.me/)
- BrokerDost: ₹6,249 and ₹16,249 per month. — [BrokerDost brochure](https://vdquuagoljxwbraktpar.supabase.co/storage/v1/object/public/bulbul-artifacts/s1-brokerdost-brochure-v20.pdf)
- Sell.Do: ₹2,599–3,499/user/month, minimum 5 users. — [Prospeo](https://prospeo.io/s/selldo-pricing-reviews-pros-and-cons)
- Vyapar TaxOne: ₹7,000–14,000/year plus GST. — [AI Accountant](https://www.aiaccountant.com/blog/vyapar-taxone-pricing)
- Turia: ₹6,999/year plus GST for up to 5 users (about ₹100/user/month). — [Turia pricing](https://turia.in/pricing/); [Turia review](https://ca-practice-management-software.in/reviews/turia/)
- TaxDome: about $800–1,000/user/year (global). — [Capterra](https://www.capterra.com/p/186749/TaxDome/)

### Inferences
- Price anchoring is low in both segments, so a "₹499/month" or "₹4,999/year" price is likely the ceiling for a tiny tool. Per-client or per-group usage pricing may suit CA firms with many clients.
- Steep, frequent discounting (Suvit's list ₹14,000 against a ₹7,000 offer) suggests price sensitivity in the CA market.

### Gaps
- No survey data on actual willingness to pay, and no churn or conversion data from either niche.

## Q6. Best distribution channels

### Takeaway
(A) Broker WhatsApp groups themselves, city broker associations and channel-partner networks, plus referral loops (Khoj gives 3 free months per referral). (B) ICAI branches and CPE seminars, the CAclubindia and TaxGuru communities, ICAI's AI use-case portal, CA YouTube and Telegram creators, and Tally partners.

### Cited Findings
- WhatsApp groups and private broker/channel-partner groups are where inventory flows, so the tool's own output (clean listing sheets) can spread through them. — [TapJoin guide](https://tapjoin.live/guides/real-estate-whatsapp-groups-india)
- Khoj grows through referrals (3 free months per agency referred). — [Khoj](https://khoj.me/)
- MahaRERA (Konkan/Mumbai and Pune) accounts for about half of India's RERA agents, a concentrated geography for launch. — [SiliconIndia](https://www.siliconindia.com/realestate/news/maharera-registers-over-50000-real-estate-agents-in-eight-years-nid-236121.html)
- ICAI runs an AI use-case library where CA-built automations (including document-collection bots) are published. — [ICAI AI](https://ai.icai.org/usecases_details.php?id=265)
- TaxGuru and CAclubindia host practitioner how-to guides and forum discussions on this exact topic. — [TaxGuru](https://taxguru.in/chartered-accountant/automating-client-document-collection-whatsapp-ca-firm-guide.html); [CAclubindia](https://www.caclubindia.com/forum/how-do-you-collect-documents-invoices-from-clients-every-month--615026.asp)
- Vyapar TaxOne publishes content on free software for ICAI CMP (Committee for Members in Practice) members, which points to ICAI CMP as a channel. — [TaxOne blog](https://taxone.vyapar.com/post/free-software-for-cmp-members); [ICAI CMP](https://cmp.icai.org/home-2)

### Inferences
- (A) Founder-led sales in one micro-market (for example, Andheri–Bandra brokers or Pune Baner/Wakad) are likely to beat broad marketing.
- (B) Publishing an n8n/TaxGuru-style article, joining CA Telegram groups and presenting at ICAI branch study circles are low-cost channels.

### Gaps
- No data on broker association membership (NAR-India, local associations) or on the reach of CA YouTube creators.

## Q7. Risks

### Takeaway
Key risks: WhatsApp's technical and policy limits (the official API cannot read groups; general-purpose AI chatbots are banned from the Business API since 15 Jan 2026), DPDP Act duties for CA client financial data, and incumbents bundling the feature.

### Cited Findings
- Meta changed WhatsApp Business API terms in Oct 2025 to bar general-purpose AI chatbots, effective 15 Jan 2026. Task-specific bots (support, sales, notifications) remain allowed, but Meta keeps broad discretion over what counts as "general-purpose". — [TechCrunch](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform); [respond.io](https://respond.io/blog/whatsapp-chatbot-policy-2026); [Business Standard](https://www.business-standard.com/technology/tech-news/meta-bans-ai-chatbots-from-whatsapp-business-api-chatgpt-to-shut-down-jan-2026-125102200335_1.html)
- Business API numbers cannot join groups, so ingesting groups requires workarounds such as ZIP export. — [Khoj](https://khoj.me/)
- Under the DPDP Act 2023, a CA firm collecting PAN, Aadhaar, bank statements and salary slips is a data fiduciary, which means access control and retention limits. — [RichAutomate](https://richautomate.in/blog/whatsapp-chartered-accountant-ca-firm-india-2026)
- Incumbent consolidation: Vyapar (a large SMB software company) acquired Suvit in Dec 2025 and bundles WhatsApp document collection. — [AI Accountant](https://www.aiaccountant.com/blog/suvit-pricing)
- MahaRERA data shows 37% of registered agents are no longer active, which signals a churn-prone customer base. — [ghar.tv](https://www.ghar.tv/blog/article_maharera-hits-50000-agent-registrations-but-37-no-longer-active_2813.html)

### Inferences
- (A) Building on unofficial WhatsApp Web automation to read groups risks account bans. "Forward to bot" or ZIP export is safer but adds friction. Listing parsing for a specific business task is likely not "general-purpose AI" under Meta's policy, but that is an interpretation.
- (B) Document-collection bots are clearly task-specific, so policy risk is low. Per-message API costs and DPDP compliance (storage location, retention) are the main operational risks.
- Meta's own free Business AI in WhatsApp Business could commoditise simple auto-replies. I did not find a source confirming its current India features.

### Gaps
- Meta's free Business AI rollout and features in India were not researched or confirmed.
- No reported enforcement cases against group-scraping tools were found.

## Overall summary (inference)
- **A (Brokers):** pain is plausible, competition is Medium and early-stage, prices are low (₹400–1,200/month), there are technical/policy limits on reading groups, and distribution is hyper-local. A viable gap exists in buyer-requirement matching, dedupe and Sheet export, but the incumbents are equally tiny, so speed and distribution decide the outcome.
- **B (CAs):** pain is strong and recurring, the buyer is well defined (about 1 lakh firms), and policy risk is low, but competition is High from bundled suites at about ₹7k/year. A tiny tool only works as an ultra-simple, cheap, niche offer, or sold to non-CA tax practitioners and accountants.
