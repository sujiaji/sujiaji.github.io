"""Optional server-side pull of the published site. Serve ROOT/current only."""
import argparse
import fcntl
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

REPO = "https://github.com/sujiaji/sujiaji.github.io.git"
REQUIRED = ("index.html", "cv/index.html", "research/index.html", "teaching/index.html",
            "assets/css/main.css", "assets/json/resume.json", "assets/pdf/CV.pdf")


def validate(directory):
    for name in REQUIRED:
        path = directory / name
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing or empty: {name}")
    with (directory / "assets/pdf/CV.pdf").open("rb") as pdf:
        if pdf.read(5) != b"%PDF-":
            raise ValueError("Invalid CV download")
    if "assets/pdf/CV.pdf" not in (directory / "cv/index.html").read_text(encoding="utf-8"):
        raise ValueError("Missing CV download link")


def update(root, repo):
    cache = root / "cache.git"
    if not cache.exists():
        subprocess.run(["git", "init", "--quiet", "--bare", cache], check=True)

    def git(*args):
        return subprocess.check_output(["git", "--git-dir", cache, *args], text=True, timeout=180).strip()

    current = root / "current"
    releases = root / "releases"
    releases.mkdir(exist_ok=True)
    if current.exists() and not current.is_symlink():
        raise ValueError("Refusing to replace an existing file or directory named current")

    branch = "refs/heads/gh-pages"
    if current.is_symlink() and current.is_dir():
        remote = git("ls-remote", "--exit-code", "--refs", "--", repo, branch)
        if remote == f"{current.resolve().name}\t{branch}" and current.resolve().parent == releases:
            print(f"Already serving {current.resolve().name}")
            return

    # The branch can advance between requests. Always export the fetched commit.
    git("fetch", "--quiet", "--depth=1", "--no-tags", "--", repo, f"+{branch}:{branch}")
    revision = git("rev-parse", "--verify", branch + "^{commit}")
    target = releases / revision
    with tempfile.TemporaryDirectory(dir=root) as scratch:
        stage = Path(scratch)
        if not target.exists():
            # Only export static files. The Git history stays outside the document root.
            archive = stage / "site.zip"
            git("archive", "--format=zip", "-0", "-o", archive, revision)
            with zipfile.ZipFile(archive) as files:
                files.extractall(stage / "site")
            validate(stage / "site")
            (stage / "site").rename(target)
        else:
            validate(target)
        link = stage / "next"
        link.symlink_to(target)
        link.replace(current)
    print(f"Now serving {revision}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="dedicated directory owned by the deployment user")
    parser.add_argument("--repo", default=REPO, help="trusted Git URL or absolute local path")
    args = parser.parse_args()
    root = args.root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    os.environ["GIT_TERMINAL_PROMPT"] = "0"
    with (root / "update.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        update(root, args.repo)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError, zipfile.BadZipFile) as error:
        raise SystemExit(f"Mirror update failed: {error}")
