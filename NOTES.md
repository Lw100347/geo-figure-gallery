# 检索与筛选记录

检索日期：2026-12-21。数据源为画廊静态接口，说明见 https://daydayup-xq.github.io/cns-paper-figure-gallery/llms.txt 。词条两跳检索每词最多返回 24 条排序靠前命中，下表命中数为接口返回条数，不代表全库总数。

## 指定关键词命中数

| 关键词 | 命中数 |
|---|---|
| geophysics | 0 |
| seismic | 12 |
| inversion | 10 |
| subsurface | 9 |
| tomography | 24 |
| electromagnetic | 15 |
| physics-informed | 0 |
| deep learning | 4 |
| neural network | 2 |
| geological | 13 |
| earth | 24 |
| mining | 24 |
| coal | 0 |
| data fusion | 0 |
| digital twin | 1 |
| uncertainty | 24 |
| benchmark | 24 |
| 3d | 0 |

说明：geophysics、physics-informed、coal、data fusion 在词条索引中无命中，3d 词条分片不存在。相关图件改由 seismic、subsurface、fusion、multimodal、dimensional 等词与学科分片补入。coal 无命中说明画廊内无煤炭主题图，矿业方向靠 mining 词与矿区空间图版式对标。

## 补充同义词命中数

| 关键词 | 命中数 |
|---|---|
| waveform | 5 |
| crust | 8 |
| fault | 17 |
| groundwater | 10 |
| mantle | 24 |
| reservoir | 24 |
| graph | 24 |
| multimodal | 24 |
| fusion | 24 |
| sensing | 24 |
| dimensional | 24 |

## 学科与图型分片

| 分片 | 总命中 | 返回 |
|---|---|---|
| hero-disc-energy-env-pat-pipeline | 67 | 40 |
| hero-disc-ai-comp-pat-pipeline | 293 | 40 |
| hero-disc-phys-eng-pat-pipeline | 102 | 40 |
| hero-disc-energy-env-pat-multipanel | 509 | 40 |
| results-disc-energy-env-pat-quantitative-benchmark | 253 | 40 |
| results-disc-ai-comp-pat-quantitative-benchmark | 114 | 40 |

## 筛选标准

候选池 575 张，保留 67 张。保留标准：

1. 与五条技术线至少一条直接相关，或方法版式可迁移到反演、融合、图结构模型与透明地质展示。
2. 优先 Nature、Science、Cell 正刊，其次高影响子刊。流程图与定量结果图优先。
3. 同一论文最多保留 2 张，通常为主图加一张结果图。
4. 剔除纯生物医学、纯化学、纯天文且版式不可迁移的图。inversion 命中的染色体倒位、tomography 命中的冷冻电镜、mining 命中的数据挖掘类生物论文、benchmark 命中的组学与临床图均按此剔除。
5. 保留少量跨学科方法图，如数字孪生、不确定性校准、图神经网络与逆设计扩散模型，只借版式与配色，不借科学内容。

## 未覆盖方向

1. 煤炭与煤矿井下主题在画廊中基本空白，工作面透明地质只能用矿业空间图、数字孪生与不确定性图对标版式。
2. 瞬变电磁与电阻率法无直接命中，大地电磁只有 1 张入选，电磁法图件需另找地球物理专业期刊对标。
3. 物理约束神经网络无直接命中，用物理引导深度学习与地球物理信息建模两张近似对标。
4. 画廊只收 2024 至 2026 年 CNS 体系图件，煤炭地质与矿井物探专业期刊的图件规范仍以目标期刊指南为准。

## 2026 年 12 月 22 日扩充记录

本轮从开放获取期刊与 arXiv 新增 61 张，总数 128 张。每条均打开论文页面核实题名、期刊、年份与 DOI 或 arXiv 号，与首轮 67 张按 DOI 去重，无重叠。图件直链 14 条为出版方或 PMC 官方单图链接，其余为论文页面链接并在条目 link_note 注明代表图编号。新增条目未取得实测色卡，palette_hex 留空，index.md 标未实测，不编造色值。

| 方向 | 新增 | 主要来源 |
|---|---|---|
| 瞬变电磁、电阻率法、矿井物探 | 11 | Scientific Reports、Applied Sciences、Energies、Sensors |
| 物理约束神经网络地球物理反演 | 13 | Scientific Reports、Remote Sensing、Applied Sciences、Minerals、Frontiers in Earth Science、arXiv |
| 地震反演深度学习与三维解释 | 10 | Scientific Reports、Frontiers in Earth Science、Energies、Applied Sciences、Remote Sensing |
| 煤矿地质、透明地质、数字孪生矿山 | 13 | Applied Sciences、Frontiers in Earth Science、Sensors、Scientific Reports、煤田地质与勘探、煤炭科学技术 |
| 三维地质建模、图神经网络与多源融合 | 14 | Geoscientific Model Development、Scientific Reports、Frontiers in Earth Science、Remote Sensing、Applied Sciences、JGR Solid Earth、arXiv |

筛选标准：与五条技术线直接相关优先，方法流程图与反演结果图优先，同一论文只取一张代表图。检索中多次遇到页面限流，相关候选改用其他已打开核实的论文补足，未纳入图号未经页面核实的候选。

补齐的空白：瞬变电磁煤矿采空区三维反演、钻孔瞬变电磁、电阻率层析与矿井水害探测已有直接条目。物理信息深度学习在大地电磁、电阻率、地震波形与层析反演中的应用已有成组条目。透明工作面、智能开采地质保障、矿山数字孪生已有中文核心与开放获取期刊条目。

仍未覆盖：瞬变电磁与三维地震真正联合反演的同图展示仍少，现有条目多为单方法。图神经网络动态更新地质模型的条目仍以静态建模为主，增量更新过程图不足。新增条目普遍缺实测色卡，后续可按需逐图取色补入 palettes.md。
