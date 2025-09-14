# Placeholder orchestration for batching colabfold predictions.
# In real use, implement queueing, GPU allocation, and caching.
from proteinrl.alphafold_client import ColabFoldClient
c = ColabFoldClient(cache_dir='cf_cache')
seqs = ['M'*50, 'ACDEFGHIKLMNPQRSTVWY'*3]
for s in seqs:
    print('Predicting', s[:10], 'len', len(s))
    out = c.predict(s)
    print('avg pLDDT', out['avg_pLDDT'])
