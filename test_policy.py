import unittest
from policy import blocked, in_session
class TestPolicy(unittest.TestCase):
    def test_match(self):
        self.assertTrue(blocked('www.reddit.com', ['reddit.com']))
        self.assertFalse(blocked('notreddit.com', ['reddit.com']))
        self.assertFalse(blocked('www.reddit.com', ['reddit.com'], ['www.reddit.com']))
        self.assertFalse(blocked('reddit.com', ['reddit.com'], active=False))
    def test_schedule(self):
        self.assertTrue(in_session(23,22,6))
        self.assertFalse(in_session(12,22,6))
