# Sub-agent sistemi: nasıl çalışır

Bu depo, Claude Code projelerinin ortak çekirdeği. `.claude/scripts/cekirdek-senkron.sh <proje>` ile her projenin `.claude/` klasörüne kopyalanır. Claude Code (Code sekmesi ya da terminal) o projede açıldığında her şeyi kendiliğinden yükler. Senin bir şey çağırman gerekmez.

## 1. Kim neyi yapar

| ajan | model | rolü |
|---|---|---|
| (ana oturum) | Opus | Yönetici: işi ölçer, dağıtır, sonuçları birleştirir |
| hafif-isci | Haiku | Arama, keşif, özet, format, komut. En ucuz işçi (Opus'tan ~40 kat ucuz) |
| kod-yazici | Sonnet | Yaklaşımı belli kod işi |
| arastirmaci | Sonnet | Web/doküman araştırması |
| kod-inceleyici | Sonnet | Riskli ya da çok dosyalı değişiklikte hata avı |
| mimar | Opus | Mimari ve zor hata (ucuzlatmaz, sadece bağlamı ayırır) |
| yetenek-avcisi | Sonnet | Eksik dış yetenek (skill/MCP/plugin) bulur, güvenlik kontrolüyle önerir, kurmaz |
| **yargic** | Opus | Önemli çıktıyı kabulden önce puanlar (8+/10 geçer), dersleri ajan hafızalarına yazar |
| **skill-ustasi** | Sonnet | Tekrar eden işi skill'e ya da projeye özel uzman ajana çevirir |
| **gelistirici** | Sonnet | Gelişim turu: ölçümleri, yargıç kararlarını, hafızaları okuyup öneri listesi çıkarır |

Projeye özel uzmanlar (ör. podcast'te pazarlama-stratejisti) proje deposunda durur. Senkron betiği onlara dokunmaz.

Yönlendirme kuralları `.claude/rules/cekirdek.md` dosyasında. Bu dosya her oturumda otomatik yüklenir. Ana model ajanları bu kurallara ve ajanların `description` satırlarına bakarak kendisi seçer.

## 2. Birbirini besleyen döngü

```
iş → uzman ajan → (önemliyse) yargic ──GEÇTİ──→ kabul
                         │ KALDI → düzeltme 1 tur
                         └─ ders → .claude/agent-memory/<ajan>/MEMORY.md   (ajan bir dahakine bilir)
                         └─ kayıt → .claude/gelisim/degerlendirmeler.jsonl

haftada bir ya da /gelistir:
gelistirici ← ölçümler + yargıç kayıtları + hafızalar
   ├─ [skill]   → skill-ustasi yazar → yargic test eder → .claude/skills/ ya da .claude/agents/
   ├─ [sistem]  → kullanılmayan ajan, yanlış model, şişmiş hafıza düzeltilir
   ├─ [proje]   → sana önerilir, onaysız uygulanmaz
   └─ [çekirdek]→ her projeye faydalıysa bu depoya taşınır, senkronla dağıtılır
```

**Ajanlar projeye göre nasıl uzmanlaşır?** `memory: project` alanı olan her ajanın `.claude/agent-memory/<ajan>/MEMORY.md` dosyası vardır. Claude Code bu dosyanın ilk 200 satırını (en fazla 25KB) ajanın sistem talimatına ekler. Ajan bu projede öğrendiği dersleri buraya yazar, yargıç da tekrar eden hataları buraya kural olarak ekler. Hafızalar git'e commit'lenir, yani bulut oturumları arasında kaybolmaz. Token için her hafıza 40 satırla sınırlı tutulur.

## 3. Ne zaman otomatik devreye girer

- **Her zaman:** 3 veya daha fazla dosya okuma, uzun çıktı ya da web araştırması gereken işler ajana gider. 1-2 dosyalık işi ana model kendisi yapar, çünkü her ajan açılışı talimatları ve CLAUDE.md'yi yeniden yükler. Bu yüzden küçük işte ajan açmak pahalıya gelir.
- **"sub agent sistemini kullan" dediğinde:** `ajan-tetik.py` hook'u bunu yakalar ve o istekte küçük işler dahil her şeyi dağıtır. "alt ajan", "ajanlara ver" gibi ifadeleri de tanır.
- **Görünürlük:** Ana model her devirde `🔀 Sub-agent: <ajan> (<model>) → <iş>` satırını yazar. Turun sonunda `olcum.py` da maliyet ve tasarrufu gösteren bir satır basar.

## 4. Ölçüm

`olcum.py` her tur sonunda (Stop) ve her ajan bittiğinde (SubagentStop) çalışır. Oturum kayıtlarındaki (`~/.claude/projects/.../<oturum>.jsonl` ve `<oturum>/subagents/*.jsonl`) her API isteğinin `usage` alanını okur. Aynı yanıt birden fazla satıra bölünmüş olabileceği için mesaj kimliğine göre tekilleştirir. Model bazında maliyeti hesaplayıp `.claude/olcum/oturumlar/<oturum>.json` dosyasına yazar.

**Tasarruf nasıl hesaplanıyor (temkinli):** Ajanın yaptığı iş, açılış yükü (ilk isteğin girdisi: talimat, CLAUDE.md, görev) düşülerek ana modelin fiyatıyla fiyatlanır. Bu tutardan ajanın gerçek maliyeti çıkarılır. Ana bağlamın küçük kalmasının sonraki turlara kazandırdığı ek tasarruf hesaba katılmaz, yani gerçek tasarruf genelde daha yüksektir. Opus ana oturumda Opus'lu bir ajan (mimar) açılışı yüzünden eksi çıkar. Bu bilerek böyle; o ajanın değeri tasarruf değil, bağlam izolasyonu.

Fiyatlar `.claude/olcum/fiyatlar.json` dosyasında (API liste fiyatı, USD / 1M token). Abonelikte kullanım limitleri kabaca aynı oranlarla düşer.

**Rapor:** `/olcum` komutu ya da `python3 .claude/scripts/olcum-rapor.py [--ozet] [--html rapor.html] [proje1 proje2 ...]`. Birden çok proje dizini verirsen birleşik rapor çıkar.

**Sınır:** Bulut oturumunda ölçüm dosyaları ancak commit'lenirse kalıcı olur. Kural ana modele bunları commit'e eklemesini söylüyor. Hiç commit atılmayan bir oturumun ölçümü kaybolur.

## 5. Dosya haritası

```
.claude/rules/cekirdek.md        yönlendirme + kalite döngüsü kuralları (her oturumda yüklenir)
.claude/agents/*.md              ajan tanımları
.claude/hooks/olcum.py           ölçüm (Stop, SubagentStop)
.claude/hooks/ajan-tetik.py      "sub agent sistemini kullan" tetikleyicisi (UserPromptSubmit)
.claude/hooks/test-filtre.sh     test çıktısını kısaltır (PreToolUse)
.claude/scripts/olcum-rapor.py   rapor
.claude/skills/olcum, gelistir   /olcum ve /gelistir komutları
.claude/olcum/fiyatlar.json      fiyat tablosu
.claude/gelisim/                 oneriler.md, degerlendirmeler.jsonl, son-tur  (projede birikir)
.claude/agent-memory/<ajan>/     ajan hafızaları (projede birikir)
```

## 6. Yeni projeye kurmak / güncellemek

```
CEKIRDEK_DIR=~/yol/claude-cekirdek bash ~/yol/claude-cekirdek/.claude/scripts/cekirdek-senkron.sh ~/projem   # site ise sonuna --site
```
Değişen dosyaların yedeği `.claude/yedek-YYYYMMDD/` klasörüne alınır. Projenin kendi dosyalarına (CLAUDE.md, hafızalar, ölçümler, gelişim kayıtları) dokunulmaz.
