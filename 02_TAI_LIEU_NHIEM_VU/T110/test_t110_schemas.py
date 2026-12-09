import unittest
from validate_t110_schemas import load_schemas, validate_message

BASE = {
    "schema_version": "1.0.0", "message_id": "msg-00000001", "session_id": "session-01",
    "world_id": "AQUA", "message_type": "world_state",
    "simulation_time": {"tick": 1, "value": 60, "unit": "s"},
    "generated_at": "2026-12-09T09:00:00Z", "sequence": 1, "payload": {}
}

class T110SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schemas, cls.registry = load_schemas()

    def test_valid_world_state(self):
        msg = dict(BASE)
        msg["payload"] = {"world_state_id": "aqua-state-1", "dictionary_version": "0.1.0", "values": [{
            "variable_id": "AQUA.WATER.DISSOLVED_OXYGEN", "value": 7.2, "unit": "mg/L",
            "temporal_support": "sample_at_instant", "spatial_support": "station_depth",
            "evidence_class": "OBSERVED", "data_ids": ["DATA-AQUA-001"],
            "assumption_ids": [], "uncertainty_status": "NOT_ASSESSED", "quality_status": "VALID"
        }]}
        self.assertEqual(validate_message(self.schemas["world-state"], self.registry, msg), [])

    def test_null_requires_missing_reason(self):
        msg = dict(BASE)
        msg["payload"] = {"world_state_id": "aqua-state-1", "dictionary_version": "0.1.0", "values": [{
            "variable_id": "AQUA.WATER.DISSOLVED_OXYGEN", "value": None, "unit": "mg/L",
            "temporal_support": "sample_at_instant", "spatial_support": "station_depth",
            "evidence_class": "OBSERVED", "data_ids": [], "assumption_ids": [],
            "uncertainty_status": "NOT_ASSESSED", "quality_status": "NOT_ASSESSED"
        }]}
        self.assertTrue(validate_message(self.schemas["world-state"], self.registry, msg))

    def test_valid_intervention_request(self):
        msg = dict(BASE)
        msg["message_type"] = "intervention_request"
        msg["payload"] = {"intervention_id": "int-01", "action_id": "reduce_source_release",
                          "status": "REQUESTED", "parameters": {"reduction_fraction": 0.2},
                          "target_tick": 3, "applied_tick": None, "result": None,
                          "reason_code": None, "actor_id": "player-01"}
        self.assertEqual(validate_message(self.schemas["intervention"], self.registry, msg), [])

    def test_invalid_cross_world_missing_provenance(self):
        msg = dict(BASE)
        msg["message_type"] = "cross_world"
        msg["payload"] = {"link_id": "TERRA_AQUA_SEDIMENT", "contract_version": "0.1.0",
            "producer_world": "TERRA", "consumer_world": "AQUA",
            "variable_id": "TERRA.SEDIMENT.OUTLET_LOAD", "value": 2.0, "unit": "t",
            "temporal_mapping": {"source_interval": "event", "target_interval": "event", "aggregation": "sum"},
            "spatial_mapping": {"source_support": "catchment_outlet", "target_support": "reach", "method": "unresolved"}}
        self.assertTrue(validate_message(self.schemas["cross-world-message"], self.registry, msg))

    def test_event_type_is_constrained(self):
        msg = dict(BASE)
        msg["message_type"] = "world_state"
        msg["payload"] = {"event_id": "e1", "event_type": "pollution_release",
                          "occurred_at": "2026-12-09T09:00:00Z", "causation_id": None}
        self.assertTrue(validate_message(self.schemas["domain-event"], self.registry, msg))

if __name__ == "__main__":
    unittest.main()
