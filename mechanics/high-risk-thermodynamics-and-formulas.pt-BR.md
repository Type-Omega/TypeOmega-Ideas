# Termodinâmica de Alto Risco, Ciclo Nuclear & Fórmulas de Engenharia

[English](high-risk-thermodynamics-and-formulas.md) · **Português** · [中文](high-risk-thermodynamics-and-formulas.zh-CN.md)

> **Ideias, não decisões.** Tudo aqui está sujeito a ajustes e testes em survival. Decisões aprovadas ficam no [TypeOmega-Dev-Doc](https://type-omega.github.io/TypeOmega-Dev-Doc/governance/decisions/).

## 1. `HyperPressureReactor` (Era Steam — Loop Opcional de Alto Risco & Alta Dopamina)

- **Por que construir (recompensa única):** É a fonte de alto rendimento de **Vapor Supercrítico Denso**, alimentando máquinas pesadas a vapor e turbinas supercríticas (`SupercriticalSteamTurbineMachine`, `16.384+ EU/t` base no IV, além de ponte energética no HV–EV). Quem preferir caldeiras seguras não perde nada — o sistema é 100% opcional.
- **Termodinâmica (Curva de Superaquecimento Rankine):**
  $$\eta_{\text{sc}}(P) = \eta_0 \cdot \left(1 - e^{-P / P_{\text{ref}}}\right) \cdot \left[1 + \beta \cdot \left(\frac{P}{P_{\text{crit}}}\right)^2\right]$$
  - Operar perto da janela crítica (`24–28 MPa`, abaixo do teto de `30 MPa` do *Breel Casing*) multiplica a saída de Vapor Supercrítico Denso em até **4×**.
- **Risco & Automação AE2/Redstone:**
  - `28–30 MPa`: sinal de comparador Redstone (`12–14`) + apito de pressão para o AE2 cortar combustível.
  - `30–34 MPa`: válvula de alívio (*blow-off*) libera vapor acumulado.
  - `≥ 35 MPa`: **ruptura localizada do vaso** (danifica o núcleo interno; reparável sem destruir a base).

### Especificação para Contribuidores (Onda 1 — `GregTech-Nexus-Addon`)
- **Classe alvo:** `common/machine/multiblock/noenergy/HyperPressureReactor.java`
- **Estados persistidos (`@Persisted @DescSynced`):** `double pressureMPa` (`0.1..35.0`), `double vesselTempK` (`300..900`), `int overpressureTicks` (`0..100`).
- **Cadência:** atualizar pressão a cada `20 ticks` via `TickableSubscription` em `onStructureFormed`.
- **Saída Redstone:** `getOutputSignal()` mapeado linearmente para `pressureMPa / 30.0` (`0..15`).
- **Modificador de receita:** abaixo de `15 MPa` roda a `1.0×`; entre `22–29 MPa` aplica $\eta_{\text{sc}}(P)$ na saída de Vapor Supercrítico Denso.
- **GameTests obrigatórios:** (1) bônus estável no *sweet spot*, (2) disparo de Redstone em sobrepressão, (3) ruptura/parada limpa em `≥ 35 MPa`.

---

## 2. Reator Criofíssil (EV–IV — Risco Nuclear Real & Ponte para o Tokamak)

Um reator nuclear dedicado ao EV–IV com risco térmico real e recompensa massiva de energia + isótopos:
- **Física do Núcleo:**
  $$Q_{\text{gen}} = k \cdot N_{\text{rods}} \cdot (1 + \alpha \cdot \text{adj}) \cdot E_{\text{fuel}}, \qquad P_{\text{EU/t}} = Q_{\text{gen}} \cdot \eta_{\text{Carnot}}(T_{\text{core}}, T_{\text{coolant}})$$
- **Células Refrigerantes Empilháveis (sem barra de durabilidade):** `NaK Coolant Cell`, `Helium-4 Cell`, `Cryo-Coolant Cell` saturam para `Heated *_Cell` e são `100%` regeneradas no `Vacuum Freezer` / `Cold Ice Freezer` via AE2.
- **Risco:** Passar de $T_{\text{melt}}$ causa **Meltdown Parcial** (derrete varetas, danifica blocos internos do núcleo, radiação local temporária — prejuízo real sem apagar a base).
- **Recompensa:** **`16.384 – 65.536 EU/t`** (8–32 A de EV) + produção de **`Plutonium-239`**, **`Tritium`** e **`Helium-3`**.

---

## 3. Tokamak Evolutivo (HV → EV → IV+)

Em vez de virar sucata após o HV, o **Tokamak** evolui de forma modular quando o jogador troca seus blocos estruturais (bobinas, *blankets*, injetores):
- **Critério de Lawson:** $Q = f(n \cdot \tau_E \cdot T)$.
- **HV (Tipo 0):** fusão D-T / D-He3 (`2.048–4.096 EU/t`).
- **EV–IV+:** trocar as bobinas e injetar **`Tritium` + `Helium-3`** gerados pelo **Reator Criofíssil** escala o ganho até **`32.768 – 131.072+ EU/t`**.

---

## 4. Fórmulas de Engenharia nos Multiblocos Industriais

| Multibloco | Fórmula / Princípio Físico | Alavanca de Otimização (Opcional, nunca trava novatos) |
| :--- | :--- | :--- |
| **`ChemicalPlant`** | **Cinética de Arrhenius + Seletividade:** $v = v_0 e^{-E_a / RT}$ | Subir temperatura acelera até `4×`, exigindo **Catalisador Regenerável (90%)** ou **Gás Inerte** (Ar/N₂) para manter 100% de rendimento. |
| **`MegaAlloyBlastSmelter`** | **Regime Laminar de Têmpera:** $\dot{m}_{\text{cool}} \approx \dot{Q}/\Delta H$ | Casar vazão de fluido refrigerante com a entalpia da liga ativa `2×` velocidade e `-25%` EU. |
| **`ColdIceFreezer` / `BlazeBlastFurnace`** | **Gradiente Térmico ($\Delta T$)** | Manter o loop térmico fechado escala paralelos até `512+`. |
| **`HyperReactor` (UEV+)** | **Ressonância de Plasma:** $P_{\text{eff}} = P_{\max}(1 - e^{-\dot{V}_{\text{plasma}}/V_0})$ | Premia vazão contínua de plasma de alto tier em vez de pingar `1 mB`. |
