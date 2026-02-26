from PyQt6 import QtWidgets, uic
import sys
from controllers.login_controller import LoginController
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QPalette

class Login(QtWidgets.QMainWindow):
    login_successful = pyqtSignal()
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/login.ui", self)
        self.controller = LoginController(self, self)
        self.apply_theme()

    def apply_theme(self):
        is_dark = self.palette().color(QPalette.ColorRole.Window).lightness() < 128
        print(f"dark: {is_dark}")
        
class Sell(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("./views/mainmenu.ui", self)

class AppManager:
    def __init__(self):
        self.login_window = Login()
        self.sell_window = Sell()
        self.login_window.show()
        self.login_window.login_successful.connect(self.show_main_window)
    def show_main_window(self):
        self.sell_window.show()
        self.login_window.close()

app = QtWidgets.QApplication(sys.argv)
manager = AppManager()
sys.exit(app.exec())