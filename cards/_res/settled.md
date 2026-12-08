# Worker D: settled register, decision log

Output: /home/zrb/Projects/mh_book/cards/_res/res-cards.jsonl (137 entries, 23 cards; V 129, S 8, B 0). Validated with python3 -I (/tmp/claude-1000/s/499232944795/scratchpad/review/D_cards/validate.py): field order, kinds, tags, quote length (all 50 words or fewer), banned words, and every quote re-matched against the fetched page text.

## Method
- Fetched every source URL myself with curl (cache in review/D_cards/cache/). OSHA pages were checked against the official eCFR text (osha.gov refuses automated fetches). L113 and HSG221 were checked against the local PDF extracts. The DNV STC 2.22 PDF was checked with pdftotext. The ILO C152 text was checked on the jus.uio.no copy (NORMLEX returns 403).
- I did not trust any researcher quote until I had seen it. 9 quotes failed the strict match. All were checked by hand and corrected: spacing in LOLER 9(3), PDF columns in L113 para. 310, punctuation and labels in OSHA, and spurious ellipses in B5, B6, B51, B73 and B77, where the summariser cut words that the source text runs on without a break.
- Paired A/B entries are merged into one entry. The `review` field records the outcome.
- 14 cards get a gap "reference" entry. They are listed below. Each records the sources searched.

## Settled conflicts (diff IDs from diff.jsonl)
- C-001..003 floor-crane / ASME: PASE-2024 is confirmed on the ASME page. Shop cranes are in its scope, and the standard is on stabilized maintenance. PALD-2009 is a predecessor seen only in secondary sources, so it was dropped as an entry and mentioned in a note.
- C-005: BS EN 13157 was removed from floor-crane. Its BSI scope list (seen) does not name floor cranes. It stays on chain-hoist, where the equipment list is now [V] (C-058).
- C-007..011 loose-gear / ILO: Art. 3(f) is correct. A's "Art. 2" is wrong, because Art. 2 covers exemptions. The 29 CFR 1918 App. I wording was confirmed on eCFR, and the govregs mirror was replaced by the eCFR URL. App. I states that its language comes from the ILO document.
- C-015 MS&FV LOLER 2006: full wording restored. The regulation omits no words.
- C-016 / C-105: ILO Arts 22(1) and 23(1) are now quoted as continuous text. The 12-month figure is kept as a source interval only.
- C-017..020 IMCA: the IMCA product page shows Rev. 2.1 (June 2023 in the revision history; the page header says Aug 2022, CHECK) and refs D 060 / HSS 019 / M 187 / LR 006. B's Rev. 1 (2018) and SEL 019 are from the superseded issue, per trade press. Kept once, on rigging-tools.
- C-022/023/042/043 ASME B30.26: the hardware list is on the ASME page, so it is [V].
- C-033/034/036..038 slings: the BSI pages for EN 1492-2 and EN 13414-1 were fetched and the editions confirmed (both raised to [V]). B17 [B] was merged into the EN 13414-1 entry. The 25-450 mm width range is on the BSI page.
- C-040 EN 13889: the BSI page says Current, published 31 Jul 2024. B's "withdrawn record" is not supported.
- C-046 NORSOK R-003 articulated-shackle ban: kept as [S] with CHECK.
- C-047 RR-C-271: B's title belongs to older revisions. Corrected to rev. F (2011), "Chains and Attachments, Carbon and Alloy Steel", as [S] with CHECK. Supplier names were left out.
- C-048/049 EN 13155: device list, slings exclusion and EN 15056 exclusion are all on the BSI page, so [V].
- C-052 / C-100..103 DNV-ST-0378: still [S]. rules.dnv.com was not reachable and secondary sources give July 2019, amended Oct 2021. B's "2 x SWL per Table 14-2" is unverified and was removed. No threshold is stated. B's approvalfinder URL was dropped because no document is there.
- C-055 B30.20 clamps: the sentence "also apply to clamps used for positioning and anchoring" is verbatim on the ASME page. Whether structure-fixed beam clamps fall under it is a CHECK.
- C-057 chain-hoist: OSHA "hoist" definition confirmed at 1910.179(a)(42).
- C-060/061: B30.16-2022 [V]. B30.21-2025 lever hoists: page fetched, now [V].
- C-062 LEEA033: citation confirmed in HSG221 (refs item 18; para. 220 fn 18). The document itself stays [S].
- C-063: the 1926.1400 exclusion is (c)(10).
- C-064..073 jib-crane: BS EN 14985 is [V]. Its exclusions are on the BSI page and include wall-mounted, pillar and workshop jib cranes, so the typical plant jib crane is outside it (CHECK which standard applies). B30.17 lists jib cranes. The 1910.179 wall-crane definition is (a)(14). EN 13001-1 and BS 7121-1 are kept once each, on jib-crane, because they apply to all cranes.
- a-frame: B30.17's scope also names "portable gantries" (added by D, flagged CHECK). The OSHA gantry crane definition is (a)(6).
- C-082/083 B30.1 exclusions: the full list is seen. B's version is confirmed and extended; A's [S] list is superseded.
- C-088 SWL: L113 para. 185 is the citable printed definition. The HSE web wording is also kept.
- C-091/092 LOLER reg. 7: the two limbs are merged into one entry.
- C-094 proof test / proof load: merged, with eCFR wording.
- C-104..109: LOLER 2(1) limb (b) appears on both load-test and thorough-examination, because it serves both cards. Regs 9-11 are merged.
- C-111 L113 ISBN: the web page gives 978 0 7176 6586 0 and the PDF imprint gives 6588 0. Both were seen. CHECK which to cite.
- C-112/113: BS 7121-2-1:2012 [V] replaces B's unnumbered "series".
- C-114 INDG474: the replacement of INDG290 and INDG422 is on the HSE page, so [V].
- C-115 scaffold: the comma after "(including points of anchorage)" is in the text. A is right.
- C-116/117 WAHR working platform: limbs (a) and (b) are merged.
- C-119..121 EN 280-1: both BSI slugs are valid records. "-2" is the tracked-changes record with the scope text; "-3" is the ExComm record. Supersession of BS EN 280:2013+A1:2015 is [V] (withdrawn 17 Feb 2022). A's "definition" is BSI marketing text, not the standard's definition. Clause 3.1 holds the definition but was not seen, so the card gets a gap reference.
- C-123/124 HSE MEWP page: both sentences confirmed and merged.
- C-127: 1926.1402(a)(1).
- C-129/130 CIRIA C703: both URLs serve the same page. Scope, July 2003 and 128 pp are all [V].
- C-131 BS 7121-3: quote matched to the page, without the trailing full stop.
- C-132..135 EN 13852-1: the 2025 edition is [V] (published 31 May 2025). The 2004 edition was withdrawn 31 Oct 2013 [V]. The 2013 edition is [S].
- C-136/137 API 2C 8th edn: the api.org page is [V], and techstreet was replaced by the publisher page (extra rule). The Oct 2020 date is [S].
- C-138 30 CFR 250.108: URL moved from Cornell LII to eCFR. Text matched.
- C-139/140 DNV STC 2.22: the cover quote is confirmed in the PDF. DNV-ST-0378 details are folded into the note as [S].
- C-141/142 NORSOK R-002: the online.standard.no abstract is quoted. The page names an operator under "additional requirements"; that name is kept out of the register.
- C-145 OSHA mobile crane: the text is continuous, so B's ellipsis was wrong.
- C-146..148 EN 13000: BSI page [V], exclusions [V]. The ANSI webstore URL was dropped. The revision in public comment is [S].
- C-158/159 DROPS: per the caller's rule, there is no DROPS entry. It is named only in the dropped-objects gap note as "DROPS (industry workgroup)", not as a standard.
- C-156 GASCET: kept as [S] with CHECK. The page was unreachable, so the URL was removed.
- C-160 ANSI/ISEA 121-2018: kept as [S]. ISEA is the standards developer; no ISEA page was found, so the ANSI URL stays.
- C-161 OSHA confined space: three limbs quoted, with the omitted examples marked "[...]".
- C-162 techstreet: replaced (see C-137).

## Rules check
All text is attributive. Every threshold (6/12-month intervals, 125 %) is marked as a source interval or threshold. No quote exceeds 50 words. No operating-company names appear. "lifting plan" does not appear.

## Gap cards (no published definition found)
floor-crane, rigging-tools, shackle, lifting-beam, beam-clamp, jib-crane, a-frame, hoist-trestle, jacking, rollers-and-skates, ground-bearing-pressure, pedestal-crane, dropped-objects. mewp: a definition exists in BS EN 280-1 cl. 3.1 but was not seen.
