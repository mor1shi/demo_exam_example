# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'create.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QDoubleSpinBox, QFormLayout, QLabel,
    QLineEdit, QSizePolicy, QSpinBox, QTextEdit,
    QVBoxLayout, QWidget)

class Ui_add_product(object):
    def setupUi(self, add_product):
        if not add_product.objectName():
            add_product.setObjectName(u"add_product")
        add_product.resize(440, 540)
        add_product.setMinimumSize(QSize(420, 460))
        add_product.setStyleSheet(u"QDialog { background-color: #f5f6fa; }\n"
"QLabel { font-size: 14px; color: #2f3640; }\n"
"QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QTextEdit {\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #dcdde1;\n"
"    border-radius: 6px;\n"
"    padding: 6px 10px;\n"
"    font-size: 14px;\n"
"    min-height: 24px;\n"
"}\n"
"QTextEdit { padding: 8px 10px; }\n"
"QLineEdit:focus, QComboBox:focus, QSpinBox:focus,\n"
"QDoubleSpinBox:focus, QTextEdit:focus {\n"
"    border: 1px solid #487eb0;\n"
"}\n"
"QComboBox::drop-down { border: none; width: 24px; }\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #dcdde1;\n"
"    selection-background-color: #487eb0;\n"
"    selection-color: #ffffff;\n"
"}\n"
"QDialogButtonBox QPushButton {\n"
"    background-color: #487eb0;\n"
"    color: #ffffff;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 8px 20px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    min-width: 90px;\n"
"    min-height: 32p"
                        "x;\n"
"}\n"
"QDialogButtonBox QPushButton:hover { background-color: #40739e; }\n"
"QDialogButtonBox QPushButton:pressed { background-color: #3c6382; }")
        self.verticalLayout = QVBoxLayout(add_product)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setHorizontalSpacing(12)
        self.formLayout.setVerticalSpacing(12)
        self.formLayout.setLabelAlignment(Qt.AlignRight|Qt.AlignVCenter)
        self.labelName = QLabel(add_product)
        self.labelName.setObjectName(u"labelName")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelName)

        self.lineEdit = QLineEdit(add_product)
        self.lineEdit.setObjectName(u"lineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit)

        self.labelCategory = QLabel(add_product)
        self.labelCategory.setObjectName(u"labelCategory")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelCategory)

        self.comboBox = QComboBox(add_product)
        self.comboBox.setObjectName(u"comboBox")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboBox)

        self.labelSupplier = QLabel(add_product)
        self.labelSupplier.setObjectName(u"labelSupplier")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelSupplier)

        self.comboBox_2 = QComboBox(add_product)
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.comboBox_2)

        self.labelBrand = QLabel(add_product)
        self.labelBrand.setObjectName(u"labelBrand")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelBrand)

        self.lineEdit_2 = QLineEdit(add_product)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lineEdit_2)

        self.labelPrice = QLabel(add_product)
        self.labelPrice.setObjectName(u"labelPrice")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.labelPrice)

        self.spinBox_2 = QDoubleSpinBox(add_product)
        self.spinBox_2.setObjectName(u"spinBox_2")
        self.spinBox_2.setDecimals(2)
        self.spinBox_2.setMaximum(100000000.000000000000000)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.spinBox_2)

        self.labelQuantity = QLabel(add_product)
        self.labelQuantity.setObjectName(u"labelQuantity")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.labelQuantity)

        self.spinBox = QSpinBox(add_product)
        self.spinBox.setObjectName(u"spinBox")
        self.spinBox.setMaximum(1000000)

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.spinBox)

        self.labelDescription = QLabel(add_product)
        self.labelDescription.setObjectName(u"labelDescription")
        self.labelDescription.setAlignment(Qt.AlignRight|Qt.AlignTop)

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.labelDescription)

        self.textEdit = QTextEdit(add_product)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setMinimumSize(QSize(0, 90))

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.textEdit)


        self.verticalLayout.addLayout(self.formLayout)

        self.buttonBox = QDialogButtonBox(add_product)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Save|QDialogButtonBox.Cancel)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(add_product)

        QMetaObject.connectSlotsByName(add_product)
    # setupUi

    def retranslateUi(self, add_product):
        add_product.setWindowTitle(QCoreApplication.translate("add_product", u"\u0422\u043e\u0432\u0430\u0440", None))
        self.labelName.setText(QCoreApplication.translate("add_product", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.labelCategory.setText(QCoreApplication.translate("add_product", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f", None))
        self.labelSupplier.setText(QCoreApplication.translate("add_product", u"\u041f\u043e\u0441\u0442\u0430\u0432\u0449\u0438\u043a", None))
        self.labelBrand.setText(QCoreApplication.translate("add_product", u"\u0411\u0440\u0435\u043d\u0434", None))
        self.labelPrice.setText(QCoreApplication.translate("add_product", u"\u0426\u0435\u043d\u0430", None))
        self.spinBox_2.setPrefix(QCoreApplication.translate("add_product", u"\u20bd ", None))
        self.labelQuantity.setText(QCoreApplication.translate("add_product", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.labelDescription.setText(QCoreApplication.translate("add_product", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
    # retranslateUi

