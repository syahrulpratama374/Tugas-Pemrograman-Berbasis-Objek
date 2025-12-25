# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'dashboard_kasir.ui'
# Created by: PyQt5 UI code generator 5.15.9


import form_login as fl
import form_insert_data_barang1 as fib  
import form_edit_data_barang as feb
import form_delete_data_barang as fdb
import lihat_data_barang as ldb
from barang import Barang  

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(900, 600) 
        
  
        MainWindow.setStyleSheet("""
            QMainWindow { 
                background-color: #ecf0f1; 
            }
            QLabel {
                color: #2c3e50;
            }
            QPushButton {
                background-color: #ffffff;
                border: 2px solid #bdc3c7;
                border-radius: 15px;
                color: #2c3e50;
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #2980b9; 
                color: white;
                border: 2px solid #2980b9;
            }
            QPushButton#pushButton_logout {
                background-color: #e74c3c; 
                color: white; 
                border: none;
            }
            QPushButton#pushButton_logout:hover {
                background-color: #c0392b;
            }
            /* Style untuk Kotak Info */
            QLabel.InfoBox {
                color: white;
                border-radius: 10px;
                font-weight: bold;
                padding: 5px;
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
        self.label.setText("KASIR DASHBOARD")

        try:
            total_brg = Barang.get_total_barang()
            stok_limit = Barang.get_stok_sedikit()
        except:
            total_brg = 0
            stok_limit = 0

 
        self.infoBox1 = QtWidgets.QLabel(self.centralwidget)
        self.infoBox1.setGeometry(QtCore.QRect(200, 90, 220, 60))
        self.infoBox1.setStyleSheet("background-color: #3498db;")
        self.infoBox1.setProperty("class", "InfoBox") 
        self.infoBox1.setAlignment(QtCore.Qt.AlignCenter)
        fontInfo = QtGui.QFont()
        fontInfo.setPointSize(11)
        fontInfo.setBold(True)
        self.infoBox1.setFont(fontInfo)
        self.infoBox1.setText(f" Total Barang\n{total_brg} Item")

        # Kotak 2: Stok Menipis (Warna Oranye/Hijau)
        self.infoBox2 = QtWidgets.QLabel(self.centralwidget)
        self.infoBox2.setGeometry(QtCore.QRect(480, 90, 220, 60))
        self.infoBox2.setAlignment(QtCore.Qt.AlignCenter)
        self.infoBox2.setFont(fontInfo)
        
        if stok_limit > 0:
            # Jika ada stok menipis ->  (Warning)
            self.infoBox2.setStyleSheet("background-color: #e67e22; color: white; border-radius: 10px;")
            self.infoBox2.setText(f" PERHATIAN\n{stok_limit} Stok Menipis!")
        else:
            # Jika aman -> Warna Hijau
            self.infoBox2.setStyleSheet("background-color: #2ecc71; color: white; border-radius: 10px;")
            self.infoBox2.setText(f" STOK AMAN\nTidak ada yang habis")

        # --- TOMBOL INSERT ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(150, 180, 250, 120))
        self.pushButton.setObjectName("pushButton")
        self.pushButton.setText(" INPUT BARANG")

        # --- TOMBOL UPDATE ---
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(500, 180, 250, 120))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_2.setText(" UPDATE BARANG")

        # --- TOMBOL DELETE ---
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(150, 330, 250, 120))
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_3.setText(" HAPUS BARANG")

        # --- TOMBOL LIHAT DATA ---
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(500, 330, 250, 120))
        self.pushButton_4.setObjectName("pushButton_4")
        self.pushButton_4.setText(" LIHAT DATA BARANG")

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

       
        self.pushButton.clicked.connect(self.bukaInsertBarang)
        self.pushButton_2.clicked.connect(self.bukaUpdateBarang)
        self.pushButton_3.clicked.connect(self.bukaDeleteBarang)
        self.pushButton_4.clicked.connect(self.bukaLihatBarang)
        self.pushButton_logout.clicked.connect(self.logout)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Dashboard Kasir"))
        

   

    def bukaInsertBarang(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fib.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def bukaUpdateBarang(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = feb.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def bukaDeleteBarang(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = fdb.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def bukaLihatBarang(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = ldb.Ui_MainWindow()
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