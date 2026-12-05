typedef struct {
    int id;
    float salary;
} Employee;

__declspec(dllexport)
void increase_salary(Employee *employee)
{
    employee->salary += 5000;
}
