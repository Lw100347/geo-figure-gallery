# 煤地物探图件参考仓库

为卫哥的煤炭地质、矿井物探与智能化论文绘图准备的本地对标图索引。数据来自公开画廊 CNS Paper Figure Gallery 与开放获取期刊、arXiv，收录顶刊主图与方向贴合的专业期刊图件。原有 128 张只保存元数据和官方链接。2026 年 12 月 25 日经卫哥确认，另收录 10 张图结构与网络架构参考图原图，见 images/graph-architecture-20261225/。

## 收录规模

索引条目共 128 张，另有原图参考图 10 张。首轮画廊候选池 575 张筛选保留 67 张，正刊 52 张，子刊 10 张，开放获取系列 5 张。2026 年 12 月 22 日扩充 61 张，来自 Scientific Reports、Frontiers in Earth Science、Remote Sensing、Applied Sciences、Energies、Sensors 等开放获取期刊与 arXiv，逐篇打开页面核实题名、期刊、年份与 DOI，重点补瞬变电磁、物理约束神经网络、煤矿透明地质与数字孪生。2026 年 12 月 25 日新增 10 张卫哥提供的图结构与网络架构图截图，裁去手机界面与黑边后存入 images/graph-architecture-20261225/，来源题名与 DOI 待补。

## 分类导航

- 多源地球物理数据融合：17 张，见 [index.md](index.md) 对应分组
- 三维地震与瞬变电磁联合反演：28 张，见 [index.md](index.md) 对应分组
- 物理约束深度学习反演：27 张，见 [index.md](index.md) 对应分组
- 图结构动态三维地质模型更新：26 张，见 [index.md](index.md) 对应分组
- 工作面透明地质保障：30 张，见 [index.md](index.md) 对应分组

## 文件说明

- [index.md](index.md)：按技术线分组的人读索引，含 DOI、高清原图链接、实测 HEX 与版式借鉴点。
- [index.json](index.json)：结构化元数据，供脚本检索和绘图指令单生成。
- [palettes.md](palettes.md)：按流程图、定量结果图、三维模型与空间图汇总的去重色卡。
- [NOTES.md](NOTES.md)：检索词、命中数、筛选标准与未覆盖方向。
- [scripts/fetch_candidates.py](scripts/fetch_candidates.py)：可复跑的候选检索脚本，只用 Python 标准库。
- [images/graph-architecture-20261225/](images/graph-architecture-20261225/)：2026 年 12 月 25 日新增的 10 张图结构与网络架构参考图原图，目录内 README.md 含主题与版式借鉴点。

## 使用方法

1. 画图前先按技术线在 index.md 找 3 至 5 张对标图，点高清原图链接看构图分区。
2. 配色从 palettes.md 取高频色，单图色数控制在 5 色以内。
3. 把对标图链接、HEX 色值和版式借鉴点写进绘图指令单，交给 Antigravity 或 Codex 按真实数据重绘。
4. 中文图件执行卫哥图件规范：宋体配 Times New Roman，四边封闭坐标轴，仅下左朝内刻度，无网格线，图例竖置于图框内空白区。对标图只借构图与配色，不照抄原图内容。
5. 更新候选池：运行 `python3 scripts/fetch_candidates.py --out candidates.json`，再按 NOTES.md 的筛选标准人工复核后更新索引。

## 版权说明

图片版权归原出版方所有。原有 128 张索引条目的原图链接直达 Springer Nature、Elsevier 等出版方官方 CDN 与 PMC 开放数据，本仓库仅保存题名、期刊、年份、DOI、链接、色卡与版式说明等元数据。2026 年 12 月 25 日新增的 10 张参考图为卫哥提供的截图裁剪图，来源与许可待补标注。以上图片均供学术绘图版式参考，正式论文中不得直接使用，如需引用须按原出版方许可办理。

来源画廊：https://daydayup-xq.github.io/cns-paper-figure-gallery/
来源仓库：https://github.com/daydayup-xq/cns-paper-figure-gallery
