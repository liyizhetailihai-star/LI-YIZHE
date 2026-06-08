import unittest

from os_agent.detector import AnomalyDetector


class AnomalyDetectorTest(unittest.TestCase):
    def base_metrics(self, **overrides):
        metrics = {
            "cpu_percent": 10.0,
            "memory_percent": 20.0,
            "disk_write_mb_s": 1.0,
            "disk_percent": 50.0,
        }
        metrics.update(overrides)
        return metrics

    def test_cpu_requires_consecutive_high_samples(self):
        detector = AnomalyDetector(cpu_threshold=85)

        first = detector.evaluate(self.base_metrics(cpu_percent=90))
        second = detector.evaluate(self.base_metrics(cpu_percent=91))

        self.assertEqual(first, [])
        self.assertEqual(second[0]["type"], "high_cpu")

    def test_memory_requires_consecutive_high_samples(self):
        detector = AnomalyDetector(memory_threshold=90)

        first = detector.evaluate(self.base_metrics(memory_percent=95))
        second = detector.evaluate(self.base_metrics(memory_percent=96))

        self.assertEqual(first, [])
        self.assertEqual(second[0]["type"], "high_memory")

    def test_disk_usage_triggers_immediately(self):
        detector = AnomalyDetector(disk_usage_threshold=90)

        anomalies = detector.evaluate(self.base_metrics(disk_percent=95))

        self.assertEqual(anomalies[0]["type"], "high_disk_usage")


if __name__ == "__main__":
    unittest.main()
