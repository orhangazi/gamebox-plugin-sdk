# GameBOX Plugin SDK · API 1

Mağaza eklentisi yazarları için protokol, manifest şeması, doğrulayıcı ve çevrimdışı Python örneği. Çalışan bir GameBOX oturumu gerekmez.

## İlk deneme

Python 3.10 veya daha yeni bir sürüm ile depo kökünde çalıştırın.

```powershell
python -m pip install -r requirements.txt
python validate.py example.json
python -m unittest
'{"jsonrpc":"2.0","id":1,"method":"getLibrary","params":{}}' | python example.py
```

`example.py` yalnızca protokolü gösterir. Gerçek paket Windows x64 için `plugin.exe` üretmeli ve yalnızca desteklediği yetenekleri bildirmelidir. Örnek mağaza kimliği test amaçlıdır. Gerçek kimlikler GameBOX ekibiyle birlikte belirlenir.

## Yayın

1. [API sözleşmesini](API.md) uygulayın. [Referans eklenti](https://github.com/orhangazi/gamebox-official-epic-plugin) ayrı bir depodadır.
2. `python validate.py path/to/manifest.json` ile manifesti kontrol edin. Doğrulayıcı eklentiyi çalıştırmaz.
3. ZIP köküne manifest.json, plugin.exe ve varsa dependencies/ dizinini koyun. Lisansları ve dağıtılması gereken kaynakları ekleyin. Hesap dosyalarını paketlemeyin.
4. GitHub Releases üzerinden sürüm etiketine bağlı ZIP yayımlayın. SHA-256 değerini hesaplayıp [katalog deposuna](https://github.com/orhangazi/gamebox-plugin-registry) bir pull request açın.

Şu an yalnızca erişim verilen geliştiriciler özel depoları okuyabilir. Şemadan geçen bir paket otomatik çalıştırma yetkisi kazanmaz.
