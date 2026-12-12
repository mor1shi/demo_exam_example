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

    rows = db.all(sql, params)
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

    if rows:
        t.selectRow(0)


def login():
    user = db.one(
        "SELECT id, name, role_id FROM users "
        "WHERE name=%s AND password=%s",
        (
            login_ui.textEdit.text().strip(),
            login_ui.textEdit_2.text().strip(),
        ),
    )

    if not user:
        QMessageBox.warning(login_win, "Ошибка", "Неверный логин или пароль")
        return

    login_win.close()
    list_win.show()
    load_products()


def register():
    login_value = login_ui.textEdit.text().strip()
    password = login_ui.textEdit_2.text().strip()

    if not login_value or not password:
        QMessageBox.warning(login_win, "Ошибка", "Заполни логин и пароль")
        return

    try:
        role = db.one("SELECT id FROM role ORDER BY id LIMIT 1")
        role_id = role["id"] if role else 1
        db.run(
            "INSERT INTO users (name, password, role_id) VALUES (%s, %s, %s)",
            (login_value, password, role_id),
        )
        QMessageBox.information(login_win, "Готово", "Пользователь создан")
    except Exception as e:
        QMessageBox.warning(login_win, "Ошибка", str(e))


def open_add():
    global current_id
    current_id = None
    load_refs()
    fill_form()
    form_win.show()


def open_edit():
    global current_id
    row = list_ui.tableWidget.currentRow()

    if row < 0:
        QMessageBox.warning(list_win, "Ошибка", "Выбери товар в таблице")
        return

    current_id = int(list_ui.tableWidget.item(row, 0).text())
    product = db.one("SELECT * FROM products WHERE id=%s", (current_id,))

    if product:
        load_refs()
        fill_form(product)
        form_win.show()


def save_product():
    title = form_ui.lineEdit.text().strip()

    if not title:
        QMessageBox.warning(form_win, "Ошибка", "Введи название")
        return

    data = (
        title,
        form_ui.comboBox.currentData(),
        form_ui.comboBox_2.currentData(),
        form_ui.spinBox_2.value(),
        form_ui.spinBox.value(),
        form_ui.textEdit.toPlainText().strip(),
        form_ui.lineEdit_2.text().strip(),
    )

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

    form_win.close()
    load_products()


def delete_product():
    row = list_ui.tableWidget.currentRow()

    if row < 0:
        QMessageBox.warning(list_win, "Ошибка", "Выбери товар в таблице")
        return

    product_id = int(list_ui.tableWidget.item(row, 0).text())

    answer = QMessageBox.question(
        list_win, "Удаление", "Удалить товар?"
    )

    if answer != QMessageBox.StandardButton.Yes:
        return

    db.run("DELETE FROM products WHERE id=%s", (product_id,))
    load_products()


if __name__ == "__main__":
    form_ui.buttonBox.accepted.connect(save_product)
    form_ui.buttonBox.rejected.connect(form_win.close)

    login_ui.pushButton.clicked.connect(login)
    login_ui.pushButton_2.clicked.connect(register)

    list_ui.Create.clicked.connect(open_add)
    list_ui.Edit.clicked.connect(open_edit)
    list_ui.Delete.clicked.connect(delete_product)
    list_ui.tableWidget.cellDoubleClicked.connect(lambda *_: open_edit())

    login_win.show()
    sys.exit(app.exec())