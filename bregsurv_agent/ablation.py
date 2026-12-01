"""The ablation switches.

`BREGSURV_ABLATE` is a comma-separated list of harness pieces to REMOVE for a
measurement. Off unless set; every run records what was removed in its
provenance (`describe()`), so an ablated run can never pass for a real one.

  no_backing      a column name the model returns is accepted as `quoted`
                  whether or not the analyst wrote it (component 9 off)
  no_verify       the declaration is not checked against the file: an event
                  value that occurs nowhere in the column, or a covariate the
                  file lacks, reaches the estimator instead of a refusal
  no_planner_fallback
                  no effect since 2026-12-01: the planner fallbacks it removed
                  are no longer part of the harness (an empty plan ends the turn
                  with a question, a plan of only `select_external` gets no run
                  appended). The name is still accepted so older run scripts work.
  no_constrained  the schemas are described in the prompt but not enforced by
                  the grammar; the reply is parsed as free text
  no_planner      V4: the planner's decisions replaced by fixed defaults -- every
                  admissible member of the declared row on its default grid
  no_diagnostics  V4: the planner plans without the transfer-diagnostics card
                  (calibration slope, per-term differences, ties, time grid, ...);
                  it still sees the analysis, the admissible members and the
                  analyst's words
  no_playbook     V4: the planner sees no playbook note
The other V4 pieces are removed by their own switches: the refinement loop by
BREGSURV_MAX_REFINEMENTS=0, thinking by BREGSURV_THINKING=off, the retrieved
examples by BREGSURV_FEWSHOT / _INTENT_EXAMPLES / _RELEASE_EXAMPLES /
_PROSE_EXAMPLES = off.

Nothing here is reachable from the app's UI; the variable is read once per
process. Never set it in a deployment.
"""
from __future__ import annotations

import os
from typing import Dict, List

KNOWN = ("no_backing", "no_verify", "no_planner_fallback", "no_constrained", "no_planner",
         "no_diagnostics", "no_playbook")


def cells() -> List[str]:
    raw = os.environ.get("BREGSURV_ABLATE", "")
    out = [t.strip() for t in raw.split(",") if t.strip()]
    bad = [t for t in out if t not in KNOWN]
    if bad:
        raise ValueError(f"BREGSURV_ABLATE names unknown pieces {bad}; known: {KNOWN}")
    return out


def on(piece: str) -> bool:
    """True when `piece` is REMOVED for this run."""
    return piece in cells()


def describe() -> Dict[str, object]:
    # BREGSURV_CONTEXT=transcript (boundary.context_mode) is recorded with the
    # removed pieces, so a transcript-context run can never pass for a real one
    ctx = os.environ.get("BREGSURV_CONTEXT", "").strip().lower() or "state"
    return {"removed": cells(), **({"context": ctx} if ctx != "state" else {})}
