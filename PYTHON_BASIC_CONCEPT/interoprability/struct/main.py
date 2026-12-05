
import ctypes
import os

# Load the C DLL from the current folder
dll_path = os.path.join(os.path.dirname(__file__),"employee.dll")

lib = ctypes.CDLL(dll_path)


# Define the C structure in Python
class Employee(ctypes.Structure):
    _fields_ = [("id", ctypes.c_int), ("salary", ctypes.c_float)]


# Configure the C function
lib.increase_salary.argtypes = [ ctypes.POINTER(Employee)]
lib.increase_salary.restype = None


# Create an employee object
employee = Employee( id=101,salary=50000.0)

print("Before calling C:")
print("Employee ID:", employee.id)
print("Salary:", employee.salary)


# Pass the address of the structure to C
lib.increase_salary(ctypes.byref(employee))


print("\nAfter calling C:")
print("Employee ID:", employee.id)
print("Salary:", employee.salary)
