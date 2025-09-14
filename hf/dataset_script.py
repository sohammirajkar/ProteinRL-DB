# Hugging Face dataset script (generator-style). Adapt paths and data source when publishing.
import json
from datasets import GeneratorBasedBuilder, DatasetInfo, Split, SplitGenerator, Value, Features, Sequence

class ProteinRL(GeneratorBasedBuilder):
    VERSION = "0.0.1"
    def _info(self):
        return DatasetInfo(features=Features({
            'episode_id': Value('string'),
            'start_seq': Value('string'),
            'steps': Sequence({
                't': Value('int32'),
                'prev_seq': Value('string'),
                'action': Value('string'),
                'new_seq': Value('string'),
                'reward': Value('float32'),
                'metrics': Value('string'),
            })
        }))
    def _split_generators(self, dl_manager):
        data_path = 'examples/small_rl_dataset.jsonl'
        return [SplitGenerator(name=Split.TRAIN, gen_kwargs={'filepath': data_path})]
    def _generate_examples(self, filepath):
        with open(filepath,'r') as f:
            for i, line in enumerate(f):
                ep = json.loads(line)
                yield i, ep
