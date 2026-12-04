"""Mock fcntl for Windows compatibility."""
import sys

LOCK_SH = 1
LOCK_EX = 2
LOCK_NB = 4
LOCK_UN = 8

def flock(fd, operation):
    """No-op file lock on Windows."""
    pass

def fcntl(fd, op, arg=0):
    """No-op fcntl on Windows."""
    return 0

def ioctl(fd, op, arg=0, mutable_flag=True):
    """No-op ioctl on Windows."""
    return 0
