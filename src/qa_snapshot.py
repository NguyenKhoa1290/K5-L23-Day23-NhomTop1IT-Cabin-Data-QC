"""Run assigned QC functions from pinned team commits without merging branches.

Run from the repository root:
    python -B src/qa_snapshot.py --sources ket-qua/qa/sources.json

Outputs are provisional branch comparisons, not the final submission report.
Only run this helper on trusted commits from this project.
"""

import argparse
import contextlib
import csv
import hashlib
import io
import json
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

import cham_report as grade


ROOT = Path(__file__).resolve().parents[1]
REPORT_COLUMNS = [
    "phan", "doi_tuong", "vi_tri", "quy_tac", "muc", "bai", "chi_tiet",
]
MEMBER_FUNCTIONS = {
    "A": [
        "hoso_danh_tinh_co_ban", "todo1_hoso_phieu",
        "todo2_hoso_chia_tap_ma_tran", "tuychon_danh_tinh_nang_cao",
    ],
    "B": [
        "dms_bang_su_kien", "todo3_dms_su_kien_vs_frame",
        "todo4_dms_ear", "tuychon_dms_mar_kich_ban",
    ],
    "C": ["todo5_bai3_cau_truc", "tuychon_bai3_vi_tri"],
    "D": [
        "oms_bai1_co_ban", "todo6_bai2_mat_na", "todo7_bai4_pose",
        "tuychon_oms_nang_cao",
    ],
}


def git_bytes(*arguments: str) -> bytes:
    """Read objects from the current repository."""
    return subprocess.check_output(["git", "-C", str(ROOT), *arguments])


def write_csv(path: Path, rows: List[Dict[str, Any]],
              columns: List[str]) -> None:
    """Write a UTF-8 CSV with an explicit schema."""
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def load_member(commit: str) -> Dict[str, Any]:
    """Load a trusted checker snapshot with an isolated flag collection."""
    if len(commit) != 40 or any(c not in "0123456789abcdef" for c in commit):
        raise ValueError("Use a full, lowercase commit SHA in sources.json.")
    for relative in ("src/cabin_chuan.py", "src/cham_report.py"):
        snapshot = git_bytes("show", f"{commit}:{relative}")
        local = (ROOT / relative).read_bytes().replace(b"\r\n", b"\n")
        if snapshot != local:
            raise ValueError(f"Shared dependency differs: {commit}:{relative}")
    source = git_bytes("show", f"{commit}:src/kiem_cabin.py")
    namespace: Dict[str, Any] = {"__name__": "qc_snapshot"}
    exec(compile(source, f"{commit}:src/kiem_cabin.py", "exec"), namespace)
    return namespace


def main() -> None:
    """Collect branch outputs and grade only the public practice lot."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("ket-qua/qa"))
    args = parser.parse_args()
    sources: Dict[str, Any] = json.loads(
        args.sources.read_text(encoding="utf-8-sig")
    )
    args.out.mkdir(parents=True, exist_ok=True)
    modules = {
        member: load_member(sources["commits"][member])
        for member in MEMBER_FUNCTIONS
    }
    summary: Dict[str, Any] = {
        "status": "provisional_unmerged_snapshots",
        "commits": sources["commits"],
        "functions": MEMBER_FUNCTIONS,
        "lots": {},
    }
    for relative in sources["lots"]:
        lot_path = ROOT / relative
        rows: List[Dict[str, Any]] = []
        member_rows: Dict[str, List[Dict[str, Any]]] = {}
        for member, module in modules.items():
            module["FLAGS"] = []
            lot = module["nap_lo"](str(lot_path))
            for function in MEMBER_FUNCTIONS[member]:
                module[function](lot)
            member_rows[member] = list(module["FLAGS"])
            rows.extend(member_rows[member])
        output = args.out / f"report_{lot_path.name}_preview.csv"
        write_csv(output, rows, REPORT_COLUMNS)
        counts = Counter((r["phan"], r["muc"]) for r in rows)
        summary["lots"][lot_path.name] = {
            "flags": len(rows),
            "by_member": {m: len(items) for m, items in member_rows.items()},
            "by_part_level": {"|".join(k): v for k, v in counts.items()},
            "report_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        }
        grade.doc_bang(output, grade.COT_DOI_CHIEU)
        if lot_path.name == "CAB-L01":
            truth = grade.doc_bang(
                ROOT / "luyen/dap_an_CAB-L01.csv", grade.COT_DAP_AN,
            )
            log = io.StringIO()
            with contextlib.redirect_stdout(log):
                grade.in_ket_qua(rows, truth)
            (args.out / "grade_CAB-L01.txt").write_text(
                log.getvalue(), encoding="utf-8",
            )
            log = io.StringIO()
            with contextlib.redirect_stdout(log):
                grade.in_ket_qua(
                    member_rows["A"],
                    [r for r in truth if r["phan"] == "hoso"],
                )
            (args.out / "grade_A_hoso.txt").write_text(
                log.getvalue(), encoding="utf-8",
            )
        print(lot_path.name, summary["lots"][lot_path.name])
    (args.out / "snapshot_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
