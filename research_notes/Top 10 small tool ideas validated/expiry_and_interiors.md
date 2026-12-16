# Market validation (India, Dec 2026): (A) Expiry tracker for kirana/pharmacy and (B) Measurements to quotation/BOQ for interior designers and contractors

Research scope: about 16 web searches, December 2026. Many figures come from vendor blogs, aggregators (Capterra, Techjockey, SoftwareSuggest) or associations' own claims. Each is flagged where relevant. No primary Play Store review-count scraping was done.

## A1. How many buyers, and how strong is the pain? (Expiry tracker)

### Takeaway
The pool is huge: about 12.4 lakh chemists (AIOCD's claim) and about 1.3 crore kiranas (distributors' estimate). Expiry loss is a real, recurring money problem for pharmacies because recovering the money depends on returning stock before deadlines. For kiranas the pain is weaker and harder to measure. Every hard loss figure found came from vendors, not independent studies.

### Cited Findings
- AIOCD says it represents more than 12.40 lakh chemists and druggists. Some outlets say "12.5 lakh chemists and distributors", so the figure may include wholesalers. This is the association's own claim, not a government count (2026 coverage). — [Outlook India](https://www.outlookindia.com/healthcare-spotlight/indias-digital-health-push-faces-pharmacy-test); [Asianet Newsable](https://newsable.asianetnews.com/amp/india/12-lakh-chemists-to-strike-on-may-20-over-govt-inaction-on-epharmacies-articleshow-be1agrg)
- Kirana count is about 13 million (AICPDF estimate), with about 1.4 million digitised. CB Insights gives a range of 12 to 20 million. Kiranas held about 91% of grocery in 2025 (Redseer, Jan 2026). — [ClickPost](https://www.clickpost.ai/blog/kirana-vs-quick-commerce-india); [CB Insights](https://www.cbinsights.com/research/kirana-store-india-retail)
- Kiranas are shrinking. FRAI warns that about 18.5 lakh kiranas could shut by 2030-31. AICPDF claimed about 2 lakh closures in 2024, a figure that has not been verified. — [Business Today, Dec 2026](https://www.businesstoday.in/india/story/18-5-lakh-kirana-shops-at-risk-of-closure-by-2031-warns-retailers-body-572242-2026-12-09); [Outlook Business](https://www.outlookbusiness.com/news/nearly-2-lakh-kirana-stores-close-as-battle-for-survival-against-quick-commerce-players-intensifies)
- Vendor estimate: expiry write-offs cost an average Indian pharmacy ₹1 to 2.5 lakh a year. Most distributors accept near-expiry returns with about 30 to 90 days of shelf life left. No primary source is given. — [Goclixy blog](https://saas.goclixy.com/blog/eliminate-drug-expiry-losses-pharmacy-india)
- Vendor estimate: 8 to 12% of inventory value lost to expiry each year in multi-store pharma chains. No primary source is given. — [Commmerce blog](https://commmerce.com/blog/multi-store-pharma-inventory-sync-cut-medicine-expiry-loss-60-percent-india/)
- In Dec 2025, AIOCD issued a circular making its "MRP minus 25%" settlement rule mandatory for LBE (loss before expiry) claims, demanding strict compliance from stockists and companies. The full formula was not visible in the source. — [Chronicle Pharmabiz via Magzter](https://www.magzter.com/ar/stories/health/Chronicle-Pharmabiz/AIOCD-ENFORCES-MANDATORY-MRP-MINUS-25-RULE-FOR-LBE-CLAIMS)
- An earlier AIOCD trade-concerns document (undated) asked that LBE credit notes be settled within 60 days of receiving the goods. This shows credit-note delays are a chronic dispute. — [AIOCD document via Medical Dialogues](https://medicaldialogues.in/pdf_upload/issues-causing-concerns-to-trade-members-146429.pdf)
- There is a history of expiry-return disputes between chemists and manufacturers, for example the West Bengal chemists' federation vs Abbott (2017, older data). — [Business Standard 2017](https://www.business-standard.com/article/companies/chemists-lock-horns-with-abbott-over-expired-drugs-117041201403_1.html)
- CDSCO's May 2025 disposal guidelines say wholesalers, distributors and stockists should accept expired or unused drugs from those they supplied. — [Mondaq](https://www.mondaq.com/india/food-and-drugs-law/1676032/cdsco-guidelines-for-safe-drug-disposal-a-sustainable-shift-for-indian-pharma)
- FMCG and kirana: AICPDF pushed FMCG companies to add a "right to return unsellable goods with guaranteed timelines" clause to distributor agreements (deadline 30 Sep 2025). Distributors say returns cause them losses, and manufacturers push slow-moving goods onto shopkeepers. — [Storyboard18](https://www.storyboard18.com/how-it-works/fmcg-cos-dumping-near-expiry-products-through-quick-commerce-aicpdf-46716.htm); [The Secretariat](https://thesecretariat.in/article/fmcg-brands-accused-of-undermining-kiranas-with-unequal-trade-terms)
- FMCG expiry claims are set contract by contract. A sample claim window is 48 hours for transit damage, with photo evidence. There is no standard kirana expiry-return rule. — [kirana.club, Mar 2026](https://kirana.club/resources/fmcg-returns-expiry-damages-gt)

### Inferences
- Pharmacies have the sharper and better-defined pain. Drugs have legally enforced expiry dates and batch numbers, and there is a formal LBE/expiry-return system with deadlines and credit notes, so a missed return window is lost money. Kirana expiry is messier: many SKUs, low value per unit, and informal return terms through the salesman. That makes kirana a weaker first market.
- If you take the vendor figure at face value, a ₹1 to 2.5 lakh yearly loss easily justifies a ₹1,000 to 3,000 a year tool. That figure is still unverified.

### Gaps
- No independent or primary study of expiry loss per pharmacy or per kirana was found.
- No official government count of retail pharmacy licences was found. The AIOCD figure mixes retail and wholesale.
- No data was found on what share of chemists use billing software (see A2 for Marg's own claims).

## A2. Competitors, crowding, and the gap (Expiry tracker)

### Takeaway
For pharmacies, competition for the expiry feature is HIGH. Every serious pharmacy billing ERP (Marg, GoFrugal, Logic ERP, Vyapar's chemist edition) already offers batch-level expiry tracking, near-expiry reports and expiry-return-to-distributor screens. For kiranas, competition is MEDIUM: Vyapar and myBillBook have batch/expiry fields, but most kiranas are not on billing software. No India-specific tool was found that reads a supplier invoice photo, extracts batch and expiry dates, and sends WhatsApp alerts and return reminders. That narrow gap is real but thin, and an incumbent could copy it easily.

### Cited Findings
- **Marg ERP (pharmacy):** tracks expired and about-to-expire products, gives batch-wise automatic near-expiry alerts, and recommends returning stock to suppliers before expiry. Price for a single-user licence varies by listing: ₹8,100, about ₹7,200, or ₹5,400 (IndiaMART reseller). — [Marg](https://margcompusoft.com/retail/drug-inventory-management-software.html); [SoftwareSuggest](https://www.softwaresuggest.com/marg-pharmacy); [IndiaMART reseller](https://m.indiamart.com/krs-technxt-solutions/marg-software.html)
- Marg's own reach claims: 1.5 lakh chemists computerised, with a target of 2.5 lakh in FY24 (2023). The company claimed more than 70% share of pharma ERP in 2019 (older, self-reported). — [Zee5 article 2023](https://www.zee5.com/articles/marg-erp-is-on-a-mission-to-computerize-2-5-lakh-chemists-for-the-2023-24-financial-year); [BioSpectrum interview](https://www.biospectrumindia.com/public/interviews/17/14876/technology-intervention-can-enhance-pharma-supply-chain.html)
- **GoFrugal (pharmacy):** has an expiry-return screen that lists items by distributor and values returns at MRP, purchase rate or landing cost. A Jan 2025 update added a "Reason" field. It can block short-expiry drugs at inward and sale. No public price was found. — [GoFrugal blog](https://cdn.gofrugal.com/blog/pharmacy-expiry-management/); [GoFrugal Jan 2025 newsletter](https://www.gofrugal.com/newsletters/jan-2025.html); [GoFrugal surgical POS](https://cdn.gofrugal.com/retail/pharmacy-software/surgical-pos-billing.html)
- **Logic ERP:** offers "timely return of expiry and breakages to vendor to get maximum claim". — [Logic ERP pharma](https://www.logicerp.com/solutions/pharma-software)
- **Vyapar:** expiry dates are tied to batches when batch tracking is enabled. It has an Item Expiry Report and an "Expiring Stocks" dashboard widget. It has a chemist-store edition and a grocery edition with near-expiry flags. Price: about ₹3,399 a year for Desktop Gold (Capterra), or Mobile Silver at ₹699 a year and Desktop Gold at ₹4,099 a year (Techjockey). These listings conflict. Vyapar says it is "trusted by 1.5 Cr+ businesses" (self-reported). — [Vyapar guide](https://vyaparapp.in/guides/how-to-add-expiry-dates-of-items-in-vyapar-app); [Vyapar chemist page](https://vyaparapp.in/free/billing-software-for-retail-shop/chemist-store); [Capterra pricing](https://www.capterra.com/p/180579/Vyapar/pricing/); [Techjockey](https://www.techjockey.com/detail/vyapar)
- **myBillBook:** listed at ₹199 a month flat (Capterra). Its expiry-alert feature was not confirmed in this research. — [Capterra comparison](https://www.capterra.com/compare/180579-202732/Vyapar-vs-FloBooks)
- **Pharmarack** (B2B ordering platform) says it connects more than 2 lakh chemists and 12,000 to 16,000 distributors. Its retailer app (about 568K Android installs, 4.77 stars per a third-party tracker) lets chemists download invoices. It is a potential partner, or a competitor if it adds expiry alerts. — [Pharmarack About](https://pharmarack.org/about); [AppGoblin](https://appgoblin.info/apps/com.growthaccel.pharmarack_retailer)
- Standalone expiry apps: found mostly on iOS and aimed at consumers or households, for example Scannly (OCR), ExpiRemind, and Fango on Play (scans grocery receipts for a household fridge). No Play Store app was found that targets Indian kirana or pharmacy supplier invoices. — [Scannly](https://apps.apple.com/us/app/-/id6757216690); [ExpiRemind](https://apps.apple.com/in/app/expiremind/id1599884839); [Fango](https://play.google.com/store/apps/details?id=fi.fango.app)

### Inferences
- **Pharmacy competition: High.** Computerised chemists already have expiry and return features built into the software they pay for. The realistic gap is (a) the non-computerised majority of chemists (if Marg reaches about 1.5 to 2.5 lakh of about 12 lakh, many are still on manual or partial systems; this is an inference with no direct penetration figure), and (b) a "lazy layer" that pushes WhatsApp reminders even for Marg users, who often don't open the reports.
- **Kirana competition: Low to medium** for the narrow feature, but willingness to pay and the pain are also lower.
- Invoice-photo OCR to extract batch and expiry is the differentiator. Pharma invoices print batch and expiry per line, which makes this feasible. FMCG invoices to kiranas often do not print expiry per line, so for kiranas the core value proposition may not work technically. This needs a sample of invoices to verify.

### Gaps
- No pricing was found for GoFrugal, Swil or RetailGraph, and Swil and RetailGraph expiry features were not verified.
- No India-specific Play Store expiry apps with review counts were found. A manual Play Store check is recommended.
- No confirmation was found of whether FMCG distributor invoices to kiranas print expiry per line.

## A3. Willingness to pay, distribution and risks (Expiry tracker)

### Takeaway
Chemists already pay about ₹2,400 to ₹8,000 a year for billing ERPs, so a ₹99 to ₹299 a month add-on is plausible if it visibly recovers credit notes. Kiranas are more price-sensitive and many still run on paper. The best channels are chemist associations (AIOCD and state units), distributors, and Pharmarack-type B2B platforms. The biggest risk is that incumbents already have the feature.

### Cited Findings
- Price anchors: Vyapar ₹699 to ₹4,099 a year; myBillBook ₹199 a month; Marg ₹5,400 to ₹8,100 one-time per user. — sources in A2
- AIOCD has strong organising power: it called a nationwide chemists' bandh on 20 May 2026 and issues binding circulars to members (for example the LBE circular). — [Zee Business](https://www.zeebiz.com/india/news-india-chemists-to-shut-shops-on-may-20-aiocd-calls-nationwide-strike-over-e-pharmacy-and-pricing-concerns-395390); [Magzter/Pharmabiz](https://www.magzter.com/ar/stories/health/Chronicle-Pharmabiz/AIOCD-ENFORCES-MANDATORY-MRP-MINUS-25-RULE-FOR-LBE-CLAIMS)
- Marg sells through a large reseller network (for example one IndiaMART reseller claims 3,500+ customers), which shows that local dealer-led selling is the norm for chemist software. — [IndiaMART reseller](https://m.indiamart.com/marg-solution-india/retail-erp-software.html)
- Only about 1.4 million of about 13 million kiranas are digitised (AICPDF via ClickPost). — [ClickPost](https://www.clickpost.ai/blog/kirana-vs-quick-commerce-india)

### Inferences
- Channel ideas: (1) district chemist associations, offering a "credit-note recovery" pitch; (2) pharma distributors, who also benefit from orderly, timely LBE returns; (3) Marg/Vyapar resellers, as an add-on; (4) Pharmarack-type platforms, as integration or white-label.
- Price idea: ₹149 to ₹299 a month for chemists, or a success-based "recovered value" pitch. Kiranas would need about ₹49 to ₹99 a month or a distributor-sponsored model.
- Risks: incumbents ship the same feature (Vyapar or Marg could add WhatsApp alerts quickly); OCR accuracy on handwritten or poor-quality invoices; kirana churn and closures; the data-entry habit (owners may not photograph every invoice); WhatsApp Business API cost per message.

### Gaps
- No direct survey data on chemists' willingness to pay for a standalone expiry tool was found.

## B1. How many buyers, and how strong is the pain? (Measurements to quotation/BOQ)

### Takeaway
The market is large (about $31 to 37 billion in India interiors in 2025) and highly fragmented, but no credible headcount of interior designers or contractors exists. The organised association IIID has only about 8,000 members. The evidence of pain from quotation and BOQ speed is mostly anecdotal or vendor-written: slow, unclear proposals lose deals, incomplete BOQs cause sourcing failures, and Excel templates dominate.

### Cited Findings
- India interior design market: USD 31.43 billion in 2025 (Mordor, 12.87% CAGR to 2031); USD 36.9 billion in 2025 rising to USD 74.7 billion by 2034 (IMARC); USD 23.6 billion in 2024 (Credence). Residential is about 60% and new work about 56% (IMARC). Research and Markets instead says commercial is 74%, so definitions conflict. — [Mordor](https://www.mordorintelligence.com/industry-reports/india-interior-design-market); [IMARC](https://www.imarcgroup.com/india-interior-design-market); [Credence](https://www.credenceresearch.com/report/india-interior-design-market); [Research and Markets](https://www.researchandmarkets.com/report/india-interior-design-market)
- IBEF describes the sector as "highly fragmented, with numerous small and unorganised players", with inconsistent service quality and pricing. — [IBEF](https://ibef.org/blogs/decoding-the-success-of-the-interior-design-industry-in-india)
- IIID has about 8,000+ members across 31 to 35 chapters and centres (about 2022; 5,500 members in 2010). — [Free Press Journal](https://www.freepressjournal.in/corporate-gallery/indian-institute-of-interior-designers-to-honour-master-designer-ar-sanjay-puri); [Lokmat Times](https://www.lokmattimes.com/aurangabad/mwada-iiid-celebrates-sixth-charter-day)
- Pain evidence (non-India, vendor-written): clients who feel waited on move on; slow or unclear proposals lose projects. — [DEV Community](https://dev.to/lowcodeagency/why-designers-lose-projects-to-slow-proposals-ia2)
- Incomplete BOQs and unstandardised vendor quotes are a root cause of furniture sourcing failure for designers (vendor blog). — [Arcedior](https://arcedior.com/blog/furniture-sourcing-problems-interior-designers)
- Many Indian sellers market paid interior BOQ Excel templates, which shows demand for faster quoting. Their claim that "sloppy BOQs cause 20 to 30% overruns" is unverified. — [Construction Estimator India](https://constructionestimatorindia.com/estimation-boq-in-interior-design-excel-sheet/)
- Consumer-side distrust: markups of 20 to 40% on procured items and "hidden costs" in home-interior quotes (brand-sponsored piece). Players like Design Cafe publish "transparent pricing" guides, which shows quote transparency is a selling point. — [The Quint brandstudio](https://www.thequint.com/brandstudio/partner-hidden-costs-home-interior-quotes); [Design Cafe](https://www.designcafe.com/blog/home-interiors/transparent-home-interior-pricing/)
- Free consumer-side cost calculators (Asian Paints Beautiful Homes, NoBroker) set price expectations before a designer quotes. — [Asian Paints](https://www.beautifulhomes.asianpaints.com/interior-design-cost-calculator); [NoBroker](https://www.nobroker.in/interiors/design-guides/interior-design-cost-calculator)

### Inferences
- The number of buyers is uncertain. Practising interior designers, modular kitchen and wardrobe makers, carpenters-turned-contractors and renovation contractors likely number in the lakhs, but this is unsourced. Treat IIID's 8,000 as the organised, reachable top tier only.
- The pain is credible: a quote is the moment of sale, and speed plus a professional look wins. Hard data (hours per quote, win-rate impact) is missing.

### Gaps
- No count of interior designers or renovation contractors in India was found (no government or association headcount).
- No Reddit or India-specific survey on quotation turnaround time was found.

## B2. Competitors, crowding, and the gap (Measurements to quotation/BOQ)

### Takeaway
Competition is MEDIUM and fragmented. Many tools exist: Excel kits, generic quotation apps, interior ERPs (Boqos, Verified Studio, Arcedior), construction ERPs (Onsite, Powerplay, SiteSetu) and global design tools (Foyr, Houzz Pro). But few do "room dimensions in, itemised priced BOQ out in minutes" in Indian units and rates, and none found is WhatsApp-first. Big brands (Livspace, HomeLane) use internal tools that are not sold. There is a gap for a cheap, mobile/WhatsApp tool for small designers and modular/carpentry contractors.

### Cited Findings
- **Boqos:** an AI BOQ and GST invoicing tool for interior fit-out and design-build firms. Lite ₹3,000 a month (3 projects), Pro ₹10,000 a month, 14-day trial. — [Boqos](https://moonproduct.pages.dev/boqos)
- **Bignaam Interior Quote:** Excel kits plus a Windows app, one-time payment, aimed at Indian designers, modular kitchen and wardrobe makers and contractors. Room-wise quotes and BOQ with a rate library, discount and GST (60-line tier). Price not visible. — [Superprofile Lite](https://superprofile.bio/vp/interior-quote-pro-lite); [Pro](https://superprofile.bio/vp/interior-quote-pro-pro)
- **Verified Studio:** an end-to-end platform for Indian interior firms (CRM, project management, BOQ, procurement, client dashboard, payments). Free trial; price not shown. — [Verified Studio](https://interiors-vre.centralindia.cloudapp.azure.com/verified-studio)
- **BOQ+ (iOS):** a tender BOQ tool at ₹399 a month or ₹3,499 a year, first BOQ free. Aimed at government-tender contractors, not interiors. — [App Store](https://apps.apple.com/app/boq/id6760415552)
- **Onsite (Onsite Teams):** construction ERP at ₹12,000 + GST per user per year (minimum 3 users), Business+ ₹15,000 per user per year, enterprise from ₹12 lakh a year. — [GoodFirms](https://www.goodfirms.co/software/onsite-teams)
- **SiteSetu:** ₹2,500 per project per month + GST. An engineer-made BOQ service costs from ₹2,500 per project (GoodFirms) or ₹10,000 (Capterra); the sources conflict. — [GoodFirms](https://www.goodfirms.co/software/sitesetu); [Capterra India](https://www.capterra.in/software/1111796/SiteSetu)
- **Powerplay:** 3 plans, top tier custom quote; prices not public. — [Capterra](https://www.capterra.com/p/268357/Powerplay/pricing/)
- **Foyr Neo** (3D design): about $29 to $49 a month across aggregators (about $33 a month Basic as of May 2026). USD only, no INR price found. — [TrustRadius](https://www.trustradius.com/products/foyr-neo/pricing); [Foyr pricing](https://foyr.com/pricing-v1)
- **Vyapar** offers free interior and construction quotation formats and estimate software (generic, with no room-dimension logic). — [Vyapar interior quotation](https://vyaparapp.in/quotation-formats/interior); [Vyapar construction estimate](https://vyaparapp.in/free/quotation-software/construction-estimation)
- Generic quotation software on IndiaMART is priced from ₹699 a month up to ₹1,100 to ₹10,000 a month. — [IndiaMART](https://m.indiamart.com/impcat/quotation-management-software.html)
- Rdash (construction ERP) starts at ₹72,000 a year for 5 users. — [rdash](https://rdash.io/?p=9970)

### Inferences
- The narrow job of turning measurements into a priced BOQ in minutes has medium competition. Existing tools are either heavy ERPs priced at ₹3,000 to ₹15,000 a month (too expensive or complex for a solo designer), generic quote formats (no area or running-foot calculation), or Excel kits (no mobile, no WhatsApp).
- The likely sweet spot is a solo or small-studio designer or modular contractor at ₹299 to ₹999 a month. The flow: send dimensions or a sketch photo on WhatsApp, get back a branded PDF quote using local rate cards (sq ft for false ceiling and painting, running ft for wardrobes and kitchens).
- The key differentiator is a pre-loaded, city-adjustable rate library plus materials-brand options (for example ply grades and laminate tiers) as good/better/best quotes.

### Gaps
- Houzz Pro, Buildern and QuoteMaster pricing in India and their India traction were not researched (no results surfaced).
- Livspace and HomeLane internal tools are not publicly documented.
- No Play Store "Interior Quotation Maker" app listing with download counts was found. A manual Play Store check is recommended.

## B3. Willingness to pay, distribution and risks (Measurements to quotation/BOQ)

### Takeaway
Designers and contractors already pay for tools at many price points (₹3,499 a year for BOQ+ up to ₹10,000 a month for Boqos, plus one-time Excel kits). That suggests real but price-tiered willingness to pay. Quotes directly produce revenue, which supports willingness to pay more than expiry tracking does. The best channels are plywood, laminate and hardware dealers and brand loyalty programs, IIID chapters, and Instagram/YouTube designer communities.

### Cited Findings
- Price points seen: BOQ+ ₹399 a month or ₹3,499 a year; Boqos ₹3,000 to ₹10,000 a month; SiteSetu ₹2,500 per project per month; Onsite ₹12,000 to ₹15,000 per user per year; generic quotation tools ₹699 to ₹10,000 a month; Excel kits as a one-time payment. — sources in B2
- IIID has 31 to 35 chapters with active local events and office-bearer structures, so it can be reached through local chapters. — [Lokmat Times](https://www.lokmattimes.com/aurangabad/kabra-elected-iiid-mwada-centre-chairperson-gajanan-chavan-is-vp-daksha-shroff-hon-secretary/amp); [JD Institute](https://jdinstitute.edu.in/?p=11343)
- The market for Indian interior Excel BOQ templates is active (Construction Estimator India, Bignaam via Superprofile), which shows designers buy quoting aids online through creator-style funnels. — [Construction Estimator India](https://constructionestimatorindia.com/?p=8568); [Superprofile](https://superprofile.bio/vp/interior-quote-pro-start)

### Inferences
- Channels: (1) plywood, laminate and hardware dealers. They meet carpenters and designers daily and have a motive (the BOQ can default to their brands). Ply brands' carpenter and contractor loyalty programs are a possible partnership, but this was not researched. (2) IIID chapters for the premium tier. (3) Instagram and YouTube "interior business" creators. (4) Sell first as a one-time template or kit, then upsell a subscription.
- Risks: every designer prices differently (custom rate cards make onboarding heavy); measurements from site photos are inaccurate, and liability for a wrong BOQ falls on the designer; strong low-cost substitutes (Excel, Vyapar free formats); bigger platforms could add the feature; a fragmented market that is hard to reach at scale.

### Gaps
- No survey data on designers' willingness to pay or on how many hours a quote takes in India was found.
- Dealer and ply-brand partnership programs (Greenply, Century, CenturyPly "carpenter apps") were not verified in this research.
