import importlib
import logging
import mimetypes
import tempfile
import threading
from os import environ, listdir, mkdir, pardir, path, remove, stat, utime
from shutil import copy2, rmtree, which

from sphinx.application import Sphinx
from sphinx.testing.util import _clean_up_global_state

from .aux_git import get_git_dir, get_git_top_level, get_lfs_sha, is_git_lfs_installed
from .aux_os import aux_killpg
from .logging import BLUE, FAIL, NC, RED

logger = logging.getLogger(__name__)

log = {
    'no_lfs': "File .gitattributes contains lfs rules, but git-lfs is not installed.",
    'lfs_skip_smudge': "GIT_LFS_SKIP_SMUDGE=1 is set, GET requests won't smudge files, only touching the source!",
    'no_conf_py': "File conf.py not found, is {} a docs folder?",
    'inv_f': "Could not find {}, check rollup output.",
    'inv_srcdir': "Could not find SOURCEDIR {}.",
    'rollup': "Couldn't find {}, ensure this a symbolic install.",
    'node': "Couldn't find the node executable, please install nodejs.",
    'node_alt': "And the node executable is not installed.",
    'node_': """Couldn't find {}, please install the node_modules at doctools repo root, e.g.:
    npm install rollup \\
        @rollup/plugin-terser \\
        sass \\
        --save-dev""",
    'comp': "Couldn't find the minified web files.",
    'no_node_modules': "The node_modules tools are not installed to generate them.",
    'with_node_modules': "node_modules tools are installed, run with the --dev --once flags to generate them.",
    'fetch': "Do you want to fetch from the release?",
    'builder': "Unknown builder '{}', valid options are: html, latex, pdf.",
    'no_cairosvg': "Package 'cairosvg' required for PDF generation is not installed.",
    'sparse_not_found': "Sparse path '{}' does not exist.",
    'doc_not_built': "Docname '{}' is not built.",
    'no_doctools_gui': "Package 'adi-doctools-gui' required for the graphical interface is not installed.",
}

# Hall of shame of poorly managed artifacts
unmanaged = []
# Avoid
first_run = True
trigger_rst = ("", "")

theme_path = path.join('adi_doctools', 'theme', 'harmonic')
style_path = path.join(theme_path, 'style')
static_common_path = path.join(theme_path, 'static_common')
static_core_path = path.join(theme_path, 'static_core')
dev_pool_val = b""

common_paths = [".", "docs", "doc", path.join("doc", "source"), path.join("doc", "sphinx", "source")]


def find_confdir(directory):
    """
    Find the conf.py directory and return (confdir, builddir_, conf_py).
    Returns (None, None, None) if not found.
    """
    _directory = path.abspath(directory)
    for path_ in common_paths:
        conf_py = path.join(_directory, path_, 'conf.py')
        if path.isfile(conf_py):
            confdir = path.abspath(path.join(_directory, path_))
            if path.basename(confdir) == "source":
                builddir_ = path.join("..", "build")
            else:
                builddir_ = "_build"
            return confdir, builddir_, conf_py
    return None, None, None


class Serve:
    _instance = None
    _lock = threading.Lock()

    @classmethod
    def start(cls, directory='.', port=8080, dev=False, once=False,
              builder='html', sparse=None, verbose=False, jsonrpc=False):
        """Start the server."""
        with cls._lock:
            if cls._instance is not None:
                logger.warning("Server already running")
                return False
            cls._instance = cls(directory, port, dev, once, builder, sparse, verbose, jsonrpc)
            error = cls._instance._setup()
            if error:
                cls._instance = None
                return False
            cls._instance._start_thread()
            return True

    @classmethod
    def stop(cls):
        """Stop the server."""
        with cls._lock:
            if cls._instance is None:
                logger.debug("No server running")
                return
            cls._instance._shutdown()
            _clean_up_global_state()
            cls._instance = None

    @classmethod
    def is_running(cls):
        """Check if the server is currently running."""
        with cls._lock:
            return cls._instance is not None

    @classmethod
    def get_sphinx_app(cls):
        with cls._lock:
            return cls._instance.app if cls._instance else None

    @classmethod
    def update_sparse(cls, sparse):
        with cls._lock:
            if cls._instance is None:
                return False
            with cls._instance._sparse_lock:
                cls._instance.sparse = sparse
                cls._instance._sparse_update_event.set()
            return True

    @staticmethod
    def esbonio_pyproject(directory_, sparse, verbose):
        """Generate Esbonio pyproject.toml configuration."""
        directory, builddir_, _ = find_confdir(directory_)
        if directory is None:
            logger.error(log['no_conf_py'].format(directory_))
            return True

        git_top_level = get_git_top_level(directory)
        if not git_top_level:
            git_top_level = path.abspath(directory_)

        srcdir_rel = path.relpath(directory, git_top_level)
        builddir_rel = path.join(srcdir_rel, builddir_, "html")
        doctreedir_rel = path.join(srcdir_rel, builddir_, "doctrees")

        confoverrides = compute_sparse_config(directory, sparse, verbose)

        override_args = []
        for key, value in confoverrides.items():
            if isinstance(value, list):
                override_args.extend(["-D", f"{key}={','.join(value)}"])
            elif isinstance(value, bool):
                override_args.extend(["-D", f"{key}={int(value)}"])
            else:
                override_args.extend(["-D", f"{key}={value}"])

        build_args = [
            "sphinx-build", "-b", "dirhtml",
            srcdir_rel, builddir_rel,
            "-d", doctreedir_rel,
            "-j", "auto"
        ] + override_args

        build_args_str = ', '.join(f'"{arg}"' for arg in build_args)
        cwd_display = f'"${{scopeFsPath}}/{srcdir_rel}"' if srcdir_rel != "." else '"${scopeFsPath}"'

        print(f"""
[tool.esbonio.sphinx]
buildArguments = [{build_args_str}]

[tool.esbonio.sphinx.pythonCommand]
command = ["${{venv:.venv}}"]
cwd = {cwd_display}""")

        return False

    def __init__(self, directory, port, dev, once, builder, sparse, verbose,
                 jsonrpc=False, esbonio=False, container=False, gui=False):
        self.esbonio = esbonio
        if esbonio:
            Serve.esbonio_pyproject(directory, sparse, verbose)
            return

        self.directory = directory
        self.port = port
        self.dev = dev
        self.once = once
        self.builder = builder
        self.sparse = sparse
        self.verbose = verbose
        self.jsonrpc = jsonrpc
        self.container = container
        self.gui = gui

        # Process handles
        self.rollup_p = None
        self.sass_p = None
        self.http_p = None

        # Threading
        self._shutdown_event = threading.Event()
        self._reload_event = threading.Event()
        self._sparse_update_event = threading.Event()
        self._shutdown_lock = threading.Lock()
        self._sparse_lock = threading.Lock()
        self._shutdown_called = False
        self._server_thread = None
        self._http_thread = None

        # Build state
        self.app = None
        self.builddir = None
        self.build_returncode = 0
        self._first_run = True
        self._trigger_rst = ("", "")
        self._dev_pool_val = b""
        self._dev_pool_lock = threading.Lock()

    def _setup(self):
        """Validate environment and prepare for serving. Returns True on error."""
        if self.builder == 'pdf':
            self.builder = 'latexpdf'
        elif self.builder == 'html':
            self.builder = 'dirhtml'
        if self.builder not in ['dirhtml', 'latex', 'latexpdf']:
            logger.error(log['builder'].format(self.builder))
            return True

        if self.container and self.builder != 'latexpdf':
            logger.error("--container is only supported with --builder pdf.")
            return True

        if self.builder in ('latex', 'latexpdf') and not importlib.util.find_spec("cairosvg"):
            logger.error(log['no_cairosvg'])
            return True

        if self.gui and not importlib.util.find_spec("adoc_gui"):
            logger.error(log['no_doctools_gui'])
            return True

        return False

    def _start_thread(self):
        """Start the server in a background thread."""
        self._server_thread = threading.Thread(target=self._run_thread, daemon=True)
        self._server_thread.start()

    def _run_thread(self):
        try:
            self._run()
        except Exception:
            logger.exception("Server failed")
        if self._shutdown_event.is_set():
            return
        self._shutdown_event.set()
        self._reload_event.set()
        if self.http_p is not None:
            self.http_p.shutdown()
            self.http_p.server_close()
        _clean_up_global_state()
        with Serve._lock:
            if Serve._instance is self:
                Serve._instance = None
        if self.jsonrpc:
            from ..lsp.logging import notify
            notify("server/stopped", {"failed": True})

    def _shutdown(self):
        """Signal shutdown and cleanup."""
        with self._shutdown_lock:
            if self._shutdown_called:
                return
            self._shutdown_called = True

        logger.info("Shutting down server")
        self._shutdown_event.set()
        self._reload_event.set()

        if self.rollup_p is not None:
            aux_killpg(self.rollup_p)
        if self.sass_p is not None:
            aux_killpg(self.sass_p)
        if self.http_p is not None:
            self.http_p.shutdown()
            self.http_p.server_close()
            if self._http_thread is not None:
                self._http_thread.join(timeout=5)

        if self._server_thread is not None and self._server_thread.is_alive():
            self._server_thread.join(timeout=10)

        if self.jsonrpc:
            from ..lsp.logging import notify
            notify("server/stopped", {})

        logger.info("Server terminated")

    def _run(self):
        """Main server loop."""
        import glob
        import http.server
        import re
        import sched
        import socketserver
        import subprocess
        import sys
        import time
        from uuid import uuid4

        def symbolic_assert(file, msg):
            if not path.isfile(file):
                logger.error(msg.format(file))
                return True
            return False

        def dir_assert(file, msg):
            if not path.isdir(file):
                logger.error(msg.format(file))
                return True
            return False

        source_common_files = {
            'app.umd.js', 'app.umd.js.map',
            'app.min.css', 'app.min.css.map',
        }
        source_core_files = {
            'extra.umd.js', 'extra.umd.js.map',
            'extra.min.css', 'extra.min.css.map',
            'doxygen.min.css', 'doxygen.min.css.map',
            'doxygen/header.min.css', 'doxygen/header.min.css.map',
            'doxygen.umd.js', 'doxygen.umd.js.map',
        }

        def fetch_compiled(path_):
            req = path.join(path_, 'docs', 'requirements.txt')
            dist = path.join(path_, '.dist')
            file = "adi_doctools.tar.gz"

            with open(req, 'r') as f:
                for line in f:
                    if 'adi-doctools' in line:
                        break

            from shutil import rmtree
            from urllib.request import urlretrieve
            if not path.isdir(dist):
                mkdir(dist)
            urlretrieve(line, path.join(dist, file))
            subprocess.call(f"tar -xf {file}",
                            shell=True, cwd=dist)
            remove(path.join(dist, file))
            for d in listdir(dist):
                break
            for f_ in source_common_files:
                src = path.join(dist, d, static_common_path, f_)
                dest = path.join(path_, static_common_path, f_)
                if not path.isdir(path.join(path_, static_common_path)):
                    mkdir(path.join(path_, static_common_path))
                copy2(src, dest)
            for f_ in source_core_files:
                src = path.join(dist, d, static_core_path, f_)
                dest = path.join(path_, static_core_path, f_)
                if not path.isdir(path.join(path_, static_core_path)):
                    mkdir(path.join(path_, static_core_path))
                copy2(src, dest)
            rmtree(dist)
            logger.info("Success fetching the pre-compiled files!")

        src_dir = path.abspath(path.join(path.dirname(__file__), pardir))
        par_dir = path.abspath(path.join(src_dir, pardir))
        rollup_bin = path.join(par_dir, 'node_modules', '.bin', 'rollup')
        rollup_conf = path.join(par_dir, 'ci', 'rollup.config.app.mjs')
        sass_bin = path.join(par_dir, 'node_modules', '.bin', 'sass')

        sass_conf_1 = path.join(style_path, 'app.bundle.scss') + ':' + path.join(static_common_path, 'app.min.css')
        sass_conf_2 = path.join(style_path, 'extra.bundle.scss') + ':' + path.join(static_core_path, 'extra.min.css')
        sass_conf_3 = path.join(style_path, 'doxygen.bundle.scss') + ':' + path.join(static_core_path, 'doxygen.min.css')
        sass_conf_4 = path.join(style_path, 'doxygen.header.scss') + ':' + path.join(static_core_path, 'doxygen', 'header.min.css')
        sass_conf = f'{sass_conf_1} {sass_conf_2} {sass_conf_3} {sass_conf_4}'

        if self.dev:
            if which("node") is None:
                logger.error(log['node'])
                return
            if symbolic_assert(rollup_conf, log['rollup'].format(rollup_conf)):
                return
            if symbolic_assert(rollup_bin, log['node_'].format(rollup_bin)):
                return
        else:
            with_sources = True
            for s in source_common_files:
                comp_ = path.abspath(path.join(par_dir, static_common_path, s))
                if not path.isfile(comp_):
                    with_sources = False
            for s in source_core_files:
                comp_ = path.abspath(path.join(par_dir, static_core_path, s))
                if not path.isfile(comp_):
                    with_sources = False

            if not with_sources:
                logger.error(log['comp'])
                if which("node") is None:
                    logger.error(log['node_alt'])
                elif symbolic_assert(rollup_bin, log['no_node_modules']):
                    pass
                else:
                    logger.info(log['with_node_modules'])
                    return
                if self.jsonrpc:
                    return
                fetch_resp = input(log['fetch'] + " (y/n): ").strip().lower()
                if fetch_resp in ['y', 'yes']:
                    if fetch_compiled(par_dir):
                        return
                else:
                    return

        directory, builddir_, conf_py = find_confdir(self.directory)
        if directory is None:
            logger.error(log['no_conf_py'].format(self.directory))
            return

        sphinx_builder = 'latex' if self.builder == 'latexpdf' else self.builder
        buildroot = path.join(directory, builddir_)
        builddir = path.join(buildroot, sphinx_builder)
        self.builddir = builddir
        doctreedir = path.join(buildroot, "doctrees")
        if dir_assert(directory, log['inv_srcdir']):
            return

        types_lfs = []
        git_dir = get_git_dir(directory)
        if git_top_level := get_git_top_level(directory):
            git_attr = path.join(git_top_level, ".gitattributes")
            if path.isfile(git_attr):
                with open(git_attr, "r") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and 'filter=lfs' in line:
                            match = re.match(r"\*\.([a-zA-Z0-9]+)", line)
                            if match:
                                types_lfs.append('.' + match.group(1))
                if len(types_lfs) > 0:
                    if not is_git_lfs_installed():
                        logger.info(log['no_lfs'])
                        types_lfs = []
                    elif ("GIT_LFS_SKIP_SMUDGE" in environ and
                          environ["GIT_LFS_SKIP_SMUDGE"] == "1"):
                        logger.error(f"{FAIL}{log['lfs_skip_smudge']}{NC}")

        def get_confoverrides(sparse):
            confoverrides = compute_sparse_config(directory, sparse, self.verbose)
            if self.jsonrpc:
                confoverrides['source_line_markers'] = True
            return confoverrides

        confoverrides = get_confoverrides(self.sparse)
        if self.sparse:
            # FIXME: cache check confoverrides to not have to discard sparse
            # builds.
            rmtree(path.join(directory, builddir_), ignore_errors=True)

        if self.jsonrpc:
            from packaging.version import Version
            from sphinx import __version__ as __sphinx_version__

            from ..lsp.logging import notify

            if Version(__sphinx_version__) < Version('7.4.0'):
                from sphinx.util.console import nocolor as disable_colour
            else:
                from sphinx._cli.util.colour import disable_colour

            disable_colour()

            class WarningStream:
                """Captures warning lines and send as notification."""
                def __init__(self):
                    self.buffer = ""

                def write(self, text):
                    self.buffer += text
                    while '\n' in self.buffer:
                        line, self.buffer = self.buffer.split('\n', 1)
                        if line.strip():
                            # https://github.com/sphinx-doc/sphinx/pull/14325
                            if "WARNING: toctree glob pattern" in line:
                                continue
                            notify("build/output", {"line": line})

                def flush(self):
                    if self.buffer.strip():
                        notify("build/output", {"line": self.buffer.strip()})
                        self.buffer = ""

            warning_stream = WarningStream()
        else:
            def notify(method, params=None):
                pass
            warning_stream = None

        if not self.verbose and not self.jsonrpc:
            logger.info(f"Enable full output with {BLUE}--verbose{NC}\n")

        def _confoverrides_to_arg():
            override_args = []
            for key, value in confoverrides.items():
                if isinstance(value, list):
                    override_args.extend(["-D", f"{key}={','.join(value)}"])
                elif isinstance(value, bool):
                    override_args.extend(["-D", f"{key}={int(value)}"])
                else:
                    override_args.extend(["-D", f"{key}={value}"])
            return override_args

        def build_notify(event: str, mode=False):
            if self.jsonrpc:
                notify(f"build/{event}", { "mode": 'subprocess' if mode else 'incremental' })
            else:
                if event == "started":
                    print("-- Building -- (subprocess)" if mode else "-- Building --", flush=True)
                elif event == "completed":
                    print("---- Done ----", flush=True)

        if self.container:
            runtime = 'podman' if which('podman') else 'docker'
            latex_dir = path.abspath(builddir)
            container_cmd = [
                runtime, 'run', '--rm',
                '-v', f'{latex_dir}:/work',
                '-w', '/work',
                'adi/doctools_latex:v1', 'make'
            ]

        def app_subprocess_build():
            # Windows lock the file, cannot keep open
            warn_file = tempfile.NamedTemporaryFile(mode='w+', suffix='.log', delete=False)  # noqa: SIM115
            warn_file_name = warn_file.name
            warn_file.close()

            confoverride_args = _confoverrides_to_arg()
            build_notify("started", mode=True)
            make_target = 'latex' if self.container else self.builder
            cmd = [
                sys.executable, "-m", "sphinx",
                "-M", make_target,
                ".", buildroot,
                "-d", doctreedir,
                "-j", "auto",
                *confoverride_args,
                "--warning-file", warn_file_name
            ]
            env = {**environ, 'GIT_LFS_PULL': '1'} if self.once else None
            build = subprocess.run(cmd, cwd=directory, capture_output=not self.verbose,
                                   stdin=subprocess.DEVNULL, env=env, check=False)
            if build.returncode != 0:
                self.build_returncode = build.returncode
            elif self.container:
                container_build = subprocess.run(container_cmd,
                                                 capture_output=not self.verbose, check=False)
                if container_build.returncode != 0:
                    self.build_returncode = container_build.returncode
            if not self.verbose and path.getsize(warn_file_name) > 0:
                with open(warn_file_name, 'r') as f:
                    warnings = f.read()

                if self.sparse:
                    # https://github.com/sphinx-doc/sphinx/pull/14325
                    warnings = "".join(
                        line for line in warnings.splitlines(keepends=True)
                        if "WARNING: toctree glob pattern" not in line
                    )
                if self.jsonrpc:
                    for line in warnings.strip().split('\n'):
                        if line:
                            notify("build/output", {"line": line})
                elif not self.verbose:
                    print(RED, warnings, NC)
            build_notify("completed")
            if path.exists(warn_file_name):
                remove(warn_file_name)

        def wsl2_networking():
            """
            Helps Windows pick-up WSL2 exposed port.
            """
            if self._shutdown_event.wait(0.5):
                return
            try:
                from urllib.error import URLError
                from urllib.request import urlopen
                urlopen(f"http://0.0.0.0:{self.port}", timeout=0.5)
            except URLError as e:
                logger.debug(str(e))

        with open(path.join(src_dir, 'miscellaneous', 'dev-pool.js'), 'r') as f:
            dev_pool_script = f'<script id="dev-pool">\n{f.read()}</script>\n'
        if self.jsonrpc:
            with open(path.join(src_dir, 'miscellaneous', 'editor-sync.js'), 'r') as f:
                dev_pool_script += f'<script id="editor-sync">\n{f.read()}</script>\n'
        dev_pool_script = f'{dev_pool_script}</body>'.encode()

        shutdown_event = self._shutdown_event
        reload_event = self._reload_event
        dev_pool_lock = self._dev_pool_lock

        def get_source_lfs_file(path_, ext):
            """
            Check if _build binary file is a git lfs pointer,
            and if so, search and return the source file path.
            If any step fails, returns None
            """
            if sha := get_lfs_sha(path_):
                name_ = path.basename(path_)
                name_ = re.sub(r'(_?\d+)?\.\w+$', '', name_)
                pattern = path.join(directory, '**', f'*{ext}')
                files = []
                for file_path in glob.glob(pattern, recursive=True):
                    norm_path = path.normpath(file_path).replace('\\', '/')
                    if ("/_build/" not in norm_path and
                        "/build/" not in norm_path and
                        name_ in path.basename(file_path)):
                        files.append(file_path)

                for file in files:
                    try:
                        with open(file, 'rb') as f:
                            f.seek(54)
                            sha_ = f.read(64)
                            if sha == sha_:
                                return file
                    except OSError as e:
                        logger.debug(f"Error checking file hash: {e}")
                return None
            return None

        class Handler(http.server.SimpleHTTPRequestHandler):
            def __init__(_self, *args, **kwargs):
                super().__init__(*args, directory=builddir, **kwargs)

            def do_GET(_self):
                global dev_pool_val

                if shutdown_event.is_set():
                    return

                try:
                    if _self.path == "/.dev-pool":
                        _self.send_response(200)
                        _self.send_header("Content-type", "text/plain")
                        _self.end_headers()
                        if _self.headers.get("no-wait") is None:
                            if not reload_event.wait(timeout=30):
                                with dev_pool_lock:
                                    dev_pool_val = f"{time.time()}\n@timed-out\n".encode()
                            reload_event.clear()
                        with dev_pool_lock:
                            _self.wfile.write(dev_pool_val)
                        return

                    url_path = _self.path.split('?')[0]
                    if url_path.endswith('/'):
                        url_path += 'index.html'
                    elif not path.splitext(url_path)[1]:
                        url_path += '/index.html'

                    if url_path.endswith('.html'):
                        file_path = path.join(builddir, url_path.lstrip('/').replace('/', path.sep))
                        if path.isfile(file_path):
                            with open(file_path, 'rb') as f:
                                content = f.read().replace(b'</body>', dev_pool_script)
                            _self.send_response(200)
                            _self.send_header("Content-type", "text/html")
                            _self.send_header("Content-Length", len(content))
                            _self.end_headers()
                            _self.wfile.write(content)
                            return

                    for ext in types_lfs:
                        if _self.path.endswith(ext):
                            url_relative = _self.path[1:].replace('/', path.sep)
                            path_ = path.join(builddir, url_relative)
                            lfs_f = get_source_lfs_file(path_, ext)
                            if lfs_f is not None:
                                stat_ = stat(lfs_f)
                                lfs_f_ = path.relpath(lfs_f, git_top_level)
                                logger.info(f"git lfs smudging file {lfs_f_}")
                                blob = b''
                                try:
                                    with open(path_, "rb") as fin:
                                        result = subprocess.run(["git", "lfs", "smudge"], stdin=fin, stdout=subprocess.PIPE, check=True)
                                        blob = result.stdout
                                except Exception as e:
                                    if e.returncode == 2:
                                        pass
                                    else:
                                        raise

                                content_type, _ = mimetypes.guess_type(_self.path)
                                _self.send_response(200)
                                _self.send_header("Content-type", content_type or "application/octet-stream")
                                _self.send_header("Content-Length", len(blob))
                                _self.end_headers()

                                if not len(blob):
                                    return

                                _self.wfile.write(blob)
                                with open(lfs_f, "wb") as f:
                                    f.write(blob)
                                utime(lfs_f, (stat_.st_atime, stat_.st_mtime))

                                while True:
                                    try:
                                        subprocess.run(["git", "update-index", "--", lfs_f],
                                                       capture_output=True, text=True, check=True)
                                    except subprocess.CalledProcessError as e:
                                        if e.returncode == 128 and "/index.lock" in e.stderr:
                                                time.sleep(0.1)
                                                continue
                                        else:
                                            logger.error("%s\nstderr=%r", e, e.stderr)
                                    break

                                return

                    super().do_GET()
                except (BrokenPipeError, ConnectionResetError):
                    return

            def log_message(_self, format, *args):
                return

        if not self.once and self.builder == "dirhtml":
            try:
                socketserver.ThreadingTCPServer.allow_reuse_address = True
                self.http_p = socketserver.ThreadingTCPServer(("", self.port), Handler)
                self._http_thread = threading.Thread(target=self.http_p.serve_forever)
                self._http_thread.daemon = True
                self._http_thread.start()

                if path.isdir("/mnt/wsl"):
                    wsl2_thread = threading.Thread(target=wsl2_networking)
                    wsl2_thread.daemon = True
                    wsl2_thread.start()
            except OSError as e:
                if str(e) == "[Errno 98] Address already in use":
                    logger.error(f"Could not start server on http://0.0.0.0:{FAIL}{self.port}{NC}, port in use\n"
                                 f"  {BLUE}Tip{NC}: pass another port with {BLUE}--port{NC}")
                else:
                    logger.error(f"Could not start server on http://0.0.0.0:{FAIL}{self.port}{NC}, {e!s}")
                if self.dev:
                    if self.rollup_p is not None:
                        aux_killpg(self.rollup_p)
                    if self.sass_p is not None:
                        aux_killpg(self.sass_p)
                return

        watch_file_src = {}
        watch_file_rst = {}
        git_ref = None
        toctree_file = path.join(builddir, '_toctree.html')
        toctree_mtime = None
        toctree_content = None
        w_files = []

        if self.dev:
            rollup_cache = True
            for f in source_common_files:
                if not path.isfile(f):
                    rollup_cache = False
            for f in source_core_files:
                if not path.isfile(f):
                    rollup_cache = False
            if not rollup_cache:
                subprocess.call(f"{rollup_bin} -c {rollup_conf}",
                                shell=True, cwd=par_dir)
                subprocess.call(f"{sass_bin} --style compressed {sass_conf}",
                                shell=True, cwd=par_dir)
            for t in ['*.umd.js*', '*.min.css*']:
                f = glob.glob(path.join(src_dir, 'theme', 'harmonic', 'static_common', t))
                w_files.extend(f)
            for t in ['*.umd.js*', '*.min.css*']:
                f = glob.glob(path.join(src_dir, 'theme', 'harmonic', 'static_core', t))
                w_files.extend(f)
            for f in w_files:
                if symbolic_assert(f, log['inv_f']):
                    return

            app_subprocess_build()
            for f in w_files:
                watch_file_src[f] = stat(f).st_mtime
            if not self.once:
                cmd_rollup = f"{rollup_bin} -c {rollup_conf} --watch"
                cmd_sass = f"{sass_bin} --style compressed --watch {sass_conf}"
                self.rollup_p = subprocess.Popen(cmd_rollup, shell=True, cwd=par_dir,
                                                  stdout=subprocess.DEVNULL)
                self.sass_p = subprocess.Popen(cmd_sass, shell=True, cwd=par_dir,
                                                stdout=subprocess.DEVNULL)
        else:
            app_subprocess_build()

        if self.once or self._shutdown_event.is_set():
            return

        # app.build() doesn't handle the cache well in parallel,
        # instead, we call through subprocess if needed
        self.app = Sphinx(directory, directory, builddir,
                          doctreedir, sphinx_builder, confoverrides=confoverrides,
                          parallel=0, status=sys.stdout if self.verbose else None,
                          warning=warning_stream)

        if self.builder == "dirhtml":
            server_url = f"http://127.0.0.1:{self.port}?v={str(uuid4())[:2]}"
            if self.jsonrpc:
                notify("server/started", {
                    "port": self.port,
                    "url": server_url,
                    "srcdir": directory,
                    "builddir": builddir,
                })
            else:
                logger.info(f"\nRunning server on {BLUE}{server_url}{NC}\n")

        dev_pool = path.join(builddir, '.dev-pool')

        def update_dev_pool(message):
            global dev_pool_val
            dev_pool_val_ = f"{time.time()!s}\n{message}"
            with dev_pool_lock:
                dev_pool_val = bytes(dev_pool_val_, 'utf-8')
            reload_event.set()
            if path.isdir(builddir):
                with open(dev_pool, 'w') as dev_f:
                    dev_f.write(dev_pool_val_)

        if self.builder == "dirhtml":
            update_dev_pool("")

        def get_doc_sources_included():
            include_ = set()
            for docname in self.app.env.included:
                include_.update(self.app.env.included[docname])
            files_ = {item + ".rst" for item in include_}
            files = []
            ctime = []
            for f in files_:
                if not path.isfile(f):
                    continue
                ctime_ = stat(f).st_mtime
                ctime.append(ctime_)
                files.append(f)
            return (files, ctime)

        def get_doc_sources():
            types = ['*.rst', '*.md', '*.svg', '*.txt', '*.png', '*.jpg', '*.jpeg', '*.js', '*.css']
            files = []
            ctime = []
            for typ in types:
                glob_ = path.join(directory, typ)
                _files = glob.glob(glob_)
                __files = [path.abspath(f) for f in _files]
                files.extend(__files)
                for f in __files:
                    ctime.append(stat(f).st_mtime)
            if path.isfile(conf_py):
                files.append(conf_py)
                ctime.append(stat(conf_py).st_mtime)
            dirs = [d for d in listdir(directory)
                    if path.isdir(path.join(directory, d))]
            if builddir_ in dirs:
                dirs.remove(builddir_)
            for d in dirs:
                for typ in types:
                    glob_ = path.join(directory, d, '**', typ)
                    _files = glob.glob(glob_, recursive=True)
                    __files = [path.abspath(f) for f in _files]
                    for f in __files:
                        if not path.isfile(f):
                            continue
                        ctime_ = stat(f).st_mtime
                        ctime.append(ctime_)
                        files.append(f)
            files_, ctime_ = get_doc_sources_included()
            files.extend(files_)
            ctime.extend(ctime_)
            return (files, ctime)

        trigger_rst = ("", "")

        def get_trigger_rst(trigger_rst_, file):
            if trigger_rst_[0] == file:
                return trigger_rst_
            if file.endswith(".rst"):
                c = -4
            elif file.endswith(".md"):
                c = -3
            else:
                return trigger_rst_
            path_ = path.relpath(file, directory)[:c]
            if path_.endswith("index"):
                path_ = path_ + ".html"
            else:
                path_ = path.join(path_, "index.html")
            if path_.startswith("../"):
                return trigger_rst_
            return (file, path_)

        first_run = True

        def check_files(scheduler):
            nonlocal git_ref, toctree_mtime, toctree_content, first_run, trigger_rst, confoverrides
            update_sphinx = False
            update_dev = False
            deep_clean = False
            git_lfs_pull = []

            # Check for sparse path updates
            if self._sparse_update_event.is_set():
                self._sparse_update_event.clear()
                with self._sparse_lock:
                    new_sparse = self.sparse
                confoverrides = get_confoverrides(new_sparse)
                update_sphinx = True
                deep_clean = True
                trigger_rst = ("", "")
                logger.info(f"Sparse paths updated: {new_sparse}")

            for file, ctime in zip(*get_doc_sources()):
                if file in watch_file_rst and ctime > watch_file_rst[file]:
                    _, ext_ = path.splitext(file)
                    if ext_ in types_lfs and get_lfs_sha(file):
                        git_lfs_pull.append(file)

                if file in watch_file_rst and ctime > watch_file_rst[file]:
                    trigger_rst = get_trigger_rst(trigger_rst, file)
                if file not in watch_file_rst or ctime > watch_file_rst[file]:
                    update_sphinx = True
                    watch_file_rst[file] = ctime
                    for u in unmanaged:
                        if u in file:
                            watch_file_rst[file] = sys.float_info.max
                            update_sphinx = False
                            break

            for file, file_ctime in watch_file_src.items():
                if not path.isfile(file):
                    continue
                ctime = stat(file).st_mtime
                if ctime > file_ctime:
                    update_dev = True
                    watch_file_src[file] = ctime

            if not path.isdir(builddir):
                update_sphinx = True
                deep_clean = True

            if git_dir:
                git_ref_ = stat(path.join(git_dir, 'HEAD')).st_mtime
                if git_ref is not None and git_ref < git_ref_:
                    update_sphinx = True
                    deep_clean = True
                git_ref = git_ref_

            if first_run:
                first_run = False
                update_dev = False
                update_sphinx = False

            if len(git_lfs_pull) > 0:
                git_lfs_pull = [path.relpath(gf, git_top_level) for gf in git_lfs_pull]
                lfs_f_s = ' -I '.join(git_lfs_pull)
                logger.info(f"git lfs smudging file(s): {' '.join(git_lfs_pull)}")
                try:
                    subprocess.run(["git", "lfs", "pull", "-I", lfs_f_s], check=True,
                                   cwd=git_top_level)
                except subprocess.CalledProcessError as e:
                    if e.returncode == 2:
                        pass
                    else:
                        raise

            if update_sphinx:
                if self.dev:
                    app_subprocess_build()
                elif deep_clean:
                    _clean_up_global_state()
                    app_subprocess_build()
                    self.app = Sphinx(directory, directory, builddir,
                                      doctreedir, sphinx_builder, confoverrides=confoverrides,
                                      parallel=0, status=sys.stdout if self.verbose else None,
                                      warning=warning_stream)
                else:
                    build_notify("started", mode=False)
                    self.app.build()
                    if self.container:
                        container_build = subprocess.run(container_cmd,
                                                         capture_output=not self.verbose, check=False)
                        if container_build.returncode != 0:
                            self.build_returncode = container_build.returncode
                    if warning_stream:
                        warning_stream.flush()
                    build_notify("completed")

            if update_dev:
                for f in w_files:
                    copy2(f, path.join(builddir, '_static', path.basename(f)))

            toctree_changed = False
            if update_sphinx and path.isfile(toctree_file):
                new_mtime = stat(toctree_file).st_mtime
                if toctree_mtime is None or new_mtime > toctree_mtime:
                    toctree_mtime = new_mtime
                    with open(toctree_file, 'r', encoding='utf-8') as f:
                        _toctree_content = f.read()
                    if _toctree_content != toctree_content:
                        toctree_changed = True
                    toctree_content = _toctree_content

            if self.builder == "dirhtml":
                if update_sphinx:
                    message = ""
                    if trigger_rst[0] == '':
                        pass
                    elif path.isfile(path.join(self.builddir, trigger_rst[1])):
                        message += f"@docname {trigger_rst[1][:-len('index.html')]}\n"
                    else:
                        logger.warning(log['doc_not_built'].format(trigger_rst[0]))
                    if toctree_changed:
                        message += "@toctree-changed\n"
                    update_dev_pool(message)
                elif update_dev:
                    update_dev_pool("@code-changed\n")

            if not self._shutdown_event.is_set():
                scheduler.enter(1, 1, check_files, (scheduler,))

        scheduler = sched.scheduler(time.time, time.sleep)
        scheduler.enter(1, 1, check_files, (scheduler,))
        scheduler.run()


def _exclude_siblings(basedir, sparse, path_parts, exclude_patterns, lpath=''):
    """
    Recursively exclude sibling directories at each level of the sparse path.
    """
    if len(path_parts) < 2:
        return

    current = path_parts[0]
    current_path = path.join(basedir, current)
    lpath = f"{lpath}/{current}" if lpath else current

    if not path.isdir(current_path):
        return

    for sibling in listdir(current_path):
        sibling_path = path.join(current_path, sibling)
        if not path.isdir(sibling_path):
            continue
        if sibling == path_parts[1]:
            _exclude_siblings(current_path, sparse, path_parts[1:], exclude_patterns, lpath)
        else:
            relative = f"{lpath}/{sibling}"
            mask = True
            for s in sparse:
                if s == relative or s.startswith(f"{relative}/"):
                    mask = False
            if mask:
                exclude_patterns.add(relative)


def _normalize_sparse_path(sparse):
    """Normalize a sparse path by stripping extensions and trailing slashes."""
    sparse = sparse.rstrip('/\\')
    if sparse.endswith('.rst'):
        sparse = sparse[:-4]
    elif sparse.endswith('.md'):
        sparse = sparse[:-3]
    return sparse


def compute_sparse_config(directory, sparse, verbose):
    """
    Compute confoverrides dict for sparse builds.
    """
    if not sparse:
        return {}

    sparse_os = [s.replace('/', path.sep) for s in sparse]

    for s in sparse_os:
        if not path.isdir(s) and not path.isfile(s):
            logger.warning(log['sparse_not_found'].format(s))

    sparse = []
    for sp in sparse_os:
        rel = path.relpath(path.abspath(sp), directory)
        sparse.append(rel.replace(path.sep, '/'))

    spec = importlib.util.spec_from_file_location("conf", path.join(directory, 'conf.py'))
    conf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(conf)

    exclude_patterns = set(conf.exclude_patterns) if hasattr(conf, 'exclude_patterns') else set()

    sparse_paths = [_normalize_sparse_path(s) for s in sparse]
    sparse_parts_list = [s.split('/') for s in sparse_paths]
    top_level_includes = {parts[0] for parts in sparse_parts_list}

    for item in listdir(directory):
        item_path = path.join(directory, item)
        if item.startswith(('.', '_')):
            continue
        if item in exclude_patterns:
            continue

        if path.isdir(item_path):
            if item in top_level_includes:
                for sparse_parts in sparse_parts_list:
                    if sparse_parts[0] == item:
                        _exclude_siblings(directory, sparse, sparse_parts, exclude_patterns)
            else:
                index_rst = path.join(item_path, 'index.rst')
                if path.isfile(index_rst):
                    exclude_patterns.update([f'{item}/index', f'{item}/*'])
                else:
                    exclude_patterns.add(item)
        elif item.endswith(('.rst', '.md')):
            name = item[:-4] if item.endswith('.rst') else item[:-3]
            if name not in top_level_includes and name != 'index':
                exclude_patterns.add(item)

    suppress_warnings = conf.suppress_warnings if hasattr(conf, 'suppress_warnings') else []
    for w in ['toc.excluded', 'toc.empty_glob', 'toc.not_readable']:
        if w not in suppress_warnings:
            suppress_warnings.append(w)

    interref_repos = conf.interref_repos if hasattr(conf, 'interref_repos') else []
    if hasattr(conf, 'repository') and conf.repository not in interref_repos:
        interref_repos.append(conf.repository)

    # Sphinx parses -D key= as "" which convert_overrides() turns into ['']
    # via "".split(','), not []. This causes config changed to be triggered
    # between subprocess and app.build() calls,
    confoverrides = {
        'interref_sparse': True,
        'exclude_patterns': list(exclude_patterns),
        'suppress_warnings': suppress_warnings,
        'interref_repos': interref_repos,
    }

    confoverrides = {k: v for k, v in confoverrides.items()
                     if not (isinstance(v, list) and len(v) == 0)}

    if verbose:
        logger.info("Setting confoverrides: " + str(confoverrides))

    return confoverrides


def serve():
    """CLI entry point"""
    import signal

    from .argument_parser import get_arguments_serve

    instance = Serve(**get_arguments_serve())
    if instance.esbonio:
        return

    if instance._setup():
        return True

    if instance.gui:
        from pathlib import Path

        from adoc_gui.__main__ import run

        return run(directory=Path(instance.directory), docs_port=instance.port,
                   sparse=instance.sparse)

    def signal_handler(sig, frame):
        instance._shutdown()
    signal.signal(signal.SIGINT, signal_handler)

    instance._run()
    if instance.build_returncode != 0:
        logger.error(f"Builder '{instance.builder}' exited with error code {instance.build_returncode}")
    return instance.build_returncode
