# Matbaafix Field Dependencies - All 16 Products

Generated: 2025-07-21

---

## Universal Dependency Pattern

**ALL PRODUCTS** follow this pattern:

1. **Initial State:** All fields with class `hesapinput` are **DISABLED** initially
2. **Trigger:** Selecting `ebat` (Size) enables all other fields
3. **JavaScript:** `$("#hesaplamaebat").on('change', function(){ $(".hesapinput").removeAttr('disabled'); })`

---

## Product-by-Product Dependencies

### 1. Katalog (Hesap: 1) - 16 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, kapak, kapakkagitcinsi, kapakkagitgramaj, kapakicbaski
- kapak5renk, kapakselefon, kapaklak, icsayfaadet
- icsayfacinsi, icsayfagramaji, besrenk, icsayfavernik
- icsayfaselefon, katalogcilt, iplikdikis

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `kapakgramaj` - Cover grammage changes
- `kapak` - Cover selection changes
- `icsayfacinsi` - Inner paper type changes

---

### 2. Insert (Hesap: 3) - 7 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, icsayfaadet, icsayfacinsi, icsayfagramaji
- besrenk, icsayfavernik, katalogcilt

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `icsayfacinsi` - Inner paper type changes

---

### 3. Afiş (Hesap: 4) - 7 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, baskitipi, kagitcinsi, kagitgramaj
- selefon, uygulama, cilttipi

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `selefon` - Varnish selection changes

---

### 4. Broşür (Hesap: 5) - 7 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, baskitipi, kagitcinsi, kagitgramaj
- selefon, uygulama, cilttipi

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `selefon` - Varnish selection changes

---

### 5. Cepli Teklif Dosya (Hesap: 8) - 13 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- telcesidi, cepcesidi, baskitipi, adet, kagitcinsi
- kagitgramaj, gofre, gofreboy, ozelkesim, ozelkesimboy
- varakyaldiz, varakyaldizboy, varakyaldizturu, gofren, varakyaldizsecenek

**Additional Triggers (Many!):**
- `uruncesidi`, `extratutari2`, `gramaj`, `extratutari`
- `lak`, `besincirenk`, `selefon`, `hesaplamaadet`
- `baskituru`, `grafiktutari`

**This product has the most complex dependencies!**

---

### 6. Bloknot (Hesap: 9) - 7 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, yapraksayisi, kagitcinsi, kagitgramaji
- baskirengi, baskitipi, cilttipi

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes

---

### 7. Kapaklı Bloknot (Hesap: 10) - 14 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, kapak, kapakkagit, kapakgramaj, kapak5renk
- kapakicbaski, kapakselefon, yapraksayisi
- kagitcinsi, kagitgramaj, baskirengi, baskitipi, cilttipi

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `kapakselefon` - Cover varnish changes
- `kapak` - Cover selection changes

---

### 8. Kitap (Hesap: 14) - 15 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, kapak, kapakkagitcinsi, kapakkakitgramaj, kapak5renk
- kapakicbaski, kapakselefon, kapaklak, icsayfaadet
- icsayfacinsi, icsayfagramaji, besrenk, icsayfavernik
- icsayfaselefon, katalogcilt, iplikdikis, katalogciltsaglamlik

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `kapakgramaj` - Cover grammage changes
- `kapak` - Cover selection changes
- `icsayfacinsi` - Inner paper type changes

---

### 9. Etiket (Hesap: 17) - 6 Initially Disabled Fields

**Disabled until Size is selected:**
- adet, baskirengi, selefon, uygulama, kesim, yarimkesim

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `selefon` - Varnish selection changes

---

### 10. Antetli (Hesap: 19) - 3 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, kagitcinsi, kagitgramaj

**Additional Triggers:**
- `uruncesidi` - Product type selection

**Simplest form!**

---

### 11. Karton Çanta (Hesap: 20) - 6 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, baskirengi, kagitcinsi, kagitgramaj, selefon, baskirengi2

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `selefon` - Varnish selection changes

---

### 12. Kapı Kolu Askısı (Hesap: 21) - 6 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, baskitipi, kagitcinsi, kagitgramaj, selefon, uygulama

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `selefon` - Varnish selection changes

---

### 13. Magnet (Hesap: 25) - 6 Initially Disabled Fields

**Disabled until Size is selected:**
- adet, kagitcinsi, kagitgramaj, baskirengi, selefon, sivama

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `selefon` - Varnish selection changes

---

### 14. Küp Bloknot (Hesap: 26) - 13 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, kapak, kapakkagitcinsi, kapakkakitgramaj, kapak5renk
- kapakselefon, yapraksayisi, kagitcinsi, kagitgramaj
- baskirengi, baskitipi, katalogcilt

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `kapak` - Cover selection changes

---

### 15. Spiralli Defter (Hesap: 27) - 14 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, kapak, kapakkagitcinsi, kapakkakitgramaj, kapak5renk
- kapakselefon, yapraksayisi, kagitcinsi, kagitgramaj
- baskirengi, baskitipi, spiralrenk, katalogcilt

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `kapak` - Cover selection changes

---

### 16. Masa Sümeni (Hesap: 29) - 14 Initially Disabled Fields

**Disabled until Size (ebat) is selected:**
- adet, turu, kapak, kapakkagitcinsi, kapakkakitgramaj
- kapakselefon, kapakalt, yapraksayisi, kagitcinsi
- kagitgramaj, baskirengi, baskitipi, cilttipi

**Additional Triggers:**
- `uruncesidi` - Product type selection
- `sayfacinsi` - Paper type changes
- `kapak` - Cover selection changes
- `turu` - Type selection changes

---

## Summary Table

| Product | Disabled Count | Main Trigger | Additional Triggers |
|---------|----------------|--------------|---------------------|
| Katalog | 16 | ebat | uruncesidi, kapakgramaj, kapak, icsayfacinsi |
| Insert | 7 | ebat | uruncesidi, icsayfacinsi |
| Afiş | 7 | ebat | uruncesidi, sayfacinsi, selefon |
| Broşür | 7 | ebat | uruncesidi, sayfacinsi, selefon |
| Cepli Teklif | 13 | ebat | uruncesidi, extratutari*, lak, selefon, ... |
| Bloknot | 7 | ebat | uruncesidi, sayfacinsi |
| Kapaklı Bloknot | 14 | ebat | uruncesidi, sayfacinsi, kapakselefon, kapak |
| Kitap | 15 | ebat | uruncesidi, kapakgramaj, kapak, icsayfacinsi |
| Etiket | 6 | ebat | uruncesidi, selefon |
| Antetli | 3 | ebat | uruncesidi |
| Karton Çanta | 6 | ebat | uruncesidi, sayfacinsi, selefon |
| Kapı Kolu Askısı | 6 | ebat | uruncesidi, sayfacinsi, selefon |
| Magnet | 6 | ebat | uruncesidi, selefon |
| Küp Bloknot | 13 | ebat | uruncesidi, sayfacinsi, kapak |
| Spiralli Defter | 14 | ebat | uruncesidi, sayfacinsi, kapak |
| Masa Sümeni | 14 | ebat | uruncesidi, sayfacinsi, kapak, turu |

---

## Key Insights

1. **Universal Pattern:** Size (`ebat`) selection is always the primary trigger
2. **Product Type (`uruncesidi`):** Appears as a secondary trigger in ALL products
3. **Cover Dependencies:** Products with covers have additional cover-related triggers
4. **Paper Type Triggers:** `sayfacinsi`/`icsayfacinsi` changes often trigger other field updates
5. **Most Complex:** Cepli Teklif Dosya (13 disabled fields, 11 additional triggers)
6. **Simplest:** Antetli (only 3 disabled fields)

---

## Files Generated

- `matbaafix_dependencies.json` - Complete dependency data
- `MATBAAFIX_DEPENDENCIES.md` - This documentation
