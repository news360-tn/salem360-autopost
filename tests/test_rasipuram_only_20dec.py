"""owner 20 Dec: Rasipuram 360 gets ONLY Rasipuram-area news - Salem 360's Attur, Vazhapadi, Thalaivasal, P.N.Palayam news
(RN-834, RN-837, RN-856, RN-863, RN-877 invited Rasipuram 360) are Salem news, never sent to Rasipuram 360."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "poster"))
import post  # noqa: E402


class RasipuramOnly20Dec(unittest.TestCase):
    def test_salem_towns_never_invite_rasipuram(self):
        for h in ("தலைவாசல் அருகே லாரி மீது வேன் மோதி 3 பேர் உயிரிழப்பு", "பெத்தநாயக்கன்பாளையம்: நகை திருடிய நபருக்கு 2 ஆண்டு சிறை",
                  "சேலம் ஆத்தூர் பகுதியில் நாளை (டிசம்பர் 19) மின்தடை", "வாழப்பாடி மேலூரில் டாஸ்மாக் கடை அமைப்புக்கு மக்கள் எதிர்ப்பு"):
            self.assertEqual("", post.collab_page({"headline_ta": h}, "salem"), h)

    def test_no_collaboration_for_news(self):      # owner 20 Dec, later: Rasipuram 360 posts its own news
        self.assertEqual("", post.CONFIG["collab_username"])
        self.assertEqual("", post.collab_page({"headline_ta": "ராசிபுரம் அருகே சேலம் பஸ் விபத்து"}, "salem"))

    def test_config(self):
        for w in ("ஆத்தூர்", "attur", "வாழப்பாடி", "vazhapadi", "தலைவாசல்", "thalaivasal", "பெத்தநாயக்கன்பாளையம்", "pethanaickenpalayam"):
            self.assertNotIn(w, post.CONFIG["collab_near_words"])


if __name__ == "__main__":
    unittest.main()
