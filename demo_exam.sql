import sys
from PySide6.QtWidgets import (
    QApplication, QDialog, QMainWindow, QTableWidgetItem, QMessageBox,
)

import db
from ui_main import Ui_MainWindow
from ui_login import Ui_LoginWindow
from ui_create import Ui_add_product

app = QApplication(sys.argv)

login_win, login_ui = QMainWindow(), Ui_LoginWindow()
login_ui.setupUi(login_win)

list_win, list_ui = QMainWindow(), Ui_MainWindow()
list_ui.setupUi(list_win)

form_win, form_ui = QDialog(), Ui_add_product()
form_ui.setupUi(form_win)

current_id = None


def load_refs():
    form_ui.comboBox.clear()
    for row in db.all("SELECT id, title FROM categories ORDER BY title"):
        form_ui.comboBox.addItem(row["title"], row["id"])

    form_ui.comboBox_2.clear()
    for row in db.all("SELECT id, title FROM suppliers ORDER BY title"):
        form_ui.comboBox_2.addItem(row["title"], row["id"])


def fill_form(p=None):
    form_ui.lineEdit.setText((p["title"] if p else "") or "")
    form_ui.lineEdit_2.setText((p["brand"] if p else "") or "")
    form_ui.textEdit.setPlainText((p["description"] if p else "") or "")
    form_ui.spinBox_2.setValue(float(p["price"]) if p else 0.0)
    form_ui.spinBox.setValue(int(p["count"]) if p else 0)

    i = form_ui.comboBox.findData(p["category_id"]) if p else 0
    form_ui.comboBox.setCurrentIndex(i if i >= 0 else 0)

    i = form_ui.comboBox_2.findData(p["suppliers_id"]) if p else 0
    form_ui.comboBox_2.setCurrentIndex(i if i >= 0 else 0)


def load_products(search=""):
    sql = """
        SELECT p.id, p.title, c.title AS category, s.title AS supplier,
               p.price, p.count
        FROM products p
        LEFT JOIN categories c ON c.id = p.category_id
        LEFT JOIN suppliers s ON s.id = p.suppliers_id
    """
    params = ()

    if search:
        sql += " WHERE p.title LIKE %s"
        params = (f"%{search}%",)

    sql += " ORDER BY p.id"

    try:
        rows = db.all(sql, params)
    except Exception as e:
        QMessageBox.critical(list_win, "Ошибка БД", str(e))
        return

    t = list_ui.tableWidget
    t.setRowCount(len(rows))
    t.setColumnCount(6)
    t.setHorizontalHeaderLabels(
        ["ID", "Название", "Категория", "Поставщик", "Цена", "Кол-во"]
    )

    for r, row in enumerate(rows):
        for c, key in enumerate(
            ("id", "title", "category", "supplier", "price", "count")
        ):
            value = row[key]
            t.setItem(r, c, QTableWidgetItem("" if value is None else str(value)))

    if len(rows) > 0:
        t.selectRow(0)


def login():
    try:
        user = db.one(
            "SELECT id, name AS login, role_id FROM users "
            "WHERE name=%s AND password=%s",
            (
                login_ui.textEdit.toPlainText().strip(),
                login_ui.textEdit_2.toPlainText().strip(),
            ),
        )
    except Exception as e:
        QMessageBox.critical(login_win, "Ошибка БД", str(e))
        return

    if not user:
        QMessageBox.warning(login_win, "Ошибка", "Неверный логин или пароль")
        return

    login_win.close()
    list_win.show()
    load_products()


def register():
    login_value = login_ui.textEdit.toPlainText().strip()
    password = login_ui.textEdit_2.toPlainText().strip()

    if not login_value or not password:
        QMessageBox.warning(login_win, "Ошибка", "Заполни логин и пароль")
        return

    try:
        db.run(
            "INSERT INTO users (name, password, role_id) VALUES (%s, %s, 1)",
            (login_value, password),
        )
        QMessageBox.information(login_win, "Готово", "Пользователь создан")
    except Exception as e:
        QMessageBox.warning(login_win, "Ошибка", str(e))


def open_add():
    global current_id
    current_id = None
    try:
        load_refs()
        fill_form()
    except Exception as e:
        QMessageBox.critical(list_win, "Ошибка", f"Не удалось открыть форму:\n{e}")
        return
    form_win.exec()
    load_products()


def open_edit():
    global current_id
    row = list_ui.tableWidget.currentRow()

    if row < 0:
        QMessageBox.warning(list_win, "Ошибка", "Выбери товар в таблице")
        return

    current_id = int(list_ui.tableWidget.item(row, 0).text())

    try:
        product = db.one("SELECT * FROM products WHERE id=%s", (current_id,))
        if not product:
            QMessageBox.warning(list_win, "Ошибка", "Товар не найден")
            return
        load_refs()
        fill_form(product)
    except Exception as e:
        QMessageBox.critical(list_win, "Ошибка", f"Не удалось открыть товар:\n{e}")
        return

    form_win.exec()
    load_products()


def save_product():
    global current_id

    title = form_ui.lineEdit.text().strip()
    if not title:
        QMessageBox.warning(form_win, "Ошибка", "Введи название")
        return

    category_id = form_ui.comboBox.currentData()
    suppliers_id = form_ui.comboBox_2.currentData()

    if category_id is None or suppliers_id is None:
        QMessageBox.warning(form_win, "Ошибка", "Выбери категорию и поставщика")
        return

    data = (
        title,
        category_id,
        suppliers_id,
        form_ui.spinBox_2.value(),
        form_ui.spinBox.value(),
        form_ui.textEdit.toPlainText().strip(),
        form_ui.lineEdit_2.text().strip(),
    )

    try:
        if current_id is None:
            db.run(
                """INSERT INTO products
                   (title, category_id, suppliers_id, price, count, description, brand)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                data,
            )
        else:
            db.run(
                """UPDATE products SET
                   title=%s, category_id=%s, suppliers_id=%s,
                   price=%s, count=%s, description=%s, brand=%s
                   WHERE id=%s""",
                data + (current_id,),
            )
    except Exception as e:
        QMessageBox.critical(form_win, "Ошибка БД", str(e))
        return

    form_win.accept()


def delete_product():
    row = list_ui.tableWidget.currentRow()

    if row < 0:
        QMessageBox.warning(list_win, "Ошибка", "Выбери товар в таблице")
        return

    product_id = int(list_ui.tableWidget.item(row, 0).text())

    answer = QMessageBox.question(list_win, "Удаление", "Удалить товар?")
    if answer != QMessageBox.StandardButton.Yes:
        return

    try:
        db.run("DELETE FROM products WHERE id=%s", (product_id,))
    except Exception as e:
        QMessageBox.critical(list_win, "Ошибка БД", str(e))
        return

    load_products()


if __name__ == "__main__":
    form_ui.buttonBox.accepted.connect(save_product)
    form_ui.buttonBox.rejected.connect(form_win.reject)

    login_ui.pushButton.clicked.connect(login)
    login_ui.pushButton_2.clicked.connect(register)

    list_ui.Create.clicked.connect(open_add)
    list_ui.Edit.clicked.connect(open_edit)
    list_ui.Delete.clicked.connect(delete_product)
    list_ui.tableWidget.cellDoubleClicked.connect(lambda *_: open_edit())

    login_win.show()
    sys.exit(app.exec())