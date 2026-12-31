"""Check the cask against a published, versioned SmoothWheel asset."""
import json
import os
from pathlib import Path
import re
import subprocess


def verify(cask, release):
    version = re.findall(r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"$', cask, re.M)
    digest = re.findall(r'^  sha256 "([a-f0-9]{64})"$', cask, re.M)
    if len(version) != 1 or len(digest) != 1:
        raise ValueError("Expected one version and one SHA-256")
    if release["draft"] or release["prerelease"] or release["tag_name"] != "v" + version[0]:
        raise ValueError("Expected a published stable release at the cask version")
    urls = re.findall(r'^  url "(.+)"$', cask, re.M)
    if urls != ["https://github.com/AntonMazur/SmoothWheel/releases/download/v#{version}/SmoothWheel.zip"]:
        raise ValueError("Use the versioned SmoothWheel download")
    hashes = [a["digest"] for a in release["assets"] if a["name"] == "SmoothWheel.zip"]
    if hashes != ["sha256:" + digest[0]]:
        raise ValueError("Checksum differs from the GitHub release")


if __name__ == "__main__":
    if os.getenv("GITHUB_EVENT_NAME") == "pull_request":
        pr = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())["pull_request"]
        if pr["base"]["ref"] == "main":
            if (pr["head"]["ref"] != "develop" or
                    pr["head"]["repo"]["full_name"] != pr["base"]["repo"]["full_name"]):
                raise ValueError("Promote only from this tap's develop branch")
            subprocess.run(["git", "merge-base", "--is-ancestor", pr["base"]["sha"],
                            pr["head"]["sha"]], check=True)
    cask = Path("Casks/smoothwheel.rb").read_text()
    number = re.search(r'^  version "([0-9.]+)"$', cask, re.M)[1]
    response = subprocess.check_output(["gh", "api",
        f"repos/AntonMazur/SmoothWheel/releases/tags/v{number}"])
    verify(cask, json.loads(response))
