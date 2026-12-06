<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" alt="pair-build: Claude ile birlikte yaz, Claude'a yazdırma" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="Lisans: MIT" src="https://img.shields.io/badge/license-MIT-0F7B6C?style=flat-square"></a>
  <a href="https://docs.claude.com/en/docs/claude-code/plugins"><img alt="Claude Code eklentisi" src="https://img.shields.io/badge/Claude_Code-plugin-6E56CF?style=flat-square"></a>
  <img alt="Sürüm 0.1.0" src="https://img.shields.io/badge/version-0.1.0-59636E?style=flat-square">
  <a href="CONTRIBUTING.md"><img alt="PR'lar açık" src="https://img.shields.io/badge/PRs-welcome-0F7B6C?style=flat-square"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Türkçe</b>
</p>

---

**pair-build**, Claude'un bir projeyi seninle *nasıl* yazdığını değiştiren bir [Claude Code](https://docs.claude.com/en/docs/claude-code) eklentisi. Claude bitmiş bir uygulamayı klasörüne bırakıp gitmez; projeyi **seninle birlikte** yazar. Öğrenmek istersen satır satır öğretir. Sadece bitsin istersen her adımda onayını alarak adım adım yazar. Sonunda GitHub'a hazır bir `README.md` ve istersen sade dilde bir `LEARN.md` yazar, hem de **senin** dilinde.

Amaç şu: proje bittiğinde gönül rahatlığıyla *"Bunu Claude ile birlikte yazdım"* diyebilmen ve ne yazdığını anlaman.

## İçindekiler

- [Özellikler](#özellikler)
- [Hızlı başlangıç](#hızlı-başlangıç)
- [Nasıl çalışır](#nasıl-çalışır)
- [Örnek](#örnek)
- [SSS](#sss)
- [Yol haritası](#yol-haritası)
- [Katkı](#katkı)

## Özellikler

| Özellik | Ne yapar |
|---|---|
| **Kod yazmadan önce sorar** | İlk satırdan önce iki soru sorar: *LEARN.md ister misin? Yazarken her satırı anlatayım mı?* |
| **Uyarlanabilir öğretim** | Kod yaklaşık 10 satırlık parçalarla yazılır. Seviyene göre Claude anlatır, karar vermeni ister ya da kodu sana yazdırır. |
| **Adım adım yazım** | Direkt modda bile Claude projenin tamamını bir anda yazmaz. Plan yapar, bir adımı yazar, sonucu gösterir ve onayını bekler. |
| **İki README** | GitHub için `README.md`, henüz kod bilmeyen birine projeyi anlatan `LEARN.md`. LEARN.md'de bir sözlük ve alıştırmalar da var. |
| **Senin dilin** | Skill İngilizce yazılmıştır, ama Claude seninle senin dilinde konuşur ve her dosyayı o dilde yazar. |
| **Kaldığın yerden devam** | İlerleme `.pair-build/progress.md` dosyasında tutulur. Bugün bırakıp yarın devam edebilirsin. |
| **Superpowers ile uyumlu** | [Superpowers](https://github.com/obra/superpowers) kuruluysa direkt mod planlamayı ona bırakır. |

## Hızlı başlangıç

**1. Kur** (Claude Code içinde):

```
/plugin marketplace add Ahmet-Yagiz-Devravut/pair-build
/plugin install pair-build@pair-build
```

<details>
<summary>Elle kurulum (sadece skill)</summary>

`skills/pair-build` klasörünü `~/.claude/skills/` içine kopyala. Skill tek başına da çalışır; sadece `/pair-build` komutu olmaz.

</details>

**2. Yeni bir şey iste:**

```
bana bir bahşiş hesaplayıcı yap
```

Ya da doğrudan başlat:

```
/pair-build tarayıcıda çalışan bir yılan oyunu
```

pair-build sadece yeni bir şey yaparken devreye girer. Hata düzeltme, küçük değişiklik, kod inceleme ve sorularda Claude her zamanki gibi çalışır.

## Nasıl çalışır

```mermaid
flowchart TD
    A["Sen: bana X yap"] --> B{"İki soru"}
    B -->|"Her satırı anlat"| T["Öğretmen modu"]
    B -->|"Sen yaz"| D["Direkt mod"]
    T --> TA["a · Claude yazar<br/>ve anlatır"]
    TA --> TB["b · Sen karar verirsin,<br/>Claude yazar"]
    TB --> TC["c · Sen yazarsın,<br/>Claude kontrol eder"]
    D --> DS["Plan → bir adım →<br/>sonuç → onayın"]
    TC --> R["README.md<br/>+ LEARN.md"]
    DS --> R
```

### Öğretmen modu

Kod yaklaşık 10 satırlık parçalar halinde yazılır. Nasıl katılacağın seviyene bağlıdır ve öğrendikçe değişir:

| Stil | Ne olur | Kimler buradan başlar |
|---|---|---|
| **a · Göster ve anlat** | Claude parçayı yazar, her satırı sıfırdan anlatır, sonra kısa bir kontrol sorusu sorar. | Hiç kod yazmamış olanlar |
| **b · Önce sor, sonra yaz** | Claude yazmadan önce *sana* bir soru sorar ya da karar bırakır ("buton ne yazsın?"). Sonra senin istediğin gibi yazar ve anlatır. | Birkaç doğru cevaptan sonra |
| **c · Sen yaz** | Claude ne yapılacağını anlatır, kodu sen yazarsın. Claude kontrol eder, hataları nazikçe ve nedenini açıklayarak düzeltir. | Biraz kod bilenler |

c stilinde aynı parçada iki kez takılırsan Claude o parçayı b stiliyle yapar, sonra c'ye geri döner. Kimse azarlanmaz. b ve c stilinde her parçada senin verdiğin en az bir gerçek karar ya da yazdığın en az bir satır bulunur. Böylece "birlikte yazdık" sözü doğru kalır.

### Direkt mod

Kodu Claude yazar, ama asla tek seferde değil. Kısa bir plan gösterir, sonra her adımı tek satırlık bir *ne ve neden* açıklamasıyla yapar, sonucu gösterir ve onayını bekler. Modlar arasında istediğin an geçebilirsin ("gerisini sen yaz", "dur, bunu anlat").

### Sonunda

| Dosya | Kimin için | İçerik |
|---|---|---|
| `README.md` | GitHub ziyaretçileri | Özellikler, kurulum, kullanım, proje yapısı, kullanılan teknolojiler, lisans, emeği geçenler |
| `LEARN.md` *(isteğe bağlı)* | Kod öğrenenler | Projenin ne yaptığı gündelik dille, parçaların nasıl birleştiği, dosya dosya açıklama, sözlük, alıştırmalar |
| `README.en.md` *(isteğe bağlı)* | Dünyanın geri kalanı | README başka bir dildeyse önerilen İngilizce kopya |

## Örnek

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/demo-dark.svg">
    <img src="assets/demo-light.svg" alt="Öğretmen modundan örnek konuşma: iki açılış sorusu, satır satır anlatılan ilk parça, ardından kullanıcıya bırakılan bir karar" width="760">
  </picture>
  <br>
  <sub>Öğretmen modunun akışını gösteren örnek bir konuşma. Claude sen hangi dilde yazarsan o dilde cevap verir; Türkçe yazarsan Türkçe.</sub>
</p>

## SSS

<details>
<summary><b>Beni yavaşlatır mı?</b></summary>

Öğretmen modu bilerek daha yavaştır, çünkü öğreniyorsun. Direkt mod adımlar arasına sadece kısa bir onay ekler. İstediğin an direkt moda geçebilirsin.

</details>

<details>
<summary><b>Her istekte iki soru mu soracak?</b></summary>

Hayır. Sadece yeni bir şey yaparken devreye girer: bir proje, bir uygulama, bir araç ya da büyükçe bir özellik. Hata düzeltme, küçük değişiklik, kod inceleme ve sorular her zamanki gibi çalışır.

</details>

<details>
<summary><b>Hangi dilleri destekliyor?</b></summary>

Claude'un konuştuğu her dili. İlk isteğinin dili kaydedilir. Kısa bir "ok" yazman ya da İngilizce bir hata mesajı yapıştırman dili değiştirmez.

</details>

<details>
<summary><b>Projemde zaten bir README varsa?</b></summary>

pair-build onun üzerine sormadan yazmaz. Önce sorar ve varsayılan olarak yaptığın şey için ayrı bir bölüm ekler.

</details>

<details>
<summary><b>Superpowers gerekli mi?</b></summary>

Hayır, pair-build tek başına çalışır. Superpowers kuruluysa direkt mod planlamayı ona bırakır. Öğretmen modunu ise her zaman pair-build yönetir.

</details>

<details>
<summary><b>Yarın devam edebilir miyim?</b></summary>

Evet. Aynı klasörü açıp "devam edelim" demen yeterli. Claude `.pair-build/progress.md` dosyasını okur ve aynı parçadan, aynı mod ve stille devam eder. `.pair-build/` klasörünü `.gitignore` dosyana eklemeyi unutma; Claude da bunu önerir.

</details>

## Yol haritası

- [ ] Gerçek bir oturumdan kaydedilmiş demo GIF'i
- [ ] `tests/scenarios/` için daha fazla davranış senaryosu (daha çok dil, daha çok proje türü)
- [ ] Öğretmen modunun sonunda isteğe bağlı küçük bir sınav
- [ ] Bu README'nin başka dillere çevirileri

Fikirlerini bekliyoruz. [Issue aç](https://github.com/Ahmet-Yagiz-Devravut/pair-build/issues/new/choose).

## Proje yapısı

```
.claude-plugin/          eklenti ve marketplace tanımları, ikon
skills/pair-build/
  SKILL.md               ana akış: sorular → mod → kapanış
  teach-mode.md          uyarlanabilir a / b / c öğretimi
  direct-mode.md         adım adım yazım, Superpowers'a devir
  readme-templates.md    README.md ve LEARN.md şablonları
commands/pair-build.md   /pair-build komutu
tests/                   yapısal kontroller ve davranış senaryoları
assets/                  README görselleri (scripts/make_assets.py üretir)
```

## Katkı

Hata bildirimleri, yeni davranış senaryoları, çeviriler ve metin iyileştirmeleri memnuniyetle karşılanır. Ayrıntılar [CONTRIBUTING.md](CONTRIBUTING.md) dosyasında. Pull request açmadan önce şunu çalıştır:

```
python tests/check.py
```

## Lisans

[MIT](LICENSE) © 2026 Ahmet-Yagiz-Devravut
