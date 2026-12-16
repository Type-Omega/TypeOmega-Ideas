# 高风险热力学、核裂变循环与工程公式

[English](high-risk-thermodynamics-and-formulas.md) · [Português](high-risk-thermodynamics-and-formulas.pt-BR.md) · **中文**

> **此处仅为构想，并非最终定案。** 所有数值与机制将在实机测试后调整。已批准的设计决策记录于 [TypeOmega-Dev-Doc](https://type-omega.github.io/TypeOmega-Dev-Doc/governance/decisions/)。

## 1. `HyperPressureReactor`（蒸汽时代 — 可选的高风险高回报循环）

- **为何建造（独特回报）：** 它是**致密超临界蒸汽**的高产来源，可驱动重型蒸汽设备与超临界蒸汽涡轮（`SupercriticalSteamTurbineMachine`，IV 级基础输出 `16,384+ EU/t`，并可作为 HV–EV 过渡能源）。不想承担风险的玩家使用常规锅炉不会有任何损失——完全可选。
- **热力学（朗肯过热曲线）：**
  $$\eta_{\text{sc}}(P) = \eta_0 \cdot \left(1 - e^{-P / P_{\text{ref}}}\right) \cdot \left[1 + \beta \cdot \left(\frac{P}{P_{\text{crit}}}\right)^2\right]$$
  - 在临界窗口（`24–28 MPa`，低于布里尔外壳 `30 MPa` 上限）内运行，可将致密超临界蒸汽产量提升至最高 **4×**。
- **风险与 AE2/红石自动化：**
  - `28–30 MPa`：红石比较器输出（`12–14`）并鸣笛预警，便于 AE2/红石切断燃料。
  - `30–34 MPa`：泄压阀自动**放空**多余蒸汽。
  - `≥ 35 MPa`：**局部容器破裂**（损坏反应堆核心内部方块，可修复，不会炸毁整个基地）。

### 贡献者实现规范（第一阶段 — `GregTech-Nexus-Addon`）
- **目标类：** `common/machine/multiblock/noenergy/HyperPressureReactor.java`
- **持久化状态（`@Persisted @DescSynced`）：** `double pressureMPa` (`0.1..35.0`)、`double vesselTempK` (`300..900`)、`int overpressureTicks` (`0..100`)。
- **模拟频率：** 在 `onStructureFormed` 注册 `TickableSubscription`，每 `20 ticks` 更新一次压力。
- **红石输出：** `getOutputSignal()` 线性映射 `pressureMPa / 30.0`（`0..15`）。
- **配方修改器：** 低于 `15 MPa` 按 `1.0×` 运行；`22–29 MPa` 区间按 $\eta_{\text{sc}}(P)$ 倍增致密超临界蒸汽产出。
- **必测 GameTest：** (1) 最佳压力区稳定增产，(2) 超压触发红石信号，(3) `≥ 35 MPa` 破裂并安全停机。

---

## 2. 低温裂变反应堆（EV–IV — 真实核风险与托卡马克桥梁）

专为 EV–IV 设计的裂变堆，兼具真实热风险与高额发电/同位素回报：
- **堆芯物理：**
  $$Q_{\text{gen}} = k \cdot N_{\text{rods}} \cdot (1 + \alpha \cdot \text{adj}) \cdot E_{\text{fuel}}, \qquad P_{\text{EU/t}} = Q_{\text{gen}} \cdot \eta_{\text{Carnot}}(T_{\text{core}}, T_{\text{coolant}})$$
- **可堆叠冷却单元（无耐久条）：** `NaK Coolant Cell`、`Helium-4 Cell`、`Cryo-Coolant Cell` 吸热饱和后变为 `Heated *_Cell`，可通过 AE2 送入 `Vacuum Freezer` / `Cold Ice Freezer` 100% 再生。
- **风险：** 超过 $T_{\text{melt}}$ 将引发**局部堆芯熔毁**（熔毁燃料棒、损坏内部堆芯方块并产生短暂局部辐射，不会摧毁整个基地）。
- **回报：** **`16,384 – 65,536 EU/t`**（EV 级 8–32 A）+ 增殖 **`Plutonium-239`**、**`Tritium`** 与 **`Helium-3`**。

---

## 3. 演进型托卡马克（HV → EV → IV+）

**托卡马克**在 HV 之后不会沦为废铁，而是通过替换结构方块（线圈、包层屏蔽、注入器）实现模块化升级：
- **劳森判据：** $Q = f(n \cdot \tau_E \cdot T)$。
- **HV（0 型文明）：** 基础 D-T / D-He3 聚变（`2,048–4,096 EU/t`）。
- **EV–IV+：** 升级线圈并注入**低温裂变堆**产出的 **`Tritium` + `Helium-3`**，聚变增益可提升至 **`32,768 – 131,072+ EU/t`**。

---

## 4. 工业多方块工程公式

| 多方块 | 公式 / 物理原理 | 优化杠杆（可选，不卡新手） |
| :--- | :--- | :--- |
| **`ChemicalPlant`** | **阿伦尼乌斯动力学 + 选择性：** $v = v_0 e^{-E_a / RT}$ | 升温最高可加速 `4×`，需配合**可再生催化剂（90% 回收）**或**惰性气体**（Ar/N₂）维持 100% 产率。 |
| **`MegaAlloyBlastSmelter`** | **层流淬火：** $\dot{m}_{\text{cool}} \approx \dot{Q}/\Delta H$ | 冷却液流量匹配合金熔融焓即可激活层流态（`2×` 速度，`-25%` EU）。 |
| **`ColdIceFreezer` / `BlazeBlastFurnace`** | **热梯度（$\Delta T$）** | 维持闭环温差可将并行数扩展至 `512+`。 |
| **`HyperReactor` (UEV+)** | **等离子体共振：** $P_{\text{eff}} = P_{\max}(1 - e^{-\dot{V}_{\text{plasma}}/V_0})$ | 奖励持续的高阶等离子体流量，而非每次只滴入 `1 mB`。 |
