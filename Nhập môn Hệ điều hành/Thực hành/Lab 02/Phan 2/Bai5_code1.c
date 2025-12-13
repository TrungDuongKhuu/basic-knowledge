#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

// Hàm xóa dấu câu ở đầu/cuối từ
void trim_punct(char *word) {
    // Xóa ký tự không phải chữ/số ở đầu
    while (*word && !isalnum((unsigned char)*word)) {
        memmove(word, word + 1, strlen(word));
    }

    // Xóa ký tự không phải chữ/số ở cuối
    int len = strlen(word);
    while (len > 0 && !isalnum((unsigned char)word[len - 1])) {
        word[len - 1] = '\0';
        len--;
    }
}

// Hàm đổi chuỗi về chữ thường
void to_lower(char *s) {
    for (; *s; s++) {
        *s = tolower((unsigned char)*s);
    }
}

int main(int argc, char *argv[]) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <keyword> <filename>\n", argv[0]);
        return 1;
    }

    char keyword[1024];
    strncpy(keyword, argv[1], sizeof(keyword));
    keyword[sizeof(keyword)-1] = '\0';
    to_lower(keyword);

    char *filename = argv[2];

    FILE *fp = fopen(filename, "r");
    if (fp == NULL) {
        fprintf(stderr, "Error: cannot open file '%s'\n", filename);
        return 1;
    }

    int count = 0;
    char buffer[1024];

    while (fscanf(fp, "%1023s", buffer) == 1) {
        trim_punct(buffer);
        to_lower(buffer);
        if (strcmp(buffer, keyword) == 0) {
            count++;
        }
    }

    fclose(fp);

    printf("Tu khoa \"%s\" xuat hien %d lan.\n", keyword, count);
    return 0;
}
