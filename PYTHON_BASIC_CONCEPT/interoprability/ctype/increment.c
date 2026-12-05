#include <stddef.h>

__declspec(dllexport) void increment(int *value)
{
    if (value != NULL)
    {
        (*value)++;
    }
}