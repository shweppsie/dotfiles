#!/usr/bin/env python3

import os,sys, shutil

files = [
    "vim/vimrc",
    "vim/vim",
    "git/gitconfig",
    "bash/bashrc",
    "bash/bin",
    "bash/pureline",
    "bash/pureline.conf",
    # a (source, destination) pair links somewhere other than ~/.<name>
    ("ssh/config", "~/.ssh/config"),
]

# ~/.ssh/config.auto always exists: it is the file for this platform,
# or an empty one where the platform has nothing of its own
auto = "ssh/config.auto.%s" % sys.platform
if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), auto)):
    auto = "ssh/config.auto.empty"
files.append((auto, "~/.ssh/config.auto"))

for src in files:
    if isinstance(src, tuple):
        src, dst = src
    else:
        dst = "~/.%s" % os.path.basename(src)

    # get current dir
    workingdir = os.path.abspath(os.path.dirname(sys.argv[0]))

    # expand paths
    dst = os.path.expanduser(dst)
    src = os.path.join(workingdir,src)

    dst_dir = os.path.dirname(dst)

    # get relative path
    src = os.path.relpath(src,dst_dir)

    if not os.path.exists(dst_dir):
        os.makedirs(dst_dir, mode=0o700)

    # unlink old files
    if os.path.exists(dst) or os.path.islink(dst):
        if os.path.islink:
            os.unlink(dst)
        elif os.path.isdir(dst):
            shutil.rmtree(dst)
        else:
            print(f"Don't know how to handle: {dst}")
            continue

    print('Symlinking "%s" to "%s"' % (dst,src))
    os.symlink(src,dst)
