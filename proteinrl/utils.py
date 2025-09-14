def seq_to_onehot(seq, aa_list=None):
    if aa_list is None:
        aa_list = list("ACDEFGHIKLMNPQRSTVWY")
    mapping = {a:i for i,a in enumerate(aa_list)}
    onehot = [[1 if ch==a else 0 for a in aa_list] for ch in seq]
    return onehot
