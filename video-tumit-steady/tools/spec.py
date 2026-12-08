# Task 9 spec (tumit steady / 100kg). Absolute seconds in the source. Infographic numbers from the product spec sheet.
TOTAL = 37.166
HOOK = dict(y=300, chip="BRISKWALK 1 JAM?", chip_t=0.12, l1="TUMIT MASIH", l2="STEADY JE!",
            sub="NAMPAK TAK TAPAK KASUT NI?", sub_t=2.90, end=5.44,
            pills=[("g", "ok", "Sangat selesa", 4.12)])
Y = 330
GROUPS = [
 dict(id="impact", start=5.44, end=10.28, y=250, pills=[
   ("w", "star", "Bukan setakat comfort", 5.88),
   ("g", "ok", "Bantu serap impact", 7.48)],
   cards=[dict(t=7.92, y=400, count=(60, "%"), num="60%", pct=60, ttl="Transition Flow",
               dsc="Serap hentakan, langkah<br>tumit ke depan lancar")]),
 dict(id="berat", start=10.28, end=12.82, y=Y, pills=[
   ("y", "star", "Berat 100KG+ pun sesuai", 11.34)],
   cards=[dict(t=10.65, x=36, y=560, w=330, vertical=True, count=(70, "%"), num="70%", pct=70, ttl="Energy<br>Return",
               dsc="Lembut masa hentak, melantun balik")]),
 dict(id="steady", start=12.82, end=18.50, y=Y, pills=[
   ("g", "ok", "Jalan jauh &amp; berdiri lama", 13.36),
   ("g", "ok", "Tumit tak pedih", 15.28),
   ("g", "ok", "Lutut steady", 16.76)],
   cards=[dict(t=15.28, y=560, icon="trap", ttl="Trapezoidal Heel", dsc="Tapak tumit stabil<br>setiap langkah")]),
 dict(id="kain", start=18.50, end=23.62, y=Y, pills=[
   ("g", "ok", "Kain sejuk sangat", 20.42),
   ("g", "ok", "Haba panas mudah keluar", 21.28)],
   cards=[dict(t=19.64, y=480, count=(180, ""), num="180", ttl="Density Jacquard", dsc="180 jahitan/cm²,<br>kain bernafas")]),
 dict(id="cuaca", start=23.62, end=27.76, y=Y, pills=[
   ("g", "ok", "Sesuai cuaca panas Malaysia", 24.20),
   ("g", "ok", "Selesa pakai seharian", 25.86)]),
 dict(id="restock", start=27.76, end=31.90, y=Y, pills=[
   ("y", "tag", "Warna beige dah restock!", 28.42),
   ("r", "fire", "Stock gerak laju!", 30.76)]),
 dict(id="cta", start=31.90, end=TOTAL, y=Y, hold=True, pills=[
   ("r", "warn", "Sebelum size sold out!", 32.56),
   ("y", "bag", "Check out di beg kuning bawah ni", 34.22)]),
]
