import streamlit as st
import json
from datetime import datetime

st.set_page_config(
    page_title="DonasiKita — Bersama Membantu Sesama",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400&display=swap');
    html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }
    .stApp { background: #faf5f5; }

    .hero {
        background: linear-gradient(135deg, #E63946 0%, #9d0208 100%);
        border-radius: 20px; padding: 2.2rem 2.5rem;
        color: white; text-align: center; margin-bottom: 1.5rem;
        position: relative; overflow: hidden;
    }
    .hero::before { content: "❤️"; position: absolute; top: -20px; right: -10px; font-size: 8rem; opacity: 0.07; }
    .hero h1 { margin: 0; font-size: 2rem; font-weight: 800; letter-spacing: -0.5px; }
    .hero p  { margin: 0.5rem 0 0; opacity: 0.88; font-size: 1rem; }
    .hero .tagline {
        display: inline-block; background: rgba(255,255,255,0.18);
        border-radius: 20px; padding: 0.25rem 1rem;
        font-size: 0.8rem; margin-top: 0.7rem; letter-spacing: 0.3px;
    }

    .stat-row { display: flex; gap: 1rem; margin-bottom: 1.5rem; }
    .stat-card {
        flex: 1; background: white; border-radius: 14px; padding: 1.1rem 1rem;
        text-align: center; border: 1px solid #fde8e8;
        box-shadow: 0 4px 16px rgba(230,57,70,0.08); transition: transform 0.2s;
    }
    .stat-card:hover { transform: translateY(-2px); }
    .stat-card .icon { font-size: 1.5rem; margin-bottom: 0.3rem; }
    .stat-card .val  { font-size: 1.35rem; font-weight: 800; color: #E63946; line-height: 1.1; }
    .stat-card .lbl  { font-size: 0.73rem; color: #999; margin-top: 3px; font-weight: 500; }

    .chat-area {
        background: white; border-radius: 16px;
        padding: 1.2rem 1.2rem 0.5rem;
        min-height: 360px; max-height: 420px; overflow-y: auto;
        border: 1px solid #fde8e8;
        box-shadow: 0 4px 20px rgba(230,57,70,0.07); margin-bottom: 0.8rem;
    }
    .bubble-user {
        background: linear-gradient(135deg, #E63946, #9d0208); color: white;
        border-radius: 18px 18px 4px 18px; padding: 0.65rem 1rem;
        margin: 0.3rem 0 0.3rem auto; max-width: 72%; width: fit-content;
        font-size: 0.91rem; line-height: 1.5;
        box-shadow: 0 3px 10px rgba(230,57,70,0.25);
    }
    .bubble-bot {
        background: #fff9f9; color: #1a1a1a;
        border-radius: 18px 18px 18px 4px; padding: 0.65rem 1rem;
        margin: 0.3rem auto 0.3rem 0; max-width: 72%; width: fit-content;
        font-size: 0.91rem; line-height: 1.6;
        border: 1px solid #fde8e8; box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        white-space: pre-wrap;
    }
    .role-label { font-size: 0.68rem; color: #bbb; margin-bottom: 2px; font-weight: 600; letter-spacing: 0.3px; }

    .stButton > button {
        border-radius: 22px !important; border: 1.5px solid #E63946 !important;
        color: #E63946 !important; background: white !important;
        font-size: 0.81rem !important; font-weight: 600 !important;
        padding: 0.35rem 0.7rem !important; transition: all 0.18s ease !important;
        box-shadow: 0 2px 6px rgba(230,57,70,0.1) !important;
    }
    .stButton > button:hover {
        background: #E63946 !important; color: white !important;
        box-shadow: 0 4px 12px rgba(230,57,70,0.3) !important;
        transform: translateY(-1px) !important;
    }

    /* Progress bar */
    .prog-card {
        background: white; border-radius: 14px; padding: 1rem 1.1rem;
        margin-bottom: 0.8rem; border-left: 4px solid #E63946;
        box-shadow: 0 3px 12px rgba(230,57,70,0.08);
    }
    .prog-card h4   { margin: 0 0 0.2rem; color: #E63946; font-size: 0.9rem; font-weight: 700; }
    .prog-card .desc{ margin: 0 0 0.6rem; font-size: 0.78rem; color: #666; }
    .prog-bg  { background: #f5e5e5; border-radius: 10px; height: 10px; overflow: hidden; margin-bottom: 4px; }
    .prog-fill{ background: linear-gradient(90deg, #E63946, #9d0208); border-radius: 10px; height: 10px; transition: width 0.6s ease; }
    .prog-meta{ display:flex; justify-content:space-between; font-size:0.73rem; }
    .prog-meta .collected{ color:#E63946; font-weight:700; }
    .prog-meta .target   { color:#bbb; }
    .prog-pct {
        display: inline-block; background: #fff0f0;
        color: #E63946; border-radius: 20px;
        padding: 1px 8px; font-size: 0.72rem;
        font-weight: 700; margin-bottom: 6px;
    }
    .prog-new-badge {
        display: inline-block; background: #E63946;
        color: white; border-radius: 20px;
        padding: 1px 8px; font-size: 0.68rem;
        font-weight: 700; margin-left: 6px; animation: pulse 1.5s infinite;
    }
    @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.6} }

    .section-title {
        font-size: 0.8rem; font-weight: 700; color: #aaa;
        letter-spacing: 1px; text-transform: uppercase; margin: 1rem 0 0.5rem;
    }
    [data-testid="stSidebar"] { background-color: #fff8f8; }
    #MainMenu, footer, header { visibility: hidden; }
    .stChatInput textarea { border-radius: 14px !important; border: 2px solid #fde8e8 !important; }
    .stChatInput textarea:focus { border-color: #E63946 !important; box-shadow: 0 0 0 3px rgba(230,57,70,0.1) !important; }
</style>
""", unsafe_allow_html=True)

# ─── Load Data ────────────────────────────────────────────────────────────────
with open("data_donasi.json", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

# ─── Session State ────────────────────────────────────────────────────────────
if "messages"       not in st.session_state: st.session_state.messages       = []
if "donation_count" not in st.session_state: st.session_state.donation_count = 0
if "last_donation"  not in st.session_state: st.session_state.last_donation  = None
if "show_success"   not in st.session_state: st.session_state.show_success   = None

# Inisialisasi progress program dari data JSON ke session state
# sehingga bisa diupdate real-time tanpa mengubah file
if "program_progress" not in st.session_state:
    st.session_state.program_progress = {
        p["nama"]: p.get("terkumpul", 0) for p in raw_data["program"]
    }

# Gabungkan data JSON dengan progress live dari session state
# Buat deep copy agar tidak memodifikasi raw_data
import copy
data = copy.deepcopy(raw_data)
for p in data["program"]:
    p["terkumpul"] = st.session_state.program_progress.get(p["nama"], p.get("terkumpul", 0))

# ─── Helper ───────────────────────────────────────────────────────────────────
def rp(n): return f"Rp {int(n):,}".replace(",", ".")
def now(): return datetime.now().strftime("%H:%M")
def pct_of(terkumpul, target): return min(round(terkumpul / target * 100), 100) if target else 0

# ─── Chatbot Logic ────────────────────────────────────────────────────────────
def chatbot_response(text: str) -> str:
    t = text.lower()

    if any(k in t for k in ["halo","hai","hello","hi","selamat pagi","selamat siang","selamat malam","selamat sore","selamat datang"]):
        return ("Halo! Selamat datang di DonasiKita 👋❤️\n\nSaya siap membantu Anda.\n\n"
                "Silakan tanyakan tentang:\n📚 Program pendidikan\n🏥 Program kesehatan\n"
                "🌋 Bantuan bencana\n💝 Cara berdonasi\n📋 Semua program aktif")

    elif any(k in t for k in ["program","semua","donasi apa","apa saja","bantuan apa","list"]):
        hasil = "📋 Berikut program donasi aktif kami:\n\n"
        for i, p in enumerate(data["program"], 1):
            pct = pct_of(p["terkumpul"], p["target"])
            hasil += f"{i}. ✅ {p['nama']}\n   {p['deskripsi']}\n   🎯 Target: {rp(p['target'])} | Progress: {pct}%\n\n"
        hasil += "Ketik nama program untuk info lebih lengkap!"
        return hasil.strip()

    elif any(k in t for k in ["pendidikan","sekolah","beasiswa","belajar","pelajar","siswa","mahasiswa"]):
        p = next((x for x in data["program"] if "pendidikan" in x["nama"].lower()), None)
        detail = f"\n🎯 Target: {rp(p['target'])}\n📈 Terkumpul: {rp(p['terkumpul'])} ({pct_of(p['terkumpul'],p['target'])}%)" if p else ""
        return ("📚 Donasi Pendidikan\n\nMembantu anak-anak kurang mampu mendapat pendidikan layak.\n\n"
                "Manfaat:\n• Biaya SPP\n• Buku & alat tulis\n• Seragam sekolah\n• Beasiswa berprestasi"
                + detail + "\n\nKetik 'cara donasi' untuk berdonasi 💝")

    elif any(k in t for k in ["kesehatan","rumah sakit","berobat","obat","medis","dokter","sakit","operasi"]):
        p = next((x for x in data["program"] if "kesehatan" in x["nama"].lower()), None)
        detail = f"\n🎯 Target: {rp(p['target'])}\n📈 Terkumpul: {rp(p['terkumpul'])} ({pct_of(p['terkumpul'],p['target'])}%)" if p else ""
        return ("🏥 Donasi Kesehatan\n\nAkses layanan kesehatan yang layak untuk semua.\n\n"
                "Dana untuk:\n• Biaya pengobatan & operasi\n• Obat-obatan\n• Posyandu & imunisasi\n• Ambulans gratis"
                + detail + "\n\nKetik 'cara donasi' untuk berdonasi 💝")

    elif any(k in t for k in ["bencana","banjir","gempa","longsor","tsunami","kebakaran","darurat","korban"]):
        p = next((x for x in data["program"] if "bencana" in x["nama"].lower()), None)
        detail = f"\n🎯 Target: {rp(p['target'])}\n📈 Terkumpul: {rp(p['terkumpul'])} ({pct_of(p['terkumpul'],p['target'])}%)" if p else ""
        return ("🌋 Donasi Bencana Alam\n\nRespons cepat untuk korban bencana di Indonesia.\n\n"
                "Bantuan:\n• Sembako & logistik\n• Tenda & hunian sementara\n• Air bersih & sanitasi\n• Trauma healing"
                + detail + "\n\nKetik 'cara donasi' untuk berdonasi 💝")

    elif any(k in t for k in ["cara donasi","cara","transfer","bayar","rekening","bank","qris","ovo","gopay","dana","nomor"]):
        st.balloons()
        return ("💝 Terima kasih atas niat baik Anda!\n\n"
                "━━━━━━━━━━━━━━━━━━\n🏦 Transfer Bank\n\n"
                "  BCA     : 1234567890\n  Mandiri : 0987654321\n  a.n Yayasan DonasiKita\n\n"
                "━━━━━━━━━━━━━━━━━━\n📱 Dompet Digital\n\n"
                "  GoPay / OVO / Dana : 081215376856\n\n"
                "━━━━━━━━━━━━━━━━━━\n"
                "Kirim bukti ke WhatsApp:\n📲 wa.me/6281215376856\n\n"
                "Sertakan nama, nominal & program donasi.\nJazakallah khairan 🤲")

    elif any(k in t for k in ["kontak","hubungi","whatsapp","telepon","email","alamat","kantor"]):
        return ("📞 Hubungi Kami\n\n💬 WhatsApp : wa.me/6281215376856\n"
                "📧 Email     : donasi@donasikita.org\n📍 Alamat   : Jl. Peduli No. 1, Jakarta\n\n"
                "Jam layanan:\nSenin–Jumat : 08.00–17.00 WIB\nSabtu        : 08.00–13.00 WIB")

    elif any(k in t for k in ["terima kasih","makasih","thanks","thank you"]):
        return ("Sama-sama! 😊❤️\n\nKebaikan Anda sangat berarti bagi mereka yang membutuhkan.\n"
                "Semoga menjadi amal jariyah yang terus mengalir 🤲\n\nAda yang bisa saya bantu lagi?")

    else:
        return ("Maaf, saya belum memahami pertanyaan itu 🙏\n\n"
                "Coba tanyakan:\n📚 'pendidikan'\n🏥 'kesehatan'\n🌋 'bencana'\n"
                "💝 'cara donasi'\n📋 'semua program'\n📞 'kontak'")

# ─── Fungsi Progress Card ─────────────────────────────────────────────────────
def render_progress_cards(highlight=None):
    for p in data["program"]:
        terkumpul = p["terkumpul"]
        target    = p["target"]
        pct       = pct_of(terkumpul, target)
        is_new    = highlight == p["nama"]
        badge     = '<span class="prog-new-badge">+update</span>' if is_new else ""
        st.markdown(f"""
        <div class="prog-card">
            <h4>{p['nama']} {badge}</h4>
            <p class="desc">{p['deskripsi']}</p>
            <span class="prog-pct">{pct}% tercapai</span>
            <div class="prog-bg">
                <div class="prog-fill" style="width:{pct}%"></div>
            </div>
            <div class="prog-meta">
                <span class="collected">Terkumpul: {rp(terkumpul)}</span>
                <span class="target">Target: {rp(target)}</span>
            </div>
        </div>""", unsafe_allow_html=True)

# ─── Layout ───────────────────────────────────────────────────────────────────
main_col, info_col = st.columns([3, 2], gap="large")

with main_col:
    st.markdown("""
    <div class="hero">
        <h1>❤️ DonasiKita</h1>
        <p>Asisten donasi siap membantu Anda berbagi kebaikan</p>
        <span class="tagline">✨ Satu langkah kecilmu, perubahan besar bagi mereka</span>
    </div>
    """, unsafe_allow_html=True)

    total_target    = sum(p["target"] for p in data["program"])
    total_terkumpul = sum(p["terkumpul"] for p in data["program"])
    pct_total       = pct_of(total_terkumpul, total_target)

    st.markdown(f"""
    <div class="stat-row">
        <div class="stat-card">
            <div class="icon">📋</div>
            <div class="val">{len(data["program"])}</div>
            <div class="lbl">Program Aktif</div>
        </div>
        <div class="stat-card">
            <div class="icon">📈</div>
            <div class="val">{rp(total_terkumpul)}</div>
            <div class="lbl">Total Terkumpul</div>
        </div>
        <div class="stat-card">
            <div class="icon">🎯</div>
            <div class="val">{pct_total}%</div>
            <div class="lbl">Progress Keseluruhan</div>
        </div>
        <div class="stat-card">
            <div class="icon">💝</div>
            <div class="val">{st.session_state.donation_count}</div>
            <div class="lbl">Niat Donasi</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Quick buttons
    st.markdown('<div class="section-title">💡 Pertanyaan Cepat</div>', unsafe_allow_html=True)
    q_cols = st.columns(5)
    quick_map = {"📚 Pendidikan":"pendidikan","🏥 Kesehatan":"kesehatan",
                 "🌋 Bencana":"bencana","💝 Cara Donasi":"cara donasi","📋 Semua":"semua program"}
    for col, (label, pq) in zip(q_cols, quick_map.items()):
        with col:
            if st.button(label, use_container_width=True, key=f"q_{label}"):
                st.session_state.messages.append({"role":"user","content":pq,"time":now()})
                st.session_state.messages.append({"role":"assistant","content":chatbot_response(pq),"time":now()})
                st.rerun()

    # Chat area
    st.markdown('<div class="section-title" style="margin-top:1.2rem">💬 Percakapan</div>', unsafe_allow_html=True)
    chat_html = '<div class="chat-area">'
    if not st.session_state.messages:
        chat_html += '<p style="color:#ccc;text-align:center;margin-top:5rem;font-size:0.9rem">👋 Mulai percakapan dengan mengetik pertanyaan atau klik tombol di atas</p>'
    for msg in st.session_state.messages:
        t = msg.get("time","")
        if msg["role"] == "user":
            chat_html += f'<div style="display:flex;justify-content:flex-end;margin:0.4rem 0"><div><div class="role-label" style="text-align:right">Anda · {t}</div><div class="bubble-user">{msg["content"]}</div></div></div>'
        else:
            chat_html += f'<div style="display:flex;justify-content:flex-start;margin:0.4rem 0"><div><div class="role-label">❤️ DonasiBot · {t}</div><div class="bubble-bot">{msg["content"]}</div></div></div>'
    chat_html += "</div>"
    st.markdown(chat_html, unsafe_allow_html=True)

    user_input = st.chat_input("Ketik pertanyaan Anda... (cth: 'cara donasi', 'program apa saja')")
    if user_input:
        st.session_state.messages.append({"role":"user","content":user_input,"time":now()})
        st.session_state.messages.append({"role":"assistant","content":chatbot_response(user_input),"time":now()})
        st.rerun()

    if st.session_state.messages:
        if st.button("🗑️ Hapus Riwayat Chat", key="clear"):
            st.session_state.messages = []
            st.rerun()

# ─── Kolom Kanan ──────────────────────────────────────────────────────────────
with info_col:
    # Progress Program
    st.markdown('<div class="section-title">📊 Progress Program</div>', unsafe_allow_html=True)
    highlight_prog = st.session_state.last_donation
    render_progress_cards(highlight=highlight_prog)
    # Reset highlight setelah render sekali
    if st.session_state.last_donation:
        st.session_state.last_donation = None

    # Form Donasi
    st.markdown('<div class="section-title" style="margin-top:1.2rem">💖 Form Donasi</div>', unsafe_allow_html=True)

    nama   = st.text_input("Nama Donatur", placeholder="Nama Anda / Hamba Allah", key="nama")
    prog   = st.selectbox("Pilih Program", [p["nama"] for p in data["program"]], key="prog")
    metode = st.selectbox("Metode Pembayaran", ["Transfer BCA","Transfer Mandiri","GoPay/OVO/Dana","Tunai"], key="metode")

    nominal_opt = ["Rp 25.000","Rp 50.000","Rp 100.000","Rp 250.000","Rp 500.000","Nominal Lain"]
    nominal = st.selectbox("Nominal Donasi", nominal_opt, key="nominal")
    if nominal == "Nominal Lain":
        nominal_val = st.number_input("Masukkan nominal (Rp)", min_value=1000, step=5000, key="nominal_val")
    else:
        nominal_val = int(nominal.replace("Rp ","").replace(".","").replace(",",""))

    pesan = st.text_area("Pesan / Doa", placeholder="Tuliskan pesan atau doa Anda (opsional)...", height=70, key="pesan")

    if st.button("💝 Konfirmasi Niat Donasi", use_container_width=True, key="submit_form"):
        # Simpan ke session state dulu, baru rerun agar progress update
        st.session_state.program_progress[prog] = \
            st.session_state.program_progress.get(prog, 0) + nominal_val
        st.session_state.donation_count += 1
        st.session_state.last_donation  = prog
        st.session_state.show_success   = {
            "nama": nama or "Donatur", "prog": prog,
            "nominal": nominal_val, "metode": metode
        }
        st.rerun()

    # Tampilkan pesan sukses setelah rerun
    if st.session_state.get("show_success"):
        d = st.session_state.show_success
        st.success(f"""
✅ **Terima kasih, {d['nama']}!**

Program  : {d['prog']}
Nominal  : {rp(d['nominal'])}
Metode   : {d['metode']}

**Silakan transfer dan kirim bukti ke:**
📲 wa.me/6281215376856

Semoga menjadi amal jariyah yang berkah 🤲
        """)
        st.balloons()
        st.session_state.show_success = None

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ❤️ DonasiKita")
    st.markdown("*Bersama kita bisa membantu sesama*")
    st.divider()
    st.markdown("### 📞 Kontak Kami")
    st.markdown("""
💬 **WhatsApp**
[081215376856](https://wa.me/6281215376856)

📧 **Email**
donasi@donasikita.org

⏰ **Jam Layanan**
Senin–Jumat 08.00–17.00
    """)
    st.divider()
    st.markdown("### 💳 Rekening Donasi")
    st.info("🏦 BCA: **1234567890**\na.n Yayasan DonasiKita")
    st.info("🏦 Mandiri: **0987654321**\na.n Yayasan DonasiKita")
    st.divider()
    st.markdown("### 📋 Ringkasan Progress")
    for p in data["program"]:
        pct = pct_of(p["terkumpul"], p["target"])
        st.markdown(f"**{p['nama']}**")
        st.progress(pct / 100)
        st.caption(f"{rp(p['terkumpul'])} / {rp(p['target'])} ({pct}%)")