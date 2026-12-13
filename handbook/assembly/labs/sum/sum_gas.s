# int64_t sum_i32_gas(const int32_t *values, size_t count)
# System V AMD64: %rdi = values, %rsi = count, return = %rax
    .text
    .globl  sum_i32_gas
    .type   sum_i32_gas, @function
sum_i32_gas:
    xorl    %eax, %eax          # %rax = 0
    testq   %rsi, %rsi
    jz      .Ldone
.Lloop:
    movslq  (%rdi), %rdx        # int32 -> int64 부호 확장 (NASM의 movsxd)
    addq    %rdx, %rax
    addq    $4, %rdi
    decq    %rsi
    jnz     .Lloop
.Ldone:
    ret
    .size   sum_i32_gas, .-sum_i32_gas

    .section .note.GNU-stack,"",@progbits
