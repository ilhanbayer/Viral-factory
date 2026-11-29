"""TR kanalına (İLGİNÇ BİLGİLER) YouTube Data API ile doğrudan yükleme (ücretsiz kota ~6 yükleme/gün).
29 Kas 2026: Metricool ücretsiz planı ayda yalnız 20 gönderi (ağ başına sayılıyor) yayınlıyor; YouTube'u buraya taşıyoruz.
Girdi: JSON liste [{tag, title, description, tags, publish_at(ISO, ops.), ai(bool), type: short|video}]
publish_at verilirse video 'private' yüklenir ve o saatte YouTube tarafından otomatik herkese açılır.
"""
import json
import os
import sys
import urllib.request

EXPECTED = "UCj4AqO637OZjnjqpXxdlmNQ"   # İLGİNÇ BİLGİLER (TR). İngilizce kanala ASLA yüklenmez.
REPO = "ilhanbayer/Viral-factory"


def main():
    items = json.loads(sys.argv[1])
    for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(k):
            print("HATA: gizli anahtar yok:", k)
            sys.exit(2)
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], client_id=os.environ["YT_CLIENT_ID"],
                        client_secret=os.environ["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token")
    yt = build("youtube", "v3", credentials=creds)
    res = {}
    os.makedirs("yt_tmp", exist_ok=True)
    for it in items:
        tag = it["tag"]
        rel = json.load(urllib.request.urlopen(f"https://api.github.com/repos/{REPO}/releases/tags/{tag}"))
        url = [a["browser_download_url"] for a in rel["assets"] if a["name"].endswith(".mp4")][0]
        fn = os.path.join("yt_tmp", tag + ".mp4")
        urllib.request.urlretrieve(url, fn)
        st = {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": bool(it.get("ai"))}
        if it.get("publish_at"):
            st["privacyStatus"] = "private"
            st["publishAt"] = it["publish_at"]
        body = {"snippet": {"title": it["title"][:100], "description": it.get("description") or rel.get("body", ""),
                            "tags": it.get("tags", []), "categoryId": "27", "defaultLanguage": "tr",
                            "defaultAudioLanguage": "tr"},
                "status": st}
        req = yt.videos().insert(part="snippet,status", body=body,
                                 media_body=MediaFileUpload(fn, chunksize=-1, resumable=True))
        resp = None
        while resp is None:
            _, resp = req.next_chunk()
        ch = resp["snippet"]["channelId"]
        print(f"YUKLENDI {tag} -> {resp['id']} kanal={ch} durum={resp['status'].get('privacyStatus')} "
              f"yayin={resp['status'].get('publishAt')}")
        res[tag] = {"id": resp["id"], "channel": ch, "publish_at": it.get("publish_at")}
        if ch != EXPECTED:
            print("!!! YANLIŞ KANAL: beklenen", EXPECTED, "— yüklemeler durduruldu")
            break
    old = {}
    if os.path.exists("uploads/yt_api.json"):
        old = json.load(open("uploads/yt_api.json"))
    old.update(res)
    json.dump(old, open("uploads/yt_api.json", "w"), ensure_ascii=False, indent=1)
    if any(v["channel"] != EXPECTED for v in res.values()):
        sys.exit(3)


if __name__ == "__main__":
    main()
