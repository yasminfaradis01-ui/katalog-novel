import streamlit as st
import pandas as pd
import os

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Katalog Anggrek",
    layout="wide"
)

# =========================
# BANNER
# =========================
if os.path.exists("anggrekku.JPEG"):
    st.image("anggrekku.JPEG", use_container_width=True)

# =========================
# JUDUL
# =========================
st.title(" Koleksi Buku Berdasarkan Kategori")
st.divider()

# =========================
# MEMBACA DATA CSV
# =========================
try:
    if os.path.exists("data_anggrek1.csv"):

        df = pd.read_csv("data_anggrek1.csv")

        # Hapus data yang tidak memiliki foto
        df = df.dropna(subset=["foto"])

        # Ambil daftar kategori unik
        daftar_kategori = df["kategori"].unique()

        # =========================
        # TAMPILKAN DATA PER KATEGORI
        # =========================
        for kat in daftar_kategori:

            st.header(f"🌿 Buku Jenis {kat.capitalize()}")

            data_per_kat = df[df["kategori"] == kat]

            # Membuat 4 kolom
            cols = st.columns(4)

            for index, row in data_per_kat.reset_index().iterrows():

                nama_foto = str(row["foto"]).strip()

                with cols[index % 4]:

                    # Cek apakah file gambar ada
                    if os.path.exists(nama_foto):

                        st.image(
                            nama_foto,
                            use_container_width=True
                        )

                        st.subheader(row["nama"])

                        # Harga
                        st.markdown(
                            f"### **Rp {row['harga']:,}**"
                        )

                        # Status
                        st.markdown(
                            f"**Status:** {row['status']}"
                        )

                    else:
                        st.warning(
                            f"Foto '{nama_foto}' tidak ditemukan"
                        )

            st.divider()

    else:
        st.error("File 'data_anggrek1.csv' tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# =========================
# FOOTER / KONTAK
# =========================
st.write("")
st.write("")
st.divider()

st.subheader("📞 Hubungi Kami")

col_info1, col_info2 = st.columns(2)

# -------------------------
# ALAMAT
# -------------------------
with col_info1:
    st.markdown("""
    **Alamat Galeri:**  
    Jl. Braga No. 20 
    Kecamatan Jendral, Kota Bandung  
    Jawa Barat
    """)

# -------------------------
# WHATSAPP
# -------------------------
with col_info2:

    # Ganti dengan nomor WhatsApp Anda
    no_hp = "085601623108"

    pesan_wa = (
        "Halo, saya tertarik mengunjungi "
        "website buku di katalog Anda."
    )

    link_wa = (
        f"https://wa.me/{no_hp}"
        f"?text={pesan_wa.replace(' ', '%20')}"
    )

    st.markdown("**WhatsApp:**")

    st.link_button(
        "💬 Pesan Sekarang via WhatsApp",
        link_wa
    )

    st.caption(
        "© 2026 Toko Buku Digital - "
        "Semua Hak Dilindungi"
    )