cask "smoothwheel" do
  version "0.5.1"
  sha256 "225cd7b3a2ad21db4a6090f0a64d819b89faca469bbc602957670111359f7abe"

  url "https://github.com/AntonMazur/SmoothWheel/releases/download/v#{version}/SmoothWheel.zip"
  name "SmoothWheel"
  desc "Smooth scrolling for third-party mouse wheels"
  homepage "https://smoothwheel.app/"

  depends_on arch: :arm64
  depends_on macos: ">= :ventura"

  app "SmoothWheel.app"

  caveats <<~EOS
    SmoothWheel requires Accessibility access in System Settings.
    After setup, smoothing starts automatically in the menu bar.

    This release is ad-hoc signed and not notarized. macOS may require
    explicit approval in System Settings > Privacy & Security before opening.
    Setup help: https://github.com/AntonMazur/SmoothWheel/blob/main/docs/INSTALL.md
  EOS
end
