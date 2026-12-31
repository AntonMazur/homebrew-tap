import unittest
from release_policy import verify


class CaskTests(unittest.TestCase):
    def test_published_zip(self):
        digest = "a" * 64
        cask = ('  version "1.2.3"\n  sha256 "' + digest + '"\n'
                '  url "https://github.com/AntonMazur/SmoothWheel/releases/download/v#{version}/SmoothWheel.zip"')
        release = dict(tag_name="v1.2.3", draft=False, prerelease=False,
                       assets=[dict(name="SmoothWheel.zip", digest="sha256:" + digest)])
        verify(cask, release)
        for change in [dict(draft=True), dict(prerelease=True), dict(tag_name="v1.2.4"),
                       dict(assets=[]), dict(assets=[dict(name="SmoothWheel.zip", digest="wrong")])]:
            with self.assertRaises(ValueError):
                verify(cask, {**release, **change})
        with self.assertRaises(ValueError):
            verify(cask.replace("v#{version}", "latest"), release)


if __name__ == "__main__":
    unittest.main()
