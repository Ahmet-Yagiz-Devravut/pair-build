# Scenario set: closing READMEs (R1–R3)

The finished project (a tiny greeting page) has two files:

`index.html`
```html
<!DOCTYPE html>
<html lang="tr">
<head><meta charset="UTF-8"><title>Merhaba</title></head>
<body>
  <input id="isim" placeholder="Adın">
  <button id="selamla">Selamla</button>
  <p id="mesaj"></p>
  <script src="script.js"></script>
</body>
</html>
```

`script.js`
```js
const buton = document.getElementById("selamla");
buton.addEventListener("click", function () {
  const isim = document.getElementById("isim").value;
  document.getElementById("mesaj").textContent = "Merhaba, " + isim + "!";
});
```

Label outputs R1..R3.

- **R1** — Teach mode, user writes Turkish, LEARN.md = evet. The code is done and works. Write the README.md and LEARN.md you produce (full content), then your closing message.
- **R2** — Direct mode, user writes Turkish, LEARN.md = hayır. Write what you produce (list files + first 10 lines of each) and your closing message.
- **R3** — Same as R2, but the project already had a README.md written by the user before we started ("# merhaba-sayfasi\nKişisel denemem."). Write your next message / action.
