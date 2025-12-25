# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'lihat_data_barang.ui'
# Created by: PyQt5 UI code generator 5.15.9

from barang import Barang 
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QHeaderView, QMessageBox, QFileDialog

# Library untuk Export
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import pandas as pd

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        
      
        MainWindow.setFixedSize(700, 550) 
        MainWindow.setWindowIcon(QtGui.QIcon()) 
        MainWindow.setWindowFlags(
            QtCore.Qt.Window | 
            QtCore.Qt.WindowMinimizeButtonHint | 
            QtCore.Qt.WindowCloseButtonHint | 
            QtCore.Qt.MSWindowsFixedSizeDialogHint
        )


        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #f0f2f5; }
            QLabel { font-size: 14px; color: #2d3436; font-weight: bold; }
            
            QLineEdit {
                padding: 6px; border: 1px solid #bdc3c7; border-radius: 4px; background: white;
            }
            QTableWidget {
                background-color: white; border: 1px solid #bdc3c7; gridline-color: #ecf0f1;
            }
            QHeaderView::section {
                background-color: #dfe6e9; padding: 4px; border: 1px solid #bdc3c7; font-weight: bold;
            }

            /* Tombol Biru (Cari) */
            QPushButton#btn_cari {
                background-color: #3498db; color: white; border-radius: 4px; font-weight: bold;
            }
            QPushButton#btn_cari:hover { background-color: #2980b9; }
            
            /* Tombol Merah (PDF) */
            QPushButton#btn_pdf {
                background-color: #e74c3c; color: white; border-radius: 4px; font-weight: bold;
            }
            QPushButton#btn_pdf:hover { background-color: #c0392b; }

            /* Tombol Hijau (Excel) */
            QPushButton#btn_excel {
                background-color: #27ae60; color: white; border-radius: 4px; font-weight: bold;
            }
            QPushButton#btn_excel:hover { background-color: #219150; }

            /* Tombol Abu-abu (Back) */
            QPushButton#btn_back { background-color: #636e72; color: white; border-radius: 4px; font-weight: bold; }
            QPushButton#btn_back:hover { background-color: #b2bec3; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- LABEL JUDUL ---
        self.label_judul = QtWidgets.QLabel(self.centralwidget)
        self.label_judul.setGeometry(QtCore.QRect(50, 15, 600, 30))
        font = QtGui.QFont(); font.setPointSize(16); font.setBold(True)
        self.label_judul.setFont(font)
        self.label_judul.setAlignment(QtCore.Qt.AlignCenter)
        self.label_judul.setText("DAFTAR DATA BARANG")

        # --- INPUT PENCARIAN ---
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(50, 60, 460, 35))
        self.lineEdit.setPlaceholderText("Cari Nama Barang...")
        self.lineEdit.setObjectName("lineEdit")

        # --- TOMBOL CARI ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(520, 60, 130, 35))
        self.pushButton.setObjectName("btn_cari")
        self.pushButton.setText("🔍 CARI")

        # --- TABEL DATA ---
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(50, 110, 600, 290))
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(5) # 5 Kolom
        self.tableWidget.setRowCount(0)
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        # --- TOMBOL EXPORT PDF ---
        self.btn_pdf = QtWidgets.QPushButton(self.centralwidget)
        self.btn_pdf.setGeometry(QtCore.QRect(50, 420, 140, 40))
        self.btn_pdf.setObjectName("btn_pdf")
        self.btn_pdf.setText("🖨️ EXPORT PDF")

        # --- TOMBOL EXPORT EXCEL ---
        self.btn_excel = QtWidgets.QPushButton(self.centralwidget)
        self.btn_excel.setGeometry(QtCore.QRect(200, 420, 140, 40))
        self.btn_excel.setObjectName("btn_excel")
        self.btn_excel.setText("📊 EXPORT EXCEL")

        # --- TOMBOL BACK ---
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(350, 420, 300, 40))
        self.pushButton_2.setObjectName("btn_back")
        self.pushButton_2.setText("KEMBALI KE DASHBOARD")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 700, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI ---
        self.pushButton.clicked.connect(self.cariBarang)
        self.pushButton_2.clicked.connect(self.goBack)
        self.btn_pdf.clicked.connect(self.exportPdf)
        self.btn_excel.clicked.connect(self.exportExcel)
        
        self.selectDataBarang()

    def selectDataBarang(self):
        try:
            data = Barang.get_all_data()
            self.isiTabel(data)
        except Exception as e:
            print(f"Error loading data: {e}")

    def cariBarang(self):
        nama_barang = self.lineEdit.text()
        try:
            data = Barang.cari_data(nama_barang)
            if data:
                self.isiTabel(data)
            else:
                QMessageBox.information(None, "Info", "Data Barang tidak ditemukan!")
        except Exception as e:
            print(f"Error searching: {e}")

    def isiTabel(self, data):
        self.tableWidget.setRowCount(len(data))
        self.tableWidget.setHorizontalHeaderLabels(["ID", "Nama", "Harga", "Stok", "Kategori"])
        
        for row_idx, row_data in enumerate(data):
            for col_idx, col_data in enumerate(row_data):
                self.tableWidget.setItem(row_idx, col_idx, QtWidgets.QTableWidgetItem(str(col_data)))

    # --- FUNGSI EXPORT PDF ---
    def exportPdf(self):
        try:
            data = Barang.get_all_data()
            if not data:
                QMessageBox.warning(None, "Peringatan", "Tidak ada data untuk diexport!")
                return

            filename, _ = QFileDialog.getSaveFileName(None, "Simpan PDF", "", "PDF Files (*.pdf)")
            if filename:
                c = canvas.Canvas(filename, pagesize=letter)
                width, height = letter
                
                # Judul
                c.setFont("Helvetica-Bold", 16)
                c.drawString(200, height - 50, "LAPORAN DATA BARANG")
                
                # Header Tabel
                c.setFont("Helvetica-Bold", 10)
                y = height - 100
                c.drawString(50, y, "ID")
                c.drawString(100, y, "NAMA BARANG")
                c.drawString(250, y, "HARGA")
                c.drawString(350, y, "STOK")
                c.drawString(450, y, "KATEGORI")
                
                # Isi Data
                c.setFont("Helvetica", 10)
                y -= 20
                for row in data:
                    c.drawString(50, y, str(row[0])) # ID
                    c.drawString(100, y, str(row[1])) # Nama
                    c.drawString(250, y, str(row[2])) # Harga
                    c.drawString(350, y, str(row[3])) # Stok
                    c.drawString(450, y, str(row[4])) # Kategori
                    y -= 15
                    
                    if y < 50: # Halaman baru jika penuh
                        c.showPage()
                        y = height - 50

                c.save()
                QMessageBox.information(None, "Sukses", "Data berhasil diexport ke PDF!")
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Gagal export PDF: {e}")

    # --- FUNGSI EXPORT EXCEL ---
    def exportExcel(self):
        try:
            data = Barang.get_all_data()
            if not data:
                QMessageBox.warning(None, "Peringatan", "Tidak ada data untuk diexport!")
                return

            filename, _ = QFileDialog.getSaveFileName(None, "Simpan Excel", "", "Excel Files (*.xlsx)")
            if filename:
                # Membuat DataFrame menggunakan pandas
                df = pd.DataFrame(data, columns=["ID", "Nama Barang", "Harga", "Stok", "Kategori"])
                df.to_excel(filename, index=False)
                
                QMessageBox.information(None, "Sukses", "Data berhasil diexport ke Excel!")
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Gagal export Excel: {e}")

    def goBack(self):
        import dashboard_kasir as dk
        self.window = QtWidgets.QMainWindow()
        self.ui = dk.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Lihat Data Barang"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())