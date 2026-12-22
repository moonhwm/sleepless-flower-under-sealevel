"""continuous_fn.py —— 连续标度函数（log_scaled / cscaled）

⚠️ 本文件是**重建件**，不是仓库原始实现。原件不在本仓、也不在 git 全历史中
（本仓为单提交快照，`git log --all --name-only` 无该路径；全盘检索亦无副本）。

重建依据（均可在仓内核验）
--------------------------------
1. `scoring_system/engine.py` 第 9 行：`from scoring_system.continuous_fn import log_scaled, cscaled`；
   同文件 `compute()` 内 `sc()` 的两个调用点是**全部**调用面：
     - `log_scaled(raw, maxr, tgt)`：三参数，对数标度；
     - `cscaled(raw, maxr, tgt, fn, pr)`：`fn`/`pr` 取自 `cfg["fn_config"][key]` 的
       `{"fn": <函数名>, "params": {...}}`，故 `fn` 必为字符串而非可调用对象。
2. 语义约束来自 `engine.calibrate_max_raw()` 的注释「以数据实际最大值做标定，保证满分在数据上可达」
   与 `docs/交接文档_评分系统_v68.69.md` 第三节：
   `physics_scale = physics_target / sum(w)`——各维满分只由权重决定，与 max_raw 无关。
   由此确定：raw=0 → 0；raw≥max_raw → target；中间连续单调，结果落在 [0, target]。
3. `docs/光电方向全量铺垫与三链分离报告.md` 记录的 v68.69 分数（深大 photo=3.5/semi=8.5 →
   物理维 28.26；南昌 photo=6.0 → 24.63）依赖 `config/weights_v50.json` 全量权重，本仓无该配置，
   无法据以反解或验算本文件的标度形状。

重建假设（原件缺失，无法核对——如与原件不符请以原件为准）
--------------------------------------------------------
- 底数：自然对数，且用 `log1p` 压缩以兼容 raw=0（`log(0)` 发散）。
  即 `target * ln(1+raw) / ln(1+max_raw)`。若原件用 log10，形状相同但压缩程度不同。
- `cscaled` 支持的函数名：`log` / `linear` / `sqrt` / `pow` / `sigmoid`。
  未知函数名**回退为 log 并记入 `UNKNOWN_FNS`**（不抛错，避免缺配置时引擎整体不可用），
  调用方可据此审计是否遇到未覆盖的标度名。
- `sigmoid` 需 `params` 给 `k`（斜率）与 `x0`（拐点，raw 单位）；缺省
  `k = 8/max_raw`、`x0 = max_raw/2`，并做端点归一化使 0→0、max_raw→target。
- `pow` 取 `params["gamma"]`，缺省 1.0（等价 linear）。
- `max_raw <= 0` 或 `target <= 0` 时返回 0.0（该维无可用标定，避免除零）。
- 超出 `[0, max_raw]` 的 raw 截断到端点，保证不越界、不超满分。

未覆盖 / 已知风险
-----------------
- 若原件使用 `ln(1+raw)/ln(max_raw)`、分段线性、或按分位数标定，则同一权重下的**分数绝对值与
  维度间压缩比**会与本文件不同，进而可能改变排名。本文件未改 `engine.py` 的权重表、维度构成与
  守门员逻辑，排名口径本身未变，但分数标度属重建推定。
- 本文件只服务 `engine.py` 的上述两个调用点，不提供原件可能存在的其它辅助函数。
"""

import math

__all__ = ['log_scaled', 'cscaled', 'UNKNOWN_FNS']

# 重建期遇到未覆盖的 fn 名称时记录在此（供审计，不参与计算）
UNKNOWN_FNS = set()


def _to_float(x) -> float:
    """None/字符串/负数一律按 0 处理；仅用于标度输入。"""
    try:
        v = float(x)
    except (TypeError, ValueError):
        return 0.0
    return v if v > 0.0 else 0.0


def _ratio(raw: float, max_raw: float) -> float:
    """把 raw 截断到 [0, max_raw] 并归一到 [0,1]；max_raw<=0 时返回 0。"""
    if max_raw <= 0.0 or raw <= 0.0:
        return 0.0
    if raw >= max_raw:
        return 1.0
    return raw / max_raw


def log_scaled(raw, max_raw, target):
    """对数标度：raw ∈ [0, max_raw] → [0, target]，raw=0→0，raw≥max_raw→target。

    重建实现：target * ln(1+raw) / ln(1+max_raw)。
    """
    raw = _to_float(raw)
    max_raw = _to_float(max_raw)
    target = _to_float(target)
    if target <= 0.0 or max_raw <= 0.0 or raw <= 0.0:
        return 0.0
    if raw >= max_raw:
        return target
    return target * math.log1p(raw) / math.log1p(max_raw)


def cscaled(raw, max_raw, target, fn='log', params=None):
    """按 fn 名分派的可配置标度：raw ∈ [0, max_raw] → [0, target]。

    fn: 'log' | 'linear' | 'sqrt' | 'pow' | 'sigmoid'（未知名称回退 log 并记入 UNKNOWN_FNS）
    params: dict，pow 用 'gamma'，sigmoid 用 'k'/'x0'，其余忽略。
    """
    raw = _to_float(raw)
    max_raw = _to_float(max_raw)
    target = _to_float(target)
    params = params or {}
    if target <= 0.0 or max_raw <= 0.0 or raw <= 0.0:
        return 0.0

    name = str(fn or 'log').strip().lower()
    if name in ('log', 'log1p', 'ln'):
        return log_scaled(raw, max_raw, target)

    if name == 'linear':
        r = _ratio(raw, max_raw)
    elif name == 'sqrt':
        r = math.sqrt(_ratio(raw, max_raw))
    elif name == 'pow':
        try:
            gamma = float(params.get('gamma', 1.0))
        except (TypeError, ValueError):
            gamma = 1.0
        r = _ratio(raw, max_raw) ** gamma
    elif name == 'sigmoid':
        try:
            k = float(params.get('k', 8.0 / max_raw))
            x0 = float(params.get('x0', max_raw / 2.0))
        except (TypeError, ValueError):
            k, x0 = 8.0 / max_raw, max_raw / 2.0
        if k == 0.0:
            r = _ratio(raw, max_raw)
        else:
            def _s(x):
                return 1.0 / (1.0 + math.exp(-k * (x - x0)))
            lo, hi = _s(0.0), _s(max_raw)
            r = 0.0 if hi == lo else (_s(raw) - lo) / (hi - lo)
    else:
        UNKNOWN_FNS.add(name)
        return log_scaled(raw, max_raw, target)

    # 端点截断：浮点误差或极端参数下仍保证落在 [0,1]
    r = min(1.0, max(0.0, r))
    return target * r
