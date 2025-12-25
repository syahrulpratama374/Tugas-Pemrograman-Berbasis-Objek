# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'lihat_data_user.ui'
# Created by: PyQt5 UI code generator 5.15.9

from User import User
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox, QHeaderView

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        
        # --- 1. KUNCI UKURAN (Agar tidak bisa ditarik pinggirnya) ---
        MainWindow.setFixedSize(640, 480)
        
        # --- 2. HILANGKAN IKON POJOK KIRI ATAS ---
        MainWindow.setWindowIcon(QtGui.QIcon()) 
        
        # --- 3. HILANGKAN TOMBOL MAXIMIZE SEPENUHNYA ---
        # Flag ini menghapus tombol kotak, hanya menyisakan Minimize (_) dan Close (X)
        MainWindow.setWindowFlags(
            QtCore.Qt.Window | 
            QtCore.Qt.WindowMinimizeButtonHint | 
            QtCore.Qt.WindowCloseButtonHint | 
            QtCore.Qt.MSWindowsFixedSizeDialogHint
        )
        
        # --- DESAIN MODERN (CSS) ---
        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #f0f2f5; }
            QLabel { font-size: 14px; color: #2d3436; }
            QPushButton {
                background-color: #0984e3; color: white; border-radius: 5px; font-weight: bold; padding: 5px;
            }
            QPushButton:hover { background-color: #74b9ff; }
            QPushButton#pushButton_2 { background-color: #636e72; } 
            QPushButton#pushButton_2:hover { background-color: #b2bec3; }
            QLineEdit {
                padding: 5px; border: 1px solid #dfe6e9; border-radius: 5px;
            }
            QTableWidget {
                background-color: white; border: 1px solid #dfe6e9; gridline-color: #dfe6e9;
            }
            QHeaderView::section {
                background-color: #dfe6e9; padding: 4px; border: 1px solid #b2bec3; font-weight: bold;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- TABEL DATA ---
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(50, 100, 540, 250))
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(4)
        self.tableWidget.setRowCount(0)
        
        # Agar kolom memenuhi tabel
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        # --- TOMBOL CARI ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(460, 50, 130, 30))
        self.pushButton.setObjectName("pushButton")

        # --- TOMBOL BACK ---
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(50, 370, 540, 40))
        self.pushButton_2.setObjectName("pushButton_2")

        # --- INPUT PENCARIAN ---
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(50, 50, 400, 30))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit.setPlaceholderText("Cari berdasarkan Nama atau Username...")

        # --- JUDUL ---
        self.label_judul = QtWidgets.QLabel(self.centralwidget)
        self.label_judul.setGeometry(QtCore.QRect(50, 10, 540, 30))
        font = QtGui.QFont(); font.setPointSize(14); font.setBold(True)
        self.label_judul.setFont(font)
        self.label_judul.setAlignment(QtCore.Qt.AlignCenter)
        self.label_judul.setText("DAFTAR DATA USER")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI TOMBOL ---
        self.pushButton.clicked.connect(self.CariUser)
        self.pushButton_2.clicked.connect(self.goBack)
        
        # Load data awal
        self.selectDataUser()

    def selectDataUser(self):
        try:
            data = User.get_all_data()
            self.isiTabel(data)
        except Exception as e:
            print(f"Error loading data: {e}")

    def CariUser(self):
        keyword = self.lineEdit.text()
        try:
            data = User.search_data(keyword)
            if data:
                self.isiTabel(data)
            else:
                QMessageBox.information(None, "Info", "Data tidak ditemukan!")
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Terjadi kesalahan saat mencari: {e}")

    def isiTabel(self, data):
        self.tableWidget.setRowCount(len(data))
        self.tableWidget.setHorizontalHeaderLabels(["Nama", "Username", "Password", "Level"])
        for row_idx, row_data in enumerate(data):
            for col_idx, col_data in enumerate(row_data):
                self.tableWidget.setItem(
                    row_idx, col_idx, QtWidgets.QTableWidgetItem(str(col_data)))

    def goBack(self):
        from dashboard_admin import Ui_MainWindow
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Lihat Data User"))
        self.pushButton.setText(_translate("MainWindow", "🔍 CARI"))
        self.pushButton_2.setText(_translate("MainWindow", "KEMBALI KE DASHBOARD"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())