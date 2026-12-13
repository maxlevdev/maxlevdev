# x86-64 Linux:  make test
# AArch64 교차:  make test-a64   (aarch64-linux-gnu-gcc, qemu-aarch64 필요)
CC      ?= gcc
CFLAGS  ?= -std=c11 -O2 -Wall -Wextra -g
A64_CC  ?= aarch64-linux-gnu-gcc
QEMU    ?= qemu-aarch64

test: sum_x86
	./sum_x86

sum_x86: test.c sum_nasm.o sum_gas.o
	$(CC) $(CFLAGS) -o $@ $^

sum_nasm.o: sum_nasm.asm
	nasm -f elf64 -g -F dwarf $< -o $@

sum_gas.o: sum_gas.s
	as --64 -g $< -o $@

test-a64: sum_a64
	$(QEMU) -L /usr/aarch64-linux-gnu ./sum_a64

sum_a64: test.c sum_a64.s
	$(A64_CC) $(CFLAGS) -o $@ $^

clean:
	rm -f *.o sum_x86 sum_a64

.PHONY: test test-a64 clean
