import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from support import ROOT

LAUNCHER = ROOT / 'bin/web-teardown'


class LauncherTest(unittest.TestCase):
    def test_a_link_to_the_launcher_runs_the_command_with_its_arguments(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder).resolve() / 'home'
            home.mkdir()
            link = Path(folder).resolve() / 'on-path' / 'web-teardown'
            link.parent.mkdir()
            link.symlink_to(LAUNCHER)
            done = subprocess.run([str(link), 'tools', 'check'], capture_output=True, text=True, timeout=60,
                                  env={'HOME': str(home), 'PATH': f'{Path(sys.executable).parent}{os.pathsep}{os.defpath}', 'LANG': 'en_US.UTF-8'})
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn('Fix: web-teardown tools install', done.stdout)

    def test_the_launcher_is_executable(self):
        self.assertTrue(os.access(LAUNCHER, os.X_OK))


if __name__ == '__main__':
    unittest.main()
