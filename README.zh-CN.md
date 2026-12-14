# Type Omega Ideas

[English](README.md) · [Português](README.pt-BR.md) · **中文**

关于 [Type Omega](https://github.com/Type-Omega/TypeOmega)（一个以卡尔达肖夫尺度工厂为核心的格雷科技整合包）的想法与资料汇总。灵感来自 [Supersymmetry-Ideas](https://github.com/SymmetricDevs/Supersymmetry-Ideas)。

**此处的想法并非最终决定。** 本仓库中的任何内容都可能更改或被弃用。已批准的决定仅记录在[开发者文档](https://type-omega.github.io/TypeOmega-Dev-Doc/governance/decisions/)中。

## 科技树

![Type Omega progression tree](techtree/techtree.svg)

科技树编写在 [`techtree/techtree.yaml`](techtree/techtree.yaml) 中，并由 `python3 techtree/render.py` 绘制，因此任何人都可以通过 pull request 进行修改。每个时代的第 2 列为主干：该时代的机器与电路。

## 目录

| 目录 | 主题 |
| --- | --- |
| [`mechanics/`](mechanics/) | 计划实现的机制，优先 Steam → HV |
| [`chemistry/`](chemistry/) | 化学产线、催化剂与闭环流程 |
| [`ores/`](ores/) | 矿物生成与处理 |
| [`megastructures/`](megastructures/) | 巨型结构与超越 MAX 的时代 |

## 提交想法

请提交 issue 或 pull request，在对应目录中添加一个 Markdown 文件。没有严格格式要求；说明玩家要做什么、为什么有趣，以及属于哪个电压等级即可。
