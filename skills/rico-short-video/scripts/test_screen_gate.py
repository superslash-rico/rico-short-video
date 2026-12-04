import copy
import json
from pathlib import Path
import tempfile
import unittest

from motion_gate import digest, screen_check


class ScreenGateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / "review.json"
        template = Path(__file__).resolve().parents[1] / "templates/screen-review.json"
        self.record = json.loads(template.read_text())
        self.record["source_scan"] = "Scanned both real source ranges"
        opening = self.record["opening"]
        opening.update(
            candidates=[
                {"id": "start", "source": "source.mov", "source_start_seconds": 0,
                 "source_end_seconds": 2, "visible_result": "Dashboard overview"},
                {"id": "result", "source": "source.mov", "source_start_seconds": 31,
                 "source_end_seconds": 34, "visible_result": "Mode changes"},
            ],
            selected_id="result", selection_reason="Mode change reads faster than the overview",
            timeline_start_seconds=0, hook_by_seconds=2.5,
        )
        self.record["picture"].update(layout="full_frame", protected_content="Mode buttons")
        self.record["type_motion"].update(opening_beat="Staggered title", body_beat="Sequential labels")
        self.record["audio"].update(original="One voice track")
        for key in ("effects", "music"):
            self.record["audio"][key].update(use=True, source_and_rights="Owned or CC0",
                                             placement="Timed cue or low bed")
        for stage in ("sample", "delivery"):
            report = copy.deepcopy(self.record["encoded_review_template"])
            output = self.root / (stage + ".mp4")
            output.write_bytes(stage.encode())
            report.update(output={"file": output.name, "sha256": digest(output), "duration_seconds": 9},
                          mobile_preview_width=360, sequence_reference=stage + " current timeline")
            for n, (row, t) in enumerate(zip(report["frames"], (0, .25, 1, 4, 4.7))):
                frame = self.root / f"{stage}-{n}.jpg"
                frame.write_bytes(frame.name.encode())
                row.update(file=frame.name, sha256=digest(frame), output_sha256=digest(output),
                           time_seconds=t, finding="Observed in the encoded view")
            for check in report["checks"].values():
                check.update(status="pass", finding="Checked the rendered shot")
            report["audition"].update(finding="Subjective listening not performed")
            self.record[stage] = report

    def check(self, stage="delivery"):
        self.path.write_text(json.dumps(self.record))
        return screen_check(self.path, stage)

    def test_passes_all_stages_reports_pending_listening(self):
        for stage in ("plan", "sample", "delivery"):
            with self.subTest(stage=stage):
                self.assertTrue(self.check(stage)["ok"])
        self.assertEqual(len(self.check()["pending_review"]), 2)

    def test_rejects_single_late_opening_without_justification(self):
        opening = self.record["opening"]
        opening["candidates"].pop(0)
        opening["hook_by_seconds"] = 4
        self.assertFalse(self.check("plan")["ok"])
        opening["single_candidate_reason"] = "Only the final shot has a visible screen"
        opening["hook_by_seconds"] = 2
        self.assertTrue(self.check("plan")["ok"])

    def test_rejects_static_body_and_missing_mix(self):
        body_motion, body_readable = self.record["sample"]["frames"][-2:]
        body_readable.update(file=body_motion["file"], sha256=body_motion["sha256"])
        self.record["sample"]["checks"]["mix_technical"]["status"] = "not_checked"
        result = self.check("sample")
        self.assertFalse(result["ok"])
        self.assertTrue(any("相同帧" in error for error in result["errors"]))
        self.assertTrue(any("mix_technical" in error for error in result["errors"]))

    def test_rejects_stale_output_or_samples(self):
        (self.root / "delivery.mp4").write_bytes(b"changed output")
        self.record["delivery"]["frames"][0]["output_sha256"] = "different-render"
        result = self.check()
        self.assertFalse(result["ok"])
        self.assertTrue(any("changed" in error for error in result["errors"]))
        self.assertTrue(any("当前编码件" in error for error in result["errors"]))

    def test_explicit_muted_music_choice_is_allowed(self):
        self.record["audio"]["music"] = {"use": False, "reason": "User requested no music"}
        self.assertTrue(self.check("plan")["ok"])


if __name__ == "__main__":
    unittest.main()
