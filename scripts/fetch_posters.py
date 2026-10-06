#!/usr/bin/env python3
"""Fetch all poster/cover images for the screens and backlog pages.

This is the single source of truth for all poster images. Run:
    make fetch-posters
or:
    python3 scripts/fetch_posters.py [--force]

Sources:
  - Movies, series, anime: TMDB (https://image.tmdb.org)
  - Games: Steam CDN or LaunchBox
  - Books: Open Library (https://covers.openlibrary.org)
"""

import os
import sys
import urllib.request

STATIC_IMAGES_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "static", "images",
)
TMDB_IMG_BASE = "https://image.tmdb.org/t/p/w500"

# All posters/covers to fetch.
# Keys: path relative to static/images/ (e.g. "screens/the-godfather.jpg")
# Values:
#   - TMDB poster path starting with "/" (prepended with TMDB_IMG_BASE)
#   - Full URL for non-TMDB sources (Steam, LaunchBox, Open Library)
POSTERS = {
    # ================================================================
    # SCREENS — Anime
    # ================================================================
    "screens/attack-on-titan.jpg": "/hTP1DtLGFamjfu8WqjnuQdP1n4i.jpg",
    "screens/cowboy-bebop.jpg": "/xDiXDfZwC6XYC6fxHI1jl3A3Ill.jpg",
    "screens/berserk.jpg": "/48c5cdDOHCGzhH9V1qiIgptc5ma.jpg",
    "screens/ghost-in-the-shell-sac.jpg": "/6UH2vJryPpQp38noqvchu3uEeqX.jpg",
    "screens/ghost-in-the-shell.jpg": "/9gC88zYUBARRSThcG93MvW14sqx.jpg",
    "screens/akira.jpg": "/neZ0ykEsPqxamsX6o5QNUFILQrz.jpg",
    "screens/legend-of-the-galactic-heroes-die-neue-these.jpg": "/aOXYjnJqGYIELPEMg1shcPXBbhj.jpg",
    "screens/frieren.jpg": "/dqZENchTd7lp5zht7BdlqM7RBhD.jpg",

    # ================================================================
    # SCREENS — Animation
    # ================================================================
    "screens/rick-and-morty.jpg": "/WGRQ8FpjkDTzivQJ43t94bOuY0.jpg",
    "screens/arcane.jpg": "/fqldf2t8ztc9aiwn3k6mlX3tvRT.jpg",
    "screens/gravity-falls.jpg": "/my3IKg5kSCn1Swf07hewcZKJS3K.jpg",
    "screens/bojack-horseman.jpg": "/6JFWzlChcGgLiIUo2COgNlWGFKy.jpg",
    "screens/samurai-jack.jpg": "/ddZ7Q2WZ0xAHkVXYvcEgNGFgVkw.jpg",
    "screens/love-death-robots.jpg": "/vL5BQvXH96cJzmNK5n7QliQxy90.jpg",
    "screens/cyberpunk-edgerunners.jpg": "/7jSWOc6jWSw5hZ78HB8Hw3pJxuk.jpg",
    "screens/final-space.jpg": "/cf4chvwB40cEpsagSrRaEIqBFoG.jpg",
    "screens/daria.jpg": "/w1Z3VI1aunE4yy88USAhGGVdazo.jpg",

    # ================================================================
    # SCREENS — Movies: Crime & Drama
    # ================================================================
    "screens/the-godfather.jpg": "/3bhkrj58Vtu7enYsRolD1fZdja1.jpg",
    "screens/pulp-fiction.jpg": "/vQWk5YBFWF4bZaofAbv0tShwBvQ.jpg",
    "screens/city-of-god.jpg": "/k7eYdWvhYQyRQoU2TB2A2Xu2TfD.jpg",
    "screens/the-departed.jpg": "/nT97ifVT2J1yMQmeq20Qblg61T.jpg",
    "screens/oldboy.jpg": "/pWDtjs568ZfOTMbURQBYuT4Qxka.jpg",
    "screens/reservoir-dogs.jpg": "/xi8Iu6qyTfyZVDVy60raIOYJJmk.jpg",
    "screens/snatch.jpg": "/kJZoAHq1SLDdWjeNGtlHAnGpmFV.jpg",
    "screens/there-will-be-blood.jpg": "/fa0RDkAlCec0STeMNAhPaF89q6U.jpg",
    "screens/taxi-driver.jpg": "/lghfb8beej1aH9ML8QyeSixniom.jpg",
    "screens/the-wolf-of-wall-street.jpg": "/kW9LmvYHAaS9iA0tHmZVq8hQYoq.jpg",
    "screens/lock-stock-and-two-smoking-barrels.jpg": "/6pJB2t3MbQUy9m5pFIBHXLqnqNd.jpg",
    "screens/nueve-reinas.jpg": "/u2L4Foderu7SCPci5c3jsUfEJPP.jpg",
    "screens/the-irishman.jpg": "/mbm8k3GFhXS0ROd9AD1gqYbIFbM.jpg",
    "screens/the-girl-with-the-dragon-tattoo.jpg": "/8bokS83zGdhaXgN9tjidUKmAftW.jpg",
    "screens/zodiac.jpg": "/6YmeO4pB7XTh8P8F960O1uA14JO.jpg",
    "screens/once-upon-a-time-in-hollywood.jpg": "/8j58iEBw9pOXFD2L0nt0ZXeHviB.jpg",
    "screens/gangs-of-new-york.jpg": "/lemqKtcCuAano5aqrzxYiKC8kkn.jpg",

    # ================================================================
    # SCREENS — Movies: Sci-Fi & Thriller
    # ================================================================
    "screens/the-dark-knight.jpg": "/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
    "screens/inception.jpg": "/xlaY2zyzMfkhk0HSC5VUwzoZPU1.jpg",
    "screens/fight-club.jpg": "/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg",
    "screens/the-good-the-bad-and-the-ugly.jpg": "/bX2xnavhMYjWDoZp1VM6VnU1xwe.jpg",
    "screens/the-matrix.jpg": "/p96dm7sCMn4VYAStA6siNz30G1r.jpg",
    "screens/the-bourne-identity.jpg": "/aP8swke3gmowbkfZ6lmNidu0y9p.jpg",
    "screens/the-bourne-supremacy.jpg": "/jupG9sFT64YwM8PSkwkUD2wHcYD.jpg",
    "screens/the-bourne-ultimatum.jpg": "/15rMz5MRXFp7CP4VxhjYw4y0FUn.jpg",
    "screens/apocalypse-now.jpg": "/gQB8Y5RCMkv2zwzFHbUJX3kAhvA.jpg",
    "screens/gladiator.jpg": "/7GWRCDqOQv5riogrHjxJskf7K2i.jpg",
    "screens/django-unchained.jpg": "/7oWY8VDWW7thTzWh3OKYRkWUlD5.jpg",
    "screens/dune-part-two.jpg": "/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg",
    "screens/inglourious-basterds.jpg": "/7sfbEnaARXDDhKm0CZ7D7uc2sbo.jpg",
    "screens/full-metal-jacket.jpg": "/kMKyx1k8hWWscYFnPbnxxN4Eqo4.jpg",
    "screens/shutter-island.jpg": "/nrmXQ0zcZUL8jFLrakWc90IR8z9.jpg",
    "screens/dune-part-one.jpg": "/wihCaw9E6XGsHzzt6L1cqyY8KgF.jpg",
    "screens/sin-city.jpg": "/i66G50wATMmPrvpP95f0XP6ZdVS.jpg",
    "screens/drive.jpg": "/aTwsowqXI4JrN3Y6jUA9xASea5P.jpg",
    "screens/watchmen.jpg": "/zcKhFvSWvf0GIBcwqxHkMjLPqhE.jpg",
    "screens/the-assassination-of-jesse-james.jpg": "/ffVOu6srqlCfppp69sKfnydt27T.jpg",

    # ================================================================
    # SCREENS — Movies: Comedy & Indie
    # ================================================================
    "screens/the-big-lebowski.jpg": "/9mprbw31MGdd66LR0AQKoDMoFRv.jpg",
    "screens/the-grand-budapest-hotel.jpg": "/eWdyYQreja6JGCzqHWXpWHDrrPo.jpg",
    "screens/little-miss-sunshine.jpg": "/niNdhTpPHSgw22tK0PLjQMV640v.jpg",
    "screens/midnight-in-paris.jpg": "/4wBG5kbfagTQclETblPRRGihk0I.jpg",
    "screens/babel.jpg": "/bZByZbvU7u14WjoUJERqCRW9saN.jpg",
    "screens/blue-jasmine.jpg": "/nsj0RLRI10351uYMoAKPur6Derd.jpg",
    "screens/the-darjeeling-limited.jpg": "/oSW5OVXTulaIXcoNwJAp5YEKpbP.jpg",
    "screens/vicky-cristina-barcelona.jpg": "/ekAIg0GSbbHTH7y1GPgWj0brLTW.jpg",

    # ================================================================
    # SCREENS — Series
    # ================================================================
    "screens/band-of-brothers.jpg": "/zReEqSIxMjGAFcfEDi4lanQOV6R.jpg",
    "screens/the-wire.jpg": "/4lbclFySvugI51fwsyxBTOm4DqK.jpg",
    "screens/the-sopranos.jpg": "/57okJJUBK0AaijxLh3RjNUaMvFI.jpg",
    "screens/the-mandalorian.jpg": "/sWgBv7LV2PRoQgkxwlibdGXKz1S.jpg",
    "screens/game-of-thrones.jpg": "/1XS1oqL89opfnbLl8WnZY1O1uJx.jpg",
    "screens/sherlock.jpg": "/7WTsnHkbA0FaG6R9twfFde0I9hl.jpg",
    "screens/the-office.jpg": "/qWnJzyZhyy74gjpSjIXWmuk0ifX.jpg",
    "screens/seinfeld.jpg": "/aCw8ONfyz3AhngVQa1E2Ss4KSUQ.jpg",
    "screens/succession.jpg": "/7HW47XbkNQ5fiwQFYGWdw9gs144.jpg",
    "screens/peaky-blinders.jpg": "/vUUqzWa2LnHIVqkaKVlVGkVcZIW.jpg",
    "screens/boardwalk-empire.jpg": "/ufNmL6Yjv5q7PyGn4bHiwh9eoM1.jpg",
    "screens/bron-broen.jpg": "/v8V9hLWArWhoIdmZ1ujmWrJZL6J.jpg",
    "screens/homeland.jpg": "/6GAvS2e6VIRsms9FpVt33PsCoEW.jpg",
    "screens/the-killing.jpg": "/q1dLFocxkkcGbrJz3VNgr5KhCDT.jpg",
    "screens/turn-washingtons-spies.jpg": "/AehTUycX0VSvCkOOkZzurLnjHsS.jpg",

    # ================================================================
    # SCREENS — Games
    # ================================================================
    "screens/red-dead-redemption-2.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1174180/library_600x900_2x.jpg",
    "screens/gta-v.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/271590/library_600x900_2x.jpg",
    "screens/civilization-vi.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/289070/library_600x900_2x.jpg",
    "screens/age-of-empires-2.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/813780/library_600x900_2x.jpg",
    "screens/diablo-2.jpg": "https://images.launchbox-app.com/d1fe0aa2-755f-4b13-ba78-a906b8ca39bb.jpg",
    "screens/command-and-conquer-red-alert-2.jpg": "https://images.launchbox-app.com/341d2550-ae15-4993-a552-7317a957477c.jpg",
    "screens/total-war-warhammer-3.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1142710/library_600x900_2x.jpg",
    "screens/endless-legend.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/289130/library_600x900_2x.jpg",
    "screens/the-legend-of-zelda-breath-of-the-wild.jpg": "https://images.igdb.com/igdb/image/upload/t_cover_big_2x/co3p2d.jpg",
    "screens/super-smash-bros-ultimate.jpg": "https://images.launchbox-app.com/c992ead7-3690-4777-9d7c-fdd376106b81.jpg",

    # ================================================================
    # BACKLOG — Anime (TV)
    # ================================================================
    "backlog/fullmetal-alchemist-brotherhood.jpg": "/5ZFUEOULaVml7pQuXxhpR2SmVUw.jpg",
    "backlog/hunter-x-hunter.jpg": "/i2EEr2uBvRlAwJ8d8zTG2Y19mIa.jpg",
    "backlog/one-piece.jpg": "/rVX05xRKS5JhEYQFObCi4lAnZT4.jpg",
    "backlog/legend-of-galactic-heroes-ova.jpg": "/j6amUPH88lc7cJf54MKZCf4a9NA.jpg",
    "backlog/frieren.jpg": "/dqZENchTd7lp5zht7BdlqM7RBhD.jpg",
    "backlog/death-note.jpg": "/tCZFfYTIwrR7n94J6G14Y4hAFU6.jpg",
    "backlog/vinland-saga.jpg": "/vUHlpA5c1NXkds59reY3HMb4Abs.jpg",
    "backlog/mushishi.jpg": "/1EdA21TRBXJU5aBP4EHkOMF2tNx.jpg",
    "backlog/steins-gate.jpg": "/5zxePQEsUKLYDh2kpXGQAeInjUU.jpg",
    "backlog/jujutsu-kaisen.jpg": "/fHpKWq9ayzSk8nSwqRuaAUemRKh.jpg",
    "backlog/monster.jpg": "/r5Nx9gLn6VcXHNUPqLgM7Wa3Kk2.jpg",
    "backlog/code-geass.jpg": "/x316WCogkeIwNY4JR8zTCHbI2nQ.jpg",
    "backlog/made-in-abyss.jpg": "/f6U3odfIb3pCXMGKRTQGGF9o1Qg.jpg",
    "backlog/demon-slayer.jpg": "/fWVSwgjpT2D78VUh6X8UBd2rorW.jpg",
    "backlog/planetes.jpg": "/4brlVcs4DC2sHw5vhcBLlcb6thB.jpg",
    "backlog/neon-genesis-evangelion.jpg": "/y2ah9t0navXyIvoHg1uIbIHO3tt.jpg",
    "backlog/mob-psycho-100.jpg": "/vR7hwaGQ0ySRoq1WobiNRaPs4WO.jpg",
    "backlog/samurai-champloo.jpg": "/lYpHeSm7BcUxAbBx1ucuEH7oGAe.jpg",
    "backlog/tatami-galaxy.jpg": "/lPvrDKvfwjqCp6fp6aCpLkpxyi6.jpg",
    "backlog/ping-pong-the-animation.jpg": "/frgVn3ww547TVQH8vS2bWKZnEBu.jpg",
    "backlog/nana.jpg": "/p63rAZt0s8kedJtdxGwD5VYZafc.jpg",
    "backlog/link-click.jpg": "/hCt2bLRGTCjHGqtV5FP3Img6w1h.jpg",
    "backlog/kaiji.jpg": "/hKTG76a11adML9ecbJt07D3jH8i.jpg",
    "backlog/shinsekai-yori.jpg": "/ywghUXAMWJ2uY43bPUgRCPnusJF.jpg",
    "backlog/paranoia-agent.jpg": "/cQ6YiBTUlsKGm2mWa7mE9eZnlS2.jpg",
    "backlog/ranking-of-kings.jpg": "/ujMjMUi6z02uOfQEerEDC4rH6aG.jpg",
    "backlog/chainsaw-man.jpg": "/yVtx7Xn9UxNJqvG2BkvhCcmed9S.jpg",
    "backlog/dandadan.jpg": "/tgS6gjxuuI08lScUrA66dXBL0Jw.jpg",
    "backlog/odd-taxi.jpg": "/ztyo4gSDWuxV83png18W3Av2XNW.jpg",
    "backlog/houseki-no-kuni.jpg": "/4xCCKt34QfU0krs1XKsQI4152sE.jpg",
    "backlog/tomorrows-joe.jpg": "/b7xpXIT5imM3G92Asshnobt8VNi.jpg",
    "backlog/fist-of-the-north-star.jpg": "/oHus10lOp8bMK6P3n5QUndmyxrj.jpg",
    "backlog/sdf-macross.jpg": "/15JJd47Wy6enQS3roKSdK1ouce7.jpg",
    "backlog/mobile-suit-gundam.jpg": "/BMqben5yxK5bBdHALi9jfyp517.jpg",
    "backlog/beastars.jpg": "/jjsLEOThEri8jES4eQq9Nwvrvsr.jpg",
    "backlog/vampire-hunter-d-bloodlust.jpg": "/uEt3l1c3KvT5jPkwntKN3PFYkTV.jpg",
    "backlog/angels-egg.jpg": "/c82spxiRPgbFnGlQYK1RQSCJpXN.jpg",
    "backlog/wings-of-honneamise.jpg": "/h5naABij9ghj6CLcpBYBkxMGYGX.jpg",
    "backlog/jin-roh.jpg": "/clACOLa2bbgV9BbwHjWZ3bMs4iJ.jpg",
    "backlog/haibane-renmei.jpg": "/uSrIXnPIUkapk0JwMldDZTusl5O.jpg",
    "backlog/gunbuster.jpg": "/4WzCDZT7G2QMvF8JxxlYTG85hSp.jpg",
    "backlog/macross-plus.jpg": "/1Rf4IQzzpkaoS94Dho9t1bpJJ4Q.jpg",
    "backlog/cat-soup.jpg": "/85c6VTiUOtizQBoT9ekBBlUz3zc.jpg",
    "backlog/bubblegum-crisis.jpg": "/rnF1zD3GP3L4DDoLIshUEH0JYHJ.jpg",
    "backlog/gunsmith-cats.jpg": "/nl0JH0b5JfJDaN1KuS0YbSfOxPX.jpg",
    "backlog/ninja-scroll.jpg": "/qzZEnaXwv4wss2QalEo4Uf9BAwh.jpg",
    "backlog/boogiepop-phantom.jpg": "/9z2p2DbQ6HdNzcOtcWPOO94vaYR.jpg",
    "backlog/now-and-then-here-and-there.jpg": "/vjw3X2Tv1C9zT2StFTdgPEJkxnB.jpg",
    "backlog/yamato-2199.jpg": "/kP0qdJDIV2kHF2CTw8l5RrGyZYE.jpg",
    "backlog/batman-the-animated-series.jpg": "/gcOV7JFbJpNqH8mzSuL8jG1WVy4.jpg",
    "backlog/batman-mask-of-the-phantasm.jpg": "/wZdRUZX624bTFo2drYrrBjoNL7Y.jpg",
    "backlog/x-men-92.jpg": "/2OFwsFhAobczgJWnVdwd9oZAF2N.jpg",
    "backlog/x-men-97.jpg": "/oudLzoZ9vqcH7BQAOAeHeC7bcjT.jpg",
    "backlog/mind-game.jpg": "/e5mV1iVcjg7nkpJrskQOnFCR4H9.jpg",
    "backlog/memories.jpg": "/9gsTYTXD3AJusOUip5IywXSFGkc.jpg",
    "backlog/metropolis.jpg": "/dCYeBWNt0f3yUWjaRBEI2xoTTiC.jpg",
    "backlog/cyber-city-oedo-808.jpg": "/9TaiOqFMxVPEBGwpdRZbskRgCtY.jpg",
    "backlog/roujin-z.jpg": "/8roBhd6AdqzuE4OsUvWojFSJDLE.jpg",
    "backlog/giant-robo.jpg": "/o6RAeajCWAw9BOCDuCZ2Ib1qSD.jpg",
    "backlog/wicked-city.jpg": "/aFtLwGv6pcqO72M1v5iQYZOCkZ5.jpg",
    "backlog/claymore.jpg": "/rQt8X4kjBxah0laGwUVJISf1086.jpg",
    "backlog/summer-time-rendering.jpg": "/m9e7chRW8Q8Go1Dv00RCUHbMoNe.jpg",
    "backlog/serial-experiments-lain.jpg": "/93M6d0pAqVQySKrp43LfBYDTvZ.jpg",
    "backlog/psycho-pass.jpg": "/uWnP6qTcc4imPJ9ZHaXlPQlcYnB.jpg",
    "backlog/pluto.jpg": "/agf5sETjlO35s3EDA7wwGliZ5UW.jpg",
    "backlog/mononoke.jpg": "https://image.tmdb.org/t/p/original/r3S04UDFVaDRC6fOSjLfvrDhpvd.jpg",
    "backlog/91-days.jpg": "/cPn42jFjw0ia1o5oL3SsTsEKgFP.jpg",
    "backlog/delicious-in-dungeon.jpg": "/9t3DYdGxK3i4WRzKvIZwJd4kBnr.jpg",
    "backlog/one-outs.jpg": "/YlkQr9E5L5ScgWYBq6WdSBkf75.jpg",
    "backlog/texhnolyze.jpg": "/4ZVfHLBx6UMIa6jxWNQ5GcIvqOX.jpg",
    "backlog/kaiba.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/Aa2x9qWRU7UwU1PCsBOj0HqoErZ.jpg",
    "backlog/afro-samurai.jpg": "/1wif9a57obZA5N1UujiluoUahkI.jpg",
    "backlog/trigun.jpg": "/lwLFZFB3S2PeOLtWksaWerF6B4D.jpg",

    "backlog/shouwa-genroku-rakugo-shinjuu.jpg": "/93Lm7iMKwAXEpYzBlFcSvXBvaCf.jpg",
    "backlog/fate-zero.jpg": "/chUbHBiMX7buj8TzOEIjHHPCJfF.jpg",
    "backlog/madoka-magica.jpg": "/9Leopb4OB9j9FkP5JNHRZZlPPdg.jpg",
    "backlog/march-comes-in-like-a-lion.jpg": "/sokReNdjEwG2TkdUzJcVnD6sChT.jpg",
    "backlog/baccano.jpg": "/nMGIGtHzcX8tmjEUpGM7g2vXtAz.jpg",
    "backlog/great-teacher-onizuka.jpg": "/cgcvNzLUQUjkur8zfhHwcadwzVz.jpg",
    "backlog/erased.jpg": "/EljUwZJhpuYfVuSfqY8Pt1xxpH.jpg",
    "backlog/apothecary-diaries.jpg": "/e3ojpANrFnmJCyeBNTinYwyBCIN.jpg",
    "backlog/gurren-lagann.jpg": "/xL6HsYsk5N9PKwk6jFwMNQq3K3M.jpg",
    "backlog/violet-evergarden.jpg": "/61EwFPqc0r1uJo6la49J55F8bQ8.jpg",

    # ================================================================
    # BACKLOG — Anime (Movies)
    # ================================================================
    "backlog/spirited-away.jpg": "/39wmItIWsg5sZMyRUHLkWBcuVCM.jpg",
    "backlog/perfect-blue.jpg": "/6WTiOCfDPP8XV4jqfloiVWf7KHq.jpg",
    "backlog/millennium-actress.jpg": "/p44UXOFBCY5xbpCKEsWpi4filCD.jpg",
    "backlog/paprika.jpg": "/bLUUr474Go1DfeN1HLjE3rnZXBq.jpg",
    "backlog/tokyo-godfathers.jpg": "/sPC66btzQlzuRdPKiSDYZ5Hvxgc.jpg",
    "backlog/tekkonkinkreet.jpg": "/e2x1YDuZPpQiaQS25Ego7xMZYOI.jpg",
    "backlog/patlabor-2.jpg": "https://image.tmdb.org/t/p/original/vIyWhMyMEHnavjUhbusOXDwrJgz.jpg",
    "backlog/mutafukaz.jpg": "/oSMIKsznGYzGfdl611kgEJF889.jpg",
    "backlog/princess-mononoke.jpg": "/cMYCDADoLKLbB83g4WnJegaZimC.jpg",
    "backlog/grave-of-the-fireflies.jpg": "/k9tv1rXZbOhH7eiCk378x61kNQ1.jpg",
    "backlog/nausicaa.jpg": "/tcrkfB8SRPQCgwI88hQScua6nxh.jpg",
    "backlog/a-silent-voice.jpg": "/tuFaWiqX0TXoWu7DGNcmX3UW7sT.jpg",
    "backlog/in-this-corner-of-the-world.jpg": "/9Z4H4M2F8OQTB04YC1Opds8MFBb.jpg",
    "backlog/wolf-children.jpg": "/3Nllh6JgcrFdtOn6iFOWHudNInd.jpg",
    "backlog/your-name.jpg": "/q719jXXEzOoYaps6babgKnONONX.jpg",
    "backlog/look-back.jpg": "/4f2EcNkp1Mvp9wE5w7HKxcmACWg.jpg",
    "backlog/howls-moving-castle.jpg": "/13kOl2v0nD2OLbVSHnHk8GUFEhO.jpg",
    "backlog/porco-rosso.jpg": "/8mIvSvnVBApfORL9N6S38Q7wD6A.jpg",
    "backlog/parasyte.jpg": "/cXBfjZSdJelu2r0wKD7qCxS71kb.jpg",
    "backlog/banana-fish.jpg": "/d2TW5Rtd0uCasHlQygsDfWCROl2.jpg",
    "backlog/the-wind-rises.jpg": "/jfwSexzlIzaOgxP9A8bTA6t8YYb.jpg",
    "backlog/twelve-kingdoms.jpg": "/AgFh9KTH7HR6eWypxXD2G7rmDLW.jpg",
    "backlog/devilman-crybaby.jpg": "/2pQ9xfgDa3L3QpoXfkNhISby2R4.jpg",
    "backlog/sonny-boy.jpg": "/5R1UmoGInl3mHixVVngApV1Ap3T.jpg",
    "backlog/redline.jpg": "/yUkH0y9OsY7J08Dvfzi1P0di559.jpg",
    "backlog/the-boy-and-the-heron.jpg": "/cUZop9T440Bx25P8Ptc0qXkLYEa.jpg",
    "backlog/ergo-proxy.jpg": "/tHcce6PKnhNBneSMbadI4jynHpY.jpg",

    # ================================================================
    # BACKLOG — Animation
    # ================================================================
    "backlog/avatar-the-last-airbender.jpg": "/v2vn1coUMPKw0GI1KGC5J4IXtqp.jpg",
    "backlog/over-the-garden-wall.jpg": "/m3lU8n7WxzMecxKZcqhq5y5ESy.jpg",
    "backlog/primal.jpg": "/mf12pRakr3eYdJtv6klQtoznnbU.jpg",
    "backlog/the-owl-house.jpg": "/rhzwpJBhi2WkfihXndS1xUdQlzB.jpg",
    "backlog/the-legend-of-korra.jpg": "/dZgYvSfuh1YHDrJuILlVQ5oA2hF.jpg",
    "backlog/steven-universe.jpg": "/qkcZqbfvXEenUAwoFi6YTBB3WLO.jpg",
    "backlog/scavengers-reign.jpg": "/bFlVZV8TQbs8hcIY7PVYonYFMgK.jpg",
    "backlog/common-side-effects.jpg": "/a8X5XXP49DHrySTXJMUIN5HI1Wz.jpg",

    # ================================================================
    # BACKLOG — Series
    # ================================================================
    "backlog/dark.jpg": "/7CFCzWIZZcnxHke3yAQiGPWXHwF.jpg",
    "backlog/severance.jpg": "/pPHpeI2X1qEd1CS1SeyrdhZ4qnT.jpg",
    "backlog/shogun.jpg": "/7O4iVfOMQmdCSxhOg1WnzG1AgYT.jpg",
    "backlog/andor.jpg": "/khZqmwHQicTYoS7Flreb9EddFZC.jpg",
    "backlog/the-penguin.jpg": "/vOWcqC4oDQws1doDWLO7d3dh5qc.jpg",
    "backlog/mr-robot.jpg": "/kv1nRqgebSsREnd7vdC2pSGjpLo.jpg",
    "backlog/the-bear.jpg": "/eKfVzzEazSIjJMrw9ADa2x8ksLz.jpg",
    "backlog/what-we-do-in-the-shadows.jpg": "/wa3ZQE9kLnqwN3vQ0NNjg1NPsCa.jpg",
    "backlog/fallout.jpg": "/c15BtJxCXMrISLVmysdsnZUPQft.jpg",
    "backlog/house-of-the-dragon.jpg": "/7QMsOTMUswlwxJP0rTTZfmz2tX2.jpg",
    "backlog/slow-horses.jpg": "/dnpatlJrEPiDSn5fzgzvxtiSnMo.jpg",
    "backlog/ripley.jpg": "/rpSo8z9alultGVTqQ3dkLEyU8xx.jpg",
    "backlog/squid-game.jpg": "/1QdXdRYfktUSONkl1oD5gc6Be0s.jpg",
    "backlog/silo.jpg": "/c2OijvbFEXBW1onbzuvENr4CGQB.jpg",
    "backlog/a-knight-of-the-seven-kingdoms.jpg": "/k8yARbD9iYn2nRX2HvsopfKDN2r.jpg",
    "backlog/rome.jpg": "/xLy4fhXUPocgMyFNPFac3tY4jwY.jpg",
    "backlog/pantheon.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/28xQt18ryWRcx9tBkK0MBsNNRw5.jpg",
    "backlog/master-keaton.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/kO45TZbXD238gW6grBVa2kz2bBd.jpg",
    "backlog/spice-and-wolf.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/fxzL2EWdiv19eZAoC8s7zuGCJG1.jpg",
    "backlog/kingdom.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/dehuJJkKo50nYvCYppigrWejqLe.jpg",
    "backlog/heroic-legend-of-arslan.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/p6F6pGoNNtIViDxHkU4wDeseiyJ.jpg",
    "backlog/generation-kill.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/wiihoYOODwh82xVzPoiaztlg6c9.jpg",
    "backlog/deadwood.jpg": "https://media.themoviedb.org/t/p/w300_and_h450_bestv2/4Yp35DVbVOAWkfQUIQ7pbh3u0aN.jpg",
    "backlog/babylon-berlin.jpg": "https://image.tmdb.org/t/p/original/om7Ri353ddUsg0gDJsOZIQJBRwL.jpg",

    # ================================================================
    # BACKLOG — Movies
    # ================================================================
    "backlog/12-angry-men.jpg": "/ow3wq89wM8qd5X7hWKxiRfsFf9C.jpg",
    "backlog/se7en.jpg": "/191nKfP0ehp3uIvWqgPbFmI4lv9.jpg",
    "backlog/parasite.jpg": "/7IiTTgloJzvGI1TAYymCfbfl3vT.jpg",
    "backlog/the-lives-of-others.jpg": "/cVUDMnskSc01rdbyH0tLATTJUdP.jpg",
    "backlog/a-clockwork-orange.jpg": "/4sHeTAp65WrSSuc05nRBKddhBxO.jpg",
    "backlog/heat.jpg": "/4miPIzrKBaSznoTBv1bS0sZwoMG.jpg",
    "backlog/oppenheimer.jpg": "/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
    "backlog/no-country-for-old-men.jpg": "/6d5XOczc226jECq0LIX0siKtgHR.jpg",
    "backlog/el-secreto-de-sus-ojos.jpg": "/dkeAwfZzwL3WvToydE3CXiY80E0.jpg",
    "backlog/network.jpg": "/prNrnOKlkV9wl5Sl3zwHu1f3t2z.jpg",
    "backlog/blade-runner.jpg": "/63N9uy8nd9j7Eog2axPQ8lbr3Wj.jpg",
    "backlog/stalker.jpg": "/1qhOyf5C4s9ZdvY8d5JDx9DFMeT.jpg",
    "backlog/prisoners.jpg": "/jsS3a3ep2KyBVmmiwaz3LvK49b1.jpg",
    "backlog/wild-tales.jpg": "/bU7IUeTdYFOgeUPtwpWKQNhORMC.jpg",
    "backlog/blade-runner-2049.jpg": "/gajva2L0rPYkEWjzgFlBXCAVBE5.jpg",
    "backlog/arrival.jpg": "/7COnIz3PhGU6KaGiu8JDeE7wjVx.jpg",
    "backlog/a-prophet.jpg": "/x9Jb8kewBHPzjTtgCQvoQoDsy4d.jpg",
    "backlog/children-of-men.jpg": "/lQcXgb0fFzffnLV5WY0Q0X2WW7E.jpg",
    "backlog/the-social-network.jpg": "/n0ybibhJtQ5icDqTp8eRytcIHJx.jpg",
    "backlog/all-quiet-on-the-western-front.jpg": "/2IRjbi9cADuDMKmHdLK7LaqQDKA.jpg",
    "backlog/ex-machina.jpg": "/dmJW8IAKHKxFNiUnoDR7JfsK7Rp.jpg",
    "backlog/everything-everywhere-all-at-once.jpg": "/u68AjlvlutfEIcpmbYpKcdi09ut.jpg",
    "backlog/aftersun.jpg": "/evKz85EKouVbIr51zy5fOtpNRPg.jpg",
    "backlog/the-banshees-of-inisherin.jpg": "/4yFG6cSPaCaPhyJ1vtGOtMD1lgh.jpg",
    "backlog/arco.jpg": "/9weMIo79IjAs2os4EwM0srXoiz7.jpg",
    "backlog/tar.jpg": "/jPz1ZMwFY0ifvXZgxG4liTvp8ox.jpg",
    "backlog/the-zone-of-interest.jpg": "/hUu9zyZmDd8VZegKi1iK1Vk0RYS.jpg",

    # ================================================================
    # BACKLOG — Games
    # ================================================================
    "backlog/baldurs-gate-3.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1086940/library_600x900_2x.jpg",
    "backlog/elden-ring.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1245620/library_600x900_2x.jpg",
    "backlog/the-witcher-3.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/292030/library_600x900_2x.jpg",
    "backlog/crusader-kings-3.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1158310/library_600x900_2x.jpg",
    "backlog/factorio.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/427520/library_600x900_2x.jpg",
    "backlog/disco-elysium.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/632470/library_600x900_2x.jpg",
    "backlog/pentiment.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1205520/library_600x900_2x.jpg",
    "backlog/age-of-wonders-4.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1669000/library_600x900_2x.jpg",
    "backlog/old-world.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/597180/library_600x900_2x.jpg",
    "backlog/endless-space-2.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/392110/library_600x900_2x.jpg",
    "backlog/spellforce-conquest-of-eo.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/1581770/library_600x900_2x.jpg",
    "backlog/dominions-5.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/722060/library_600x900_2x.jpg",
    "backlog/alpha-centauri.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/2204130/library_600x900_2x.jpg",
    "backlog/rogue-hex.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/2275940/library_600x900_2x.jpg",
    "backlog/stellaris.jpg": "https://cdn.akamai.steamstatic.com/steam/apps/281990/library_600x900_2x.jpg",

    # ================================================================
    # MUSIC — Album covers (Cover Art Archive / MusicBrainz)
    # ================================================================
    "music/in-rainbows.jpg": "https://coverartarchive.org/release/3b408cb5-7d51-4188-b07c-fabcf308cda3/front-500",
    "music/the-dark-side-of-the-moon.jpg": "https://coverartarchive.org/release/ac496d60-9b3a-497c-b650-1810f0b730bf/front-500",
    "music/wish-you-were-here.jpg": "https://coverartarchive.org/release/16aa82e4-061b-4c9c-8540-105e8398909d/front-500",
    "music/statues.jpg": "https://coverartarchive.org/release-group/7088bb38-bf23-30bc-843b-9d7bd5e8ce2c/front-500",

    # ================================================================
    # BACKLOG — Books (Open Library)
    # ================================================================
    "backlog/nonlinear-dynamics-and-chaos.jpg": "https://covers.openlibrary.org/b/id/135126-L.jpg",
    "backlog/the-maniac.jpg": "https://covers.openlibrary.org/b/id/14036185-L.jpg",
    "backlog/godel-escher-bach.jpg": "https://covers.openlibrary.org/b/id/14368453-L.jpg",
    "backlog/chip-war.jpg": "https://covers.openlibrary.org/b/id/12968901-L.jpg",
    "backlog/meditations.jpg": "https://covers.openlibrary.org/b/id/211529-L.jpg",
    "backlog/the-machiavellians.jpg": "https://covers.openlibrary.org/b/id/2627194-L.jpg",
    "backlog/determined.jpg": "https://covers.openlibrary.org/b/id/14049171-L.jpg",
    "backlog/the-weirdest-people-in-the-world.jpg": "https://covers.openlibrary.org/b/id/10154462-L.jpg",
    "backlog/seeing-like-a-state.jpg": "https://covers.openlibrary.org/b/id/12242192-L.jpg",
    "backlog/greeks-and-the-irrational.jpg": "https://covers.openlibrary.org/b/id/7033621-L.jpg",
    "backlog/the-dawn-of-everything.jpg": "https://covers.openlibrary.org/b/id/11359192-L.jpg",
    "backlog/the-sovereign-individual.jpg": "https://covers.openlibrary.org/b/id/425227-L.jpg",
    "backlog/the-revolt-of-the-public.jpg": "https://covers.openlibrary.org/b/id/10082646-L.jpg",
    "backlog/the-beginning-of-infinity.jpg": "https://covers.openlibrary.org/b/id/8622269-L.jpg",
    "backlog/four-thousand-weeks.jpg": "https://covers.openlibrary.org/b/id/11990973-L.jpg",
    "backlog/debt.jpg": "https://covers.openlibrary.org/b/id/6299464-L.jpg",
    "backlog/history-western-philosophy.jpg": "https://covers.openlibrary.org/b/id/405359-L.jpg",
    "backlog/source-book-chinese-philosophy.jpg": "https://covers.openlibrary.org/b/id/440356-L.jpg",
    "backlog/complexity-a-guided-tour.jpg": "https://covers.openlibrary.org/b/id/6378519-L.jpg",
    "backlog/when-we-cease-to-understand-the-world.jpg": "https://covers.openlibrary.org/b/id/11416803-L.jpg",
    "backlog/the-man-who-solved-the-market.jpg": "https://covers.openlibrary.org/b/id/10079077-L.jpg",
    "backlog/sync.jpg": "https://covers.openlibrary.org/b/id/546339-L.jpg",
    "backlog/amp-it-up.jpg": "https://covers.openlibrary.org/b/id/12406562-L.jpg",
    "backlog/against-the-gods.jpg": "https://covers.openlibrary.org/b/id/300823-L.jpg",
    "backlog/bacteria-to-bach-and-back.jpg": "https://covers.openlibrary.org/b/id/8425621-L.jpg",
    "backlog/the-technological-republic.jpg": "https://covers.openlibrary.org/b/id/15101498-L.jpg",
    "backlog/the-age-of-ai.jpg": "https://covers.openlibrary.org/b/id/11478207-L.jpg",
}


def resolve_url(source):
    """Turn a source value into a downloadable URL."""
    if source.startswith("http"):
        return source
    return f"{TMDB_IMG_BASE}{source}"


def download_poster(rel_path, source, force=False):
    dest = os.path.join(STATIC_IMAGES_DIR, rel_path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)

    if not force and os.path.exists(dest):
        return True

    url = resolve_url(source)
    action = "Re-downloading" if force else "Downloading"
    print(f"{action} {rel_path}...")

    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'
        })
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()

            if data[:2] == b'\xff\xd8' or data[:4] == b'\x89PNG':
                with open(dest, 'wb') as f:
                    f.write(data)
                print(f"  Saved ({len(data) // 1024}KB)")
                return True
            else:
                print(f"  Not an image")
                return False
    except (OSError, ValueError) as e:
        print(f"  Error: {e}")
        return False


def main():
    force = "--force" in sys.argv
    print(f"Saving to: {STATIC_IMAGES_DIR}")
    if force:
        print("Force mode: re-downloading all posters\n")
    else:
        print("Skipping existing files (use --force to re-download)\n")

    success = 0
    for rel_path, source in POSTERS.items():
        if download_poster(rel_path, source, force=force):
            success += 1

    print(f"\nDone! {success}/{len(POSTERS)} posters ready.")


if __name__ == "__main__":
    main()
