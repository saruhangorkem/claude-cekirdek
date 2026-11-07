---
name: token-denetimi
description: Monthly audit of context cost and unused capabilities.
disable-model-invocation: true
---
1. Kullanıcıdan, denetlenen repoda yeni bir Code oturumu açıp hiçbir şey yazmadan `/context` çıktısını (ve varsa `/usage`) yapıştırmasını iste.
2. .claude/yetenek-envanteri.md ile karşılaştır: 30 gündür kullanılmayanları ve maliyeti en yüksek 5 kalemi listele.
3. CLAUDE.md ve .claude/rules/ dosyalarının token toplamını yaz; 2K'yi aşıyorsa kısaltma öner.
4. Sabit sürümleri kontrol et (envanterdeki paketler): yeni sürüm varsa değişiklik notlarını oku, özetle; güncellemeyi sadece onayla yap.
5. Ertelenen işleri hatırlat: Graphify (debate-engine ya da siteler büyüdü mü?).
6. Kaldır/kapat/ajana taşı önerilerini tablo halinde sun. Onay gelince uygula, envanteri güncelle, commit'le.
7. Önce/sonra karşılaştırmasıyla bitir.
