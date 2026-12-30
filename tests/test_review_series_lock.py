"""Local process contention against the real review path and JSONL ledger."""
import multiprocessing as mp
import os
import unittest
from pathlib import Path

from ccro_cycle import genealogy_graph as gg
from ccro_cycle.horizon import _verify_event_chain


def hold_series(directory, ready, release):
    import fcntl
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        ready.set()
        release.wait(30)
    finally:
        os.close(fd)


def compete(case, barrier, replies):
    barrier.wait(30)
    try:
        result = case.execute()
        replies.put(result["return_state"])
    except (ValueError, FileExistsError) as exc:
        replies.put(str(exc))


@unittest.skipUnless("fork" in mp.get_all_start_methods(), "local POSIX ledger")
class ReviewSeriesLockTests(unittest.TestCase):
    def setUp(self):
        from test_genealogical_review_return import GenealogicalReviewReturnTests
        self.case = GenealogicalReviewReturnTests()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)
        self.ctx = mp.get_context("fork")
        self.series = self.case.output / self.case.input["series_id"]
        self.series.mkdir()

    def test_two_writers_only_one_successor(self):
        barrier, replies = self.ctx.Barrier(2), self.ctx.Queue()
        workers = [self.ctx.Process(target=compete, args=(self.case,barrier,replies)) for _ in range(2)]
        for p in workers:
            p.start()
        for p in workers:
            p.join(40)
            self.assertEqual(p.exitcode, 0)
        outcomes = [replies.get(timeout=3) for _ in workers]
        self.assertEqual(outcomes.count("RETURN_ASSIMILATED"), 1, outcomes)
        self.assertTrue(any("actual ledger predecessor" in x for x in outcomes), outcomes)
        events, head = _verify_event_chain(self.series / "events.jsonl")
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["previous_event_sha256"], "GENESIS")
        self.assertEqual(events[0]["event_sha256"], head)

    def test_busy_series_blocks_before_semantic_execution_and_releases(self):
        from unittest.mock import patch
        ready, release = self.ctx.Event(), self.ctx.Event()
        child = self.ctx.Process(target=hold_series,args=(self.series,ready,release))
        child.start()
        try:
            self.assertTrue(ready.wait(10))
            with patch("ccro_cycle.horizon.apply_ladder_step_cycle",side_effect=AssertionError("entered busy series")):
                with self.assertRaises(TimeoutError):
                    self.case.execute()
            self.assertFalse(list(self.series.rglob("events.jsonl")))
        finally:
            release.set()
            child.join(10)
        self.assertEqual(child.exitcode,0)
        self.assertEqual(self.case.execute()["return_state"],"RETURN_ASSIMILATED")

    def test_failure_releases_series_for_independent_retry(self):
        from unittest.mock import patch
        with patch("ccro_cycle.horizon.persist_horizon_cycle",side_effect=OSError("storage unavailable")):
            with self.assertRaises(OSError):
                self.case.execute()
        self.assertEqual(self.case.execute()["return_state"],"RETURN_ASSIMILATED")

    def test_reader_waits_for_writer_and_other_series_remains_available(self):
        from concurrent.futures import ThreadPoolExecutor, TimeoutError as WaitTimeout
        from threading import Event
        saved = self.case.execute()["receipt"]
        path = Path(saved["ledger_path"])
        before = path.read_bytes()
        root = Path(__file__).resolve().parents[1]
        entered = Event()

        def read():
            entered.set()
            return gg.recover_genealogical_review_state(
                path, expected_head_sha256=saved["event_sha256"],
                repository_root=root, plan_evidence_dir=root)

        other = self.case.output / "ANOTHER-SERIES"
        other.mkdir()
        with ThreadPoolExecutor(max_workers=1) as pool:
            with gg._review_series_lock(self.series, exclusive=True):
                future = pool.submit(read)
                self.assertTrue(entered.wait(2))
                with self.assertRaises(WaitTimeout):
                    future.result(timeout=0.1)
                with gg._review_series_lock(other, exclusive=True, timeout=0.1):
                    self.assertEqual(before, path.read_bytes())
            self.assertEqual(future.result(timeout=10)["event_sha256"],saved["event_sha256"])
        self.assertEqual(before,path.read_bytes())

    def test_isolation_requires_its_own_ancestry(self):
        graph = self.case.graph
        graph["edges"] = [e for e in graph["edges"] if not (
            e["source_id"] == gg.SERIES_LOCK_BINDING and e["target_id"] == "R_ro-3")]
        with self.assertRaisesRegex(ValueError,"Series isolation genealogy"):
            self.case.execute()
        self.assertFalse(list(self.series.rglob("events.jsonl")))
