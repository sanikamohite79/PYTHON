
import ctypes
import os

# Load the C DLL
dll_path = os.path.join(os.path.dirname(__file__),"memory.dll")
lib = ctypes.CDLL(dll_path)

# Define the return type
lib.get_name.restype = ctypes.c_void_p
lib.get_name.argtypes = []

# Define argument and return types
lib.free_memory.argtypes = [ctypes.c_void_p]
lib.free_memory.restype = None

# Call the C function
ptr = lib.get_name()

if ptr:
    try:
        # Convert the C string into a Python string
        name = ctypes.string_at(ptr).decode("utf-8")
        print("Name:", name)

    finally:
        # Release C-allocated memory
        lib.free_memory(ptr)
        print("Memory freed successfully")
else:
    print("Memory allocation failed")
