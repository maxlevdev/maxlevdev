<div align="center">

<h1>MAXLEVDEV</h1>

<h3>SYSTEMS PROGRAMMING · C / C++ · ASSEMBLY</h3>

<p><strong>I build things from the bottom up, then check whether they actually work.</strong></p>

<p>
  <a href="https://github.com/maxlevdev/UKern">UKern</a> ·
  <a href="https://github.com/maxlevdev/memoriation">memoriation</a> ·
  <a href="https://github.com/maxlevdev/ACC">ACC</a> ·
  <a href="https://maxlevdev.github.io/maxlevdev/">Portfolio</a> ·
  <a href="https://maxlevdev.github.io/maxlevdev/handbook/">C++ Handbook</a> ·
  <a href="https://maxlevdev.github.io/maxlevdev/handbook/assembly/">Assembly Handbook</a>
</p>

</div>

<p align="center">
  <img src="res/banner.jpg" alt="A dark underground server room" width="100%">
</p>

## About

Student developer focused on **low-level software**: C and C++ close to the hardware,
x86-64 and AArch64 assembly, and the build tools around them.
I keep what is built separate from what is planned, and check results with tests.

<details>
  <summary><strong>한국어 소개</strong></summary>
  <br>
  컴퓨터가 실제로 어떻게 동작하는지 바닥부터 직접 만들어 보며 배우는 학생 개발자입니다.
  C/C++와 어셈블리, 그리고 그것을 빌드하는 도구를 다룹니다.
  구현한 것과 아직 계획인 것을 구분하고, 결과는 테스트로 확인합니다.
</details>

## Featured

### 🧬 [UKern](https://github.com/maxlevdev/UKern) — x86-64 microkernel from scratch

A research microkernel that boots through Multiboot2 into long mode and runs a Ring 3 ELF64 program with **no libc and no dependencies**.

- Four-level paging with private per-process address spaces, W^X/NX, guarded kernel stacks and CR3-aware preemptive scheduling
- Typed capabilities with generation handles, rights attenuation and lineage revocation; synchronous IPC through a `0xF0` syscall gate
- ACPI/MADT discovery, xAPIC/x2APIC and IOAPIC with a PIC/PIT fallback; bounded ELF64 loader and read-only CPIO initramfs as a boot module
- Self-tests boot in QEMU under xAPIC, x2APIC and legacy PIC profiles; known limits are listed in the README

`C` `x86-64 Assembly` `QEMU`

### 🗄️ [memoriation](https://github.com/maxlevdev/memoriation) — in-memory data server in C++20

A RESP2-compatible key-value server (a useful subset of Redis commands) with **interchangeable epoll and io_uring backends** and no third-party dependencies.

- Strings, keys with expiry, lists, hashes and sorted sets (skip list with spans for O(log n) rank)
- Single-threaded ownership model with a bounded per-client command quantum, a fair deferred-input queue and output backpressure
- Crash-safe snapshots: CRC-32, `fsync`, atomic rename and a forked copy-on-write `BGSAVE`
- Unit and socket-level integration tests on GCC and Clang in CI, plus AddressSanitizer and UBSan

`C++20` `epoll` `io_uring`

### 🔧 [ACC](https://github.com/maxlevdev/ACC) — AI-assisted C/C++ build system

A GCC/G++-compatible driver (`acc`, `a++`) that can diagnose a failing build, propose a bounded patch, and **prove it by rebuilding and re-running the tests**.

- Detects and drives **CMake, Ninja, Make, Meson and Bazel**; reads `compile_commands.json` for context
- Safety first: AI is opt-in, patches are limited to files the model was shown, symlinks and path traversal are rejected, every change is backed up and can be rolled back
- Compilers and builds are launched as argv vectors, never through a shell
- Unit tests plus offline mock-provider integration tests, with a GitHub Pages docs site

`C++20` `CMake` `libcurl`

### 📚 C++ & Assembly Handbooks

References I keep extending, where **every marked example is compiled, assembled or run in CI**.

- [**C++ Handbook**](https://maxlevdev.github.io/maxlevdev/handbook/): 20 chapters, from containers, iterators, Ranges and invalidation rules to templates and Concepts, `constexpr`, `expected`/`variant`/`span`, `std::format`, CMake and sanitizers
- [**Assembly Handbook**](https://maxlevdev.github.io/maxlevdev/handbook/assembly/): NASM and GNU as for x86-64 and AArch64, ABI, ELF, memory ordering, SIMD and performance analysis
- [**Lab: one function, three assemblers**](https://maxlevdev.github.io/maxlevdev/handbook/assembly/labs.html): the same function in NASM, GNU as and AArch64, tested against a C reference on x86-64 and under qemu-aarch64

## Exploring

| Area | Topics |
|---|---|
| **Systems Programming** | C/C++, memory, data structures, execution models |
| **Concurrency** | threads, atomics, synchronization, scheduling |
| **Networking & I/O** | TCP/IP, sockets, event-driven I/O |
| **Numerical Modeling** | differential equations, numerical methods |

These are areas of ongoing study, not a claim of mastery.

## Tools

<p>
  <img alt="C" src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white">
  <img alt="C++" src="https://img.shields.io/badge/C++20-00599C?style=flat-square&logo=cplusplus&logoColor=white">
  <img alt="Assembly" src="https://img.shields.io/badge/Assembly-x86--64_·_AArch64-555555?style=flat-square">
  <img alt="CMake" src="https://img.shields.io/badge/CMake-064F8C?style=flat-square&logo=cmake&logoColor=white">
  <img alt="Linux" src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black">
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white">
</p>

---

<p align="center"><strong>Build from first principles. Verify every important claim.</strong></p>
