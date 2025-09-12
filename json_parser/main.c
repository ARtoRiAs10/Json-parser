#define DS_IO_IMPLEMENTATION
#define DS_AP_IMPLEMENTATION
#define DS_JS_IMPLEMENTATION
#include "ds.h"

static int argparse(int argc, char **argv, char **filename) {
    int result = 0;
    ds_argparse_parser argparser = {0};

    // Initialize the argument parser
    ds_argparse_parser_init(&argparser, "json-c", "json parser in C", "0.1");

    // Add the input argument
    if (ds_argparse_add_argument(&argparser, (ds_argparse_options){
        .short_name = 'i',
        .long_name = "input",
        .description = "The input file",
        .type = ARGUMENT_TYPE_POSITIONAL,
        .required = 0,
    }) != 0) {
        DS_LOG_ERROR("Failed to add argument `input`");
        result = 1;
        goto defer;
    }

    // Parse the arguments
    if (ds_argparse_parse(&argparser, argc, argv) != 0) {
        DS_LOG_ERROR("Failed to parse arguments");
        result = 1;
        goto defer;
    }

    // Get the value of the "input" argument
    *filename = ds_argparse_get_value(&argparser, "input");

defer:
    ds_argparse_parser_free(&argparser);
    return result;
}

int main(int argc, char **argv) {
    int result = 0;
    char *filename = NULL;
    char *buffer = NULL;
    char *string = NULL;
    int buffer_len;
    json_object object = {0};

    // Parse command-line arguments
    if (argparse(argc, argv, &filename) != 0) {
        DS_LOG_ERROR("Failed to parse arguments");
        result = 1;
        goto defer;
    }

    // Read the input file
    buffer_len = ds_io_read(filename, &buffer, "r");
    if (buffer_len < 0) {
        DS_LOG_ERROR("Failed to read from file: %s", (filename == NULL) ? "stdin" : filename);
        result = -1;
        goto defer;
    }

    // Parse the JSON content
    if (json_object_load(buffer, buffer_len, &object) != 0) {
        DS_LOG_ERROR("Failed to parse JSON");
        result = 1;
        goto defer;
    }

    // Dump the JSON content
    if (json_object_dump(&object, &string) != 0) {
        DS_LOG_ERROR("Failed to dump JSON");
        result = 1;
        goto defer;
    }

    // Print the JSON content
    printf("%s\n", string);

defer:
    json_object_free(&object);
    if (buffer != NULL) {
        DS_FREE(NULL, buffer);
    }
    if (string != NULL) {
        DS_FREE(NULL, string);
    }
    return result;
}
