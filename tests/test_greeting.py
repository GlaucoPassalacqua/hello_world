import unittest

from hello_world import build_greeting


class BuildGreetingTests(unittest.TestCase):
    def test_uses_default_name(self):
        self.assertEqual(build_greeting(), "Hello, World!")

    def test_strips_extra_spaces(self):
        self.assertEqual(build_greeting(" Codex "), "Hello, Codex!")

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            build_greeting("   ")


if __name__ == "__main__":
    unittest.main()
