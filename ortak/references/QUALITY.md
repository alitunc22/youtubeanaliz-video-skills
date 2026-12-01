# Kalite kontrolü (teslimden önce)

1. **Testler:** `python -m unittest discover -s tests` komutu hatasız geçmeli.
2. **Lint:** Proje klasöründe `npx --yes hyperframes@0.8.173 lint` sonucu `0 errors` olmalı.
3. **Boşluk kontrolü:** Aşağıdaki komut, son karedeki bekleme dışında 0,3 sn'den uzun sessizlik bulmamalı.

   ```powershell
   ffmpeg -i renders/video.mp4 -af silencedetect=noise=-40dB:d=0.3 -f null -
   ```

4. **Görsel kontrol:** `npx --yes hyperframes@0.8.173 snapshot --at <her sahnenin ortası>` ile kareleri al ve bak.
   - Yazı taşmamalı ve öğeler üst üste binmemeli.
   - Her sahnede tek bir ana odak olmalı.
   - Renkler `STYLE.md` paletinden gelmeli.
5. **Ses:** İlk ve son sahneyi dinle. Türkçe karakterlerin doğru okunduğunu kontrol et (ı, ş, ğ).
6. **Özgünlük:**
   - Başka bir kanalın karakterini, logosunu, adını ya da görüntüsünü kullanma.
   - Bu skill bir tarz dilidir; kopya üretmez.
