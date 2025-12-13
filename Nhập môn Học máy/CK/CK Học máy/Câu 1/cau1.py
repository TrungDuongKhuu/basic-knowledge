from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import numpy as np

# hàm tính sigmoid
def sigmoid(x):
    x = np.clip(x, -500, 500)  
    return 1 / (1 + np.exp(-x))

# hàm tính chi phí 
def cost_f(X, y, theta):
    n = len(y)
    h = sigmoid(X.dot(theta))
    h = np.clip(h, 1e-10, 1 - 1e-10)  
    return -(1/n) * np.sum(y * np.log(h) + (1-y) * np.log(1-h))

# hàm tính đạo hàm 
def gradient(X, y, theta):
    m = len(y)
    h = sigmoid(X.dot(theta))
    return (1 / m) * X.T.dot(h - y)

# Hàm batch graduent descent 
def batch_gradient_descent(X, y, learning_rate, epochs, theta):
    cost = []
    for _ in range(epochs):
        g = gradient(X, y, theta)
        theta = theta - learning_rate*g
        cost.append(cost_f(X, y, theta))
    return cost

# hàm stochastic gradient descent 
def stochastic_gradient_descent(X, y, theta, learning_rate, epochs):
    m = len(y)
    cost = []
    for _ in range(epochs):
        for i in range(m):
            xi = X[i:i+1]
            yi = y[i:i+1]
            g = gradient(xi, yi, theta)
            theta = theta - learning_rate*g
        cost.append(cost_f(X, y, theta))
    return cost

# hàm mini-batch gradient descent 
def mini_batch_gradient_descent(X, y, theta, learning_rate, epochs, batch_size):
    m = len(y)
    cost = []
    for _ in range(epochs):
        random_i = np.random.permutation(m) 
        X_mixed = X[random_i]
        y_mixed = y[random_i]
        for i in range(0, m, batch_size):
            X_batch = X_mixed[i:i+batch_size]
            y_batch = y_mixed[i:i+batch_size]
            g = gradient(X_batch, y_batch, theta)
            theta = theta - learning_rate * g
        cost.append(cost_f(X, y, theta)) 
    return cost

# hàm momentumm
def momentum(X, y, learning_rate, epochs, theta, v, gamma):
    cost = []
    for _ in range(epochs):
        g = gradient(X, y, theta)
        v = gamma * v + learning_rate * g
        theta = theta - v
        cost.append(cost_f(X, y, theta))
    return cost

# hàm adagrad 
def adagrad(X, y, learning_rate, epochs, theta):
    cost = []
    G = np.zeros_like(theta)
    for _ in range(epochs):
        grad = gradient(X, y, theta)
        G += grad**2
        theta = theta - (learning_rate * grad) / (np.sqrt(G + 1e-8))
        cost.append(cost_f(X, y, theta))
    return cost

# hàm rmsprop
def rmsprop(X, y, learning_rate, epochs, theta, beta, v):
    cost = []
    for _ in range(epochs):
        g = gradient(X, y, theta)
        v = beta * v + (1 - beta) * (g ** 2)
        theta = theta - (learning_rate * g) / (np.sqrt(v + 1e-8))
        cost.append(cost_f(X, y, theta))
    return cost

# hàm adam
def adam(X, y, learning_rate, epochs, beta1, beta2, theta, m, v):
    cost = []
    epsilon = 1e-8 
    for t in range(1, epochs + 1):
        g = gradient(X, y, theta)
        m = beta1 * m + (1 - beta1) * g
        v = beta2 * v + (1 - beta2) * (g ** 2)
        m_hat = m / (1 - beta1 ** t)  
        v_hat = v / (1 - beta2 ** t)  
        theta = theta - learning_rate * m_hat / (np.sqrt(v_hat) + epsilon)
        cost.append(cost_f(X, y, theta))
    return cost


# Tải dữ liệu Boston Housing
boston = datasets.load_boston()
X = boston.data
y = boston.target

# Chuẩn hóa dữ liệu
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Thêm cột bias (1s) vào đầu
X = np.c_[np.ones((X.shape[0], 1)), X]

# Chia dữ liệu thành train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Tiền xử lý lại các hàm (cost function, gradient, etc.) từ code ban đầu

# Hàm dùng cho các bộ dữ liệu khác nhau
def run_optimizer(X_train, y_train, learning_rate, epochs, theta, optimizer):
    if optimizer == 'BGD':
        return batch_gradient_descent(X_train, y_train, learning_rate, epochs, theta)
    elif optimizer == 'SGD':
        return stochastic_gradient_descent(X_train, y_train, theta, learning_rate, epochs)
    elif optimizer == 'MBGD':
        return mini_batch_gradient_descent(X_train, y_train, theta, learning_rate, epochs, batch_size=32)
    elif optimizer == 'Momentum':
        return momentum(X_train, y_train, learning_rate, epochs, theta, v=np.zeros_like(theta), gamma=0.9)
    elif optimizer == 'Adagrad':
        return adagrad(X_train, y_train, learning_rate, epochs, theta)
    elif optimizer == 'RMSProp':
        return rmsprop(X_train, y_train, learning_rate, epochs, theta, beta=0.9, v=np.zeros_like(theta))
    elif optimizer == 'Adam':
        return adam(X_train, y_train, learning_rate, epochs, beta1=0.9, beta2=0.9999, theta=0, m=np.zeros_like(theta), v=np.zeros_like(theta))

# Ví dụ chạy với bộ dữ liệu Boston Housing
run_optimizer(X_train, y_train, learning_rate=0.01, epochs=1000, theta=np.zeros((X_train.shape[1], 1)), optimizer='Adam')
