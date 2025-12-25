# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'form_insert_data_user.ui'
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
                font-size: 14px; /* Ukuran font pas */
                background-color: white;
            }
            
            QComboBox { 
                padding: 5px; 
                border: 1px solid #bdc3c7; 
                border-radius: 4px; 
                background-color: white;
                font-size: 14px;
            }

            /* Tombol Simpan (Biru) */
            QPushButton { 
                background-color: #3498db; 
                color: white; 
                border-radius: 5px; 
                padding: 5px; 
                font-weight: bold; 
                font-size: 12px;
            }
            QPushButton:hover { background-color: #2980b9; }

            /* Tombol Kembali (Abu-abu) */
            QPushButton#btn_back { 
                background-color: #95a5a6; 
            }
            QPushButton#btn_back:hover { background-color: #7f8c8d; }

            QLabel { font-size: 12px; color: #2c3e50; font-weight: bold; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- JUDUL ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 20, 640, 40))
        font = QtGui.QFont(); font.setFamily("Times New Roman"); font.setPointSize(16); font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setText("TAMBAH DATA USER")

        # --- Baris 1: Nama Lengkap ---
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(80, 100, 100, 35))
        self.label_2.setText("Nama Lengkap")
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(200, 100, 340, 35)) 
        self.lineEdit.setPlaceholderText("Masukkan Nama Lengkap...")

        # --- Baris 2: Username ---
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(80, 150, 100, 35))
        self.label_3.setText("Username")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(200, 150, 340, 35))
        self.lineEdit_2.setPlaceholderText("Buat Username...")

        # --- Baris 3: Password ---
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(80, 200, 100, 35))
        self.label_4.setText("Password")
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setGeometry(QtCore.QRect(200, 200, 340, 35))
        self.lineEdit_3.setEchoMode(QtWidgets.QLineEdit.Password) 
        self.lineEdit_3.setPlaceholderText("Buat Password...")

        # --- Baris 4: Level User ---
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(80, 250, 100, 35))
        self.label_6.setText("Level User")
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setGeometry(QtCore.QRect(200, 250, 340, 35))

        # --- Tombol Simpan ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(200, 330, 160, 45))
        self.pushButton.setText("SIMPAN DATA")
        self.pushButton.setObjectName("pushButton")

        # --- Tombol Kembali ---
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(380, 330, 160, 45))
        self.pushButton_2.setText("KEMBALI")
        self.pushButton_2.setObjectName("btn_back")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI ---
        self.pushButton.clicked.connect(self.InsertDataUser)
        self.pushButton_2.clicked.connect(self.goBack)
        self.getDataLevel()

    def getDataLevel(self):
        try:
            data = User.select_data_level()
            self.comboBox.addItems(data)
        except:
            pass

    def InsertDataUser(self):
        nama_baru = self.lineEdit.text()     
        username_baru = self.lineEdit_2.text()  
        password_baru = self.lineEdit_3.text()
        level_baru = self.comboBox.currentText()
        
        # Validasi Input
        if not nama_baru or not username_baru or not password_baru:
            QMessageBox.warning(None, "Peringatan", "Semua data (Nama, Username, Password) harus diisi!")
            return

        # Proses Simpan
        try:
            user_baru = User(username_baru, nama_baru, password_baru, level_baru) 
            user_baru.insert_data()
            
            QMessageBox.information(None, "Berhasil", "Data User berhasil ditambahkan!")
            
            # Bersihkan Input
            self.lineEdit.clear()
            self.lineEdit_2.clear()
            self.lineEdit_3.clear()
            
        except Exception as e:
             QMessageBox.critical(None, "Gagal", f"Terjadi kesalahan saat menyimpan: {e}")

    def goBack(self):
        from dashboard_admin import Ui_MainWindow
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()
 
    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Tambah Data User"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())