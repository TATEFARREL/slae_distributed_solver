import numpy as np

def process_block(args):
    A_block, b_block, pivot_row, pivot_b, rows_idx = args
    factors = A_block[:, 0:1] * 0  # placeholder to keep shape
    # we only need the column corresponding to pivot index k, but it's already embedded
    # assume caller passed A_block with full rows; pivot column is same index as in pivot_row
    # we infer k from non-zero in pivot_row
    k = int((pivot_row != 0).nonzero()[0][0])
    factors = A_block[:, k:k+1]
    A_block = A_block - factors * pivot_row
    b_block = b_block - factors[:, 0] * pivot_b
    return A_block, b_block, rows_idx
