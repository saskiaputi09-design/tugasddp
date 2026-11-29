import streamlit as st


def hitung_total(harga, jumlah, diskon):
    total_awal = harga * jumlah
    potongan = total_awal * (diskon / 100)
    return total_awal - potongan, potongan


st.title("Kalkulator Kasir Sederhana")
barang = st.text_input("Nama Barang", "Pulpen")
harga = st.number_input("Harga (Rp)", 0, 1000000, 5000)
jumlah = st.number_input("Jumlah", 1, 100, 3)
diskon = st.slider("Diskon (%)", 0, 50, 10)

if st.button("Hitung"):
    total_akhir, potongan = hitung_total(harga, jumlah, diskon)

    st.metric("Total Bayar", f"Rp {total_akhir:,.0f}")
    st.write(f"Barang: {barang} | Hemat: Rp {potongan:,.0f}")

    if total_akhir >= 20000:
        st.success("Dapat bonus stiker")
    else:
        st.warning("Belum dapat bonus stiker")

    grafik = {
        "Keterangan": ["Harga Satuan", "Potongan", "Total Bayar"],
        "Nilai": [harga, potongan, total_akhir],
    }
    st.bar_chart(grafik, x="Keterangan", y="Nilai")