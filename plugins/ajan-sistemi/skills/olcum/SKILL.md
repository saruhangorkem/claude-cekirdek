---
name: olcum
description: Show the sub-agent system's usage, cost and savings report; can publish the aggregate results to the public README.
disable-model-invocation: true
---
Rapor betiği: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/olcum-rapor.py"`

1. Argüman yoksa betiği çalıştır ve çıktıyı olduğu gibi göster (tüm projelerin toplamı). Belirli bir proje için `--proje <ad>` ekle.
2. Kullanıcı görsel isterse `--html "${CLAUDE_PLUGIN_DATA}/rapor.html"` ile panoyu üret ve yolunu söyle.
3. Bir iki cümleyle en dikkat çekici noktayı söyle (hiç kullanılmayan ajan, düşük yargıç puanı, tasarruftan çok maliyet getiren bir devir). Yöntemi tekrar anlatma; raporun altında yazıyor.
4. "yayınla" denirse: `gh repo clone saruhangorkem/claude-cekirdek "$TMPDIR/ajan-sistemi-yayin" -- -q` (varsa `git pull`), sonra betiği `--readme "$TMPDIR/ajan-sistemi-yayin/README.md"` ile çalıştır. README'deki blok sadece toplam sayıları içerir, proje adı içermez. `git diff`'i göster, onay gelince "Update measured results" mesajıyla commit'le ve push'la.
