---
name: gelistir
description: Run one improvement cycle of the sub-agent system (gelistirici -> skill-ustasi -> yargic) for this project.
disable-model-invocation: true
---
1. `🔀 Sub-agent: gelistirici (sonnet) → gelişim turu` yaz ve gelistirici ajanını çalıştır.
2. Gelen listedeki [skill] maddelerini (en fazla 2) skill-ustasi'na ver. Her sonucu yargic'a test ettir; KALDI ise bir kez düzelttir, yine olmazsa bırak ve not düş.
3. [sistem] maddelerinden küçük ve güvenli olanları (ajan açıklaması/modeli düzeltme, şişmiş MEMORY.md'yi sadeleştirme) uygula. Ajan silme gibi şeyleri önce sor.
4. [proje] ve [çekirdek] maddelerini kullanıcıya kısa bir liste olarak sun, onay iste.
5. Değişen `.claude/` dosyalarını commit'e dahil et.
