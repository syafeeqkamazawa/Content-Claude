"""On-screen text for the two Roborock F25 RT Gen 2 videos. Every fact comes from the owner's product-page screenshots
(Drive folder 1BQxD9kIUqZGI_2SocRxfz9OZVjDuZx-U, 11 Dec): 20,000 Pa, 20 N, 450 RPM, 99.99 % bacteria removal (TÜV),
FlatReach 2.0 (12.5 cm, 180°), < 1 mm edge-to-edge, 70° swivel, 38 min Eco / 284 m², 870 ml / 720 ml tanks, 90 °C
self-washing + hot-air drying (5 / 30 min), voice alerts + light indication, DirTect adaptive cleaning, box contents,
box 345×289×742 mm, 4.2 kg, 4000 mAh, 4 h charge, 2-year official warranty, SIRIM, ships from KL, official detergent
only. No prices or promos (none given). "*word*" = red keyword.
Beat keys: shots (covered shot ids), mode (title | full | card), kick, title (lines, title mode), hd, sub, dia + a
(line diagram, see rr.dia), anim (rise | zoom | out | slide), pos ({shot: object-position} for the card crop).

Clip -> video table (every clip in the folder is used once; src/tikdl.mp4 is the owner's style reference, not footage):
  Unboxing Day: 20261210_170205 (parcel -> box), 20261211_110237 (parts out, assembly, water, dock), 20261211_111145
  Cleaning Day: 20261212_181902 (POV), 20261211_112215 (wide; the stretches with a woman are never used),
                20261211_110737, 20261212_112132, 20261212_112101
"""
PROJ = {"u": "roborock-f25-unboxing", "c": "roborock-f25-cleaning"}
TITLE = {"u": "Roborock F25 RT Gen 2 — Unboxing Day", "c": "Roborock F25 RT Gen 2 — Cleaning Day"}

BEATS = {
    "u": [
        {"shots": ["u01"], "mode": "title", "kick": "ROBOROCK · F25 RT GEN 2", "title": ["UNBOXING", "*DAY*"],
         "sub": "Parcel dah sampai. Jom buka sama-sama.", "anim": "zoom"},
        {"shots": ["u02"], "mode": "full", "kick": "LAPISAN PERTAMA", "hd": "Dibalut *tebal* & kemas", "sub": "Packing berlapis — sampai dengan selamat."},
        {"shots": ["u03"], "mode": "full", "kick": "DAN INI DIA", "hd": "Kotak asli *Roborock*", "sub": "Roborock Official Store.", "anim": "out"},
        {"shots": ["u04"], "mode": "card", "kick": "SAIZ KOTAK", "hd": "Besar — sebab isinya *lengkap*", "dia": "box",
         "pos": {"u04": "50% 62%"}},
        {"shots": ["u05"], "mode": "card", "kick": "DIJAMIN", "hd": "Waranti rasmi *2 tahun*", "dia": "warranty",
         "pos": {"u05": "50% 62%"}},
        {"shots": ["u06"], "mode": "full", "kick": "BUKA PERLAHAN…", "hd": "Apa ada *dalam* kotak?", "sub": "Jom tengok satu-satu.", "anim": "slide"},
        {"shots": ["u07", "u08"], "mode": "card", "kick": "DALAM KOTAK", "hd": "*7* item, semua lengkap",
         "dia": "list", "a": {"items": ["Badan vakum", "Roller", "Dok cas & pengering", "Berus penyelenggaraan", "Penapis", "Kabel kuasa",
                                        "Manual pengguna"], "st": 0.5}, "pos": {"u07": "50% 66%", "u08": "50% 55%"}},
        {"shots": ["u09"], "mode": "card", "kick": "DOK PINTAR", "hd": "Satu dok — *cas* & *kering*", "dia": "dock",
         "pos": {"u09": "50% 58%"}},
        {"shots": ["u10"], "mode": "card", "kick": "BADAN UTAMA", "hd": "Bateri *4000 mAh*",
         "dia": "pair", "a": {"l": {"to": 4.2, "dec": 1, "unit": "kg", "ux": 170, "lab": "berat vakum"},
                              "r": {"to": 4000, "unit": "mAh", "ux": 740, "lab": "kapasiti bateri"}}, "pos": {"u10": "50% 45%"}},
        {"shots": ["u11"], "mode": "full", "kick": "KEPALA BERUS", "hd": "Roda *Optimized Glide*",
         "sub": "Ringan setiap tolakan — mudah melepasi bendul.", "anim": "out"},
        {"shots": ["u12"], "mode": "card", "kick": "TANGKI", "hd": "Pemegang tangki *ergonomik*",
         "sub": "Genggaman berkontur — angkat & tanggal tangki tanpa percikan.", "pos": {"u12": "50% 50%"}},
        {"shots": ["u13", "u14"], "mode": "full", "kick": "PASANG", "hd": "Batang pemegang — *klik*, siap",
         "sub": "Ukuran vakum 263 × 242 × 1100 mm.", "anim": "slide"},
        {"shots": ["u15"], "mode": "card", "kick": "TANGKI AIR", "hd": "Asingkan air *bersih* & *kotor*", "dia": "tanks",
         "pos": {"u15": "50% 45%"}},
        {"shots": ["u16"], "mode": "card", "kick": "ROLLER", "hd": "*450* sapuan seminit",
         "dia": "dial", "a": {"to": 450, "unit": "RPM", "ux": 470, "lab": "tekanan ke bawah 20 N"}, "pos": {"u16": "50% 50%"}},
        {"shots": ["u17"], "mode": "card", "kick": "NOTA PENTING", "hd": "Guna *detergen rasmi* Roborock sahaja",
         "sub": "Syarat untuk semua vakum basah-kering Roborock.", "pos": {"u17": "50% 40%"}},
        {"shots": ["u18"], "mode": "card", "kick": "CAS PENUH", "hd": "Cas *4 jam*, guna *38 minit*", "dia": "battery",
         "pos": {"u18": "50% 55%"}},
        {"shots": ["u19"], "mode": "title", "kick": "UNBOXING DAY · SELESAI", "title": ["ESOK:", "*CLEANING*", "*DAY*"],
         "sub": "Roborock F25 RT Gen 2 · Dapatkan di beg kuning", "anim": "zoom"},
    ],
    "c": [
        {"shots": ["c01"], "mode": "title", "kick": "ROBOROCK · F25 RT GEN 2", "title": ["CLEANING", "*DAY*"],
         "sub": "Vakum + mop, basah & kering — satu sapuan.", "anim": "zoom"},
        {"shots": ["c02"], "mode": "full", "kick": "SMART · SMOOTH · STAINLESS", "hd": "Angkat dari dok, *terus guna*", "anim": "slide"},
        {"shots": ["c03"], "mode": "card", "kick": "SEDUTAN", "hd": "Kuasa sedutan *20,000 Pa*", "dia": "suction",
         "pos": {"c03": "50% 60%"}},
        {"shots": ["c04"], "mode": "card", "kick": "ROLLER", "hd": "*450* sapuan seminit", "dia": "dial",
         "a": {"to": 450, "unit": "RPM", "ux": 470, "lab": "tekanan ke bawah 20 N"}, "pos": {"c04": "50% 55%"}},
        {"shots": ["c05"], "mode": "card", "kick": "TEPI DINDING", "hd": "Bersih sampai *tepi*", "dia": "edge",
         "pos": {"c05": "50% 55%"}},
        {"shots": ["c06"], "mode": "full", "kick": "COMPLETE CLEAN", "hd": "Dari *tepi* hingga ke *bawah*", "sub": "Sudut pintu, kaki dinding — semua dicapai.", "anim": "out"},
        {"shots": ["c07"], "mode": "card", "kick": "FLATREACH 2.0", "hd": "Baring rata *180°*", "dia": "flat",
         "sub": "Sedutan kekal penuh walaupun rata.", "pos": {"c07": "50% 55%"}},
        {"shots": ["c08"], "mode": "full", "kick": "BAWAH KABINET?", "hd": "*Masuk.*", "sub": "Reka bentuk rata 12.5 cm — capai tempat yang sukar.", "anim": "zoom"},
        {"shots": ["c09"], "mode": "card", "kick": "70° SWIVEL", "hd": "Stabil, *lincah* dikawal", "dia": "swivel",
         "pos": {"c09": "50% 55%"}},
        {"shots": ["c10", "c11"], "mode": "card", "kick": "BATERI", "hd": "Satu cas, hingga *284 m²*", "dia": "battery",
         "pos": {"c10": "50% 60%", "c11": "50% 60%"}},
        {"shots": ["c12"], "mode": "card", "kick": "BENDUL & KARPET", "hd": "Lalu dengan *mudah*", "dia": "step",
         "sub": "Stable Roll — selamat untuk rumah & mesin.", "pos": {"c12": "50% 55%"}},
        {"shots": ["c13"], "mode": "card", "kick": "BAKTERIA", "hd": "Buang bakteria *99.99%*", "dia": "pct",
         "pos": {"c13": "50% 55%"}},
        {"shots": ["c14"], "mode": "card", "kick": "SENSOR DIRTECT", "hd": "Pembersihan *adaptif*",
         "sub": "Adaptive Cleaning dengan sensor pintar DirTect.", "pos": {"c14": "50% 62%"}},
        {"shots": ["c15"], "mode": "card", "kick": "PEMBERITAHUAN", "hd": "*Voice alert* bila perlu", "dia": "wave",
         "pos": {"c15": "50% 62%"}},
        {"shots": ["c16"], "mode": "full", "kick": "SIAP?", "hd": "Letak semula di *dok*", "anim": "slide"},
        {"shots": ["c17"], "mode": "card", "kick": "SELF-CLEANING", "hd": "Cuci sendiri *suhu tinggi*", "dia": "heat",
         "a": {"lab": "cucian suhu tinggi · pemisahan berbilang peringkat"}, "pos": {"c17": "50% 62%"}},
        {"shots": ["c18"], "mode": "card", "kick": "HOT-AIR DRYING", "hd": "Kering *5 min* atau senyap *30 min*", "dia": "heat",
         "a": {"lab": "udara panas dalam dok tertutup — sentiasa segar"}, "pos": {"c18": "50% 50%"}},
        {"shots": ["c19"], "mode": "card", "kick": "SMART-CARE", "hd": "Semua *sendiri*", "dia": "smart",
         "pos": {"c19": "50% 60%"}},
        {"shots": ["c20"], "mode": "title", "kick": "CLEANING DAY · SELESAI", "title": ["RUMAH", "*BERSIH*"],
         "sub": "Roborock F25 RT Gen 2 · Waranti rasmi 2 tahun · Dapatkan di beg kuning", "anim": "zoom"},
    ],
}
