import unittest
from pulse import capture, summary


class Pulse(unittest.TestCase):
    def test_live(self):
        rows = list(capture(2, .05))
        self.assertEqual(len(rows), 2)
        self.assertIn('cpu', summary(rows))

    def test_interval(self):
        with self.assertRaises(ValueError):
            list(capture(1, 0))

    def test_percentile(self):
        rows = [dict(cpu=i, memory=0, switches_s=0, disk_mib_s=None) for i in range(20)]
        self.assertEqual(summary(rows)['cpu']['p95'], 18)
        self.assertNotIn('disk_mib_s', summary(rows))
