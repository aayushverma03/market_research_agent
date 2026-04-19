# Phased Market Launch Plan — Project Midfield

**Last updated:** 2026-04-19
**Status:** *[draft planning document — researcher to stress-test and overturn specifics]*
**Scope:** Pre-launch feasibility sequencing. Not a finalized GTM. Numbers and partner names are research-backed suggestions requiring validation.

---

## Executive Summary

A four-phase sequence:

| Phase | Window | Market | Outcome |
|---|---|---|---|
| 0 | Months 0–3 | — | Foundations: ADGM incorporation, data-handling architecture, seed team, pilot design |
| 1 | Months 3–12 | UAE (Dubai + Abu Dhabi) | First 10k players, 3 academy pilots, technical + health modules live |
| 2 | Months 9–18 | Saudi Arabia + tail GCC | Saudi launch by Month 12; Kuwait/Bahrain/Qatar follow-on; Vision 2030 partnerships |
| 3 | Month 18+ | Europe **or** Asia | Recommend **Europe** via Portugal/Netherlands. Asia (India) evaluated as alternative. |

Key tension: the MENA launch is defensible and fundable, but the Phase 3 choice shapes the product identity for years. Europe pushes the product toward academy-grade rigor; Asia pushes it toward consumer-scale D2C. **Recommendation: Europe first (Phase 3), Asia second (Phase 4)** — rationale in §5.

The single biggest risk is not competition but **Grintafy's 2.5M-user head-start in Saudi** ([menabytes.com](https://www.menabytes.com/grintafy-seed/)). Either carve a differentiated wedge (performance + health + video, not marketplace) or explore a partnership — not a head-on scouting play.

---

## Phase 0 — Foundations (Months 0–3)

### Objectives
1. Incorporate and set up the data architecture before any user signs up.
2. Hire a minimum founding team.
3. Sign letters of intent (LOIs) with pilot partners.
4. Ship an internal alpha of Modules 1 and 2 (Performance Testing + Video Analysis).

### Actions
- **Incorporate in ADGM** on a tech licence; open ADGM bank account. Budget ~USD 2.5k licence + ~USD 15k first-year operating cost (office, visas) *[assumption]* ([radiantbiz.com](https://www.radiantbiz.com/blog/adgm-vs-difc-best-uae-free-zone)).
- **Appoint a Data Protection Officer (DPO)** — required under ADGM Data Protection Regulations 2021 when processing special categories of personal data (health, biometric, minor) ([pinsentmasons.com](https://www.pinsentmasons.com/out-law/news/adgm-data-protection-rules-updated)).
- **Design for parental consent from day one**: under UAE PDPL minors need guardian consent; build the flow once, reuse across GCC, GDPR, DPDP.
- **Data-residency decision**: keep UAE user data in ADGM-resident cloud (AWS Bahrain / me-central-1) to avoid later re-platforming when PDPL adequacy lists solidify.
- **Wearable integrations**: apply for Apple Health, Google Health Connect, Whoop, Garmin, Oura developer programs on Day 1 — approval windows are 4–10 weeks *[assumption]*.
- **LOIs, not contracts, for pilots**: aim for 5 signed LOIs with UAE academies (e.g. La Liga HPC Dubai, Mohammed bin Zayed Football Academy, Al Wasl Youth, Al Ain Academy, Shabab Al Ahli).
- **Hire the wedge team (6–8 people)**: 1 CV/ML lead, 1 backend, 1 mobile, 1 product, 1 sports scientist (part-time), 1 commercial/partnerships, 1 DPO/compliance (fractional is fine), founder(s).

### Exit criteria for Phase 0
- ADGM entity live, DPO named, health data classification documented.
- Alpha demo running on a real test dataset.
- 3+ signed LOIs.

---

## Phase 1 — UAE Launch (Months 3–12)

### Rationale for UAE first
- Regulatory and incorporation already solved.
- Concentrated academy network in Dubai + Abu Dhabi makes B2B2C piloting cheap.
- UAE Ministry of Sports launched a *Digital Transformation and Sports Innovation Platform* in March 2025, creating a policy tailwind ([mediaoffice.ae](https://mediaoffice.ae/en/news/2025/march/27-03/ministry-of-sports-launches-digital-transformation-and-sports-innovation-platform)).
- Small enough market that 3 partnerships = market presence.
- Bilingual (Arabic/English) population lets you test localization cheaply before Saudi.

### Target users (Phase 1)
- **Primary:** Academy players aged 10–18 in Dubai + Abu Dhabi (B2B2C). Volume ~5k–12k players across the target academies *[assumption]*.
- **Secondary:** Adult amateurs via existing corporate leagues (Duplays) and D2C app listing.

### Priority partnerships
| Partner type | Named candidate | Ask |
|---|---|---|
| Academy | La Liga HPC Dubai | 3-month pilot, 200 players, free; co-branded launch |
| Academy | Mohammed bin Zayed Football Academy | Pilot + data-sharing MoU |
| Academy | Al Wasl Youth / Al Ain Youth | Paid pilot at AED 50/player/month *[assumption]* |
| Federation | UAE Football Association | Co-signed safeguarding framework for minor data |
| Federation | Dubai Sports Council | Launch-event partner; access to school football programs |
| Federation | Abu Dhabi Sports Council | Parallel to DSC for Abu Dhabi market |
| Amateur leagues | Duplays | Distribution to adult amateurs ([tracxn.com](https://tracxn.com/d/explore/sports-tech-startups-in-united-arab-emirates/__FoMI4_iiaJyds5X7N-D7xs8HuP0y1vDF2jIRtJxkjLQ/companies)) |
| Wearable OEM | Apple Health + Whoop | Tier-1 integrations gate health module credibility |

### Business model (Phase 1 — test cell)
- **B2B2C via academies:** academy pays a per-player monthly fee (AED 30–80 range *[assumption]*; peers like aiScout charge clubs six figures annually for tier-one down to thousands for grassroots ([cnn.com](https://www.cnn.com/2024/03/01/tech/aiscout-app-soccer-scouting-spc-intl)))
- **D2C freemium shadow:** free tier with performance testing + video upload quotas; paid tier unlocks unlimited video, wearable integration, psychometric tests.
- Do **not** launch marketplace/scouting in Phase 1 — this is Grintafy's turf and would create a direct conflict before the product is ready.

### KPIs (end of Month 12)
- 10k registered players in UAE
- 3 paying academy contracts (ARR floor ~AED 300k–600k)
- 70%+ D30 retention on the performance-testing module
- Health-module weekly active rate > 40% among users who complete wearable setup
- Zero reportable data incidents

### Regulatory workstream (in parallel through Phase 1)
- Document UAE PDPL + ADGM compliance baseline.
- Child safeguarding review with an external auditor — gives you a story for Saudi and Europe later.
- Cross-border transfer SCCs pre-drafted for the Saudi and UK transfers that will come in Phase 2/3.

---

## Phase 2 — Saudi Arabia + Tail GCC (Months 9–18)

### Rationale for Saudi as Phase 2
- Vision 2030 makes sports infrastructure a national priority. PIF has deployed **USD 51bn in sports** since 2016 ([pppescp.com](https://pppescp.com/2025/11/04/the-soft-power-strategy-of-saudi-arabia-sportwashing/), [spa.gov.sa](https://www.spa.gov.sa/en/N2351539)).
- Saudi Arabia will host FIFA World Cup 2034 — a 9-year pipeline that reshapes grassroots investment.
- Youth demographics: ~60% of the population is under 30. Structural consumer headroom far above UAE.
- Saudi PDPL compliance is non-trivial but solvable (see Risks below).

### Competitive reality (important)
- **Grintafy** (Jeddah) is the incumbent with ~2.5M registered users, partnerships with the Saudi Arabian Football Federation, West Ham United, Al-Ittihad, Cadiz FC, and a $1.25M seed from Wa'ed Ventures ([menabytes.com](https://www.menabytes.com/grintafy-seed/), [soccerex.com](https://soccerex.com/saudi-based-grintafy-the-largest-talent-discovery-platform-in-the-middle-east-partners-with-soccerex-miami-to-expand-its-success-from-the-mena-region-to-the-americas/)).
- Grintafy is a **talent-discovery marketplace**, not a performance/health analytics platform. Wedge: position Project Midfield as *the measurement and health layer under Grintafy's discovery layer.*
- Evaluate a formal partnership with Grintafy before entering as a competitor. Their marketplace + our measurement = a cleaner combined product than either alone.
- **N3XT Sports** opened a Riyadh office in May 2024 and is actively studying Saudi Pro League digital transformation ([n3xtsports.com](https://www.n3xtsports.com/insights-saudi-pro-league-football-digital-transformation/)) — potential on-ramp to federation and Pro League relationships.

### Entry model
Preferred: **B2B2G** (government and federation) layered on top of the Phase 1 B2B2C motion.

- Apply to the **Saudi Sports Tech Accelerator** as a soft-landing ([datahubanalytics.com](https://datahubanalytics.com/ksa-ai-in-sports-optimizing-performance-and-engaging-fans/)).
- **Mahd Academy** (elite youth) — prestige pilot. Mahd is PIF-linked and its graduates feed the Saudi Pro League pipeline.
- **King Salman International Sports University** — research partnership for psychometric validation.
- Apply for a branch or subsidiary entity in Saudi — options to evaluate: Riyadh HQ under MISA (Ministry of Investment) licence, or a Saudi free-zone footprint if one emerges for sports tech *[assumption]*.

### Saudi regulatory reality (critical)
- Saudi PDPL is in force; SDAIA published the Cross-Border Transfer Regulation in August 2024 ([kslaw.com](https://www.kslaw.com/news-and-insights/international-personal-data-transfers-under-saudi-arabias-data-protection-law), [dentons.com](https://www.dentons.com/en/insights/alerts/2025/may/15/saudi-arabias-framework-for-cross-border-data-transfers)).
- **Health data is classified as sensitive** — stricter consent, lawful basis, and cross-border rules apply ([halaprivacy.com](https://halaprivacy.com/what-is-pdpl/)).
- Cross-border transfers require: explicit consent, adequacy or SCCs/BCRs, and a documented risk assessment for continuous or large-scale sensitive transfers.
- SDAIA has not published an "adequate countries" list yet. Assume bilateral SCCs as the operating default.
- **Practical implication:** Saudi user data should live in a Saudi-resident processing environment (AWS me-central-2 Riyadh, or local provider) at launch; don't just extend the UAE tenant.

### Tail GCC (Kuwait, Bahrain, Qatar, Oman)
- Open these sequentially starting Month 15 with thinner teams — each one adds ~500k–1M population of reachable players *[assumption]*.
- Qatar's Aspire Academy is a gravity well — worth a partnership overture even if pilot stays small.

### KPIs (end of Month 18)
- 40k registered players across Saudi + tail GCC (on top of UAE base)
- 1 signed federation or Pro League pilot in Saudi
- Saudi data-residency live, SDAIA-aligned cross-border SCCs in force
- Net revenue run-rate: AED 2–4M ARR *[assumption]*

---

## Phase 3 — Europe OR Asia (Month 18+)

This is a real fork. Both work; they shape the product differently. Below is a comparative scan; §5 is the recommendation.

### Phase 3a — Europe

**Why Europe**
- European sports analytics market valued at **USD 372.8M in 2025, projected USD 2,794M by 2033** ([marketdataforecast.com](https://www.marketdataforecast.com/market-reports/europe-sports-analytics-market)).
- 1,800+ football clubs already using analytics software; >90% of Premier League and La Liga teams on real-time data ([marketdataforecast.com](https://www.marketdataforecast.com/market-reports/europe-sports-analytics-market)).
- High ARPU per academy, mature payment culture, investor narrative improves (European logos on the website unlock US and Asian capital).
- Large competitive density but a clear **player-facing D2C whitespace** — aiScout dominates the D2C scouting angle but is tier-one-focused ([cnn.com](https://www.cnn.com/2024/03/01/tech/aiscout-app-soccer-scouting-spc-intl)); wearables (STATSports, Playermaker) are hardware-led, not app-led.

**Preferred entry geography: Portugal → Netherlands → UK**
- **Portugal:** lower-cost market; Benfica Seixal academy model is globally respected; strong Arabic/Portuguese diaspora channels (Cape Verde, Brazil) give secondary distribution.
- **Netherlands:** Ajax De Toekomst and KNVB have a youth-development culture that values measurement.
- **UK:** last, because EPL/FA youth is contested by Hudl, Veo, Playermaker, aiScout.

**Key competitors to negotiate around**
- **SkillCorner** (France) — infrastructure layer, 250+ teams; possible data partnership rather than competitor ([skillcorner.com](https://skillcorner.com/)).
- **Driblab** (Spain), **Soccerment / XVALUE** (Italy) — B2B analytics; Project Midfield's B2C layer is non-overlapping ([driblab.com](https://www.driblab.com/), [soccerment.com](https://soccerment.com/)).
- **Hudl Wyscout** — owns the scouting database layer; do not try to displace.
- **Analytics FC / TransferLab Emerge** — UK youth analytics, focused on the scout buyer; different wedge ([analyticsfc.co.uk](https://analyticsfc.co.uk/blog/2025/02/10/revolutionizing-youth-football-scouting-announcing-transferlab-emerge/)).

**Regulatory reality**
- GDPR — existing ADGM data handling already GDPR-aligned so the delta is procedural, not architectural.
- UK Age-Appropriate Design Code ("Children's Code") — stricter than GDPR for under-18 data.
- Add an EU-resident hosting tenant (AWS eu-west-1 / eu-central-1) and a DPA with an EU-based sub-processor.

**Risks specific to Europe**
- Competitive saturation means CAC is high; budget for sport-tech trade show presence (Soccerex, ISE, SportsPro OTT).
- The federation-licensing path is slow (18–30 months to close deals *[assumption]*) — plan to bridge on B2B2C revenue for 2+ years.

**Effort:** highest of the three regions. 12–18 months to first material revenue.

### Phase 3b — Asia

**Why Asia**
- Asia-Pacific sports analytics market growing fastest globally; India, China, Japan, Korea are major growth engines ([futuremarketinsights.com](https://www.futuremarketinsights.com/reports/sports-analytics-market)).
- India alone: 200M+ football fans *[assumption]*; Indian Super League clubs are adopting AI performance tracking ([sportbex.com](https://sportbex.com/blog/sports-tech-startups-in-india/)).
- Lower competitive density in the player-facing D2C layer than Europe.

**Preferred entry geography: India first, Japan/Korea second**
- **India:** English-friendly, large youth population, ISL and I-League plus a grassroots layer open to mobile-first products. Regulatory: India's Digital Personal Data Protection Act 2023 is GDPR-like but with distinct consent architecture — workable with the ADGM baseline.
- **Japan:** highest ARPU in the region but highly localized; requires a local partner. J.League and JFA run structured academies with appetite for measurement.
- **South Korea:** K League analytics adoption is growing; SOCCERBEE ([koreatechdesk.com](https://koreatechdesk.com/soccerbee-gps-solution-provides-amateur-soccer-players-with-reliable-data-driven-solutions-to-better-their-game)) operates at the amateur D2C layer already but on hardware, not video — adjacent rather than directly competitive.
- **China:** high execution risk post-2022 sports-tech retrenchment; deprioritize.

**Key competitors**
- **StepOut (India)** — the most direct potential competitor/partner. Partnered with Indian Football League, already offers AI video analysis. Consider a partnership or acqui-hire route rather than head-on ([stepout.ai](https://www.stepout.ai/en/blog-post/stepout-x-ifl-powering-the-future-of-indian-football-with-ai-analytics)).
- **Footrax (India)** — smaller, club-partnership focused ([sportbex.com](https://sportbex.com/blog/sports-tech-startups-in-india/)).
- **SOCCERBEE (Korea)** — hardware-led; adjacent ([koreatechdesk.com](https://koreatechdesk.com/soccerbee-gps-solution-provides-amateur-soccer-players-with-reliable-data-driven-solutions-to-better-their-game)).

**Regulatory reality**
- India DPDP Act 2023: consent notice in 22 scheduled languages; parental consent for minors defined.
- Japan APPI: adequacy with EU in place, relatively clean.
- Korea PIPA: strict but mature.

**Risks specific to Asia**
- Lower ARPU: consumer willingness-to-pay in India is materially below Europe — expect a free-to-paid conversion hurdle.
- Localization cost: Hindi + Japanese + Korean + Chinese simplified is significant.
- Harder investor story for European LPs; better narrative for Gulf and Asian LPs.

**Effort:** medium. 9–12 months to first material revenue if India-first.

---

## Phase 3 Recommendation

**Pick Europe as Phase 3; hold Asia for Phase 4.**

Rationale:

1. **ARPU trajectory.** Europe pushes Project Midfield into the academy-grade tier where a per-player-per-month price of EUR 15–40 is defensible. Asia caps that at USD 3–8 for a long time. A Saudi + Europe revenue mix tells a cleaner investor story through Series A and B.
2. **Product forcing function.** European academies will demand rigor (reliability testing, validated psychometrics, clinically-defensible health insights). That rigor is portable to Asia later; the reverse is not true.
3. **Defensibility via partnerships.** SkillCorner, Driblab, Soccerment are all plausible *partners* at the infrastructure layer. Winning one tier-one European academy contract gives Project Midfield defensive moat that an Asian deployment does not.
4. **Asia can wait without degrading.** StepOut's India trajectory is slow-burn; entering Asia 12 months later does not cost market position. Entering Europe 12 months later does — the whitespace between aiScout and the wearables vendors will close.
5. **Risk diversification.** UAE + Saudi is one regulatory bloc (PDPL family). Europe = GDPR family. Asia = mixed (DPDP, APPI, PIPA). Europe first gives clean two-jurisdiction coverage before multiplying complexity.

**Counter-argument worth weighing:** If a strategic Asian investor (e.g., a Singaporean sovereign fund, a Japanese sports keiretsu) emerges in Phase 2 with capital conditional on Asia entry, accept and pivot. The plan is a default, not a lock-in.

---

## Cross-Phase Risk Register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Grintafy pre-empts Saudi before Phase 2 | Medium | High | Approach them in Phase 1 for a partnership conversation; prepare an acquisition-receptive position |
| Minor data incident / safeguarding failure | Low | Critical | DPO from Day 1; external safeguarding audit in Phase 1; insurance |
| Wearable OEM developer access revoked (Apple / Google) | Low | High | Do not build on a single OEM; integrate 4+ at launch (Apple, Google, Whoop, Garmin) |
| Saudi cross-border transfer regime tightens further | Medium | Medium | Saudi-resident data tenant at launch; SCCs already in force |
| CV model accuracy lags competitor baselines | Medium | High | Fall back to a commercial CV infrastructure (SkillCorner, Fluendo) via API — do not reinvent |
| Academy partners churn at pilot end | High | Medium | Price pilots deliberately below replacement; build multi-academy case studies before charging at market rate |
| Currency swings (AED/SAR stable; EUR/INR volatile) | Medium | Low | Price in USD for EU/Asia contracts; review quarterly |
| Founder bandwidth at Phase 3 fork | High | High | Hire a regional MD for either Europe or Asia 6 months before the fork decision |

---

## Open Questions for Founders

1. Is Grintafy a competitor, partner, or acquisition target in your mental model? Research should test all three and recommend one.
2. Would you accept a strategic European investor in Phase 2 if it forces Europe-first on Phase 3? (Impacts capital-raising sequencing.)
3. Do you have a founder-team anchor in Saudi, or do you need to hire a Saudi country manager before Month 9?
4. Is the health module positioned as "wellness" or "performance insight"? The distinction matters for Saudi PDPL classification and for whether you can avoid MDR/MDA-like regimes in Europe.
5. What's the capital envelope for Phase 0–2 (first 18 months)? The plan above assumes ~USD 3–5M deployed *[assumption]*. If tighter, the tail-GCC and Saudi Sports Tech Accelerator routes replace the direct Saudi subsidiary.

---

## What This Plan Deliberately Does Not Cover

- Detailed financial model / cap table.
- Product backlog or feature prioritization beyond the modular split already in the brief.
- Technical architecture (handoff to a separate agent per the project's scope reminder).
- Brand, marketing creative, or app-store strategy.
- Sponsorship / fan-engagement side revenue.

These are deliberate scope exclusions — see `context/company-brief.md` § *Explicit Out-of-Scope for This Research*.
