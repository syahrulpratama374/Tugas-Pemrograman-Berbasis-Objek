# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'form_hapus_data_user.ui'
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
            
            QLabel { font-size: 12px; color: #2c3e50; font-weight: bold; }
            
            QLineEdit { 
                padding: 5px; 
                border: 1px solid #bdc3c7; 
                border-radius: 4px; 
                font-size: 14px; 
                background-color: white;
            }
            
            /* Blue Button (Cari) */
            QPushButton#btn_cari { 
                background-color: #3498db; 
                color: white; 
                border-radius: 5px; 
                padding: 5px; 
                font-weight: bold; 
                font-size: 12px;
            }
            QPushButton#btn_cari:hover { background-color: #2980b9; }

            /* Red Button (Delete) */
            QPushButton#btn_delete { 
                background-color: #e74c3c; 
                color: white; 
                border-radius: 5px; 
                padding: 5px; 
                font-weight: bold; 
                font-size: 12px;
            }
            QPushButton#btn_delete:hover { background-color: #c0392b; }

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

            /* Result Labels (Read-only look) */
            QLabel#lbl_result {
                background-color: white;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                padding: 5px;
                font-weight: normal;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- TITLE ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 20, 640, 40))
        font = QtGui.QFont(); font.setFamily("Times New Roman"); font.setPointSize(16); font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setText("HAPUS DATA USER")

        # --- ROW 1: Username & Search ---
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(80, 90, 100, 35))
        self.label_2.setText("Username")
        
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(200, 90, 230, 35))
        self.lineEdit.setPlaceholderText("Enter username to delete...")
        
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(440, 90, 100, 35))
        self.pushButton.setObjectName("btn_cari")
        self.pushButton.setText("CARI")

        # --- ROW 2: Name (Result) ---
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(80, 150, 100, 30))
        self.label_3.setText("Nama")
        
        self.label_7 = QtWidgets.QLabel(self.centralwidget)
        self.label_7.setGeometry(QtCore.QRect(200, 150, 340, 30))
        self.label_7.setObjectName("lbl_result")
        self.label_7.setText("-")

        # --- ROW 3: Password (Result) ---
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(80, 200, 100, 30))
        self.label_4.setText("Password")
        
        self.label_8 = QtWidgets.QLabel(self.centralwidget)
        self.label_8.setGeometry(QtCore.QRect(200, 200, 340, 30))
        self.label_8.setObjectName("lbl_result")
        self.label_8.setText("-")

        # --- ROW 4: Level (Result) ---
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(80, 250, 100, 30))
        self.label_5.setText("Level")
        
        self.label_9 = QtWidgets.QLabel(self.centralwidget)
        self.label_9.setGeometry(QtCore.QRect(200, 250, 340, 30))
        self.label_9.setObjectName("lbl_result")
        self.label_9.setText("-")

        # --- DELETE BUTTON ---
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(200, 330, 160, 45))
        self.pushButton_2.setObjectName("btn_delete")
        self.pushButton_2.setText("DELETE USER")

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
        self.pushButton.clicked.connect(self.getDataUser)     
        self.pushButton_2.clicked.connect(self.DeleteData)   
        self.pushButton_3.clicked.connect(self.goBack)       

    def getDataUser(self):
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
                self.label_7.setText(str(nama))
                self.label_8.setText(str(password))
                self.label_9.setText(str(level))
            else:
                QMessageBox.warning(None, "Peringatan", "Data user tidak ditemukan!")
                self.clearLabels()
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Terjadi kesalahan: {e}")

    def DeleteData(self):
        username = self.lineEdit.text()
        
        # Validation
        if not username or self.label_7.text() == "-":
            QMessageBox.warning(None, "Peringatan", "Cari data user yang valid terlebih dahulu!")
            return

        # Confirmation
        reply = QMessageBox.question(None, 'Konfirmasi Hapus', 
                                     f"Apakah Anda yakin ingin menghapus user '{username}'?",
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)

        if reply == QMessageBox.Yes:
            try:
                User.delete_data(username)
                
                QMessageBox.information(None, "Berhasil", "Data User berhasil dihapus!")
                
                self.lineEdit.clear()
                self.clearLabels()
                
            except Exception as e:
                QMessageBox.critical(None, "Gagal", f"Gagal menghapus data: {e}")
    
    def clearLabels(self):
        self.label_7.setText("-")
        self.label_8.setText("-")
        self.label_9.setText("-")

    def goBack(self):
        from dashboard_admin import Ui_MainWindow
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Hapus Data User"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())