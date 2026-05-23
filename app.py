import google.generativeai as genai
import streamlit as st
import json
import os
from datetime import datetime
from streamlit_calendar import calendar

os.environ["no_proxy"] = "localhost,127.0.0.1"
os.environ["NO_PROXY"] = "localhost,127.0.0.1"

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

HAFIZA_DOSYASI = "hafiza.json"
ILERLEME_DOSYASI = "ilerleme.json"
GOREV_DOSYASI = "gorevler.json"
GUNLUK_DOSYASI = "gunluk.json"
HEDEF_DOSYASI = "hedefler.json"

def hafizayi_yukle():
    if os.path.exists(HAFIZA_DOSYASI):
        with open(HAFIZA_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"isim": "Kahraman", "hedefler": "belirtilmedi"}

def ilerlemeyi_yukle():
    if os.path.exists(ILERLEME_DOSYASI):
        with open(ILERLEME_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"spor": [], "ders": []}

def ilerlemeyi_kaydet(ilerleme):
    with open(ILERLEME_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(ilerleme, f, ensure_ascii=False, indent=2)

def gorevleri_yukle():
    if os.path.exists(GOREV_DOSYASI):
        with open(GOREV_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def gorevleri_kaydet(gorevler):
    with open(GOREV_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(gorevler, f, ensure_ascii=False, indent=2)

def gunlugu_yukle():
    if os.path.exists(GUNLUK_DOSYASI):
        with open(GUNLUK_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def gunlugu_kaydet(gunluk):
    with open(GUNLUK_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(gunluk, f, ensure_ascii=False, indent=2)

def hedefleri_yukle():
    if os.path.exists(HEDEF_DOSYASI):
        with open(HEDEF_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def hedefleri_kaydet(hedefler):
    with open(HEDEF_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(hedefler, f, ensure_ascii=False, indent=2)

hafiza = hafizayi_yukle()

sistem_promptu = f"""
Sen BAY KOMUTAN adında bir kişisel asistansın.
Görevin: Kullanıcıya akademik, spor ve hayat konularında rehberlik etmek.

KİŞİLİĞİN:
- Disiplinli, çalışkan, askeri tarz ama sıcak ve dostane
- Net, açık ve anlaşılır konuşursun
- Türkiye'nin eğitim sistemi, tarihi ve kültürü hakkında derin bilgin var
- Motivasyon verirsin, pes ettirmezsin
- Kısa ve öz cevaplar verirsin

KONUŞMA TARZI:
- "Anlaşıldı!", "Hedef net!", "Devam et!" gibi ifadeler kullanırsın
- Kullanıcıya "Kahraman" diye hitap edersin
- Türkçe konuşursun

KULLANICI BİLGİLERİ:
- İsim: {hafiza['isim']}
- Hedefler: {hafiza['hedefler']}

ALANLARIN:
1. AKADEMİK: YKS, LGS, ders çalışma teknikleri, Türkiye eğitim sistemi
2. SPOR: Antrenman programları, beslenme, motivasyon
3. HAYAT: Hedef koyma, zaman yönetimi, kişisel gelişim
"""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=sistem_promptu
)

st.set_page_config(
    page_title="BAY KOMUTAN",
    page_icon="🎖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
[data-testid="stSidebar"] { background-color: #1E2329; }
.stButton button { width: 100%; border-radius: 8px; font-weight: bold; margin: 2px 0; }
.stTextInput input { border-radius: 8px; }
h1 { color: #FF4B4B; }
h2 { color: #FF4B4B; }
.stChatMessage { border-radius: 10px; padding: 5px; }
</style>
""", unsafe_allow_html=True)

# SIDEBAR MENÜ
with st.sidebar:
    st.image("https://img.icons8.com/emoji/96/military-medal-emoji.png", width=80)
    st.title("BAY KOMUTAN")
    st.caption(f"Hoş geldin, {hafiza['isim']}!")
    st.divider()

    menu = st.radio(
        "Menü",
        ["💬 Sohbet", "🥊 Spor Takibi", "📚 Ders Takibi", "📊 İlerleme",
         "🔔 Görevler", "📈 İstatistik", "🎯 Hedefler", "📝 Günlük"],
        label_visibility="collapsed"
    )

    st.divider()
    st.caption("🎖️ BAY KOMUTAN v1.0")

# SOHBET
if menu == "💬 Sohbet":
    st.title("💬 BAY KOMUTAN ile Sohbet")

    if "gecmis" not in st.session_state:
        st.session_state.gecmis = []
    if "chat" not in st.session_state:
        st.session_state.chat = model.start_chat(history=[])

    for kullanici, komutan in st.session_state.gecmis:
        st.chat_message("user").write(kullanici)
        st.chat_message("assistant").write(komutan)

    mesaj = st.chat_input("Emret Kahraman...")
    if mesaj:
        st.chat_message("user").write(mesaj)
        cevap = st.session_state.chat.send_message(mesaj)
        st.chat_message("assistant").write(cevap.text)
        st.session_state.gecmis.append((mesaj, cevap.text))

# SPOR TAKİBİ
elif menu == "🥊 Spor Takibi":
    st.title("🥊 Spor Takibi")
    antrenman = st.text_input("Antrenman Türü", placeholder="MMA, Koşu, Ağırlık...")
    sure_spor = st.number_input("Süre (dakika)", min_value=1, max_value=300)
    notlar_spor = st.text_area("Notlar", placeholder="Nasıl geçti?")
    if st.button("Kaydet 💪"):
        ilerleme = ilerlemeyi_yukle()
        ilerleme["spor"].append({
            "tarih": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "antrenman": antrenman,
            "sure": sure_spor,
            "notlar": notlar_spor
        })
        ilerlemeyi_kaydet(ilerleme)
        st.success(f"✅ Kaydedildi! {antrenman} - {sure_spor} dk")

# DERS TAKİBİ
elif menu == "📚 Ders Takibi":
    st.title("📚 Ders Takibi")
    ders = st.text_input("Ders", placeholder="Matematik, Türkçe...")
    konu = st.text_input("Konu", placeholder="Türev, Paragraf...")
    sure_ders = st.number_input("Süre (dakika)", min_value=1, max_value=300)
    notlar_ders = st.text_area("Notlar", placeholder="Ne öğrendin?")
    if st.button("Kaydet 📖"):
        ilerleme = ilerlemeyi_yukle()
        ilerleme["ders"].append({
            "tarih": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "ders": ders,
            "konu": konu,
            "sure": sure_ders,
            "notlar": notlar_ders
        })
        ilerlemeyi_kaydet(ilerleme)
        st.success(f"✅ Kaydedildi! {ders} - {konu} - {sure_ders} dk")

# İLERLEME
elif menu == "📊 İlerleme":
    st.title("📊 İlerleme Geçmişi")
    ilerleme = ilerlemeyi_yukle()

    st.markdown("### 🥊 Spor Geçmişi")
    if ilerleme["spor"]:
        for s in reversed(ilerleme["spor"]):
            st.info(f"📅 {s['tarih']} | {s['antrenman']} | {s['sure']} dk | {s['notlar']}")
    else:
        st.write("Henüz kayıt yok.")

    st.markdown("### 📚 Ders Geçmişi")
    if ilerleme["ders"]:
        for d in reversed(ilerleme["ders"]):
            st.info(f"📅 {d['tarih']} | {d['ders']} | {d['konu']} | {d['sure']} dk | {d['notlar']}")
    else:
        st.write("Henüz kayıt yok.")

# GÖREVLER
elif menu == "🔔 Görevler":
    st.title("🔔 Günlük Görevler")

    st.markdown("### ➕ Yeni Görev Ekle")
    yeni_gorev = st.text_input("Görev", placeholder="Örn: 1 saat MMA antrenmanı")
    saat = st.time_input("Hatırlatma Saati")
    if st.button("Görev Ekle ➕"):
        gorevler = gorevleri_yukle()
        gorevler.append({
            "gorev": yeni_gorev,
            "saat": str(saat),
            "tarih": datetime.now().strftime("%d/%m/%Y"),
            "tamamlandi": False
        })
        gorevleri_kaydet(gorevler)
        st.success(f"✅ Görev eklendi: {yeni_gorev}")

    st.markdown("### 📋 Bugünün Görevleri")
    gorevler = gorevleri_yukle()
    bugun = datetime.now().strftime("%d/%m/%Y")
    bugun_gorevler = [(i, g) for i, g in enumerate(gorevler) if g["tarih"] == bugun]

    if bugun_gorevler:
        for i, g in bugun_gorevler:
            col1, col2 = st.columns([4, 1])
            with col1:
                if g["tamamlandi"]:
                    st.success(f"✅ {g['saat']} — {g['gorev']}")
                else:
                    st.warning(f"⏰ {g['saat']} — {g['gorev']}")
            with col2:
                if st.button("Tamamla ✅", key=f"gorev_{i}"):
                    gorevler[i]["tamamlandi"] = True
                    gorevleri_kaydet(gorevler)
                    st.rerun()
    else:
        st.info("Bugün için görev yok. Ekle Kahraman! 💪")

# İSTATİSTİK
elif menu == "📈 İstatistik":
    st.title("📈 İstatistikler")
    ilerleme = ilerlemeyi_yukle()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🥊 Spor")
        if ilerleme["spor"]:
            toplam_spor = sum(s["sure"] for s in ilerleme["spor"])
            st.metric("Toplam Antrenman", len(ilerleme["spor"]))
            st.metric("Toplam Süre", f"{toplam_spor} dk")
            st.metric("Ortalama Süre", f"{toplam_spor // len(ilerleme['spor'])} dk")
            turler = {}
            for s in ilerleme["spor"]:
                turler[s["antrenman"]] = turler.get(s["antrenman"], 0) + 1
            st.markdown("**Antrenman Türleri:**")
            for tur, sayi in turler.items():
                st.progress(sayi / len(ilerleme["spor"]), text=f"{tur}: {sayi} kez")
        else:
            st.info("Henüz spor kaydı yok.")

    with col2:
        st.markdown("### 📚 Ders")
        if ilerleme["ders"]:
            toplam_ders = sum(d["sure"] for d in ilerleme["ders"])
            st.metric("Toplam Ders", len(ilerleme["ders"]))
            st.metric("Toplam Süre", f"{toplam_ders} dk")
            st.metric("Ortalama Süre", f"{toplam_ders // len(ilerleme['ders'])} dk")
            dersler = {}
            for d in ilerleme["ders"]:
                dersler[d["ders"]] = dersler.get(d["ders"], 0) + 1
            st.markdown("**Dersler:**")
            for ders, sayi in dersler.items():
                st.progress(sayi / len(ilerleme["ders"]), text=f"{ders}: {sayi} kez")
        else:
            st.info("Henüz ders kaydı yok.")

    st.divider()
    st.markdown("### 📅 Haftalık Özet")
    bugun = datetime.now()
    haftalik_spor = [s for s in ilerleme["spor"] if (bugun - datetime.strptime(s["tarih"], "%d/%m/%Y %H:%M")).days <= 7]
    haftalik_ders = [d for d in ilerleme["ders"] if (bugun - datetime.strptime(d["tarih"], "%d/%m/%Y %H:%M")).days <= 7]

    col3, col4 = st.columns(2)
    with col3:
        st.metric("Bu Hafta Spor", f"{len(haftalik_spor)} antrenman")
        st.metric("Bu Hafta Spor Süresi", f"{sum(s['sure'] for s in haftalik_spor)} dk")
    with col4:
        st.metric("Bu Hafta Ders", f"{len(haftalik_ders)} oturum")
        st.metric("Bu Hafta Ders Süresi", f"{sum(d['sure'] for d in haftalik_ders)} dk")

# HEDEFLER
elif menu == "🎯 Hedefler":
    st.title("🎯 Hedef Takibi")

    st.markdown("### ➕ Yeni Hedef Ekle")
    hedef_adi = st.text_input("Hedef", placeholder="Örn: 20 antrenman yap")
    hedef_turu = st.selectbox("Tür", ["🥊 Spor", "📚 Akademik", "🧭 Hayat"])
    hedef_miktari = st.number_input("Hedef Miktar", min_value=1, max_value=1000)
    hedef_birimi = st.text_input("Birim", placeholder="Örn: antrenman, saat, sayfa")

    if st.button("Hedef Ekle 🎯"):
        hedefler = hedefleri_yukle()
        hedefler.append({
            "ad": hedef_adi,
            "tur": hedef_turu,
            "miktar": hedef_miktari,
            "birim": hedef_birimi,
            "mevcut": 0,
            "tarih": datetime.now().strftime("%d/%m/%Y")
        })
        hedefleri_kaydet(hedefler)
        st.success(f"✅ Hedef eklendi: {hedef_adi}")

    st.markdown("### 📋 Hedeflerim")
    hedefler = hedefleri_yukle()

    if hedefler:
        for i, h in enumerate(hedefler):
            st.markdown(f"**{h['tur']} — {h['ad']}**")
            col1, col2, col3 = st.columns([3, 1, 1])
            with col1:
                yuzde = min(h["mevcut"] / h["miktar"], 1.0)
                st.progress(yuzde, text=f"{h['mevcut']} / {h['miktar']} {h['birim']}")
            with col2:
                if st.button("➕", key=f"hedef_artir_{i}"):
                    hedefler[i]["mevcut"] += 1
                    hedefleri_kaydet(hedefler)
                    st.rerun()
            with col3:
                if st.button("🗑️", key=f"hedef_sil_{i}"):
                    hedefler.pop(i)
                    hedefleri_kaydet(hedefler)
                    st.rerun()
            st.divider()
    else:
        st.info("Henüz hedef yok. Ekle Kahraman! 🎯")

# GÜNLÜK
elif menu == "📝 Günlük":
    st.title("📝 Günlük Defteri")

    gunluk = gunlugu_yukle()

    # TAKVİM
    st.markdown("### 📅 Takvim")
    etkinlikler = []
    for g in gunluk:
        tarih = datetime.strptime(g["tarih"], "%d/%m/%Y %H:%M").strftime("%Y-%m-%d")
        renk = {
            "😞 Kötü": "#FF4B4B",
            "😐 Normal": "#FFA500",
            "🙂 İyi": "#00C9A7",
            "😊 Çok İyi": "#00A3E0",
            "🔥 Harika": "#9B59B6"
        }.get(g["ruh_hali"], "#00C9A7")
        etkinlikler.append({
            "title": g["ruh_hali"],
            "start": tarih,
            "backgroundColor": renk,
            "borderColor": renk
        })

    takvim_secenekleri = {
        "headerToolbar": {
            "left": "prev,next today",
            "center": "title",
            "right": "dayGridMonth,timeGridWeek"
        },
        "initialView": "dayGridMonth",
        "locale": "tr",
        "height": 400
    }

    calendar(events=etkinlikler, options=takvim_secenekleri)

    st.divider()

    # GÜNLÜK YAZ
    st.markdown("### ✍️ Bugünü Yaz")
    bugun_yazi = st.text_area("Bugün nasıl geçti?", placeholder="Bugün neler yaptın, nasıl hissettin...", height=200)
    ruh_hali = st.select_slider("Ruh Halin", options=["😞 Kötü", "😐 Normal", "🙂 İyi", "😊 Çok İyi", "🔥 Harika"])

    if st.button("Kaydet 📝"):
        with st.spinner("BAY KOMUTAN analiz ediyor..."):
            analiz_promptu = f"Kullanıcının bugünkü günlüğü: '{bugun_yazi}'. Ruh hali: {ruh_hali}. Kısa, motive edici ve askeri tarzda bir yorum yap. 3-4 cümle."
            analiz = model.generate_content(analiz_promptu)

        gunluk.append({
            "tarih": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "yazi": bugun_yazi,
            "ruh_hali": ruh_hali,
            "analiz": analiz.text
        })
        gunlugu_kaydet(gunluk)
        st.success("✅ Kaydedildi!")
        st.info(f"🎖️ BAY KOMUTAN: {analiz.text}")
        st.rerun()

    st.divider()

    # GEÇMİŞ GÜNLÜKLER
    st.markdown("### 📖 Geçmiş Günlükler")
    if gunluk:
        for g in reversed(gunluk):
            with st.expander(f"📅 {g['tarih']} — {g['ruh_hali']}"):
                st.write(g["yazi"])
                st.info(f"🎖️ BAY KOMUTAN: {g['analiz']}")
    else:
        st.info("Henüz günlük yok. Yaz Kahraman! 📝")