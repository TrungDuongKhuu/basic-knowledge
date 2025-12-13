import random
import numpy as np
import math
import pandas as pd
import matplotlib.pyplot as plt
#Ex 1
coin1 = np.random.choice([1,2,3,4,5,6], 10000)
coin2 = np.random.choice([1,2,3,4,5,6], 10000)
# (a) Save the results of flipping dices into the 
# variable x (list type).
print("Ex 1a: ")
x = np.ndarray.tolist(coin1+coin2)
print(x)

# (b) Find the values of random variable X 
# and save to variable X.
print("Ex 1b: ")
X = set(x)
print(X)

# (c) Calculate the probability distribution 
# function of the random variable X and store it 
# in variable P (list type).
print("Ex 1c: ")
P = [x.count(i)/len(x) for i in X]
print(P)
# (d) Calculate the characteristic parameters 
# of random variable X including: expectation, 
# variance, standard deviation.
print("Ex 1d: ")
# -- Expectation - Ky vong
print("Expectation: ")
EX = 0
for i in X:
    EX = EX + (i*P[i-2])
print(EX)
# -- Variance - Phuong sai 
print("Variance: ")
VarX = 0
for i in X:
    VarX = VarX + (i-EX)*(i-EX)*P[i-2]
print(VarX)
# -- Standard deviation - Do lech chuan
print("Standard deviation: ")
SD = math.sqrt(VarX)
print(SD)

#Ex 2
print("Ex 2: ")
data = pd.read_csv("company-sales_data.csv", delimiter=',')
data_df = pd.DataFrame(data)

plt.plot(data_df['toothpaste'], linestyle = '-')
plt.plot(data_df['shampoo'], linestyle = '-')
plt.plot(data_df['facecream'], linestyle = '-')
plt.legend(['toothpaste','shampoo','facecream'],
           framealpha=1,
           ncol = 1,
           borderpad = 1,
           title= 'Sản phẩm bán')
plt.ylabel('Số lượng bán')
plt.xlabel('Tháng trong năm')
plt.title('Biểu đồ đường thống kê sản lượng bán sản phẩm của công ty')
plt.show()

#Ex 3
def printFrequency(strr):
    M = {}
    word = ""
    for i in range(len(strr)):
        if (strr[i] == ' ' or strr[i] =='.' or strr[i] ==',' or strr[i] ==';' or strr[i] ==':' or strr[i] =='!'):
            if (word not in M):
                M[word] = 1
                word = ""
            else:
                M[word] += 1
                word = ""
        else:
            word += strr[i]
    if (word not in M):
        M[word] = 1
    else:
        M[word] += 1
    for it in M:
        print(it, "-", M[it])

    # Create a histogram
    words = list(M.keys())
    frequencies = list(M.values())
    plt.bar(words, frequencies)
    plt.xlabel('Words')
    plt.ylabel('Frequency')
    plt.title('Word Frequency Histogram')
    plt.xticks(rotation=90)  
    plt.xticks(fontsize=5)
    plt.tight_layout()  
    plt.show()

strr = "Trong cuộc sống, mỗi người trong chúng ta ai cũng cần một lời cổ vũ động viên. Có thể cổ vũ động viên trong công việc, học tập,... nhưng những lời cổ vũ động viên làm cho chúng ta thấy mình được quan tâm, chia sẽ và yêu thương. Cho nên trong cuộc sống chúng ta hãy giành thật nhiều những lời động viên, khích lệ cho người thân, bạn bè và mọi người xung quanh. Trước tiên chúng ta cần hiểu cổ vũ động viên là gì? Là một hình thức, có thể bằng lời nói hay một hành động cụ thể nào đó giúp chúng ta cảm thấy thoải mái, phấn chấn và vui vẻ hơn. Cổ vũ động viên giúp chúng ta có thêm động lực và quyết tâm hơn trong công việc mà mình sắp làm. Vậy vì sao cổ vũ động viên lại có ý nghĩa và rất cần thiết trong cuộc sống? Vì lời cổ vũ động viên có thể làm một người gặp bế tắc trong mọi việc sẽ giúp họ có thể tìm ra được hướng giải quyết tốt hoặc khi chúng ta cảm thấy bế tắc trong cuộc sống thì có thể bố mẹ sẽ cho chúng ta những lời động viên, khích lệ làm cho chúng ta thấy cảm giác bế tắc đó không còn nữa và thay vào đó chúng ta sẽ sống tích cực, vui vẻ lạc quan hơn trong cuộc sống. Chúng ta có thể thấy các cầu thủ bóng đá ngoài kĩ năng của họ, họ còn nhận được những lời động viên, khích lệ từ các cổ động viên, bố mẹ, người thân giúp họ trở nên mạnh mẽ đương đầu với những khó khăn, thử thách đang ở phía trước. Và sau đó họ mang lại cho chúng ta cảm giác sung sướng, xúc động trước những bàn thắng đầy thuyết phục của họ, mang lại niềm tự hào dân tộc cho những người con Việt Nam. Chúng ta có thể thấy những lời nói động viên không cần phải quá hoa mỹ, phô trương chỉ cần những lời nói ở tận sâu đáy lòng chúng ta cũng giúp họ trở nên kiên cường, mạnh mẽ. Cho nên vì thế những lời cổ vũ động viên mang lợi lại rất nhiều lợi ích về mặt tinh thần và nó cũng là truyền thống quý báu tốt đẹp của dân tộc, được gìn giữ và phát huy từ bao đời nay. Nhưng thật đáng buồn vì còn có những con người vẫn còn những lối cư xử chưa tốt hoặc chưa đúng đắn, có thể thấy ngoài những cổ động viên khích lệ kể cả khi đội bóng thua thì họ vẫn giành những lời động viên tốt đẹp, còn có những người chê bai hoặc cảm thấy đội nhà dỡ tệ thì đó là những người không tốt. Cần loại bỏ những đức tính xấu này ra khỏi xã hội. Là học sinh chúng ta cần phải tập một đức tính tốt, luôn thông cảm, chia sẽ với mọi người xung quanh và hãy luôn luôn giành những lời động viên tốt đẹp nhất cho những người xung quanh mình."
printFrequency(strr)
