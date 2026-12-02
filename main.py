# Write some code to create a function named 'print_strings' which prints two variables. One should be a global variabl (storing the first string of the expected output) and the other should be a parameter (passing the second string of the expected output). Call the function appropriately to print both strings

global_string = "Hello from global!"

def print_strings(param_string):
    print(global_string)
    print(param_string)

print_strings("Hello from parameter!")
