# -*- coding: utf-8 -*-
from User import User
import dashboard_kasir as dk
import dashboard_admin as da
import form_registrasi as fr
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- JUDUL ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(310, 60, 171, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setText("Form Login")

        # --- LABEL INPUT ---
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(150, 250, 91, 16))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_2.setFont(font)
        self.label_2.setText("Username")

        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(150, 300, 91, 16))
        self.label_3.setFont(font)
        self.label_3.setText("Password")

        # --- INPUT TEXT ---
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(300, 250, 311, 22))
        self.lineEdit.setObjectName("lineEdit")

        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(300, 300, 311, 22))
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)
        self.lineEdit_2.setObjectName("lineEdit_2")

        # --- TOMBOL LOGIN ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(260, 360, 261, 35)) 
        font = QtGui.QFont()
        font.setPointSize(10)
        self.pushButton.setFont(font)
        self.pushButton.setText("Login")
        
        # --- TOMBOL REGISTRASI (BARU) ---
        self.pushButton_reg = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_reg.setGeometry(QtCore.QRect(260, 410, 261, 35))
        self.pushButton_reg.setFont(font)
        self.pushButton_reg.setText("Daftar Akun Baru")
   
        self.pushButton_reg.setStyleSheet("background-color: #00b894; color: white; font-weight: bold;")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI TOMBOL ---
        self.pushButton.clicked.connect(self.login)
        self.pushButton_reg.clicked.connect(self.bukaRegister)



    def bukaRegister(self):

        self.window = QtWidgets.QMainWindow()
        self.ui = fr.Ui_MainWindow()    
        self.ui.setupUi(self.window) 
        self.window.show()
        # Tutup login
        QtWidgets.QApplication.instance().activeWindow().close()

    def openDashboardAdmin(self):

        self.window = QtWidgets.QMainWindow()
        self.ui = da.Ui_MainWindow()    
        self.ui.setupUi(self.window) 
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def openDashboardKasir(self):

        self.window = QtWidgets.QMainWindow()
        self.ui = dk.Ui_MainWindow()    
        self.ui.setupUi(self.window) 
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def login(self):
        usernamelogin = self.lineEdit.text()
        passwordlogin = self.lineEdit_2.text()
        
        try:
            level_login = User.login(usernamelogin, passwordlogin)
            if level_login == "Admin":
                self.openDashboardAdmin()
            elif level_login == "Kasir":
                self.openDashboardKasir()
            else:
                QtWidgets.QMessageBox.warning(None, "Gagal", "Username atau Password salah!")
        except Exception as e:
            QtWidgets.QMessageBox.warning(None, "Error", "Terjadi kesalahan koneksi database.")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())