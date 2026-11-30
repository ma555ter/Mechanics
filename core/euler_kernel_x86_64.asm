; EULER-KERNEL v2.0 — x86-64 NASM (Linux ABI)
; Build: nasm -f elf64 euler_kernel_x86_64.asm -o euler_kernel.o && ld euler_kernel.o -o euler_kernel

section .data
    OMEGA_FLAG      equ 0x8000000000000000
    LIMIT_Z7        equ 7
    NODE_K21        equ 21
    PERIOD_K24      equ 24
    GROUP_G168      equ 168
    MACRO_M504      equ 504

    FLAG_K21        equ 1 << 0
    FLAG_K24        equ 1 << 1
    FLAG_G168       equ 1 << 2
    FLAG_M504       equ 1 << 3

    msg_step        db "Step: ", 0
    msg_scale       db " | n=", 0
    msg_fib         db " | F_n=", 0
    msg_omega       db " [OMEGA -> T-SHIFT]", 0
    msg_res21       db " [RES: k_21]", 0
    msg_macro504    db " [MACRO: M_504]", 0
    newline         db 10, 0

section .bss
    align 64
    kernel_state:
        .j_phase    resq 1
        .n_scale    resq 1
        .f_prev     resq 1
        .f_curr     resq 1
        .total_acts resq 1
        .omega_reg  resq 1
        .res_flags  resq 1
        .reserved   resq 1

    num_buf         resb 32

section .text
    global _start

_start:
    mov qword [kernel_state.j_phase], 0
    mov qword [kernel_state.n_scale], 1
    mov qword [kernel_state.f_prev], 0
    mov qword [kernel_state.f_curr], 1
    mov qword [kernel_state.total_acts], 0
    mov qword [kernel_state.omega_reg], 0
    mov qword [kernel_state.res_flags], 0

    mov r15, MACRO_M504

.evolution_loop:
    call kernel_tick
    dec r15
    jnz .evolution_loop

    mov rax, 60
    xor rdi, rdi
    syscall

kernel_tick:
    push rbx
    push rcx
    push rdx

    mov qword [kernel_state.res_flags], 0
    inc qword [kernel_state.total_acts]

    mov rax, [kernel_state.j_phase]
    cmp rax, LIMIT_Z7
    je .hit_omega

    inc rax
    mov [kernel_state.j_phase], rax
    jmp .check_resonances

.hit_omega:
    mov rbx, OMEGA_FLAG
    mov [kernel_state.omega_reg], rbx

    mov rdi, [kernel_state.omega_reg]
    mov rsi, [kernel_state.f_curr]
    call wheel_add

    mov qword [kernel_state.j_phase], 0

    mov rax, [kernel_state.f_prev]
    mov rbx, [kernel_state.f_curr]
    mov rcx, rbx
    add rbx, rax
    mov [kernel_state.f_prev], rcx
    mov [kernel_state.f_curr], rbx

    inc qword [kernel_state.n_scale]

    cmp qword [kernel_state.n_scale], 10
    jg .skip_print_omega
    call print_state_omega
.skip_print_omega:
    mov qword [kernel_state.omega_reg], 0

.check_resonances:
    mov rax, [kernel_state.f_curr]
    xor rdx, rdx
    mov rcx, NODE_K21
    div rcx
    test rdx, rdx
    jnz .check_k24
    or qword [kernel_state.res_flags], FLAG_K21

.check_k24:
    mov rax, [kernel_state.total_acts]
    xor rdx, rdx
    mov rcx, PERIOD_K24
    div rcx
    test rdx, rdx
    jnz .check_g168
    or qword [kernel_state.res_flags], FLAG_K24

.check_g168:
    mov rax, [kernel_state.total_acts]
    xor rdx, rdx
    mov rcx, GROUP_G168
    div rcx
    test rdx, rdx
    jnz .check_m504
    or qword [kernel_state.res_flags], FLAG_G168

.check_m504:
    mov rax, [kernel_state.total_acts]
    xor rdx, rdx
    mov rcx, MACRO_M504
    div rcx
    test rdx, rdx
    jnz .tick_done
    or qword [kernel_state.res_flags], FLAG_M504
    call print_macro_504

.tick_done:
    pop rdx
    pop rcx
    pop rbx
    ret

wheel_add:
    mov rax, rdi
    or rax, rsi
    test rax, OMEGA_FLAG
    jnz .return_omega
    mov rax, rdi
    add rax, rsi
    ret
.return_omega:
    mov rax, OMEGA_FLAG
    ret

print_state_omega:
    mov rsi, msg_step
    call print_str
    mov rax, [kernel_state.total_acts]
    call print_uint
    mov rsi, msg_scale
    call print_str
    mov rax, [kernel_state.n_scale]
    call print_uint
    mov rsi, msg_fib
    call print_str
    mov rax, [kernel_state.f_curr]
    call print_uint
    mov rsi, msg_omega
    call print_str

    mov rax, [kernel_state.f_curr]
    xor rdx, rdx
    mov rcx, NODE_K21
    div rcx
    test rdx, rdx
    jnz .end_line
    mov rsi, msg_res21
    call print_str
.end_line:
    mov rsi, newline
    call print_str
    ret

print_macro_504:
    mov rsi, msg_step
    call print_str
    mov rax, [kernel_state.total_acts]
    call print_uint
    mov rsi, msg_macro504
    call print_str
    mov rsi, newline
    call print_str
    ret

print_str:
    push rax
    push rdi
    push rdx
    xor rdx, rdx
.len_loop:
    cmp byte [rsi + rdx], 0
    je .do_write
    inc rdx
    jmp .len_loop
.do_write:
    mov rax, 1
    mov rdi, 1
    syscall
    pop rdx
    pop rdi
    pop rax
    ret

print_uint:
    push rbx
    push rcx
    push rdx
    push rsi
    mov rbx, 10
    lea rsi, [num_buf + 31]
    mov byte [rsi], 0
.conv_loop:
    xor rdx, rdx
    div rbx
    add dl, '0'
    dec rsi
    mov [rsi], dl
    test rax, rax
    jnz .conv_loop
    call print_str
    pop rsi
    pop rdx
    pop rcx
    pop rbx
    ret
