# Ajan Sistemi: tasarım notları

Genel bakış ve kurulum için [README.md](README.md). Bu belge sistemin içini anlatıyor.

## Neden eklenti (plugin)?

İlk sürüm her projenin `.claude/` klasörüne kopyalanıyordu. Bunun iki sorunu vardı: aynı depoyu kullanan arkadaşlar da sistemi alıyordu, ve ajan hafızaları ile ölçümler depoya commit'leniyordu. Eklenti kullanıcı düzeyinde kuruluyor ve hiçbir depoya dosya yazmıyor:

| ne | nerede |
|---|---|
| kurallar | `kurallar.md`. SessionStart hook'u (`baglam.py`) her oturumun başında bağlama ekler |
| ajanlar | `agents/`. Adları `ajan-sistemi:<ad>` olarak görünür |
| ajan dersleri | `${CLAUDE_PLUGIN_DATA}/projeler/<proje>/dersler/<ajan>.md`. SubagentStart hook'u ajan her açıldığında bağlamına ekler |
| yargıç kararları | `…/projeler/<proje>/degerlendirmeler.jsonl` |
| gelişim önerileri | `…/projeler/<proje>/oneriler.md`, `son-tur` |
| ölçümler | `…/projeler/<proje>/oturumlar/<oturum>.json` |
| projeye özel yeni skill/ajan | projenin `.claude/` klasörü, ama `.git/info/exclude` ile yerelde yok sayılır, commit'e girmez |

`${CLAUDE_PLUGIN_DATA}` genelde `~/.claude/plugins/data/ajan-sistemi-saruhangorkem/` olur.

## Döngü

1. **Dağıtım:** Ana model (Opus) işi ölçer. 1-2 dosyalık işi kendisi yapar, daha büyük işi en ucuz uygun ajana verir ve `🔀 Sub-agent:` satırıyla duyurur.
2. **Yargı:** Önemli çıktı yargic'a gider. 8/10 altı KALDI sayılır ve bir düzeltme turuna döner. Her karar `degerlendirmeler.jsonl`'e yazılır.
3. **Öğrenme:** Yargıç aynı ajanda aynı hatayı ikinci kez görürse o ajana "Yargıç dersi" yazar. Ajanlar da kendi öğrendiklerini `veri.py ders` ile kaydeder. Ajan başına en fazla 40 ders tutulur ve aynı ders iki kez yazılmaz.
4. **Gelişim:** Haftada bir (SessionStart "zamanı geldi" der) ya da `/ajan-sistemi:gelistir` ile gelistirici çalışır. [skill] maddeleri skill-ustasi'na gider, yargıç test eder. [proje] maddeleri onaysız uygulanmaz.

## Ölçüm

`olcum.py` her tur sonunda (Stop) ve her ajan bittiğinde (SubagentStop) çalışır:
- Kayıt dosyalarındaki (`<oturum>.jsonl`, `<oturum>/subagents/*.jsonl`) her API isteğinin `usage` alanını okur. Bir yanıt birden çok satıra bölünebildiği için mesaj kimliğine göre tekilleştirir.
- Ana modeli, en çok çıktı üreten model olarak belirler.
- Ajan başına şunları hesaplar: gerçek maliyet, "ana modelde olsaydı" maliyeti (açılış yükü düşülmüş), tasarruf ve ana bağlamdan uzak tutulan token.
- Sadece SubagentStop'u görülmüş (bitmiş) ajanları ve sadece bir kez bildirir. Paralel biten ajanlar için dosya kilidi kullanır.
- Hata olursa sessizce çıkar; oturumu asla bloklamaz.

`/ajan-sistemi:olcum yayinla` README'deki `OLCUM` bloğunu sadece toplam sayılarla (proje adı olmadan) günceller.

## Sınırlar

- Bulut oturumları her seferinde yeni bir makinede başlar. Orada toplanan ders ve ölçümler oturum bitince kaybolur. Birikim için yerel oturum kullan.
- Tasarruf tahmini temkinlidir: ana bağlamın küçük kalmasının sonraki turlara kazandırdığı ek tasarruf sayılmaz.
- Eklenti ajanları `mcpServers` taşıyamaz. Bu yüzden tarayıcıyla test yapan ajan `ekler/site/agents/` altında, gerektiğinde projeye elle eklenmek üzere duruyor.
