# The Compiler Arrives: What Happens When Business Frameworks Learn to Run

> **Framing essay #2** — Matt Roberson, August 2026. Sequel to
> [*Nobody Is Using AI Agents Because Nobody Has Written the Program*](nobody-has-written-the-program.md):
> that essay made the compiler claim; this one walks the whole instruction set — fifteen
> classic frameworks as one continuous, interlocking system. Kept verbatim as the **north-star
> narrative for the PRO tier** (the full framework stack running with AI). The vocabulary map
> to repo canon is at the bottom; codification is deliberately pending Matt's go-ahead.

There's a scene that plays out in every speedrunning community when a new game drops. For the first few weeks, everyone plays it the way the designers intended. Then somebody notices that the game is actually a system, that its rules interlock in ways the designers never fully mapped, and that if you understand the whole machine you can move through it in ways that look like sorcery to a casual player.

The speedrunner isn't cheating. They're playing the same game with the same rules. They just stopped treating the game as a series of levels and started treating it as one continuous system where the output of every action feeds the input of the next.

Business strategy has been waiting seventy years for its speedrunners.

Here's the thing almost nobody says out loud about the classic business frameworks. Porter's Five Forces, SWOT, the Balanced Scorecard, Jobs To Be Done, all of them. They were never really ideas. They were programs. Structured inputs, defined transformations, specified outputs. Their inventors wrote pseudocode for machines that didn't exist yet, and for seventy years the only available processor was a conference room full of expensive humans who could run each program exactly once a year before exhaustion set in.

So the frameworks got a reputation for being MBA wallpaper. Not because they were wrong. Because they were software with no computer, executed by hand, at ruinous cost, and then printed out and forgotten.

The computer just showed up. This is the story of what the whole stack looks like when it finally runs.

## First, the Machine Needs a Map of the Game

Every good game player starts the same way: learn the state of the board before touching a piece.

For a business, the board state has a name, and it's the most misunderstood framework of them all. The Business Model Canvas gets treated like a startup toy, a one-page worksheet for founders who haven't earned a real business plan yet. That reputation misses what Alexander Osterwalder actually built.

The BMC is a first-principles decomposition of any business into nine irreducible components. Who you serve. What value you deliver them. How you reach them. What the relationship looks like. How money comes in. What key resources you hold. What key activities you perform. Who your critical partners are. What it all costs.

Strip any company down and those nine boxes are what's left. A regional HVAC distributor and a frontier AI lab decompose into the same nine primitives. That's not a simplification. That's a schema.

And a schema is exactly what a machine needs. Before an AI can reason about your business, it needs your business represented as structured state rather than tribal knowledge scattered across forty heads and nine hundred documents. The BMC is that representation. Nine typed fields. The initial save file. Everything that follows in this story reads from it or writes to it.

Most companies have never actually filled it in honestly. Ask five executives at the same company to name the customer segments and revenue logic and you'll get five overlapping but different answers. The first thing an AI-run diagnostic does isn't clever at all: it interviews the leadership, reads the contracts and the ledger and the org chart, and reconciles those five answers into one. The disagreements it surfaces in that first pass are usually worth the whole engagement. You can't optimize a system nobody can describe.

So that's move one. Not strategy. Cartography.

## Reading the Terrain: Five Forces and PESTLE

Now the player looks outward, because no position means anything without the map around it.

Michael Porter's Five Forces, from 1979, answers a single brutal question: how hard is it to make money in this industry, and who has the power? Five pressures act on every market. The rivalry between existing competitors. The threat of new entrants walking in. The threat of substitutes making the whole category irrelevant. The bargaining power of your buyers. The bargaining power of your suppliers.

Each force is a dial. When most dials are cranked high, profit gets squeezed out of the industry no matter how well you execute. When they're low, even mediocre operators get rich. Porter's point was that your profitability is only partly about you. A lot of it is terrain.

PESTLE does the same job one level up: political, economic, social, technological, legal, environmental. The weather systems above the terrain. Regulation moving, rates moving, a technology curve bending toward you or away.

Here's why both frameworks died in practice. They describe a moving picture, and humans could only afford to photograph it. A Five Forces analysis took a strategy team weeks. By the time the deck was final, a competitor had raised a round, a supplier had consolidated, a substitute had launched. The analysis was a portrait of a market that no longer existed, filed in a drawer next to last year's portrait.

Watch what happens when it runs as code. Buyer power isn't a vibe, it's customer concentration you can compute from the ledger, switching costs you can infer from contracts, win/loss reasons sitting in the CRM. Supplier power is contract terms and alternative counts. New-entrant threat is fundraising announcements and job postings in your category. These are feeds, not findings. The agent holds the Five Forces reading the way a pilot holds an instrument scan: continuously, and mostly boring, right up until a needle moves.

And the output doesn't get filed. It gets handed off. Which force is squeezing you hardest becomes an input to everything downstream. High buyer power feeds your pricing and differentiation logic. Substitute threat feeds the roadmap. The terrain reading tells the next framework where to look.

## The Honest Mirror: SWOT, TOWS, and VRIO

Every game has an inventory screen. The next three frameworks are the inventory screen, and they're where companies lie to themselves most fluently.

SWOT everyone knows: strengths, weaknesses, opportunities, threats. Four quadrants. It became the most abused framework in history because it has no scoring function, so it degrades into a brainstorm where every executive's pet belief gets a sticky note and nothing gets tested. The less famous half, TOWS, was the actual point: systematically cross the quadrants. Which strengths let you capture which opportunities? Which weaknesses leave you exposed to which threats? SWOT gathers, TOWS generates. Strategy candidates fall out of the intersections.

VRIO is the sharper knife. Take any resource or capability you believe matters and run it through four gates. Is it Valuable? Is it Rare? Is it hard to Imitate? Are you Organized to actually capture the value? Pass all four and you have a durable moat. Pass three and you have a head start with an expiration date. Pass two and you have table stakes you're mistaking for identity.

VRIO almost never gets run honestly by humans, for a purely social reason. Somewhere in the exercise, someone has to tell the founder that the thing on the About page, the thing in the fundraising deck, the "secret sauce," is available to any competitor with a checkbook. Careers have ended over smaller truths. So the analysis stays diplomatically vague and the company keeps investing in an advantage it doesn't have.

An agent has no career to protect. Feed it the capability inventory that the BMC pass already produced, feed it what competitors observably do, and let it score every resource through the four gates. The output is a short list of things that are actually defensible and a longer, more uncomfortable list of things that merely feel special. Ninety awkward minutes, and possibly the most valuable reading in the whole stack.

Because here's the handoff: the resources that survive VRIO are the only legitimate inputs to a growth strategy. Growth built on an advantage you don't actually hold is just expensive drift.

## Choosing the Line: Ansoff, Three Horizons, and Blue Ocean

Speedrunners talk about "routing," choosing the line through the game before executing a single input. This is the routing layer.

The Ansoff Matrix, from 1957, is a two-by-two: existing versus new products, existing versus new markets. Four quadrants, four growth moves, in ascending order of risk. Sell more of what you have to who you have. Take what you have to new markets. Build new things for the customers you know. Or diversify, new products for new markets, the quadrant where companies go to die when they wander into it accidentally.

The matrix is trivial. The discipline it encodes isn't: every growth move is a bet, the quadrants have wildly different odds, and you should know which bet you're placing. Run as code, Ansoff takes VRIO's surviving resources and Five Forces' terrain reading and does honest expected-value math per quadrant. Not "should we grow" but "which direction does the evidence actually support, and what would have to be true for the riskier quadrant to make sense."

McKinsey's Three Horizons adds the time axis. Horizon one, the core business that pays for everything today. Horizon two, the ventures scaling into next year's core. Horizon three, the options and experiments that might matter in five. The framework's warning is about portfolio starvation: companies over-feed horizon one because it's measurable, and wake up one day with a cash cow and no calves. As a live view, it's an allocation dashboard. What percentage of real resources, people and money and attention, sits in each horizon right now, versus what the strategy claims.

Blue Ocean Strategy, with its ERRC grid, is the lateral-thinking move in the routing layer. Instead of fighting for share in a bloody red ocean, redraw the market: Eliminate factors the industry competes on that customers stopped caring about, Reduce others below the standard, Raise a few far above it, and Create factors the industry never offered. Cirque du Soleil eliminated animals and star performers, raised artistry and venue, created adult theatrical spectacle, and stopped competing with circuses entirely. As code, ERRC becomes a structured search across the competitive factor space, generating candidate value curves a human strategist would need a sabbatical to enumerate.

Three frameworks, one output: a chosen line. A direction, a time-phased allocation, and possibly a redrawn map. Now the machine needs to know what to build along that line.

## Listening at Scale: Jobs To Be Done, the Value Proposition Canvas, and Kano

Clayton Christensen liked to tell the milkshake story. A fast-food chain wanted to sell more milkshakes and got nowhere improving flavor. Actual observation revealed that nearly half of milkshakes sold before 8am, to solo commuters, who were "hiring" the milkshake for a job: make a boring drive tolerable, one-handed, and last longer than a banana. The competition wasn't other milkshakes. It was bagels and boredom.

That's Jobs To Be Done. Customers don't buy products, they hire them to make progress in a circumstance. Functional progress, emotional progress, social progress. Find the job and the roadmap writes itself. Miss the job and you'll polish features nobody hired you for.

The Value Proposition Canvas operationalizes it: on one side, the customer's jobs, pains, and gains. On the other, your products, pain relievers, and gain creators. Lay them against each other and the mismatches glow. Pains you don't relieve. Gain creators mapped to gains nobody mentioned.

Both frameworks share a bottleneck, and it's not intelligence. It's listening bandwidth. Doing JTBD properly means dozens of long interviews synthesized honestly, and nobody has the hours. So product leaders do eight interviews, find the three quotes that confirm the existing roadmap, and call it research. Not dishonesty. Throughput failure.

But look at what every company is already sitting on. Every sales call recorded. Every support ticket in text. Every churn survey, every lost-deal note, every onboarding transcript. The interviews already happened. Thousands of them. They're just unread, because reading forty thousand pages was never a job any human had.

An agent reads all of it. Extracts jobs, separates real pains from passing annoyances, weighs frequency and intensity, and maps the whole corpus against the value proposition. What comes back isn't a canvas on a wall. It's a ranked list of unmet jobs with receipts.

And that list slides directly into the Kano model, which sorts features by their effect on satisfaction. Must-be features that earn no credit but destroy trust when absent. Performance features where better linearly means happier. Delighters that nobody asked for and everybody remembers. Kano is the difference between building what's loud and building what moves the needle. Fed by a real corpus instead of a survey of forty people, it becomes a prioritization engine with actual statistical footing.

The customer layer's output: what to build, in what order, and why. The machine now knows the terrain, the inventory, the line, and the build order. One question left before execution, and it's the one that kills most strategies.

## Wiring Strategy to Reality: 7S, the Balanced Scorecard, and OKRs

McKinsey's 7S framework exists because of a pattern consultants kept meeting in the wild: a correct strategy, fully funded, publicly committed to, and completely inert. The organization simply didn't move.

7S says an organization is seven interlocking elements: Strategy, Structure, Systems, Shared Values, Skills, Style, and Staff. Strategy is just one. Change it without moving the other six and the other six vote, silently, to keep everything the same. The comp plan still rewards the old behavior. The org chart still routes decisions the old way. The skills for the new motion don't exist in the building. As a diagnostic, 7S is a misalignment scan: for each element, what does the new strategy require, what exists today, and how wide is the gap. Seven gap scores tell you why the ship isn't turning.

The Balanced Scorecard and OKRs are the transmission that's supposed to prevent that inertness. Kaplan and Norton's scorecard translates strategy into measures across four perspectives: financial, customer, internal process, and learning. OKRs cascade objectives with quantified key results down through teams. Both are attempts to make strategy legible at every altitude of the org.

And both fail the same way, everywhere, on schedule. Objectives set in January. Check-in cadence slipping by March. By June the dashboard is stale and everyone has quietly agreed to stop looking at it. The postmortem always blames discipline. The real culprit is design: any strategy layer that requires humans to hand-carry numbers from the systems of record into a scorecard will decay, every time, because the carrying is nobody's real job.

This is where the whole story tips over, so slow down here. Run as code, the scorecard stops being a document that describes the business and becomes state the business writes to. Every measure bound to its live source: the ledger, the CRM, the ticket queue, the pipeline. Every initiative linked to the objective it claims to serve. An agent watches the state, notices the key result that stopped moving in week three instead of week thirteen, and flags the objective that's gone quiet.

At that moment the Balanced Scorecard becomes something Kaplan and Norton couldn't have named in 1992: shared memory. The same live state the diagnostic frameworks read from and write to. The BMC was the save file. The scorecard is the running game state. And a strategy that machines can't read isn't a strategy at all. It's a wall poster.

## The Conductor: Theory of Constraints

Now the problem nobody warns you about.

Run everything above and you don't get clarity. You get a hundred true things. Five Forces says buyer power is climbing. VRIO says two advantages are eroding. JTBD surfaced six unmet jobs. Ansoff likes a quadrant. 7S found three misalignments. Every finding is valid, every finding implies action, and a hundred valid actions is indistinguishable from noise. The old world's problem was too little analysis. The new world's problem is too much, unranked.

Eliyahu Goldratt solved this in 1984 with an insight so simple it reads like a fortune cookie until you watch it demolish a company's entire improvement portfolio. Every system has exactly one binding constraint at any given moment. One bottleneck that sets the throughput of the whole machine. And every improvement made anywhere other than the constraint is an illusion. It looks like progress, it shows up in local metrics, and it changes nothing about what the system actually produces. Speed up a non-bottleneck and you've manufactured inventory in front of the bottleneck, not output.

Goldratt's loop: find the constraint, exploit it fully, subordinate everything else to it, elevate it if you must, and when it breaks, go back to step one, because the constraint has moved and yesterday's whole plan just expired.

Theory of Constraints isn't the sixteenth framework in the stack. It's the conductor. It reads the same shared state as everything else and answers the only question the other frameworks can't: which of these hundred true things matters right now. If the constraint is demand, the customer layer gets the floor and the ops findings wait. If the constraint is delivery capacity, JTBD's beautiful roadmap waits, because building more things you can't deliver is a way of feeling productive while standing still.

This is the expert gamer's actual skill, by the way. Not faster hands. Watch a great player and their inputs are often lazier than a novice's. What's different is that they always know which resource is binding, right now, this second, and they spend everything on that and nothing anywhere else. The stack isn't fifteen frameworks. It's fourteen instruments and one conductor.

## The Last Framework Standing: RACI and the Delegation Layer

Everything so far, a human could theoretically have done. Slowly, expensively, once a year, but theoretically. The last framework is where the story leaves the old world entirely.

Because the constraint is identified. The strategy is chosen, wired to live measures, sequenced by the conductor. Now work has to happen. And in this world, "who does the work" has a new answer: some of it goes to people, and some of it goes to agents.

RACI has spent decades as the most administrative framework alive. A responsibility matrix: for every activity, who is Responsible for doing it, who is Accountable for its outcome, who gets Consulted, who gets Informed. Org hygiene. The chart you make after a project collapses in ambiguity, laminate, and never open again.

Watch what it becomes when some of the workers are software.

An agent is a tireless, fast, capable executor with no judgment about its own limits and no stake in the outcome. Handing it work without structure is how you get the corporate version of July's cautionary tales, an engine with an objective and no idea what it serves. The question of the decade for every operating company is not "what can agents do." It's "what have we authorized this agent to do, on whose behalf, under whose accountability, with what escalation path."

That is a RACI question. Asked with stakes.

Run as code, the matrix becomes the permission model of the whole system. Every task the conductor sequences gets routed: Responsible might be an agent, executing within explicitly enumerated authority. Accountable is always, non-negotiably, a named human, because accountability is the one thing in this entire story that cannot be delegated to software. Consulted defines the escalation path, the rule-bound moments where an agent must stop and get a human's signed judgment before proceeding. Informed becomes the audit trail, generated as a byproduct of the work instead of reconstructed after something breaks.

Look at what the sleepy old chart just turned into. Enumerated powers: agents do only what's affirmatively granted, never whatever they weren't forbidden. Human authority above machine authority, with review the system can't veto. Published standards instead of case-by-case discretion, because an approval process nobody wrote down isn't governance, it's vibes with extra steps. The agent is never the judge of its own scope.

Constitutional design, rediscovered inside a responsibility matrix, exactly when we needed a way to give powerful non-human actors real work without handing them the building.

## The Whole Board

Pull back and watch it run end to end.

The Business Model Canvas decomposes the company into first principles and becomes the save file. Five Forces and PESTLE read the terrain continuously and stream it in. SWOT crosses into TOWS to generate candidate moves; VRIO scores the inventory and tells the truth about the moat. Ansoff, Three Horizons, and Blue Ocean route the line. JTBD reads every conversation the company has ever had, the Value Proposition Canvas maps the gaps, Kano sequences the build. 7S scans for the organizational friction that kills strategies in their sleep. The Balanced Scorecard and OKRs bind all of it to live numbers and become the shared memory. Theory of Constraints conducts, pointing the entire apparatus at the one bottleneck that governs throughput and telling everything else to wait its turn. And RACI routes the resulting work to a mixed workforce of humans and agents, with authority enumerated, accountability human, and every action attested.

None of these ideas is new. The newest one in the stack is old enough to have grandchildren. What's new is that they finally connect, because for the first time there's a processor fast enough and cheap enough to run them as the continuous, interlocking system their inventors were sketching all along.

The frameworks were never wallpaper. They were pseudocode. Porter and Goldratt and Osterwalder and Drucker's whole lineage were writing programs for a machine that took seventy years to ship.

It shipped. The compiler is here, it's cheap, and it runs all night.

The companies that win the next decade won't be the ones with the smartest people or even the best agents. They'll be the ones whose business is legible enough to run. You can't speedrun a game with no map, no save file, and no idea which resource is binding.

So the work, unglamorous as it sounds, starts with nine boxes and the truth.

---

## How the essay maps to repo canon (and to shipped code)

| Essay layer | Repo canon | Status |
|---|---|---|
| BMC as the save file | Company Model + the Diagnostic Session's nine-section capture; the "reconcile five answers into one" pass IS the diagnostic | **Built** (demo + `assert()` write path live) |
| Terrain feeds (Five Forces / PESTLE) | Research pipeline + refresh buttons + Market Signals; "feeds, not findings" = SourceAdapters over ledger/CRM/contracts | Research **built**; live-system feeds are v1+ integrations — a reading without feeds must render gaps, never vibes (ADR-0009) |
| Inventory (SWOT/TOWS, VRIO) | New **Framework Run manifests** on the existing harness (pipelines spec §5); VRIO's inputs = the capability inventory the model already holds | PRO candidates — harness built, manifests unwritten |
| Routing (Ansoff, Three Horizons, Blue Ocean) | Framework Runs consuming VRIO/terrain **typed variables** — the "handoff" chains are variables frameworks read from each other | PRO candidates |
| Listening at scale (JTBD, VPC, Kano) | Session capture + corpus + Fireflies intake; the "unread forty thousand pages" = the workspace corpus once integrations mature | Capture **specced/built**; corpus-scale JTBD is a PRO run |
| Wiring (7S, BSC, OKRs as live state) | 7S ≈ org audit + systems catalog + responsibilities (partially built); "scorecard as shared memory" = measures bound to sources + the Weekly Review + Home | Partially built; measure-binding is the retainer's engine |
| The conductor (ToC) | The constraint queue — already the product's spine; codification insight: **the conductor schedules which frameworks get the floor** | **Built** as priority queue; scheduling rule is the codification step |
| RACI as the permission model | The entire governance layer: Responsible = agent within a signed manifest; Accountable = named human owner; Consulted = gates + second approvers (SoD); Informed = the evidence ledger, generated as a byproduct | **Built this week** (compiler, notary, attestations, receipts) |
| "Legible enough to run" | The first essay's thesis; the Diagnostic as prerequisite for everything | Canon (01-vision) |
