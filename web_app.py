from flask import Flask, render_template, request, redirect, url_for, send_file
import os
import pandas as pd
import io
from logic import SistemAntrean

app = Flask(__name__)
base_dir = os.path.dirname(os.path.abspath(__file__))
data_file = os.path.join(base_dir, "klinik_data.json")
sistem = SistemAntrean(data_file)

@app.route('/')
def index():
    antrean = sistem.antrean
    antrean_data = []
    for i, p in enumerate(antrean):
        antrean_data.append({
            'no': i + 1,
            'id': p.id_antrean,
            'nama': p.nama,
            'kategori': p.kategori,
            'estimasi': sistem.get_estimasi(i)
        })
    return render_template('index.html', antrean=antrean_data, riwayat=sistem.riwayat)

@app.route('/tambah', methods=['GET', 'POST'])
def tambah():
    if request.method == 'POST':
        nama = request.form['nama']
        kategori = request.form['kategori']
        sistem.tambah_pasien(nama, kategori)
        return redirect(url_for('index'))
    return render_template('tambah.html')

@app.route('/cari', methods=['GET', 'POST'])
def cari():
    hasil = []
    keyword = request.args.get('keyword', '')
    if keyword:
        hasil = sistem.cari_pasien(keyword)
    return render_template('cari.html', hasil=hasil, keyword=keyword)

@app.route('/panggil')
def panggil():
    sistem.panggil_pasien()
    return redirect(url_for('index'))

@app.route('/riwayat/hapus')
def hapus_riwayat():
    sistem.hapus_riwayat()
    return redirect(url_for('index'))

@app.route('/export/<format>')
def export_data(format):
    antrean = sistem.antrean
    data = []
    for i, p in enumerate(antrean):
        data.append({
            'No': i + 1,
            'ID': p.id_antrean,
            'Nama': p.nama,
            'Kategori': p.kategori,
            'Estimasi': f"{sistem.get_estimasi(i)} menit"
        })
    df = pd.DataFrame(data)
    
    if format == 'csv':
        output = io.StringIO()
        df.to_csv(output, index=False)
        output.seek(0)
        return send_file(io.BytesIO(output.getvalue().encode()), mimetype='text/csv', download_name='antrean.csv', as_attachment=True)
    elif format == 'excel':
        output = io.BytesIO()
        df.to_excel(output, index=False)
        output.seek(0)
        return send_file(output, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', download_name='antrean.xlsx', as_attachment=True)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
