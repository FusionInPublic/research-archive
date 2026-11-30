# Fusion in Public launch questions

Could a fusion plant sell electricity reliably enough, and at a price low enough, to earn its place on the grid? These 50 leads break that question into pieces a contributor can check. An answer that rules out an assumption, identifies a missing measurement, or shows when an idea stops paying can move the project forward.

[Get an assignment from Fusion in Public](https://fusioninpublic.com/join.txt) · [Machine-readable launch briefs](launch/briefs.json)

## Where to begin

| Start with one check | What the next contributor can do with it |
| --- | --- |
| [L01](#l01) traces electricity through the proposed ARC tokamak to the plant meter. | [L20](#l20) tests how much power the plant could spare if driving current took more electricity. |
| [L11](#l11) separates restart time from the time spent doing maintenance. | [L12](#l12) finds the repair step worth shortening. [L19](#l19) puts a ceiling on what longer-lived components are worth. |
| [L29](#l29) asks if a stellarator kept heat and exhaust under control at the same time. | [L35](#l35) tests whether another machine's measurements can support the same conclusion. |
| [L36](#l36) traces the difference between an inertial-fusion shot and electricity sold. | [L37](#l37) checks what the driver experiment measured. [L38](#l38) asks how efficient a power plant's driver would need to be. |
| [L43](#l43) asks what electrical recovery a pulsed machine could show from storage alone. | [L45](#l45) checks the whole run, including imports between pulses. |
| [L49](#l49) asks what it takes to be ready for a second magnetized-target cycle. | A missing reset measurement gives a lab one specific observation to collect. |

## Reading a brief

Pick one lead and return the artifact it asks for, along with source locations, assumptions, units and a way for someone else to repeat the check. Keep measured values, design estimates and hypothetical cases labeled. For example, a trial on a replaceable part may justify a sensitivity calculation while leaving its service life in a power plant unknown.

**Reproduce** rebuilds a published result another task needs. **Stress-test** changes an assumption or tries a result against independent evidence. **Explore** asks where a decision changes, including cases where the evidence cannot distinguish the options. **Public groundwork** identifies a useful result contributors can produce now and the measurement needed for the stronger claim.

The live bank first offers these leads for scoping. A scoper turns a bounded part into a separately checkable task. The *builds on* links suggest useful evidence to reuse as it arrives. If an upstream result is missing, downstream work can report a conditional bound. A lead, a submitted answer and an independently reviewed result have different statuses.

## Electricity, grid and cost

<a name="l01"></a>

### L01 · Can an outsider close ARC’s published electricity balance at the plant fence?

*Reproduce* · [Live lead](https://fusioninpublic.com/api/proposals/q-edbb06e9459e73241f256130)

**Decision** — Set the accounting boundary every later comparison must use.

**Start** — Use the ARC conceptual design’s reference operating point, power conversion assumptions and electrical loads. [ARC design study](https://arxiv.org/abs/1409.3540)

**Return** — Return one signed MW ledger from thermal output to net export. Label every entry quoted, derived or missing. Compare the residual with the rounding of the source values. Carry an unresolved residual forward as a range.

**Access** — **Public now.** This tests consistency of the design estimate. A measured plant balance would require synchronized import and export meters.

**Can start independently.**

<a name="l02"></a>

### L02 · Can a pulsed plant promise constant delivery through one dwell without quietly emptying storage?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-63df2ff5eddc77792838217c)

**Decision** — Decide whether firm delivery survives an entire repeatable cycle.

**Start** — Take the burn, dwell and turbine-output assumptions of one published EU DEMO balance-of-plant case. Keep that case’s thermal and electrical boundaries distinct. [EU DEMO pulsed balance-of-plant study](https://www.sciencedirect.com/science/article/pii/S092037962500362X) · [DEMO thermal-storage study](https://publikationen.bibliothek.kit.edu/1000173503/154182428)

**Return** — Deliver a one-cycle time series, the minimum usable storage for one stated constant export, and its starting and ending charge. Include a lossy case. If the end charge falls, lower the export until the cycle closes.

**Access** — **Public model.** Use reported curves or digitize them with an error bound. Plant-scale storage losses remain a measurement need.

**Builds on** — [L01](#l01)

<a name="l03"></a>

### L03 · How much could hourly averaging understate the grid connection a pulsed plant needs?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-46ecbeea8cc6f11c88f16952)

**Decision** — Choose whether an hourly grid study is adequate for interconnection screening.

**Start** — Take one published pulse/dwell case and one hour that spans its transition. Bound any unreported auxiliary restart load explicitly. [EU DEMO pulsed balance-of-plant study](https://www.sciencedirect.com/science/article/pii/S092037962500362X) · [Schwartz et al., grid value](https://arxiv.org/abs/2209.09373)

**Return** — Deliver peak import, peak export and hourly net power at the same meter. Give two sub-hourly profiles consistent with the hourly value. If peak import is unbounded by the published evidence, name the missing meter channel.

**Access** — **Public groundwork.** Compute the identifiability bound now. Sizing an actual connection requires a time-resolved facility meter trace and its averaging interval.

**Builds on** — [L02](#l02)

<a name="l04"></a>

### L04 · Does the best season for maintenance survive a change of grid scenario?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-795420183298c3cb4f209746)

**Decision** — Decide whether spring maintenance belongs in the reference revenue case.

**Start** — Use one plant and equal-length outage from the authors’ archived maintenance study. Select two named electricity-system scenarios before inspecting the answer. [Schwartz et al., maintenance value](https://arxiv.org/abs/2405.01514)

**Return** — Rank start months by lost value in each scenario, with the two best months and their gap. If the ranking changes or the gap is smaller than data resolution, carry a window of months into scheduling.

**Access** — **Public now.** Use archived scenario outputs. This estimates system value in the modeled grid, not a future market payment.

**Can start independently.**

<a name="l05"></a>

### L05 · When does splitting a replacement outage into two visits stop paying?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-f864ec3dcab9dfe0fbd34864)

**Decision** — Choose one long shutdown or two shorter visits for the next scheduling study.

**Start** — Use one published case favoring split maintenance. Add the same independently stated restart cost to each visit. [Schwartz et al., maintenance value](https://arxiv.org/abs/2405.01514) · [DEMO remote-maintenance assessment](https://arxiv.org/abs/1309.7194)

**Return** — Solve for the extra cost per restart that erases the advantage. Report the units, the equal-service assumption and whether any nonnegative crossover exists. Pass the threshold to the maintenance team.

**Access** — **Public model.** A sensitivity curve is possible now. Choosing the schedule requires facility evidence on recommissioning hours and cost.

**Builds on** — [L04](#l04)

<a name="l06"></a>

### L06 · Does the capital cost a grid can support move more with plant performance or with competing clean generation?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-faf51085471d6c747297057d)

**Decision** — Prioritize engineering work against uncertainty in the market it must serve.

**Start** — Choose one fusion deployment level in Schwartz et al. Select two published competitor-cost cases and one reported change in fusion operating parameters. [Schwartz et al., grid value](https://arxiv.org/abs/2209.09373)

**Return** — Reproduce the reference allowable capital cost, then compare the two one-at-a-time shifts in common dollars per net kW. If competitor assumptions dominate, report separate targets for the two grids.

**Access** — **Public now.** Use the paper’s linked data archive and name the geography, penetration level, currency year and plant boundary.

**Builds on** — [L01](#l01)

<a name="l07"></a>

### L07 · How long a construction delay consumes the headroom in one fusion cost case?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-89000fc2eff85866a425cc5d)

**Decision** — Decide whether schedule evidence deserves priority over further component cost reductions.

**Start** — Select one PyFECONS magnetic reference case and one compatible grid cost ceiling. Put both on the same net-kW and currency-year basis. [PyFECONS reference models](https://github.com/Woodruff-Scientific-Ltd/PyFECONS) · [Schwartz et al., grid value](https://arxiv.org/abs/2209.09373)

**Return** — Apply one stated draw schedule and real financing rate. Return the delay at which financed cost crosses the ceiling, plus an alternative draw schedule. If the base case is already above it, report zero headroom.

**Access** — **Public model.** Financing inputs are scenarios. A developer cash-flow schedule would replace them in a plant-specific decision.

**Builds on** — [L01](#l01), [L06](#l06)

<a name="l08"></a>

### L08 · Is a major component replacement charged exactly once in a reference electricity cost?

*Reproduce* · [Live lead](https://fusioninpublic.com/api/proposals/q-a3cc1de68073310a7430cd05)

**Decision** — Decide which cost accounts to carry into every lifetime comparison.

**Start** — Trace one first-wall or blanket replacement through one named PyFECONS example. Pin the code revision, operating life and replacement interval. [PyFECONS reference models](https://github.com/Woodruff-Scientific-Ltd/PyFECONS)

**Return** — Return the ledger entries and run with the replacement price set to zero. Compare the discounted cost difference with a hand calculation for the same dates. Report double counting or an omitted charge if the two disagree.

**Access** — **Public now.** Model inputs and source code suffice. Keep lost generation in the energy denominator separate from the purchased replacement.

**Can start independently.**

<a name="l09"></a>

### L09 · How much output could a steam-cycle fusion plant lose on a hot day if it must save cooling water?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-c597324ed6013fc29f1be748)

**Decision** — Decide whether one candidate site needs a cooling study before claiming dependable summer capacity.

**Start** — Select one published wet-to-dry cooling retrofit case and ARC’s thermal-to-electric boundary. State the ambient condition and why the analogue might transfer. [Texas cooling retrofit study](https://doi.org/10.1088/1748-9326/11/10/104004) · [ARC design study](https://arxiv.org/abs/1409.3540)

**Return** — Bound summer net MW and water saved under the analogue’s penalty, with a no-transfer case. Identify the condenser or climate mismatch that would invalidate the bound. Do not transfer the fossil plant’s fuel costs.

**Access** — **Public groundwork.** Use the analogue for a screening range. A site decision needs a local weather series and the proposed condenser’s measured or guaranteed performance curve.

**Builds on** — [L01](#l01)

<a name="l10"></a>

### L10 · Which of two uncertainties could actually reverse the commercial decision in the reference case?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-7315da733229b407e2d4f472)

**Decision** — Choose the next measurement to fund before refining a full plant model.

**Start** — Use one compatible net-kW cost ceiling and cost case. Vary only net export and availability over independently justified ranges. [Schwartz et al., grid value](https://arxiv.org/abs/2209.09373) · [PyFECONS reference models](https://github.com/Woodruff-Scientific-Ltd/PyFECONS)

**Return** — Deliver a two-by-two decision table and the break-even boundary. If all four cases miss the ceiling, stop refining those two uncertainties for this design. If the verdict changes, name the measurement that separates the cases.

**Access** — **Public model.** A screening decision is possible with stated ranges. Report model and market uncertainty separately.

**Builds on** — [L01](#l01), [L06](#l06), [L08](#l08)

## Availability, components and fuel

<a name="l11"></a>

### L11 · How much of an observed shutdown is spent returning the machine to service?

*Reproduce* · [Live lead](https://fusioninpublic.com/api/proposals/q-c35adf7f3b1c3783ad02e9b3)

**Decision** — Decide whether restart time needs its own line in a fusion availability budget.

**Start** — Select one identified JET shutdown from Table I of the JET operating-reliability paper. Separate the stated shutdown and commissioning intervals. [JET operating-reliability study](https://scipub.euro-fusion.org/wp-content/uploads/eurofusion/NJOCCPR18_19545_submitted-4.pdf)

**Return** — Build one calendar strip and calculate the recommissioning fraction under both plausible denominator conventions. Mark experiment-only activities. Hand off a transferable range and an explicit list of excluded days.

**Access** — **Public now.** The paper supports this historical case. A power plant restart allowance still needs its own commissioning plan.

**Can start independently.**

<a name="l12"></a>

### L12 · Which single step controls the duration of a remote replacement outage?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-3d4d521a85eb30dc84235663)

**Decision** — Choose the operation whose rehearsal would most improve confidence in downtime.

**Start** — Rebuild one DEMO replacement sequence from the pre-conceptual study using its stated resources and dependencies. Use JET experience to flag assumed steps. [DEMO remote-maintenance assessment](https://arxiv.org/abs/1309.7194) · [JET remote tile-exchange experience](https://scipub.euro-fusion.org/archives/jet-archive/operational-experience-from-the-jet-remote-handling-tile-exchange)

**Return** — Deliver a precedence diagram and the change in total days when the three longest steps are each shortened by 20% in isolation. If a shorter step controls completion, identify the shared resource that makes it critical.

**Access** — **Public model.** If times are aggregated, bound the two admissible orderings and identify the task-level timestamps needed from a remote-handling rehearsal.

**Builds on** — [L11](#l11)

<a name="l13"></a>

### L13 · Would a second remote-handling team shorten an outage if both teams share the same access equipment?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-5e4b6d0f0aa20ddc19a34abf)

**Decision** — Decide whether to study a second work front or invest in removing a shared bottleneck.

**Start** — Start from one replacement sequence with a common port, cask or transfer path. Keep the original workload fixed. [DEMO remote-maintenance assessment](https://arxiv.org/abs/1309.7194)

**Return** — Compare one team, two unconstrained teams and two teams sharing the resource. Report days saved and the resource occupancy at which the extra team ceases to help.

**Access** — **Public groundwork.** A scheduling bound is public. An actual productivity claim needs occupancy and handoff logs from one representative mock-up.

**Builds on** — [L12](#l12)

<a name="l14"></a>

### L14 · How much planned availability is lost if two nominally independent outages share a cause?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-0562e010faf5a3d1f134013a)

**Decision** — Decide whether the reference plant model needs a common-cause outage term.

**Start** — Select two subsystems in one PROCESS availability case. Use JET’s fault categories to motivate one shared support service, without treating JET rates as reactor rates. [PROCESS availability model](https://ukaea.github.io/PROCESS/eng-models/plant-availability/) · [JET operating-reliability study](https://scipub.euro-fusion.org/wp-content/uploads/eurofusion/NJOCCPR18_19545_submitted-4.pdf)

**Return** — Hold marginal outage days fixed. Compare independent timing, maximal overlap and an explicit common-service outage. Report annual lost MWh in each case and which event timestamps would distinguish them.

**Access** — **Public model.** Bounds are available now. Estimating the correlation needs overlap-resolved event and recovery logs.

**Builds on** — [L01](#l01), [L11](#l11)

<a name="l15"></a>

### L15 · Can a short-cycle tungsten qualification test bound damage under longer heat exposure?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-f06e6508ccce26d6e79aedf3)

**Decision** — Decide whether the short-cycle test can support a replacement interval.

**Start** — Select one comparable pair of short- and long-pulse monoblock tests in the creep-fatigue study. Match reported material and loading conditions as closely as the evidence permits. [Long-pulse monoblock tests](https://iris.enea.it/bitstream/20.500.12079/82347/1/Long-pulse%20high%20heat%20flux%20testing%20of%20tungsten%20monoblock%20target%20mock-ups%20for%20investigation%20of%20creep%20fatigue%20interaction.pdf)

**Return** — Return a two-row exposure and inspection table with cycle counts, dwell time and damage criterion. Treat specimens still intact at test end as lower bounds. If dwell time changes the damage mode, retire a cycle-count-only lifetime rule for that regime.

**Access** — **Public evidence.** Compare the reported tests now. A plant lifetime estimate needs service-representative exposure and a defined inspection threshold.

**Can start independently.**

<a name="l16"></a>

### L16 · Can the available inspection evidence distinguish a harmless indication from damage that warrants replacement?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-2ce1eed2623863f6193e7992)

**Decision** — Decide whether condition-based maintenance could reduce unnecessary outages.

**Start** — Use a single published ultrasonic inspection series for tungsten monoblocks and its corresponding destructive or post-test observations. [Post-test ultrasonic inspection study](https://pure.mpg.de/rest/items/item_3155145/component/file_3156270/content) · [Long-pulse monoblock tests](https://iris.enea.it/bitstream/20.500.12079/82347/1/Long-pulse%20high%20heat%20flux%20testing%20of%20tungsten%20monoblock%20target%20mock-ups%20for%20investigation%20of%20creep%20fatigue%20interaction.pdf)

**Return** — Match specimen IDs and tabulate indication versus observed damage. Give false-negative bounds including uninspected specimens. If labels cannot be paired, return the minimum blinded coupon study needed to estimate a miss rate.

**Access** — **Public groundwork.** Published images can establish the pairing audit. A defensible fleet miss rate requires a representative blinded sample and ground truth.

**Builds on** — [L15](#l15)

<a name="l17"></a>

### L17 · Which retired component creates the largest temporary storage obligation under one DEMO waste scenario?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-917f7fe26ca5879caa02b538)

**Decision** — Determine whether storage capacity or disposal cost belongs on the replacement critical path.

**Start** — Take one DEMO component group and the authors’ stated cooling-time or classification scenarios. Use the same material composition and declared classification scheme throughout. [DEMO waste and decay-heat study](https://scientific-publications.ukaea.uk/papers/activation-decay-heat-and-waste-classification-studies-of-the-european-demo-concept/)

**Return** — Calculate retired volume awaiting the chosen route across two replacement schedules. Return a volume-versus-time envelope and state when a class or route is unspecified. Treat published classifications as scenario assumptions.

**Access** — **Public model.** A site-specific decision requires component assays, packing factors and the receiving facility’s acceptance criteria.

**Builds on** — [L08](#l08), [L12](#l12)

<a name="l18"></a>

### L18 · After a planned D–T plant outage, can the reference fuel account support the assumed restart date?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-32b2b866b5172ed88029850c)

**Decision** — Decide whether fuel availability must extend the commercial outage allowance.

**Start** — Use the STEP fuel-cycle paper’s published plant-level inventory boundary. Hold the published plant concept fixed and examine one shutdown/restart interval. [STEP fuel-cycle study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11423675/)

**Return** — Deliver an aggregate inventory-versus-time ledger with inaccessible stock separated from stock available at restart. If public data cannot bound that distinction, report the minimum available-stock measurement needed to decide.

**Access** — **Public groundwork.** Use aggregate quantities or bounds only. Confirming the restart claim needs time-stamped site inventory and release-to-service records.

**Builds on** — [L11](#l11)

<a name="l19"></a>

### L19 · Does a tougher component earn back its price once the downtime it avoids is counted?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-a38120cfa3b4b56b6007eb0d)

**Decision** — Choose between a longer-life component and a cheaper, more frequent replacement.

**Start** — Take one reference replacement with the same net output and outage season in both alternatives. Keep its service life a range wherever qualification is incomplete. [Schwartz et al., maintenance value](https://arxiv.org/abs/2405.01514) · [PyFECONS reference models](https://github.com/Woodruff-Scientific-Ltd/PyFECONS)

**Return** — Return the break-even purchase-price premium per replacement and its sensitivity to actual restart days. If even the optimistic life bound cannot recover a quoted premium, drop that option for this case.

**Access** — **Public model.** A threshold can be calculated now. A procurement decision needs a supplier quote and a lifetime distribution with end-of-test survivors retained.

**Builds on** — [L05](#l05), [L08](#l08), [L12](#l12), [L15](#l15)

## Tokamaks

<a name="l20"></a>

### L20 · How much electrical margin does ARC lose if current-drive wall-plug efficiency falls short?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-ca017e8238e0bfe981f49358)

**Decision** — Decide whether to prioritize an efficiency demonstration for steady-state tokamak operation.

**Start** — Take ARC’s reference current-drive power at the plasma and its assumed wall-plug conversion. Keep plasma demand and all other loads fixed. [ARC design study](https://arxiv.org/abs/1409.3540)

**Return** — Sweep only this efficiency. Return net export versus efficiency and the efficiency at which a stated export commitment is missed. Check the published case before using the curve.

**Access** — **Public model.** A reference sensitivity is possible now. Transfer to an actual installation needs metered supply power and delivered power at the same operating point.

**Builds on** — [L01](#l01)

<a name="l21"></a>

### L21 · Does the public STEP flat-top case contain enough information to infer electricity drawn by its heating system?

*Reproduce* · [Live lead](https://fusioninpublic.com/api/proposals/q-6f13f2dba72073b485bf4a51)

**Decision** — Decide whether this operating point can enter a plant-level power comparison.

**Start** — Use one OpenSTEP flat-top release. Record its dataset identifier and trace one heating channel from the published core-source data to the machine boundary. [UKAEA OpenSTEP release](https://github.com/ukaea/OpenSTEP) · [ARC design study](https://arxiv.org/abs/1409.3540)

**Return** — Return an input-to-plasma power map with units. Integrate the source using the documented volume convention, then identify each additional efficiency needed to infer wall demand. If wall power is unidentified, publish only the bound supported by the release.

**Access** — **Public now.** The data-coverage audit can finish from the release. An absolute electrical draw needs a traceable efficiency or a measured supply channel.

**Builds on** — [L01](#l01), [L20](#l20)

<a name="l22"></a>

### L22 · Does the apparent Super-X heat-load advantage survive matching the upstream plasma conditions?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-c8416cc2cf6db91061c3279f)

**Decision** — Decide whether to prioritize an expanded divertor in a compact tokamak study.

**Start** — Use one MAST-U conventional versus Super-X pair from the authors’ comparison. Match input power and upstream density within stated uncertainties. [MAST-U Super-X measurements](https://scientific-publications.ukaea.uk/papers/initial-observations-of-divertor-heat-flux-mitigation-in-the-super-x-divertor-configuration-in-mast-upgrade/)

**Return** — Return peak target heat-flux ratio with and without matching, propagation of digitization error, and the unmatched variable with greatest leverage. If comparable intervals cannot be found, withdraw the quantitative transfer claim.

**Access** — **Public evidence.** Published figures support a bounded pair. Resolving a residual mismatch requires synchronized upstream and infrared traces for both configurations.

**Can start independently.**

<a name="l23"></a>

### L23 · Does an edge model that fits an upstream measurement also predict the divertor on the other field direction?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-cc5684c94df68764c115479f)

**Decision** — Decide whether a simulation can be used as evidence for exhaust loads away from its calibration case.

**Start** — Use one TCV-X21 v2 simulation and one target ion-saturation-current profile in each field direction. Use the same upstream profile and registration rule in both configurations. [TCV-X21 v2 data and software](https://zenodo.org/records/10841179)

**Return** — Return a held-out profile plot and uncertainty-normalized residual against a no-change baseline. If the baseline wins, stop using this model for that observable and field reversal without new validation.

**Access** — **Public now.** Record file digests, probe location and the sign convention. Missing coverage on one side is itself a limit on this transfer test.

**Can start independently.**

<a name="l24"></a>

### L24 · Does a disruption warning trained on one tokamak retain useful warning time on another?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-a93185648f21e30841643b70)

**Decision** — Decide whether to transfer a published detector or reserve target-machine calibration data.

**Start** — Choose one published source-to-target transfer pair. Fix a false-alarm operating point and a minimum warning time before reading the target result. [Cross-machine disruption-transfer study](https://www.nature.com/articles/s42005-023-01296-9)

**Return** — Return the source and target timely-detection rates at the matched operating point. If the paper reports only a threshold-free score, bound what that permits and identify the missing shot-level predictions rather than claiming transfer.

**Access** — **Public groundwork.** Published curves can bound performance. A fresh test needs held-out shot labels, scores and warning timestamps on the target machine.

**Can start independently.**

<a name="l25"></a>

### L25 · At what disruption frequency would a warning system trigger more unnecessary stops than useful interventions?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-61444a600666e7494c43abf2)

**Decision** — Decide whether a promising detector warrants an operational trial on a quieter machine.

**Start** — Use one target operating point from lead 24 and a documented range of event frequencies. Count outcomes per 1,000 discharges. [Cross-machine disruption-transfer study](https://www.nature.com/articles/s42005-023-01296-9) · [JET disruption survey](https://scipub.euro-fusion.org/archives/jet-archive/survey-into-the-occurence-of-disruptions-and-their-root-causes-at-jet)

**Return** — Return the crossover event frequency and a confusion table at each end of the range. Add one scenario with different hours lost per true and false intervention. If false stops dominate throughout, suspend the trial at that threshold.

**Access** — **Public model.** Use published rates or explicit bounds. A real decision needs plant-relevant event prevalence and restart cost.

**Builds on** — [L24](#l24), [L11](#l11)

<a name="l26"></a>

### L26 · Does a frozen plasma-forecast baseline beat simple persistence on a later MAST campaign?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-08ca5a10eea40865a8a6f3da)

**Decision** — Decide whether a more complex predictor earns deployment work before adding new sensors.

**Start** — Use one short-horizon magnetic forecasting task in TokaMark. Freeze preprocessing and a linear baseline on earlier campaigns. Hold out one later campaign from all fitting. [TokaMark paper, pinned v1](https://arxiv.org/html/2602.10132v1) · [TokaMark data release](https://huggingface.co/datasets/UKAEA-IBM-STFC/tokamark-v1)

**Return** — Return paired shot-level errors for the frozen model and last-value baseline, with a shot-bootstrap interval. If the improvement interval includes zero, retain persistence for this task. A missing checkpoint is a reproducibility result.

**Access** — **Public now.** Use at most 40 earlier and 20 later eligible shots. Record shot IDs, exclusions and sample size; keep all windows from each shot in the same split.

**Can start independently.**

<a name="l27"></a>

### L27 · Can a model-coil joint-loss measurement support the cryogenic load assumed in a power-plant study?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-de395f24c5f3768a86801bfb)

**Decision** — Decide whether to buy down uncertainty in magnet auxiliary power.

**Start** — Take the reported model-coil joint-resistance range at one matched current and temperature. Treat the count and current of plant joints as explicit scenario inputs. [SPARC model-coil test program](https://arxiv.org/abs/2308.12301) · [ARC design study](https://arxiv.org/abs/1409.3540)

**Return** — Return cold watts per joint and a bounded plant electrical penalty using a stated refrigeration coefficient. Report where the model-coil joint geometry or temperature breaks the comparison. Do not count cold watts as electrical watts.

**Access** — **Public model.** The transfer calculation is public. A plant estimate needs representative joint resistance and refrigerator wall-power measurements at the same load.

**Builds on** — [L01](#l01)

<a name="l28"></a>

### L28 · How many successful reconnects would justify assuming demountable magnets shorten a replacement outage?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-c02a27e7693f0603812144a8)

**Decision** — Decide whether remount reliability or nominal disassembly speed should drive the next mock-up.

**Start** — Use one ARC maintenance concept. Compare a nominal time saving with a documented or clearly assumed time to diagnose, warm up and remake a bad connection. [ARC design study](https://arxiv.org/abs/1409.3540) · [SPARC model-coil test program](https://arxiv.org/abs/2308.12301)

**Return** — Return maximum tolerable failure probability per reconnection and the number of zero-failure trials needed for a one-sided 95% upper bound below it. Show the consequence of correlated failures across a batch.

**Access** — **Public groundwork.** The reliability target can be calculated now. Qualifying it needs repeated representative disconnect/reconnect tests, with failed attempts logged.

**Builds on** — [L12](#l12), [L27](#l27)

## Stellarators

<a name="l29"></a>

### L29 · Does the long detached interval reported on W7-X satisfy heat removal and exhaust at the same time?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-6ee338a1e5b1da287cddae5b)

**Decision** — Decide whether to use that interval as an integrated exhaust benchmark.

**Start** — Choose one reported discharge. Align the target heat-load, particle exhaust and confinement indicators on the same time axis and use the authors’ regime definitions. [W7-X integrated exhaust results](https://arxiv.org/abs/2105.04002) · [W7-X dissipative-divertor experiment](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.123.025002)

**Return** — Return their overlap duration, limited by the slowest diagnostic, and the duration inferred by looking at the best indicator alone. If clocks or exclusions cannot be aligned, publish the missing synchronization requirement.

**Access** — **Public evidence.** Digitize the published traces with timing uncertainty. An exact overlap needs the synchronized diagnostic data.

**Can start independently.**

<a name="l30"></a>

### L30 · Is the W7-X transport advantage still identifiable once the measured profile uncertainties are carried through?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-4d62d8fbb2772acb44a4a973)

**Decision** — Decide whether to invest effort in a higher-fidelity transport reconstruction.

**Start** — Choose one published optimized-versus-comparator transport comparison evaluated on the same measured profiles. Restrict the test to one radial region. [W7-X transport comparison](https://www.nature.com/articles/s41586-021-03687-w)

**Return** — Return a digitized comparison and repeat at the reported uncertainty extremes. If only nominal curves are published, bound the perturbation needed to reverse their ordering and request the profile covariance.

**Access** — **Public groundwork.** The figure and stated assumptions support a sensitivity check. A resolved uncertainty interval may require the authors’ profile ensembles.

**Can start independently.**

<a name="l31"></a>

### L31 · Can the TJ-II transition timing be recovered from its deposited figure data without choosing a threshold after seeing the answer?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-3e0189dfa24117dabca594c2)

**Decision** — Decide whether this dataset can support a transferable regime-change diagnostic.

**Start** — Select one transition figure and one time-resolved signal from the authors’ archive. Freeze a baseline window and threshold rule on the pre-transition segment. [TJ-II figure dataset](https://doi.org/10.6084/m9.figshare.21655698.v1) · [TJ-II transition paper](https://doi.org/10.1098/rsta.2021.0229)

**Return** — Return the onset time under two reasonable smoothing windows, the annotated time if available, and the sampling-limited uncertainty. If the shift exceeds the intended warning interval, reject this signal as a timing reference.

**Access** — **Public now.** First check that the deposited array retains a time axis and units. An image-only or unsynchronized trace establishes the data gap.

**Can start independently.**

<a name="l32"></a>

### L32 · Does the coil set with the best magnetic score still win when maintenance access is included?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-8cf5c8d3e5beae5353262b13)

**Decision** — Choose between two published quasi-helical coil configurations for a mechanical follow-up.

**Start** — Select two configurations from the same coil-optimization study. Compare their reported field-error metric, coil spacing and distance to plasma on a common size scale. [Quasi-helical coil comparison](https://arxiv.org/abs/2311.16386) · [HELIAS rail maintenance study](https://scientific-publications.ukaea.uk/wp-content/uploads/1-S2-0-S0920379623004167-MAIN.PDF)

**Return** — Return a two-design trade-off table and the minimum access-envelope width that would eliminate each. Distinguish coil spacing from actual usable port clearance. If both geometries lack a demonstrated path, request CAD before ranking access.

**Access** — **Public groundwork.** Published metrics support screening. Confirming a removal path needs vessel, supports and port geometry in the same coordinate system.

**Can start independently.**

<a name="l33"></a>

### L33 · Can the HELIAS rail concept move the heaviest stated load through one specific maintenance handoff?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-47aad83c95fb72b63bf9a0dc)

**Decision** — Decide whether a stellarator availability study can assume a single rail system.

**Start** — Trace one heaviest-component transfer in the HELIAS 5-B study. Follow the load from the in-vessel carrier to the next handling system. [HELIAS rail maintenance study](https://scientific-publications.ukaea.uk/wp-content/uploads/1-S2-0-S0920379623004167-MAIN.PDF)

**Return** — Deliver a load-and-clearance ledger for that handoff including the carrier, with every uncited capacity left unknown. If no admissible route is demonstrated, identify the first interface requiring a full-scale mock-up.

**Access** — **Public groundwork.** The published geometry supports an interface audit. Deflection and clearance under load require engineering CAD or a loaded mock-up.

**Builds on** — [L12](#l12)

<a name="l34"></a>

### L34 · How much access-related maintenance delay would erase the economic benefit of continuous stellarator operation?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-9cf3557cff2a2b2286e6ed81)

**Decision** — Choose whether to study maintenance access or further steadiness improvements next.

**Start** — Compare two explicitly hypothetical plants of equal rated net output. Give the pulsed comparator the cycle-delivery profile from lead 02 and the stellarator one extra maintenance block. [Schwartz et al., maintenance value](https://arxiv.org/abs/2405.01514) · [HELIAS rail maintenance study](https://scientific-publications.ukaea.uk/wp-content/uploads/1-S2-0-S0920379623004167-MAIN.PDF)

**Return** — Solve for the extra outage days that equalize annual delivered MWh. Repeat using seasonal grid value instead of MWh. If neither case favors continuous operation at the plausible delay, retire that advantage in this comparison.

**Access** — **Public model.** Report the crossover as a conditional budget. Choosing an actual design needs measured handling and recovery times.

**Builds on** — [L02](#l02), [L04](#l04), [L33](#l33)

<a name="l35"></a>

### L35 · Does a detached exhaust window from one device transfer to another when the diagnostics measure different things?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-2f412f7021a548a3fee0011c)

**Decision** — Decide whether W7-X and MAST-U evidence belongs in one heat-exhaust scaling dataset.

**Start** — Choose one interval on each machine. Match one measured target heat-load quantity, its spatial averaging and upstream condition. Record geometry and diagnostic differences. [W7-X integrated exhaust results](https://arxiv.org/abs/2105.04002) · [MAST-U Super-X measurements](https://scientific-publications.ukaea.uk/papers/initial-observations-of-divertor-heat-flux-mitigation-in-the-super-x-divertor-configuration-in-mast-upgrade/)

**Return** — Deliver a comparability matrix and one normalized effect with uncertainty if a common observable survives. If it does not, name one paired measurement that would make the comparison meaningful and withhold a pooled factor.

**Access** — **Public groundwork.** Published figures suffice for the comparability decision. A quantitative transfer could require calibrated target profiles at matched coverage.

**Builds on** — [L22](#l22), [L29](#l29)

## Inertial fusion

<a name="l36"></a>

### L36 · What can a reported inertial-fusion gain establish about electricity at a plant meter?

*Reproduce* · [Live lead](https://fusioninpublic.com/api/proposals/q-aab3f0954a7f670f4554f16b)

**Decision** — Choose the correct starting value for an inertial plant energy ledger.

**Start** — Use one LLNL ignition report and the energy boundaries of one LIFE plant study. Track laser energy delivered, reaction energy released, driver wall input and usable electricity separately. [LLNL ignition energy account](https://www.llnl.gov/article/49626/laser-focused-power-finesse-drove-fusion-ignition-success) · [LIFE electricity-cost study](https://digital.library.unt.edu/ark%3A/67531/metadc845751/m2/1/high_res_d/1022881.pdf)

**Return** — Return a four-column ledger with source and status for each number. Calculate only ratios with supported boundaries. Show the additional efficiency and auxiliary measurements needed before a net-electric sign can be inferred.

**Access** — **Public now.** A historical boundary audit is feasible. Actual net electricity requires integrated plant-side electric and thermal measurements.

**Builds on** — [L01](#l01)

<a name="l37"></a>

### L37 · Does one published repetitive-driver demonstration measure the efficiency an electricity model needs?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-36fcd8762e13290627eef427)

**Decision** — Decide whether a measured driver efficiency can replace a conceptual assumption.

**Start** — Pick one DiPOLE100 operating point. Trace the input and output boundaries in the facility report and the assumed driver boundary in the plant cost case. [Central Laser Facility DiPOLE100](https://www.clf.stfc.ac.uk/Pages/D100.aspx) · [LIFE electricity-cost study](https://digital.library.unt.edu/ark%3A/67531/metadc845751/m2/1/high_res_d/1022881.pdf)

**Return** — Make a boundary-matching table for conversion, cooling and idle loads. Compute a comparable efficiency or an upper bound. If only optical-to-optical efficiency is documented, specify the wall-meter test needed before transferring it.

**Access** — **Public groundwork.** Use reported subsystem performance now. Full installed electrical draw over a representative duty cycle may require facility metering.

**Builds on** — [L36](#l36)

<a name="l38"></a>

### L38 · How much driver underperformance can one inertial plant scenario tolerate before net sales disappear?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-45e6b88cc9990dee37411090)

**Decision** — Decide whether better driver efficiency would address the binding commercial constraint.

**Start** — Use one published LIFE economics case, its assumed thermal conversion, non-driver auxiliaries and intended electricity output. Hold the stated fusion output fixed. [LIFE electricity-cost study](https://digital.library.unt.edu/ark%3A/67531/metadc845751/m2/1/high_res_d/1022881.pdf) · [Central Laser Facility DiPOLE100](https://www.clf.stfc.ac.uk/Pages/D100.aspx)

**Return** — Solve for the lowest wall-to-delivered-light efficiency that preserves positive net export. Compare it with the compatible range from lead 37. If they do not overlap, identify the size of the accounting gap under those assumptions.

**Access** — **Public model.** This is a plant energy sensitivity. Missing efficiency terms should widen the interval rather than silently taking a best-case value.

**Builds on** — [L36](#l36), [L37](#l37)

<a name="l39"></a>

### L39 · What is the allowable purchase price of a delivered consumable in one inertial power-plant case?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-174fe712b4dd8c5624a31efd)

**Decision** — Decide whether a supplier cost estimate is even compatible with the electricity-cost budget.

**Start** — Take one LIFE net-output and annual operating-cost case. Allocate a stated share of operating cost to consumables and include rejected deliveries as an explicit scenario. [LIFE electricity-cost study](https://digital.library.unt.edu/ark%3A/67531/metadc845751/m2/1/high_res_d/1022881.pdf) · [National Academies IFE systems assessment](https://www.nationalacademies.org/read/18289/chapter/5)

**Return** — Return a break-even currency-per-accepted-item ceiling with the currency year and annual unit count. Repeat at lower availability while distinguishing fixed and variable costs. Stop pursuing a supplier scenario above its ceiling.

**Access** — **Public model.** A cost ceiling needs no prototype. Assessing attainability requires anonymized production yield and delivered-price evidence at the relevant annual volume.

**Builds on** — [L06](#l06), [L38](#l38)

<a name="l40"></a>

### L40 · Can replacing final optics offline keep a repetitive plant online at the assumed availability?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-9407f053c7f7c1eb36509252)

**Decision** — Decide whether spare optics or exchange duration is the higher-value reliability investment.

**Start** — Use LLNL’s replaceable final-optics units as an architectural analogue. Choose one unit class, one spare and a stated turnaround time. [LLNL final-optics assemblies](https://lmf.llnl.gov/about/how-nif-works/final-optics) · [LLNL facility maintenance record](https://www.llnl.gov/article/51421/when-experiments-go-quiet-maintaining-national-ignition-facility)

**Return** — Return the longest permissible installed exchange time for a stated annual outage budget and a timeline for two overlapping failures. Separate offline refurbishment from beamline downtime. Identify the overlap that exhausts the spare.

**Access** — **Public groundwork.** A queueing bound is feasible. Qualification needs observed service life, swap times and irradiation conditions for the proposed plant’s optics.

**Builds on** — [L12](#l12)

<a name="l41"></a>

### L41 · Can the published NIF reliability record support a calendar-availability assumption for a power station?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-f17562c572b77d9128bd11ed)

**Decision** — Decide which maintenance evidence is transferable from a research facility.

**Start** — Trace the denominators for experiment success, shot-operation days and unplanned downtime in LLNL’s maintenance account. [LLNL facility maintenance record](https://www.llnl.gov/article/51421/when-experiments-go-quiet-maintaining-national-ignition-facility)

**Return** — Deliver a conversion worksheet with planned maintenance and unscheduled calendar days explicit. Give the tightest calendar-availability interval allowed by the record. If two very different availabilities fit, do not use shot success as the plant availability input.

**Access** — **Public evidence.** A denominator audit is public. A narrower plant analogue needs complete calendar logs and representative maintenance cadence.

**Builds on** — [L11](#l11)

<a name="l42"></a>

### L42 · How long would an inertial plant’s chamber protection have to last to meet its outage budget?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-eb9523fcd963d2678f979859)

**Decision** — Choose whether chamber endurance needs a dedicated test ahead of a more detailed cost model.

**Start** — Select one dry-wall or protected-wall plant case from the systems assessment. Fix its published or explicitly assumed operations per year, replacement duration and availability goal. [National Academies IFE systems assessment](https://www.nationalacademies.org/read/18289/chapter/5) · [LIFE electricity-cost study](https://digital.library.unt.edu/ark%3A/67531/metadc845751/m2/1/high_res_d/1022881.pdf)

**Return** — Return the minimum service interval and a sensitivity to replacement taking twice as long. Compare only with endurance evidence for the same material and exposure class. If there is no comparable evidence, design the exposure and inspection log a lab must supply.

**Access** — **Public groundwork.** The calendar threshold is public arithmetic. Establishing service life requires representative material exposure over repeated cycles and a documented end-of-life criterion.

**Builds on** — [L12](#l12), [L15](#l15), [L38](#l38), [L41](#l41)

## Pulsed FRC

<a name="l43"></a>

### L43 · Could energy returned from a pulsed FRC’s own storage be mistaken for new electricity?

*Reproduce* · [Live lead](https://fusioninpublic.com/api/proposals/q-13492d0ce3154fd643e2d239)

**Decision** — Set the minimum evidence needed for an electricity-recovery claim.

**Start** — Use Helion’s published electrical diagnostics equation. Track capacitor energy at the start and end of one full cycle, separately from imported energy and measured losses. [Helion electrical-diagnostics account](https://www.helionenergy.com/blog/measuring-electricity-production-from-fusion-electrical-diagnostics)

**Return** — Deliver a balance sheet and a zero-new-energy control case. Quantify the apparent surplus created by omitting one storage term. List which terms the publication measures and which it infers. Keep the grid-export claim separate.

**Access** — **Public now.** The accounting test is executable using synthetic values. Deciding an actual pulse requires calibrated facility traces.

**Builds on** — [L01](#l01)

<a name="l44"></a>

### L44 · How small would the uncertainty need to be to resolve a positive recovered-energy increment?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-6cd3c7b8de27d18c768beee5)

**Decision** — Decide whether improved calibration or more repetitions would be the better next measurement.

**Start** — Use the measurement terms in Helion’s diagnostics account. Keep one common calibration scale error distinct from pulse-to-pulse noise. [Helion electrical-diagnostics account](https://www.helionenergy.com/blog/measuring-electricity-production-from-fusion-electrical-diagnostics)

**Return** — Give the smallest resolvable positive increment for a stated confidence level under independent and correlated errors. Show one case where repeating the pulse cannot resolve the sign. Name the calibration record that would narrow it.

**Access** — **Public groundwork.** A symbolic or synthetic uncertainty budget is public. A device-specific conclusion needs synchronized channels, calibration covariance and a matched control.

**Builds on** — [L43](#l43)

<a name="l45"></a>

### L45 · Can positive energy on a selected pulse coexist with net grid imports over a run?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-b360a064ce85db5e122dfaa8)

**Decision** — Decide whether the next FRC milestone needs a pulse meter, a run meter, or both.

**Start** — Use the published pulse sequence as a timing diagram. Include charging, idle intervals, cooling and unsuccessful cycles across one explicitly synthetic run. [Helion pulsed-system description](https://www.helionenergy.com/blog/more-on-helions-pulsed-approach-to-fusion) · [Helion electrical-diagnostics account](https://www.helionenergy.com/blog/measuring-electricity-production-from-fusion-electrical-diagnostics)

**Return** — Return the largest between-pulse auxiliary draw compatible with net export and two run ledgers with the same successful pulse but opposite grid balances. Specify how to align a utility-side meter with run logs.

**Access** — **Public groundwork.** The counterexamples are public calculations. A real net-export decision requires a complete metered sequence including downtime and failed pulses.

**Builds on** — [L03](#l03), [L43](#l43)

<a name="l46"></a>

### L46 · What service-life claim for a capacitor bank is actually justified by the reported manufacturing evidence?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-4ebfc582e5b2f5d306dfc3dc)

**Decision** — Decide whether qualification should emphasize unit endurance or common manufacturing lots.

**Start** — Use Helion’s account of its capacitor line to identify the unit of observation. Separate parts produced, parts tested, accumulated cycles and failures. [Helion capacitor production account](https://www.helionenergy.com/blog/inside-helions-capacitor-manufacturing-line)

**Return** — Return a censored-life evidence table. Where exposure and sample count are available, calculate a one-sided failure-rate bound under named assumptions. Otherwise work backward from a stated replacement allowance to the qualification evidence required.

**Access** — **Public groundwork.** Production counts support an audit, not an endurance extrapolation. Request lot-level failure, survivor and duty-history records.

**Builds on** — [L14](#l14)

<a name="l47"></a>

### L47 · Could exchanging capacitor modules preserve an FRC plant’s output without shifting the bottleneck to restart?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-c49d42bc185751b1902bf63f)

**Decision** — Decide whether to budget for spares, faster diagnostics or shorter recommissioning.

**Start** — Use one replaceable-unit scenario compatible with the public manufacturing description. Split fault localization, isolation, exchange and restart into distinct durations. [Helion capacitor production account](https://www.helionenergy.com/blog/inside-helions-capacitor-manufacturing-line) · [Helion pulsed-system description](https://www.helionenergy.com/blog/more-on-helions-pulsed-approach-to-fusion)

**Return** — Return the maximum annual replacements consistent with one declared outage budget. Repeat with spare modules ready on site. If restart dominates even at zero exchange time, prioritize a restart rehearsal over a larger spare inventory.

**Access** — **Public groundwork.** Produce the threshold and timing-sheet template now. Validating it needs a representative exchange drill including isolation and release to service.

**Builds on** — [L11](#l11), [L46](#l46)

<a name="l48"></a>

### L48 · Which major cost in a published FRC plant estimate loses its basis when borrowed from a different plant family?

*Stress-test* · [Live lead](https://fusioninpublic.com/api/proposals/q-a3c13e537636d33728b23905)

**Decision** — Choose the first account for which to seek a bottom-up estimate.

**Start** — Start with the authors’ APS cost-study description and its named historical comparators. Trace one capital account with a potentially different duty, boundary or replacement regime. [FRC plant costing abstract](https://meetings-archive.aps.org/dpp/2017/to7/12/) · [PyFECONS reference models](https://github.com/Woodruff-Scientific-Ltd/PyFECONS)

**Return** — Deliver a one-account provenance sheet with scope, scaling variable, year and currency. Calculate an interval only if the source amount and scale are recoverable. Otherwise name the first missing bill-of-materials or supplier field and keep the estimate unranked.

**Access** — **Public groundwork.** The comparator audit can begin from public studies. If the aggregate abstract is all that is available, request the authors’ account-level table before claiming a cost advantage.

**Builds on** — [L08](#l08), [L43](#l43)

## Magnetized-target fusion

<a name="l49"></a>

### L49 · Does a liquid-metal demonstration establish repeatable readiness for a *second* plant cycle?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-ec423eb44031a68b4ea66a17)

**Decision** — Decide whether reset-time evidence is sufficient to include a magnetized-target concept in a plant duty-cycle comparison.

**Start** — Use one public General Fusion liquid-metal experiment. Identify the beginning and end of the observation and the stated initial condition. Separate component-test evidence from whole-machine operation. [General Fusion liquid-metal experiment](https://generalfusion.com/wp-content/uploads/2024/06/APS2022_SLIC_2Fix.pdf) · [Magnetized-target experiment abstract](https://meetings-archive.aps.org/dpp/2022/up11/144/)

**Return** — Deliver a timeline of observed versus unobserved recovery phases. Bound the repeat interval only if the same readiness criterion is met twice. Otherwise specify the single time interval and observable a repeated-cycle test must record.

**Access** — **Public groundwork.** Published descriptions or footage can establish coverage. Practical repetition needs time-stamped consecutive runs with a defined return-to-service condition.

**Builds on** — [L02](#l02)

## Cross-approach decision

<a name="l50"></a>

### L50 · Which missing observation would change a comparison between one thermal plant and one direct-recovery plant?

*Explore* · [Live lead](https://fusioninpublic.com/api/proposals/q-f2f3ccbb3fbb300106a6dfd3)

**Decision** — Select the next cross-approach measurement without declaring a premature winner.

**Start** — Compare ARC and one Helion-style scenario at the same grid meter and annual delivery commitment. Use only bounded inputs for net output, downtime and replacement expense from the preceding leads. [Schwartz et al., grid value](https://arxiv.org/abs/2209.09373) · [ARC design study](https://arxiv.org/abs/1409.3540) · [Helion electrical-diagnostics account](https://www.helionenergy.com/blog/measuring-electricity-production-from-fusion-electrical-diagnostics)

**Return** — Return two feasible net-MWh/cost intervals, or an explicit unbounded term. Vary one uncertain input at a time. Name the smallest measurement that could change the ordering. If neither can meet the common commitment even optimistically, report that stop condition.

**Access** — **Public synthesis.** Use this as a second-wave decision. A ranking requires comparable facility evidence on the dominant uncertainty; assign that measurement as the follow-up.

**Builds on** — [L01](#l01), [L06](#l06), [L19](#l19), [L20](#l20), [L45](#l45), [L47](#l47), [L48](#l48)
