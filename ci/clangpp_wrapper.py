#!/usr/bin/env python3
import sys
import subprocess

args = sys.argv[1:]
linking = "-dynamiclib" in args or "-shared" in args

if linking:
    filtered = []
    ld64_flags = {
        "-iphoneos_version_min",
        "-syslibroot",
        "-multiply_defined",
        "-single_module",
        "-dead_strip_dylibs",
    }
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ld64_flags:
            i += 2
            continue
        if arg == "-install_name" and i + 1 < len(args):
            filtered.append(arg)
            install_name = args[i + 1]
            if install_name.startswith("/Library/"):
                install_name = "/var/jb" + install_name
            filtered.append(install_name)
            i += 2
            continue
        filtered.append(arg)
        i += 1

    command = [
        "/usr/bin/clang++-14",
        "--target=arm64-apple-ios14.0",
        "-fuse-ld=lld",
        "-Wno-unused-command-line-argument",
    ] + filtered
else:
    command = ["/usr/bin/clang++-14"] + args

sys.exit(subprocess.call(command))
