# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'dashboard_admin.ui'
# Created by: PyQt5 UI code generator 5.15.9


import form_login as fl
import form_insert_data_user as fiu
import form_edit_data_user as feu
import form_hapus_data_user as fdu
import lihat_data_user as ldu
from User import User  

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(900, 600) 


        MainWindow.setStyleSheet("""
            QMainWindow {
                background-color: #f0f2f5; 
            }
            QLabel {
                color: #2c3e50;
            }
            QPushButton {
                background-color: #ffffff;
                border: 2px solid #dfe6e9;
                border-radius: 15px;
                color: #2c3e50;
                font-weight: bold;
                padding: 10px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #3498db;
                color: white;
                border: 2px solid #3498db;
            }
            QPushButton#pushButton_logout {
                background-color: #ff7675;
                color: white;
                border: none;
            }
            QPushButton#pushButton_logout:hover {
                background-color: #d63031;
            }
            /* Style untuk Kotak Statistik */
            QLabel#StatBox {
                background-color: #55efc4;
                border-radius: 10px;
                border: 1px solid #00b894;
                color: #2d3436;
                font-weight: bold;
                padding: 10px;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- LABEL JUDUL ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 30, 900, 50))
        font = QtGui.QFont()
        font.setPointSize(24)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.label.setText("ADMIN DASHBOARD")


        try:
            total_user = User.get_total_user()
        except:
            total_user = 0 
        
        self.infoBox = QtWidgets.QLabel(self.centralwidget)
        self.infoBox.setGeometry(QtCore.QRect(300, 90, 300, 60))
        self.infoBox.setObjectName("StatBox")
        fontInfo = QtGui.QFont()
        fontInfo.setPointSize(12)
        self.infoBox.setFont(fontInfo)
        self.infoBox.setAlignment(QtCore.Qt.AlignCenter)
        self.infoBox.setText(f" Total Pengguna: {total_user}")

        # --- TOMBOL INSERT ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(150, 180, 250, 120))
        self.pushButton.setObjectName("pushButton")
        self.pushButton.setText(" TAMBAH USER")

        # --- TOMBOL UPDATE ---
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(500, 180, 250, 120))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_2.setText(" EDIT USER")

        # --- TOMBOL DELETE ---
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(150, 330, 250, 120))
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_3.setText(" HAPUS USER")

        # --- TOMBOL LIHAT DATA ---
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(500, 330, 250, 120))
        self.pushButton_4.setObjectName("pushButton_4")
        self.pushButton_4.setText(" LIHAT DATA USER")

        # --- TOMBOL LOGOUT ---
        self.pushButton_logout = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_logout.setGeometry(QtCore.QRect(350, 500, 200, 50))
        self.pushButton_logout.setObjectName("pushButton_logout")
        self.pushButton_logout.setText("LOGOUT")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 900, 26))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # --- PENYAMBUNGAN TOMBOL (SIGNAL & SLOT) ---
        self.pushButton.clicked.connect(self.bukaInsertUser)
        self.pushButton_2.clicked.connect(self.bukaUpdateUser)
        self.pushButton_3.clicked.connect(self.bukaDeleteUser)
        self.pushButton_4.clicked.connect(self.bukaLihatUser)
        self.pushButton_logout.clicked.connect(self.logout)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Dashboard Admin"))


  

    def bukaInsertUser(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fiu.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def bukaUpdateUser(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = feu.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def bukaDeleteUser(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fdu.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def bukaLihatUser(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = ldu.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def logout(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fl.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())