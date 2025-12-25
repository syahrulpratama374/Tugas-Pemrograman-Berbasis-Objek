# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'form_edit_data_user.ui'
# Created by: PyQt5 UI code generator 5.15.9

from User import User
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        
 
        MainWindow.setFixedSize(640, 500)  
        MainWindow.setWindowIcon(QtGui.QIcon()) 
        MainWindow.setWindowFlags(
            QtCore.Qt.Window | 
            QtCore.Qt.WindowMinimizeButtonHint | 
            QtCore.Qt.WindowCloseButtonHint | 
            QtCore.Qt.MSWindowsFixedSizeDialogHint
        )


        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #ecf0f1; }
            
            QLineEdit { 
                padding: 5px; 
                border: 1px solid #bdc3c7; 
                border-radius: 4px; 
                font-size: 14px; 
                background-color: white;
            }
            
            QComboBox { 
                padding: 5px; 
                border: 1px solid #bdc3c7; 
                border-radius: 4px; 
                background-color: white;
                font-size: 14px;
            }

            /* Blue Button (Cari & Update) */
            QPushButton#btn_blue { 
                background-color: #3498db; 
                color: white; 
                border-radius: 5px; 
                padding: 5px; 
                font-weight: bold; 
                font-size: 12px;
            }
            QPushButton#btn_blue:hover { background-color: #2980b9; }

            /* Grey Button (Back) */
            QPushButton#btn_back { 
                background-color: #95a5a6; 
                color: white;
                border-radius: 5px;
                padding: 5px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton#btn_back:hover { background-color: #7f8c8d; }

            QLabel { font-size: 12px; color: #2c3e50; font-weight: bold; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- TITLE ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 20, 640, 40))
        font = QtGui.QFont(); font.setFamily("Times New Roman"); font.setPointSize(16); font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setText("EDIT DATA USER")

        # --- ROW 1: Username & Search ---
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(80, 100, 100, 35))
        self.label_2.setText("Username")
        
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(200, 100, 230, 35))
        self.lineEdit.setPlaceholderText("Enter username to search...")
        
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(440, 100, 100, 35))
        self.pushButton_2.setObjectName("btn_blue")
        self.pushButton_2.setText("CARI")

        # --- ROW 2: Name ---
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(80, 150, 100, 35))
        self.label_3.setText("Nama")
        
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(200, 150, 340, 35))

        # --- ROW 3: Password ---
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(80, 200, 100, 35))
        self.label_4.setText("Password")
        
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setGeometry(QtCore.QRect(200, 200, 340, 35))
        # self.lineEdit_3.setEchoMode(QtWidgets.QLineEdit.Password) # Optional: Mask password

        # --- ROW 4: Level ---
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(80, 250, 100, 35))
        self.label_6.setText("Level")
        
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setGeometry(QtCore.QRect(200, 250, 340, 35))

        # --- UPDATE BUTTON ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(200, 330, 160, 45))
        self.pushButton.setObjectName("btn_blue")
        self.pushButton.setText("UPDATE DATA")

        # --- BACK BUTTON ---
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(380, 330, 160, 45))
        self.pushButton_3.setObjectName("btn_back")
        self.pushButton_3.setText("KEMBALI")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)
        
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # --- CONNECTIONS ---
        self.pushButton.clicked.connect(self.UpdateData)
        self.pushButton_2.clicked.connect(self.CariData)
        self.pushButton_3.clicked.connect(self.goBack)
        self.getDataLevel()

    def getDataLevel(self):
        try:
            data = User.select_data_level()
            self.comboBox.addItems(data)
        except Exception as e:
            print(f"Error loading levels: {e}")

    def CariData(self):
        username = self.lineEdit.text()
        
        if not username:
            QMessageBox.warning(None, "Peringatan", "Masukkan Username terlebih dahulu!")
            return

        try:
            data = User.get_data_by_username(username)
            
            if data:
                nama = data[0]
                password = data[2]
                level = data[3]
                
                self.lineEdit_2.setText(str(nama))
                self.lineEdit_3.setText(str(password))
                self.comboBox.setCurrentText(str(level))
            else:
                QMessageBox.information(None, "Info", "Data User tidak ditemukan!")
                self.lineEdit_2.clear()
                self.lineEdit_3.clear()
        
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Terjadi kesalahan: {e}")

    def UpdateData(self):
        username_baru = self.lineEdit.text()
        nama_baru = self.lineEdit_2.text()
        password_baru = self.lineEdit_3.text()
        level_baru = self.comboBox.currentText()
        
        if not username_baru or not nama_baru:
             QMessageBox.warning(None, "Peringatan", "Cari data user dulu sebelum mengedit!")
             return

        try:
            user_baru = User(username_baru, nama_baru, password_baru, level_baru)
            user_baru.update_data()
            
            QMessageBox.information(None, "Berhasil", "Data User berhasil diupdate!")
            
            self.lineEdit.clear()
            self.lineEdit_2.clear()
            self.lineEdit_3.clear()
            
        except Exception as e:
            QMessageBox.critical(None, "Gagal", f"Gagal mengupdate data: {e}")

    def goBack(self):
        from dashboard_admin import Ui_MainWindow
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Edit Data User"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())