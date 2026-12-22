# CHANGELOG（近期版本账，v68.60 → v68.78）

> 完整历史见引擎。本文件收录本对话推进的版本。v68.60-65 标题速览 + v68.66-78 全文。

## v68.60 — v68.65（标题速览）

- v68.60（2026-08-15）：真实热度标定Gillespie β/γ+meme校准+数据驱动枢纽回灌
- v68.61（2026-08-15）：知乎/小红书专业口径热度直采细化heat_index
- v68.62（2026-08-15）：小红书直采+42校专业口径台账全量
- v68.63（2026-08-15）：新东方招生PDF深度数据挖掘+一志愿真空反向窗口捡漏组合
- v68.64（2026-08-15）：自主数据填充+帕累托前沿+路径检索优化+NN迭代
- v68.65（2026-08-25）：帕累托锁校+风险分桶+Gale-Shapley+技能库审计

## v68.66 (2026-08-26) — 53校PDF批判性重扫（19新校+三模式+门槛坍缩）
台账扩容 34→53 校；panel_extract v2（sub_codes按代码分立）；panel_critique新模块（三模式判别β14/α4/γ6/vacuum10/mixed19；门槛坍缩20校，南昌-100居首；北科大0/74警示confB）；南昌三维裁决；捡漏组合v2。

## v68.67 (2026-08-26) — 二级学科代码级扫描（方向独立判别）
code_level_scan（53校59代码）+code_divergence_report（山西大学必达差100居首：070203伪α vs 070205真空；郑大三代码β梯度314/322/347）；代码级捡漏视图。

## v68.68 (2026-08-26) — 光伏/锂电方向子维度结构化（三链分离+股价实证）
三链分离（光伏≠锂电≠LED）；Wind股价实证（光伏隆基-47%弱周期/锂电宁德+185%景气）；新增pv_solar/lithium_batt字段（独立通道防标尺摊薄）；5所证据校落库。

## v68.69 (2026-08-26) — 七技能全跑核查（拆链断裂修复+坍缩无污染验证）
拆链断裂修复（光伏ETF+35%板块修复，隆基-47%个体价格战以偏概全断裂，pv=1.5）；坍缩无污染验证（β校纯一志愿地板10/13降温=confA硬结论）；语义审计（能量最低点→市场势能低点）；quant-frontier敏感性L1。

## v68.70 (2026-08-27) — 帕累托接入锁校报告标配 + 风险分桶3套方案（P0/P1）
帕累托接入综合排名md（前沿层F1-F3+拥挤度+四维目标）；风险分桶3套（保守捡漏/激进冲高/均衡双核）；Gale-Shapley双边匹配（均衡校居首）。

## v68.71 (2026-08-27) — AdamW 完全替换手工 GD（P2，实证380倍提升）
AdamW替换手工GD（多种子MSE 2.3e-05 vs 8.7e-03=380倍；spearman 0.912替换安全）；保留_train_gd基线对照；实测推翻"小网络AdamW边际收益小"预判。

## v68.72 (2026-08-27) — 外骨骼自我发问驱动：前沿追踪+调剂网络+链级动态调整
frontier_tracker（缩盘/改考/扎堆/降级四类信号，锚校8所，新大扎堆预警）；transfer_network（调剂生源网络：输出端四川大学11/吉大10，精英承接合肥工业7所/广西6所/海大6所）；chain_weight_adjuster（链级ETF驱动pv/lithium权重）。

## v68.73 (2026-08-27) — 极致压榨第一轮：精英生源网络版+扎堆预警列+捡漏交叉验证
精英生源网络版（transfer_quality_score_network）；综合排名md加扎堆预警🔥列（新大/浙理工/云大/山东师/南航5校）；捡漏组合交叉验证（石河子真空驱动vs广西/海大真空+认可度双驱动分化）。

## v68.74 (2026-08-27) — 极致压榨第二轮：计分口径敏感性 + 稳健捡漏交集 v3
计分口径敏感性（旧版石河子0.776居首vs网络版西北师0.772居首,西北师跃升因真空加权非精英生源）；稳健捡漏交集v3（两版TOP6交集5校=石河子/广西/西北师/南理工/杭电,南理工新晋主力网络版质量0.937居首）。

## v68.75 (2026-08-28) — fusion-program-audit v1.3+v1.9整合 + fusion分站接入v1.9三核查
库巡检发现官方v1.9（政策/生态/人才流三核查+Type-E廉政+case_anchors扩充）与我v1.3（四层分离/天眼查穿透/Type-F/Type-G/反幻觉三对策）分叉；整合防增量丢失（v1.9基线+v1.3附录）；fusion.html接入三核查维度+联合体≠一致行动人辨析。

## v68.76 (2026-08-28) — fusion分站扩充新公司图谱 + 主站接入交集v3
fusion.html加新兴聚变公司图谱（中国聚变能源150亿/环流四号/新奥聚变/翌曦科技/贝塔/竞界/星核/原力引擎）+环流四号目标图像；index.html §7加计分口径敏感性note-box（交集v3+南理工新晋主力）。

## v68.77 (2026-08-28) — 实战案例：浙江工业大学讲清楚"Med级"
浙工大实战案例（8件材料全溯源confA/B）：2026一志愿19全录/必达285/承接5所985落榜生；Med级讲清（conf标可靠性,Med/High/Low标重要性——浙工大从无名到第3名=High级,承接985落榜生=Med级强化判断）；humanizer核查三层过。

## v68.78 (2026-08-28) — 全面接入软科2025物理排名（学科实力参考+动量）
rank_ruanke_phy补全38→75校（2025软科物理110校,中科大1/北大2/复旦3/南大4/上交5/清华6/华科7/吉大8/浙大9/山西大学10）；rank_ruanke_momentum（2024vs2025,南昌大学上升33/云南师大29/河南大学21/西南交大16）；南昌双重信号（坍缩-100+软科上升33=2027报考窗口交叉印证）。

## v68.79 (2026-10-04) — 许可协议更替（AGPL-3.0，机主105号裁示分层组合执行）

- LICENSE 由 MIT 更替为 AGPL-3.0 全文（原 MIT 保留于 LICENSE.MIT，沿革见 NOTICE）
- 新增 NOTICE：许可沿革通告+协议分层判定（本项目无算力调度类服务组件，不设 SSPL 增补层）
- README 头部增设许可声明段
- 执行席：守藏席（文书席，DF-DOC-01）；依据：2026-10-03 全局声明+105 号裁示件

## v68.81 (2026-12-19) — 2026级官方名单核实：北科大0/74证伪撤下 + 南昌278双源一致 + fusion事实层独立仓

> 执行席：K3 云端席；授权：机主「行」（2026-12-19）。方法：官方公示附件逐行统计＋多源交叉，证伪不删档。

- **北科大 0/74 证伪（confA）**：数理学院官网 2026-04-05 一志愿拟录取名单 PDF 逐行统计——物理学 070200 实录 57 人（全院 136 人）。原「74 复试 0 录取」系误读（74 若为复试人数，对 57 录取≈1.30 正常差额比）。
- **级联修正**：README 核心结论 #2 撤下改写；panel_critique.json 刷人异常移除该条并新增「伪证轨迹」留档；模式校名 gamma 撤北科大（5 校），分布改 gamma=5+pending_reclassify=1（合计 52+1=53 自洽），模式待重判不得直接改判 β；门槛坍缩 TOP 北科大条降级待核（与 2026 校线 313 回升 36 分方向不一致，confB）；捡漏组合 v2 剔除依据注记失效待重评。
- **南昌大学 278 复验（confB+）**：第三方整理官方名单口径 070200 统考拟录取 34 人、区间 278-363、中位 302.5，与台账吻合；官方公示页存在性确认、附件公示期已过未逐行复核，暂不升 A。
- **fusion 事实层独立仓**：新建 moonhwm/fusion-fact-ledger（星火一号档案+防串位登记 5 件），fusion.html footer 与 README 接入取数源链接。
- **失败留痕**：研硕网转载页 403 一次；南昌大学官方附件撤下一次——均换通道或如实降级。
- **回退项**：①北科大模式重判与捡漏重评需源环境完整台账重跑引擎；②北科大校线 313 与南昌 278 待官方原文升 A；③v68.80 接手体检草案（doctor 自检模块）未推送且随沙箱迁移散失，如需另行重做；④源环境（幻16/守藏席侧）台账若仍挂 0/74 警示需同步级联修正。
- **推送留痕**：首轮 push_files 漏传本文件，次轮补推（commit 分离），自报 bad=0 口径如实登记。

## v68.82 (2026-12-22) — README 与实仓对齐（部分公开口径登记）

> 执行席：K3 开发席（团队仓库维护轮）；授权：机主「补全已确认缺漏 / 无法确认的改文档或列待确认」。

- **改了什么**：仅改 `README.md` 与 `VERSION`，代码与台账零改动。
  - 「仓库结构」改为逐目录实测口径：`scoring_system/` 19 个 .py、`data/` 7 份摘要台账、`docs/` 18 件，删除 `tests/`、`config/`、`panel_research.db` 三个不存在的条目。
  - 新增「仓库现状（部分公开）」节：逐条列出 `tests/`（581 项）、`config/weights_v50.json`、`data/schools.json`、`data/panel_pdf_ledger.json`、`data/panel_research.db`、`scoring_system/continuous_fn.py`、`tools/` 三件的缺失与影响。
  - 「快速开始」改为按现有入仓件可跑的三条命令（门面导入、链级权重建议、静态站），并标注依赖缺失件入口的报错形态。
  - 「交付清单」「隐私口径」同步改为实测口径。
- **为什么**：原 README 声称的 `tests/`（581 项 pytest 全绿门槛）、`config/`、`panel_research.db`、`continuous_fn.py` 在仓内与 git 全历史中均不存在（本仓为单提交快照，`git log --all --name-only` 无对应路径），README 的复现指引无法执行；`engine.py` 第 9 行 import `continuous_fn` 直接 ImportError。测试基线、权重与原始底账不得凭空重建，故只改文档。
- **遗留**：
  1. `tests/`、`config/`、`data/schools.json`、`data/panel_pdf_ledger.json` 未入仓 —— 补齐需仓主提供原件，四件齐备方可复跑。
  2. `scoring_system/continuous_fn.py`（`log_scaled`/`cscaled`）缺失，`engine.py` 不可用 —— 重写会改变全库分数与排名，待仓主提供原件或授权附口径重写。
  3. `panel_research.db`：按 `docs/SQL结构化交付说明.md` 重建 或 补原库，待仓主裁。
  4. `SYNC_MANIFEST_20261011.md` 声称已同步的 `tools/` 三件实物未入仓 —— 补件或修清单，待仓主裁。
  5. `site/index.html` 仍带「581 passed」历史口径（2026-08-28 报告原文，属站点内容非文档索引），未改；如需撤回须连同站点文案一并处理。
  6. `scoring_system.__version__` 仍为 `68.78`（与 `VERSION` 文件 `v68.82` 不联动，历史既有现象，本轮只登记不擅改代码）。

## v68.83 (2026-12-22) — 重建 `continuous_fn.py`（原件不可得，按调用面最小兼容重写）

> 执行席：K3 开发席（团队仓库维护轮）；授权：机主「先修 continuous_fn.py……找到原件直接恢复，只能重写则按调用点实现最小兼容版本并注明重建依据/假设」。

- **先证「无法忠实还原」**：`engine.py` 第 9 行是仓内唯一导入点，`compute()` 内 `sc()` 是唯一调用面（`log_scaled(raw,max,tgt)`、`cscaled(raw,max,tgt,fn,params)`）；`git log --all --name-only` 全历史无该路径，`/workspace`、`/home/trae` 与全盘 `find` 均无 `continuous_fn*` 副本，`.mimosa` 基线仅存 `engine.py` 快照，`deliverables/*.ucb` 不含源码。**结论：原件不存在于可得材料中，只能重写。**
- **改了什么**：新增 `scoring_system/continuous_fn.py`（唯一代码改动，未动 `engine.py` 任何一行，未改权重表、维度构成、守门员逻辑与排名口径）。
  - `log_scaled`：`target · ln(1+raw)/ln(1+max_raw)`，raw≤0→0，raw≥max→target，越界截断。
  - `cscaled`：支持 `log/linear/sqrt/pow/sigmoid`；未知函数名回退 log 并记入模块级 `UNKNOWN_FNS`（不抛错，避免缺配置时引擎整体不可用）；`max_raw≤0` 或 `target≤0` 返回 0.0，杜绝除零。
  - 模块头部逐条写明：重建依据（`engine.py` 调用面 + `calibrate_max_raw()` 注释 + `docs/交接文档_评分系统_v68.69.md` 第三节的 `physics_scale` 口径）、5 条假设、未覆盖范围与风险。
- **为什么这样定端点**：`calibrate_max_raw()` 注释「以数据实际最大值做标定，保证满分在数据上可达」与交接文档 `physics_scale = physics_target / sum(w)` 共同锁死 0→0、max→target、满分不随 max_raw 变化；压缩形状（自然对数 + log1p）无任何仓内线索，属推定。
- **验证**：`import scoring_system` OK（`__version__`=68.78）；`from scoring_system.engine import ...` 由 ImportError 变为 OK；合成数据 + 合成 cfg 的 30 项冒烟断言全过（端点、单调、截断、除零、未知函数回退、`score_all` 排名连续/降序/守门员罚分/独立 pv-lithium 通道）；`rank_all()` 仍按既有缺口抛 `FileNotFoundError`（缺 `data/schools.json`）。
- **排名影响**：修复前引擎**不可导入**，无任何可对照输出；修复后排名逻辑与权重零改动，但**无法产出与 v68.78 可比的真实分数**——真实主库与权重（`data/schools.json`、`config/weights_v50.json`）未入仓。因此本条目**不声称**「排名不变」或「分数已复原」；若原件用 log10/分段/分位标定，同权重下分数与维度间压缩比会不同。
- **文档**：README「仓库结构」19→20 个 .py；缺口表 `continuous_fn.py` 行改为「已重建（非原件）」；「未补齐的理由」补例外说明；「待仓主确认」第 2 项改为待原件校验、新增第 3 项主库/权重缺失；快速开始加 engine 导入自检；交付清单同步。`VERSION` → v68.83。
- **清理**：删除上轮遗留在仓根的推送补丁 `push_7cb296e.patch`（本席自制临时产物，非仓库内容；其中 README/CHANGELOG 改动已全部落在正文）。
- **遗留**：
  1. 标度压缩形状无原件可校；仓主若提供原件，应替换本文件并重跑新旧分差对照。
  2. `data/schools.json` + `config/weights_v50.json` 仍缺，真实排名与「深大 28.26 / 南昌 24.63」等历史分数无法复算。
  3. `scoring_system.__version__` 仍为 `68.78`（历史既有：代码常量不随 VERSION 联动，本轮仍不擅改）。

## v68.84 (2026-12-22) — 缺失四件穷尽检索 + 可执行恢复方案（无任何推测数据入仓）

> 执行席：K3 开发席（团队仓库维护轮）；授权：机主「先在 5 个仓库与 /home/trae 全量搜索四件及其引用/备份/历史版本；找不到就出可执行恢复方案，不凭空生成 53 校数据或 581 项测试，不提交推测数据」。

- **检索范围与结论**：`tests/`、`config/`、`data/schools.json`、`data/panel_pdf_ledger.json` 在本环境**零命中**。
  - Git：`git fetch --unshallow` 后共 50 个提交，`--diff-filter=D` 与 `rev-list --objects --all` 均无这四件路径；主线为 ae6a91d(v68.81)→7cb296e(v68.82)→0b954b2(平台快照)→6587f90(v68.83)。
  - 5 仓文件系统：按文件名/目录检索零命中；命中的 `tests/` 目录属百炼适配器与 livability 技能，异构。
  - `/home/trae`：仅 `.gitconfig`；`/mnt` 为空（`panel_extract.TEMP=/mnt/agents/temp` 的原 PDF 目录不存在）。
  - 归档：11 个 zip 为 persona/技能包，7 份 `.ucb` 为文本交付件，均无数据。
  - 线索：`qoder-skills-hub/.../cron-task-forge/references/card_template.md:21` 指向原件在原 K3 沙箱 `<输出区>/评分系统_优化版/data/`；镜像仓 `p0.part:174` 另写「120 schools.json」，与 113 口径冲突。
  - 已排除的替代源：`grad-path-scorer` 的 43 校 benchmark（异构字段、自注估算占位）、`site/data.js`（仅汇总图表数据）、`panel_critique/panel_code_scan/panel_only_roster`（仅摘要）。
- **可恢复性判定**：
  - `config/weights_v50.json`：仅 `semi=8.0`、`photo=3.0`、`pv=1.5`、`lithium=2.0`、`max_raw=auto` 有据；其余 10+ 键无值，且无法用「深大 28.26/南昌 24.63」反解（未知量远多于方程）→ 必须原件。
  - `data/schools.json`：字段契约可完整写出（models 必填 11 维 + engine 13 字段 + dual_cert/local_mis/fallback/comfort/eng_cluster + grasp 的 score_must/notes + nn 的 admit_panel_2*/tuimian_ratio），但真实值仅深大 semi/photo、南昌 photo、5 校 pv/lithium，覆盖率 <2% → 必须原件。
  - `data/panel_pdf_ledger.json`：结构由 `panel_extract.extract_all()` 写死（校→年份数据→sub_codes），仓内摘要只覆盖 4 校方向分裂/8 条坍缩/53 校模式，缺逐年数值 95% → 原件 JSON 或 53 份 PDF 二选一。
  - `tests/`：全无源码，仅剩 `test_v68_39`、`test_engine.py` 两个名字与 570/581 两个互斥计数 → 必须原件；新写测试不冒充基线。
- **新增 `docs/恢复方案_缺失四件_v68.84.md`**：检索复现命令、逐件判定、字段契约、阶段 0-3 落位与验收脚本、5 条回归锚点（深大 28.26/南昌 24.63/东华 8.98/南昌 -100/pv·lithium 1.5·2.0）、需仓主提供的 6 项清单（含格式与验收标准）、明确不做清单。
- **为何四件齐备仍不能全绿**（方案第五节）：门面引用 37 模块仅存 15，缺 22 个（lock_plan/nn_ensemble/textbook_family 等）；API 断链 3 处（`rank_report` 调 `grasp_rating.rating_all` 与 `engine.load_schools`，`pareto_front` 三参调 `rate`）；`numpy/pdfplumber/pydantic/pytest` 均未安装；且 `facade` 读 `weights_v50.json` 而 `chain_weight_adjuster` 读 `weights.json`。
- **改动范围**：新增 1 份方案文档 + README 索引（docs 16→17 件、待确认节加方案指针、版本账区间）+ 本条目 + `VERSION`。**代码与数据零改动，未生成任何数据或测试。**
- **遗留**：四件仍缺；排名与 581 基线不可复现；需仓主按第六节清单提供原件（或授权把测试门槛改为「仅覆盖现存 15 模块」）。
