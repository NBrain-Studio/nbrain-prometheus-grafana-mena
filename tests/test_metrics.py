import json
import unittest
from pathlib import Path
from nbrain_metrics.exporter import render_openmetrics


class TestPrometheusGrafana(unittest.TestCase):
    def test_openmetrics_and_grafana_dashboard_json(self):
        om = render_openmetrics(120.0, 45, 2, 0.015)
        self.assertIn("nbrain_zatca_csid_expiry_days_remaining", om)
        self.assertTrue(om.endswith("# EOF\n"))
        dash = json.loads((Path(__file__).resolve().parent.parent / "dashboards/nbrain-mena-sovereign-grafana.json").read_text(encoding="utf-8"))
        self.assertEqual(len(dash["panels"]), 4)


if __name__ == "__main__":
    unittest.main()
