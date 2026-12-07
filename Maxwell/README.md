# Maxwell 2D — Çalışma kolları

- [Imported — mevcut RMxprt aktarımı](Imported/README.md)
- [Manual — bağımsız Maxwell modeli](Manual/README.md)

Aşağıdaki 5 Aralık aktarım kaydı tarihsel referanstır. 7 Aralık ilk transient sonuçları ve açık işler Imported kaydında günceldir. Mevcut dosya yolları korunmuştur.

## 5 Aralık 2026 aktarım kaydı

5 Aralık 2026 tarihinde açık ANSYS Electronics Desktop Student 2025 R2.4 oturumunda `Maxwell2DDesign1` bulundu ve kaydedildi. Yeni bir tasarım daha oluşturulmadı. Kaynak proje `SG_RMxprt_Standard`, kaynak tasarım `RMxprtDesign2`, çalışma noktası `Rated_Load`.

- [Kaydedilmiş birleşik proje](SG_RMxprt_Standard.aedt): iki özgün RMxprt tasarımı ve Maxwell 2D tasarımı.
- [Aktarım incelemesi ve engeller](../Validation/MAX-001_transfer_review.md).
- [Dosyadan okunan envanter](Results/transfer_inventory.json).
- [Yerel native sonuç arşivi](Results/native_results_20261205.zip) ve [dosya özeti](Results/native_results_manifest.json).
- [Maxwell eklenmeden önceki RMxprt projesi](../RMxprt/SG_RMxprt_Standard_before_Maxwell.aedt).

Native sonuç ZIP dosyasını bu klasöre açınca `SG_RMxprt_Standard.aedtresults` klasörü proje dosyasının yanına gelir. ZIP mevcut RMxprt sonuçlarını ve Maxwell'in henüz boş sonuç tanımlarını içerir. Maxwell için çözülmüş alan, mesh veya performans sonucu içerdiği iddia edilmez.

Salt okunur envanteri tekrar üretmek için depo kökünde:

```powershell
python Maxwell/inspect_aedt.py Maxwell/SG_RMxprt_Standard.aedt --before RMxprt/SG_RMxprt_Standard_before_Maxwell.aedt --output Maxwell/Results/transfer_inventory.json
```

Envanter geometri çekirdeğinin doğrulaması veya çözücü çalıştırması değildir. FEMM BoundaryFar çalışırken Maxwell çözümü başlatılmadı. İlk çözüm, GUI doğrulaması ve mesh/lisans uygunluğu açık.
