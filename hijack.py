import getpass

gpref = getpass.getpass

def mjn_gp(prompt='Password: ', stream=None, *, echo_char=None):
    return "mjn" + gpref(prompt=prompt, stream=stream, echo_char=echo_char)

getpass.getpass = mjn_gp
