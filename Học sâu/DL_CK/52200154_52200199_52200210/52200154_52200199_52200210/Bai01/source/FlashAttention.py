import torch
import math

class FlashAttention(torch.nn.Module):
    def __init__(self, block_size=2):
        super(FlashAttention, self).__init__()
        self.block_size = block_size
        self.intermediate = {}  # Lưu giá trị trung gian cho recomputation

    def forward(self, Q, K, V):
        """
        Lan truyền xuôi của Flash Attention với tiling.
        Lưu m(x), l(x) để sử dụng trong recomputation.
        Args:
            Q: Query matrix (N, d)
            K: Key matrix (N, d)
            V: Value matrix (N, d)
        Returns:
            O: Attention output (N, d)
        """
        N, d = Q.shape
        O = torch.zeros_like(Q)
        block_size = self.block_size

        # Lưu giá trị trung gian cho recomputation
        self.intermediate['m'] = []
        self.intermediate['l'] = []
        self.intermediate['Q'] = Q
        self.intermediate['K'] = K
        self.intermediate['V'] = V

        # Tiling
        for i in range(0, N, block_size):
            K_block = K[i:i+block_size, :]
            V_block = V[i:i+block_size, :]
            for j in range(0, N, block_size):
                Q_block = Q[j:j+block_size, :]

                # Tính S = QK^T / sqrt(d)
                S_block = torch.matmul(Q_block, K_block.transpose(-2, -1)) / math.sqrt(d)

                # Tính softmax với m(x) và l(x)
                m_block = torch.max(S_block, dim=-1, keepdim=True)[0]
                exp_S = torch.exp(S_block - m_block)
                l_block = torch.sum(exp_S, dim=-1, keepdim=True)
                P_block = exp_S / l_block

                # Lưu m(x), l(x) cho recomputation
                self.intermediate['m'].append(m_block.detach())
                self.intermediate['l'].append(l_block.detach())

                # Tính output
                O_block = torch.matmul(P_block, V_block)
                O[j:j+block_size, :] += O_block

                # In ma trận S và P cho khối đầu tiên
                if i == 0 and j == 0:
                    print("Ma trận S (Q_block * K_block^T / sqrt(d)) cho khối đầu tiên:")
                    print(S_block)
                    print("Ma trận P (Softmax của S) cho khối đầu tiên:")
                    print(P_block)

        return O

    def backward(self, grad_output):
        """
        Lan truyền ngược với recomputation.
        Tái tính S và P từ Q, K, V, m, l thay vì lưu trữ.
        Args:
            grad_output: Gradient của output (N, d)
        Returns:
            grad_Q, grad_K, grad_V: Gradient của Q, K, V
        """
        N, d = grad_output.shape
        block_size = self.block_size
        Q, K, V = self.intermediate['Q'], self.intermediate['K'], self.intermediate['V']

        grad_Q = torch.zeros_like(Q)
        grad_K = torch.zeros_like(K)
        grad_V = torch.zeros_like(V)

        idx = 0  # Chỉ số cho m, l
        for i in range(0, N, block_size):
            K_block = K[i:i+block_size, :]
            V_block = V[i:i+block_size, :]
            for j in range(0, N, block_size):
                Q_block = Q[j:j+block_size, :]
                grad_O_block = grad_output[j:j+block_size, :]

                # Recomputation: Tái tính S và P
                S_block = torch.matmul(Q_block, K_block.transpose(-2, -1)) / math.sqrt(d)
                m_block = self.intermediate['m'][idx]
                exp_S = torch.exp(S_block - m_block)
                l_block = self.intermediate['l'][idx]
                P_block = exp_S / l_block

                # Tính gradient cho V
                grad_V_block = torch.matmul(P_block.transpose(-2, -1), grad_O_block)
                grad_V[i:i+block_size, :] += grad_V_block

                # Tính gradient cho P
                grad_P_block = torch.matmul(grad_O_block, V_block.transpose(-2, -1))

                # Tính gradient cho S
                grad_S_block = P_block * (grad_P_block - torch.sum(grad_P_block * P_block, dim=-1, keepdim=True))

                # Tính gradient cho Q và K
                grad_Q_block = torch.matmul(grad_S_block, K_block) / math.sqrt(d)
                grad_K_block = torch.matmul(grad_S_block.transpose(-2, -1), Q_block) / math.sqrt(d)

                grad_Q[j:j+block_size, :] += grad_Q_block
                grad_K[i:i+block_size, :] += grad_K_block

                idx += 1

        return grad_Q, grad_K, grad_V

def main():
    # Ví dụ
    N = 4  # Độ dài chuỗi
    d = 2  # Kích thước vector
    torch.manual_seed(0)  # Để tái tạo kết quả

    # Tạo ma trận Q, K, V giả lập
    Q = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [0.5, 0.5]], dtype=torch.float32, requires_grad=True)
    K = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [0.5, 0.5]], dtype=torch.float32, requires_grad=True)
    V = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [0.5, 0.5]], dtype=torch.float32, requires_grad=True)

    print("Ma trận Query (Q):")
    print(Q)
    print("Ma trận Key (K):")
    print(K)
    print("Ma trận Value (V):")
    print(V)

    flash_attention = FlashAttention(block_size=2)

    # Lan truyền xuôi
    output = flash_attention.forward(Q, K, V)
    print("Ma trận đầu ra (O) của Flash Attention:")
    print(output)

    # Giả lập gradient từ output
    grad_output = torch.ones_like(output)

    # Lan truyền ngược với recomputation
    grad_Q, grad_K, grad_V = flash_attention.backward(grad_output)
    print("Gradient của Q:")
    print(grad_Q)
    print("Gradient của K:")
    print(grad_K)
    print("Gradient của V:")
    print(grad_V)

if __name__ == "__main__":
    main()