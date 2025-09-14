import random, json, os
from .alphafold_client import MockClient
from .schema import SCHEMA

AA = list("ACDEFGHIKLMNPQRSTVWY")

class RolloutEngine:
    def __init__(self, alphafold_client=None):
        self.client = alphafold_client or MockClient()
    def mutate_sequence(self, seq, n_mut=1):
        s = list(seq)
        for _ in range(n_mut):
            idx = random.randint(0, len(s)-1)
            s[idx] = random.choice(AA)
        return ''.join(s)
    def evaluate_sequence(self, seq):
        return self.client.predict(seq)
    def run_episode(self, episode_id, start_seq, max_steps=5):
        seq = start_seq
        steps = []
        for t in range(max_steps):
            new_seq = self.mutate_sequence(seq)
            metrics = self.evaluate_sequence(new_seq)
            reward = metrics.get('avg_pLDDT', 0.0)
            action = f"mut:{seq}->{new_seq}"
            steps.append({"t": t, "prev_seq": seq, "action": action, "new_seq": new_seq, "reward": reward, "metrics": metrics})
            seq = new_seq
        episode = {"episode_id": episode_id, "start_seq": start_seq, "steps": steps}
        return episode
    def save_episode(self, episode, out_path):
        dirname = os.path.dirname(out_path)
        if dirname:  # Only create directory if path has a directory component
            os.makedirs(dirname, exist_ok=True)
        with open(out_path, 'a') as f:
            f.write(json.dumps(episode) + '\n')
