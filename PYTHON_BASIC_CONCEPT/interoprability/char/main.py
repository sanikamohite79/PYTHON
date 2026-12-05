
import ctypes
import os

# Load the C DLL
dll_path = os.path.join(
    os.path.dirname(__file__),
    "string.dll"
)

lib = ctypes.CDLL(dll_path)

# Configure the C function
lib.uppercase.argtypes = [
    ctypes.POINTER(ctypes.c_char)
]
lib.uppercase.restype = None

# Create mutable string memory
text = ctypes.create_string_buffer(b"hello world")

print("Before:", text.value)

# Call the C function
lib.uppercase(text)

# Read the modified string
print("After:", text.value)
