"""A record of the harness rules that complete a reading, as opposed to the checks that refuse or ask.

A check compares what the model returned with the analyst's message or the data and, when it fails,
drops the item, refuses, or asks. The rules recorded here go further: they complete a reading from
what the message or the file itself states. After the clean-up of 2026-12-01 they are

  the analyst's own words     range_expanded ("x1 to x10" is every column between), rest_phrase_preset
                              ("all the other columns"), settled_readded (an edit removes only what it names)
  the file's own evidence     scale_from_header, matrix_role_from_name, matrix_role_from_file,
                              coefficients_over_records
  names kept for a refusal    near_miss_kept, near_miss_scanned, broken_range_endpoint_kept (a name the
                              analyst wrote and the file lacks stays in the list, so verify refuses it by name)
  the flow of a turn          run_step_reads_roles, step_selection_inserted, single_file_selected

Rules that guessed what the model or the analyst meant (a respelled column matched by its letters, a
reply taken as a rerun however it was typed, a file read by rule after the model's reading failed, ...)
were removed: such a case now ends in a question or a refusal.

Each rule calls `fired(name)` where it acts, so a run can say which of them acted and how often.
`BREGSURV_REPAIRS_OFF` = a comma list of rule names (or `all`): `on(name)` is then False for the rules
that carry a switch, and the site falls through to what the check alone would do. `LOG` holds one
entry per firing, in order, for the driver to save.
"""
from __future__ import annotations

import os
from typing import Any, Dict, List

LOG: List[Dict[str, Any]] = []


def fired(name: str, /, **detail: Any) -> None:
    LOG.append({"rule": name, **{k: (v if isinstance(v, (str, int, float, bool, type(None))) else str(v)[:300])
                                  for k, v in detail.items()}})


def on(name: str, /) -> bool:
    off = {x.strip() for x in os.environ.get("BREGSURV_REPAIRS_OFF", "").split(",") if x.strip()}
    return not (name in off or "all" in off)


def log(clear: bool = False) -> List[Dict[str, Any]]:
    out = list(LOG)
    if clear:
        LOG.clear()
    return out
