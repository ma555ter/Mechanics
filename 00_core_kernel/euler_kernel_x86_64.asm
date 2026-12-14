default rel
section .text
    global euler_m504_step
    global euler_get_subcycles

euler_m504_step:
    mov     eax, edi
    add     eax, esi
    mov     ecx, 504
    mov     edx, eax
    sar     edx, 31
    and     edx, ecx
    add     eax, edx
    mov     edx, eax
    sub     edx, ecx
    cmovge  eax, edx
    ret

euler_get_subcycles:
    mov     eax, edi
    xor     edx, edx
    mov     ecx, 21
    div     ecx
    mov     [rsi+0], edx
    mov     eax, edi
    xor     edx, edx
    mov     ecx, 24
    div     ecx
    mov     [rsi+4], edx
    mov     eax, edi
    xor     edx, edx
    mov     ecx, 168
    div     ecx
    mov     [rsi+8], edx
    ret
