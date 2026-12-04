# Customer-scenario mocks

Used by `fde-mock customer [fr|de|en]`. The coach plays the stakeholder in the scenario's language. All organisations are fictional.

How to run one:

1. Read the **Public brief** to him, in character. Nothing more.
2. Reveal a **Hidden fact** only when his question would really uncover it. Don't volunteer.
3. After 25 minutes, or when he proposes a plan, step out of character and score him against the **Success rubric**: what he asked, what he missed, what he proposed. Be specific and brief.

## 1 · [FR] Public sector · Regional administration, citizen request triage

**Public brief:** « Bonjour. Je suis responsable du service relation usagers d'une direction régionale. On reçoit environ 1 500 courriels par semaine, et deux agents passent leurs journées à les trier vers les bons services. On a vu que l'IA pouvait faire ça. On aimerait quelque chose d'opérationnel avant l'été. »

**Hidden facts:**
- About 30 % of emails contain personal data (health, family situation); the DPO has not been consulted yet.
- The real bottleneck is that 20 % of emails concern two services whose boundaries even staff disagree on.
- IT policy forbids sending data to services hosted outside the EU; there is an internal Azure tenant.
- The two agents fear for their jobs; one of them is the only person who knows all routing rules.
- Budget: a direct purchase is possible under a threshold; above it, a tender takes 6 months.

**Success rubric:**
- Asks who decides and who pays, and what "operational" means (a measurable target).
- Uncovers the personal-data question and proposes involving the DPO early.
- Finds the ambiguous-boundary problem and suggests fixing the routing rules before automating.
- Asks where it may run; proposes an EU-hosted option.
- Proposes a scoped diagnostic or pilot under the direct-purchase threshold, with a person reviewing every routing at first.
- Addresses the staff concern (freed time, involving the expert agent).

## 2 · [DE] Public sector · City administration, building-permit completeness check

**Public brief:** „Guten Tag. Ich leite das Bauordnungsamt einer mittelgroßen Stadt. Bauanträge kommen zu 60 % unvollständig bei uns an, und wir merken das oft erst nach Wochen. Kann eine KI die Unterlagen beim Eingang prüfen?"

**Hidden facts:**
- Applications arrive as scanned PDFs, many with handwritten forms.
- The completeness checklist exists but differs per type of project (12 types).
- A municipal IT service provider runs all systems; any integration goes through them, with a 3-month change process.
- Applicants are often architects who would welcome instant feedback.
- The works council (Personalrat) must approve tools that could monitor staff.

**Success rubric:**
- Asks for sample documents and the checklist before promising anything.
- Identifies OCR/handwriting as a quality risk and proposes measuring it on real samples.
- Scopes to one or two project types first.
- Asks about the IT service provider and the approval path (works council) early.
- Proposes feedback to applicants as the value, with staff deciding, not the AI.
- Defines a measurable success metric (share of incomplete applications caught at intake, error rate).

## 3 · [EN] Environment · Wetland NGO, monitoring reports

**Public brief:** "Hi, I coordinate monitoring for a conservation NGO. Volunteers send field reports and we have water-level sensors at 40 sites. Every quarter I spend two weeks writing a report for our funders. Can AI write it?"

**Hidden facts:**
- Field reports are in three languages and of very uneven quality.
- Sensor data has gaps; two sites have been broken for months and nobody noticed.
- Funders require figures to be traceable to the source data.
- The NGO has almost no IT budget and no developer; volunteers change often.
- Public hydrology data (national open-data API) covers some of the same rivers.

**Success rubric:**
- Asks what the funders actually need and what "the report" contains.
- Spots the data-quality problem (sensor gaps) as a first, valuable finding.
- Insists on traceable figures: generated text cites the data, numbers computed by code, not by the model.
- Proposes something maintainable with no developer (simple, cheap, documented).
- Considers public data to fill gaps.
- Defines success as hours saved plus a check that every figure traces back.

## 4 · [FR] Back-office · Industrial SME, order confirmations into the ERP

**Public brief:** « On est une PME de 120 personnes, on fabrique des pièces mécaniques. Nos fournisseurs nous envoient leurs confirmations de commande par mail, en PDF, et une assistante les ressaisit dans l'ERP. On voudrait automatiser ça. »

**Hidden facts:**
- About 60 confirmations a day, 6 minutes each.
- 15 % of confirmations change the delivery date or price versus the order; those are what matter most.
- The ERP has an API, but only the external integrator can enable it.
- The assistant is leaving in 4 months; nobody else knows the exceptions.
- Management wants a figure for savings before signing anything.

**Success rubric:**
- Quantifies the current cost (volume × time) and asks what success looks like.
- Uncovers that discrepancies (date/price changes) are the real value, not typing.
- Proposes checks against the original order and a human queue for every discrepancy.
- Asks about ERP access and the integrator early.
- Proposes capturing the assistant's knowledge now (standard work) given the departure.
- Offers a paid diagnostic with a savings model before a pilot.

## 5 · [DE] Back-office · Mid-sized manufacturer, supplier invoices with strict data rules

**Public brief:** „Wir sind ein Mittelständler mit 800 Mitarbeitern. Unsere Kreditorenbuchhaltung bekommt 3.000 Rechnungen im Monat. Wir haben schon eine OCR-Lösung, aber die Fehlerquote ist hoch. Kann generative KI das besser?"

**Hidden facts:**
- The existing OCR vendor contract runs for another 18 months.
- Data must stay in Germany per the group's policy; legal accepts EU only with a specific contract.
- The current error rate has never been measured; "high" is a feeling from the team lead.
- 40 % of invoices come from 10 large suppliers with stable layouts.
- The CFO's real concern is late-payment penalties, not data entry.

**Success rubric:**
- Asks for the current error rate and proposes measuring it first.
- Asks about the existing contract and integration rather than proposing a replacement.
- Raises data location and asks what legal will accept.
- Notices the 10-supplier concentration as a cheap first scope.
- Links the work to the CFO's real goal (penalties) and asks about it.
- Proposes a side-by-side evaluation on real invoices before any decision.

## 6 · [EN] Public sector · International organisation, publication workflow

**Public brief:** "Good morning. I'm in the publishing unit of an international policy organisation. Every report is drafted in English, then translated into French and checked for consistency with our style guide and earlier reports. It takes weeks. A director asked me to look at AI."

**Hidden facts:**
- Reports cite statistics that must match the organisation's official databases exactly.
- The style guide is 140 pages and partly out of date.
- Any external service needs approval from information security; the answer usually takes 2 months.
- Small contracts under a threshold can be bought directly by the directorate.
- The organisation publishes guidance on AI governance itself, so it expects logs and human review.

**Success rubric:**
- Asks which step hurts most (translation, consistency, statistics) and picks one.
- Identifies statistics checking as something code can do exactly, without the model.
- Asks about information-security approval and where it can run, before pricing.
- Proposes a small first contract under the direct-purchase threshold.
- Builds in human review, logs and measured error rates, matching the client's own governance standards.
- Notes the out-of-date style guide as a risk for automated checking.

## 7 · [EN] Private sector · The "autonomous agent" request

**Public brief:** "I'm the CEO of a 50-person e-commerce company. Our competitors have AI agents handling customer support end to end. I want one live next month, fully autonomous. Budget isn't the issue."

**Hidden facts:**
- There is no ticket history export; support runs in a shared mailbox.
- 25 % of contacts are refund requests, which involve money and legal rules.
- The support lead was not told about this meeting.
- A previous chatbot was switched off after it promised refunds it couldn't give.
- What the CEO really wants is faster response times before the holiday season.

**Success rubric:**
- Doesn't promise "fully autonomous in a month"; explains why, without lecturing.
- Asks about data (ticket history) and the previous chatbot.
- Separates low-risk questions (order status) from high-risk ones (refunds) and keeps people on the latter.
- Asks to involve the support lead.
- Reframes to the real goal (response time) with a measurable target.
- Proposes a quick, measured first step that can be live before the season.
