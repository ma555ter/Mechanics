ASM = nasm
LD = ld
ASMFLAGS = -f elf64 -g -F dwarf
TARGET = euler_kernel
SRC = euler_kernel_x86_64.asm
OBJ = euler_kernel.o

all: $(TARGET)

$(TARGET): $(OBJ)
$(LD) $(OBJ) -o $(TARGET)

$(OBJ): $(SRC)
$(ASM) $(ASMFLAGS) $(SRC) -o $(OBJ)

clean:
rm -f $(OBJ) $(TARGET)
