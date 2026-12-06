---
name: gelistir
description: Run one improvement cycle of the sub-agent system (gelistirici -> skill-ustasi -> yargic) for the current project.
disable-model-invocation: true
---
1. `🔀 Sub-agent: gelistirici (sonnet) → gelişim turu` yaz ve `ajan-sistemi:gelistirici` ajanını çalıştır.
2. Gelen listedeki [skill] maddelerini (en fazla 2) skill-ustasi'na ver. Her sonucu yargic'a test ettir; KALDI ise bir kez düzelttir, yine olmazsa bırak ve not düş.
3. [sistem] maddelerinden küçük ve güvenli olanları uygula (ör. bir ajana ders yazmak). Ajan ya da skill silmeyi önce sor.
4. [proje] ve [eklenti] maddelerini kullanıcıya kısa bir liste olarak sun, onay iste.
