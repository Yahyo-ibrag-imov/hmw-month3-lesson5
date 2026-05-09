import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QLineEdit, QComboBox,
    QPushButton, QMessageBox
)

class MovieDB:
    def __init__(self, db_name="movies.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                year INTEGER NOT NULL
            )
        """)
        self.conn.commit()

    def add(self, title, genre, year):
        self.cursor.execute(
            "INSERT INTO movies (title, genre, year) VALUES (?, ?, ?)",
            (title, genre, year)
        )
        self.conn.commit()

    def get_all(self):
        self.cursor.execute("SELECT title, genre, year FROM movies")
        return self.cursor.fetchall()

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.db = MovieDB()

        self.setWindowTitle("Movies Database")
        self.setGeometry(200, 200, 500, 400)

        self.layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Title", "Genre", "Year"])

        self.layout.addWidget(self.table)

        form_layout = QHBoxLayout()

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Movie title")

        self.genre_input = QComboBox()
        self.genre_input.addItems(["Action", "Drama", "Comedy", "Horror", "Sci-Fi"])

        self.year_input = QLineEdit()
        self.year_input.setPlaceholderText("Year")

        self.add_btn = QPushButton("Добавить")
        self.add_btn.clicked.connect(self.add_movie)

        form_layout.addWidget(self.title_input)
        form_layout.addWidget(self.genre_input)
        form_layout.addWidget(self.year_input)
        form_layout.addWidget(self.add_btn)

        self.layout.addLayout(form_layout)

        self.setLayout(self.layout)

        self.load_data()

    def load_data(self):
        data = self.db.get_all()
        self.table.setRowCount(0)

        for row_number, row_data in enumerate(data):
            self.table.insertRow(row_number)
            for column_number, value in enumerate(row_data):
                self.table.setItem(row_number, column_number, QTableWidgetItem(str(value)))

    def add_movie(self):
        title = self.title_input.text().strip()
        genre = self.genre_input.currentText()
        year = self.year_input.text().strip()

        if not title or not year:
            QMessageBox.critical(self, "Ошибка", "Все поля должны быть заполнены")
            return

        if not year.isdigit():
            QMessageBox.critical(self, "Ошибка", "Год должен быть числом")
            return

        self.db.add(title, genre, int(year))

        self.title_input.clear()
        self.year_input.clear()

        self.load_data()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec())
