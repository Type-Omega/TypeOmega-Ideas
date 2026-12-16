# High-Risk Thermodynamics, Nuclear Loops & Engineering Formulas

**English** · [Português](high-risk-thermodynamics-and-formulas.pt-BR.md) · [中文](high-risk-thermodynamics-and-formulas.zh-CN.md)

> **Ideas, not decisions.** Anything here is open to tuning and playtesting. Approved decisions are tracked in [TypeOmega-Dev-Doc](https://type-omega.github.io/TypeOmega-Dev-Doc/governance/decisions/).

## 1. `HyperPressureReactor` (Steam Era — Optional High-Risk, High-Dopamine Loop)

- **Why build it (the unique reward):** It is the high-yield source of **Dense Supercritical Steam**, powering heavy steam machinery and feeding high-pressure / supercritical steam turbines (`SupercriticalSteamTurbineMachine`, `16,384+ EU/t` base at IV, plus HV–EV bridging). Players who prefer zero-risk boilers lose nothing — this is 100% optional.
- **Thermodynamics (Rankine Superheat Curve):**
  $$\eta_{\text{sc}}(P) = \eta_0 \cdot \left(1 - e^{-P / P_{\text{ref}}}\right) \cdot \left[1 + \beta \cdot \left(\frac{P}{P_{\text{crit}}}\right)^2\right]$$
  - Operating near the critical window (`24–28 MPa`, below the `30 MPa` Breel casing limit) multiplies Dense Supercritical Steam output up to **4×**.
- **Risk & AE2/Redstone Automation:**
  - `28–30 MPa`: Redstone comparator output (`12–14`) + pressure whistle warning so AE2/Redstone can throttle fuel.
  - `30–34 MPa`: Relief valve **blow-off** vents accumulated steam.
  - `≥ 35 MPa`: Localized **vessel rupture** (damages internal reactor core plates; repairable without wiping the base).

### Contributor Implementation Spec (Wave 1 — `GregTech-Nexus-Addon`)
- **Target class:** `common/machine/multiblock/noenergy/HyperPressureReactor.java`
- **Persisted state (`@Persisted @DescSynced`):** `double pressureMPa` (`0.1..35.0`), `double vesselTempK` (`300..900`), `int overpressureTicks` (`0..100`).
- **Simulation cadence:** update pressure every `20 ticks` via `TickableSubscription` on `onStructureFormed`.
- **Redstone output:** `getOutputSignal()` mapped linearly to `pressureMPa / 30.0` (`0..15`).
- **Recipe modifier:** below `15 MPa` runs at `1.0×`; between `22–29 MPa` applies $\eta_{\text{sc}}(P)$ to Dense Supercritical Steam output.
- **Required GameTests:** (1) stable sweet-spot boost, (2) Redstone warning signal on overpressure, (3) clean rupture/halt at `≥ 35 MPa`.

---

## 2. Cryo-Fissile Reactor (EV–IV — High-Risk Nuclear & Tokamak Bridge)

A dedicated EV–IV nuclear reactor with real thermal risk and massive energy + isotope rewards:
- **Core Physics:**
  $$Q_{\text{gen}} = k \cdot N_{\text{rods}} \cdot (1 + \alpha \cdot \text{adj}) \cdot E_{\text{fuel}}, \qquad P_{\text{EU/t}} = Q_{\text{gen}} \cdot \eta_{\text{Carnot}}(T_{\text{core}}, T_{\text{coolant}})$$
- **Stackable Coolant Cells (no durability bar):** `NaK Coolant Cell`, `Helium-4 Cell`, `Cryo-Coolant Cell` saturate into `Heated *_Cell` and are 100% regenerated in a `Vacuum Freezer` / `Cold Ice Freezer` via AE2.
- **Risk:** Exceeding $T_{\text{melt}}$ triggers a **Partial Core Meltdown** (destroys rods, damages internal core blocks, temporary local radiation — real consequence without deleting the player's base).
- **Reward:** **`16,384 – 65,536 EU/t`** (8–32 A of EV) + breeds **`Plutonium-239`**, **`Tritium`**, and **`Helium-3`**.

---

## 3. Evolving Tokamak (HV → EV → IV+)

Instead of becoming obsolete after HV, the **Tokamak** upgrades modularly as the player swaps its structural blocks (coils, shielding blankets, injectors):
- **Lawson Criterion:** $Q = f(n \cdot \tau_E \cdot T)$.
- **HV (Type 0):** D-T / D-He3 fusion (`2,048–4,096 EU/t`).
- **EV–IV+:** Upgrading coils and feeding **`Tritium` + `Helium-3`** bred by the **Cryo-Fissile Reactor** scales fusion gain up to **`32,768 – 131,072+ EU/t`**.

---

## 4. Engineering Formulas for Industrial Multiblocks

| Multiblock | Formula / Physical Principle | Optimization Lever (Optional, never blocks beginners) |
| :--- | :--- | :--- |
| **`ChemicalPlant`** | **Arrhenius Kinetics + Selectivity:** $v = v_0 e^{-E_a / RT}$ | Pushing temperature accelerates up to `4×`, requiring a **90%-regenerable Catalyst** or **Inert Gas** (Ar/N₂) to keep 100% yield. |
| **`MegaAlloyBlastSmelter`** | **Laminar Quenching:** $\dot{m}_{\text{cool}} \approx \dot{Q}/\Delta H$ | Matching coolant flow to alloy enthalpy unlocks **Laminar Regime** (`2×` speed, `-25%` EU). |
| **`ColdIceFreezer` / `BlazeBlastFurnace`** | **Thermal Gradient ($\Delta T$)** | Maintaining a closed-loop thermal gradient scales parallels up to `512+`. |
| **`HyperReactor` (UEV+)** | **Plasma Resonance:** $P_{\text{eff}} = P_{\max}(1 - e^{-\dot{V}_{\text{plasma}}/V_0})$ | Rewards sustained high-tier plasma throughput instead of `1 mB` trickles. |
