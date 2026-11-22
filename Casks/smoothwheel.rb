cask "smoothwheel" do
  version "0.4.0"
  sha256 "db9ab18099e8fe0b80047e9ea4c9f84205138f4cc0b82883ad86b356f5ed6cb3"

  url "https://github.com/AntonMazur/SmoothWheel/releases/download/v#{version}/SmoothWheel.zip"
  name "SmoothWheel"
  desc "Smooth scrolling for third-party mouse wheels"
  homepage "https://smoothwheel.vercel.app/"

  depends_on arch: :arm64
  depends_on macos: ">= :ventura"

  app "SmoothWheel.app"

  caveats <<~EOS
    SmoothWheel requires Accessibility access in System Settings.
    Open the app and turn on Enable smoothing after each launch.

    This release is ad-hoc signed and not notarized. macOS may require
    explicit approval in System Settings > Privacy & Security before opening.
    Setup help: https://github.com/AntonMazur/SmoothWheel/blob/main/docs/INSTALL.md
  EOS
end
