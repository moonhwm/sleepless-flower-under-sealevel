# 登月者的花未眠 · 海平面下的花未眠
### Sleepless Flower Under Sea Level — 物理硕士择校评分系统

> **许可声明**：软件代码以 **AGPL-3.0** 分发（沿革见 [NOTICE](NOTICE)；原 MIT 保留于 [LICENSE.MIT](LICENSE.MIT)）；data/ 数据集适用 **ODbL-1.0**；文档附件适用 **CC BY-SA 4.0**（分层组合依 118 号声明口径）。

> 川端康成凌晨四点看海棠花未眠。这个项目的所有核查也发生在无人值守的夜间批次里——数据在海平面下静静生长，花在水面上开。

一套为**一位 2027 届物理学考研人**定制的择校量化决策系统 + 交互式研究站。把"考多少分、报哪所学校、落榜往哪调"建成可计算、可审计、可回测的概率模型。

**交互式研究站**：见 `site/`（静态 HTML，打开 `index.html` 即读；十章交互报告 + 聚变核查分站 fusion.html + 元叙事分站 narrative.html，全部数字可下钻到信源，封面内嵌 TED 式演讲音频与夜海环境音）。 聚变已核事实自 2026-12-19 起由独立仓 [fusion-fact-ledger](https://github.com/moonhwm/fusion-fact-ledger) 维护（星火一号档案＋防串位登记），本分站为事实层、本仓评分权重不变。

---

## 核心结论（2026-08-28，data_cutoff）

1. **0702 物理学考研全市场降温（confA）**：13 所零调剂堡垒校中 10 所纯一志愿地板分下降（南昌大学 374→278 = -96，南京师大 -69，哈工大 -68）；国家线 A 区 2024 顶 288 → 2026 谷 275。
2. ~~北京科技大学 2026 一志愿复试 74 人录取 0 人~~ **已证伪撤下**（2026-12-19，v68.81）：官方一志愿拟录取名单逐行统计，物理学 070200 实录 **57 人**（confA，[数理学院公示](https://shuli.ustb.edu.cn/tzgg/d852a7f6312a4b9591b6e08c94f56ba6.htm)，2026-04-05）；附记 2026 复试线 313 较 2025 回升 36 分（confB）。「堡垒翻脸」叙事在北科大支点不成立。
3. **同校不同命**：山西大学 070203 必达 385 vs 070205 必达 285，同校差 100 分；郑州大学三代码全 β 但 314/322/347 梯度——择校必须按二级学科代码，不是按校名。
4. **三链分离**：光伏（ETF +35% 修复中，隆基 -47% 系个体价格战）≠ 锂电（ETF +101% 全链景气）≠ LED（南昌硅基 LED / 深大光电不在光伏锂电链）。
5. **捡漏组合 v3（口径交集）**：两版计分口径 TOP6 交集 5 校 = 石河子/广西/西北师/**南理工**/杭电（南理工新晋主力，精英生源 4 所 985+真空 0.789）。
6. **软科排名动量（v68.78 新接入）**：南昌大学 2024→2025 上升 **33 位**（93→60），叠加门槛坍缩 -100——2027 报考窗口双重信号。

## 仓库结构（2026-12-22 逐目录核对）

```
scoring_system/   评分引擎 20 个 .py（19 模块 + 门面 __init__.py：引擎核心/连续标度(重建)/面板批判/三模式/坍缩检测/代码级扫描/热度传染/捡漏组合/帕累托/前沿追踪/调剂网络/链级调整/AdamW…）
data/             7 份结构化台账：53校批判摘要/代码扫描摘要/国家线/花名册/链级证据/链级敏感性/软科排名(75校)
site/             交互式研究站（主站+聚变核查分站+元叙事分站，零构建 vanilla JS，canvas 手写图表，懒渲染）
docs/             深度报告 + 交接文档 + 用户画像 + 演讲稿 + 视频策划 + 实战案例 + SQL说明 + 缺失件恢复方案（17 件）
deliverables/     20261009 批交付件（claims/otl/compressed）
CHANGELOG.md      诚实版本账（v68.60 → v68.84）
```

## 仓库现状（部分公开）

本仓是**部分公开快照**：引擎源码与台账摘要已入仓，引擎依赖的原始台账、权重配置与测试套件未随仓发布。下表为实测缺口，均可在仓内复现（`git log --all --name-only` 全历史亦无对应路径）：

| 此前 README 声称 | 实测 | 影响 |
|---|---|---|
| `tests/` 581 项 pytest | 仓内无 `tests/`，历史亦无 | 无法复跑，不再声称「581 全绿门槛」 |
| `config/` 权重配置 v50 | 仓内无 `config/` | `facade._load`、`engine.score_all`、`chain_weight_adjuster.apply_weights` 抛 `FileNotFoundError` |
| `data/schools.json`（主库） | 缺失 | `rank_all()` / `evaluate_school()` 无法运行 |
| `data/panel_pdf_ledger.json`（53校底账） | 缺失 | `critique_all()` / `code_level_scan()` 无法重跑；仓内仅留其派生摘要 |
| `data/panel_research.db`（SQLite） | 缺失 | 结构说明在 `docs/SQL结构化交付说明.md`，库不在 |
| `scoring_system/continuous_fn.py` | 原件缺失 → **v68.83 已按调用面重建（非原件）** | 导入已恢复，`engine` 可 import、可跑；标度形状为推定，见模块头部「重建依据/假设」 |
| `tools/`（`bailian_three_model_probe.py` 等 3 件） | 缺失 | 见 `SYNC_MANIFEST_20261011.md` 第一节清单 |

**未补齐的理由**：上列件在本仓 git 全历史中均无痕迹（本仓为单提交快照），无任何可复算来源；测试基线、权重与原始台账属方法论核心，凭空重建等于伪造，故不补，改列入下方待确认项。唯一的例外是 `continuous_fn.py`——它的调用面被 `engine.py` 完整确定（两个函数、两种调用签名、端点语义），可按最小兼容口径重建，但**分数形状仍属推定**，不宣称与原环境一致。

## 待仓主确认

> 四件的逐项检索证据、字段契约、恢复步骤与验收锚点见 [`docs/恢复方案_缺失四件_v68.84.md`](docs/恢复方案_缺失四件_v68.84.md)。

1. **`tests/` 与 581 项基线**：是否补入？若要恢复可复现的「全绿门槛」，需 `tests/`、`config/`、`data/schools.json`、`data/panel_pdf_ledger.json` 四件齐备，缺一不可跑。
2. **`continuous_fn.py`（v68.83 已重建，待原件校验）**：`log_scaled` / `cscaled` 原件全历史与全盘检索均无。现版本按 `engine.py` 调用面重写：`log_scaled(raw,max,target)=target·ln(1+raw)/ln(1+max)`，`cscaled` 支持 `log/linear/sqrt/pow/sigmoid`，未知名字回退 log 并记入 `UNKNOWN_FNS`。端点语义（0→0、max→target）由 `calibrate_max_raw()` 注释与交接文档第三节确定，但**压缩形状是推定**；如仓主持有原件，请替换本文件并重跑新旧分差对照。
3. **`rank_all()` 缺 `data/schools.json` + `config/weights_v50.json`**：引擎本身已可跑（`engine.score_all(schools, cfg)` 可传自定义数据），但仓内无真实主库与权重，无法产出与 v68.78 可比的真实排名。
4. **`panel_research.db`**：按 `docs/SQL结构化交付说明.md` 从 `data/*.json` 重建，还是补入原库？
5. **`tools/` 三件**（`bailian_three_model_probe.py`／`persona_to_3d.py`／`world_emergence.py`）：`SYNC_MANIFEST_20261011.md` 声称已同步，实物未入仓 —— 补入实物，还是修正该清单？

## 快速开始（按现有入仓件可跑）

```bash
# 1. 门面导入（不依赖缺失件，仅注册可用符号）
python3 -c "import scoring_system as s; print(s.__version__)"

# 2. 引擎导入（v68.83 起不再 ImportError；仍需自备 schools/cfg 才能算真实分）
python3 -c "from scoring_system.engine import score_all; print('engine import OK')"

# 3. 链级权重建议（只读 data/pv_lithium_chain.json，仓内已有）
python3 -c "from scoring_system import chain_suggest_weights; print(chain_suggest_weights())"

# 4. 交互式研究站（零构建静态站）
cd site && python3 -m http.server 8000            # http://localhost:8000
```

依赖 `data/schools.json` / `data/panel_pdf_ledger.json` / `config/weights_v50.json` 的入口（`rank_all`、`critique_all`、`apply_weights`）在缺件状态下会抛 `FileNotFoundError`，恢复路径见上节。

## 交付清单（本仓库全部产物）

| 类别 | 内容 |
|---|---|
| 引擎代码 | `scoring_system/` 20 个 .py（engine/continuous_fn(重建)/panel_critique/panel_extract/contrarian_portfolio/heat_crawler/gillespie/crowd_dynamics/social_heat×2/pareto_front/frontier_tracker/transfer_network/chain_weight_adjuster/nn_deep(AdamW)/models/facade/grasp_rating/rank_report…） |
| 数据台账 | `data/` 7 份摘要台账（53校批判/59代码扫描/链级证据/敏感性/国家线/花名册/软科排名75校）；原始底账与 `panel_research.db` 未入仓 |
| 交互网站 | `site/`（主站十章 + fusion.html 聚变核查[含新兴公司图谱+三核查维度] + narrative.html 元叙事，音频内嵌，canvas 手写图表） |
| 文档 | `docs/`（53校重扫/方向级扫描/光电三链/交接文档/Luna范式画像/演讲稿/B站视频策划/浙工大实战案例/稳健捡漏v3/软科排名接入/SQL说明） |
| 多媒体 | 封面意象图 + 根系意象图 + 演讲开场音频（TED 独白）+ 海浪环境音（托管于公开链接） |

## 方法论四件套

- **三录取模式判别**：β 零调剂堡垒 / α 过线即录 / γ 高调剂陷阱 / **vacuum 真空窗**（本系统新增——γ 结构但通过率≥0.9 时，调剂填的是空缺名额而非刷一志愿；伪 α 警示：盘≤5 且必达≥380 的小盘高门槛）。
- **无污染验证**：新东方 PDF"必达分"含调剂抬价（广西科技必达 373 但一志愿地板≈265）；β 校纯一志愿地板分才是降温判断的干净证据。
- **conf 三级标注**：A 官方/公示，B 转引/估算，C 假设；存疑结论永远带降级标签，且**证伪不删档**——北科大 0/74 曾挂 confB 待核，2026-12-19 被官方名单证伪后移入 `data/panel_critique.json` 伪证轨迹（v68.81）。
- **param_registry**：231 项预设参数全带 rationale + 来源 + 置信度，audit() 缺解释 = 0 为硬门槛。

## 用户画像（Luna 趋近范式）

本系统的主人把自己叫作 **YangMovePlasmaToLuna**——把等离子体物理的志向，向月亮那个方向移动。承认差距（"再次复习难考上大连理工相关课题组"），保持逼近（Move to），拒绝浪漫化误读（明确不是"白月光/朱砂痣"）。与"花未眠"合为完整元叙事：**海平面下的花未眠，是向 Luna 移动的等离子体**。详见 `docs/用户画像_Luna趋近范式.md`。

## 隐私口径

- 身份证号、准考证号、成绩单编号、详细门牌、家庭成员姓名：**不落库，也不在仓库中**；隐私断言的姓名清单经环境变量 `FAMILY_NAMES_CSV` 注入，开源仓库零字面量（`tests/` 未随本仓公开，故 `tests/private_names.json` 的 gitignore 规则仅为历史约定）。
- 名单数据只存考生编号 + 分数统计量，不落姓名；套磁信模块（含真实联系方式）已从公开仓库移除。
- 用户已去标识化为"用户K"；考分统计量保留（无姓名不可识别）。

## 免责

全部结论仅供一位 2027 届考生的家庭决策参考，不构成通用择校建议；录取数据来自第三方汇总（新东方院校分析报告 PDF），已与官方口径差异标注 conf 等级。投资标的价格仅作产业周期判断素材，不构成投资建议。

## License

MIT © 2026 用户K（moonhwm）
