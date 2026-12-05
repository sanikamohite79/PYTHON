
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

__declspec(dllexport) char* get_name()
{
    char *name = (char*)malloc(100 * sizeof(char));

    if (name == NULL)
    {
        return NULL;
    }

    strcpy(name, "Sanika");

    return name;
}

__declspec(dllexport) void free_memory(char *ptr)
{
    free(ptr);
}
