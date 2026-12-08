# Task 10 spec (tumit steady v2). Absolute seconds in the source. Infographic numbers from the product spec sheet.
TOTAL = 37.216
HOOK = dict(y=250, chip="BRISKWALK 1 JAM?", chip_t=0.10, l1="TUMIT MASIH", l2="STEADY JE!",
            sub="TENGOK TAPAK KASUT NI!", sub_t=2.26, end=4.94,
            pills=[("g", "ok", "Selesa gila!", 3.48)])
Y = 330
GROUPS = [
 dict(id="foam", start=4.94, end=8.64, y=250, pills=[
   ("w", "star", "Bukan comfort je", 5.38),
   ("g", "ok", "Foam serap impact", 6.92)],
   cards=[dict(t=6.56, y=400, count=(60, "%"), num="60%", pct=60, ttl="Transition Flow",
               dsc="Serap hentakan, langkah<br>tumit ke depan lancar")]),
 dict(id="bounce", start=8.64, end=10.56, y=250, pills=[
   ("g", "ok", "Setiap kali kaki hentak", 8.98)],
   cards=[dict(t=8.70, y=330, count=(70, "%"), num="70%", pct=70, ttl="Energy Return",
               dsc="Lembut masa hentak,<br>melantun balik")]),
 dict(id="berat", start=10.56, end=12.84, y=Y, pills=[
   ("y", "star", "Berat 100KG+ pun sesuai", 11.44)]),
 dict(id="steady", start=12.84, end=18.34, y=Y, pills=[
   ("g", "ok", "Jalan jauh &amp; berdiri lama", 13.50),
   ("g", "ok", "Tumit lebih relax", 15.52),
   ("g", "ok", "Lutut steady", 17.20)],
   cards=[dict(t=15.52, y=560, icon="trap", ttl="Trapezoidal Heel", dsc="Tapak tumit stabil<br>setiap langkah")]),
 dict(id="kain", start=18.34, end=23.62, y=Y, pills=[
   ("g", "ok", "Kain sejuk", 18.94),
   ("g", "ok", "Wap panas senang keluar", 20.44)],
   cards=[dict(t=18.76, y=480, count=(180, ""), num="180", ttl="Density Jacquard", dsc="180 jahitan/cm²,<br>kain bernafas")]),
 dict(id="cuaca", start=23.62, end=27.78, y=Y, pills=[
   ("g", "ok", "Sesuai cuaca panas Malaysia", 24.18),
   ("g", "ok", "Selesa pakai seharian", 25.96)]),
 dict(id="restock", start=27.78, end=32.04, y=Y, pills=[
   ("y", "tag", "Warna beige dah restock!", 28.60),
   ("r", "fire", "Stock gerak laju!", 29.84)]),
 dict(id="cta", start=32.04, end=TOTAL, y=Y, hold=True, pills=[
   ("r", "warn", "Sebelum size sold out!", 32.36),
   ("y", "bag", "Check out di beg kuning bawah ni", 34.02)]),
]
