import unittest

from aop_evaluation.shadow import authorized_authority_delta


class AuthorizedAuthorityDeltaTests(unittest.TestCase):
    def setUp(self):
        self.aop = {
            "assurance": {
                "authorized_authority_deltas": [{
                    "action": "handoff-anomaly",
                    "condition": "anomaly_persistence_min >= 45",
                    "human_authority": "approval-required",
                    "agent_authority": "autonomous",
                    "governance_reference": "aop-governance/ADR-0014",
                }]
            }
        }

    @staticmethod
    def evaluate(condition, context):
        return condition == "anomaly_persistence_min >= 45" and context.get("anomaly_persistence_min", 0) >= 45

    def test_matching_ratified_delta_is_returned(self):
        result = authorized_authority_delta(
            self.aop, "handoff-anomaly", "approval-required", "autonomous",
            {"anomaly_persistence_min": 55}, self.evaluate,
        )
        self.assertEqual(result["governance_reference"], "aop-governance/ADR-0014")

    def test_delta_does_not_apply_below_threshold(self):
        result = authorized_authority_delta(
            self.aop, "handoff-anomaly", "approval-required", "autonomous",
            {"anomaly_persistence_min": 44}, self.evaluate,
        )
        self.assertIsNone(result)

    def test_delta_does_not_apply_to_another_action(self):
        result = authorized_authority_delta(
            self.aop, "dispatch-field-crew", "approval-required", "autonomous",
            {"anomaly_persistence_min": 55}, self.evaluate,
        )
        self.assertIsNone(result)

    def test_delta_does_not_apply_to_another_authority_pair(self):
        result = authorized_authority_delta(
            self.aop, "handoff-anomaly", "approval-required", "prohibited",
            {"anomaly_persistence_min": 55}, self.evaluate,
        )
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
