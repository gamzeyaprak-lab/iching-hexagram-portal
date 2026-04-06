import streamlit as st
import random
import time

# --- SAYFA AYARLARI ---
st.set_page_config(page_title="I-Ching Hexagram Portal", page_icon="☯️", layout="wide")

# --- CSS: MODERN, FERAH & PROFESYONEL BUTON TASARIMI ---
st.markdown("""
    <style>
    /* Ana Arka Plan - Ferah Fildişi */
    .stApp {
        background: linear-gradient(135deg, #fdfbfb 0%, #ebedee 100%);
        color: #2c3e50;
    }

    /* Sidebar Temizliği */
    [data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #e0e0e0;
    }
    div[data-testid="stSidebarNav"] {display: none;}

    /* Kart Yapıları */
    .main-card {
        background: white;
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        border: 1px solid #f1f1f1;
        margin-bottom: 25px;
    }

    /* Başlıklar */
    h1 { color: #1a5276 !important; font-weight: 800 !important; text-align: center; }
    h2, h3 { color: #b8860b !important; border-bottom: 1px solid #eee; padding-bottom: 10px; }

    /* Hexagram Sonuç Kartı */
    .result-card {
        background: #fffdf5;
        border-left: 10px solid #b8860b;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 15px 40px rgba(0,0,0,0.08);
    }

    /* Hexagram Çizgi Stili */
    .hex-line {
        font-size: 50px;
        color: #b8860b;
        text-align: center;
        margin: 0;
        line-height: 1.1;
        letter-spacing: 5px;
    }

    /* Özet Kutusu */
    .summary-box { 
        background: #fef9e7;
        padding: 15px; 
        border-radius: 8px; 
        border: 1px dashed #b8860b;
        margin-top: 15px;
        color: #7d6608;
        font-weight: 600;
    }
    
    /* Yan Menü Butonları */
    .stButton>button {
        border-radius: 10px;
        transition: all 0.3s;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 1'DEN 64'E TAM VERİ SETİ ---
data = {
    "1": ["Qian (Yaratıcı)", "Yaratıcı güç, saf enerji, başlangıç ve liderlik.", "Bu hexagram tamamen aktif ve güçlü bir enerjiyi temsil eder. Hayatında kontrol sende ve ilerleme için büyük bir potansiyel mevcut.", "Gökyüzü gökyüzü üzerinde — saf yang enerjisi.", "Gücünü kontrol et, Sabırlı ol, Doğru zamanda harekete geç", "👉 Büyük güç = büyük sorumluluk"],
    "2": ["Kun (Alıcı)", "Kabul, destek, sabır.", "Bu hexagram, aktif olmak yerine uyum sağlamanın önemini anlatır. Güç burada yumuşaklıkta ve sabırdadır.", "Toprak üstünde toprak — saf yin enerjisi.", "Sabırlı ol, Destek rolünü kabul et, Doğal sürece güven", "👉 Güç bazen teslimiyettir"],
    "3": ["Zhun (Başlangıç Zorluğu)", "Kaos, başlangıç zorluğu.", "Yeni bir süreç başlıyor ama her şey karışık. Bu durum geçicidir. Sabır ve düzen kurma çabası ile başarı gelir.", "Su + gök gürültüsü — hareket içindeki kaos.", "Acele etme, Küçük adımlarla ilerle, Destek al", "👉 Başlangıç zordur ama gereklidir"],
    "4": ["Meng (Gençlik Deliliği)", "Cehalet, öğrenme süreci.", "Bilgi eksikliği var ama bu bir fırsattır. Öğrenmeye açık olmak gerekir. Rehberlik almak önemlidir.", "Dağ + su — içsel keşif.", "Öğrenmeye açık ol, Soru sor, Sabırlı ol", "👉 Cehalet → bilgelik yolu"],
    "5": ["Xu (Bekleyiş)", "Sabır, doğru zamanı beklemek.", "Şu an hareket zamanı değil. Beklemek ve hazırlık yapmak gerekiyor. Acele zarar verir.", "Su + gökyüzü — gerilim.", "Sabırlı ol, Hazırlan, Acele etme", "👉 Zaman her şeydir"],
    "6": ["Song (Çatışma)", "Anlaşmazlık, çatışma.", "Bir mücadele veya tartışma var. Bu durum dikkatli yönetilmezse zarar verir. Uzlaşma aranmalıdır.", "Su + gökyüzü — karşıtlık.", "Tartışmadan kaçın, Uzlaşma ara, Dikkatli konuş", "👉 Çatışma = risk"],
    "7": ["Shi (Ordu)", "Disiplin, organizasyon.", "Başarı için düzen ve disiplin gerekir. Liderlik önemlidir ama sorumluluk da büyüktür.", "Toprak + su — organize güç.", "Disiplinli ol, Planlı hareket et, Liderliğini doğru kullan", "👉 Düzen = güç"],
    "8": ["Bi (Birlik)", "Birleşme, uyum.", "İnsanlarla işbirliği yapmak başarı getirir. Doğru kişilerle bir araya gelmek önemlidir.", "Su + toprak — bağ kurma.", "İşbirliği yap, Güven oluştur, Doğru insanları seç", "👉 Birlikten güç doğar"],
    "9": ["Xiao Chu (Küçük Güç)", "Küçük engeller, sınırlı ilerleme.", "İlerleme var ama çok büyük değil. Küçük engeller süreci yavaşlatıyor. Bu dönemde sabır ve istikrar önemlidir.", "Rüzgar + gökyüzü — nazik etki.", "Küçük ilerlemeleri küçümseme, Sabırlı ol, Süreci zorlamadan devam et", "👉 Az ama sürekli ilerleme"],
    "10": ["Lu (Davranış / Yürüyüş)", "Dikkatli hareket etmek.", "Riskli bir durumdasın. Yanlış bir adım sorun yaratabilir. Bu yüzden davranışlarında dikkatli ve ölçülü olmalısın.", "Gökyüzü + göl — hassas denge.", "Dikkatli ol, Sınırlarını bil, Gereksiz risk alma", "👉 Dikkat hayat kurtarır"],
    "11": ["Tai (Barış)", "Uyum, bereket, içsel huzur.", "Gök ve yer uyum içindedir. Her şeyin yolunda gittiği, bolluk ve huzurun hakim olduğu bir dönem.", "Yer üzerinde Gök — birleşim.", "Anın tadını çıkar, Paylaşımcı ol, Huzuru koru", "👉 Bolluk ve huzur zamanı"],
    "12": ["Pi (Durgunluk)", "İletişimsizlik, engeller.", "Enerjiler birleşmiyor. İlerlemek zor, ilişkilerde kopukluk olabilir. Bekleme zamanı.", "Gök üzerinde Yer — ayrışma.", "Geri çekil, Kendine odaklan, Sabırlı ol", "👉 Durma ve içe dönme vakti"],
    "13": ["Tong Ren (İnsanlarla Birlik)", "Topluluk, ortak hedef.", "Büyük topluluklarla bir araya gelmek ve ortak idealler uğruna çalışmak için mükemmel zaman.", "Gök üzerinde Ateş — aydınlık birlik.", "Açık fikirli ol, İşbirliği yap, Paylaş", "👉 Birlik her engeli aşar"],
    "14": ["Da You (Büyük Varlık)", "Büyük başarı, zenginlik.", "Güneşin zirvede olması gibi. Büyük bir enerji ve maddi/manevi zenginlik kapıda.", "Ateş üzerinde Gök — parlak başarı.", "Mütevazı kal, Gücünü iyiye kullan, Cömert ol", "👉 Zirvedesin, ışığını yay"],
    "15": ["Qian (Alçakgönüllülük)", "Denge, tevazu.", "Gerçek güç gösterişsiz olandır. Alçakgönüllü davranarak her türlü engeli aşabilirsin.", "Yer altında Dağ — gizli güç.", "Mütevazı ol, Gösterişten kaçın, Dengeli kal", "👉 Tevazu en büyük güçtür"],
    "16": ["Yu (Coşku)", "Motivasyon, yeni projeler.", "Enerji dolu bir dönem. İnsanları peşinden sürükleyebilir, yeni başlangıçlar yapabilirsin.", "Gök Gürültüsü üzerinde Yer — hareket.", "Harekete geç, Neşeni koru, Hazırlıklı ol", "👉 Enerjini doğru yönlendir"],
    "17": ["Sui (Takip Etmek)", "Uyum sağlama, akışa uymak.", "Liderlik yapmak yerine mevcut duruma veya bilge birine uymak sana kazandıracaktır.", "Göl altında Gök Gürültüsü — neşeli uyum.", "Akışa güven, İnat etme, Dinlemeyi öğren", "👉 Akışla gitmek kazandırır"],
    "18": ["Gu (Bozulma)", "Onarım, hataları düzeltme.", "Geçmişten gelen bir sorun gün yüzüne çıkıyor. Şimdi tamir ve arınma zamanı.", "Dağ altında Rüzgar — durağanlık.", "Hatalarınla yüzleş, Yenilen, Harekete geç", "👉 Tamir et ve yeniden başla"],
    "19": ["Lin (Yaklaşma)", "Büyüme, fırsatların yaklaşması.", "Baharın gelmesi gibi. Başarı yaklaşıyor ancak son ana kadar dikkatli olmalısın.", "Yer üzerinde Göl — yükselen enerji.", "Çalışmaya devam et, Fırsatları yakala, Uyanık ol", "👉 Hazırlıklı ol, başarı yakın"],
    "20": ["Guan (Gözlem)", "Farkındalık, geniş bakış açısı.", "Harekete geçmeden önce durumu her açıdan analiz etmelisin. Bir gözlemci gibi kal.", "Rüzgar üzerinde Yer — vizyon.", "Acele etme, Analiz et, Derin düşün", "👉 Bakmak ile görmek farklıdır"],
    "21": ["Shi He (Isırıp Koparmak)", "Engelleri aşma, adalet.", "Önünde bir engel var ve bunu kararlılıkla çözmelisin. Adaleti sağlamak gerekebilir.", "Ateş ve Gök Gürültüsü — kararlılık.", "Net ol, Kararlı davran, Adaleti savun", "👉 Engeli kararlılıkla aş"],
    "22": ["Bi (Zarafet)", "Güzellik, dış görünüş, sanat.", "Estetik ve zarafet ön planda. Ancak dış güzelliğin içsel boşluğu örtmesine izin verme.", "Dağ altında Ateş — parıltı.", "Zarif ol, Detaylara önem ver, İçeriği unutma", "👉 Güzellik uyumdan gelir"],
    "23": ["Bo (Parçalanma)", "Eskinin yıkılışı, kayıp.", "Bazı şeyler sona eriyor. Direnmek yerine bırakmak ve yeniye yer açmak gerekir.", "Dağ üzerinde Gök — aşınma.", "Bırakmayı öğren, Sessiz kal, Korun", "👉 Yıkım, yeniye yer açar"],
    "24": ["Fu (Geri Dönüş)", "Yeniden doğuş, döngü.", "Karanlık bitiyor, ışık geri dönüyor. Eski bir durum veya enerji hayatına tekrar girebilir.", "Yer altında Gök Gürültüsü — uyanış.", "Sabırlı ol, Köklerine dön, Yavaş ilerle", "👉 Her bitiş bir başlangıçtır"],
    "25": ["Wu Wang (Masumiyet)", "Doğallık, beklenmedik olaylar.", "Plan yapmadan, doğal ve dürüstçe davranmak en iyisidir. Beklenmedik sonuçlara hazır ol.", "Gök üzerinde Gök Gürültüsü — saflık.", "Dürüst kal, Doğal ol, Akışa bırak", "👉 Plan yapma, yaşa"],
    "26": ["Da Chu (Büyük Birikim)", "Bilgi ve enerji biriktirme.", "Büyük bir potansiyel toplandı. Şimdi bu enerjiyi büyük hedefler için kullanma vakti.", "Dağ içinde Gök — potansiyel.", "Eğitimine odaklan, Enerjini koru, Hazır ol", "👉 Güç hazırlıkla büyür"],
    "27": ["Yi (Beslenme)", "Ağız, fiziksel ve ruhsal gıda.", "Ne yediğine ve ne konuştuğuna dikkat et. Kendini ve çevreni nasıl beslediğin çok önemli.", "Dağ altında Gök Gürültüsü — rızık.", "Sözlerine dikkat et, Sağlığına bak, Seçici ol", "👉 Doğru besin, doğru enerji"],
    "28": ["Da Guo (Büyük Fazlalık)", "Aşırı yük, kritik eşik.", "Taşıyabileceğinden fazla sorumluluk altındasın. Direk kırılmadan önce bir şeyler yapmalısın.", "Göl altında Rüzgar — baskı.", "Yüklerini hafiflet, Destek iste, Esnek ol", "👉 Dengeyi kurmazsan kırılırsın"],
    "29": ["Kan (Uçurum/Su)", "Tehlike, duygusal derinlik.", "Zorlu bir dönemden geçiyorsun. Korkularınla yüzleşmeli ve içsel gücüne güvenmelisin.", "Su içinde Su — derin tehlike.", "Cesur ol, İç sesini dinle, Panik yapma", "👉 Suyun içinden güvenle geç"],
    "30": ["Li (Ateş)", "Aydınlanma, bağlılık.", "Işık ve farkındalık dönemi. Bir şeye veya birine tutunmak, bağımlılık değil bağlılık geliştirmek gerek.", "Ateş içinde Ateş — parlaklık.", "Farkında ol, Netleş, Tutkunu yönet", "👉 Işığınla yolu aydınlat"],
    "31": ["Xian (Etkileşim)", "Çekim, duygusal bağ.", "İlişkilerde uyum ve çekim zamanı. Kalbinin sesini dinleyerek hareket etmelisin.", "Göl üzerinde Dağ — duygusal çekim.", "Açık ol, Hislerine güven, Nazik davran", "👉 Kalpten gelen bağ güçlüdır"],
    "32": ["Heng (Süreklilik)", "İstikrar, dayanıklılık.", "Uzun vadeli hedeflere odaklanma zamanı. Değişim yerine mevcut yolu korumak kazandırır.", "Rüzgar üzerinde Gök Gürültüsü — düzen.", "Kararlı ol, Rutini koru, Sabret", "👉 İstikrar başarıyı getirir"],
    "33": ["Dun (Geri Çekilme)", "Stratejik geri adım.", "Kazanmanın yolu şu an savaşmak değil, geri çekilmektir. Enerjini korumak için mesafe koy.", "Gök altında Dağ — mesafe.", "Geri adım at, Sessizleş, Kendini koru", "👉 Geri çekilmek mağlubiyet değildir"],
    "34": ["Da Zhuang (Büyük Güç)", "Kuvvet, kontrolsüz güç.", "Çok güçlü bir enerjin var ama bu gücü hoyratça kullanırsan kendine zarar verirsin. Kontrol şart.", "Gök üzerinde Gök Gürültüsü — sarsıcı güç.", "Gücünü yönet, Kibirden kaçın, Nazik ol", "👉 Güç, kontrolle değer kazanır"],
    "35": ["Jin (İlerleme)", "Yükseliş, takdir görme.", "Güneşin doğuşu gibi. Çabalarının karşılığını alıyor, toplum içinde yükseliyorsun.", "Yer üzerinde Ateş — parlama.", "Özgüvenli ol, Işığını yansıt, İlerle", "👉 Başarı artık görünür halde"],
    "36": ["Ming Yi (Işığın Gizlenmesi)", "Zor zamanlar, sabır.", "Işığın karardığı bir dönem. Değerlerini koru ama şu an onları sergileme, gizlen.", "Ateş üzerinde Yer — tutulma.", "Alçakgönüllü ol, Sabret, Enerjini sakla", "👉 Karanlıkta ışığını içinde yak"],
    "37": ["Jia Ren (Aile)", "İç düzen, roller, sadakat.", "Dış dünya yerine eve ve iç ilişkilere odaklanma zamanı. Herkes rolünü bilmeli.", "Rüzgar üzerinde Ateş — sıcaklık.", "Sevdiklerine zaman ayır, Düzeni sağla, Güven ver", "👉 Huzur içeriden başlar"],
    "38": ["Kui (Karşıtlık)", "Farklılıklar, çatışma potansiyeli.", "İnsanlarla ayrı düşebilirsin. Büyük işler yerine küçük ve kişisel işlere odaklanmak daha iyi.", "Ateş altında Göl — zıt kutuplar.", "Farklılıklara saygı duy, Tartışma, Bağımsız ol", "👉 Zıtlıklar yeni bakış açısı sağlar"],
    "39": ["Jian (Engeller)", "Zorluklar karşısında durmak.", "Yolun kapalı. Zorlamak yerine durup bir bilgeden akıl almalı veya yön değiştirmelisin.", "Su üzerinde Dağ — tıkanıklık.", "Dur, Yardım iste, Alternatif yollar ara", "👉 Engel, bir işarettir"],
    "40": ["Xie (Kurtuluş)", "Özgürleşme, sorunların çözümü.", "Gerginlik bitiyor. Eski yüklerden kurtulma ve affetme zamanı. Hızlı hareket et.", "Gök Gürültüsü üzerinde Su — ferahlık.", "Affet, Geçmişi bırak, Harekete geç", "👉 Fırtına dindi, artık özgürsün"],
    "41": ["Sun (Azalma)", "Sadelik, fedakarlık.", "Fazlalıklardan kurtulma zamanı. Az olan aslında çoktur. Egonu eğitmek için fırsat.", "Dağ altında Göl — feragat.", "Sadeleş, Gereksizleri at, İçselleş", "👉 Azalmak, özleşmektir"],
    "42": ["Yi (Artış)", "Gelişim, cömertlik.", "Evren seni destekliyor. Bu bereketi başkalarıyla paylaşırsan daha çok artacaktır.", "Rüzgar üzerinde Gök Gürültüsü — genişleme.", "Cömert ol, Fırsatları değerlendir, Yardım et", "👉 Verdikçe çoğalırsın"],
    "43": ["Guai (Kararlılık)", "Kesin karar, kopuş.", "Tereddüt etme zamanı bitti. Bir durumu net bir şekilde sonuçlandırmalı ve kararlı olmalısın.", "Gök üzerinde Göl — taşma.", "Net ol, Cesur davran, Kararından dönme", "👉 Kesinlik zafer getirir"],
    "44": ["Gou (Karşılaşma)", "Beklenmedik etkiler, dikkat.", "Güçlü ama aldatıcı bir enerjiyle karşılaşabilirsin. İlk bakışta çekici gelen şeylere dikkat.", "Gök altında Rüzgar — ani temas.", "Uyanık ol, Sınırlarını çiz, Hemen güvenme", "👉 Her karşılaşma göründüğü gibi değildir"],
    "45": ["Cui (Toplanma)", "Kitleler, kutlama, odak noktası.", "Benzer niyetli insanlar bir araya geliyor. Bir liderin etrafında toplanmak veya lider olmak için uygun.", "Yer üzerinde Göl — birikim.", "Topluluğa katıl, Hedefe odaklan, Paylaş", "👉 Birliktelik güç yaratır"],
    "46": ["Sheng (Yükseliş)", "Kademeli ilerleme, başarı.", "Merdivenleri tek tek çıkıyorsun. Sabır ve disiplinle zirveye doğru yol almaktasın.", "Yer altında Odun/Rüzgar — büyüme.", "Çalışmaya devam et, İstikrarlı ol, Güvenle ilerle", "👉 Adım adım zirveye"],
    "47": ["Kun (Sıkışmışlık)", "Kısıtlanma, sınav.", "Kelime gücünü yitirmiş, kimse seni anlamıyor gibi. İçsel gücüne ve sessizliğine sığın.", "Göl altında Su — tükenmişlik.", "Sessiz kal, İçsel gücünü bul, Dayan", "👉 En karanlık an, şafağa en yakındır"],
    "48": ["Jing (Kuyu)", "İçsel kaynaklar, değişmezlik.", "Cevaplar dışarıda değil, kendi derinliklerinde. Kaynağa in ve oradan beslen.", "Su altında Odun — derin besin.", "Derinleş, Kaynağına güven, Paylaşımcı ol", "👉 Bilgelik senin içinde"],
    "49": ["Ge (Devrim)", "Radikal değişim, yenilenme.", "Eski sistem artık çalışmıyor. Tamamen yeni bir sayfa açma ve dönüşüm zamanı.", "Göl içinde Ateş — değişim.", "Yeniliğe açıl, Eskiyi bırak, Cesur ol", "👉 Değişim kaçınılmazdır"],
    "50": ["Ding (Kazan/Kutsal Kap)", "Dönüşümün meyvesi, bilgelik.", "Zorlu süreçler bitti, şimdi pişme ve olgunlaşma zamanı. Ruhsal beslenme çok güçlü.", "Ateş üzerinde Odun — pişmek.", "Değerlerini koru, Bilgeliği paylaş, Şükret", "👉 Olgunlaşma ve kutsanma"],
    "51": ["Zhen (Gök Gürültüsü)", "Şok, ani uyanış.", "Beklenmedik bir olay seni sarsabilir. Bu sarsıntı seni uyandırmak ve harekete geçirmek için.", "Gök Gürültüsü üzerinde Gök Gürültüsü — sarsıntı.", "Sakin kal, Mesajı anla, Korkma", "👉 Sarsıntı uyanış getirir"],
    "52": ["Gen (Dağ/Durmak)", "Sessizlik, meditasyon.", "Zihnini durdurma vakti. Hiçbir şey yapma, sadece olduğun yerde kal ve izle.", "Dağ üzerinde Dağ — mutlak sükunet.", "Dur, Düşüncelerini izle, Hareket etme", "👉 Durmak, en büyük eylemdir"],
    "53": ["Jian (Kademeli Gelişim)", "Sabır, doğru evlilik/ortaklık.", "Bir ağacın büyümesi gibi yavaş ama emin adımlarla ilerle. Acele, köklere zarar verir.", "Dağ üzerinde Rüzgar — doğal büyüme.", "Sabırlı ol, Sürece güven, Acele etme", "👉 Yavaşlık güvenliktir"],
    "54": ["Gui Mei (Küçük Gelin)", "Yanlış konumlanma, dikkat.", "Şu an bulunduğun pozisyon veya ilişki senin için ideal olmayabilir. Beklentilerini düşür.", "Gök Gürültüsü üzerinde Göl — dürtüsellik.", "Dikkatli ol, Beklentini yönet, Haddini bil", "👉 Konumunu tekrar değerlendir"],
    "55": ["Feng (Bolluk)", "Zirve, parlaklık, kısa süreli güç.", "Her şeyin en parlak olduğu an. Ancak unutma ki her zirvenin bir inişi vardır. Anı iyi değerlendir.", "Gök Gürültüsü üzerinde Ateş — parıltı.", "Kararlı ol, Anı yaşa, Cömert davran", "👉 Işığın varken harekete geç"],
    "56": ["Lü (Gezgin)", "Yabancılık, esneklik.", "Tanımadığın bir yerdesin veya bir geçiş dönemindesin. Mütevazı ve uyumlu olmalısın.", "Ateş üzerinde Dağ — geçicilik.", "Esnek ol, Uyum sağla, Dikkatli davran", "👉 Gezgin her yere uyar"],
    "57": ["Sun (Nüfuz Etmek)", "Yumuşaklık, rüzgar gibi etki.", "Büyük güç yerine küçük, nazik ve sürekli etkilerle sonuca ulaşırsın. Esnek ol.", "Rüzgar üzerinde Rüzgar — süreklilik.", "Nazik ol, Kararlı kal, Yavaşça işle", "👉 Yumuşaklık sertliği yener"],
    "58": ["Dui (Neşe)", "Mutluluk, iletişim.", "Keyifli bir dönem. Arkadaşlarınla paylaşım yapmak ve konuşmak sana iyi gelecek.", "Göl üzerinde Göl — neşe.", "Gülümse, İletişim kur, Pozitif kal", "👉 Neşe, ruhun gıdasıdır"],
    "59": ["Huan (Dağılmak)", "Engellerin erimesi, genişleme.", "Katılıklar çözülüyor. Önyargılardan ve egodan kurtularak birleşme zamanı.", "Rüzgar üzerinde Su — çözülme.", "Affet, Sınırları kaldır, Akışa katıl", "👉 Buzlar eriyor, yol açılıyor"],
    "60": ["Jie (Sınırlama)", "Ölçü, disiplin.", "Sonsuz özgürlük kaostur. Kendi sınırlarını çizmek ve ölçülü davranmak seni korur.", "Su üzerinde Göl — baraj.", "Sınırlarını koy, Ölçülü ol, Disiplini bırakma", "👉 Sınır, güvenliği sağlar"],
    "61": ["Zhong Fu (İçsel Güven)", "Dürüstlük, kalpten kalbe.", "En derin dürüstlük dönemi. Kendine ve başkalarına karşı şeffaf olursan her şey çözülür.", "Rüzgar üzerinde Göl — içtenlik.", "Dürüst ol, Güven ver, Şeffaf kal", "👉 Gerçek güven kalpten gelir"],
    "62": ["Xiao Guo (Küçüklerin Fazlalığı)", "Detaylar, mütevazı hedefler.", "Büyük işler için uygun zaman değil. Küçük detaylara odaklan ve risk alma.", "Gök Gürültüsü üzerinde Dağ — sınır.", "Detaylara bak, Alçaktan uç, Risk alma", "👉 Küçük adımlar güvenlidir"],
    "63": ["Ji Ji (Tamamlanma)", "Düzenin kurulması, dikkat.", "Her şey yerli yerine oturdu. Ancak şimdi dengeyi korumak en zor olanı. Rehavete kapılma.", "Ateş üzerinde Su — denge.", "Dikkatli ol, Tedbiri bırakma, Korun", "👉 Zirvedeyken uyanık kal"],
    "64": ["Wei Ji (Tamamlanmamışlık)", "Yeni bir döngünün başlangıcı.", "Her şey bitti sanırken yeni bir süreç başlıyor. Hala kat edilmesi gereken bir yol var.", "Su üzerinde Ateş — geçiş.", "Hazırlan, Sabırlı ol, Umudunu kesme", "👉 Her son yeni bir başlangıçtır"]
}

# --- NAVİGASYON (BUTONLAR) ---
if 'sayfa' not in st.session_state:
    st.session_state.sayfa = "🏠 Ana Sayfa"

def git(sayfa_adi):
    st.session_state.sayfa = sayfa_adi

st.sidebar.markdown("<h2 style='text-align:center;'>🔮 MENÜ</h2>", unsafe_allow_html=True)
st.sidebar.write("---")

if st.sidebar.button("🏠 ANA SAYFA", use_container_width=True):
    git("🏠 Ana Sayfa")

if st.sidebar.button("✨ KEHANET MODÜLÜ", use_container_width=True):
    git("✨ Kehanet Modülü")

if st.sidebar.button("📚 HEXAGRAM SÖZLÜĞÜ", use_container_width=True):
    git("📚 Hexagram Sözlüğü")

st.sidebar.write("---")
st.sidebar.caption("© 2026 I-Ching Hexagram Portal")

# --- İÇERİK YÖNETİMİ ---
sayfa = st.session_state.sayfa

if sayfa == "🏠 Ana Sayfa":
    st.markdown("<h1>I-Ching Hexagram Portalı</h1>", unsafe_allow_html=True)
    st.markdown("""
    <div class='main-card'>
        <h3>🌟 Kadim Bilgeliğe Hoş Geldiniz</h3>
        <p>I-Ching, binlerce yıllık bir rehberlik sistemidir. 64 farklı Hexagram üzerinden yaşamın akışını analiz eder. 
        Bu portalda hem kehanet çekebilir hem de tüm Hexagramların derin anlamlarını inceleyebilirsiniz.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""<div class='main-card'><h3>📜 Nasıl Kullanılır?</h3>
        1. Niyetinizi belirleyin.<br>
        2. Kehanet Modülü'ne gidin.<br>
        3. Kader çizgilerinizi çekin.</div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class='main-card'><h3>🔍 Hexagram Sözlüğü</h3>
        1'den 64'e kadar tüm sembolleri ve detaylı yorumları Sözlük bölümünde bulabilirsiniz.</div>""", unsafe_allow_html=True)

elif sayfa == "✨ Kehanet Modülü":
    st.markdown("<h1>Kozmik Kehanet</h1>", unsafe_allow_html=True)
    _, col_mid, _ = st.columns([1, 2, 1])
    with col_mid:
        if st.button("KADER ÇİZGİLERİNİ OLUŞTUR", use_container_width=True):
            placeholder = st.empty()
            with placeholder.container():
                for i in range(6):
                    time.sleep(0.15)
                    line = random.choice(["━━━━━━━━━━━━━━━", "━━━━━━   ━━━━━━"])
                    st.markdown(f"<p class='hex-line'>{line}</p>", unsafe_allow_html=True)
            
            no = str(random.randint(1, 64))
            h = data[no]
            st.markdown(f"""
            <div class='result-card'>
                <h2 style='text-align:center;'>Hexagram {no}: {h[0]}</h2>
                <hr>
                <p><b>📖 Genel Anlam:</b> {h[1]}</p>
                <p><b>🧠 Yorum:</b> {h[2]}</p>
                <p><b>📐 Sembolizm:</b> {h[3]}</p>
                <p><b>✅ Tavsiye:</b> {h[4]}</p>
                <div class='summary-box'>{h[5]}</div>
            </div>
            """, unsafe_allow_html=True)

elif sayfa == "📚 Hexagram Sözlüğü":
    st.markdown("<h1>Hexagram Kütüphanesi (1-64)</h1>", unsafe_allow_html=True)
    arama = st.text_input("🔍 İsim veya numara ile ara...", placeholder="Örn: 1 veya Barış")
    
    for no, h in data.items():
        if arama.lower() in h[0].lower() or arama == no:
            with st.expander(f"✨ Hexagram {no}: {h[0]}"):
                st.markdown(f"**📖 Genel Anlam:** {h[1]}")
                st.markdown(f"**🧠 Derin Yorum:** {h[2]}")
                st.markdown(f"**📐 Sembolizm:** {h[3]}")
                st.markdown(f"**✅ Tavsiye:** {h[4]}")
                st.markdown(f"<div class='summary-box'>{h[5]}</div>", unsafe_allow_html=True)