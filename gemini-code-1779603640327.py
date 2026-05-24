import streamlit as st
import math

# Konfigurasi Halaman Web
st.set_page_config(page_title="Kalkulator Smart Fisika", page_icon="🔬", layout="wide")

# Header Utama Aplikasi
st.title("🔬 Aplikasi Web: Kalkulator Smart Fisika")
st.write("Selamat datang di aplikasi pembelajaran dan alat bantu hitung Fisika Praktis.")
st.markdown("---")

# Navigasi Menu Samping (Sidebar)
menu = st.sidebar.selectbox(
    "Pilih Menu Navigasi:",
    ["1. Sejarah, Pengertian & Tujuan", "2. Catatan Rumus", "3. Kalkulator Pintar", "4. Quiz Interaktif"]
)

# ==========================================
# MENU 1: SEJARAH, PENGERTIAN, & TUJUAN
# ==========================================
if menu == "1. Sejarah, Pengertian & Tujuan":
    st.header("📚 Sejarah, Pengertian, dan Tujuan")
    
    tab1, tab2, tab3 = st.tabs(["Sejarah Fisika Eksperimen", "Pengertian Mekanika & Fluida", "Tujuan Pengukuran"])
    
    with tab1:
        st.subheader("Materi & Sejarah Pengukuran")
        st.write("""
        Sejarah ilmu fisika tidak lepas dari perkembangan alat ukur. Sejak zaman Mesir Kuno dengan satuan *cubit*, 
        hingga revolusi ilmiah oleh **Galileo Galilei** dan **Sir Isaac Newton**, fisika bergeser dari sekadar filsafat 
        menjadi ilmu pasti berbasis eksperimen. 
        
        Pada abad ke-17, penemuan alat presisi seperti jangka sorong oleh **Pierre Vernier** (1631) mengubah cara ilmuwan 
        melihat akurasi. Pengukuran yang presisi memicu pemahaman mendalam tentang kerapatan material, viskositas fluida, 
        hingga perhitungan nilai galat (error) untuk menentukan tingkat validitas suatu eksperimen.
        """)
        
    with tab2:
        st.subheader("Pengertian Parameter Fisika")
        st.markdown("""
        *   **Kerapatan (Massa Jenis):** Ukuran seberapa padat massa suatu benda terkonsentrasi dalam volume tertentu.
        *   **Galat (Error Analysis):** Selisih antara hasil pengukuran dengan nilai yang sebenarnya atau nilai rata-rata.
        *   **Viskositas:** Ukuran kekentalan atau resistensi suatu fluida untuk mengalir.
        *   **Sudut Reposisi (Angle of Repose):** Sudut kemiringan maksimum konstan di mana tumpukan material granular (seperti pasir atau bubuk) tetap stabil tanpa longsor.
        """)
        
    with tab3:
        st.subheader("Tujuan Aplikasi ini")
        st.write("""
        1. **Digitalisasi Laboratorium:** Membantu mahasiswa, siswa, dan praktisi menganalisis data eksperimen fisik dengan cepat.
        2. **Meminimalkan Human Error:** Mengotomatisasi perhitungan rumit seperti viskositas Stokes atau analisis galat persentase.
        3. **Pembelajaran Interaktif:** Menggabungkan teori baku dengan alat hitung langsung serta evaluasi mandiri melalui Quiz.
        """)

# ==========================================
# MENU 2: CATATAN RUMUS
# ==========================================
elif menu == "2. Catatan Rumus":
    st.header("📝 Kumpulan Catatan Rumus Penting")
    
    with st.expander("1. Rumus Kerapatan (Massa Jenis)"):
        st.latex(r"\rho = \frac{m}{V}")
        st.write("Keterangan: $\rho$ = Kerapatan ($kg/m^3$ atau $g/cm^3$), $m$ = Massa ($kg$ atau $g$), $V$ = Volume ($m^3$ atau $cm^3$)")
        
    with st.expander("2. Rumus Analisis Galat (Error)"):
        st.markdown("**Galat Mutlak:**")
        st.latex(r"\Delta x = |x_{terukur} - x_{sebenarnya}|")
        st.markdown("**Galat Relatif (Persentase):**")
        st.latex(r"I = \frac{\Delta x}{x_{sebenarnya}} \times 100\%")
        
    with st.expander("3. Rumus Viskositas (Metode Bola Jatuh / Hukum Stokes)"):
        st.latex(r"\eta = \frac{2r^2g(\rho_b - \rho_f)}{9v}")
        st.write("Keterangan: $\eta$ = Viskositas ($Pa\cdot s$), $r$ = Jari-jari bola ($m$), $g$ = Percepatan gravitasi ($m/s^2$), $\rho_b$ = Kerapatan bola, $\rho_f$ = Kerapatan fluida, $v$ = Kecepatan terminal bola ($m/s$)")
        
    with st.expander("4. Cara Membaca Jangka Sorong"):
        st.write("""
        **Rumus Hasil Pembacaan:**
        $$\text{Hasil} = \text{Skala Utama (SU)} + (\text{Skala Nonius (SN)} \times \text{Ketelitian})$$
        *Umumnya ketelitian jangka sorong adalah 0.1 mm, 0.05 mm, atau 0.02 mm.*
        """)
        
    with st.expander("5. Rumus Sudut Reposisi"):
        st.latex(r"\tan(\theta) = \frac{h}{r} \implies \theta = \arctan\left(\frac{h}{r}\right)")
        st.write("Keterangan: $\theta$ = Sudut reposisi (derajat), $h$ = Tinggi tumpukan kerucut material, $r$ = Jari-jari alas kerucut tumpukan.")

# ==========================================
# MENU 3: KALKULATOR PINTAR
# ==========================================
elif menu == "3. Kalkulator Pintar":
    st.header("🧮 Kalkulator Pintar Fisika")
    
    sub_calc = st.selectbox(
        "Pilih Topik Perhitungan:",
        ["Kerapatan", "Mencari Nilai Galat", "Viskositas", "Membaca Jangka Sorong", "Sudut Reposisi", "Konversi Satuan"]
    )
    
    st.markdown("---")
    
    if sub_calc == "Kerapatan":
        st.subheader("Kalkulator Kerapatan (Massa Jenis)")
        massa = st.number_input("Masukkan Massa (g):", min_value=0.0, value=100.0, step=0.1)
        volume = st.number_input("Masukkan Volume (cm³):", min_value=0.001, value=50.0, step=0.1)
        
        if st.button("Hitung Kerapatan"):
            rho = massa / volume
            st.success(f"Kerapatan ($\rho$) = {rho:.4f} g/cm³ (atau {rho*1000:.1f} kg/m³)")
            
    elif sub_calc == "Mencari Nilai Galat":
        st.subheader("Kalkulator Analisis Galat Pengukuran")
        x_sebenarnya = st.number_input("Nilai Sebenarnya / Teoretis:", min_value=0.001, value=10.0)
        x_terukur = st.number_input("Nilai Hasil Pengukuran Laboratorium:", min_value=0.0, value=9.8)
        
        if st.button("Hitung Galat"):
            galat_mutlak = abs(x_terukur - x_sebenarnya)
            galat_relatif = (galat_mutlak / x_sebenarnya) * 100
            st.info(f"Galat Mutlak = {galat_mutlak:.4f}")
            st.success(f"Galat Relatif / Persentase Error = {galat_relatif:.2f}%")

    elif sub_calc == "Viskositas":
        st.subheader("Kalkulator Viskositas Cairan (Hukum Stokes)")
        r_bola = st.number_input("Jari-jari Bola (m):", min_value=0.0, value=0.005, format="%.5f")
        rho_b = st.number_input("Massa Jenis Bola (kg/m³):", min_value=0.0, value=7800.0)
        rho_f = st.number_input("Massa Jenis Cairan/Fluida (kg/m³):", min_value=0.0, value=1260.0)
        v_bola = st.number_input("Kecepatan Terminal Bola saat Jatuh (m/s):", min_value=0.001, value=0.5)
        g_grav = st.number_input("Percepatan Gravitasi (m/s²):", value=9.8)
        
        if st.button("Hitung Viskositas"):
            if rho_b <= rho_f:
                st.error("Massa jenis bola harus lebih besar dari massa jenis fluida agar bola dapat tenggelam!")
            else:
                eta = (2 * (r_bola**2) * g_grav * (rho_b - rho_f)) / (9 * v_bola)
                st.success(f"Viskositas Fluida ($\eta$) = {eta:.4f} Pa·s")

    elif sub_calc == "Membaca Jangka Sorong":
        st.subheader("Kalkulator Pembacaan Jangka Sorong")
        su = st.number_input("Skala Utama yang dilewati (cm):", min_value=0.0, value=2.3, step=0.1)
        sn = st.number_input("Garis Skala Nonius yang berhimpit lurus (angka murni):", min_value=0, max_value=100, value=5)
        ketelitian = st.selectbox("Ketelitian Jangka Sorong:", [0.1, 0.05, 0.02], help="Satuan dalam mm")
        
        if st.button("Konversi ke Hasil Ukur"):
            # Ubah skala nonius ke cm. (sn * ketelitian) masih dalam mm -> bagi 10 ke cm
            hasil_ukur = su + ((sn * ketelitian) / 10)
            st.success(f"Hasil Akhir Pengukuran = {hasil_ukur:.3f} cm atau {hasil_ukur*10:.2f} mm")

    elif sub_calc == "Sudut Reposisi":
        st.subheader("Kalkulator Sudut Reposisi (Bahan Granular/Serbuk)")
        h_tumpukan = st.number_input("Tinggi Kerucut Tumpukan Serbuk (cm):", min_value=0.001, value=5.0)
        r_tumpukan = st.number_input("Jari-jari Alas Kerucut Tumpukan (cm):", min_value=0.001, value=8.0)
        
        if st.button("Hitung Sudut Reposisi"):
            sudut_rad = math.atan(h_tumpukan / r_tumpukan)
            sudut_deg = math.degrees(sudut_rad)
            st.success(f"Sudut Reposisi ($\theta$) = {sudut_deg:.2f}° (Derajat)")
            if sudut_deg < 30:
                st.info("Karakteristik Sifat Alir: Sangat Baik (Free-flowing)")
            elif sudut_deg <= 45:
                st.info("Karakteristik Sifat Alir: Cukup Baik / Sedang")
            else:
                st.warning("Karakteristik Sifat Alir: Buruk (Kohesif/Sukar Mengalir)")

    elif sub_calc == "Konversi Satuan":
        st.subheader("Kalkulator Konversi Satuan Fisika Singkat")
        pilihan_konversi = st.radio("Pilih Jenis Konversi:", ["Panjang (m ke cm)", "Massa (kg ke gram)", "Volume ($m^3$ ke Liter)"])
        nilai_input = st.number_input("Masukkan Nilai Awal:", value=1.0)
        
        if pilihan_konversi == "Panjang (m ke cm)":
            st.write(f"Hasil: {nilai_input} m = **{nilai_input * 100} cm**")
        elif pilihan_konversi == "Massa (kg ke gram)":
            st.write(f"Hasil: {nilai_input} kg = **{nilai_input * 1000} gram**")
        elif pilihan_konversi == "Volume ($m^3$ ke Liter)":
            st.write(f"Hasil: {nilai_input} $m^3$ = **{nilai_input * 1000} Liter**")

# ==========================================
# MENU 4: QUIZ INTERAKTIF
# ==========================================
elif menu == "4. Quiz Interaktif":
    st.header("🧠 Uji Pemahaman: Quiz Fisika Pintar")
    st.write("Jawablah pertanyaan di bawah ini untuk menguji pemahaman teori praktikum Anda!")
    
    with st.form("quiz_form"):
        # Pertanyaan 1
        q1 = st.radio(
            "1. Jika Anda mengukur diameter pipa kecil dengan presisi tinggi hingga fraksi milimeter, alat manakah yang paling cocok?",
            ["Meteran gulung", "Jangka Sorong", "Penggaris kayu", "Termometer"]
        )
        
        # Pertanyaan 2
        q2 = st.radio(
            "2. Cairan yang sangat kental dan lambat mengalir (seperti madu atau gliserin) memiliki nilai parameter apa yang tinggi?",
            ["Sudut reposisi", "Kecepatan terminal", "Viskositas", "Galat Relatif"]
        )
        
        # Pertanyaan 3
        q3 = st.radio(
            "3. Jika massa suatu balok kayu adalah 200 gram dan volumenya adalah 250 cm³, bagaimanakah sifat terapung benda tersebut di air biasa ($\rho_{air} = 1\\text{ g/cm}^3$)?",
            ["Tenggelam karena kerapatannya > 1", "Terapung karena kerapatannya = 0.8 g/cm³", "Melayang tepat di tengah", "Meledak"]
        )
        
        submit_quiz = st.form_submit_button("Kirim Jawaban")
        
    if submit_quiz:
        score = 0
        
        # Koreksi Q1
        if q1 == "Jangka Sorong":
            score += 1
        else:
            st.error("Nomor 1 Salah. Jangka sorong digunakan untuk pengukuran diameter dalam/luar objek kecil secara presisi.")
            
        # Koreksi Q2
        if q2 == "Viskositas":
            score += 1
        else:
            st.error("Nomor 2 Salah. Hambatan fluida untuk mengalir disebut Viskositas.")
            
        # Koreksi Q3
        if q3 == "Terapung karena kerapatannya = 0.8 g/cm³":
            score += 1
        else:
            st.error("Nomor 3 Salah. Kerapatan kayu = 200/250 = 0.8 g/cm³. Karena kurang dari 1 g/cm³ (air), benda akan terapung.")
            
        # Skor Akhir
        if score == 3:
            st.balloons()
            st.success("Selamat! Skor Anda Sempurna: 3 / 3. Anda memahami konsep dasar laboratorium fisika dengan sangat baik!")
        else:
            st.warning(f"Skor Anda: {score} / 3. Silakan baca kembali ringkasan catatan rumus dan pengertian di menu 1 dan 2.")