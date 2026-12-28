import atexit
import sys

from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QApplication, QMessageBox

from . import autostart
from .config import FONTE_UI
from .icons import icone_bandeja
from .manager import AppStickerNotes
from . import single_instance


def _criar_aplicacao(argumentos):
    app = QApplication(argumentos)
    app.setApplicationName("Sticker Notes")
    app.setOrganizationName("Sticker Notes")
    app.setQuitOnLastWindowClosed(False)
    app.setStyle("Fusion")
    app.setFont(QFont(FONTE_UI, 10))
    app.setWindowIcon(icone_bandeja())
    if sys.platform.startswith("linux"):
        app.setDesktopFileName("sticker-notes")
    return app


def main():
    if sys.platform.startswith("linux") and sys.argv[1:] == ["--install-launcher"]:
        app = _criar_aplicacao([sys.argv[0]])
        if not autostart.instalar_lancador_linux(app.windowIcon()):
            print("Não foi possível instalar o atalho do Sticker Notes.", file=sys.stderr)
            sys.exit(1)
        print("Atalho instalado. Abra o Sticker Notes pelo menu de aplicativos.")
        return

    if sys.platform.startswith("linux") and sys.argv[1:] == ["--remove-launcher"]:
        if not autostart.remover_lancador_linux():
            print("Não foi possível remover o atalho do Sticker Notes.", file=sys.stderr)
            sys.exit(1)
        print("Atalho removido.")
        return

    app = _criar_aplicacao(sys.argv)

    if not single_instance.adquirir():
        QMessageBox.information(
            None,
            "Sticker Notes",
            "O Sticker Notes já está aberto.\n"
            "Verifique o ícone na bandeja do sistema.",
        )
        sys.exit(0)

    atexit.register(single_instance.liberar)

    gerenciador = AppStickerNotes()  # noqa: F841
    sys.exit(app.exec())


if __name__ == "__main__":
    main()