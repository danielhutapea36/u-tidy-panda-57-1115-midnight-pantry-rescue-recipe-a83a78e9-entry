#!/usr/bin/env python3
"""Tests for main.py: gate, determinism, output path."""

import hashlib
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")


def run_main(path):
    env = dict(os.environ)
    env.pop("MAKEFUN_OUTPUT_DIR", None)
    return subprocess.run(
        [sys.executable, MAIN, path],
        capture_output=True, text=True, env=env, check=True,
    )


class TestRecipeCard(unittest.TestCase):
    def test_gate(self):
        sys.path.insert(0, HERE)
        import main
        n = main.check_card(main.CARD)
        self.assertGreaterEqual(n, 600)
        self.assertLessEqual(n, 950)
        self.assertLess(n, 1000)

    def test_determinism(self):
        with tempfile.TemporaryDirectory() as tmp:
            p1 = os.path.join(tmp, "a.txt")
            p2 = os.path.join(tmp, "b.txt")
            run_main(p1)
            run_main(p2)
            b1 = open(p1, "rb").read()
            b2 = open(p2, "rb").read()
            self.assertEqual(b1, b2)
            sys.path.insert(0, HERE)
            import main
            self.assertEqual(b1, main.CARD.encode("utf-8"))

    def test_output_path_arg(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "sub", "entry.txt")
            run_main(p)
            self.assertTrue(os.path.exists(p))
            text = open(p, encoding="utf-8").read()
            self.assertIn("Ingredients", text)
            self.assertIn("Pro tip:", text)

    def test_env_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env["MAKEFUN_OUTPUT_DIR"] = tmp
            subprocess.run(
                [sys.executable, MAIN],
                capture_output=True, text=True, env=env, check=True,
            )
            self.assertTrue(os.path.exists(os.path.join(tmp, "entry.txt")))


if __name__ == "__main__":
    unittest.main()
