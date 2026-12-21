# Changelog

What changed in each version of World Art Show, newest first. Every version has pictures in `screenshots\v<version>-<scene>`:
after a change, bump `VERSION`, add it here, take a picture of both screens while it's open, and commit.

## 2.18 (December 20, 2026)

Dylan: "all the dec 2 apps........the style of all of those.....the look and feel of those app icons.....please make all
of my apps have the same style but with a unique icon for all my apps. just like those dec 2 ones."

- **A new Desktop icon in the same style as all your apps:** a framed picture on gold, like the December 2 apps' icons
  (the app's own colour in a rounded square, with one picture in the middle). The iPad's Home Screen icon has the new
  look too, once the iPad site is next published. The screens didn't change. Picture: `screenshots\v2.18-icon.jpg`; the
  icon is drawn by `tools\make-icon.py`.

## 2.17 (November 15, 2026)

- **DeviantArt's picks are collected at 9:00 again.** Since the clocks went back on November 1, Windows had the daily
  collection set for 8:00, an hour early. It's now set by the PC's own clock, so it stays at 9:00 through every clock
  change. Nothing on the screens changed.

## 2.16 (November 15, 2026)

Dylan: "I'm seeing a lot of ethnic art, like African art. I'm not really so interested in that kind of art... we need to
pull in from more sources... I want to see more art."

- **Two more museums: MoMA and Tate.** The Museum of Modern Art in New York adds about 4,000 paintings, drawings and
  prints by about 950 living artists, and Tate in London about 280 more. Both come from the open data each museum
  publishes (MoMA updates its own every month). That takes the museum art from about 3,100 pieces to about 7,300, by
  about 2,000 artists from 82 countries. The right screen shows their pieces like the others': what it's made of, its
  size, the artist's story and the map line to New York or London.
- **Every country in proportion.** The show used to give every country regular turns and make the last 8 countries
  wait, so a country with a handful of artists came up nearly as often as one with hundreds: about 1 piece in 9 was by
  an African artist, though they're under 2% of the artists. Now each country comes up as often as its share of the
  artists (never the same country twice in a row): about 1 in 30 with the new museums. Britain and the United States
  now each have about a quarter of the turns.
- **No more folk, tribal or traditional styles:** masks and ritual pieces, folk painting traditions (Madhubani, Warli,
  Gond...), batik and cloth, Aboriginal dot and bark painting, calligraphy, scrolls and miniatures are left out, going
  by how the museums describe each piece.

## 2.15 (November 14, 2026)

Dylan: "when a piece of art is loading, instead of having it say Dylan's world art show, have it say art loading instead"

- **While the art loads, the left screen says "Art loading"** (with "Getting the newest art..." under it) instead of
  "Dylan's World Art Show". That's the cover you see each time the show opens, in the Morning and Night Screens too.

## 2.14 (November 6, 2026)

Dylan: "I haven't been really seeing new art... I want like five times the pool of art."

- **About five times as much museum art: about 3,100 pieces instead of about 630.** With Digital art off (the usual), the
  show now has paintings, drawings and prints by about 1,200 living artists from 56 countries.
  - **Two more museums:** London's Victoria and Albert Museum (about 1,700 prints and drawings) and Amsterdam's
    Rijksmuseum (about 240). The right screen and the iPad's details tell their stories, sizes and where they came from,
    as for the other museums.
  - **Art made in 2000 or later** now counts as new (it was 2010 or later). The artists still have to be alive today.
- The pictures can be a little smaller (760 pixels across at least, instead of 800): the V&A shares recent work at 768.
- Checked along the way, and not usable: the Cleveland Museum and the Met don't share pictures of recent work,
  Europeana's recent "paintings" are mostly postage stamps, and Norway's DigitaltMuseum closed its free service.
## 2.13 (November 5, 2026)

Dylan: "it's displaying digital art from DeviantArt even when it's toggled off."

- **Digital art Off means nothing from DeviantArt again.** Since 2.12, Off still let in DeviantArt pieces whose tags said
  they were painted or drawn by hand, but those tags can't tell a painting on paper from one made on a tablet, so
  digital art got through. Now Off shows only the museums' paintings, drawings and prints (about 630 pieces). On still
  adds DeviantArt's art. With fewer pieces, the ones shown longest ago come round again sooner.
## 2.12 (November 3, 2026)

Dylan: "I have not been seeing new art really, and I've been seeing a lot of repeats."

- **New art every day, with Digital art still off.** "Off" used to leave out everything from DeviantArt, so the show
  was only the museums' 614 pieces, which hardly ever change. Now Off means what it says, no digital art: the
  museums' pieces plus DeviantArt's hand-made paintings, drawings, watercolors and prints (about 5,200 now, judged by
  each piece's tags, most of them made this year), with more arriving every day. On still adds the digital art.
- **No more repeats.** Once all of an artist's pieces had been shown, the show could still pick that artist and show
  one of them again, so after a few weeks most pieces were repeats. Now it only shows pieces it hasn't shown yet;
  only when every piece has had its turn does the half shown longest ago come round again.
- **One memory on the PC.** The show's own window, the Morning Screens, the Night Screens and the App Tester each
  kept their own list of what they'd shown, so each showed again what the others just had. They now share one list
  (`seen.txt`, kept by the show's server). The iPad keeps its own.
- **Fewer "workflow failed" emails.** On November 3 GitHub's publishing service failed for a moment (its own server
  error, nothing wrong with the show). The update now waits two minutes and tries again before giving up.

## 2.11 (October 31, 2026)

- **Works on one monitor.** With only one monitor, both screens now open side by side on it, each a smaller copy of what it shows on
  its own monitor, with everything working as usual. With two monitors nothing changes.

## 2.10 (October 23, 2026)

- **The art shows up right away, every time.** On October 23 the National Gallery of Denmark's picture server
  stopped answering, and the show waited 40 seconds on each of its pieces before trying another. The Morning and
  Night Screens and the iPad's cycler open the show fresh for each turn, so a turn could end on "Getting the newest
  art…" with no art at all. Now:
  - it tries three pieces from three different museums at once and shows whichever arrives first;
  - it gives up on a picture after 15 seconds, and a museum whose server doesn't answer is skipped for three
    hours, remembered from one opening to the next;
  - the next piece, already loaded during a turn, is the first piece of the next turn, so it appears in under a
    second.
- **The Art Institute of Chicago's art shows on the PC again.** Chicago turns away picture requests from a page on
  this computer, which is how the PC and the Screens run the show, so its 300-odd pieces never appeared there. The
  show now asks for pictures without saying which page wants them.
- Pictures of each version are taken with the shared picture tool now (`tools\take-screenshots.ps1`).

## 2.9 (October 11, 2026)

- **On the iPad and iPhone, swipe up for the details:** what the piece is and what it's about, the artist (born,
  where from, a short biography), a small map from the artist's country to where the piece is now, and the museum
  that has it (on view or not). It's hidden until you swipe up (or tap "Details" at the bottom left); swipe it down,
  or tap the art, to hide it again. While it's open the piece stays put. Swiping left and right still changes the piece.
- Not on the iPad yet: it goes up when you say so.

## 2.8 (October 10, 2026)

- **Both screens appear together**: each window now opens straight at full size on its own monitor (no small window jumping to full screen), and both stay dark for a moment and then appear at the same time.
- **Its own icon in the Windows taskbar** while it's open, instead of Chrome's.

## 2.7 (October 10, 2026)

- Inside the Morning and Night Screens, this app's own buttons and controls can be clicked now.
- In the Morning and Night Screens, a click on an empty part of this app closes the Screens (as before), and its buttons and controls work.

## 2.6 (October 9, 2026)

- Its name is now **Dylan's World Art Show**: the folder, the Desktop shortcut, the window and welcome screen, the
  iPad home-screen name, and the daily DeviantArt task. The web address stays the same, so the iPad app keeps working.

## 2.5 (October 9, 2026)

- **Never stalls when a museum's images stop loading:** the Art Institute of Chicago's image server started refusing
  everyone (403), and the show could give up on "Getting the newest art". Now a museum whose images fail three times
  in a row is set aside for half an hour, and the show carries on with the others.

## 2.4 (October 9, 2026)

- **"Don't show again"**: on the computer's right screen (for the app, the Morning and Night Screens and the tester), and
  on the iPad when you tap to pause. A hidden piece never comes back.
- **No male nudity or gay themes:** pieces whose titles point to them are left out. (Museums rarely tag what's in a
  picture, so the button is the sure way.)

## 2.3 (October 8, 2026)

- **Real art only, unless you turn on digital art:** the show is the museums' paintings, drawings, prints and the like.
  DeviantArt's digital art comes back with **Digital art: On**: a button on the computer's right screen (remembered for
  the app, the Morning and Night Screens and the tester), and on the iPad, a button that appears when you tap to pause.

## 2.2 (October 8, 2026)

- **Back to a new piece every minute**, now on the minute, in step with the Morning and Night Screens: each time the
  show comes up there, a new piece arrives with it.
- **Where the artist is from:** for museum artists, their hometown (city, state where there is one, and country) at the
  top of the right screen, from Wikidata, with the map's dot on that city. DeviantArt artists show their country.

## 2.1 (October 8, 2026)

- **A new piece every 10 seconds** on the computer's two screens (the iPad stays at a minute). The right screen's
  long text scrolls in time with it.
- `?theme=dark` / `?theme=light` in the address picks the look (the Morning and Night Screens use it).

## 2.0 (October 8, 2026)

- **Two screens on the computer:** the art on the left; on the right, its story, the artist, their country on a
  map, and where it came from. Back / Pause / Next, a Light / Dark switch, and an X on each screen.
- The iPad and the website are the same as before.

## 1.0

The show on the iPad and in one window on the computer.
