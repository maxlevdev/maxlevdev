// 어셈블리 구현을 C 기준 구현과 비교하는 테스트
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>

typedef int64_t (*sum_fn)(const int32_t *, size_t);

static int64_t sum_i32_ref(const int32_t *values, size_t count) {
    int64_t sum = 0;
    for (size_t i = 0; i < count; ++i) sum += values[i];
    return sum;
}

#if defined(__x86_64__)
int64_t sum_i32_nasm(const int32_t *, size_t);
int64_t sum_i32_gas(const int32_t *, size_t);
static const sum_fn impls[] = {sum_i32_nasm, sum_i32_gas};
static const char *const names[] = {"nasm x86-64", "gas x86-64"};
#elif defined(__aarch64__)
int64_t sum_i32_a64(const int32_t *, size_t);
static const sum_fn impls[] = {sum_i32_a64};
static const char *const names[] = {"gas aarch64"};
#else
#error "x86-64 또는 AArch64에서 빌드하세요"
#endif

enum { N = 10000 };
static int32_t data[N];

int main(void) {
    // 고정 시드 LCG: 실행할 때마다 같은 입력
    uint32_t state = 12345u;
    for (size_t i = 0; i < N; ++i) {
        state = state * 1664525u + 1013904223u;
        data[i] = (int32_t)state;          // 음수와 양수가 섞임
    }
    data[0] = INT32_MIN;
    data[1] = INT32_MAX;

    const size_t sizes[] = {0, 1, 2, 3, 7, 64, 1000, N};
    int failures = 0;
    for (size_t f = 0; f < sizeof impls / sizeof impls[0]; ++f) {
        const int before = failures;
        for (size_t s = 0; s < sizeof sizes / sizeof sizes[0]; ++s) {
            int64_t want = sum_i32_ref(data, sizes[s]);
            int64_t got = impls[f](data, sizes[s]);
            if (got != want) {
                printf("FAIL %s n=%zu: got %lld, want %lld\n", names[f], sizes[s],
                       (long long)got, (long long)want);
                ++failures;
            }
        }
        printf("%s: %s\n", names[f], failures != before ? "mismatch" : "ok");
    }
    return failures != 0;
}
