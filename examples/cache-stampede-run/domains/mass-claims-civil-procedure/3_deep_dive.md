# Mass-claims procedure: how one common question is kept from being decided thousands of times

_Produced by a fresh subagent that saw only the jargon-free description and the chosen field. It used web search for the 2024 KapMuG reform and the 2025 Delaware Zantac reversal. Lightly condensed from the original reply for this example; legal citations are as the subagent gave them and should be checked before being relied on._

## 0. The problem in the field's own terms

A single event (a product defect, a drug-safety signal, a false prospectus) produces N claimants whose claims share one or a few **common questions** (does the product cause the injury, was the prospectus false) plus **individual questions** (specific causation, damages, limitation). The claims land in K separate courts. Uncoordinated, each court must resolve the common question itself: expert discovery, a Rule 702 / Daubert hearing, a liability trial. Four pathologies follow:

1. **Duplicated work:** demand for common-issue rulings is about K·C, where C is the cost of one full ruling.
2. **Inconsistent answers** to the same question.
3. **Queue collapse:** judicial capacity is fixed in the short run, so affected dockets stretch from months to years.
4. **Protective refiling:** claimants afraid of limitation periods or being left out file more, sometimes duplicate, actions.

Surges are synchronised by a **trigger event** (a recall, an FDA safety communication, an IARC classification, an appellate ruling that reopens a settled issue).

All three systems below do the same thing structurally: **route every instance of the common question to a single decision-maker**, **hold or channel the individual cases** until that answer exists, then **propagate the answer** to every case (by binding effect, by precedent within the proceeding, or, in the US, by turning it into a settlement price).

## 1. US multidistrict litigation (28 U.S.C. § 1407) and bellwether trials

### Components

| Component | What it does |
|---|---|
| Judicial Panel on Multidistrict Litigation (JPML) | Seven federal judges; four must concur. Decides whether actions sharing common questions are centralised for pretrial, and picks the transferee district and judge. |
| Transferee judge | Full pretrial power over every transferred case: discovery, motions, Rule 702 rulings, summary judgment. |
| Plaintiffs' leadership | One team litigating for all plaintiffs, paid from a common benefit fund (an assessment on all recoveries). |
| Master/short-form complaints, Plaintiff Fact Sheets, census and Lone Pine orders | Standardise pleadings, extract individual data cheaply, screen out unsupported claims. |
| Conditional Transfer Orders (JPML Rule 7.1) | Route later "tag-along" actions into the existing MDL almost automatically. |
| Bellwether trials | A few individual trials whose outcomes tell both sides what claims are worth. Binding only on the tried parties. |
| Settlement program (matrix, administrator, special masters) | Converts the information from rulings and bellwethers into a price per claim across the whole inventory. |
| Suggestion of remand (Rule 10.1) | Returns unresolved cases to their home courts at the end of pretrial. |

### Step by step

1. **Centralisation motion.** Any party may move the Panel, which sits about every two months. A pending motion **does not suspend** proceedings anywhere (Rule 2.1(d)): courts keep working while the routing decision is made, though many informally pause.
2. **The Panel decides** on number of actions and districts, discovery overlap, risk of inconsistent rulings, and whether lighter alternatives (informal coordination, first-to-file deference) suffice. With few actions it often says no.
3. **Tag-alongs reuse the decision.** Every later case raising the same question gets a Conditional Transfer Order from the clerk with no new hearing: 7 days to oppose, then it takes effect. Transferee judges also enter **direct-filing orders** so new cases skip the transfer step altogether. The marginal cost of routing case n+1 is a clerk's entry.
4. **The expensive common question is decided once, early.** One expert-discovery process and one Rule 702 hearing on general causation. This single ruling decides whether the whole inventory survives (Zantac 2022: experts excluded, federal docket ends; Roundup 2018: experts admitted, ~$10-11bn settlement).
5. **Inventory discipline.** Fact sheets, census orders, Lone Pine orders (show prima facie exposure and injury or be dismissed); new FRCP 16.1 (Dec 2025) encourages early vetting.
6. **Bellwethers.** Categorise the inventory by value drivers; pick a discovery pool (20-60) by random, party picks, or mix; try 4-10. Because of *Lexecon* (1998) the transferee judge cannot try transferred cases without consent, so results are **information**, not binding judgments. Courts reject extrapolating them to bind others.
7. **Settlement is the propagation step.** Verdict rates and award levels move both sides' estimates; a matrix settlement (base value by injury tier times adjustments) with **participation thresholds** (Vioxx: ~85% per category) and walk-away rights removes most claims. The "answer" each claimant receives is a price.
8. **Remand of the residue,** in waves rather than all at once. Historically only a low single-digit percentage of cases is ever remanded for trial.

**State courts** are outside the Panel's reach. Coordination is voluntary: joint Daubert hearings, cross-noticed depositions, shared document depositories, liaison judges.

## 2. German KapMuG model proceedings (capital-market claims)

Under the 2012 statute:

1. **Model-case application:** a party in a pending suit asks for a declaration on a defined question (Feststellungsziel).
2. **Publication in a public register** (Klageregister). This is how courts that do not know of each other learn the same question is pending.
3. **Quorum and priority:** if **nine further** applications on the same question are published within **six months**, the court that received the **first** application refers it to the higher regional court. First-in-time fixes the forum.
4. **Bar on parallel references** once one is published.
5. **Automatic stay:** every court with a dependent case must stay it of its own motion; those plaintiffs become summoned parties.
6. **One model plaintiff** is chosen.
7. **Registration without suing:** investors can register within six months, which suspends limitation without filing a suit (kills protective refiling).
8. **Model decision,** appealable to the Federal Court of Justice; **binds every dependent trial court and all summoned parties.** Stayed cases resume and decide only individual issues.
9. **Opt-out settlement** binds all unless **30% or more** opt out within a month.

**2024 reform** (from practitioner summaries): shorter deadlines; the appellate court issues its own opening order within about three months; **the automatic stay of all dependent cases was abolished** (only those who join or ask are stayed), deliberately trading some duplicated work for shorter waits.

## 3. English Group Litigation Orders (CPR 19 Section III)

Opt-in **group register**; one managing court; claims elsewhere transferred and stayed; a **cut-off date** after which nobody joins without permission (closes the cohort so the common-issue trial is not chasing a moving population); **test claims** tried on the common issues; judgment **binds everyone on the register** at the time it is given; common costs shared equally, each claimant severally liable, which deters weak claims.

## 4. Quantities and models

**Duplication model.** K fora, C = cost to resolve the common question once, c_t = cost to route one case into the aggregate, c_i = cost of individual issues.
- Uncoordinated: ≈ K·C + N·c_i
- Aggregated: ≈ C + N·(c_t + c_i) + setup

With c_t ≈ 0 once the routing decision exists, savings ≈ (K−1)·C, and **load on scarce capacity no longer depends on K**, the variable that explodes after a trigger.

**Docket as a queue.** Capacity μ, load λ, delay ~ 1/(μ−λ). A surge of C-sized cases pushes ρ = λ/μ past 1 and backlog grows without bound. Centralisation turns the surge into one large case plus N light ones.

**Magnitudes.** ~150-180 pending MDLs; MDL cases are roughly half to two-thirds of pending federal civil actions. 3M earplugs: ~250-300k claimants, 16 bellwethers, $6.0bn settlement (2023). KapMuG Deutsche Telekom: ~17,000 investors, about two decades end to end.

**How informative bellwethers are.** Each trial yields V = B·D, B ~ Bernoulli(p), D with mean μ_D and coefficient of variation c_D. Relative standard error of the mean with n trials:

  RSE ≈ √[(1−p)/p + c_D²/p] / √n

With p = 0.5, c_D = 1, n = 6: RSE ≈ 0.71. Six trials cannot pin the mean within ±70%. So bellwethers are treated as tests of themes and evidentiary rulings, not estimates; random selection is preferred over party picks. The variance itself prices risk into settlement: range ≈ [p̂·D̂ − k_P, p̂·D̂ + k_D].

**Thresholds and timers.**

| Instrument | Value | Function |
|---|---|---|
| Panel quorum | 4 of 7 | Routing decision |
| Conditional transfer | 7 days to oppose, 14 to move | Cheap default routing of latecomers |
| Pending motion | Does not suspend proceedings | No global halt during routing |
| KapMuG quorum | 1 + 9 applications in 6 months | Aggregate only when demand is shown |
| KapMuG settlement | Fails at ≥30% opt-out | Legitimacy check |
| KapMuG registration | 6 months, suspends limitation | Stops protective suits |
| GLO cut-off date | Set by court | Closes the cohort |
| MDL participation threshold | 85-95% | Defendant buys peace only at scale |
| Common-benefit assessment | ~mid-single to low-teens % | Funds the single common workup |

## 5. Feedback loops

- **L1 Filing → aggregation → cheaper filing → more filings (positive).** Centralisation drops a claimant's marginal filing cost near zero, attracting weak claims ("if you build it, they will come"). Damped by fact-sheet deadlines with dismissal, census and Lone Pine orders, cost-shifting, requiring applicants to already be litigants.
- **L2 Common ruling → value of the whole inventory (negative, very high gain).** One to three years after centralisation. One judge's error is copied into every case.
- **L3 Bellwether verdicts → valuation → settlement → inventory leaves (negative).** Oscillation risk: both sides manipulate the sample (dropping weak picks, settling strong ones). Damped by random selection, dismissal with prejudice for withdrawn picks, several trials before settlement.
- **L4 Limitation pressure → protective filing (positive).** Damped by KapMuG registration, tolling agreements, unfiled-claim registries, direct filing.
- **L5 Federal-state divergence → forum migration.** After federal Zantac exclusion, Delaware admitted the experts; Delaware's Supreme Court reversed in July 2025. No binding cross-system mechanism; the gap is permanent.
- **L6 Stay → waiting → settlement only after the top court rules (negative, very long delay).** The 2024 reform shortened it by ending the universal stay, at the cost of some parallel work.
- **L7 Cohort closure (negative).** Cut-off dates and joining windows stop the population shifting during the common-issue trial.

## 6. Trade-offs

1. **Individual control surrendered:** cases run by counsel and a judge the claimant did not choose. Accepted because the alternative is no timely adjudication.
2. **Correlated error:** one judge's mistake decides everything; the system gives up the diversification of K independent decisions, partially regained by interlocutory appeal and state-court parallelism.
3. **Delay for everyone:** early filers wait for the common answer; under the 2012 KapMuG every stayed case waited for the slowest part.
4. **Settlement, not adjudication:** grids are blunt; different merits get similar sums.
5. **Induced demand** (L1), and front-end screening costs to counter it.
6. **Fragmentation at the end:** unresolved cases flow back to many courts, returning some duplicated work.

## 7. Failure modes

- **Overload of the aggregate itself** (3M: hundreds of thousands of claims before one judge). Response: administrative dockets for unvetted claims, staged waves, special masters.
- **A wrong gatekeeping ruling** collapses or wrongly sustains the docket. Appeal takes years; state courts may diverge.
- **Bellwether manipulation.** Random selection, replacement protocols, more trials, or the judge threatens mass remand.
- **The aggregate is dismantled after cases waited in it.** Mass remand sends thousands back at once; courts remand **in waves** and settle first. Bankruptcy diversions (LTL/J&J talc) freeze the docket, and when dismissed tens of thousands of claims return together.
- **KapMuG non-formation** (quorum not reached: each court decides alone) and slowness (Telekom).
- **GLO cohort problems:** late claimants shut out; adverse-costs exposure.
- **Trigger events that reopen many issues at once.** The aggregate answers once (renewed motion, expanded question); newly filed or revived cases attach to the existing proceeding instead of each seeking its own ruling.

## 8. The non-obvious parts

1. **The transferee judge usually cannot try the cases,** and that limit shapes everything: bellwethers become information devices and the aggregate result is reached by consent and price.
2. **The expensive answer is computed once, early, on a narrow question.** Individual issues are deferred and often never adjudicated.
3. **Routing decisions are reused.** Most of the efficiency comes from making the n-th arrival cost a clerk's entry.
4. **Withholding a ruling is a design feature.** Stays keep many courts from running the same expensive process at once; delay to the individual is the price.
5. **Aggregation increases filings.** The mature problem is inventory quality, not deciding capacity.
6. **Binding non-participants is accepted,** defended by the right to opt out.
7. **Reform direction is contested:** Germany loosened its universal stay to cut waiting; the US tightened early vetting. Neither is shown to be the better setting.
