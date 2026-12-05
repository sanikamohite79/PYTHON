
#include <stdlib.h>

// __declspec(dllexport)
// void create_number(int **value)
// {
//     *value = malloc(sizeof(int));

//     if (*value != NULL)
//     {
//         **value = 100;
//     }
// }

// __declspec(dllexport)
// void free_number(int *value)
// {
//     free(value);
// }

__declspec(dllexport)
void set_number(int *value)
{
    *value = 100;
}
