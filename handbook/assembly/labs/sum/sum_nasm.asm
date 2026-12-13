; int64_t sum_i32_nasm(const int32_t *values, size_t count)
; System V AMD64: RDI = values, RSI = count, return = RAX
bits 64
default rel

section .text
global sum_i32_nasm

sum_i32_nasm:
    xor     eax, eax            ; RAX = 0 (32비트 쓰기는 상위 32비트를 0으로)
    test    rsi, rsi
    jz      .done               ; count == 0
.loop:
    movsxd  rdx, dword [rdi]    ; int32를 int64로 부호 확장
    add     rax, rdx
    add     rdi, 4              ; 다음 원소
    dec     rsi
    jnz     .loop
.done:
    ret

section .note.GNU-stack noalloc noexec nowrite progbits
