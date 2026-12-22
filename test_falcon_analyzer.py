
import unittest
from falcon_detection_analyzer import analyze_detections

class TestFalconAnalyzer(unittest.TestCase):

    def test_closed_detection_excluded(self):
        detections = [
            {"severity": "High", "status": "Open"},
            {"severity": "Low", "status": "Closed"}
        ]

        result = analyze_detections(detections)

        self.assertEqual(len(result), 1)

    def test_severity_sorting(self):
        detections = [
            {"severity": "Low", "status": "Open"},
            {"severity": "Critical", "status": "Open"},
            {"severity": "High", "status": "Open"}
        ]

        result = analyze_detections(detections)

        self.assertEqual(
            result[0]["severity"], "Critical"
        )

        self.assertEqual(
            result[1]["severity"], "High"
        )

    def test_invalid_severity(self):
        detections = [
            {"severity": "Unknown", "status": "Open"}
        ]

        with self.assertRaises(ValueError):
            analyze_detections(detections)

    def test_empty_detections(self):
        self.assertEqual(analyze_detections([]), [])

if __name__ == "__main__":
    unittest.main()
