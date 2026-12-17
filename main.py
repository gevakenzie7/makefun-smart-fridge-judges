"""What Your Smart Fridge Judges You For at 2 AM — make.fun $2/10, cap 180.

Recall (tipe 3 benda bicara, §38 Fridge Texts 45,2%): kunci wajib benda/
simile kanonis harfiah — 9/10 top-10 shredded cheese di cahaya kulkas,
dibedakan sting terakhir. ATM hanya sting; dilarang ganti makanan kanonis
(versi cheesecake/witness lama kalah). Humor cocok brief benda bicara.

Referensi: playbook §38 raw top-10 + brief (pesan ke grup keluarga,
pembukaan keempat jam 2 AM). Mekanisme: fourth opening 2:04 + cheese
by my light + sting accomplice terakhir.

Adu varian satu mekanisme:
1. "2 a.m. Fourth opening. Shredded cheese by my light again. Family,
   your fridge has seen things." -> sting umum, kurang daya tawar.
2. Entry final: jam persis 2:04, "family" literal grup keluarga,
   sting accomplice = kulkas sekutu yang ikut bersalah, kata terakhir.
3. Varian ancaman bocor ke keluarga: kulkas jadi musuh, kalah pola
   sekutu/saksi §45/§47.

Pemenang: varian 2, 116/180 karakter dihitung program, budget berfungsi
(satu napas pesan grup, tidak dipadatkan paksa). Cek squint 2 detik:
pembukaan keempat + jam + cheese kanonis + sting accomplice terbaca
sekali lihat sebagai pesan kulkas ke grup keluarga, bukan laporan.
"""

ENTRY = (
    "Fourth opening, 2:04 a.m.: he ate shredded cheese by my light "
    "again — family, I am not a fridge, I am an accomplice."
)

if __name__ == "__main__":
    import os

    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    for key in ("Fourth opening", "2:04", "shredded cheese", "my light", "accomplice."):
        assert key in ENTRY, key
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY), ENTRY)
