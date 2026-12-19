cask "radar" do
  version "1.2.0"
  sha256 "75f98491084163707bd674d2dd27d586b19964220d092b7cfd84ef31a6b77ed0"

  url "https://github.com/zrtnb6/Radar/releases/download/v#{version}/Radar-#{version}.dmg"
  name "Radar"
  desc "Watches GitHub releases and downloads DMG assets in-app"
  homepage "https://github.com/zrtnb6/Radar"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: ">= :sonoma"

  app "Radar.app"

  zap trash: [
    "~/Library/Containers/com.releaseradar.macos",
    "~/Library/Preferences/com.releaseradar.macos.plist",
  ]

  caveats <<~EOS
    Radar is ad-hoc signed and not notarized. On first launch, right-click
    Radar.app in Finder and choose "Open", or allow it under
    System Settings > Privacy & Security.
  EOS
end
