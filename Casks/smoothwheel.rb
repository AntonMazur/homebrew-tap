cask "smoothwheel" do
  version "0.5.0"
  sha256 "89a6778afeadf818d0ec3a340f814ac3a69f386fc299ef779a73fada6d46b4f9"

  url "https://github.com/AntonMazur/SmoothWheel/releases/download/v#{version}/SmoothWheel.zip"
  name "SmoothWheel"
  desc "Smooth scrolling for third-party mouse wheels"
  homepage "https://smoothwheel.vercel.app/"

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
