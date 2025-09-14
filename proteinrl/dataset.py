import json
class ProteinRLDataset:
    def __init__(self, path):
        self.path = path
        self._load_index()
    def _load_index(self):
        self.episodes = []
        with open(self.path,'r') as f:
            for line in f:
                self.episodes.append(json.loads(line))
    def __len__(self):
        return len(self.episodes)
    def __getitem__(self, idx):
        return self.episodes[idx]
    def filter_by_reward(self, min_reward):
        return [ep for ep in self.episodes if ep['steps'][-1]['reward'] >= min_reward]
