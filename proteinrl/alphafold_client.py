import random, time, os, json
class MockClient:
    """Fast mock AlphaFold client for testing & demos."""
    def __init__(self, seed=42):
        random.seed(seed)
    def predict(self, sequence):
        # Return fake pLDDT vector and avg
        length = max(1, len(sequence))
        plddt = [min(100.0, max(0.0, 60 + 20*random.random())) for _ in range(length)]
        time.sleep(0.1)
        return {"pLDDT": plddt, "avg_pLDDT": sum(plddt)/len(plddt), "pTM": random.random()}

class ColabFoldClient:
    """Placeholder wrapper for actual ColabFold/AlphaFold batch runs.
    Implement real calls when running in Colab or with local AlphaFold infra.
    """
    def __init__(self, cache_dir="./cf_cache"):
        self.cache_dir = cache_dir
        os.makedirs(self.cache_dir, exist_ok=True)
    def predict(self, sequence):
        key = sequence[:64].replace("/","_")
        path = os.path.join(self.cache_dir, key + ".json")
        if os.path.exists(path):
            return json.load(open(path))
        # In production: call colabfold.batch.run(...) and extract metrics
        # Here we emulate a slow call
        import random, time
        time.sleep(1.0)
        out = {"pLDDT": [50 + 50*random.random() for _ in sequence], "avg_pLDDT": 60 + 20*random.random(), "pTM": random.random()}
        json.dump(out, open(path, "w"))
        return out
