//Best-fit (bài 1) và Worst-fit (bài 2) được em comment vì không đủ số lượng file nộp trong Elearing 
#include <pthread.h>
#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

// // Bài 1: Best-fit
// void * fAllocation(void * param) {
//     int iSizeNew;
//     printf("Size of process: ");
//     scanf("%d", &iSizeNew);

//     int iFound = -1;
//     int iBestSize = -1;

//     // Tìm lỗ trống nhỏ nhất nhưng vẫn đủ chứa tiến trình
//     for (int i = 0; i < iHoleCount; i++) {
//         if (M[i].iPID == -1) { // lỗ trống
//             if (M[i].iSize < iSizeNew) continue; // quá nhỏ → bỏ qua
//             else if (iBestSize == -1 || iBestSize > M[i].iSize) {
//                 iFound = i;
//                 iBestSize = M[i].iSize;
//             }
//         }
//     }

//     // Nếu tìm thấy lỗ trống phù hợp
//     if (iFound != -1) {
//         // Nếu kích thước lỗ trống = kích thước tiến trình → cấp phát vừa khít
//         if (M[iFound].iSize == iSizeNew) {
//             M[iFound].iPID = iPIDcount++;
//             printf("New process allocated PID = %d from %d to %d\n",
//                    M[iFound].iPID, M[iFound].iBase,
//                    M[iFound].iBase + M[iFound].iSize - 1);
//         }
//         // Nếu lỗ trống lớn hơn → cắt ra phần vừa đủ
//         else {
//             iHoleCount++;
//             for (int j = iHoleCount; j > iFound + 1; j--) {
//                 M[j] = M[j - 1];
//             }

//             // tạo hole mới cho phần còn dư
//             M[iFound + 1].iPID = -1;
//             M[iFound + 1].iSize = M[iFound].iSize - iSizeNew;
//             M[iFound + 1].iBase = M[iFound].iBase + iSizeNew;

//             // cập nhật vùng được cấp phát
//             M[iFound].iPID = iPIDcount++;
//             M[iFound].iSize = iSizeNew;

//             printf("New process allocated PID = %d from %d to %d",
//                    M[iFound].iPID, M[iFound].iBase,
//                    M[iFound].iBase + M[iFound].iSize - 1);
//             printf("\nNew hole left over from %d to %d\n",
//                    M[iFound + 1].iBase,
//                    M[iFound + 1].iBase + M[iFound + 1].iSize - 1);
//         }
//     } else {
//         printf("Failure to allocate memory — no hole fits this process.\n");

//         int totalMemory = 0;
//         int totalHole = 0;
//         for (int i = 0; i < iHoleCount; i++) {
//             totalMemory += M[i].iSize;
//             if (M[i].iPID == -1)
//                 totalHole += M[i].iSize;
//         }
//         double fragmentationRatio = (double)totalHole / (double)totalMemory;
//         double possibleAlloc = fragmentationRatio * totalMemory;

//         if (possibleAlloc > iSizeNew) {
//             printf("Hint: If you compact memory now, allocation may succeed.\n");
//         }
//     }

//     pthread_exit(NULL);
// }

// ================================================================================

// // Bài 2: Worst-fit
// void * fAllocation(void * param) {
//     int iSizeNew;
//     printf("Size of process: ");
//     scanf("%d", &iSizeNew);

//     int iFound = -1;
//     int iBestSize = -1;

//     // Tìm lỗ trống lớn nhất trong tất cả lỗ trống đủ chứa tiến trình
//     for (int i = 0; i < iHoleCount; i++) {
//         if (M[i].iPID == -1) { // Nếu là lỗ trống
//             if (M[i].iSize < iSizeNew) continue; // Không đủ chỗ
//             else if (iBestSize < M[i].iSize) {   // Tìm lỗ lớn nhất
//                 iFound = i;
//                 iBestSize = M[i].iSize;
//             }
//         }
//     }

//     // Nếu tìm thấy lỗ trống phù hợp
//     if (iFound != -1) {
//         // Nếu lỗ trống vừa khít
//         if (M[iFound].iSize == iSizeNew) {
//             M[iFound].iPID = iPIDcount++;
//             printf("New process allocated PID = %d from %d to %d\n",
//                    M[iFound].iPID, M[iFound].iBase,
//                    M[iFound].iBase + M[iFound].iSize - 1);
//         } 
//         // Nếu lỗ trống lớn hơn → tách ra phần còn dư
//         else {
//             iHoleCount++;
//             for (int j = iHoleCount; j > iFound + 1; j--) {
//                 M[j] = M[j - 1];
//             }

//             // tạo hole mới cho phần dư
//             M[iFound + 1].iPID = -1;
//             M[iFound + 1].iSize = M[iFound].iSize - iSizeNew;
//             M[iFound + 1].iBase = M[iFound].iBase + iSizeNew;

//             // cập nhật vùng cấp phát
//             M[iFound].iPID = iPIDcount++;
//             M[iFound].iSize = iSizeNew;

//             printf("New process allocated PID = %d from %d to %d\n",
//                    M[iFound].iPID, M[iFound].iBase,
//                    M[iFound].iBase + M[iFound].iSize - 1);
//             printf("New hole left over from %d to %d\n",
//                    M[iFound + 1].iBase,
//                    M[iFound + 1].iBase + M[iFound + 1].iSize - 1);
//         }
//     } 
//     // Nếu không tìm thấy vùng phù hợp
//     else {
//         printf("Failure to allocate memory — no hole fits this process.\n");

//         int totalMemory = 0;
//         int totalHole = 0;
//         for (int i = 0; i < iHoleCount; i++) {
//             totalMemory += M[i].iSize;
//             if (M[i].iPID == -1)
//                 totalHole += M[i].iSize;
//         }

//         double fragmentationRatio = (double)totalHole / (double)totalMemory;
//         double possibleAlloc = fragmentationRatio * totalMemory;

//         if (possibleAlloc > iSizeNew) {
//             printf("Hint: If you compact memory now, allocation may succeed.\n");
//         }
//     }

//     pthread_exit(NULL);
// }



struct hole {
  int iPID; //-1 unused
  int iBase;
  int iSize;
  char sName[20];
};
struct hole M[100];
int iHoleCount = 0;
int iPIDcount = 1000;
pthread_t tid[5];

//First-fit
void * fAllocation(void * param) {
  int iSizeNew;
  printf("Size of process: ");
  scanf("%d", & iSizeNew);

  for (int i = 0; i < iHoleCount; i++) {
    if (M[i].iPID == -1) {
      if (M[i].iSize < iSizeNew) continue;
      if (M[i].iSize == iSizeNew) {
        // allocate to replace this hole, no new hole left.
        M[i].iPID = iPIDcount++;
        //M[i].iBase and   iSize no change
        printf("New process allocated PID = %d from %d to %d\n", M[i].iPID, M[i].iBase, M[i].iBase + M[i].iSize - 1);
        return 0;
      } 
      else if (M[i].iSize > iSizeNew) { // allocate to this hole, but left a new smaller hole 
        iHoleCount++;
        for (int j = iHoleCount; j > i + 1; j--) M[j] = M[j - 1]; //shift right all hole to make new hole.
        M[i + 1].iPID = -1;
        M[i + 1].iSize = M[i].iSize - iSizeNew;
        M[i + 1].iBase = M[i].iBase + iSizeNew;
        M[i].iPID = iPIDcount++;
        //M[i].iBase no change;
        M[i].iSize = iSizeNew;
        printf("New process allocated PID = %d from %d to %d", M[i].iPID, M[i].iBase, M[i].iBase + M[i].iSize - 1);
        printf("\nNew hole left over from %d to %d\n", M[i + 1].iBase, M[i + 1].iBase + M[i + 1].iSize - 1);
        return 0;
      }
    } // end of hole found
  } // end of for
  printf("Failure to allocate memory — no hole fits this process.\n");

  // Gợi ý xem có nên chống phân mảnh hay không
  int totalMemory = 0;
  int totalHole = 0;
  for (int i = 0; i < iHoleCount; i++) {
      totalMemory += M[i].iSize;
      if (M[i].iPID == -1)
          totalHole += M[i].iSize;
  }
  double fragmentationRatio = (double)totalHole / (double)totalMemory;
  double possibleAlloc = fragmentationRatio * totalMemory;

  if (possibleAlloc > iSizeNew) {
      printf("Hint: If you compact memory now, allocation may succeed.\n");
  }
}

// Yêu cầu 2
void * fTerminate(void * param) {
  int iTerminated;
  printf("Which PID terminate? ");
  scanf("%d", &iTerminated);

  for (int i = 0; i < iHoleCount; i++) {
    if (M[i].iPID == iTerminated) {
      // Đánh dấu vùng trống
      M[i].iPID = -1;
      printf("Process %d terminated. Memory [%d - %d] is now free.\n",
             iTerminated, M[i].iBase, M[i].iBase + M[i].iSize - 1);

      // --- Gộp với vùng trống phía TRƯỚC nếu có ---
      if (i > 0 && M[i - 1].iPID == -1) {
        M[i - 1].iSize += M[i].iSize;
        // Dịch trái tất cả phần tử sau i
        for (int j = i; j < iHoleCount - 1; j++) {
          M[j] = M[j + 1];
        }
        iHoleCount--;
        i--; // để xét lại vùng mới gộp ở vị trí i
      }

      // --- Gộp với vùng trống phía SAU nếu có ---
      if (i < iHoleCount - 1 && M[i + 1].iPID == -1) {
        M[i].iSize += M[i + 1].iSize;
        // Dịch trái tất cả phần tử sau i+1
        for (int j = i + 1; j < iHoleCount - 1; j++) {
          M[j] = M[j + 1];
        }
        iHoleCount--;
      }

      return 0;
    }
  }
  printf("Process %d cannot be found.\n", iTerminated);
  return 0;
}

//Yêu cầu 3 
void * fCompact(void * param) {

    int iHoleCollect = 0;   // số lượng hole gặp
    int iSizeCollect = 0;   // tổng kích thước hole
    int newIndex = 0;       // vị trí ghi tiếp theo của tiến trình
    int i; 

    for (i = 0; i < iHoleCount; i++) {
        if (M[i].iPID == -1) {
            // gặp hole → dồn kích thước
            iHoleCollect++;
            iSizeCollect += M[i].iSize;
        } else {
            // gặp tiến trình → dời về vị trí mới
            if (newIndex != i) {
                M[newIndex].iPID = M[i].iPID;
                M[newIndex].iSize = M[i].iSize;
                M[newIndex].iBase = (newIndex == 0)
                    ? 0
                    : M[newIndex - 1].iBase + M[newIndex - 1].iSize;
            }
            newIndex++;
        }
    }

    // Tạo 1 hole mới sau cùng
    if (iSizeCollect > 0) {
        M[newIndex].iPID = -1;
        M[newIndex].iSize = iSizeCollect;
        M[newIndex].iBase = (newIndex == 0)
            ? 0
            : M[newIndex - 1].iBase + M[newIndex - 1].iSize;

        iHoleCount = newIndex + 1;
    } else {
        // Không có hole, chỉ còn tiến trình
        iHoleCount = newIndex;
    }

    printf("Memory compaction complete. %d holes merged into one of size %d.\n",
           iHoleCollect, iSizeCollect);
    pthread_exit(NULL);
}

//Bài 3
void * fStatic(void * param) {
    printf("\nStatic of memory:\n");

    int totalMemory = 0;
    int totalHole = 0;

    // In chi tiết từng vùng và tính tổng
    for (int i = 0; i < iHoleCount; i++) {
        totalMemory += M[i].iSize;
        if (M[i].iPID == -1) {
            totalHole += M[i].iSize;
            printf("Address [%d : %d]: Unused\n",
                   M[i].iBase, M[i].iBase + M[i].iSize - 1);
        } else {
            printf("Address [%d : %d]: ProcessID %d\n",
                   M[i].iBase, M[i].iBase + M[i].iSize - 1, M[i].iPID);
        }
    }

    // Tính tỉ lệ phân mảnh
    double fragmentation = 0.0;
    if (totalMemory > 0)
        fragmentation = (double)totalHole / (double)totalMemory * 100.0;

    printf("----------------------------------------------------\n");
    printf("Total Memory: %d units\n", totalMemory);
    printf("Total Free (Holes): %d units\n", totalHole);
    printf("Fragmentation Ratio: %.2f%%\n", fragmentation);

    pthread_exit(NULL);
}

// Bài 4
void * fAllocationAuto(void * param) {
    int iSizeNew = *(int *)param; // lấy kích thước truyền vào

    for (int i = 0; i < iHoleCount; i++) {
        if (M[i].iPID == -1) {
            if (M[i].iSize < iSizeNew) continue;
            if (M[i].iSize == iSizeNew) {
                M[i].iPID = iPIDcount++;
                printf("Alloc PID %d (%d units)\n", M[i].iPID, M[i].iSize);
                return 0;
            } else if (M[i].iSize > iSizeNew) {
                iHoleCount++;
                for (int j = iHoleCount; j > i + 1; j--) M[j] = M[j - 1];
                M[i + 1].iPID = -1;
                M[i + 1].iSize = M[i].iSize - iSizeNew;
                M[i + 1].iBase = M[i].iBase + iSizeNew;
                M[i].iPID = iPIDcount++;
                M[i].iSize = iSizeNew;
                printf("Alloc PID %d (%d units)\n", M[i].iPID, iSizeNew);
                return 0;
            }
        }
    }
    printf("Fail alloc (%d units)\n", iSizeNew);
    return 0;
}

void * fTerminateAuto(void * param) {
    int pid = *(int *)param;
    for (int i = 0; i < iHoleCount; i++) {
        if (M[i].iPID == pid) {
            M[i].iPID = -1;
            printf("Free PID %d\n", pid);

            // Gộp hole liền kề
            if (i > 0 && M[i - 1].iPID == -1) {
                M[i - 1].iSize += M[i].iSize;
                for (int j = i; j < iHoleCount - 1; j++) M[j] = M[j + 1];
                iHoleCount--;
                i--;
            }
            if (i < iHoleCount - 1 && M[i + 1].iPID == -1) {
                M[i].iSize += M[i + 1].iSize;
                for (int j = i + 1; j < iHoleCount - 1; j++) M[j] = M[j + 1];
                iHoleCount--;
            }
            return 0;
        }
    }
    return 0;
}


void * Randomize(void * param) {
    srand(time(NULL));
    int total = 0;

    for (int round = 0; round < 10; round++) {
        printf("Round %d\n", round + 1);

        // Cấp phát 10 tiến trình ngẫu nhiên
        for (int i = 0; i < 10; i++) {
            int size = rand() % 100 + 20; // random từ 20 đến 120
            pthread_create(&tid[1], NULL, fAllocationAuto, &size);
            pthread_join(tid[1], NULL);
        }

        // Hủy 5 tiến trình ngẫu nhiên (trong số đã tạo)
        int pidToKill;
        for (int i = 0; i < 5; i++) {
            pidToKill = (rand() % (iPIDcount - 1000)) + 1000;
            pthread_create(&tid[2], NULL, fTerminateAuto, &pidToKill);
            pthread_join(tid[2], NULL);
        }
    }

    pthread_exit(NULL);
}

int main(int argc, char * argv[]) {
  int iOption; //Chon lua trong menu	
  M[iHoleCount].iSize = atoi(argv[1]); // truyền kích thước vào khi gọi chạy   
  M[iHoleCount].iPID = -1;
  M[iHoleCount].iBase = 0; // start of memory
  iHoleCount=1;
  while (true) {
    printf("Chon option:   1-Cap phat   2-Thu hoi   3-Gom cum   4-Thong ke  5-Thoat  6-Randomize\n");
    scanf("%d", & iOption);
    switch (iOption) {
    case 1:
      pthread_create( & tid[1], NULL, fAllocation, NULL);
      pthread_join(tid[1], NULL);
      break;
    case 2:
      pthread_create( & tid[2], NULL, fTerminate, NULL);
      pthread_join(tid[2], NULL);
      break;
    case 3:
      pthread_create( & tid[3], NULL, fCompact, NULL);
      pthread_join(tid[3], NULL);
      break;
    case 4:
      pthread_create( & tid[4], NULL, fStatic, NULL);
      pthread_join(tid[4], NULL);
      break;
    case 5:
      return 0;
    case 6:
      pthread_create(&tid[4], NULL, Randomize, NULL);
      pthread_join(tid[4], NULL);
      break;
    default:
      printf("Vui long chon 1 - 6.\n");
    }
  }
}
