# Anton Mazur's Homebrew tap

Install [SmoothWheel](https://github.com/AntonMazur/SmoothWheel), a free, MIT-licensed macOS menu-bar utility for smooth third-party mouse-wheel scrolling.

## Install

With [Homebrew](https://brew.sh) already installed:

```sh
brew install --cask antonmazur/tap/smoothwheel
```

The current release requires **Apple Silicon and macOS 13 or later**. Homebrew itself has its own [supported macOS versions](https://docs.brew.sh/Installation#macos-requirements).

Open **SmoothWheel** from Applications, grant **Accessibility** permission, and turn on **Enable smoothing**. After setup, smoothing starts automatically. Choose **Launch at Login** in the menu bar to start SmoothWheel when you sign in.

The current build is **ad-hoc signed and not notarized**. macOS may require explicit approval before first launch. Read the [installation guide](https://github.com/AntonMazur/SmoothWheel/blob/main/docs/INSTALL.md) for first launch, existing manual installations, and troubleshooting.

This is a developer-maintained tap. It is not an official Homebrew Cask listing.

## Update

Quit SmoothWheel from its menu-bar menu, then:

```sh
brew update
brew upgrade --cask antonmazur/tap/smoothwheel
```

Open the app again. If Accessibility access stops working after an update, remove the old SmoothWheel entry in System Settings and add the installed app again.

## Uninstall

Quit SmoothWheel, then:

```sh
brew uninstall --cask smoothwheel
```

Uninstalling leaves local preferences intact. Remove its Accessibility entry in System Settings if you no longer use the app.

## Maintaining the cask

For each release, update `version` and `sha256` in `Casks/smoothwheel.rb` to match the published GitHub release ZIP. Always use a versioned URL and the checksum of the actual uploaded asset. Do not replace the ZIP at an existing version or disable quarantine in the cask.

Validate changes with `brew style Casks/smoothwheel.rb`, `brew info --cask antonmazur/tap/smoothwheel`, and `brew fetch --cask antonmazur/tap/smoothwheel`. Test a new install and an upgrade before claiming compatibility. Report app problems in [SmoothWheel's issues](https://github.com/AntonMazur/SmoothWheel/issues).

## Release checks

Start a task branch from current develop. Open a draft PR into develop. Require independent QA and Reviewer PASS before push and again after current validate succeeds. Resolve all threads and hand off to the owner for merge. Never auto-merge or bypass protection. Synchronize missing main commits through a separate ci/sync-main PR with a merge commit. Promote only this repository's current develop to main through a separate reviewed PR with the same checks. Apply the same rules for a revert.

The cask follows the published macOS vX.Y.Z and its ZIP digest. The app owns build numbers and release notes. Major changes reset minor and patch, compatible features reset patch, fixes increment patch. Never invent a tap version or publish the app from this repository. Run `python3 -B .github/test_release_policy.py` and, with authenticated gh, `python3 -B .github/release_policy.py` before the existing Homebrew checks.
