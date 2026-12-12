# Legal texts in Markdown

**101 EU legal acts** converted from the official PDFs (EUR-Lex) to clean, searchable Markdown — about 18 MB of text, ready for RAG pipelines, AI agents, embeddings, full-text search or your own Obsidian vault.

| Folder | Files | What is in it |
|---|---:|---|
| [`core-horizontal/`](core-horizontal/) | 41 | Laws that apply to chemicals in every sector: REACH, CLP (+ revision, Omnibus VI, new hazard classes), SDS format, test methods, BPR, POPs, PIC, F-gas / ODS / mercury, worker protection, GPSR, precursors, Seveso III, ADR, ESPR, waste, drinking water … |
| [`industries/`](industries/) | 60 | Sector laws (detergents, cosmetics, food contact, packaging, toys, medical devices, construction, EEE, batteries, textiles …) and 20 **EU Ecolabel** criteria files |

## Format of every file

- One file per source PDF. The file name is the act's short name (with "/" written as a space or "-").
- `<!-- page N -->` markers before each PDF page, so you can cite **article + PDF page** (the wiki does this everywhere).
- Tables converted to Markdown tables; figures and pages without a text layer are kept as images in `images/<slug>/`.
- Some files start with a `> **Note:**` when the PDF holds less than the file name promises or is a duplicate. Known limits are listed in [`wiki/open-questions.md`](../wiki/open-questions.md).

> **Not the official text.** These are automatic transcriptions for research. Always check the authentic version on [EUR-Lex](https://eur-lex.europa.eu/) before relying on a value, date or obligation. Many acts are original (non-consolidated) versions.

## Core horizontal legislation (41)

| # | Legal text (Markdown) | Size |
|---:|---|---:|
| 1 | [Biocidal Products Reg. 528 2012](core-horizontal/Biocidal%20Products%20Reg.%20528%202012.md) | 384 KB |
| 2 | [CLP Annex VI updates 21, 22 and 23 (the harmonised classification list)](core-horizontal/CLP%20Annex%20VI%20updates%2021%2C%2022%20and%2023%20%28the%20harmonised%20classification%20list%29.md) | 22 KB |
| 3 | [CLP Omnibus VI (signed 25 Nov 2026)](core-horizontal/CLP%20Omnibus%20VI%20%28signed%2025%20Nov%202026%29.md) | 104 KB |
| 4 | [CLP revision – Reg. (EU) 2024 2865](core-horizontal/CLP%20revision%20%E2%80%93%20Reg.%20%28EU%29%202024%202865.md) | 122 KB |
| 5 | [CLP – Reg. (EC) 12722008](core-horizontal/CLP%20%E2%80%93%20Reg.%20%28EC%29%2012722008.md) | 2,984 KB |
| 6 | [Carcinogens, Mutagens and Reprotoxic Substances Directive 2004 37 EC](core-horizontal/Carcinogens%2C%20Mutagens%20and%20Reprotoxic%20Substances%20Directive%202004%2037%20EC.md) | 30 KB |
| 7 | [Chemical Agents Directive 98 24 EC (workplace limit values)](core-horizontal/Chemical%20Agents%20Directive%2098%2024%20EC%20%28workplace%20limit%20values%29.md) | 47 KB |
| 8 | [Common chemicals data platform – Reg. (EU) 2025 2455](core-horizontal/Common%20chemicals%20data%20platform%20%E2%80%93%20Reg.%20%28EU%29%202025%202455.md) | 176 KB |
| 9 | [Contaminants Reg. 2023 915](core-horizontal/Contaminants%20Reg.%202023%20915.md) | 119 KB |
| 10 | [Dangerous goods transport Directive 2008 68 EC](core-horizontal/Dangerous%20goods%20transport%20Directive%202008%2068%20EC.md) | 143 KB |
| 11 | [Decision 2000 532 EC](core-horizontal/Decision%202000%20532%20EC.md) | 56 KB |
| 12 | [Delegated Regulation (EU) 2024 197](core-horizontal/Delegated%20Regulation%20%28EU%29%202024%20197.md) | 35 KB |
| 13 | [Detergents Reg. 648 2004](core-horizontal/Detergents%20Reg.%20648%202004.md) | 101 KB |
| 14 | [Directive (EU) 2024 869](core-horizontal/Directive%20%28EU%29%202024%20869.md) | 35 KB |
| 15 | [Drinking Water Directive 2020 2184 + Decision 2024 367](core-horizontal/Drinking%20Water%20Directive%202020%202184%20%2B%20Decision%202024%20367.md) | 621 KB |
| 16 | [Drinking Water Directive 2020 2184](core-horizontal/Drinking%20Water%20Directive%202020%202184.md) | 180 KB |
| 17 | [Drug precursors Regs 273 2004 (trade within the EU) and 111 2005 (trade with non-EU countries)](core-horizontal/Drug%20precursors%20Regs%20273%202004%20%28trade%20within%20the%20EU%29%20and%20111%202005%20%28trade%20with%20non-EU%20countries%29.md) | 38 KB |
| 18 | [Ecodesign Regulation (ESPR) 2024 1781](core-horizontal/Ecodesign%20Regulation%20%28ESPR%29%202024%201781.md) | 337 KB |
| 19 | [Environmental quality standards Directive 2008 105 EC](core-horizontal/Environmental%20quality%20standards%20Directive%202008%20105%20EC.md) | 48 KB |
| 20 | [Explosives precursors Reg. 2019 1148](core-horizontal/Explosives%20precursors%20Reg.%202019%201148.md) | 60 KB |
| 21 | [Feed hygiene Reg. 183 2005](core-horizontal/Feed%20hygiene%20Reg.%20183%202005.md) | 61 KB |
| 22 | [Food contact GMP Reg. 2023 2006](core-horizontal/Food%20contact%20GMP%20Reg.%202023%202006.md) | 9 KB |
| 23 | [Food hygiene Reg. 853 2004](core-horizontal/Food%20hygiene%20Reg.%20853%202004.md) | 184 KB |
| 24 | [General Product Safety Regulation (EU) 2023 988](core-horizontal/General%20Product%20Safety%20Regulation%20%28EU%29%202023%20988.md) | 186 KB |
| 25 | [New hazard classes – Del. Reg. (EU) 2023 707](core-horizontal/New%20hazard%20classes%20%E2%80%93%20Del.%20Reg.%20%28EU%29%202023%20707.md) | 81 KB |
| 26 | [Ozone-depleting substances 2024 590, F-gases 2024 573, Mercury 2017 852](core-horizontal/Ozone-depleting%20substances%202024%20590%2C%20F-gases%202024%20573%2C%20Mercury%202017%20852.md) | 137 KB |
| 27 | [PIC – Reg. (EU) 649 2012](core-horizontal/PIC%20%E2%80%93%20Reg.%20%28EU%29%20649%202012.md) | 384 KB |
| 28 | [POPs – Reg. (EU) 2019 1021](core-horizontal/POPs%20%E2%80%93%20Reg.%20%28EU%29%202019%201021.md) | 91 KB |
| 29 | [REACH Annex XVII (restrictions list) amendments 2026 2593 (creosote), 2026 2382, 2026 2501, 2026 2530](core-horizontal/REACH%20Annex%20XVII%20%28restrictions%20list%29%20amendments%202026%202593%20%28creosote%29%2C%202026%202382%2C%202026%202501%2C%202026%202530.md) | 29 KB |
| 30 | [REACH restriction 2024 1328 – D4, D5, D6](core-horizontal/REACH%20restriction%202024%201328%20%E2%80%93%20D4%2C%20D5%2C%20D6.md) | 19 KB |
| 31 | [REACH restriction 2025 1988 – PFAS in firefighting foams](core-horizontal/REACH%20restriction%202025%201988%20%E2%80%93%20PFAS%20in%20firefighting%20foams.md) | 40 KB |
| 32 | [REACH – Reg. (EC) 19072006](core-horizontal/REACH%20%E2%80%93%20Reg.%20%28EC%29%2019072006.md) | 969 KB |
| 33 | [Regulation (EC) No 273 2004](core-horizontal/Regulation%20%28EC%29%20No%20273%202004.md) | 32 KB |
| 34 | [Regulation (EU) 2017 852](core-horizontal/Regulation%20%28EU%29%202017%20852.md) | 50 KB |
| 35 | [Regulation (EU) 2024 573](core-horizontal/Regulation%20%28EU%29%202024%20573.md) | 224 KB |
| 36 | [Regulation (EU) 2026 2501](core-horizontal/Regulation%20%28EU%29%202026%202501.md) | 23 KB |
| 37 | [Regulation (EU) No 649 2012](core-horizontal/Regulation%20%28EU%29%20No%20649%202012.md) | 117 KB |
| 38 | [SDS format – Reg. (EU) 2020 878](core-horizontal/SDS%20format%20%E2%80%93%20Reg.%20%28EU%29%202020%20878.md) | 103 KB |
| 39 | [Seveso III Directive 2012 18 EU](core-horizontal/Seveso%20III%20Directive%202012%2018%20EU.md) | 120 KB |
| 40 | [Test Methods Reg. (EC) 440 2008](core-horizontal/Test%20Methods%20Reg.%20%28EC%29%20440%202008.md) | 1,819 KB |
| 41 | [Waste Framework Directive 2008 98 EC and the List of Waste (Decision 2000 532 EC)](core-horizontal/Waste%20Framework%20Directive%202008%2098%20EC%20and%20the%20List%20of%20Waste%20%28Decision%202000%20532%20EC%29.md) | 96 KB |

## Industry (sector) legislation (40)

| # | Legal text (Markdown) | Size |
|---:|---|---:|
| 1 | [Active and intelligent food contact materials, Reg. 450 2009](industries/Active%20and%20intelligent%20food%20contact%20materials%2C%20Reg.%20450%202009.md) | 31 KB |
| 2 | [Aerosol Dispensers Dir. 75 324 EEC (consolidated 2018)](industries/Aerosol%20Dispensers%20Dir.%2075%20324%20EEC%20%28consolidated%202018%29.md) | 45 KB |
| 3 | [Bisphenol A (BPA) ban in food contact, Reg. 2024 3190](industries/Bisphenol%20A%20%28BPA%29%20ban%20in%20food%20contact%2C%20Reg.%202024%203190.md) | 50 KB |
| 4 | [Car air-conditioning Dir. 2006 40 EC](industries/Car%20air-conditioning%20Dir.%202006%2040%20EC.md) | 23 KB |
| 5 | [Ceramics Dir. 84 500 EEC](industries/Ceramics%20Dir.%2084%20500%20EEC.md) | 12 KB |
| 6 | [Chlorate residue limits 2020 749](industries/Chlorate%20residue%20limits%202020%20749.md) | 20 KB |
| 7 | [Claims Reg. 655 2013](industries/Claims%20Reg.%20655%202013.md) | 10 KB |
| 8 | [Construction Products Regulation (EU) 2024 3110](industries/Construction%20Products%20Regulation%20%28EU%29%202024%203110.md) | 367 KB |
| 9 | [Cosmetic Products Reg. 1223 2009](industries/Cosmetic%20Products%20Reg.%201223%202009.md) | 353 KB |
| 10 | [Decopaint VOC Directive 2004 42 EC](industries/Decopaint%20VOC%20Directive%202004%2042%20EC.md) | 26 KB |
| 11 | [ELV Regulation (EU) 2026 1738](industries/ELV%20Regulation%20%28EU%29%202026%201738.md) | 333 KB |
| 12 | [Empowering Consumers Dir. 2024 825](industries/Empowering%20Consumers%20Dir.%202024%20825.md) | 63 KB |
| 13 | [Epoxy derivatives (BADGE) Reg. 1895 2005](industries/Epoxy%20derivatives%20%28BADGE%29%20Reg.%201895%202005.md) | 11 KB |
| 14 | [F-gas Regulation (EU) 2024 573 (air-conditioning refrigerants)](industries/F-gas%20Regulation%20%28EU%29%202024%20573%20%28air-conditioning%20refrigerants%29.md) | 225 KB |
| 15 | [Fertilising Products Reg. 2019 1009](industries/Fertilising%20Products%20Reg.%202019%201009.md) | 314 KB |
| 16 | [Food Hygiene Reg. 852 2004](industries/Food%20Hygiene%20Reg.%20852%202004.md) | 64 KB |
| 17 | [Food contact framework Reg. 1935 2004](industries/Food%20contact%20framework%20Reg.%201935%202004.md) | 45 KB |
| 18 | [Industrial Emissions Directive 2010 75 EU (solvent use, Annex VII)](industries/Industrial%20Emissions%20Directive%202010%2075%20EU%20%28solvent%20use%2C%20Annex%20VII%29.md) | 286 KB |
| 19 | [Medical Devices Reg. 2017 745](industries/Medical%20Devices%20Reg.%202017%20745.md) | 641 KB |
| 20 | [Medicinal Products Directive 2001 83](industries/Medicinal%20Products%20Directive%202001%2083.md) | 237 KB |
| 21 | [Microplastics restriction 2023 2055](industries/Microplastics%20restriction%202023%202055.md) | 77 KB |
| 22 | [Mineral oil monitoring, Recommendation 2017 84](industries/Mineral%20oil%20monitoring%2C%20Recommendation%202017%2084.md) | 8 KB |
| 23 | [New Detergents Regulation (EU) 2026 405](industries/New%20Detergents%20Regulation%20%28EU%29%202026%20405.md) | 176 KB |
| 24 | [Omnibus VII, Reg. 2025 877](industries/Omnibus%20VII%2C%20Reg.%202025%20877.md) | 10 KB |
| 25 | [Omnibus VIII, Reg. 2026 78](industries/Omnibus%20VIII%2C%20Reg.%202026%2078.md) | 18 KB |
| 26 | [Packaging Regulation (PPWR) (EU) 2025 40, including PFAS limits in food packaging](industries/Packaging%20Regulation%20%28PPWR%29%20%28EU%29%202025%2040%2C%20including%20PFAS%20limits%20in%20food%20packaging.md) | 450 KB |
| 27 | [Pesticide residue limits (MRL) Reg. 396 2005](industries/Pesticide%20residue%20limits%20%28MRL%29%20Reg.%20396%202005.md) | 64 KB |
| 28 | [Plant Protection Products Reg. 1107 2009](industries/Plant%20Protection%20Products%20Reg.%201107%202009.md) | 191 KB |
| 29 | [Plastics food contact Reg. 10 2011](industries/Plastics%20food%20contact%20Reg.%2010%202011.md) | 183 KB |
| 30 | [Pulp, paper and board best-practice standards (BAT conclusions) 2014 687 EU](industries/Pulp%2C%20paper%20and%20board%20best-practice%20standards%20%28BAT%20conclusions%29%202014%20687%20EU.md) | 118 KB |
| 31 | [Quat residue limits (BAC DDAC) 1119 2014](industries/Quat%20residue%20limits%20%28BAC%20DDAC%29%201119%202014.md) | 53 KB |
| 32 | [REACH restriction 2020 1149 – diisocyanates](industries/REACH%20restriction%202020%201149%20%E2%80%93%20diisocyanates.md) | 16 KB |
| 33 | [REACH restriction 2023 1464 – formaldehyde](industries/REACH%20restriction%202023%201464%20%E2%80%93%20formaldehyde.md) | 32 KB |
| 34 | [Recycled plastics for food contact, Reg. 2022 1616](industries/Recycled%20plastics%20for%20food%20contact%2C%20Reg.%202022%201616.md) | 140 KB |
| 35 | [Regenerated cellulose film Dir. 2007 42 EC](industries/Regenerated%20cellulose%20film%20Dir.%202007%2042%20EC.md) | 25 KB |
| 36 | [RoHS Directive 2011 65 EU](industries/RoHS%20Directive%202011%2065%20EU.md) | 72 KB |
| 37 | [Textile labelling Reg. 1007 2011](industries/Textile%20labelling%20Reg.%201007%202011.md) | 180 KB |
| 38 | [Toy Safety Regulation (EU) 2025 2509](industries/Toy%20Safety%20Regulation%20%28EU%29%202025%202509.md) | 244 KB |
| 39 | [Urban Wastewater Treatment Directive (recast) 2024 3019](industries/Urban%20Wastewater%20Treatment%20Directive%20%28recast%29%202024%203019.md) | 217 KB |
| 40 | [WEEE Directive 2012 19 and Batteries Reg. 2023 1542](industries/WEEE%20Directive%202012%2019%20and%20Batteries%20Reg.%202023%201542.md) | 432 KB |

## EU Ecolabel criteria (20)

| # | Legal text (Markdown) | Size |
|---:|---|---:|
| 1 | [EU Ecolabel criteria for absorbent hygiene products and for reusable menstrual cups](industries/EU%20Ecolabel%20criteria%20for%20absorbent%20hygiene%20products%20and%20for%20reusable%20menstrual%20cups.md) | 153 KB |
| 2 | [EU Ecolabel criteria for cosmetic products and animal care products](industries/EU%20Ecolabel%20criteria%20for%20cosmetic%20products%20and%20animal%20care%20products.md) | 116 KB |
| 3 | [EU Ecolabel criteria for decorative paints, varnishes, and related products](industries/EU%20Ecolabel%20criteria%20for%20decorative%20paints%2C%20varnishes%2C%20and%20related%20products.md) | 212 KB |
| 4 | [EU Ecolabel criteria for dishwasher detergents](industries/EU%20Ecolabel%20criteria%20for%20dishwasher%20detergents.md) | 36 KB |
| 5 | [EU Ecolabel criteria for electronic displays](industries/EU%20Ecolabel%20criteria%20for%20electronic%20displays.md) | 53 KB |
| 6 | [EU Ecolabel criteria for graphic paper and the EU Ecolabel criteria for tissue paper](industries/EU%20Ecolabel%20criteria%20for%20graphic%20paper%20and%20the%20EU%20Ecolabel%20criteria%20for%20tissue%20paper.md) | 105 KB |
| 7 | [EU Ecolabel criteria for growing media and soil improvers](industries/EU%20Ecolabel%20criteria%20for%20growing%20media%20and%20soil%20improvers.md) | 64 KB |
| 8 | [EU Ecolabel criteria for hand dishwashing detergents](industries/EU%20Ecolabel%20criteria%20for%20hand%20dishwashing%20detergents.md) | 37 KB |
| 9 | [EU Ecolabel criteria for hard covering products](industries/EU%20Ecolabel%20criteria%20for%20hard%20covering%20products.md) | 129 KB |
| 10 | [EU Ecolabel criteria for hard surface cleaning products](industries/EU%20Ecolabel%20criteria%20for%20hard%20surface%20cleaning%20products.md) | 45 KB |
| 11 | [EU Ecolabel criteria for industrial and institutional dishwasher detergents](industries/EU%20Ecolabel%20criteria%20for%20industrial%20and%20institutional%20dishwasher%20detergents.md) | 37 KB |
| 12 | [EU Ecolabel criteria for industrial and institutional laundry detergents](industries/EU%20Ecolabel%20criteria%20for%20industrial%20and%20institutional%20laundry%20detergents.md) | 42 KB |
| 13 | [EU Ecolabel criteria for laundry detergents](industries/EU%20Ecolabel%20criteria%20for%20laundry%20detergents.md) | 39 KB |
| 14 | [EU Ecolabel criteria for printed paper, stationery paper, and paper carrier bag](industries/EU%20Ecolabel%20criteria%20for%20printed%20paper%2C%20stationery%20paper%2C%20and%20paper%20carrier%20bag.md) | 68 KB |
| 15 | [EU Ecolabel criteria for the award of the EU Ecolabel for footwear](industries/EU%20Ecolabel%20criteria%20for%20the%20award%20of%20the%20EU%20Ecolabel%20for%20footwear.md) | 86 KB |
| 16 | [EU Ecolabel criteria for wood-, cork- and bamboo-based floor coverings](industries/EU%20Ecolabel%20criteria%20for%20wood-%2C%20cork-%20and%20bamboo-based%20floor%20coverings.md) | 64 KB |
| 17 | [EU Ecolabel establishing the EU Ecolabel criteria for decorative paints, varnishes, and related products](industries/EU%20Ecolabel%20establishing%20the%20EU%20Ecolabel%20criteria%20for%20decorative%20paints%2C%20varnishes%2C%20and%20related%20products.md) | 213 KB |
| 18 | [EU Ecolabel establishing the EU Ecolabel criteria for lubricants](industries/EU%20Ecolabel%20establishing%20the%20EU%20Ecolabel%20criteria%20for%20lubricants.md) | 47 KB |
| 19 | [EU Ecolabel for the award of the EU Ecolabel for textile products](industries/EU%20Ecolabel%20for%20the%20award%20of%20the%20EU%20Ecolabel%20for%20textile%20products.md) | 97 KB |
| 20 | [EU Ecolabel stablishing the EU Ecolabel criteria for decorative paints, varnishes](industries/EU%20Ecolabel%20stablishing%20the%20EU%20Ecolabel%20criteria%20for%20decorative%20paints%2C%20varnishes.md) | 212 KB |
