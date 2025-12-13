h# Self-Attention
import torch
import torch.nn as nn
import torch.nn.functional as F

class SelfAttention(nn.Module):
    """Single head of self-attention"""
    def __init__(self, n_embd, head_size, block_size, dropout=0.1):
        super().__init__()
        self.key = nn.Linear(n_embd, head_size, bias=False)
        self.query = nn.Linear(n_embd, head_size, bias=False)
        self.value = nn.Linear(n_embd, head_size, bias=False)

        self.register_buffer("tril", torch.tril(torch.ones(block_size, block_size)))
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        B, T, C = x.shape  # Batch, Time, Channels
        k = self.key(x)    # (B, T, head_size)
        q = self.query(x)
        v = self.value(x)

        # Compute scaled dot-product attention
        wei = q @ k.transpose(-2, -1) / (k.shape[-1] ** 0.5)  # (B, T, T)

        # (Optional) Causal masking
        wei = wei.masked_fill(self.tril[:T, :T] == 0, float('-inf'))

        wei = F.softmax(wei, dim=-1)
        wei = self.dropout(wei)

        out = wei @ v  # (B, T, head_size)
        return out
    
    
# Đặt các thông số mô hình
block_size = 4
n_embd = 8     # số chiều embedding
head_size = 8  # phải bằng n_embd để giữ nguyên chiều

# Tạo chuỗi đầu vào đơn giản
torch.manual_seed(0)
sample_input = torch.tensor([[1, 2, 3, 4]])  # (B=1, T=4)
embedding_table = nn.Embedding(10, n_embd)  # giả định vocab size = 10
x = embedding_table(sample_input)  # (1, 4, 8)

# Khởi tạo mô-đun self-attention
sa = SelfAttention(n_embd=n_embd, head_size=head_size, block_size=block_size)

# Thực thi mô hình
output = sa(x)  # (1, 4, 8)
print("Input shape:", x.shape)
print("Output shape:", output.shape)
print("Output tensor:\n", output)