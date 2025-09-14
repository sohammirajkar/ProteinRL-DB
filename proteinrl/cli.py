import argparse
from .rollout import RolloutEngine
from .alphafold_client import MockClient

def main():
    parser = argparse.ArgumentParser("proteinrl-cli")
    parser.add_argument('--start-seq', required=True)
    parser.add_argument('--out', default='examples/small_rl_dataset.jsonl')
    parser.add_argument('--episodes', type=int, default=2)
    parser.add_argument('--steps', type=int, default=3)
    args = parser.parse_args()
    engine = RolloutEngine(alphafold_client=MockClient())
    for i in range(args.episodes):
        ep = engine.run_episode(f"ep_{i}", args.start_seq, max_steps=args.steps)
        engine.save_episode(ep, args.out)
    print(f"Saved to {args.out}")

if __name__ == '__main__':
    main()
