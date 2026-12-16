# 卡尔达肖夫规模、巨构耦合与宏批处理

[English](kardashev-scale-and-coupling.md) · [Português](kardashev-scale-and-coupling.pt-BR.md) · **中文**

> **此处仅为构想，并非最终定案。** 所有数值与机制将在实机测试后调整。已批准的设计决策记录于 [TypeOmega-Dev-Doc](https://type-omega.github.io/TypeOmega-Dev-Doc/governance/decisions/)。

## 1. 不崩 TPS 的真实规模（千 → 百万 → 十亿）

巨构绝不应只是锁在 192–256 并行的放大版普通机器。为了支撑终局宏伟工程：
- **0 型文明（Steam–HV）：** `1 – 64`（精度与物流入门）。
- **I 型文明（EV–LuV）：** **千级**（`2,048 – 16,384` 有效并行）。
- **II 型文明（ZPM–UHV）：** **百万级**（通过并行 × 线程 × 配方压缩达到每周期 $10^6+$）。
- **III 型 – Ω 型（UEV–MAX+）：** **十亿级**（每 `20 ticks` 以 `long`/`BigInteger` 计算 $10^9+$ 吞吐量，并以压缩批次直接输出至 AE2/ME Stocking）。

---

## 2. 28 座巨构：公式、耦合与专属定位

- **0 型文明（HV）：** `National Dispatch Center`（无线损耗按 $\propto e^{-N/k}$ 指数下降）、`Cosmodrome`（$\Delta v$ 发射窗口优化）、`演进型托卡马克`（劳森判据从 HV 演进至 IV+）。
- **I 型文明（EV–LuV）：** `Automated Stripmine`（地震共振 $\eta(f) = \frac{1}{1 + ((f-f_0)/\Delta f)^2}$ 开采深层基岩矿脉，最高 `8,192` 并行）、`Equatorial Shipyard`（轨道蜂群最优滑道数 $S^*$ 权衡 $1/\sqrt{S}$ 速度与 $S^{1.35}$ 协调能耗）、`Planetary Seeder Nexus`（C/N 化学计量 `4,096` 并行）、`Yggdrasil Orchid`（比尔-朗伯 + 米氏方程最佳深度 $z^*$，独占 `typeomega:orbital_xeno_botany`，最高 `16,384` 并行）、`Precursor Dyson Sphere`（最多 `10,000` 模块 + 恒星收割阶段）。
- **II 型文明（ZPM–UHV）：** `Stellar Containment Chamber`（正向增益拓宽共振/热窗口）、`Star Lifter`（直供日冕等离子体使 `Stellar Hoop` 启动耗电减半）、`Stellar Hoop`（日冕温度 $T(h)$ + `32k–131k` 并行）、`Matrioshka Brain`（基于朗道尔极限的 $\Psi$ 算力循环降低同星系巨构能耗指数）、`Stellar Engine`（星系区域物理增益）、`Precursor Science Nexus`（基于 $\Psi$ 的无工作台科研）、`Neutronium Gigaforge`（潮汐重力梯度同位素分离）、`Nidavellir Hyperforge`（独占 `typeomega:degenerate_forging`，一步合成旧版 6–8 步合金，有效并行 `250k+`）、`Hyperstructural Assembly Yard`（$\Psi$ 加持的 `100k+` 并行装配线）、`Fusion Suppressor`（注入 Fe/Ni 触发超新星/黑洞坍缩）。
- **III 型文明（UEV–UXV）：** `Interstellar System Creator`（定制恒星维度物理常数）、`Kugelblitz Containment Silo`（$E=mc^2$ 霍金辐射缓存 $\propto 1/M^2$）、`HRAE-MC`（爱丁顿吸积 + 彭罗斯自旋提取）、`Nanite Disassembler`（`1M+` 并行且 100% 回收催化剂）、`Dimensional Tearer`（千万级 `typeomega:spacetime_refining`）、`Black Hole Suprashell`（时间膨胀 $\tau = \sqrt{1-r_s/r}$ 与 Geroch 降能，亿级规模）、`Solar System Disintegrator`（三层拆解恒星系产出十亿级 r-过程/铂系矿粉）。
- **IV 型 & Ω 型（OpV–MAX+）：** `Basement Gateway`（十亿级/秒 r-过程输入，需 `Strangelet Catalysts` 稳定）、`Birch World`（负耗时 `Causal Inversion` 十亿级批处理，债务达上限安全暂停）、`Quasi-Stellar Obliterator`（按队伍累计负熵，完成 Ω 型文明战役）。

---

## 3. 新材料、同位素与配方类别

- **配方类别：** `typeomega:supercritical_thermodynamics`（Steam）、`typeomega:fission_cryo`（EV–IV）、`typeomega:orbital_xeno_botany`（LuV）、`typeomega:degenerate_forging`（UHV）、`typeomega:spacetime_refining`（UEV–UXV）。
- **同位素与流体：** `Supercritical NaK`、`Heated Cryo-Cell`、`Plutonium-239`、`Tritium`、`Helium-3`、`Cf-252`。
- **奇异材料：** `Coronal Plasma Alloy`、`Degenerate Neutronium`、`Strangelet Catalyst`、`Causal Glass`、`Baryonic Condensate`。
