def is_valid_port(value):
    return type(value) is int and 1 <= value <= 65535
