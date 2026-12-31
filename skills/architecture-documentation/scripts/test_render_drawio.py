"""Test export behavior without launching Draw.io."""

from contextlib import redirect_stderr, redirect_stdout
import io
from pathlib import Path
import subprocess
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import render_drawio as renderer


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.root = Path("test-workspace")
        self.source = self.root / "architecture.drawio"
        self.output_exists = False
        self.output_written = False

    def run_export(self, mode, output=None, process=None):
        args = ["render_drawio.py", mode, str(self.source)]
        if output is not None:
            args.append(str(output))
        def is_file(path):
            return path == self.source or self.output_written
        def exists(path):
            return path != self.source and self.output_exists
        with patch.object(sys, "argv", args), patch.object(renderer, "find_drawio", return_value="drawio"), \
                patch.object(Path, "is_file", is_file), patch.object(Path, "exists", exists), \
                patch.object(Path, "is_symlink", return_value=False), patch.object(Path, "mkdir"), \
                patch.object(Path, "stat", return_value=SimpleNamespace(st_size=10)), \
                patch.object(renderer.subprocess, "run", side_effect=process) as run, \
                redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
            result = renderer.main()
        return result, run

    def test_existing_output_is_preserved_and_renderer_not_launched(self):
        self.output_exists = True
        result, run = self.run_export("preview")
        self.assertEqual(result, 2)
        run.assert_not_called()

    def test_incompatible_extension_and_source_path_are_rejected(self):
        for output in (self.root / "wrong.svg", self.source):
            with self.subTest(output=output):
                result, run = self.run_export("preview", output)
                self.assertEqual(result, 2)
                run.assert_not_called()

    def test_requested_formats_use_fresh_destinations(self):
        for mode, extension in (("preview", "png"), ("final", "png"), ("svg", "svg"), ("pdf", "pdf")):
            with self.subTest(mode=mode):
                self.output_written = False
                output = self.root / f"{mode}.{extension}"
                def success(command, **kwargs):
                    self.assertEqual(command[command.index("-f") + 1], extension)
                    self.output_written = True
                    return subprocess.CompletedProcess(command, 0, stdout="", stderr="")
                result, run = self.run_export(mode, output, success)
                self.assertEqual(result, 0)
                run.assert_called_once()

    def test_failed_empty_and_timed_out_exports_are_not_successful(self):
        for outcome, expected in ((subprocess.CompletedProcess([], 1, stdout="", stderr="failure"), 1),
                                  (subprocess.CompletedProcess([], 0, stdout="", stderr=""), 1),
                                  (subprocess.TimeoutExpired("drawio", 90), 3)):
            with self.subTest(outcome=outcome):
                process = (lambda *args, **kwargs: outcome) if not isinstance(outcome, Exception) else outcome
                result, run = self.run_export("preview", self.root / "missing.png", process)
                self.assertEqual(result, expected)
                run.assert_called_once()


if __name__ == "__main__":
    unittest.main()
