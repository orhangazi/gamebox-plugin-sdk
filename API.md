# GameBOX Plugin API 1

GameBOX her istek için bir süreç açar. stdin ve stdout UTF-8, satır başına tek JSON-RPC 2.0 mesajı kullanır. stdout günlükler için kullanılmaz. Süreç, isteğin sayısal kimliğini koruyan tek bir sonuç döndürür ve başarıda 0 koduyla çıkar. Hatalarda `{"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Unsupported method"}}` biçimini kullanın. Gizli verileri yanıtlara veya günlüklere yazmayın.

GameBOX, eklentiye ayrılan veri klasörünü `GAMEBOX_PLUGIN_DATA` ile iletir. Hesap ismi yerine kalıcı mağaza kimliğini kullanın. Kimlik doğrulamadan ve sahipliği kontrol etmeden bir oyunu kurmayın.

| Metot | Parametre veya sonuç |
|---|---|
| initialize | apiVersion, account, installed ve gerekiyorsa HTTPS loginUrl döner |
| getAccount, getInstalledGames | account ve installed döner |
| authenticate | Geçici code alır. Sonuçta yalnızca hesap kimliğini ve kurulum durumunu verir |
| logout | Eklentinin kendi oturumunu kapatır. Oyunlar korunur |
| getLibrary | account ve games dizisini döndürür. Her satır app_id ve name içerir. external_uid isteğe bağlıdır |
| getDownloadSize | account ve gameId alır. bytes döner |
| launch, uninstall | account ve gameId alır. Kaldırma sonrasında installed güncellenir |
| install, verify, resumeDownload | account, gameId, downloadId, installPath ve repair alır. Kurulum tamamlandığında installed döner |

Kurulum sözlüğü örneği `{"installed":{"demo-1":{"path":"D:/Games/Demo","bytes":1000}}}`. Oyun kimlikleri ve downloadId dizgedir. Ağ gerektirmeyen yerel işlemler 3 saniye içinde tamamlanmalıdır.

İndirmelerde kontrol kanalı açık kalır. İlerleme bildirimleri istek kimliği içermez.

```json
{"jsonrpc":"2.0","method":"downloadProgress","params":{"downloadId":"42","progress":50,"downloadedBytes":500,"totalBytes":1000,"speedBytes":25,"status":"downloading"}}
```

progress 0 ile 100 arasında, speedBytes bayt/saniye cinsindendir. remainingBytes yalnızca kalan işi, absoluteBytes tüm dosyayı ölçer. GameBOX duraklatma veya iptal için aynı kanala pauseDownload veya cancelDownload bildirimi gönderir. params.downloadId geçerli işi göstermelidir. Eklenti yardımcı süreci durdurup ilk isteğe `{"stopped":true}` sonucunu verir. GameBOX duraklatılmış işi SQL içinde tutar ve devam ettirirken yeni bir süreç açar.
