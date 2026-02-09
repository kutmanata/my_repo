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
        self.setWindowTitle("MOVAIT")
        self.setFixedSize(1000, 750)

        # Задний фон
        self.set_background("image 8.png")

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
                 "Moa 2": {"sessions": ["10:30", "12:45"], "sold": 0, "people": 0},
            "Glador 2": {"sessions": ["11:00", "14:00", "17:30"], "sold": 0, "people": 0},
            "Avar 3": {"sessions": ["12:15", "16:00", "20:00"], "sold": 0, "people": 0},
            "ozen 2": {"sessions": ["14:45", "18:00", "21:30"], "sold": 0, "people": 0},
            "The  King": {"sessions": ["15:30", "19:00", "22:00"], "sold": 0, "people": 0},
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

    def set_background(self, image_path):
        """Фон орнотуу функциясы"""
        self.background = QLabel(self)
        self.background.setPixmap(QPixmap(image_path))
        self.background.setScaledContents(True)
        self.background.setGeometry(0, 0, self.width(), self.height())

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
        """Билет сатып алуу терезесин ачуу."""
        if not self.selected_movie or not self.selected_session:
            QMessageBox.warning(self, "Warning", "Please select a movie and a session!")
            return

        self.buy_window = QDialog(self)
        self.buy_window.setWindowTitle("Select Seats")
        self.buy_window.setFixedSize(600, 400)

        layout = QGridLayout(self.buy_window)
        self.seat_buttons = {}

        for row in range(5):  # 5 катар
            for col in range(8):  # Ар бир катарда 8 орун
                seat_id = f"{chr(65+row)}{col+1}"  # Мисалы, A1, B3
                button = QPushButton(seat_id)
                button.setStyleSheet("background-color: white; font-size: 14px; padding: 5px;")
                button.clicked.connect(lambda checked, s=seat_id: self.select_seat(s))
                layout.addWidget(button, row, col)
                self.seat_buttons[seat_id] = button

        self.selected_seat = None

        buy_button = QPushButton("Buy", self.buy_window)
        buy_button.setStyleSheet("background-color: #908960; color: black; font-size: 16px; font-weight: bold;")
        buy_button.clicked.connect(self.confirm_purchase)
        layout.addWidget(buy_button, 6, 3, 1, 2)  # Акыркы катарда жайгаштырылат

        self.buy_window.exec()

    def select_seat(self, seat_id):
        """Көрүүчүнүн тандаган ордун белгилөө."""
        if self.selected_seat:
            self.seat_buttons[self.selected_seat].setStyleSheet("background-color: white; font-size: 14px; padding: 5px;")
        self.selected_seat = seat_id
        self.seat_buttons[seat_id].setStyleSheet("background-color: red; font-size: 14px; padding: 5px;")

    def confirm_purchase(self):
        """Бронь кылынган ордун ырастоо."""
        if not self.selected_seat:
            QMessageBox.warning(self, "Warning", "Please select a seat!")
            return

        QMessageBox.information(self, "Success", f"Seat {self.selected_seat} booked successfully!")
        self.history.append({
            "movie": self.selected_movie,
            "session": self.selected_session,
            "seat": self.selected_seat,
            "client": self.client_name,
            "date": QDate.currentDate().toString("dd/MM/yyyy"),
        })
        self.buy_window.accept()

    def open_movie_info_window(self):
        """Movie Info терезесин ачуу."""
        self.movie_info_window = QDialog(self)
        self.movie_info_window.setWindowTitle("Movie Info")
        self.movie_info_window.setFixedSize(600, 400)

        layout = QVBoxLayout(self.movie_info_window)

        for movie, data in self.movie_data.items():
            label = QLabel(f"Movie: {movie}, Sessions: {', '.join(data['sessions'])}")
            label.setStyleSheet("font-size: 16px; color: black;")
            layout.addWidget(label)

        self.movie_info_window.exec()

    def open_history_window(self):
        """Тарых терезесин ачуу."""
        self.history_window = QDialog(self)
        self.history_window.setWindowTitle("History")
        self.history_window.setFixedSize(600, 400)

        layout = QVBoxLayout(self.history_window)

        table = QTableWidget(len(self.history), 5, self.history_window)
        table.setHorizontalHeaderLabels(["Client", "Movie", "Session", "Seat", "Date"])
        table.horizontalHeader().setStretchLastSection(True)

        for row, record in enumerate(self.history):
            table.setItem(row, 0, QTableWidgetItem(record["client"]))
            table.setItem(row, 1, QTableWidgetItem(record["movie"]))
            table.setItem(row, 2, QTableWidgetItem(record["session"]))
            table.setItem(row, 3, QTableWidgetItem(record["seat"]))
            table.setItem(row, 4, QTableWidgetItem(record["date"]))

        layout.addWidget(table)
        self.history_window.exec()

    def open_add_window(self):
        """Кино жана сеанс кошуу терезесин ачуу."""
        self.add_window = QDialog(self)
        self.add_window.setWindowTitle("Add Movie")
        self.add_window.setFixedSize(400, 300)

        layout = QVBoxLayout(self.add_window)

        self.movie_name_input = QLineEdit(self.add_window)
        self.movie_name_input.setPlaceholderText("Enter movie name")
        layout.addWidget(self.movie_name_input)

        self.session_input = QLineEdit(self.add_window)
        self.session_input.setPlaceholderText("Enter sessions (comma-separated)")
        layout.addWidget(self.session_input)

        self.add_movie_button = QPushButton("Add Movie", self.add_window)
        self.add_movie_button.clicked.connect(self.add_movie)
        layout.addWidget(self.add_movie_button)

        self.add_window.exec()

    def add_movie(self):
        """Жаңы кино жана сеанс кошуу."""
        movie_name = self.movie_name_input.text().strip()
        sessions = self.session_input.text().strip().split(",")

        if movie_name and sessions:
            self.movie_data[movie_name] = {"sessions": sessions, "sold": 0, "people": 0}

            movie_label = QPushButton(movie_name)
            movie_label.setStyleSheet("color:black; font-size: 20px; padding: 10px; background-color: #908960; margin-bottom: 10px;")
            movie_label.clicked.connect(lambda checked, m=movie_name: self.show_sessions(m))
            self.movies_list.addWidget(movie_label)

            QMessageBox.information(self.add_window, "Success", f"Movie '{movie_name}' added with sessions: {', '.join(sessions)}")
            self.add_window.accept()
        else:
            QMessageBox.warning(self.add_window, "Error", "Please fill all fields!")


if __name__ == "__main__":
    app = QApplication([])
    window = CinemaApp()
    window.show()
    app.exec()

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
        self.setWindowTitle("MOVAIT")
        self.setFixedSize(1000, 750)

        # Задний фон
        self.set_background("image 8.png")

        # Movie Title
        self.title_label = QLabel("Movies", self)
        self.title_label.setStyleSheet("font-size: 30px; font-weight: bold; color: white;")
        self.title_label.move(40, 20)

        # Add Button
        self.add_button = QPushButton("Add+", self)
        self.add_button.setStyleSheet("background-color: #4CAF50; color: white; font-size: 14px;")
        self.add_button.setGeometry(850, 20, 100, 40)
        self.add_button.clicked.connect(self.add_movie)

        # Movie List Layout
        self.movie_list_layout = QVBoxLayout()
        self.movie_list_widget = QWidget(self)
        self.movie_list_widget.setLayout(self.movie_list_layout)
        self.movie_scroll_area = QScrollArea(self)
        self.movie_scroll_area.setWidget(self.movie_list_widget)
        self.movie_scroll_area.setGeometry(40, 70, 900, 500)

        # History button
        self.history_button = QPushButton("History", self)
        self.history_button.setStyleSheet("background-color: #f44336; color: white; font-size: 14px;")
        self.history_button.setGeometry(850, 600, 100, 40)
        self.history_button.clicked.connect(self.show_history)

        self.movies = []
        self.history = []

    def set_background(self, image_path):
        # Set the background image for the main window
        background = QPixmap(image_path)
        background = background.scaled(self.size(), Qt.AspectRatioMode.KeepAspectRatio)
        self.setStyleSheet(f"background-image: url({image_path});")

    def add_movie(self):
        # Create a dialog to add a movie
        dialog = QDialog(self)
        dialog.setWindowTitle("Add Movie")
        dialog.setFixedSize(400, 300)

        layout = QVBoxLayout(dialog)

        self.movie_name_input = QLineEdit(dialog)
        self.movie_name_input.setPlaceholderText("Enter movie name")
        layout.addWidget(self.movie_name_input)

        self.movie_date_input = QCalendarWidget(dialog)
        layout.addWidget(self.movie_date_input)

        self.movie_seats_input = QComboBox(dialog)
        self.movie_seats_input.addItems([str(i) for i in range(1, 11)])  # Number of seats
        layout.addWidget(self.movie_seats_input)

        self.add_button_dialog = QPushButton("Add Movie", dialog)
        self.add_button_dialog.clicked.connect(self.save_movie)
        layout.addWidget(self.add_button_dialog)

        dialog.exec()

    def save_movie(self):
        movie_name = self.movie_name_input.text()
        movie_date = self.movie_date_input.selectedDate().toString(Qt.DateFormat.ISODate)
        seats = int(self.movie_seats_input.currentText())

        if movie_name:
            movie = {
                "name": movie_name,
                "date": movie_date,
                "seats": seats
            }
            self.movies.append(movie)
            self.update_movie_list()
            self.history.append(movie)  # Save to history
            self.history_button.setText(f"History ({len(self.history)})")
            self.movie_name_input.clear()
        else:
            QMessageBox.warning(self, "Error", "Please enter a valid movie name.")

    def update_movie_list(self):
        # Clear existing list
        for i in reversed(range(self.movie_list_layout.count())):
            widget = self.movie_list_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        # Populate list with movies
        for movie in self.movies:
            movie_label = QLabel(f"{movie['name']} - {movie['date']} ({movie['seats']} seats)", self)
            self.movie_list_layout.addWidget(movie_label)

    def show_history(self):
        # Show the history of movies
        dialog = QDialog(self)
        dialog.setWindowTitle("History")
        dialog.setFixedSize(500, 400)

        history_layout = QVBoxLayout(dialog)

        history_table = QTableWidget(dialog)
        history_table.setColumnCount(3)
        history_table.setHorizontalHeaderLabels(["Movie Name", "Date", "Seats"])
        history_table.setRowCount(len(self.history))

        for row, movie in enumerate(self.history):
            history_table.setItem(row, 0, QTableWidgetItem(movie["name"]))
            history_table.setItem(row, 1, QTableWidgetItem(movie["date"]))
            history_table.setItem(row, 2, QTableWidgetItem(str(movie["seats"])))

        history_layout.addWidget(history_table)

        dialog.exec()

    def closeEvent(self, event):
        # Ask for confirmation before closing the app
        reply = QMessageBox.question(self, 'Quit', 'Are you sure you want to quit?',
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                                     QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()


if __name__ == "__main__":
    app = QApplication([])
    window = CinemaApp()
    window.show()
    app.exec()
