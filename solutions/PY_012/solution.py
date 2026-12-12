from pathlib import PurePosixPath,PureWindowsPath
class UnsafeArchivePath(ValueError): pass
def safe_member_path(name):
    if not isinstance(name,str) or not name or "\x00" in name: raise UnsafeArchivePath("invalid member name")
    win=PureWindowsPath(name); posix=PurePosixPath(name.replace("\\","/"))
    if win.is_absolute() or win.drive or posix.is_absolute(): raise UnsafeArchivePath("absolute or drive path")
    parts=posix.parts
    if not parts or any(p in ("",".","..") for p in parts) or any(":" in p for p in parts): raise UnsafeArchivePath("unsafe component")
    return parts
def validate_archive_members(names,*,max_members=10000):
    if isinstance(max_members,bool) or not isinstance(max_members,int) or max_members<1: raise ValueError("max_members must be positive")
    result=[]
    for i,name in enumerate(names,1):
        if i>max_members: raise UnsafeArchivePath("member limit exceeded")
        result.append(safe_member_path(name))
    return tuple(result)
