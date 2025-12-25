# -*- coding: utf-8 -*-

from koneksi import get_koneksi
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QTableWidgetItem, QMessageBox, QDialog, QVBoxLayout, QLabel, QHeaderView, QDoubleSpinBox

import dashboard_admin as da 

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        self.MainWindow = MainWindow 
        
        MainWindow.setObjectName("MainWindow")
        MainWindow.setFixedSize(900, 600) 
        
        # --- STYLE SHEET ---
        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #1A1A2E; }
            QLabel { color: white; font-family: 'Segoe UI'; font-weight: bold; }
            
            QTableWidget {
                background-color: white; 
                border-radius: 10px;
                gridline-color: #ecf0f1;
                color: black;
            }
            QHeaderView::section {
                background-color: #0f206b; 
                color: white; 
                padding: 4px; 
                border: none;
            }
            
            QComboBox, QDoubleSpinBox, QLineEdit {
                background-color: white;
                border-radius: 5px;
                padding: 5px;
                color: black;
                font-weight: bold;
            }

            QPushButton {
                border-radius: 8px;
                font-weight: bold;
                color: white;
                padding: 8px;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # --- HEADER ---
        self.headerFrame = QtWidgets.QFrame(self.centralwidget)
        self.headerFrame.setGeometry(QtCore.QRect(0, 0, 900, 70))
        self.headerFrame.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #0f206b, stop:1 #22d0d6); border-bottom-left-radius: 20px; border-bottom-right-radius: 20px;")
        
        self.label_judul = QtWidgets.QLabel(self.headerFrame)
        self.label_judul.setGeometry(QtCore.QRect(0, 20, 900, 30))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.label_judul.setFont(font)
        self.label_judul.setAlignment(QtCore.Qt.AlignCenter)
        self.label_judul.setText("KELOLA PESANAN")
        self.label_judul.setStyleSheet("background: transparent;")

        # Tombol Kembali
        self.btn_back = QtWidgets.QPushButton(self.headerFrame)
        self.btn_back.setGeometry(QtCore.QRect(15, 15, 40, 40))
        self.btn_back.setText("<")
        self.btn_back.setStyleSheet("background-color: rgba(255,255,255, 50); font-size: 20px;")
        self.btn_back.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        # --- FIELD PENCARIAN ---
        self.inputCari = QtWidgets.QLineEdit(self.centralwidget)
        self.inputCari.setGeometry(QtCore.QRect(20, 85, 520, 35))
        self.inputCari.setPlaceholderText("🔎 Cari ID, Username, atau Status...")

        # --- TABEL PESANAN ---
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(20, 130, 520, 450)) 
        
        self.tableWidget.setColumnCount(5)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "User", "Layanan", "Status", "Total"]) 
        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents) # ID
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents) # User
        header.setSectionResizeMode(2, QHeaderView.Stretch)          # Layanan
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents) # Status
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents) # Total

        # --- DETAIL FRAME (KANAN) ---
        self.frameDetail = QtWidgets.QFrame(self.centralwidget)
        self.frameDetail.setGeometry(QtCore.QRect(555, 85, 330, 495)) 
        self.frameDetail.setStyleSheet("background-color: #16213e; border-radius: 20px;")

        # Judul Detail
        self.labelDetailTitle = QtWidgets.QLabel(self.frameDetail)
        self.labelDetailTitle.setGeometry(QtCore.QRect(20, 15, 290, 20))
        self.labelDetailTitle.setText("DETAIL PESANAN")
        self.labelDetailTitle.setAlignment(QtCore.Qt.AlignCenter)
        
        # Area Ringkasan Item
        self.textRingkasan = QtWidgets.QTextEdit(self.frameDetail)
        self.textRingkasan.setGeometry(QtCore.QRect(20, 40, 290, 180)) 
        self.textRingkasan.setReadOnly(True)
        self.textRingkasan.setStyleSheet("background-color: #1A1A2E; color: white; border: 1px dashed #aaa;")

        # Info Total
        self.labelTotal = QtWidgets.QLabel(self.frameDetail)
        self.labelTotal.setGeometry(QtCore.QRect(20, 230, 290, 30))
        self.labelTotal.setText("TOTAL: Rp 0")
        self.labelTotal.setStyleSheet("color: #e67e22; font-size: 20px; font-weight: bold;")
        self.labelTotal.setAlignment(QtCore.Qt.AlignCenter)

        # --- PREVIEW BUKTI ---
        self.labelBukti = QtWidgets.QLabel(self.frameDetail)
        self.labelBukti.setGeometry(QtCore.QRect(20, 280, 140, 80)) 
        self.labelBukti.setText("Bukti Bayar")
        self.labelBukti.setAlignment(QtCore.Qt.AlignCenter)
        self.labelBukti.setStyleSheet("border: 2px dashed #aaa; border-radius: 10px; color: #aaa; font-size: 10px;")
        self.labelBukti.setScaledContents(True)

        self.btnLihatFull = QtWidgets.QPushButton(self.frameDetail)
        self.btnLihatFull.setGeometry(QtCore.QRect(170, 280, 140, 35))
        self.btnLihatFull.setText("Lihat Bukti Full")
        self.btnLihatFull.setStyleSheet("background-color: #3498db;")
        
        # Tombol Aksi 
        self.btnTerima = QtWidgets.QPushButton(self.frameDetail)
        self.btnTerima.setGeometry(QtCore.QRect(20, 370, 140, 45))
        self.btnTerima.setText("Terima")
        self.btnTerima.setStyleSheet("background-color: #27ae60;")

        self.btnTolak = QtWidgets.QPushButton(self.frameDetail)
        self.btnTolak.setGeometry(QtCore.QRect(170, 370, 140, 45))
        self.btnTolak.setText("Tolak")
        self.btnTolak.setStyleSheet("background-color: #c0392b;")

        self.btnSelesai = QtWidgets.QPushButton(self.frameDetail)
        self.btnSelesai.setGeometry(QtCore.QRect(20, 430, 290, 30))
        self.btnSelesai.setText("Tandai Selesai")
        self.btnSelesai.setStyleSheet("background-color: #2980b9;")

        MainWindow.setCentralWidget(self.centralwidget)

        # --- KONEKSI SIGNAL/SLOT ---
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.btn_back.clicked.connect(self.goBack) 
        self.inputCari.textChanged.connect(self.load_data) 
        
        self.tableWidget.itemClicked.connect(self.pilih_baris)
        
        self.btnTerima.clicked.connect(lambda: self.update_status("Diproses"))
        self.btnTolak.clicked.connect(lambda: self.update_status("Ditolak"))
        self.btnSelesai.clicked.connect(lambda: self.update_status("Selesai"))
        self.btnLihatFull.clicked.connect(self.lihat_bukti_full)

        self.current_order_data = None
        self.load_data()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Kelola Pesanan"))

    def goBack(self):
        import dashboard_admin as da 
        self.window = QtWidgets.QMainWindow()
        self.ui = da.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close() 

    # --- LOGIKA PROGRAM ---
    
    def load_data(self):
        conn = get_koneksi()
        if conn is None: return
        cursor = conn.cursor()
        
        keyword = self.inputCari.text().strip()
        
        # QUERY: Sekarang kita ambil BUKTI_FOTO (BLOB) langsung
        sql = """
            SELECT 
                p.ID_PESANAN, 
                u.USERNAME, 
                p.STATUS, 
                p.TOTAL_BIAYA,
                p.TGL_MASUK,
                l.NAMA AS NAMA_LAYANAN,
                pb.BUKTI_FOTO,
                GROUP_CONCAT(
                    CONCAT(CAST(dp.KUANTITAS AS CHAR), ' ', pk.SATUAN, ' ', pk.NAMA_PAKET)
                    SEPARATOR ' | '
                ) AS RINGKASAN_PAKET
            FROM PESANAN p
            LEFT JOIN USERS u ON p.ID_USER = u.ID_USER
            LEFT JOIN LAYANAN l ON p.ID_LAYANAN = l.ID_LAYANAN
            LEFT JOIN PEMBAYARAN pb ON p.ID_PESANAN = pb.ID_PESANAN
            LEFT JOIN DETAIL_PESANAN dp ON p.ID_PESANAN = dp.ID_PESANAN
            LEFT JOIN PAKET pk ON dp.ID_PAKET = pk.ID_PAKET
        """
        
        where_clause = []
        if keyword:
            where_clause.append(f"""
                (p.ID_PESANAN LIKE '%{keyword}%' 
                OR u.USERNAME LIKE '%{keyword}%'
                OR p.STATUS LIKE '%{keyword}%')
            """)
            
        if where_clause:
            sql += " WHERE " + " AND ".join(where_clause)
        
        # Group By juga harus menyertakan pb.BUKTI_FOTO (meskipun BLOB)
        sql += """ 
             GROUP BY 
                 p.ID_PESANAN, u.USERNAME, p.STATUS, p.TOTAL_BIAYA, p.TGL_MASUK, 
                 NAMA_LAYANAN, pb.BUKTI_FOTO
             ORDER BY p.ID_PESANAN DESC
        """

        try:
            cursor.execute(sql)
            result = cursor.fetchall()
            
            self.tableWidget.setRowCount(0)
            
            for row, data in enumerate(result):
                self.tableWidget.insertRow(row)
                
                # Mapping data
                id_pesanan = str(data[0])
                username = str(data[1] if data[1] else 'Guest')
                status = str(data[2])
                total_biaya = data[3]
                tgl_masuk = str(data[4])
                nama_layanan = str(data[5] if data[5] else 'Tidak Ada Layanan')
                
                # DATA BLOB GAMBAR (Ini sekarang berisi bytes, bukan nama file)
                bukti_foto_blob = data[6] 
                
                ringkasan_paket_detail = str(data[7] if data[7] else 'Belum ada item')
                biaya_str = f"Rp {int(total_biaya):,}" if total_biaya else "Rp 0"

                # Masukkan ke Tabel
                self.tableWidget.setItem(row, 0, QTableWidgetItem(id_pesanan)) 
                self.tableWidget.setItem(row, 1, QTableWidgetItem(username))
                self.tableWidget.setItem(row, 2, QTableWidgetItem(nama_layanan)) 
                
                item_status = QTableWidgetItem(status)
                # self.style_status_item(item_status, status) # Panggil fungsi pewarnaan
                self.tableWidget.setItem(row, 3, item_status)
                
                self.tableWidget.setItem(row, 4, QTableWidgetItem(biaya_str))
                
                # Simpan data tersembunyi (BLOB disimpan di sini)
                order_data = {
                    'id_pesanan': id_pesanan,
                    'status': status,
                    'total_biaya': total_biaya,
                    'tgl_masuk': tgl_masuk,
                    'nama_layanan': nama_layanan,
                    'bukti_foto_blob': bukti_foto_blob, # Simpan BLOB-nya
                    'ringkasan_teks': ringkasan_paket_detail 
                }
                self.tableWidget.item(row, 0).setData(QtCore.Qt.UserRole, order_data)
            
        except Exception as e:
            QMessageBox.critical(None, "Database Error", f"Gagal memuat data:\n{e}")
             
        finally:
            cursor.close()
            conn.close()
            
    # def style_status_item(self, item, status):
    #     font_bold = QtGui.QFont("Segoe UI", 9, QtGui.QFont.Bold)
    #     if status == 'Pending':
    #         item.setForeground(QtGui.QColor("#e67e22"))
    #     elif status == 'Diproses':
    #         item.setForeground(QtGui.QColor("#3498db"))
    #     elif status == 'Selesai':
    #         item.setForeground(QtGui.QColor("#27ae60"))
    #         item.setFont(font_bold)
    #     elif status == 'Ditolak':
    #         item.setForeground(QtGui.QColor("#c0392b"))
            
    def pilih_baris(self):
        row = self.tableWidget.currentRow()
        if row < 0: return

        self.current_order_data = self.tableWidget.item(row, 0).data(QtCore.Qt.UserRole)
        data = self.current_order_data
        
        # Tampilkan detail
        ringkasan = f"Status: {data['status']}\nLayanan: {data['nama_layanan']}\n---\n"
        ringkasan += f"ITEMS:\n{data['ringkasan_teks']}"
        self.textRingkasan.setText(ringkasan)

        self.labelTotal.setText(f"TOTAL: Rp {int(data['total_biaya']):,}")

        # --- HANDLE GAMBAR DARI BLOB ---
        blob_data = data.get('bukti_foto_blob')
        
        if blob_data:
            # Konversi BLOB (bytes) menjadi QPixmap
            pixmap = QtGui.QPixmap()
            pixmap.loadFromData(blob_data)
            
            if not pixmap.isNull():
                self.labelBukti.setPixmap(pixmap.scaled(self.labelBukti.size(), QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation))
                self.current_image_blob = blob_data # Simpan untuk view full
            else:
                self.labelBukti.setText("Format Gambar Salah")
                self.labelBukti.setPixmap(QtGui.QPixmap())
                self.current_image_blob = None
        else:
            self.labelBukti.setText("Tidak ada foto")
            self.labelBukti.setPixmap(QtGui.QPixmap())
            self.current_image_blob = None

    def update_status(self, status):
        if not self.current_order_data:
             QMessageBox.warning(None, "Info", "Pilih pesanan dulu!")
             return

        id_pesanan = self.current_order_data['id_pesanan']
        if self.current_order_data['status'] == 'Selesai' and status in ('Diproses', 'Ditolak'):
            QMessageBox.warning(None, "Peringatan", "Status 'Selesai' tidak dapat diubah kembali.")
            return

        conn = get_koneksi()
        cursor = conn.cursor()
        cursor.execute("UPDATE PESANAN SET STATUS=%s WHERE ID_PESANAN=%s", (status, id_pesanan))
        conn.commit()
        conn.close()
        
        QMessageBox.information(None, "Sukses", f"Status diubah menjadi: {status}")
        self.load_data()

    def lihat_bukti_full(self):
        if hasattr(self, 'current_image_blob') and self.current_image_blob:
            # Konversi BLOB ke QPixmap lagi untuk tampilan penuh
            pixmap = QtGui.QPixmap()
            pixmap.loadFromData(self.current_image_blob)
            
            if not pixmap.isNull():
                d = QDialog()
                l = QLabel()
                # Tampilkan maksimal ukuran 800x600 agar tidak terlalu besar
                l.setPixmap(pixmap.scaled(800, 600, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation))
                layout = QVBoxLayout()
                layout.addWidget(l)
                d.setLayout(layout)
                d.setWindowTitle("Bukti Bayar Full")
                d.exec_()
        else:
             QMessageBox.warning(None, "Info", "Tidak ada gambar bukti untuk ditampilkan.")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())