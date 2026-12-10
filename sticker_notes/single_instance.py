from PyQt6.QtCore import QLockFile

from .paths import diretorio_dados


_ARQUIVO_LOCK = "sticker-notes.lock"
_lock_file = None


def adquirir() -> bool:
    global _lock_file
    if _lock_file is not None and _lock_file.isLocked():
        return False

    lock_file = QLockFile(str(diretorio_dados() / _ARQUIVO_LOCK))
    lock_file.setStaleLockTime(0)
    if not lock_file.tryLock(0):
        if lock_file.error() == QLockFile.LockError.LockFailedError:
            return False
        raise OSError(f"Não foi possível adquirir o bloqueio: {lock_file.error()}")

    _lock_file = lock_file
    return True


def liberar():
    global _lock_file
    if _lock_file is None:
        return
    _lock_file.unlock()
    _lock_file = None
