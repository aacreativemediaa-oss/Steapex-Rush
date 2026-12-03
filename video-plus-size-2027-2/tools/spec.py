# Task 8 spec (plus size 2027, version 2). Times are absolute seconds in the source.
TOTAL = 49.366
SRC_LUFS = -29.8
HOOK = dict(y=300, chip="TAHUN 2027 NI!", chip_t=2.52, l1="PLUS SIZE", l2="NAK START BERSENAM?",
            sub="KORANG KENA DENGAR NI DULU!", sub_t=3.48, end=5.06)
Y = 330
GROUPS = [
 dict(id="ringan", start=5.06, end=8.76, y=Y, ill=("dumbbell", 6.90, 470, -300), pills=[
   ("g", "ok", "Mula dengan latihan ringan", 5.64),
   ("r", "x", "Tak perlu heavy macam gym", 6.90)]),
 dict(id="walk", start=8.76, end=12.02, y=Y, ill=("walk", 10.32, 480, 0), pills=[
   ("g", "ok", "Gerak badan sikit je", 9.20),
   ("g", "ok", "Briskwalk pun dah cukup!", 10.32)]),
 dict(id="otot", start=12.02, end=16.60, y=Y, pills=[
   ("g", "ok", "Kuatkan otot peha", 13.08),
   ("g", "ok", "Sekitar lutut", 13.84),
   ("w", "star", "Sebelum naik ke jogging", 14.78)]),
 dict(id="penting", start=16.60, end=19.16, y=Y, pills=[
   ("w", "warn", "Paling penting: kasut!", 17.10)]),
 dict(id="cush", start=19.16, end=22.14, y=Y, ill=("shoe", 19.82, 480, 0), pills=[
   ("g", "ok", "Cushion supportive", 19.82),
   ("w", "star", "Steapex Surge", 20.96)]),
 dict(id="padat", start=22.14, end=24.24, y=Y, pills=[
   ("g", "ok", "Tapak tebal &amp; padat", 23.06)]),
 dict(id="impact", start=24.24, end=27.26, y=Y, ill=("impact", 25.60, 410, 0), pills=[
   ("g", "ok", "Hentakan diserap dengan baik", 25.60)]),
 dict(id="km", start=27.26, end=31.10, y=Y, pills=[
   ("g", "ok", "Briskwalk 5KM pun selesa", 28.02),
   ("g", "ok", "Tak pedih tumit langsung", 29.60)]),
 dict(id="air", start=31.10, end=33.08, y=Y, ill=("wind", 31.94, 480, 0), pills=[
   ("g", "ok", "Kain breathable", 31.94),
   ("g", "ok", "Sejuk je", 32.50)]),
 dict(id="day", start=33.08, end=38.58, y=Y, ill=("sunmoon", 34.06, 550, 0), pills=[
   ("y", "clock", "Pagi sampai petang", 34.06),
   ("g", "ok", "Kaki masih selesa", 36.20),
   ("g", "ok", "Tak rasa berkuap", 37.30)]),
 dict(id="promo", start=38.58, end=41.24, y=Y, ill=("sparkle", 39.20, 480, 0), pill_sfx={0: "cha-ching"}, pills=[
   ("y", "tag", "Tengah promo!", 39.20),
   ("y", "star", "Paling murah tahun ni!", 39.86)]),
 dict(id="warna", start=41.24, end=43.60, y=Y, pills=[
   ("w", "fire", "Warna beige hot selling!", 41.60)]),
 dict(id="cta", start=43.60, end=TOTAL, y=Y, hold=True, ill=("arrow", 45.40, 550, 0), pill_sfx={1: "ding"}, pills=[
   ("r", "warn", "Jangan terlepas!", 44.26),
   ("y", "bag", "Tekan beg kuning bawah ni", 45.14),
   ("y", "cart", "Pilih warna &amp; check out!", 46.32)]),
]
