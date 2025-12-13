# def Matching(image, ref):
#     Hist_image = Hist(image)
#     Hist_ref = Hist(ref)
#     s = image.shape
#     result = np.zeros(shape= (s[0],s[1]))
#     for i in range (s[0]):
#         for j in range (s[1]):
#             k = image[i,j]
#             for l in range(256):
#                 if Hist_ref[l,0] == 0:
#                     continue
#                 else: 
#                     if np.where(Hist_image == Hist_ref[l,0])[0].shape[0] > 1:
#                         result[i,j] = np.where(Hist_image == Hist_ref[l,0])[0][0]
#                     else: 
#                         result[i,j] = np.where(Hist_image == Hist_ref[l,0])[0]
#     return result