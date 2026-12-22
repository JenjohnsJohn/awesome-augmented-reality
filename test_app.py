import unittest
import app


class Tests(unittest.TestCase):
    def test_required_and_optional_features(self):
        result = app.session(["local-floor"],["anchors","hand-tracking"],["local-floor","anchors"])
        self.assertEqual(result, {"allowed":True,"missing":[],"enabled_optional":["anchors"]})
        self.assertFalse(app.session(["bounded-floor"],[],["local-floor"])["allowed"])
        self.assertTrue(app.session([],[],[])["allowed"])


if __name__ == "__main__":
    unittest.main()
