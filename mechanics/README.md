# Mechanics

Mechanics we plan to build, grouped by when they matter. Ideas, not decisions: numbers and details will change after
playtesting. The current scope is **Steam → HV**; the second list is long-term direction.

## Steam → HV (current scope)

| Mechanic | What the player does | Why it is fun |
| --- | --- | --- |
| **Steam Manufacturer gate** | Early LV parts (vacuum tubes, resistors, first circuits, motors, hulls) come out of one large steam multiblock. | The first big build has a clear purpose and makes the jump to electricity feel earned. |
| **Family hulls** | Single-block machines are cut from a tiered hull in a Stonecutter instead of crafted one by one. | Fewer recipes to memorise; the hull is the real milestone of each tier. |
| **One real route per chemical** | Every base chemical has one industrial route (chlor-alkali, Contact, Haber-Bosch, Bayer + Hall-Héroult, Solvay...); shortcuts are removed, by-products stay. | Chemistry becomes a factory you design, not a recipe you look up. |
| **Catalysts that wear** | Reactions run without a catalyst at 3× time and 2× EU; a catalyst speeds them up, wears into a spent form and is regenerated at 90%. | A small loop to automate per line; see [catalysts](../chemistry/catalysts-lv-hv.md). |
| **Closed loops** | Optional loops return a reagent (5% loss), e.g. the Solvay ammonia loop. | Rewards players who close their lines without punishing those who don't. |
| **Wireless energy with losses** | Wireless energy arrives in HV with transmission losses and becomes lossless later. | A real trade-off between cables and convenience. |
| **Output Boost** | A hatch multiplies a multiblock's output, but the recipe costs EU/t (or steam) times the boost. | Power becomes the price of throughput. |
| **AE2 in steps** | Storage and first autocrafting in LV/MV; the Assembler Matrix, large CPUs and P2P in HV. | Logistics grows with the factory instead of skipping it. |
| **The Moon as the HV capstone** | Build a rocket, visit the Moon once, then automate its resources by data. | Space is a goal, not a chore you repeat. |
| **Bees in HV** | Productive Bees inside an Industrial Apiary; combs are processed only in GregTech machines, yields below same-tier mining. | A side line that feeds the main factory without replacing it. |
| **Quest rewards** | Pick 1 of 3 rewards and earn era coins for same-tier convenience items, never tier skips. | Choices without breaking progression. |
| **Kardashev Meter** | Shows the team's sustained EU/t on the Kardashev scale. | One number that says how big your factory really is. |
| **High-Risk Thermodynamics & Nuclear Loops** | Optional `HyperPressureReactor` (Steam → Dense Supercritical Steam), EV–IV **Cryo-Fissile Reactor**, **Evolving Tokamak** (HV → IV+), and engineering formulas for GTNA multiblocks. | High-dopamine risk/reward and real math levers; see [high-risk-thermodynamics-and-formulas.md](high-risk-thermodynamics-and-formulas.md) ([PT-BR](high-risk-thermodynamics-and-formulas.pt-BR.md) · [中文](high-risk-thermodynamics-and-formulas.zh-CN.md)). |

## After HV (direction)

| Mechanic | Idea |
| --- | --- |
| **Recipe threads** | From EV, a Thread Hatch lets one multiblock run several recipes at once, sharing its power. |
| **Planets by data** | Each planet is visited once, then mined remotely; Mars and its gases in EV. |
| **Void mining** | An electric Void Miner per planet as the backbone of passive mining. |
| **Zero-gravity production** | Some EV parts need zero gravity, in space or in a ground simulator. |
| **Megastructures** | Each one has a single clear role and an exclusive product, a fixed service deck for its controller, and no random main output. |
| **Stars as team data** | A home star plus stars lit later; megastructures share the star's budget. |
| **Eras beyond MAX** | Voltage stops at MAX; each later era has its own rule and resource (see [megastructures](../megastructures/)). |

## Proposing a mechanic

Open an issue or a pull request with a new row or a Markdown file: what the player does, why it is fun, which tier it
belongs to and what it replaces.
