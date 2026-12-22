import tempfile
import unittest
import shutil
from pathlib import Path
from resilience.recovery import inventory,verify

class RecoveryTest(unittest.TestCase):
    def test_recovery_and_tamper_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);original=root/"original";original.mkdir()
            (original/"file.txt").write_text("synthetic",encoding="utf-8")
            expected=inventory(original); restored=root/"restored"
            shutil.copytree(original,restored)
            self.assertTrue(verify(restored,expected))
            (restored/"file.txt").write_text("different",encoding="utf-8")
            self.assertFalse(verify(restored,expected))
