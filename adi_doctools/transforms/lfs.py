import re
import subprocess
from os import environ, path

from docutils import nodes
from sphinx import addnodes
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util import logging

logger = logging.getLogger(__name__)


class lfs_to_links(SphinxPostTransform):
    """A Sphinx post-transform that converts local paths into http for git lfs
    artifacts.
    Limitation: the url uses the branch, so if the image does not exist in the
    HEAD anymore, (e.g., main), the image will return 404 for old versions.
    A solution, that does not touch every file with image every build, is to
    look to the history and get the sha from when it was last modified, and use
    this commit for the url instead.
    """

    formats = ("html",)
    default_priority = 20

    @staticmethod
    def get_lfs_types(srcdir):
        types_lfs = []
        git_attr = path.join(srcdir, "..", ".gitattributes")
        with open(git_attr, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and 'filter=lfs' in line:
                    match = re.match(r"\*\.(\S+)", line)
                    if match:
                        types_lfs.append('.'+match.group(1))
        return types_lfs

    def is_not_lfs(self, uri):
        is_lfs = False
        for ext in self.types_lfs:
            if uri.endswith(ext):
                is_lfs = True
        return not is_lfs

    def run(self, **kwargs) -> None:
        self.types_lfs = lfs_to_links.get_lfs_types(self.env.srcdir)
        url = f"https://media.githubusercontent.com/media/{environ['GIT_ORG_REPOSITORY']}/{environ['GIT_BRANCH']}/docs"

        docname = self.env.docname
        for node in self.document.findall(nodes.image):
            uri = node['candidates'].get('*')
            if uri:
                if self.is_not_lfs(uri):
                    continue

                # sphinx/environment/collectors/asset.py
                # conditionally creates original_uri
                if 'original_uri' in node:
                    ouri = node['original_uri']
                else:
                    ouri = node['uri']
                # Pull request #9846
                ouri = path.abspath(path.join(f"/{docname}", '..', ouri))

                node['candidates']['?'] = f"{url}{ouri}"
                if 'original_uri' in node:
                    node['original_uri'] = f"{url}{ouri}"
                node['uri'] = f"{url}{ouri}"
                del node['candidates']['*']

        for node in self.document.findall(addnodes.download_reference):
            targetname = node['reftarget']
            if '://' in targetname:
                continue

            if self.is_not_lfs(targetname):
                continue

            if 'filename' in node:
                del node['filename']

            targetname = path.abspath(path.join(f"/{docname}", '..', targetname))
            node['refuri'] = f"{url}{targetname}"


def lfs_to_links_write_started(app, builder):
    """Remove lfs files from dlfiles before copy_assets is called."""
    types_lfs = lfs_to_links.get_lfs_types(app.env.srcdir)

    to_remove = [p for p in app.env.dlfiles if any(str(p).endswith(e) for e in types_lfs)]
    for p in to_remove:
        del app.env.dlfiles[p]


def lfs_pull_write_started(app, builder):
    """Fetch git lfs pointers before copy_assets is called."""
    from ..cli.aux_git import get_git_top_level, get_lfs_sha

    srcdir = str(app.env.srcdir)
    if not (top := get_git_top_level(srcdir)):
        return
    files = [path.relpath(path.join(srcdir, p), top)
             for p in [*app.env.images, *app.env.dlfiles]
             if get_lfs_sha(path.join(srcdir, p))]
    if files:
        logger.info(f"git lfs smudging file(s): {' '.join(files)}")
        pull = subprocess.run(["git", "lfs", "pull", "-I", ",".join(files), "-X", ""],
                              cwd=top, stderr=subprocess.PIPE, text=True, check=False)
        if pull.returncode != 0:
            logger.warning(f"git lfs pull failed with {pull.returncode}:\n"
                           f"{pull.stderr.strip()}")


def lfs_setup(app):
    if "GIT_LFS_PULL" in environ and environ.get("GIT_LFS_SKIP_SMUDGE") != "1":
        app.connect('write-started', lfs_pull_write_started)
    if "GIT_LFS_TO_LINKS" in environ:
        if "GIT_ORG_REPOSITORY" in environ and "GIT_BRANCH" in environ:
            app.add_post_transform(lfs_to_links)
            app.connect('write-started', lfs_to_links_write_started)
        else:
            logger.error("lfs_to_links: 'GIT_LFS_TO_LINKS' in env, but 'GIT_ORG_REPOSITORY' or/and 'GIT_BRANCH' is not, skipped!")

    return {
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
