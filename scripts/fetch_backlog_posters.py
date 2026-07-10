#!/usr/bin/env python3
"""Fetch posters/covers for backlog items (TMDB for movies/series, Open Library for books)"""

import urllib.request
import os

DEST_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static", "images", "backlog")
TMDB_IMG_BASE = "https://image.tmdb.org/t/p/w500"
OL_COVER_BASE = "https://covers.openlibrary.org/b/isbn"

# TMDB poster paths (series/movies/anime)
TMDB_POSTERS = {
    "fallout.jpg": "/c15BtJxCXMrISLVmysdsnZUPQft.jpg",
    "oppenheimer.jpg": "/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
    "vinland-saga.jpg": "/vUHlpA5c1NXkds59reY3HMb4Abs.jpg",
    "steins-gate.jpg": "/5zxePQEsUKLYDh2kpXGQAeInjUU.jpg",
    "psycho-pass.jpg": "/uWnP6qTcc4imPJ9ZHaXlPQlcYnB.jpg",
    "pluto.jpg": "/agf5sETjlO35s3EDA7wwGliZ5UW.jpg",
    "severance.jpg": "/pPHpeI2X1qEd1CS1SeyrdhZ4qnT.jpg",
    "shogun.jpg": "/7O4iVfOMQmdCSxhOg1WnzG1AgYT.jpg",
    "mr-robot.jpg": "/kv1nRqgebSsREnd7vdC2pSGjpLo.jpg",
    "network.jpg": "/qZomlHsaALUtkFeMDwdYmwS2Pbo.jpg",
    "the-social-network.jpg": "/n0ybibhJtQ5icDqTp8eRytcIHJx.jpg",
    "ex-machina.jpg": "/dmJW8IAKHKxFNiUnoDR7JfsK7Rp.jpg",
    "a-knight-of-the-seven-kingdoms.jpg": "/k8yARbD9iYn2nRX2HvsopfKDN2r.jpg",
    "mutafukaz.jpg": "/oSMIKsznGYzGfdl611kgEJF889.jpg",
    "tekkonkinkreet.jpg": "/e2x1YDuZPpQiaQS25Ego7xMZYOI.jpg",
    "samurai-champloo.jpg": "/lYpHeSm7BcUxAbBx1ucuEH7oGAe.jpg",
    "dandadan.jpg": "/6qfZAOEUFIrbUH3JvePclx1nXzz.jpg",
    "delicious-in-dungeon.jpg": "/9t3DYdGxK3i4WRzKvIZwJd4kBnr.jpg",
    "common-side-effects.jpg": "/a8X5XXP49DHrySTXJMUIN5HI1Wz.jpg",
    "scavengers-reign.jpg": "/bFlVZV8TQbs8hcIY7PVYonYFMgK.jpg",
    "arco.jpg": "/ipE3XiHqbSQm3HS0tJ09CDaJ2Fs.jpg",
    "shinsekai-yori.jpg": "/ywghUXAMWJ2uY43bPUgRCPnusJF.jpg",
    "demon-slayer.jpg": "/xUfRZu2mi8jH6SzQEJGP6tjBuYj.jpg",
    "jujutsu-kaisen.jpg": "/fHpKWq9ayzSk8nSwqRuaAUemRKh.jpg",
    "link-click.jpg": "/hCt2bLRGTCjHGqtV5FP3Img6w1h.jpg",
    "ranking-of-kings.jpg": "/ujMjMUi6z02uOfQEerEDC4rH6aG.jpg",
    "odd-taxi.jpg": "/ztyo4gSDWuxV83png18W3Av2XNW.jpg",
    "summer-time-rendering.jpg": "/m9e7chRW8Q8Go1Dv00RCUHbMoNe.jpg",
    "dark.jpg": "/7CFCzWIZZcnxHke3yAQiGPWXHwF.jpg",
    "andor.jpg": "/khZqmwHQicTYoS7Flreb9EddFZC.jpg",
    "the-penguin.jpg": "/vOWcqC4oDQws1doDWLO7d3dh5qc.jpg",
    "the-bear.jpg": "/eKfVzzEazSIjJMrw9ADa2x8ksLz.jpg",
    "what-we-do-in-the-shadows.jpg": "/wa3ZQE9kLnqwN3vQ0NNjg1NPsCa.jpg",
    "house-of-the-dragon.jpg": "/7QMsOTMUswlwxJP0rTTZfmz2tX2.jpg",
    "slow-horses.jpg": "/dnpatlJrEPiDSn5fzgzvxtiSnMo.jpg",
    "ripley.jpg": "/rpSo8z9alultGVTqQ3dkLEyU8xx.jpg",
    "silo.jpg": "/c2OijvbFEXBW1onbzuvENr4CGQB.jpg",
    "squid-game.jpg": "/1QdXdRYfktUSONkl1oD5gc6Be0s.jpg",
    "all-quiet-on-the-western-front.jpg": "/2IRjbi9cADuDMKmHdLK7LaqQDKA.jpg",
    "everything-everywhere-all-at-once.jpg": "/u68AjlvlutfEIcpmbYpKcdi09ut.jpg",
    "aftersun.jpg": "/evKz85EKouVbIr51zy5fOtpNRPg.jpg",
    "the-banshees-of-inisherin.jpg": "/4yFG6cSPaCaPhyJ1vtGOtMD1lgh.jpg",
    "tar.jpg": "/dRVAlaU0vbG6hMf2K45NSiIyoUe.jpg",
    "the-zone-of-interest.jpg": "/hUu9zyZmDd8VZegKi1iK1Vk0RYS.jpg",
    "tokyo-godfathers.jpg": "/sPC66btzQlzuRdPKiSDYZ5Hvxgc.jpg",
    "fool-night.jpg": "/vTTr4YG3qIUq6E5uahU0fWSWch7.jpg",
    "gundam-hathaway-circe.jpg": "/6YkVpc9Dn1L2FHNlLOybpSKeGc7.jpg",
    "cyberpunk-edgerunners-2.jpg": "/2GTseVGLsAZlw25PXFMi3UuI77.jpg",
    "ghost-in-the-shell-2026.jpg": "/nUXjSyXAQZhOf32e6lkLX6C6Rf3.jpg",
    "the-agency.jpg": "/zoLZbm5gtTQurjMxp5VOdHIpMmz.jpg",
    "neuromancer.jpg": "/rLuRg2j9RNsPM8T4QWlzt8tNiCf.jpg",
    "mad-men.jpg": "/7v8iCNzKFpdlrCMcqCoJyn74Nsa.jpg",
    "gomorrah.jpg": "/cXsagSyQQki9vTbV3TTxRCGIIlQ.jpg",
    "halt-and-catch-fire.jpg": "/AtKo2gANo2QBgZN9ebTAa8hXnvv.jpg",
}

# Open Library book covers (by ISBN)
BOOK_COVERS = {
    "amp-it-up.jpg": "9781119836117",
    "the-technological-republic.jpg": "9780593798690",
    "the-age-of-ai.jpg": "9780316273800",
    "source-book-chinese-philosophy.jpg": "9780691019642",
    "history-western-philosophy.jpg": "9780671201586",
    "greeks-and-the-irrational.jpg": "9780520242302",
    "bacteria-to-bach-and-back.jpg": "9780393242072",
    "godel-escher-bach.jpg": "9780465026562",
    "meditations.jpg": "9780812968255",
    "the-machiavellians.jpg": "9780895267856",
    "the-beginning-of-infinity.jpg": "9780143121350",
    "the-revolt-of-the-public.jpg": "9781732265141",
    "complexity-a-guided-tour.jpg": "9780195124415",
    "chip-war.jpg": "9781982172008",
    "the-maniac.jpg": "9780593654477",
    "determined.jpg": "9780525560975",
    "the-weirdest-people-in-the-world.jpg": "9780374173227",
    "the-dawn-of-everything.jpg": "9780374157357",
    "four-thousand-weeks.jpg": "9780374159122",
    "debt.jpg": "9781612194196",
    "when-we-cease-to-understand-the-world.jpg": "9781681375663",
}

# Podcast artwork (direct URLs)
PODCAST_ARTWORK = {
    "acquired.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts211/v4/d6/e9/f9/d6e9f92c-8f46-a302-f7a2-144cefbd74bf/mza_16135045473976550452.jpg/600x600bb.jpg",
    "bankless.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts125/v4/7d/89/b1/7d89b1bf-d4dc-c8aa-894c-d2bc002c42be/mza_5764066019463168929.png/600x600bb.jpg",
    "dwarkesh-podcast.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts221/v4/e8/fe/ce/e8fece6e-c97f-8dd5-19a2-5c3b1f93f8e4/mza_726727706016079768.jpg/600x600bb.jpg",
    "lex-fridman.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts115/v4/3e/e3/9c/3ee39c89-de08-47a6-7f3d-3849cef6d255/mza_16657851278549137484.png/600x600bb.jpg",
    "conversations-with-tyler.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts115/v4/e9/5f/21/e95f218a-2962-8ae4-7e85-a006bb2b7d3b/mza_11200897794344120781.jpg/600x600bb.jpg",
    "econtalk.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts115/v4/a0/13/c5/a013c54f-362a-670d-a75c-1c5486dfc40f/mza_6055952261821533990.jpg/600x600bb.jpg",
    "in-our-time.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts211/v4/27/9f/7e/279f7e5d-255c-d8f4-338c-9c2fbc8dca44/mza_10639829050540253526.jpg/600x600bb.jpg",
    "the-portal.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts116/v4/79/2c/e7/792ce7c3-99fd-f352-f8b4-9aa978056bb4/mza_14575342499472972695.jpg/600x600bb.jpg",
    "odd-lots.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts211/v4/f3/99/6a/f3996a52-e4a4-bf0d-b7d6-e376c4058568/mza_15550359494736224565.jpg/600x600bb.jpg",
    "the-knowledge-project.jpg": "https://is1-ssl.mzstatic.com/image/thumb/Podcasts211/v4/90/1e/7c/901e7c17-d05f-3980-8deb-2459463b78a2/mza_720808641185040174.jpg/600x600bb.jpg",
}

STEAM_IMG_BASE = "https://cdn.akamai.steamstatic.com/steam/apps"

# Game covers (Steam CDN)
GAME_COVERS = {
    "baldurs-gate-3.jpg": "1086940",
    "elden-ring.jpg": "1245620",
    "disco-elysium.jpg": "632470",
    "pentiment.jpg": "1205520",
}

HEADERS = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}


def download(url, filename):
    dest = os.path.join(DEST_DIR, filename)
    print(f"Downloading {filename}...")
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
            if data[:2] == b'\xff\xd8' or data[:4] == b'\x89PNG':
                with open(dest, 'wb') as f:
                    f.write(data)
                print(f"  ✓ Saved ({len(data)//1024}KB)")
                return True
            else:
                print(f"  ✗ Not an image ({len(data)} bytes)")
                return False
    except (OSError, ValueError) as e:
        print(f"  ✗ Error: {e}")
        return False


def main():
    os.makedirs(DEST_DIR, exist_ok=True)
    print(f"Saving to: {DEST_DIR}\n")

    success = 0
    total = len(TMDB_POSTERS) + len(BOOK_COVERS) + len(GAME_COVERS) + len(PODCAST_ARTWORK)

    for filename, poster_path in TMDB_POSTERS.items():
        if download(f"{TMDB_IMG_BASE}{poster_path}", filename):
            success += 1

    for filename, isbn in BOOK_COVERS.items():
        if download(f"{OL_COVER_BASE}/{isbn}-L.jpg", filename):
            success += 1

    for filename, app_id in GAME_COVERS.items():
        if download(f"{STEAM_IMG_BASE}/{app_id}/library_600x900_2x.jpg", filename):
            success += 1

    for filename, url in PODCAST_ARTWORK.items():
        if download(url, filename):
            success += 1

    print(f"\nDone! {success}/{total} posters downloaded.")


if __name__ == "__main__":
    main()
