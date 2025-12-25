# -*- coding: utf-8 -*-

import os
# shutil TIDAK PERLU LAGI karena kita simpan ke database langsung
from PyQt5 import QtCore, QtGui, QtWidgets
from Pesanan import PesananModel
import konfirmasipesanan as kp
import dashboardpengguna as dp

class Ui_FramePembayaran(object):
    def setupUi(self, FramePembayaran):
        FramePembayaran.setObjectName("FramePembayaran")
        FramePembayaran.resize(430, 520)
        FramePembayaran.setMinimumSize(QtCore.QSize(430, 520))
        FramePembayaran.setMaximumSize(QtCore.QSize(430, 520))
        
        # --- STYLE SHEET ---
        FramePembayaran.setStyleSheet("""
            QFrame#FramePembayaran {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #0f206b, stop:1 #22d0d6);
                font-family: 'Segoe UI', sans-serif;
                border: none;
            }
            QLabel {
                color: white;
                background-color: transparent;
            }
            QLabel#labelTitle {
                font-size: 20px;
                font-weight: bold;
            }
            QPushButton {
                background-color: #0f1b57; 
                color: white;
                border-radius: 12px;
                padding: 10px; 
                font-weight: bold;
                font-size: 11pt;
                border: 1px solid white;
            }
            QPushButton:hover {
                background-color: #22d0d6;
                color: #0f1b57;
                border: 1px solid #0f1b57;
            }
            QPushButton#btnKembali {
                background-color: #0a123d;
                border: none;
            }
            QPushButton#btnKembali:hover {
                background-color: #1e3b8a;
                color: white;
                border: none;
            }
            QLabel#labelPratinjau {
                background-color: #ffffff;
                color: #0f1b57;
                border: 2px solid #0f1b57;
                border-radius: 10px;
                font-weight: 500;
            }
        """)
        
        FramePembayaran.setFrameShape(QtWidgets.QFrame.StyledPanel)
        FramePembayaran.setFrameShadow(QtWidgets.QFrame.Raised)
        
        # --- UI COMPONENTS ---
        self.labelTitle = QtWidgets.QLabel(FramePembayaran)
        self.labelTitle.setGeometry(QtCore.QRect(50, 20, 324, 24))
        self.labelTitle.setAlignment(QtCore.Qt.AlignCenter)
        self.labelTitle.setObjectName("labelTitle")
        
        self.labelTotalBayarText = QtWidgets.QLabel(FramePembayaran)
        self.labelTotalBayarText.setGeometry(QtCore.QRect(20, 59, 144, 19))
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelTotalBayarText.setFont(font)
        self.labelTotalBayarText.setObjectName("labelTotalBayarText")
        
        self.labelTotalBayarValue = QtWidgets.QLabel(FramePembayaran)
        self.labelTotalBayarValue.setGeometry(QtCore.QRect(20, 80, 32, 29))
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.labelTotalBayarValue.setFont(font)
        self.labelTotalBayarValue.setAlignment(QtCore.Qt.AlignCenter)
        self.labelTotalBayarValue.setObjectName("labelTotalBayarValue")
        
        self.btnPilihFile = QtWidgets.QPushButton(FramePembayaran)
        self.btnPilihFile.setGeometry(QtCore.QRect(20, 137, 391, 40))
        self.btnPilihFile.setObjectName("btnPilihFile")
        
        self.labelFileSelected = QtWidgets.QLabel(FramePembayaran)
        self.labelFileSelected.setGeometry(QtCore.QRect(20, 192, 391, 16))
        self.labelFileSelected.setObjectName("labelFileSelected")
        
        self.btnKonfirmasiPembayaran = QtWidgets.QPushButton(FramePembayaran)
        self.btnKonfirmasiPembayaran.setGeometry(QtCore.QRect(20, 410, 391, 40))
        self.btnKonfirmasiPembayaran.setObjectName("btnKonfirmasiPembayaran")
        
        self.btnKembali = QtWidgets.QPushButton(FramePembayaran)
        self.btnKembali.setGeometry(QtCore.QRect(20, 460, 391, 38))
        self.btnKembali.setObjectName("btnKembali")
        
        self.labelPratinjau = QtWidgets.QLabel(FramePembayaran)
        self.labelPratinjau.setGeometry(QtCore.QRect(20, 220, 391, 180))
        self.labelPratinjau.setMinimumSize(QtCore.QSize(0, 180))
        self.labelPratinjau.setFrameShape(QtWidgets.QFrame.Box)
        self.labelPratinjau.setAlignment(QtCore.Qt.AlignCenter)
        self.labelPratinjau.setObjectName("labelPratinjau")

        self.retranslateUi(FramePembayaran)
        QtCore.QMetaObject.connectSlotsByName(FramePembayaran)
        
        self.btnPilihFile.clicked.connect(self.pilih_bukti)
        self.btnKonfirmasiPembayaran.clicked.connect(self.simpan_final)
        self.btnKembali.clicked.connect(self.kembali_ke_konfirmasi)

    def retranslateUi(self, FramePembayaran):
        _translate = QtCore.QCoreApplication.translate
        FramePembayaran.setWindowTitle(_translate("FramePembayaran", "Pembayaran"))
        self.labelTitle.setText(_translate("FramePembayaran", "PEMBAYARAN & UPLOAD BUKTI"))
        self.labelTotalBayarText.setText(_translate("FramePembayaran", "TOTAL TAGIHAN:"))
        self.labelTotalBayarValue.setText(_translate("FramePembayaran", "Rp 0"))
        self.btnPilihFile.setText(_translate("FramePembayaran", "PILIH FOTO BUKTI TRANSFER"))
        self.labelFileSelected.setText(_translate("FramePembayaran", "File terpilih: Belum ada file."))
        self.btnKonfirmasiPembayaran.setText(_translate("FramePembayaran", "KONFIRMASI PEMBAYARAN & KIRIM BUKTI"))
        self.btnKembali.setText(_translate("FramePembayaran", "← Kembali ke Konfirmasi"))
        self.labelPratinjau.setText(_translate("FramePembayaran", "Area Pratinjau Bukti Pembayaran"))

    def set_data_pembayaran(self, data):
        self.data_final = data
        total_rp = f"Rp {int(data['total']):,}".replace(",", ".")
        self.labelTotalBayarValue.setText(total_rp)
        self.labelTotalBayarValue.adjustSize()

    def pilih_bukti(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(None, "Pilih Bukti Pembayaran", "", "Images (*.png *.jpg *.jpeg)")
        if path:
            self.file_path = path 
            self.labelFileSelected.setText(f"Terpilih: {os.path.basename(path)}")
            # Preview tetap pakai file lokal
            pixmap = QtGui.QPixmap(path)
            self.labelPratinjau.setPixmap(pixmap.scaled(self.labelPratinjau.size(), QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation))

    def simpan_final(self):
        # 1. Validasi
        if not hasattr(self, 'file_path'):
            QtWidgets.QMessageBox.warning(None, "Peringatan", "Silakan upload foto bukti transfer terlebih dahulu!")
            return

        model = PesananModel()
        
        # 2. Simpan Pesanan ke DB
        id_pesanan = model.simpan_final(self.data_final)
        
        if id_pesanan:
            try:
                # --- LOGIKA BARU: BACA FILE JADI BINARY ---
                
                # Baca file gambar sebagai bytes (binary)
                with open(self.file_path, 'rb') as file:
                    binary_foto = file.read()
                
                # 3. Kirim data Binary ke Database
                # (Tidak perlu simpan ke folder uploads lagi)
                if model.simpan_pembayaran(id_pesanan, binary_foto):
                    QtWidgets.QMessageBox.information(None, "Berhasil", "Pesanan & Bukti Pembayaran (Database) Berhasil Dikirim!")
                    
                    self.window_dash = QtWidgets.QMainWindow()
                    self.ui_dash = dp.Ui_DashboardPengguna()
                    self.ui_dash.setupUi(self.window_dash)
                    self.window_dash.show()
                    
                    QtWidgets.QApplication.activeWindow().close()
                else:
                    QtWidgets.QMessageBox.warning(None, "Info", "Pesanan tersimpan, tapi bukti gagal masuk database.")

            except Exception as e:
                print(f"Error Binary Upload: {e}")
                QtWidgets.QMessageBox.critical(None, "Error", f"Gagal membaca file gambar.\nDetail: {e}")
        else:
            QtWidgets.QMessageBox.critical(None, "Error", "Gagal menyimpan pesanan ke database!")

    def kembali_ke_konfirmasi(self):
        self.window = QtWidgets.QFrame()
        self.ui = kp.Ui_FrameKonfirmasiPesanan()
        self.ui.setupUi(self.window)
        
        if hasattr(self, 'data_final'):
            self.ui.set_data_konfirmasi(self.data_final)
            
        self.window.show()
        QtWidgets.QApplication.activeWindow().close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    FramePembayaran = QtWidgets.QFrame()
    ui = Ui_FramePembayaran()
    ui.setupUi(FramePembayaran)
    FramePembayaran.show()
    sys.exit(app.exec_())