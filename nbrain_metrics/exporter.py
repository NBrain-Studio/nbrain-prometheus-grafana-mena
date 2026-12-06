"""Zero-dependency OpenMetrics 1.0 / Prometheus text-exposition generator for MENA FinTech & Clinical AI."""
from __future__ import annotations


def render_openmetrics(
    zatca_p95_ms: float = 142.5,
    csid_days_left: int = 84,
    paymob_hmac_failures: int = 0,
    clinical_ece: float = 0.018,
) -> str:
    lines = [
        "# HELP nbrain_zatca_clearance_p95_milliseconds Saudi ZATCA Phase 2 UBL 2.1 clearance p95 latency.",
        "# TYPE nbrain_zatca_clearance_p95_milliseconds gauge",
        f'nbrain_zatca_clearance_p95_milliseconds{{regime="SA_ZATCA"}} {zatca_p95_ms:.2f}',
        "# HELP nbrain_zatca_csid_expiry_days_remaining Days remaining before ZATCA X.509 CSID stamp renewal.",
        "# TYPE nbrain_zatca_csid_expiry_days_remaining gauge",
        f'nbrain_zatca_csid_expiry_days_remaining{{env="production"}} {int(csid_days_left)}',
        "# HELP nbrain_payment_webhook_hmac_failures_total Rejected payment webhook callbacks failing HMAC check.",
        "# TYPE nbrain_payment_webhook_hmac_failures_total counter",
        f'nbrain_payment_webhook_hmac_failures_total{{gateway="paymob"}} {int(paymob_hmac_failures)}',
        "# HELP nbrain_clinical_cxr_calibration_ece Expected Calibration Error on thoracic CXR triage.",
        "# TYPE nbrain_clinical_cxr_calibration_ece gauge",
        f'nbrain_clinical_cxr_calibration_ece{{model="nabd_masr_v1"}} {clinical_ece:.4f}',
        "# EOF",
    ]
    return "\n".join(lines) + "\n"
