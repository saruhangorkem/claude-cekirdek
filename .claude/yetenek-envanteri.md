# Yetenek envanteri
| ad | tür | kapsam | neden kuruldu | tarih | son kullanım | token maliyeti | not |
|---|---|---|---|---|---|---|---|
| cekirdek.md | rules (CLAUDE.md yerine) | çekirdek → tüm projeler | Orkestrasyon, token ve güvenlik kuralları | 2026-11-08 | — | 688 (ölçüldü) | Projenin kendi CLAUDE.md'si ayrı kalır |
| hafif-isci | ajan (haiku) | çekirdek → tüm projeler | Mekanik işler | 2026-11-08 | — | 53 | |
| kod-yazici | ajan (sonnet) | çekirdek → tüm projeler | Net kod işi | 2026-11-08 | — | 39 | |
| kod-inceleyici | ajan (sonnet) | çekirdek → tüm projeler | Kod incelemesi | 2026-11-08 | — | 41 | |
| mimar | ajan (opus) | çekirdek → tüm projeler | Mimari, zor hata | 2026-11-08 | — | 33 | |
| arastirmaci | ajan (sonnet) | çekirdek → tüm projeler | Web/doküman araştırması | 2026-11-08 | — | 40 | MCP yok |
| tarayici-testci | ajan (sonnet) + ajana özel MCP | sadece siteler (`--site`) | Gerçek tarayıcıda test | 2026-11-08 | — | ana oturumda ~25 token | `@playwright/mcp@0.0.84` (Microsoft, Apache-2.0), sabit sürüm |
| test-filtre.sh | PreToolUse hook | çekirdek → tüm projeler | Test çıktısını kısaltma | 2026-11-08 | — | 0 | Çıkış kodu korunuyor (test edildi) |
| oturum-basi.sh | SessionStart hook | proje başına | Bulutta araç kurulumu | 2026-11-08 | — | 0 | Sadece CLAUDE_CODE_REMOTE=true iken |
| cekirdek-senkron.sh | betik | çekirdek | Çekirdeği projelere kopyalama | 2026-11-08 | — | 0 | |
| commit-commands | plugin | proje (sadece Mac) | Commit/PR akışı | 2026-11-08 | — | ~100 | `@anthropic-plugin-directory` 1.0.1; bulutta yüklenmez |
| claude-md-management | plugin | proje (sadece Mac) | CLAUDE.md bakımı | 2026-11-08 | — | ~160 | `@anthropic-plugin-directory` 1.0.0; bulutta yüklenmez |
| yetenek-avcisi | ajan (sonnet) | çekirdek → tüm projeler | Eksik yeteneği bulup güvenlik kontrolüyle önerme | 2026-11-08 | — | ~45 | Kurmaz, sadece rapor verir |
| token-denetimi | skill (elle, `/token-denetimi`) | hesap (claude.ai → Skills) | Aylık bağlam ve envanter denetimi | 2026-11-08 | — | 0 (disable-model-invocation) | Kaynak: hesap-skilleri/token-denetimi; zip yerelde üretilir |
| graphify (graphifyy) | CLI + skill | — | ERTELENDİ | 2026-11-08 | — | — | debate-engine 7 dosya/76 satır; fayda yok. Proje büyüyünce /token-denetimi'nde tekrar bak |
| yargic | ajan (opus, proje hafızası) | çekirdek → tüm projeler | Önemli çıktıları kabulden önce puanlar; dersleri ajan hafızalarına yazar | 2026-12-06 | — | ~45 | Kayıt: .claude/gelisim/degerlendirmeler.jsonl |
| skill-ustasi | ajan (sonnet, proje hafızası) | çekirdek → tüm projeler | Tekrar eden işi skill ya da uzman ajana çevirir | 2026-12-06 | — | ~40 | Yazdıklarını yargic test eder |
| gelistirici | ajan (sonnet, proje hafızası) | çekirdek → tüm projeler | Haftalık/`/gelistir` gelişim turu, öneri listesi | 2026-12-06 | — | ~50 | Çıktı: .claude/gelisim/oneriler.md |
| olcum.py | Stop + SubagentStop hook | çekirdek → tüm projeler | Model bazlı token/maliyet/tasarruf ölçümü, tur sonu bildirimi | 2026-12-06 | — | 0 | Çıktı: .claude/olcum/oturumlar/ |
| ajan-tetik.py | UserPromptSubmit hook | çekirdek → tüm projeler | "sub agent sistemini kullan" denince dağıtımı zorlar | 2026-12-06 | — | ~45 (sadece tetiklenince) | |
| /olcum, /gelistir | skill (elle) | çekirdek → tüm projeler | Rapor ve gelişim turu komutları | 2026-12-06 | — | 0 (disable-model-invocation) | |
