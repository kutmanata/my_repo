from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QWidget, QScrollArea, QDialog, QMessageBox, QTableWidget,
    QTableWidgetItem, QGridLayout, QCalendarWidget, QLineEdit, QComboBox
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QDate


class CinemaApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cinema App")
        self.setFixedSize(1000, 750)

        # Задний фон
        self.background = QLabel(self)
        self.background.setPixmap(QPixmap("image 8.png"))
        self.background.setScaledContents(True)
        self.background.setGeometry(0, 0, self.width(), self.height())

        # Movie Title
        self.title_label = QLabel("Movies", self)
        self.title_label.setStyleSheet("color: white; font-size: 60px; font-weight: bold;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setGeometry(400, 20, 224, 50)

        # Кино жана сеанс колонкалары
        self.movies_and_sessions = QWidget(self)
        self.movies_and_sessions.setGeometry(150, 100, 700, 400)
        layout = QHBoxLayout(self.movies_and_sessions)

        # Сол колонка: кинолордун аттары (скролл менен)
        self.movies_scroll = QScrollArea(self)
        self.movies_scroll.setStyleSheet("background-color: rgba(0, 0, 0, 0.5); border-radius: 10px;")
        self.movies_scroll.setWidgetResizable(True)

        self.movies_widget = QWidget()
        self.movies_list = QVBoxLayout(self.movies_widget)
        self.movie_data = {
            "Moana 2": {"sessions": ["10:30", "12:45"], "sold": 0, "people": 0},
            "Gladiator 2": {"sessions": ["11:00", "14:00", "17:30"], "sold": 0, "people": 0},
            "Avatar 3": {"sessions": ["12:15", "16:00", "20:00"], "sold": 0, "people": 0},
            "Frozen 2": {"sessions": ["14:45", "18:00", "21:30"], "sold": 0, "people": 0},
            "The Lion King": {"sessions": ["15:30", "19:00", "22:00"], "sold": 0, "people": 0},
            "Munarbek 2": {"sessions": ["10:30", "12:45"], "sold": 0, "people": 0},
        }
        self.movie_labels = []
        for movie in self.movie_data.keys():
            movie_label = QPushButton(movie)
            movie_label.setStyleSheet("color:black; font-size: 20px; padding: 10px; background-color: #908960; margin-bottom: 10px;")
            movie_label.clicked.connect(lambda checked, m=movie: self.show_sessions(m))
            self.movie_labels.append(movie_label)
            self.movies_list.addWidget(movie_label)
        self.movies_widget.setLayout(self.movies_list)
        self.movies_scroll.setWidget(self.movies_widget)

        # Оң колонка: сеанстар (скролл менен)
        self.sessions_scroll = QScrollArea(self)
        self.sessions_scroll.setStyleSheet("background-color: rgba(0, 0, 0, 0.5); border-radius: 10px;")
        self.sessions_scroll.setWidgetResizable(True)

        self.sessions_widget = QWidget()
        self.sessions_list = QVBoxLayout(self.sessions_widget)
        self.session_labels = []

        for session in self.movie_data["Moana 2"]["sessions"]:
            session_label = QPushButton(session)
            session_label.setStyleSheet("color: black; font-size: 20px; padding: 10px; background-color: #908960; margin-bottom: 10px;")
            session_label.clicked.connect(lambda checked, s=session: self.select_session(s))
            self.session_labels.append(session_label)
            self.sessions_list.addWidget(session_label)
        self.sessions_widget.setLayout(self.sessions_list)
        self.sessions_scroll.setWidget(self.sessions_widget)

        layout.addWidget(self.movies_scroll)
        layout.addWidget(self.sessions_scroll)

        # Төмөнкү кнопкалар
        self.buy_button = QPushButton("Buy", self)
        self.buy_button.setGeometry(200, 550, 120, 50)
        self.buy_button.setStyleSheet("background-color: #908960; color: black; font-size: 16px; font-weight: bold;")
        self.buy_button.clicked.connect(self.open_buy_window)

        self.movie_info_button = QPushButton("Movie Info", self)
        self.movie_info_button.setGeometry(370, 600, 120, 50)
        self.movie_info_button.setStyleSheet("background-color: #908960; color: black; font-size: 16px; font-weight: bold;")
        self.movie_info_button.clicked.connect(self.open_movie_info_window)

        self.history_button = QPushButton("History", self)
        self.history_button.setGeometry(540, 550, 120, 50)
        self.history_button.setStyleSheet("background-color: #908960; color: black; font-size: 16px; font-weight: bold;")
        self.history_button.clicked.connect(self.open_history_window)

        self.add_button = QPushButton("Add+", self)
        self.add_button.setGeometry(710, 600, 120, 50)
        self.add_button.setStyleSheet("background-color: #908960; color: black; font-size: 16px; font-weight: bold;")
        self.add_button.clicked.connect(self.open_add_window)

        self.selected_movie = None
        self.selected_session = None
        self.history = []  # История үчүн
        self.client_name = "User"  # Логин аркылуу ат автоматтык алынат

    def show_sessions(self, movie):
        """Кинону басканда тиешелүү сеанстарды көрсөтүү."""
        self.selected_movie = movie
        for label in self.session_labels:
            label.setParent(None)
        self.session_labels.clear()

        for session in self.movie_data[movie]["sessions"]:
            session_label = QPushButton(session)
            session_label.setStyleSheet("color: black; font-size: 20px; padding: 10px; background-color: #908960; margin-bottom: 10px;")
            session_label.clicked.connect(lambda checked, s=session: self.select_session(s))
            self.session_labels.append(session_label)
            self.sessions_list.addWidget(session_label)

    def select_session(self, session):
        self.selected_session = session

    def open_buy_window(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Buy Ticket")
        dialog.setFixedSize(500, 400)

        layout = QVBoxLayout(dialog)
        client_label = QLabel(f"Client Name: {self.client_name}")
        self.client_input = QLineEdit()
        layout.addWidget(client_label)

        seat_layout = QGridLayout()
        self.seats = {}

        for row in range(5):
            for col in range(9):
                seat = QPushButton(f"{chr(65+row)}{col+1}")
                seat.setStyleSheet("background-color: white; color: black;")
                seat.clicked.connect(lambda checked, btn=seat: self.toggle_seat(btn))
                self.seats[seat.text()] = seat
                seat_layout.addWidget(seat, row, col)

        layout.addLayout(seat_layout)
        buy_button = QPushButton("Buy")
        buy_button.clicked.connect(lambda: self.confirm_purchase(dialog))
        layout.addWidget(buy_button)

        dialog.setLayout(layout)
        dialog.exec()

    def toggle_seat(self, btn):
        if btn.styleSheet() == "background-color: white; color: black;":
            btn.setStyleSheet("background-color: red; color: white;")
        else:
            btn.setStyleSheet("background-color: white; color: black;")

    def confirm_purchase(self, dialog):
        purchased = [seat for seat, btn in self.seats.items() if btn.styleSheet() == "background-color: red; color: white;"]
        if purchased:
            for seat in purchased:
                self.seats[seat].setEnabled(False)
            self.movie_data[self.selected_movie]["sold"] += len(purchased)
            self.movie_data[self.selected_movie]["people"] += 1
            self.history.append({
                "client": self.client_name,
                "movie": self.selected_movie,
                "session": self.selected_session,
                "seats": purchased,
                "date": QDate.currentDate().toString("dd/MM/yyyy"),
            })
            dialog.accept()
        else:
            QMessageBox.warning(self, "Error", "No seats selected!")

    def open_history_window(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("History")
        dialog.setFixedSize(600, 400)

        layout = QVBoxLayout(dialog)

        search_layout = QHBoxLayout()
        search_label = QLabel("Search Client:")
        self.search_input = QLineEdit()
        self.search_input.textChanged.connect(self.filter_history)
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_input)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Client", "Movie", "Session", "Seats", "Date"])
        self.update_history_table()

        layout.addLayout(search_layout)
        layout.addWidget(self.table)
        dialog.setLayout(layout)

        dialog.exec()

    def update_history_table(self):
        self.table.setRowCount(len(self.history))
        for row, record in enumerate(self.history):
            self.table.setItem(row, 0, QTableWidgetItem(record["client"]))
            self.table.setItem(row, 1, QTableWidgetItem(record["movie"]))
            self.table.setItem(row, 2, QTableWidgetItem(record["session"]))
            self.table.setItem(row, 3, QTableWidgetItem(", ".join(record["seats"])))
            self.table.setItem(row, 4, QTableWidgetItem(record["date"]))

    def filter_history(self):
        search_term = self.search_input.text().lower()
        filtered_history = [record for record in self.history if search_term in record["client"].lower()]
        self.table.setRowCount(len(filtered_history))

        for row, record in enumerate(filtered_history):
            self.table.setItem(row, 0, QTableWidgetItem(record["client"]))
            self.table.setItem(row, 1, QTableWidgetItem(record["movie"]))
            self.table.setItem(row, 2, QTableWidgetItem(record["session"]))
            self.table.setItem(row, 3, QTableWidgetItem(", ".join(record["seats"])))
            self.table.setItem(row, 4, QTableWidgetItem(record["date"]))

    def open_movie_info_window(self):
            dialog = QDialog(self)
            dialog.setWindowTitle("Movie Info")
            dialog.setFixedSize(500, 400)

            layout = QVBoxLayout(dialog)

            movie_combo = QComboBox()
            movie_combo.addItems(self.movie_data.keys())  # Кино тизмесин кошуу
            layout.addWidget(movie_combo)

            session_combo = QComboBox()
            layout.addWidget(session_combo)

            # Кино тандалганда сеанс тизмесин жаңыртуу
            movie_combo.currentTextChanged.connect(lambda: self.update_movie_info(movie_combo, session_combo))

            # Кино жана сеанс жөнүндө маалымат
            info_label = QLabel("Select a movie and session to see details")
            layout.addWidget(info_label)

            # "Back" кнопкасы
            back_button = QPushButton("Back")
            back_button.setStyleSheet("background-color: #908960; color: black; font-size: 16px; font-weight: bold;")
            back_button.clicked.connect(dialog.reject)
            layout.addWidget(back_button)

            dialog.setLayout(layout)
            dialog.exec()

    def update_movie_info(self, movie_combo, session_combo):
        selected_movie = movie_combo.currentText()
        if selected_movie:
            session_combo.clear()
            session_combo.addItems(self.movie_data[selected_movie]["sessions"])
            selected_session = session_combo.currentText()

            # Жалпы орундардын саны жана сатылган билеттердин саны
            total_seats = 50  # Жалпы орундар (биз муну түзмө-түз белгилейбиз)
            sold_tickets = self.movie_data[selected_movie]["sold"]

            # Сатылган билеттердин санын көрсөтүү
            sold_info = f"{sold_tickets} out of {total_seats} tickets have been sold"

            # Кино тууралуу маалыматты көрсөтүү
            movie_description = f"Description for {selected_movie} goes here. This movie is fantastic!"  # Текст жөнөтүү

            # People: [User Name] деген форматта колдонуучунун атын көрсөтүү
            people_info = f"People: {self.client_name}"

            # Маалыматты көрсөтүү
            info_message = f"Movie: {selected_movie}\nSession: {selected_session}\n{sold_info}\n\n{movie_description}\n{people_info}"

            # Инфо диалогун ачуу
            QMessageBox.information(self, "Movie Info", info_message)


    def update_movie_info(self, movie_combo, session_combo):
        selected_movie = movie_combo.currentText()
        if selected_movie:
            session_combo.clear()
            session_combo.addItems(self.movie_data[selected_movie]["sessions"])
            selected_session = session_combo.currentText()
            sold_tickets = self.movie_data[selected_movie]["sold"]
            total_sessions = len(self.movie_data[selected_movie]["sessions"])

            info_message = f"Movie: {selected_movie}\nSold Tickets: {sold_tickets}/{total_sessions}\nSession: {selected_session}"
            QMessageBox.information(self, "Movie Info", info_message)
            

    def open_add_window(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Add Movie")
        dialog.setFixedSize(500, 300)

        layout = QVBoxLayout(dialog)

        movie_label = QLabel("Movie Name:")
        movie_input = QLineEdit()
        layout.addWidget(movie_label)
        layout.addWidget(movie_input)

        session_label = QLabel("Session Times (comma separated):")
        session_input = QLineEdit()
        layout.addWidget(session_label)
        layout.addWidget(session_input)

        add_button = QPushButton("Add Movie")
        add_button.clicked.connect(lambda: self.add_movie(movie_input.text(), session_input.text()))
        layout.addWidget(add_button)

        dialog.setLayout(layout)
        dialog.exec()

    def add_movie(self, movie_name, session_times):
        if movie_name and session_times:
            sessions = session_times.split(",")
            self.movie_data[movie_name] = {"sessions": [s.strip() for s in sessions], "sold": 0, "people": 0}
            self.update_movie_list()
            QMessageBox.information(self, "Success", f"Movie {movie_name} added successfully!")
        else:
            QMessageBox.warning(self, "Error", "Please provide both movie name and session times.")

    def update_movie_list(self):
        for label in self.movie_labels:
            label.setParent(None)
        self.movie_labels.clear()

        for movie in self.movie_data.keys():
            movie_label = QPushButton(movie)
            movie_label.setStyleSheet("color:black; font-size: 20px; padding: 10px; background-color: #908960; margin-bottom: 10px;")
            movie_label.clicked.connect(lambda checked, m=movie: self.show_sessions(m))
            self.movie_labels.append(movie_label)
            self.movies_list.addWidget(movie_label)
            

if __name__ == "__main__":
    app = QApplication([])
    window = CinemaApp()
    window.show()
    app.exec()




# from PyQt6 import QtWidgets, QtGui, QtCore
# from datetime import datetime

# class CinemaApp(QtWidgets.QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Cinema Booking System")
#         self.setGeometry(100, 100, 800, 600)

#         self.users = {}  # Stores user data as {'username': 'password'}
#         self.current_user = ""
#         self.bookings = []  # Stores booking history

#         self.init_ui()

#     def init_ui(self):
#         self.central_widget = QtWidgets.QStackedWidget()
#         self.setCentralWidget(self.central_widget)

#         self.login_page()

#     def login_page(self):
#         self.login_widget = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout()

#         label = QtWidgets.QLabel("<h1>Cinema Login</h1>")
#         layout.addWidget(label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)

#         self.username_input = QtWidgets.QLineEdit()
#         self.username_input.setPlaceholderText("Username")
#         layout.addWidget(self.username_input)

#         self.password_input = QtWidgets.QLineEdit()
#         self.password_input.setPlaceholderText("Password")
#         self.password_input.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
#         layout.addWidget(self.password_input)

#         login_button = QtWidgets.QPushButton("Log in")
#         login_button.clicked.connect(self.login)
#         layout.addWidget(login_button)

#         signup_button = QtWidgets.QPushButton("Sign up")
#         signup_button.clicked.connect(self.signup_page)
#         layout.addWidget(signup_button)

#         self.login_widget.setLayout(layout)
#         self.central_widget.addWidget(self.login_widget)
#         self.central_widget.setCurrentWidget(self.login_widget)

#     def signup_page(self):
#         self.signup_widget = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout()

#         label = QtWidgets.QLabel("<h1>Sign Up</h1>")
#         layout.addWidget(label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)

#         self.signup_username_input = QtWidgets.QLineEdit()
#         self.signup_username_input.setPlaceholderText("Username")
#         layout.addWidget(self.signup_username_input)

#         self.signup_password_input = QtWidgets.QLineEdit()
#         self.signup_password_input.setPlaceholderText("Password")
#         self.signup_password_input.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
#         layout.addWidget(self.signup_password_input)

#         self.verify_password_input = QtWidgets.QLineEdit()
#         self.verify_password_input.setPlaceholderText("Verify Password")
#         self.verify_password_input.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
#         layout.addWidget(self.verify_password_input)

#         captcha_label = QtWidgets.QLabel("Captcha: Type 1234")
#         layout.addWidget(captcha_label)

#         self.captcha_input = QtWidgets.QLineEdit()
#         self.captcha_input.setPlaceholderText("Enter captcha")
#         layout.addWidget(self.captcha_input)

#         register_button = QtWidgets.QPushButton("Register")
#         register_button.clicked.connect(self.register)
#         layout.addWidget(register_button)

#         back_button = QtWidgets.QPushButton("Back")
#         back_button.clicked.connect(lambda: self.central_widget.setCurrentWidget(self.login_widget))
#         layout.addWidget(back_button)

#         self.signup_widget.setLayout(layout)
#         self.central_widget.addWidget(self.signup_widget)
#         self.central_widget.setCurrentWidget(self.signup_widget)

#     def movies_page(self):
#         self.movies_widget = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout()

#         label = QtWidgets.QLabel("<h1>Movies</h1>")
#         layout.addWidget(label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)

#         self.movie_combo = QtWidgets.QComboBox()
#         self.movie_combo.addItems(["Moana", "Gladiator 2"])
#         layout.addWidget(self.movie_combo)

#         self.time_combo = QtWidgets.QComboBox()
#         self.time_combo.addItems(["10:30", "13:30", "16:00", "18:30"])
#         layout.addWidget(self.time_combo)

#         buy_button = QtWidgets.QPushButton("Buy")
#         buy_button.clicked.connect(self.seat_selection_page)
#         layout.addWidget(buy_button)

#         info_button = QtWidgets.QPushButton("Movie Info")
#         info_button.clicked.connect(self.movie_info_page)
#         layout.addWidget(info_button)

#         history_button = QtWidgets.QPushButton("History")
#         history_button.clicked.connect(self.history_page)
#         layout.addWidget(history_button)

#         self.movies_widget.setLayout(layout)
#         self.central_widget.addWidget(self.movies_widget)
#         self.central_widget.setCurrentWidget(self.movies_widget)

#     def seat_selection_page(self):
#         self.seats_widget = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout()

#         label = QtWidgets.QLabel("<h1>Select Seats</h1>")
#         layout.addWidget(label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)

#         self.seat_buttons = []
#         seat_layout = QtWidgets.QGridLayout()
#         self.seats = [[False for _ in range(9)] for _ in range(5)]

#         for i in range(5):
#             row_buttons = []
#             for j in range(9):
#                 button = QtWidgets.QPushButton(f"{chr(65+i)}{j+1}")
#                 button.setCheckable(True)
#                 button.clicked.connect(lambda _, x=i, y=j: self.toggle_seat(x, y))
#                 seat_layout.addWidget(button, i, j)
#                 row_buttons.append(button)
#             self.seat_buttons.append(row_buttons)

#         layout.addLayout(seat_layout)

#         confirm_button = QtWidgets.QPushButton("Confirm")
#         confirm_button.clicked.connect(self.confirm_seats)
#         layout.addWidget(confirm_button)

#         back_button = QtWidgets.QPushButton("Back")
#         back_button.clicked.connect(self.movies_page)
#         layout.addWidget(back_button)

#         self.seats_widget.setLayout(layout)
#         self.central_widget.addWidget(self.seats_widget)
#         self.central_widget.setCurrentWidget(self.seats_widget)

#     def toggle_seat(self, row, col):
#         self.seats[row][col] = not self.seats[row][col]

#     def confirm_seats(self):
#         movie = self.movie_combo.currentText()
#         time = self.time_combo.currentText()
#         date = datetime.now().strftime("%d-%m-%Y")
#         selected_seats = [f"{chr(65+i)}{j+1}" for i in range(5) for j in range(9) if self.seats[i][j]]

#         if not selected_seats:
#             QtWidgets.QMessageBox.warning(self, "Error", "No seats selected")
#             return

#         for seat in selected_seats:
#             self.bookings.append({
#                 "client": self.current_user,
#                 "movie": movie,
#                 "time": time,
#                 "place": seat,
#                 "date": date
#             })

#         QtWidgets.QMessageBox.information(self, "Success", f"Tickets purchased for {', '.join(selected_seats)}")
#         self.movies_page()

#     def history_page(self):
#         self.history_widget = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout()

#         label = QtWidgets.QLabel("<h1>History</h1>")
#         layout.addWidget(label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)

#         history_table = QtWidgets.QTableWidget()
#         history_table.setColumnCount(5)
#         history_table.setHorizontalHeaderLabels(["Client", "Movie", "Time", "Place", "Date"])
#         history_table.setRowCount(len(self.bookings))

#         for row, booking in enumerate(self.bookings):
#             history_table.setItem(row, 0, QtWidgets.QTableWidgetItem(booking["client"]))
#             history_table.setItem(row, 1, QtWidgets.QTableWidgetItem(booking["movie"]))
#             history_table.setItem(row, 2, QtWidgets.QTableWidgetItem(booking["time"]))
#             history_table.setItem(row, 3, QtWidgets.QTableWidgetItem(booking["place"]))
#             history_table.setItem(row, 4, QtWidgets.QTableWidgetItem(booking["date"]))

#         layout.addWidget(history_table)

#         back_button = QtWidgets.QPushButton("Back")
#         back_button.clicked.connect(self.movies_page)
#         layout.addWidget(back_button)

#         self.history_widget.setLayout(layout)
#         self.central_widget.addWidget(self.history_widget)
#         self.central_widget.setCurrentWidget(self.history_widget)

#     def movie_info_page(self):
#         self.info_widget = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout()

#         label = QtWidgets.QLabel("<h1>Movie Info</h1>")
#         layout.addWidget(label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)

#         movie = self.movie_combo.currentText()
#         sold_tickets = sum(1 for b in self.bookings if b["movie"] == movie)
#         total_tickets = 45

#         layout.addWidget(QtWidgets.QLabel(f"<b>Movie Name:</b> {movie}"))
#         layout.addWidget(QtWidgets.QLabel(f"<b>Sold Tickets:</b> {sold_tickets}/{total_tickets}"))
#         layout.addWidget(QtWidgets.QLabel(f"<b>Showtime:</b> {self.time_combo.currentText()}"))

#         back_button = QtWidgets.QPushButton("Back")
#         back_button.clicked.connect(self.movies_page)
#         layout.addWidget(back_button)

#         self.info_widget.setLayout(layout)
#         self.central_widget.addWidget(self.info_widget)
#         self.central_widget.setCurrentWidget(self.info_widget)

#     def login(self):
#         username = self.username_input.text()
#         password = self.password_input.text()

#         if username in self.users and self.users[username] == password:
#             self.current_user = username
#             self.movies_page()
#         else:
#             QtWidgets.QMessageBox.warning(self, "Error", "Invalid username or password")

#     def register(self):
#         username = self.signup_username_input.text()
#         password = self.signup_password_input.text()
#         verify_password = self.verify_password_input.text()
#         captcha = self.captcha_input.text()

#         if not username or not password or not verify_password or not captcha:
#             QtWidgets.QMessageBox.warning(self, "Error", "All fields are required")
#             return
#         if password != verify_password:
#             QtWidgets.QMessageBox.warning(self, "Error", "Passwords do not match")
#             return
#         if captcha != "1234":
#             QtWidgets.QMessageBox.warning(self, "Error", "Captcha is incorrect")
#             return
#         if username in self.users:
#             QtWidgets.QMessageBox.warning(self, "Error", "Username already exists")
#             return

#         self.users[username] = password
#         QtWidgets.QMessageBox.information(self, "Success", "Registration successful")
#         self.central_widget.setCurrentWidget(self.login_widget)

# if __name__ == "__main__":
#     import sys
#     app = QtWidgets.QApplication(sys.argv)
#     window = CinemaApp()
#     window.show()
#     sys.exit(app.exec())
