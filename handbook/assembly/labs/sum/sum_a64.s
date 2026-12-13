// int64_t sum_i32_a64(const int32_t *values, size_t count)
// AAPCS64: x0 = values, x1 = count, return = x0
    .text
    .global sum_i32_a64
    .type   sum_i32_a64, %function
sum_i32_a64:
    mov     x2, xzr             // sum = 0
    cbz     x1, 2f              // count == 0
1:
    ldrsw   x3, [x0], #4        // int32 로드 + 부호 확장, x0 += 4
    add     x2, x2, x3
    subs    x1, x1, #1
    b.ne    1b
2:
    mov     x0, x2
    ret
    .size   sum_i32_a64, .-sum_i32_a64

    .section .note.GNU-stack,"",%progbits
