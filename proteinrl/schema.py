SCHEMA = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "ProteinRL Episode",
    "type": "object",
    "required": ["episode_id", "start_seq", "steps"],
    "properties": {
        "episode_id": {"type": "string"},
        "start_seq": {"type": "string"},
        "metadata": {"type": "object"},
        "steps": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["t", "prev_seq", "action", "new_seq", "reward", "metrics"],
                "properties": {
                    "t": {"type": "integer"},
                    "prev_seq": {"type": "string"},
                    "action": {"type": "string"},
                    "new_seq": {"type": "string"},
                    "reward": {"type": "number"},
                    "metrics": {"type": "object"}
                }
            }
        }
    }
}
