import sys
from PyQt6.QtWidgets import QMessageBox, QDialog, QApplication, QWidget, QLabel, QTextEdit, QLineEdit, QPushButton, QTextEdit, QVBoxLayout
from PyQt6.QtGui import QFont
from collections import defaultdict
import requests


class Chat:
    def __init__(self):
        self.users = {}
        self.messages = {}

users = []
messages = defaultdict(list)
me = []
result = [False]

   
class Registration(QDialog):
    def __init__(self):
        super().__init__()
        self.msg_dict = defaultdict(list)

        self.label = QLabel("username")
        self.username = QLineEdit()
        self.label2 = QLabel("password")
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.register_button = QPushButton("Register")

        font = QFont()
        font.setPointSize(14) 
        
        self.label.setFont(font)
        self.username.setFont(font)
        self.label2.setFont(font)
        self.password.setFont(font)
        self.register_button.setFont(font)

        self.register_button.clicked.connect(self.register)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.username)
        layout.addWidget(self.label2)
        layout.addWidget(self.password)
        layout.addWidget(self.register_button)

        self.setLayout(layout)
        self.setWindowTitle('Registration')
        self.setGeometry(200, 200, 400, 400)
    
    def register(self):
        username = self.username.text()
        password = self.password.text()
        if password == '12345':
            if len(username) > 0:
                me.append(username)
                result[0] = True
                self.close()
        else:
            msg = QMessageBox(self, f"Wrong Password")
            msg.show()
            result[0] = False

    

class NewUser(QDialog):
    def __init__(self):
        super().__init__()
        self.msg_dict = defaultdict(list)

        self.label = QLabel("New User Name")
        self.contact = QLineEdit()
        self.add_button = QPushButton("Add new user")

        font = QFont()
        font.setPointSize(14) 
        
        self.label.setFont(font)
        self.contact.setFont(font)
        self.add_button.setFont(font)

        self.add_button.clicked.connect(self.add)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.contact)
        layout.addWidget(self.add_button)

        self.setLayout(layout)
        self.setWindowTitle('NEW CONTACT')
        self.setGeometry(200, 200, 400, 400)
    
    def add(self):
        user = self.contact.text()
        if len(user) > 0:
            users.append(user)
            self.label.setText(f'Added new user : {user}')
            self.contact.clear()
    

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.register = Registration()
        self.register.exec()

        if result[0] == True:
            self.msg_dict = defaultdict(list)

            self.contacts = QTextEdit()
            self.contacts.setReadOnly(True)
            self.messages = QTextEdit()
            self.add_user_button = QPushButton("Add new user")
            self.messages.setReadOnly(True)
            self.message = QLineEdit()
            self.send_button = QPushButton("Send")
            
            font = QFont()
            font.setPointSize(14) 
            
            self.contacts.setFont(font)
            self.message.setFont(font)
            self.messages.setFont(font)
            self.send_button.setFont(font)
            self.add_user_button.setFont(font)

            self.send_button.clicked.connect(self.send)
            self.contacts.selectionChanged.connect(self.show_messages)
            self.add_user_button.clicked.connect(self.add_new_user)

            layout = QVBoxLayout()
            layout.addWidget(self.contacts)
            layout.addWidget(self.add_user_button)
            layout.addWidget(self.messages)
            layout.addWidget(self.message)
            layout.addWidget(self.send_button)

            self.setLayout(layout)
            self.setWindowTitle('AIT CHAT 2024')
            self.setGeometry(200, 200, 600, 800)

    def send(self):
        sender = me[0]
        receiver = self.contacts.textCursor().selectedText()
        message = self.message.text()
        if len(receiver) > 0 and len(message) > 0:
            url = 'https://ait23.pythonanywhere.com/addChat'
            data = {'sender': sender, 'receiver': receiver, 'message': message}
            requests.get(url, json= data)
            self.show_messages()
            self.message.clear()

    def show_messages(self):
        sender = me[0]
        receiver = self.contacts.textCursor().selectedText()
        if len(receiver) > 0:
            url = 'https://ait23.pythonanywhere.com/getChat'
            response = requests.get(url, json= {'sender': sender})
            r = response.json().get('response', '').split('\n')
            arr = []
            for i in r:
                if f'{sender}' in i:
                    arr.append(i)
            self.messages.setText('\n'.join(arr))
    
    def add_new_user(self):
        self.new_user = NewUser()
        self.new_user.exec()
        self.contacts.setText('\n'.join(users))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())

    from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QGridLayout
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
import sys

class MovieApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Movie App")
        self.setGeometry(100, 100, 800, 600)
        self.setup_ui()

    def setup_ui(self):
        # Layouts
        main_layout = QVBoxLayout()
        header_layout = QHBoxLayout()
        content_layout = QHBoxLayout()
        footer_layout = QHBoxLayout()

        # Header
        movies_label = QLabel("MOVIES")
        movies_label.setStyleSheet("background-color: #b6a236; font-size: 18px; font-weight: bold; padding: 5px;")
        movies_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        rooms_label = QLabel("ROOMS")
        rooms_label.setStyleSheet("background-color: #b6a236; font-size: 18px; font-weight: bold; padding: 5px;")
        rooms_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        times_label = QLabel("TIMES")
        times_label.setStyleSheet("background-color: #b6a236; font-size: 18px; font-weight: bold; padding: 5px;")
        times_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        header_layout.addWidget(movies_label)
        header_layout.addWidget(rooms_label)
        header_layout.addWidget(times_label)

        # Content
        movie_section = self.create_movie_section()
        room_section = self.create_room_section()
        time_section = self.create_time_section()

        content_layout.addLayout(movie_section)
        content_layout.addLayout(room_section)
        content_layout.addLayout(time_section)

        # Footer
        buy_button = QPushButton("Buy")
        buy_button.setStyleSheet("background-color: #b6a236; font-size: 16px; padding: 10px;")
        movie_info_button = QPushButton("Movie Info")
        movie_info_button.setStyleSheet("background-color: #b6a236; font-size: 16px; padding: 10px;")
        history_button = QPushButton("History")
        history_button.setStyleSheet("background-color: #b6a236; font-size: 16px; padding: 10px;")

        footer_layout.addWidget(buy_button)
        footer_layout.addWidget(movie_info_button)
        footer_layout.addWidget(history_button)

        # Combine layouts
        main_layout.addLayout(header_layout)
        main_layout.addLayout(content_layout)
        main_layout.addLayout(footer_layout)
        self.setLayout(main_layout)

    def create_movie_section(self):
        layout = QVBoxLayout()
        movies = ["MOANA2", "GLADIATOR2", "CAPTAIN AMERICA"]
        for movie in movies:
            label = QLabel(movie)
            label.setStyleSheet("font-size: 16px; font-weight: bold; color: orange;")
            layout.addWidget(label)
        return layout

    def create_room_section(self):
        layout = QVBoxLayout()
        pixmap = QPixmap("moana.jpg")  # Replace with actual path to image
        image_label = QLabel()
        image_label.setPixmap(pixmap.scaled(200, 300, Qt.AspectRatioMode.KeepAspectRatio))
        layout.addWidget(image_label)
        return layout

    def create_time_section(self):
        layout = QVBoxLayout()
        times = ["13:30", "15:20", "17:00", "19:10", "22:35"]
        for time in times:
            label = QLabel(time)
            label.setStyleSheet("font-size: 16px; font-weight: bold;")
            layout.addWidget(label)
        return layout

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MovieApp()
    window.show()
    sys.exit(app.exec())



