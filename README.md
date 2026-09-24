# A simple function hijacking demo

The xz-utils attack was an example of function hijacking.

This repo provides an extremely simple example of function hijacking
in Python for illustration purposes. When you run the main script, it
will prompt the user for a password.  The main script attempts to call
`getpass.getpass()`, but a shared library has hijacked the function
and runs its substitute.

A malicious shared library could do anything with that information,
such as exfiltrating your password to the attacker. In this case,
it merely adds a few characters to the beginning of the password.
Type "password" and the program gets "mjnpassword".

```
$ python3 main.py 
Password: 
Got password "mjnpassword"
```

This type of attack is possible in many languages, which aren't
designed to provide security isolation between components within a
process.

To manage this risk, it's important to be careful about which shared
libraries you adopt. Not only can the shared libraries that you use
potentially attack your software, but anything those libraries use can
as well. It's not enough to trust that the shared library will not
contain malicious code, you also need to trust that its developers
will be similarly careful about their selection of shared libraries.

I've written a couple of scanners that can be used to check Linux
processes to look for signs of function hijacking:

* https://github.com/gordonmessmer/got-audit
* https://github.com/gordonmessmer/maps-audit
* https://github.com/gordonmessmer/got-audit-scan
