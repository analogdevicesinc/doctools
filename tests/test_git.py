"""python3 -m unittest discover -s tests"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from adoc_gui.git import lfs_content  # noqa: E402

IMAGE = b'\xff\xd8\xff\xe0 not really a jpeg'


def run(cwd, *args, **kwargs):
    return subprocess.run(['git', '-C', str(cwd), *args], check=True, capture_output=True, **kwargs)


@unittest.skipIf(shutil.which('git') is None or subprocess.run(['git', 'lfs', 'version'], capture_output=True)
                 .returncode != 0, 'needs git lfs')
class Lfs(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name).resolve()
        run(self.root, 'init', '-q')
        run(self.root, 'lfs', 'install', '--local', '--skip-repo')
        (self.root / '.gitattributes').write_text('*.jpg filter=lfs diff=lfs merge=lfs -text\n')
        self.image = self.root / 'docs' / 'image.jpg'
        self.image.parent.mkdir()
        self.image.write_bytes(IMAGE)
        run(self.root, 'add', '.')
        run(self.root, '-c', 'user.name=a', '-c', 'user.email=a@a', 'commit', '-q', '-m', 'image')

    def test_a_file_that_is_not_a_pointer_is_as_it_is(self):
        self.assertEqual(lfs_content(self.image), IMAGE)

    def test_a_pointer_is_smudged_in_place(self):
        self.image.write_bytes(run(self.root, 'cat-file', '-p', 'HEAD:docs/image.jpg').stdout)
        os.utime(self.image, (1e9, 1e9))
        self.assertEqual(lfs_content(self.image), IMAGE)
        self.assertEqual(self.image.read_bytes(), IMAGE)
        self.assertEqual(self.image.stat().st_mtime, 1e9)
        self.assertEqual(run(self.root, 'status', '--porcelain', text=True).stdout, '')
        self.assertEqual(sorted(p.name for p in self.image.parent.iterdir()), ['image.jpg'])

    def test_a_pointer_without_its_object_is_the_pointer(self):
        pointer = (b'version https://git-lfs.github.com/spec/v1\noid sha256:' + b'0' * 64 + b'\nsize 3\n')
        self.image.write_bytes(pointer)
        self.assertEqual(lfs_content(self.image), pointer)
        self.assertEqual(self.image.read_bytes(), pointer)


if __name__ == '__main__':
    unittest.main()
