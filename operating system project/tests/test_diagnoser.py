import unittest

from os_agent.diagnoser import fallback_diagnosis


class FallbackDiagnosisTest(unittest.TestCase):
    def test_high_cpu_diagnosis_contains_recommendation(self):
        anomaly = {"type": "high_cpu", "severity": "high"}
        metrics = {
            "top_processes": [
                {"pid": 123, "name": "python"},
                {"pid": 456, "name": "chrome"},
            ]
        }

        diagnosis = fallback_diagnosis(anomaly, metrics)

        self.assertEqual(diagnosis["risk_level"], "high")
        self.assertEqual(diagnosis["source"], "rule_fallback")
        self.assertIn("CPU", diagnosis["root_cause"])
        self.assertIn("python", diagnosis["suspicious_processes"][0])


if __name__ == "__main__":
    unittest.main()
