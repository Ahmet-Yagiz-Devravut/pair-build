<div align="center">

# 🤝 pair-build

**Yapay zekâ senin *yerine* yazmasın. Onunla *birlikte* yaz.**

Projeni **seninle birlikte** yazan bir Claude Code eklentisi. Öğrenmek istersen satır satır, sadece bitsin istersen adım adım ilerler. Sonunda GitHub'a hazır bir `README.md` ve sade dilde bir `LEARN.md` yazar, hem de **senin** dilinde.

[English](README.md) · [Kurulum](#kurulum) · [Nasıl çalışır](#nasıl-çalışır) · [Örnek](#örnek)

</div>

---

## Neden

Yapay zekâ koca bir uygulamayı tek mesajda yazabiliyor. Elinde senin yazmadığın, anlamadığın ve dürüstçe "benim" diyemediğin bir kod kalıyor.

**pair-build** bunu değiştiriyor. Claude tek satır yazmadan önce sana iki soru soruyor:

1. *"Projeyi parça parça anlatan ek bir README ister misin?"*
2. *"Her satırı neden ve nasıl yazdığımızı, birlikte yazarken basitçe anlatmamı ister misin?"*

Sonra projeyi **seninle birlikte** yazıyor. Böylece sonunda gönül rahatlığıyla şunu diyebiliyorsun: **"Bunu Claude ile birlikte yazdım."**

## Nasıl çalışır

### 🎓 Öğretmen modu: "evet, anlat"

Kod **yaklaşık 10 satırlık parçalar** halinde yazılır. Nasıl katılacağın senin seviyene göre değişir:

| Stil | Ne olur | Kimin için |
|---|---|---|
| **a. Göster ve anlat** | Claude parçayı yazar ve her satırı sıfırdan anlatır | Hiç bilmeyenler, ilk parçalar |
| **b. Önce sor, sonra yaz** | Claude önce *sana* bir soru sorar ya da karar bırakır, sonra senin kararınla yazar ve anlatır | Isınmaya başlayanlar |
| **c. Sen yaz** | Claude ne yapılacağını anlatır, kodu **sen** yazarsın, Claude kontrol edip hataları nazikçe düzeltir | Biraz kod bilenler |

Hiç kod yazmadın mı? **a** ile başlarsın, anladıkça **b**'ye, hazır olunca **c**'ye geçersin. Bir parçada iki kez takılırsan o parça **b** ile yapılır. Kimse azarlanmaz.

### ⚡ Direkt mod: "sen yaz"

Kodu Claude yazar, ama **asla tek seferde** değil. Önce kısa bir plan gösterir, sonra her adımı kısa bir *ne ve neden* açıklamasıyla yapar ve onayını bekler. [Superpowers](https://github.com/obra/superpowers) kuruluysa planlamayı ona devreder.

### 📄 Sonunda

- **`README.md`**: GitHub'a hazır, düzgün bir README (özellikler, kurulum, kullanım, yapı, emeği geçenler)
- **`LEARN.md`** *(isteğe bağlı)*: projenin tamamı, henüz kod bilmeyen biri için anlatılır. Bir sözlük ve "sırada ne var" alıştırmaları da içerir.
- İngilizce kopyası da olsun mu? Sorar ve `README.en.md` dosyasını yazar.

### 🌍 Senin dilin

Skill İngilizce yazılmış, ama **seninle senin dilinde konuşur ve her şeyi senin dilinde yazar**: Türkçe, Almanca, İspanyolca, Japonca, sen hangi dilde yazarsan.

### 💾 Kaldığın yerden devam

İlerlemen (mod, seviye, hangi parçada olduğun) `.pair-build/progress.md` dosyasında tutulur. Oturumu kapatıp ertesi gün devam edebilirsin.

## Kurulum

Claude Code içinde:

```
/plugin marketplace add Ahmet-Yagiz-Devravut/pair-build
/plugin install pair-build@pair-build
```

**Elle kurulum (sadece skill):** `skills/pair-build` klasörünü `~/.claude/skills/` içine kopyala.

## Kullanım

Claude'dan bir şey yapmasını iste, yeter:

```
bana bir hava durumu uygulaması yap
```

Ya da doğrudan başlat:

```
/pair-build tarayıcıda yılan oyunu
```

Hata düzeltme, küçük değişiklik ya da soru için devreye **girmez**. Sadece yeni bir şey yaparken çalışır.

## Örnek

> **Sen:** bana bir hesap makinesi yap
>
> **Claude:** Hadi birlikte yapalım! Tarayıcıda çalışan basit bir hesap makinesi öneriyorum. İki kısa soru:
> 1. Projeyi sade bir dille anlatan ek bir LEARN.md ister misin?
> 2. Her satırı neden ve nasıl yazdığımızı yazarken anlatayım mı, yoksa ben yazıp her adımı mı özetleyeyim?
>
> **Sen:** evet, anlat. hiç kod yazmadım
>
> **Claude:** *(1. parça, a stili)* İşte sayfanın iskeleti, yaklaşık 10 satır, her biri tek tek anlatılmış… Küçük soru: sence `id` ne işe yarıyor?
>
> *…birkaç parça sonra, b stili…*
>
> **Claude:** Sırada "+" butonu var. Yazmadan önce: tıklanınca ne olsun? Sen karar ver.

## Repo yapısı

```
.claude-plugin/        eklenti + marketplace tanımları
skills/pair-build/
  SKILL.md             ana akış: sorular → mod → kapanış
  teach-mode.md        uyarlanabilir a / b / c öğretimi
  direct-mode.md       adım adım yazım, Superpowers'a devir
  readme-templates.md  README.md + LEARN.md şablonları
commands/pair-build.md /pair-build komutu
tests/                 yapısal kontroller + davranış senaryoları
```

## Katkı

Issue ve PR'lar memnuniyetle karşılanır, özellikle README örneklerinin çevirileri ve `tests/scenarios/` için yeni davranış senaryoları. PR açmadan önce `python tests/check.py` çalıştır.

## Lisans

[MIT](LICENSE)
