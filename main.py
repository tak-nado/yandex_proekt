import sys
import sqlite3
import hashlib
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QPushButton, QMessageBox, QTabWidget,
                             QListWidget, QListWidgetItem, QComboBox, QDialog, QDialogButtonBox,
                             QFormLayout, QGroupBox, QSizePolicy, QScrollArea, QFrame,
                             QProgressBar, QToolBar, QStatusBar, QSplitter, QTextEdit)
from PyQt6.QtCore import Qt, pyqtSignal, QSize, QTimer
from PyQt6.QtGui import QFont, QPalette, QColor, QIcon, QPixmap, QLinearGradient, QPainter
from PyQt6.QtWidgets import QFileDialog
import hashlib

#код
class ModernButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setMinimumHeight(35)
        self.setFont(QFont("Segoe UI", 10))


class ModernLineEdit(QLineEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(35)
        self.setFont(QFont("Segoe UI", 10))


class ModernListWidget(QListWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFont(QFont("Segoe UI", 10))


class ModernComboBox(QComboBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(35)
        self.setFont(QFont("Segoe UI", 10))


class TitleLabel(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        self.setStyleSheet("color: #61afef; margin: 10px 0px;")


class SectionLabel(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setFont(QFont("Segoe UI", 11, QFont.Weight.Medium))
        self.setStyleSheet("color: #dcdcaa; margin: 8px 0px;")


class CardWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setStyleSheet("""
            CardWidget {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3d4451, stop:1 #2c313c);
                border: 1px solid #565c6d;
                border-radius: 8px;
                padding: 12px;
                margin: 5px;
            }
        """)


class Database:
    def __init__(self):
        self.conn = sqlite3.connect('users.db', check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_tables()
        self.create_default_super_admin()

    def create_tables(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_type TEXT NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            login TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL)''')

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_login TEXT NOT NULL,
            filename TEXT NOT NULL,
            file_data BLOB NOT NULL,
            uploaded_by TEXT NOT NULL,
            upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
        self.conn.commit()

    def create_default_super_admin(self):
        default_login = "superadmin"
        default_password = hashlib.sha256("admin123".encode()).hexdigest()

        result = self.cursor.execute("SELECT * FROM users WHERE user_type='super_admin'")
        if not result.fetchone():
            self.cursor.execute(
                "INSERT INTO users (user_type, first_name, last_name, login, password) VALUES (?, ?, ?, ?, ?)",
                ('super_admin', 'Главный', 'Администратор', default_login, default_password)
            )
            self.conn.commit()

    def execute(self, query, params=()):
        try:
            self.cursor.execute(query, params)
            self.conn.commit()
            return self.cursor
        except Exception as e:
            print(f"Ошибка базы данных: {e}")
            return None


class DarkTheme:
    @staticmethod
    def apply(app):
        app.setStyle("Fusion")

        dark_palette = QPalette()
        dark_palette.setColor(QPalette.ColorRole.Window, QColor(40, 44, 52))
        dark_palette.setColor(QPalette.ColorRole.WindowText, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.ColorRole.Base, QColor(30, 34, 42))
        dark_palette.setColor(QPalette.ColorRole.AlternateBase, QColor(40, 44, 52))
        dark_palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.ColorRole.ToolTipText, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.ColorRole.Text, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.ColorRole.Button, QColor(60, 64, 72))
        dark_palette.setColor(QPalette.ColorRole.ButtonText, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 255, 255))
        dark_palette.setColor(QPalette.ColorRole.Link, QColor(97, 175, 239))
        dark_palette.setColor(QPalette.ColorRole.Highlight, QColor(97, 175, 239))
        dark_palette.setColor(QPalette.ColorRole.HighlightedText, QColor(40, 44, 52))

        app.setPalette(dark_palette)

        app.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #282c34, stop:1 #21252b);
            }

            QTabWidget::pane {
                border: 1px solid #565c6d;
                background: #282c34;
            }

            QTabBar::tab {
                background: #3d4451;
                color: #abb2bf;
                padding: 8px 16px;
                margin: 2px;
                border-radius: 4px;
            }

            QTabBar::tab:selected {
                background: #61afef;
                color: #282c34;
            }

            QTabBar::tab:hover {
                background: #565c6d;
            }

            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #61afef, stop:1 #4a90d6);
                color: #282c34;
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
                font-weight: bold;
                min-height: 20px;
            }

            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #79c0ff, stop:1 #5a9fe6);
            }

            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4a90d6, stop:1 #3a80c6);
            }

            QPushButton:disabled {
                background: #565c6d;
                color: #777777;
            }

            QLineEdit {
                background: #3d4451;
                color: #abb2bf;
                border: 1px solid #565c6d;
                border-radius: 5px;
                padding: 5px;
                selection-background-color: #61afef;
            }

            QLineEdit:focus {
                border: 1px solid #61afef;
            }

            QListWidget {
                background: #3d4451;
                color: #abb2bf;
                border: 1px solid #565c6d;
                border-radius: 5px;
                outline: none;
            }

            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #565c6d;
            }

            QListWidget::item:selected {
                background: #61afef;
                color: #282c34;
            }

            QListWidget::item:hover {
                background: #565c6d;
            }

            QComboBox {
                background: #3d4451;
                color: #abb2bf;
                border: 1px solid #565c6d;
                border-radius: 5px;
                padding: 5px;
            }

            QComboBox::drop-down {
                border: none;
            }

            QComboBox QAbstractItemView {
                background: #3d4451;
                color: #abb2bf;
                border: 1px solid #565c6d;
                selection-background-color: #61afef;
            }

            QDialog {
                background: #282c34;
            }

            QMessageBox {
                background: #282c34;
            }

            QProgressBar {
                border: 1px solid #565c6d;
                border-radius: 5px;
                background: #3d4451;
                text-align: center;
                color: #abb2bf;
            }

            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #61afef, stop:1 #4a90d6);
                border-radius: 4px;
            }

            QScrollBar:vertical {
                background: #3d4451;
                width: 15px;
                margin: 0px;
            }

            QScrollBar::handle:vertical {
                background: #565c6d;
                border-radius: 7px;
                min-height: 20px;
            }

            QScrollBar::handle:vertical:hover {
                background: #61afef;
            }

            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                border: none;
                background: none;
            }

            QScrollArea {
                border: none;
                background: transparent;
            }
        """)


class LoginWindow(QMainWindow):
    login_success = pyqtSignal(dict)

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Вход в систему - FileManager Pro")
        self.setFixedSize(600, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(10)
        layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("FileManager Pro")
        title.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #61afef; margin: 20px 0px;")
        layout.addWidget(title)

        subtitle = QLabel("Система управления файлами")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #abb2bf; margin-bottom: 30px;")
        layout.addWidget(subtitle)

        login_card = CardWidget()
        login_layout = QVBoxLayout(login_card)
        login_layout.setSpacing(0)
        login_layout.setContentsMargins(20, 20, 20, 20)

        login_layout.addWidget(SectionLabel("Логин:"))
        self.login_edit = ModernLineEdit()
        self.login_edit.setPlaceholderText("Введите ваш логин")
        login_layout.addWidget(self.login_edit)

        login_layout.addSpacing(15)

        login_layout.addWidget(SectionLabel("Пароль:"))
        self.password_edit = ModernLineEdit()
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.setPlaceholderText("Введите ваш пароль")
        login_layout.addWidget(self.password_edit)

        layout.addWidget(login_card)

        layout.addSpacing(20)

        login_btn = ModernButton("Войти в систему")
        login_btn.clicked.connect(self.authenticate)
        layout.addWidget(login_btn)

        self.status_label = QLabel("Готов к входу")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("color: #7f848e; margin-top: 15px;")
        layout.addWidget(self.status_label)

        self.password_edit.returnPressed.connect(self.authenticate)

    def authenticate(self):
        login = self.login_edit.text()
        password = self.password_edit.text()

        if not login or not password:
            self.status_label.setText("Заполните все поля")
            self.status_label.setStyleSheet("color: #e06c75;")
            return

        self.status_label.setText("Проверка учетных данных...")
        self.status_label.setStyleSheet("color: #d19a66;")

        QTimer.singleShot(500, lambda: self._perform_auth(login, password))

    def _perform_auth(self, login, password):
        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        result = self.db.execute("SELECT user_type, first_name, last_name FROM users WHERE login=? AND password=?",
                                 (login, hashed_password))
        user = result.fetchone() if result else None

        if user:
            user_data = {
                'login': login,
                'type': user[0],
                'name': f"{user[1]} {user[2]}",
                'first_name': user[1],
                'last_name': user[2]
            }
            self.status_label.setText("Успешный вход!")
            self.status_label.setStyleSheet("color: #98c379;")
            QTimer.singleShot(300, lambda: self.login_success.emit(user_data))
        else:
            self.status_label.setText("Неверные учетные данные")
            self.status_label.setStyleSheet("color: #e06c75;")


class UserDialog(QDialog):
    def __init__(self, user_type, parent=None, user_data=None):
        super().__init__(parent)
        self.user_type = user_type
        self.user_data = user_data
        self.init_ui()

    def init_ui(self):
        if self.user_data:
            self.setWindowTitle("Редактировать пользователя")
        else:
            self.setWindowTitle("Добавить пользователя")

        self.setFixedSize(400, 350)
        layout = QVBoxLayout(self)

        title = TitleLabel("Данные пользователя")
        layout.addWidget(title)

        form_card = CardWidget()
        form_layout = QFormLayout(form_card)

        self.first_name_edit = ModernLineEdit()
        self.last_name_edit = ModernLineEdit()
        self.login_edit = ModernLineEdit()
        self.password_edit = ModernLineEdit()
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)

        form_layout.addRow("Имя:", self.first_name_edit)
        form_layout.addRow("Фамилия:", self.last_name_edit)
        form_layout.addRow("Логин:", self.login_edit)
        form_layout.addRow("Пароль:", self.password_edit)

        if self.user_data:
            self.first_name_edit.setText(self.user_data['first_name'])
            self.last_name_edit.setText(self.user_data['last_name'])
            self.login_edit.setText(self.user_data['login'])
            self.login_edit.setEnabled(False)
            self.password_edit.setPlaceholderText("Оставьте пустым, чтобы не менять")

        layout.addWidget(form_card)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok |
                                   QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def get_data(self):
        return {
            'first_name': self.first_name_edit.text(),
            'last_name': self.last_name_edit.text(),
            'login': self.login_edit.text(),
            'password': self.password_edit.text()
        }


class UserManagementTab(QWidget):
    def __init__(self, user_type, db, current_user):
        super().__init__()
        self.user_type = user_type
        self.db = db
        self.current_user = current_user
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        user_type_names = {
            'admin': 'Администраторы',
            'worker': 'Работники',
            'client': 'Клиенты'
        }
        title = TitleLabel(f"Управление {user_type_names[self.user_type].lower()}")
        layout.addWidget(title)

        control_card = CardWidget()
        control_layout = QVBoxLayout(control_card)

        search_layout = QHBoxLayout()
        search_layout.addWidget(SectionLabel("Поиск:"))
        self.search_edit = ModernLineEdit()
        self.search_edit.setPlaceholderText("Введите имя, фамилию или логин...")
        self.search_edit.textChanged.connect(self.filter_users)
        search_layout.addWidget(self.search_edit)
        control_layout.addLayout(search_layout)

        self.stats_label = QLabel("Загрузка...")
        self.stats_label.setStyleSheet("color: #7f848e;")
        control_layout.addWidget(self.stats_label)

        layout.addWidget(control_card)

        list_card = CardWidget()
        list_layout = QVBoxLayout(list_card)

        list_layout.addWidget(SectionLabel("Список пользователей:"))
        self.user_list = ModernListWidget()
        self.user_list.itemSelectionChanged.connect(self.on_user_selected)
        list_layout.addWidget(self.user_list)

        layout.addWidget(list_card)

        button_card = CardWidget()
        button_layout = QHBoxLayout(button_card)

        self.add_btn = ModernButton("➕ Добавить")
        self.edit_btn = ModernButton("✏️ Редактировать")
        self.delete_btn = ModernButton("🗑️ Удалить")

        self.edit_btn.setEnabled(False)
        self.delete_btn.setEnabled(False)

        self.add_btn.clicked.connect(self.add_user)
        self.edit_btn.clicked.connect(self.edit_user)
        self.delete_btn.clicked.connect(self.delete_user)

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.edit_btn)
        button_layout.addWidget(self.delete_btn)

        layout.addWidget(button_card)

        self.update_user_list()

    def update_user_list(self):
        self.user_list.clear()
        result = self.db.execute("SELECT first_name, last_name, login FROM users WHERE user_type=?",
                                 (self.user_type,))
        if result:
            users = result.fetchall()
            for user in users:
                item_text = f"{user[0]} {user[1]} ({user[2]})"
                item = QListWidgetItem(item_text)
                item.setData(Qt.ItemDataRole.UserRole, user[2])
                self.user_list.addItem(item)

            self.stats_label.setText(f"Найдено пользователей: {len(users)}")

    def filter_users(self):
        search_term = self.search_edit.text().lower()
        visible_count = 0

        for i in range(self.user_list.count()):
            item = self.user_list.item(i)
            matches = search_term in item.text().lower()
            item.setHidden(not matches)
            if matches:
                visible_count += 1

        self.stats_label.setText(f"Найдено пользователей: {visible_count}")

    def on_user_selected(self):
        selection = self.user_list.selectedItems()
        has_selection = len(selection) > 0
        self.edit_btn.setEnabled(has_selection)
        self.delete_btn.setEnabled(has_selection)

    def add_user(self):
        dialog = UserDialog(self.user_type, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            if not all([data['first_name'], data['last_name'], data['login'], data['password']]):
                QMessageBox.warning(self, "Ошибка", "Все поля обязательны для заполнения")
                return

            hashed_pw = hashlib.sha256(data['password'].encode()).hexdigest()
            try:
                self.db.execute(
                    "INSERT INTO users (user_type, first_name, last_name, login, password) VALUES (?, ?, ?, ?, ?)",
                    (self.user_type, data['first_name'], data['last_name'], data['login'], hashed_pw)
                )
                QMessageBox.information(self, "Успех", "Пользователь успешно добавлен")
                self.update_user_list()
            except sqlite3.IntegrityError:
                QMessageBox.critical(self, "Ошибка", "Пользователь с таким логином уже существует")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Ошибка при добавлении пользователя: {str(e)}")

    def edit_user(self):
        selection = self.user_list.selectedItems()
        if not selection:
            return

        item = selection[0]
        login = item.data(Qt.ItemDataRole.UserRole)

        result = self.db.execute("SELECT first_name, last_name, login FROM users WHERE login=?", (login,))
        user_data = result.fetchone() if result else None

        if user_data:
            dialog = UserDialog(self.user_type, self, {
                'first_name': user_data[0],
                'last_name': user_data[1],
                'login': user_data[2]
            })
            if dialog.exec() == QDialog.DialogCode.Accepted:
                data = dialog.get_data()
                if data['password']:
                    hashed_pw = hashlib.sha256(data['password'].encode()).hexdigest()
                    self.db.execute(
                        "UPDATE users SET first_name=?, last_name=?, password=? WHERE login=?",
                        (data['first_name'], data['last_name'], hashed_pw, login)
                    )
                else:
                    self.db.execute(
                        "UPDATE users SET first_name=?, last_name=? WHERE login=?",
                        (data['first_name'], data['last_name'], login)
                    )
                QMessageBox.information(self, "Успех", "Пользователь успешно обновлен")
                self.update_user_list()

    def delete_user(self):
        selection = self.user_list.selectedItems()
        if not selection:
            return

        item = selection[0]
        login = item.data(Qt.ItemDataRole.UserRole)

        reply = QMessageBox.question(self, "Подтверждение",
                                     f"Вы уверены, что хотите удалить пользователя {login}?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            try:
                self.db.execute("DELETE FROM users WHERE login=?", (login,))
                self.db.execute("DELETE FROM files WHERE client_login=?", (login,))
                QMessageBox.information(self, "Успех", "Пользователь успешно удален")
                self.update_user_list()
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Ошибка при удалении пользователя: {str(e)}")


class FileUploadTab(QWidget):
    def __init__(self, db, current_user):
        super().__init__()
        self.db = db
        self.current_user = current_user
        self.client_dict = {}
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        title = TitleLabel("Загрузка файлов для клиентов")
        layout.addWidget(title)

        client_card = CardWidget()
        client_layout = QVBoxLayout(client_card)

        client_layout.addWidget(SectionLabel("Выберите клиента:"))

        client_select_layout = QHBoxLayout()
        self.client_combo = ModernComboBox()
        client_select_layout.addWidget(self.client_combo)

        refresh_btn = ModernButton("🔄 Обновить")
        refresh_btn.clicked.connect(self.update_client_combo)
        client_select_layout.addWidget(refresh_btn)

        client_layout.addLayout(client_select_layout)
        layout.addWidget(client_card)

        upload_card = CardWidget()
        upload_layout = QVBoxLayout(upload_card)

        upload_layout.addWidget(SectionLabel("Загрузка файла:"))

        self.file_info = QLabel("Файл не выбран")
        self.file_info.setStyleSheet("color: #7f848e;")
        upload_layout.addWidget(self.file_info)

        upload_btn = ModernButton("📁 Выбрать и загрузить файл")
        upload_btn.clicked.connect(self.upload_file_dialog)
        upload_layout.addWidget(upload_btn)

        layout.addWidget(upload_card)

        stats_card = CardWidget()
        stats_layout = QVBoxLayout(stats_card)

        stats_layout.addWidget(SectionLabel("Статистика:"))
        self.stats_label = QLabel("Загрузка данных...")
        self.stats_label.setStyleSheet("color: #abb2bf;")
        stats_layout.addWidget(self.stats_label)

        layout.addWidget(stats_card)

        self.update_client_combo()
        self.update_stats()

    def update_client_combo(self):
        self.client_dict = {}
        self.client_combo.clear()

        result = self.db.execute("SELECT first_name, last_name, login FROM users WHERE user_type='client'")
        if result:
            for user in result.fetchall():
                display_name = f"{user[0]} {user[1]} ({user[2]})"
                self.client_combo.addItem(display_name)
                self.client_dict[display_name] = user[2]

    def update_stats(self):
        result = self.db.execute("SELECT COUNT(*) FROM files WHERE uploaded_by=?", (self.current_user['login'],))
        if result:
            count = result.fetchone()[0]
            self.stats_label.setText(f"Всего загружено файлов: {count}")

    def upload_file_dialog(self):
        if self.client_combo.currentText() == "":
            QMessageBox.critical(self, "Ошибка", "Сначала выберите клиента")
            return

        file_path, _ = QFileDialog.getOpenFileName(self, "Выберите файл для загрузки")
        if file_path:
            self.file_info.setText(f"Выбран файл: {os.path.basename(file_path)}")
            self.upload_file(file_path)

    def upload_file(self, file_path):
        selected_display = self.client_combo.currentText()
        client_login = self.client_dict.get(selected_display)

        if not client_login:
            QMessageBox.critical(self, "Ошибка", "Не удалось определить клиента")
            return

        try:
            with open(file_path, 'rb') as f:
                file_data = f.read()
            filename = os.path.basename(file_path)

            self.db.execute(
                "INSERT INTO files (client_login, filename, file_data, uploaded_by) VALUES (?, ?, ?, ?)",
                (client_login, filename, file_data, self.current_user['login'])
            )
            QMessageBox.information(self, "Успех", f"Файл '{filename}' успешно загружен для клиента {client_login}")
            self.update_stats()
            self.file_info.setText("Файл не выбран")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка при загрузке файла: {str(e)}")


class ClientFilesViewTab(QWidget):
    def __init__(self, db, current_user):
        super().__init__()
        self.db = db
        self.current_user = current_user
        self.client_dict = {}
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        title = TitleLabel("Просмотр файлов клиентов")
        layout.addWidget(title)

        client_card = CardWidget()
        client_layout = QVBoxLayout(client_card)

        client_layout.addWidget(SectionLabel("Выберите клиента:"))

        client_select_layout = QHBoxLayout()
        self.client_combo = ModernComboBox()
        self.client_combo.currentTextChanged.connect(self.on_client_changed)
        client_select_layout.addWidget(self.client_combo)

        refresh_btn = ModernButton("🔄 Обновить")
        refresh_btn.clicked.connect(self.update_client_combo)
        client_select_layout.addWidget(refresh_btn)

        client_layout.addLayout(client_select_layout)
        layout.addWidget(client_card)

        search_card = CardWidget()
        search_layout = QVBoxLayout(search_card)

        search_layout.addWidget(SectionLabel("Поиск по файлам:"))

        search_field_layout = QHBoxLayout()
        self.search_edit = ModernLineEdit()
        self.search_edit.setPlaceholderText("Введите название файла для поиска...")
        self.search_edit.textChanged.connect(self.filter_files)
        search_field_layout.addWidget(self.search_edit)

        search_layout.addLayout(search_field_layout)
        layout.addWidget(search_card)

        files_card = CardWidget()
        files_layout = QVBoxLayout(files_card)

        files_layout.addWidget(SectionLabel("Файлы клиента:"))
        self.file_list = ModernListWidget()
        files_layout.addWidget(self.file_list)

        layout.addWidget(files_card)

        button_card = CardWidget()
        button_layout = QHBoxLayout(button_card)

        download_btn = ModernButton("📥 Скачать выбранный")
        download_btn.clicked.connect(self.download_file)

        refresh_btn = ModernButton("🔄 Обновить список")
        refresh_btn.clicked.connect(self.update_file_list)

        button_layout.addWidget(download_btn)
        button_layout.addWidget(refresh_btn)

        layout.addWidget(button_card)

        self.update_client_combo()

    def update_client_combo(self):
        self.client_dict = {}
        self.client_combo.clear()

        result = self.db.execute("SELECT first_name, last_name, login FROM users WHERE user_type='client'")
        if result:
            for user in result.fetchall():
                display_name = f"{user[0]} {user[1]} ({user[2]})"
                self.client_combo.addItem(display_name)
                self.client_dict[display_name] = user[2]

    def on_client_changed(self):
        self.update_file_list()

    def update_file_list(self):
        self.file_list.clear()

        selected_display = self.client_combo.currentText()
        if not selected_display:
            return

        client_login = self.client_dict.get(selected_display)
        if not client_login:
            return

        result = self.db.execute(
            "SELECT filename, uploaded_by, upload_date FROM files WHERE client_login=? ORDER BY upload_date DESC",
            (client_login,)
        )
        if result:
            files = result.fetchall()
            for file in files:
                date_str = file[2].split()[0] if file[2] else "неизвестно"
                self.file_list.addItem(f"{file[0]} (загружено: {date_str})")

    def filter_files(self):
        search_term = self.search_edit.text().lower()

        for i in range(self.file_list.count()):
            item = self.file_list.item(i)
            matches = search_term in item.text().lower()
            item.setHidden(not matches)

    def download_file(self):
        selection = self.file_list.selectedItems()
        if not selection:
            QMessageBox.critical(self, "Ошибка", "Выберите файл для скачивания")
            return

        selected_display = self.client_combo.currentText()
        if not selected_display:
            QMessageBox.critical(self, "Ошибка", "Сначала выберите клиента")
            return

        client_login = self.client_dict.get(selected_display)
        if not client_login:
            QMessageBox.critical(self, "Ошибка", "Не удалось определить клиента")
            return

        file_info = selection[0].text()
        if " (загружено:" in file_info:
            filename = file_info.split(" (загружено:")[0].strip()
        else:
            filename = file_info

        result = self.db.execute(
            "SELECT file_data FROM files WHERE filename=? AND client_login=?",
            (filename, client_login)
        )

        if result:
            file_row = result.fetchone()
            if file_row:
                save_path, _ = QFileDialog.getSaveFileName(self, "Сохранить файл как", filename)

                if save_path:
                    try:
                        with open(save_path, 'wb') as f:
                            f.write(file_row[0])
                        QMessageBox.information(self, "Успех", f"Файл '{filename}' успешно скачан")
                    except Exception as e:
                        QMessageBox.critical(self, "Ошибка", f"Ошибка при скачивании файла: {str(e)}")
            else:
                QMessageBox.critical(self, "Ошибка", "Файл не найден в базе данных")
        else:
            QMessageBox.critical(self, "Ошибка", "Ошибка при получении данных файла")


class ClientFileTab(QWidget):
    def __init__(self, db, current_user):
        super().__init__()
        self.db = db
        self.current_user = current_user
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        title = TitleLabel("Мои файлы")
        layout.addWidget(title)

        stats_card = CardWidget()
        stats_layout = QVBoxLayout(stats_card)

        stats_layout.addWidget(SectionLabel("Статистика:"))
        self.stats_label = QLabel("Загрузка...")
        self.stats_label.setStyleSheet("color: #abb2bf;")
        stats_layout.addWidget(self.stats_label)

        layout.addWidget(stats_card)

        search_card = CardWidget()
        search_layout = QVBoxLayout(search_card)

        search_layout.addWidget(SectionLabel("Поиск по файлам:"))

        search_field_layout = QHBoxLayout()
        self.search_edit = ModernLineEdit()
        self.search_edit.setPlaceholderText("Введите название файла для поиска...")
        self.search_edit.textChanged.connect(self.filter_files)
        search_field_layout.addWidget(self.search_edit)

        search_layout.addLayout(search_field_layout)
        layout.addWidget(search_card)

        files_card = CardWidget()
        files_layout = QVBoxLayout(files_card)

        files_layout.addWidget(SectionLabel("Доступные файлы:"))
        self.file_list = ModernListWidget()
        files_layout.addWidget(self.file_list)

        layout.addWidget(files_card)

        button_card = CardWidget()
        button_layout = QHBoxLayout(button_card)

        download_btn = ModernButton("📥 Скачать выбранный")
        download_btn.clicked.connect(self.download_file)

        refresh_btn = ModernButton("🔄 Обновить список")
        refresh_btn.clicked.connect(self.update_file_list)

        button_layout.addWidget(download_btn)
        button_layout.addWidget(refresh_btn)

        layout.addWidget(button_card)

        self.update_file_list()

    def update_file_list(self):
        self.file_list.clear()
        result = self.db.execute(
            "SELECT filename, uploaded_by, upload_date FROM files WHERE client_login=? ORDER BY upload_date DESC",
            (self.current_user['login'],)
        )
        if result:
            files = result.fetchall()
            for file in files:
                date_str = file[2].split()[0] if file[2] else "неизвестно"
                self.file_list.addItem(f"{file[0]} (загружено: {date_str})")

            self.stats_label.setText(f"Всего доступно файлов: {len(files)}")

    def filter_files(self):
        search_term = self.search_edit.text().lower()

        for i in range(self.file_list.count()):
            item = self.file_list.item(i)
            matches = search_term in item.text().lower()
            item.setHidden(not matches)

    def download_file(self):
        selection = self.file_list.selectedItems()
        if not selection:
            QMessageBox.critical(self, "Ошибка", "Выберите файл для скачивания")
            return

        file_info = selection[0].text()
        if " (загружено:" in file_info:
            filename = file_info.split(" (загружено:")[0].strip()
        else:
            filename = file_info

        result = self.db.execute(
            "SELECT file_data FROM files WHERE filename=? AND client_login=?",
            (filename, self.current_user['login'])
        )

        if result:
            file_row = result.fetchone()
            if file_row:
                save_path, _ = QFileDialog.getSaveFileName(self, "Сохранить файл как", filename)

                if save_path:
                    try:
                        with open(save_path, 'wb') as f:
                            f.write(file_row[0])
                        QMessageBox.information(self, "Успех", f"Файл '{filename}' успешно скачан")
                    except Exception as e:
                        QMessageBox.critical(self, "Ошибка", f"Ошибка при скачивании файла: {str(e)}")
            else:
                QMessageBox.critical(self, "Ошибка", "Файл не найден в базе данных")
        else:
            QMessageBox.critical(self, "Ошибка", "Ошибка при получении данных файла")


class SettingsTab(QWidget):
    def __init__(self, db, current_user, parent=None):
        super().__init__(parent)
        self.db = db
        self.current_user = current_user
        self.parent = parent
        self.init_ui()

    def init_ui(self):
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        content_widget = QWidget()
        scroll_area.setWidget(content_widget)

        main_layout = QVBoxLayout(content_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        title = TitleLabel("Настройки профиля")
        main_layout.addWidget(title)

        info_card = CardWidget()
        info_layout = QVBoxLayout(info_card)

        info_layout.addWidget(SectionLabel("Информация о пользователе:"))

        self.user_info = QLabel(f"""
            <p><b>Имя:</b> {self.current_user['first_name']}</p>
            <p><b>Фамилия:</b> {self.current_user['last_name']}</p>
            <p><b>Логин:</b> {self.current_user['login']}</p>
            <p><b>Тип учетной записи:</b> {self.current_user['type']}</p>
        """)
        self.user_info.setStyleSheet("color: #abb2bf;")
        self.user_info.setTextFormat(Qt.TextFormat.RichText)
        info_layout.addWidget(self.user_info)

        main_layout.addWidget(info_card)

        personal_card = CardWidget()
        personal_layout = QVBoxLayout(personal_card)

        personal_layout.addWidget(SectionLabel("Изменение личных данных:"))

        personal_form = QFormLayout()

        self.new_first_name_edit = ModernLineEdit()
        self.new_first_name_edit.setPlaceholderText("Новое имя")
        self.new_first_name_edit.setText(self.current_user['first_name'])

        self.new_last_name_edit = ModernLineEdit()
        self.new_last_name_edit.setPlaceholderText("Новая фамилия")
        self.new_last_name_edit.setText(self.current_user['last_name'])

        personal_form.addRow("Имя:", self.new_first_name_edit)
        personal_form.addRow("Фамилия:", self.new_last_name_edit)

        personal_layout.addLayout(personal_form)

        update_personal_btn = ModernButton("💾 Сохранить личные данные")
        update_personal_btn.clicked.connect(self.update_personal_data)
        personal_layout.addWidget(update_personal_btn)

        main_layout.addWidget(personal_card)

        creds_card = CardWidget()
        creds_layout = QVBoxLayout(creds_card)

        creds_layout.addWidget(SectionLabel("Изменение учетных данных:"))

        creds_form = QFormLayout()

        self.new_login_edit = ModernLineEdit()
        self.new_login_edit.setPlaceholderText("Новый логин")
        self.new_password_edit = ModernLineEdit()
        self.new_password_edit.setPlaceholderText("Новый пароль")
        self.new_password_edit.setEchoMode(QLineEdit.EchoMode.Password)

        creds_form.addRow("Новый логин:", self.new_login_edit)
        creds_form.addRow("Новый пароль:", self.new_password_edit)

        creds_layout.addLayout(creds_form)

        update_creds_btn = ModernButton("🔑 Сохранить учетные данные")
        update_creds_btn.clicked.connect(self.update_credentials)
        creds_layout.addWidget(update_creds_btn)

        main_layout.addWidget(creds_card)

        logout_card = CardWidget()
        logout_layout = QVBoxLayout(logout_card)

        logout_btn = ModernButton("🚪 Выйти из аккаунта")
        logout_btn.setStyleSheet("QPushButton { background: #e06c75; color: white; }")
        logout_btn.clicked.connect(self.logout)
        logout_layout.addWidget(logout_btn)

        main_layout.addWidget(logout_card)

        main_layout.addStretch(1)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(scroll_area)

    def update_personal_data(self):
        new_first_name = self.new_first_name_edit.text()
        new_last_name = self.new_last_name_edit.text()

        if not new_first_name or not new_last_name:
            QMessageBox.critical(self, "Ошибка", "Имя и фамилия не могут быть пустыми")
            return

        try:
            self.db.execute(
                "UPDATE users SET first_name=?, last_name=? WHERE login=?",
                (new_first_name, new_last_name, self.current_user['login'])
            )

            self.current_user['first_name'] = new_first_name
            self.current_user['last_name'] = new_last_name
            self.current_user['name'] = f"{new_first_name} {new_last_name}"

            self.user_info.setText(f"""
                <p><b>Имя:</b> {new_first_name}</p>
                <p><b>Фамилия:</b> {new_last_name}</p>
                <p><b>Логин:</b> {self.current_user['login']}</p>
                <p><b>Тип учетной записи:</b> {self.current_user['type']}</p>
            """)

            QMessageBox.information(self, "Успех", "Личные данные успешно обновлены")

            if self.parent:
                self.parent.setWindowTitle(f"FileManager Pro - {self.current_user['name']}")

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка обновления: {str(e)}")

    def update_credentials(self):
        new_login = self.new_login_edit.text()
        new_password = self.new_password_edit.text()

        if not new_login and not new_password:
            QMessageBox.critical(self, "Ошибка", "Введите новый логин или пароль")
            return

        try:
            if new_login and new_password:
                hashed_pw = hashlib.sha256(new_password.encode()).hexdigest()
                self.db.execute(
                    "UPDATE users SET login=?, password=? WHERE login=?",
                    (new_login, hashed_pw, self.current_user['login'])
                )
                self.current_user['login'] = new_login
            elif new_login:
                self.db.execute(
                    "UPDATE users SET login=? WHERE login=?",
                    (new_login, self.current_user['login'])
                )
                self.current_user['login'] = new_login
            else:
                hashed_pw = hashlib.sha256(new_password.encode()).hexdigest()
                self.db.execute(
                    "UPDATE users SET password=? WHERE login=?",
                    (hashed_pw, self.current_user['login'])
                )
            QMessageBox.information(self, "Успех", "Учетные данные успешно обновлены")
            self.new_login_edit.clear()
            self.new_password_edit.clear()

            self.user_info.setText(f"""
                <p><b>Имя:</b> {self.current_user['first_name']}</p>
                <p><b>Фамилия:</b> {self.current_user['last_name']}</p>
                <p><b>Логин:</b> {self.current_user['login']}</p>
                <p><b>Тип учетной записи:</b> {self.current_user['type']}</p>
            """)
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка обновления: {str(e)}")

    def logout(self):
        reply = QMessageBox.question(self, "Подтверждение выхода",
                                     "Вы уверены, что хотите выйти из аккаунта?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            if self.parent:
                self.parent.logout()


class MainWindow(QMainWindow):
    def __init__(self, user_data, db, app_instance):
        super().__init__()
        self.user_data = user_data
        self.db = db
        self.app_instance = app_instance
        self.is_logging_out = False
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle(f"FileManager Pro - {self.user_data['name']}")
        self.setMinimumSize(1000, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)

        self.create_toolbar()
        main_layout.addWidget(self.toolbar)

        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        main_layout.addWidget(self.tabs)

        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage(
            f"Добро пожаловать, {self.user_data['name']}! | Тип учетной записи: {self.user_data['type']}")

        if self.user_data['type'] == 'super_admin':
            self.setup_super_admin()
        elif self.user_data['type'] == 'admin':
            self.setup_admin()
        elif self.user_data['type'] == 'worker':
            self.setup_worker()
        elif self.user_data['type'] == 'client':
            self.setup_client()

    def create_toolbar(self):
        self.toolbar = QToolBar()
        self.toolbar.setMovable(False)
        self.toolbar.setStyleSheet("""
            QToolBar {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #282c34, stop:1 #21252b);
                border-bottom: 1px solid #565c6d;
                spacing: 10px;
                padding: 8px;
            }
        """)

        title_label = QLabel("FileManager Pro")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #61afef; padding: 0px 20px;")
        self.toolbar.addWidget(title_label)

        self.toolbar.addSeparator()

        user_label = QLabel(f"Пользователь: {self.user_data['name']} ({self.user_data['type']})")
        user_label.setStyleSheet("color: #abb2bf; padding: 0px 20px;")
        self.toolbar.addWidget(user_label)

        self.toolbar.addSeparator()

        logout_btn = QPushButton("🚪 Выйти из аккаунта")
        logout_btn.setStyleSheet("QPushButton { background: #e06c75; color: white; }")
        logout_btn.clicked.connect(self.logout)
        self.toolbar.addWidget(logout_btn)

    def setup_super_admin(self):
        self.tabs.addTab(UserManagementTab('admin', self.db, self.user_data), "👑 Администраторы")
        self.tabs.addTab(UserManagementTab('worker', self.db, self.user_data), "👨‍💼 Работники")
        self.tabs.addTab(UserManagementTab('client', self.db, self.user_data), "👥 Клиенты")
        self.tabs.addTab(ClientFilesViewTab(self.db, self.user_data), "📂 Файлы клиентов")
        self.tabs.addTab(SettingsTab(self.db, self.user_data, self), "⚙️ Настройки")

    def setup_admin(self):
        self.tabs.addTab(UserManagementTab('worker', self.db, self.user_data), "👨‍💼 Работники")
        self.tabs.addTab(UserManagementTab('client', self.db, self.user_data), "👥 Клиенты")
        self.tabs.addTab(ClientFilesViewTab(self.db, self.user_data), "📂 Файлы клиентов")
        self.tabs.addTab(SettingsTab(self.db, self.user_data, self), "⚙️ Настройки")

    def setup_worker(self):
        self.tabs.addTab(UserManagementTab('client', self.db, self.user_data), "👥 Управление клиентами")
        self.tabs.addTab(FileUploadTab(self.db, self.user_data), "📁 Загрузка файлов")
        self.tabs.addTab(ClientFilesViewTab(self.db, self.user_data), "📂 Файлы клиентов")
        self.tabs.addTab(SettingsTab(self.db, self.user_data, self), "⚙️ Настройки")

    def setup_client(self):
        self.tabs.addTab(ClientFileTab(self.db, self.user_data), "📂 Мои файлы")
        self.tabs.addTab(SettingsTab(self.db, self.user_data, self), "⚙️ Настройки")

    def logout(self):
        self.is_logging_out = True
        self.close()
        self.app_instance.show_login()

    def closeEvent(self, event):
        if not self.is_logging_out:
            self.app_instance.app.quit()
        event.accept()


class App:
    def __init__(self):
        self.db = Database()
        self.current_user = None
        self.app = QApplication(sys.argv)
        DarkTheme.apply(self.app)
        self.login_window = None
        self.main_window = None
        self.show_login()

    def show_login(self):
        if self.main_window:
            self.main_window.close()
            self.main_window = None

        self.login_window = LoginWindow(self.db)
        self.login_window.login_success.connect(self.on_login_success)
        self.login_window.show()

    def on_login_success(self, user_data):
        self.current_user = user_data
        self.main_window = MainWindow(user_data, self.db, self)
        self.main_window.show()

        self.login_window.close()

    def run(self):
        return self.app.exec()


if __name__ == "__main__":
    app = App()
    sys.exit(app.run())