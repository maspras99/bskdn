import streamlit as st

# Fungsi Kategori berdasarkan Skor Final (Pedoman IGA 2025 Hal. 12)
def get_kategori(score):
    if score > 65.01:
        return "Sangat Inovatif", "green"
    elif 40.01 <= score <= 65.00:
        return "Inovatif", "blue"
    elif 0.01 <= score <= 40.00:
        return "Kurang Inovatif", "orange"
    else:
        return "Tidak Dapat Dinilai", "red"

st.set_page_config(page_title="Kalkulator IID 2025", layout="centered")

st.title("🧮 Simulasi Perhitungan IID 2025")
st.write("Alur perhitungan berdasarkan Pedoman Umum IGA Tahun 2025.")

# --- STEP 1: INPUT DASAR ---
st.header("1. Input Data Dasar")
col_input1, col_input2 = st.columns(2)

with col_input1:
    n = st.number_input("Jumlah Inovasi (n)", min_value=0, value=20, step=1)
    
with col_input2:
    yandas_count = st.number_input("Jumlah Urusan Pelayanan Dasar", min_value=0, max_value=6, value=3)
    st.caption("Minimal 3 urusan agar mendapat skor jumlah inovasi.")

# --- STEP 2: SKOR SPD (Satuan Pemerintahan Daerah) ---
st.header("2. Skor Aspek SPD")
st.info("SPD terdiri dari 15 indikator makro. Skor Maksimal = 63.")
spd_actual = st.slider("Total Perolehan Skor 15 Indikator SPD", 0, 63, 45)

# --- STEP 3: SKOR SID (Satuan Inovasi Daerah) ---
st.header("3. Skor Aspek SID")

# A. Kematangan (Rata-rata 20 Indikator per Inovasi)
st.subheader("A. Kematangan Inovasi")
avg_kematangan = st.slider("Rata-rata Skor Kematangan (20 Indikator)", 0.0, 111.0, 85.0)

# Rumus Rata-rata SID (Hal. 11)
pembagi = max(10, n)
skor_rata_sid = (avg_kematangan * n) / pembagi

st.latex(rf"Skor\_Rata\_SID = \frac{{ {avg_kematangan} \times {n} }}{{ \max(10, {n}) }} = {skor_rata_sid:.2f}")

# B. Skor Jumlah Inovasi (Hal. 11)
st.subheader("B. Skor Jumlah Inovasi")
syarat_yandas = yandas_count >= 3
if syarat_yandas:
    n_capped = min(n, 200)
    skor_jml = n_capped * 0.38
    status_yandas = "Terpenuhi"
else:
    skor_jml = 0.0
    status_yandas = "Tidak Terpenuhi"

st.latex(rf"Skor\_Jml = \min({n}, 200) \times 0.38 = {skor_jml:.2f}")
st.caption(f"Status Syarat 3 Urusan Wajib: {status_yandas}")

# Total SID
total_sid = skor_rata_sid + skor_jml

# --- STEP 4: PERHITUNGAN IID AKHIR ---
st.header("4. Hasil Akhir (Indeks Inovasi Daerah)")

total_skor_semua = spd_actual + total_sid
iid = (total_skor_semua / 250) * 100
kategori, warna = get_kategori(iid)

# Menampilkan Rumus Final dengan Nilai
st.markdown("### Rumus Perhitungan Final:")
st.latex(rf"IID = \left( \frac{{ SPD({spd_actual}) + SID({total_sid:.2f}) }}{{ 250 }} \right) \times 100")

# Menampilkan Hasil
st.divider()
res_col1, res_col2 = st.columns(2)
with res_col1:
    st.metric("Total Skor Perolehan", f"{total_skor_semua:.2f} / 250")
with res_col2:
    st.metric("Indeks Inovasi Daerah (IID)", f"{iid:.2f}")

st.markdown(f"### Kategori: :{warna}[{kategori}]")