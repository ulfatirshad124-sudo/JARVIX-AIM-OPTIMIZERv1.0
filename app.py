import sys
import os
import subprocess
import webbrowser
from pathlib import Path

from PySide6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QStackedWidget, QFrame, QProgressBar, QMessageBox,
    QGraphicsOpacityEffect, QGridLayout, QScrollArea
)

APP_NAME = "JARVIX AIM OPTIMIZER"
CHANNEL_URL = "https://www.youtube.com/@Jarvix_officials"
APP_PASSWORD = "9233"  # Demo gate only; not secure authentication.


def open_windows_page(uri: str):
    try:
        os.startfile(uri)
    except Exception:
        QMessageBox.information(None, "Open settings", f"Open this Windows settings page:\n{uri}")


class Panel(QFrame):
    def __init__(self, title, body="", parent=None):
        super().__init__(parent)
        self.setObjectName("panel")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(9)
        heading = QLabel(title.upper())
        heading.setObjectName("panelTitle")
        layout.addWidget(heading)
        if body:
            desc = QLabel(body)
            desc.setObjectName("muted")
            desc.setWordWrap(True)
            layout.addWidget(desc)
        self.body_layout = layout


class JarvixWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.setFixedSize(820, 820)
        self.setStyleSheet(STYLE)
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)
        self.make_loading()
        self.make_login()
        self.make_dashboard()
        self.stack.setCurrentIndex(0)
        QTimer.singleShot(180, self.start_loading)

    def centered_label(self, text, object_name=None):
        label = QLabel(text)
        label.setAlignment(Qt.AlignCenter)
        if object_name:
            label.setObjectName(object_name)
        return label

    def make_loading(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(70, 100, 70, 100)
        layout.addStretch()
        logo = self.centered_label("◈", "logo")
        layout.addWidget(logo)
        layout.addWidget(self.centered_label("JARVIX", "brand"))
        layout.addWidget(self.centered_label("AIM OPTIMIZER  •  ESPORTS EDITION", "muted"))
        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(12)
        layout.addSpacing(32)
        layout.addWidget(self.progress)
        self.loading_text = self.centered_label("INITIALIZING SYSTEM...", "muted")
        layout.addWidget(self.loading_text)
        layout.addStretch()
        self.stack.addWidget(page)

    def start_loading(self):
        self.loading_value = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.advance_loading)
        self.timer.start(28)

    def advance_loading(self):
        self.loading_value += 2
        self.progress.setValue(self.loading_value)
        if self.loading_value >= 100:
            self.timer.stop()
            self.loading_text.setText("READY")
            webbrowser.open(CHANNEL_URL)
            self.stack.setCurrentIndex(1)

    def make_login(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(90, 100, 90, 100)
        layout.addStretch()
        layout.addWidget(self.centered_label("◈", "logo"))
        layout.addWidget(self.centered_label("ACCESS TERMINAL", "brand"))
        layout.addWidget(self.centered_label("ENTER YOUR ACCESS CODE TO CONTINUE", "muted"))
        self.password = QLineEdit()
        self.password.setPlaceholderText("Enter password")
        self.password.setEchoMode(QLineEdit.Password)
        self.password.setMaxLength(32)
        self.password.returnPressed.connect(self.check_password)
        layout.addSpacing(22)
        layout.addWidget(self.password)
        login = QPushButton("UNLOCK DASHBOARD")
        login.clicked.connect(self.check_password)
        layout.addWidget(login)
        self.login_error = self.centered_label("")
        self.login_error.setObjectName("error")
        layout.addWidget(self.login_error)
        layout.addStretch()
        self.stack.addWidget(page)

    def check_password(self):
        if self.password.text() == APP_PASSWORD:
            self.password.clear()
            self.stack.setCurrentIndex(2)
        else:
            self.login_error.setText("ACCESS DENIED — CHECK YOUR PASSWORD")
            self.password.selectAll()

    def make_dashboard(self):
        page = QWidget()
        outer = QVBoxLayout(page)
        outer.setContentsMargins(22, 18, 22, 18)
        outer.setSpacing(14)

        top = QHBoxLayout()
        brand = QLabel("◈  JARVIX")
        brand.setObjectName("topBrand")
        top.addWidget(brand)
        top.addStretch()
        status = QLabel("● SYSTEM READY")
        status.setObjectName("status")
        top.addWidget(status)
        outer.addLayout(top)

        title = QLabel("AIM OPTIMIZER")
        title.setObjectName("hero")
        outer.addWidget(title)
        subtitle = QLabel("ADVANCED GAMING CONTROL CENTER  /  BLUESTACKS")
        subtitle.setObjectName("muted")
        outer.addWidget(subtitle)

        self.nav = QHBoxLayout()
        self.pages = QStackedWidget()
        tabs = [
            ("OVERVIEW", self.build_overview),
            ("AIM GUIDE", self.build_aim),
            ("BLUESTACKS", self.build_bluestacks),
            ("WINDOWS", self.build_windows),
        ]
        for i, (name, builder) in enumerate(tabs):
            b = QPushButton(name)
            b.setObjectName("navButton")
            b.clicked.connect(lambda checked=False, idx=i: self.switch_tab(idx))
            self.nav.addWidget(b)
            self.pages.addWidget(builder())
        outer.addLayout(self.nav)
        outer.addWidget(self.pages, 1)

        footer = QHBoxLayout()
        footer.addWidget(QLabel("JARVIX  •  VERSION 1.0.0"))
        footer.addStretch()
        channel = QPushButton("OPEN YOUTUBE")
        channel.clicked.connect(lambda: webbrowser.open(CHANNEL_URL))
        footer.addWidget(channel)
        outer.addLayout(footer)
        self.stack.addWidget(page)
        self.switch_tab(0)

    def switch_tab(self, index):
        self.pages.setCurrentIndex(index)
        for i in range(self.nav.count()):
            w = self.nav.itemAt(i).widget()
            w.setProperty("active", i == index)
            w.style().unpolish(w)
            w.style().polish(w)

    def build_overview(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(13)
        banner = Panel("Welcome back, player", "A clean setup assistant for Free Fire on BlueStacks. It does not modify game files, inject code, or guarantee headshots.")
        banner.body_layout.addWidget(QLabel("TRAIN SMART  •  KEEP CONTROL  •  PLAY FAIR"))
        layout.addWidget(banner)

        grid = QGridLayout()
        items = [
            ("AIM CONTROL", "Use a consistent sensitivity and practise controlled drag movement."),
            ("MOUSE SETUP", "Use one DPI setting and disable pointer acceleration if it disrupts consistency."),
            ("EMULATOR", "Prioritize stable frame pacing over the highest possible graphics setting."),
            ("SYSTEM", "Close unnecessary background apps and keep Windows and graphics drivers updated."),
        ]
        for i, (heading, body) in enumerate(items):
            grid.addWidget(Panel(heading, body), i // 2, i % 2)
        layout.addLayout(grid)

        optimize = QPushButton("RUN SAFE OPTIMIZATION CHECK")
        optimize.setMinimumHeight(52)
        optimize.clicked.connect(self.run_check)
        layout.addWidget(optimize)
        self.result = QLabel("No changes have been made to Windows.")
        self.result.setObjectName("muted")
        self.result.setWordWrap(True)
        layout.addWidget(self.result)
        layout.addStretch()
        return page

    def run_check(self):
        self.result.setText(
            "CHECK COMPLETE: This app has displayed the recommended setup checklist. "
            "No registry edits, hidden game changes, or system modifications were performed. "
            "Use the Windows and BlueStacks tabs to open the relevant settings."
        )
        QMessageBox.information(self, "JARVIX check complete",
            "Your safe optimization checklist is ready.\n\n"
            "This tool does not promise headshots or change Free Fire aim mechanics.")

    def build_aim(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(Panel("Aim consistency", "Headshots depend on practice, crosshair placement, timing, and consistent input. There is no universal sensitivity that guarantees headshots."))
        layout.addWidget(Panel("Sensitivity workflow",
            "1. Start with a comfortable in-game sensitivity.\n"
            "2. Practise short and medium tracking movements in Training.\n"
            "3. Change only one sensitivity value at a time.\n"
            "4. Keep a note of settings that feel controllable.\n"
            "5. Avoid copying settings blindly from another player's setup."))
        layout.addWidget(Panel("Fair-play note",
            "This optimizer intentionally excludes auto-aim, macros, recoil scripts, memory editing, DLL injection, and game-file modifications."))
        layout.addStretch()
        return page

    def build_bluestacks(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(Panel("BlueStacks setup checklist",
            "• Enable virtualization in BIOS/UEFI if supported.\n"
            "• Allocate resources within your PC's available limits.\n"
            "• Choose a stable frame-rate target your PC can maintain.\n"
            "• Keep BlueStacks updated.\n"
            "• Use the in-game controls editor to review mouse-look and fire-button mappings.\n"
            "• Avoid changing multiple settings at once."))
        btn = QPushButton("OPEN BLUESTACKS")
        btn.clicked.connect(self.open_bluestacks)
        layout.addWidget(btn)
        layout.addWidget(Panel("Important", "BlueStacks installation paths vary. Use its own Settings and Controls panels; this app does not alter emulator configuration files automatically."))
        layout.addStretch()
        return page

    def open_bluestacks(self):
        candidates = [
            Path(os.environ.get("PROGRAMFILES", "C:/Program Files")) / "BlueStacks_nxt" / "HD-Player.exe",
            Path(os.environ.get("PROGRAMFILES", "C:/Program Files")) / "BlueStacks" / "HD-Player.exe",
        ]
        for path in candidates:
            if path.exists():
                try:
                    subprocess.Popen([str(path)])
                    return
                except Exception as exc:
                    QMessageBox.warning(self, "Could not open BlueStacks", str(exc))
                    return
        QMessageBox.information(self, "BlueStacks not found",
            "BlueStacks was not found in the usual install folders. Open it from the Windows Start menu.")

    def build_windows(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(Panel("Windows input settings", "Review mouse pointer settings. For consistent aim, avoid frequently changing DPI or pointer speed between sessions."))
        mouse = QPushButton("OPEN MOUSE SETTINGS")
        mouse.clicked.connect(lambda: open_windows_page("ms-settings:mousetouchpad"))
        layout.addWidget(mouse)
        layout.addWidget(Panel("Power and performance", "Use a Windows power mode appropriate for your device. On laptops, keep temperatures and battery health in mind. Close apps you do not need while playing."))
        power = QPushButton("OPEN POWER SETTINGS")
        power.clicked.connect(lambda: open_windows_page("ms-settings:powersleep"))
        layout.addWidget(power)
        layout.addWidget(Panel("Registry safety", "No registry changes are applied by this app. Registry tweaks can cause input, stability, or boot problems, and many viral gaming tweaks have no reliable benefit. Create a restore point before making any manual system-level change."))
        layout.addStretch()
        return page


STYLE = """
QMainWindow, QWidget { background: #09090d; color: #f3f3f5; font-family: 'Segoe UI'; font-size: 10pt; }
QLabel#logo { color: #ff303b; font-size: 54pt; font-weight: 900; }
QLabel#brand { color: #ffffff; font-size: 30pt; font-weight: 900; letter-spacing: 5px; }
QLabel#topBrand { color: #ff3945; font-size: 17pt; font-weight: 900; }
QLabel#hero { color: #ffffff; font-size: 29pt; font-weight: 900; letter-spacing: 2px; }
QLabel#muted { color: #9999a5; font-size: 9pt; }
QLabel#status { color: #ff5a63; font-size: 9pt; font-weight: 800; }
QLabel#panelTitle { color: #ff4b55; font-size: 10pt; font-weight: 900; letter-spacing: 1px; }
QLabel#error { color: #ff525c; font-weight: 700; }
QFrame#panel { background: #14141b; border: 1px solid #30232a; border-radius: 12px; }
QPushButton { background: #b51f2b; color: white; border: 1px solid #ff4652; border-radius: 8px; padding: 12px 14px; font-weight: 800; }
QPushButton:hover { background: #e02b38; }
QPushButton:pressed { background: #78141c; padding-top: 14px; padding-bottom: 10px; }
QPushButton#navButton { background: #15151c; border: 1px solid #34303a; color: #bdbdc7; padding: 10px 7px; }
QPushButton#navButton[active="true"] { background: #3a1118; border: 1px solid #ff3945; color: white; }
QLineEdit { background: #15151c; border: 1px solid #63303a; border-radius: 8px; padding: 14px; color: white; selection-background-color: #b51f2b; }
QProgressBar { background: #24242c; border: none; border-radius: 6px; }
QProgressBar::chunk { background: #ef3340; border-radius: 6px; }
"""


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    window = JarvixWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
