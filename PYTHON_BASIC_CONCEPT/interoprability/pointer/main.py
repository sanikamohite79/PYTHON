
import ctypes
import os

# Load the C DLL
dll_path = os.path.join( os.path.dirname(__file__), "pointer.dll")

lib = ctypes.CDLL(dll_path)

# Configure C function signatures
lib.create_number.argtypes = [ ctypes.POINTER(ctypes.POINTER(ctypes.c_int))]
lib.create_number.restype = None

lib.free_number.argtypes = [ctypes.POINTER(ctypes.c_int)]
lib.free_number.restype = None

lib.set_number.argtypes = [ctypes.POINTER(ctypes.c_int)]
lib.set_number.restype = None


# Example 1: Pointer-to-pointer
number_pointer = ctypes.POINTER(ctypes.c_int)()

lib.create_number(ctypes.byref(number_pointer))

if number_pointer:
    try:
        print("Pointer-to-pointer value:", number_pointer.contents.value)
    finally:
        # Free the memory allocated by C
        lib.free_number(number_pointer)


# Example 2: Safer int* alternative
value = ctypes.c_int()

lib.set_number(ctypes.byref(value))

print("Simple pointer value:", value.value)
