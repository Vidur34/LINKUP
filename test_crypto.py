import os
import unittest

import crypto


class CryptoTests(unittest.TestCase):
    def setUp(self):
        # Make tests deterministic w.r.t. key.
        os.environ["SECRET_KEY"] = "unit-test-secret"
        os.environ.pop("CHAT_ENC_KEY", None)

    def test_round_trip(self):
        msg = "hello world ✓"
        token = crypto.encrypt_text(msg)
        self.assertTrue(token.startswith("v2:"))
        self.assertEqual(crypto.decrypt_text(token), msg)

    def test_legacy_plaintext_passthrough(self):
        self.assertEqual(crypto.decrypt_text("plain"), "plain")

    def test_tamper_detection(self):
        token = crypto.encrypt_text("secret")
        # flip one character in the base64 payload (not the prefix)
        tampered = token[:4] + ("A" if token[4] != "A" else "B") + token[5:]
        with self.assertRaises(crypto.CryptoError):
            crypto.decrypt_text(tampered)


if __name__ == "__main__":
    unittest.main()
