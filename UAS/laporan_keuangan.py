# -*- coding: utf-8 -*-

from koneksi import get_koneksi
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QTableWidgetItem, QMessageBox, QFileDialog, QHeaderView

# Cek library pandas untuk export
try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False

import dashboard_admin as da 

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        self.MainWindow = MainWindow
        
        MainWindow.setObjectName("MainWindow")
        # Window diperlebar (Horizontal Layout)
        MainWindow.setFixedSize(1000, 700)
        
        # --- STYLE SHEET ---
        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #1A1A2E; }
            QLabel { color: white; font-family: 'Segoe UI'; }
            QTableWidget { 
                background-color: #ffffff; color: #000000; gridline-color: #f0f0f0; border-radius: 10px; border: none; 
            }
            QHeaderView::section { 
                background-color: #16213e; color: white; padding: 5px; border: none; font-weight: bold; 
            }
            QPushButton { 
                border-radius: 8px; font-weight: bold; color: white; padding: 8px; 
            }
            QPushButton#btnKembali { background-color: rgba(255,255,255, 50); font-size: 18px; }
            QPushButton#btnExport { background-color: #27ae60; font-size: 14px; }
            QFrame#frameTotal { background-color: white; border-radius: 10px; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # --- HEADER SECTION ---
        self.headerFrame = QtWidgets.QFrame(self.centralwidget)
        self.headerFrame.setGeometry(QtCore.QRect(0, 0, 1000, 70))
        self.headerFrame.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #0f206b, stop:1 #22d0d6);")
        
        self.labelJudul = QtWidgets.QLabel(self.headerFrame)
        self.labelJudul.setGeometry(QtCore.QRect(60, 20, 300, 30))
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(14)
        font.setBold(True)
        self.labelJudul.setFont(font)
        self.labelJudul.setText("Laporan Keuangan Detail")
        self.labelJudul.setStyleSheet("background: transparent;")

        self.btnKembali = QtWidgets.QPushButton(self.headerFrame)
        self.btnKembali.setGeometry(QtCore.QRect(10, 15, 40, 40))
        self.btnKembali.setObjectName("btnKembali")
        self.btnKembali.setText("<")
        self.btnKembali.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        # --- TABEL DATA ---
        self.tableLaporan = QtWidgets.QTableWidget(self.centralwidget)
        self.tableLaporan.setGeometry(QtCore.QRect(15, 85, 970, 435)) 
        
        self.tableLaporan.setColumnCount(7)
        self.tableLaporan.setHorizontalHeaderLabels([
            "ID", "Tgl Masuk", "Layanan", "Paket Laundry", "Berat/Qty", "Jarak (Km)", "Total (Rp)"
        ])
        
        self.tableLaporan.verticalHeader().setVisible(False)
        self.tableLaporan.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableLaporan.setAlternatingRowColors(True)
        
        # Responsive Columns
        header = self.tableLaporan.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents) # ID
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents) # Tgl
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents) # Layanan
        header.setSectionResizeMode(3, QHeaderView.Stretch)          # Paket
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents) # Berat
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents) # Jarak
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents) # Total

        # --- TOTAL SUMMARY (PERUBAHAN DI SINI: FULL WIDTH) ---
        self.frameTotal = QtWidgets.QFrame(self.centralwidget)
        # x=15 (rata kiri sama tabel), lebar=970 (sama kayak tabel)
        self.frameTotal.setGeometry(QtCore.QRect(15, 540, 970, 80)) 
        self.frameTotal.setObjectName("frameTotal")
        
        self.labelTotalTitle = QtWidgets.QLabel(self.frameTotal)
        self.labelTotalTitle.setGeometry(QtCore.QRect(20, 10, 200, 20))
        self.labelTotalTitle.setStyleSheet("color: #7f8c8d; font-size: 12px;")
        self.labelTotalTitle.setText("Total Pendapatan")

        self.labelTotalAngka = QtWidgets.QLabel(self.frameTotal)
        # Lebar label angka diperbesar (930) agar text align right-nya sampai ujung
        self.labelTotalAngka.setGeometry(QtCore.QRect(20, 30, 930, 40)) 
        fontTotal = QtGui.QFont()
        fontTotal.setPointSize(22)
        fontTotal.setBold(True)
        self.labelTotalAngka.setFont(fontTotal)
        self.labelTotalAngka.setStyleSheet("color: #1A1A2E;")
        self.labelTotalAngka.setText("Rp 0")
        self.labelTotalAngka.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignTrailing | QtCore.Qt.AlignVCenter)

        # --- EXPORT BUTTON ---
        self.btnExport = QtWidgets.QPushButton(self.centralwidget)
        self.btnExport.setGeometry(QtCore.QRect(15, 630, 970, 50))
        self.btnExport.setObjectName("btnExport")
        self.btnExport.setText("Export Detail ke Excel")
        self.btnExport.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- EVENT HANDLERS ---
        self.btnKembali.clicked.connect(self.goBack) 
        self.btnExport.clicked.connect(self.export_excel)

        # Data Holder for Export
        self.data_laporan = []
        
        # Initial Load
        QtCore.QTimer.singleShot(0, self.load_data)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Laporan Keuangan Detail"))
    
    def goBack(self):
        import dashboard_admin as da
        self.window = QtWidgets.QMainWindow()
        self.ui = da.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close()

    # --- BUSINESS LOGIC ---

    def load_data(self):
        conn = get_koneksi()
        if conn is None: return
        cursor = conn.cursor()

        try:
            # Query SQL Lengkap (JOIN dengan PAKET dan DETAIL)
            sql = """
                SELECT 
                    p.ID_PESANAN, 
                    p.TGL_MASUK, 
                    l.NAMA AS NAMA_LAYANAN,
                    GROUP_CONCAT(pk.NAMA_PAKET SEPARATOR ', ') AS DAFTAR_PAKET,
                    SUM(dp.KUANTITAS) AS TOTAL_BERAT,
                    p.JARAK_KM,
                    p.TOTAL_BIAYA
                FROM PESANAN p
                LEFT JOIN LAYANAN l ON p.ID_LAYANAN = l.ID_LAYANAN
                LEFT JOIN DETAIL_PESANAN dp ON p.ID_PESANAN = dp.ID_PESANAN
                LEFT JOIN PAKET pk ON dp.ID_PAKET = pk.ID_PAKET
                WHERE p.STATUS = 'Selesai' 
                GROUP BY p.ID_PESANAN, p.TGL_MASUK, l.NAMA, p.JARAK_KM, p.TOTAL_BIAYA
                ORDER BY p.TGL_MASUK DESC
            """
            cursor.execute(sql)
            result = cursor.fetchall()
            
            self.tableLaporan.setRowCount(0)
            total_pendapatan = 0
            self.data_laporan = [] 

            for row, data in enumerate(result):
                id_pesanan = str(data[0])
                tgl_masuk = str(data[1]) if data[1] else "-"
                nama_layanan = str(data[2]) if data[2] else "-"
                nama_paket = str(data[3]) if data[3] else "-"
                beratqty = int(data[4] if data[4] else 0)
                jarak_km = data[5] if data[5] else 0
                total_biaya = data[6] if data[6] else 0
                
                total_pendapatan += total_biaya
                
                self.tableLaporan.insertRow(row)
                
                self.tableLaporan.setItem(row, 0, QTableWidgetItem(id_pesanan)) 
                self.tableLaporan.setItem(row, 1, QTableWidgetItem(tgl_masuk))      
                self.tableLaporan.setItem(row, 2, QTableWidgetItem(nama_layanan)) 
                self.tableLaporan.setItem(row, 3, QTableWidgetItem(nama_paket)) 
                self.tableLaporan.setItem(row, 4, QTableWidgetItem(f"{beratqty}")) 
                self.tableLaporan.setItem(row, 5, QTableWidgetItem(f"{jarak_km} Km")) 
                self.tableLaporan.setItem(row, 6, QTableWidgetItem(f"Rp {total_biaya:,}")) 
                
                # Simpan untuk export
                self.data_laporan.append({
                    "ID Pesanan": id_pesanan,
                    "Tgl Masuk": tgl_masuk,
                    "Layanan": nama_layanan,
                    "Paket": nama_paket,
                    "Berat/Qty": beratqty,
                    "Jarak (Km)": jarak_km,
                    "Total Biaya": total_biaya
                })
            
            # Update Total UI
            self.labelTotalAngka.setText(f"Rp {total_pendapatan:,}")
            
        except Exception as e:
            QMessageBox.critical(None, "Database Error", f"Terjadi kesalahan saat memuat data:\n{e}")
        
        finally:
            cursor.close()
            conn.close()

    def export_excel(self):
        if not HAS_PANDAS:
            QMessageBox.warning(None, "Library Missing", "Modul 'pandas' tidak ditemukan.\nSilakan install dengan: pip install pandas openpyxl")
            return

        if not self.data_laporan:
            QMessageBox.warning(None, "Info", "Tidak ada data untuk diexport.")
            return

        try:
            filename, _ = QFileDialog.getSaveFileName(None, "Simpan Excel", "", "Excel Files (*.xlsx)")
            if filename:
                df = pd.DataFrame(self.data_laporan)
                df.to_excel(filename, index=False)
                QMessageBox.information(None, "Sukses", "Laporan berhasil diexport ke Excel!")
        except Exception as e:
            QMessageBox.critical(None, "Export Failed", f"Gagal menyimpan file:\n{e}")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())