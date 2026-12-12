# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QHBoxLayout, QHeaderView,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setStyleSheet(u"QMainWindow { background-color: #f5f6fa; }\n"
"QTableWidget {\n"
"    background-color: #ffffff;\n"
"    border: 1px solid #dcdde1;\n"
"    border-radius: 8px;\n"
"    gridline-color: #ecf0f1;\n"
"    font-size: 14px;\n"
"    selection-background-color: #487eb0;\n"
"    selection-color: #ffffff;\n"
"    alternate-background-color: #f8f9fb;\n"
"}\n"
"QHeaderView::section {\n"
"    background-color: #f1f2f6;\n"
"    padding: 10px 8px;\n"
"    border: none;\n"
"    border-bottom: 2px solid #dcdde1;\n"
"    font-weight: bold;\n"
"    color: #2f3640;\n"
"}\n"
"QTableWidget::item { padding: 6px; }\n"
"QPushButton {\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    color: #ffffff;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"    min-height: 40px;\n"
"}\n"
"QPushButton#Create { background-color: #44bd32; }\n"
"QPushButton#Create:hover { background-color: #4cd137; }\n"
"QPushButton#Create:pressed { background-color: #3c9c2a; }\n"
"QPushButton#Edit { background-color: #487eb0; }\n"
"QPushButton#Edit:h"
                        "over { background-color: #40739e; }\n"
"QPushButton#Edit:pressed { background-color: #3c6382; }\n"
"QPushButton#Delete { background-color: #e84118; }\n"
"QPushButton#Delete:hover { background-color: #c23616; }\n"
"QPushButton#Delete:pressed { background-color: #a02c10; }")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralLayout = QVBoxLayout(self.centralwidget)
        self.centralLayout.setSpacing(12)
        self.centralLayout.setObjectName(u"centralLayout")
        self.centralLayout.setContentsMargins(16, 16, 16, 16)
        self.tableWidget = QTableWidget(self.centralwidget)
        if (self.tableWidget.columnCount() < 6):
            self.tableWidget.setColumnCount(6)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableWidget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableWidget.setColumnCount(6)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(130)
        self.tableWidget.horizontalHeader().setStretchLastSection(False)

        self.centralLayout.addWidget(self.tableWidget)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setSpacing(10)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.Create = QPushButton(self.centralwidget)
        self.Create.setObjectName(u"Create")
        self.Create.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_3.addWidget(self.Create)

        self.Edit = QPushButton(self.centralwidget)
        self.Edit.setObjectName(u"Edit")
        self.Edit.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_3.addWidget(self.Edit)

        self.Delete = QPushButton(self.centralwidget)
        self.Delete.setObjectName(u"Delete")
        self.Delete.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_3.addWidget(self.Delete)


        self.centralLayout.addLayout(self.horizontalLayout_3)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.Create.setText(QCoreApplication.translate("MainWindow", u"Create", None))
        self.Edit.setText(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.Delete.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
    # retranslateUi

