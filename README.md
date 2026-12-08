# Mıknatıs Sudoku

Kapalı kutulardaki malzemeleri **test araçları** ve **sudoku mantığı** ile bulma oyunu.

**Oyna:** https://alibaklaea.github.io/miknatis-sudoku/
**Kâğıt kalem etkinliği:** [Miknatis_Sudoku_Etkinlik.pdf](Miknatis_Sudoku_Etkinlik.pdf)

## Malzemeler
- **4x4:** N kutbu, S kutbu, Demir (Fe), Bakır (Cu)
- **5x5:** bunlara ek olarak Alüminyum (Al)

Her satırda, her sütunda ve kalın çizgili her bölgede her malzeme **bir kez** bulunur.

## Test araçları

| | N ucu ile | S ucu ile | Demir çivi ile | Terazi (5x5) |
|---|---|---|---|---|
| N kutbu | iter | çeker | çeker | ağır |
| S kutbu | çeker | iter | çeker | ağır |
| Demir | çeker | çeker | tepki yok | ağır |
| Bakır | tepki yok | tepki yok | tepki yok | ağır |
| Alüminyum | tepki yok | tepki yok | tepki yok | hafif |

Bakır ile alüminyumu yalnız terazi ayırır: aynı boydaki bakır yaklaşık 3 kat ağırdır.

## Nasıl oynanır?
1. Tablayı (4x4 / 5x5) ve zorluğu seç. Gri kareler açık ipucudur.
2. Önce düşün: sudoku kuralıyla kesin bilinen kareye taşını koy, test etme.
3. Emin olamadığın karede bir araç seç ve kareye tıkla. Sonuç karede yazar.
4. Sonucu kurallarla birleştir, tespit taşını koy.
5. "Bitir ve puanla"ya bas.

## Puanlama
| Kural | Puan |
|---|---|
| Doğru tespit | +20 |
| Yanlış tespit | −5 |
| Her test (aracı kareye koymak) | −10 |
| Bütün kareler doğruysa | +10 |
| Taş koymak / değiştirmek | 0 |

**Par:** bilgisayarın bu bulmacayı tahmin etmeden çözdüğü test sayısı. Par'da bitirip hepsini doğru bulursan 3 yıldız, par+2'ye kadar 2 yıldız, hepsi doğruysa 1 yıldız.

## PDF etkinlik
Kutulardaki yazılar test sonucudur ("S ile çeker", "N ile iter", "Terazi: hafif"). Bütün kutular aynı görünür; malzemeyi yalnız ipuçları ve sudoku kuralıyla bulursun. Her bulmacanın tek çözümü vardır. Yeni set: `python etkinlik_pdf.py <sayı>`.
