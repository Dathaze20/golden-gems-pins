# Golden Gems Pins

Tall Pinterest pins for every **Golden Gems** story by Abel Arroyo: hidden and banned sacred texts, psychedelic history, whistleblowers, New York rap, comedy legends, Black history, mysteries and tech.

**Follow on Pinterest:** [pinterest.com/GoldenGemsChannel](https://www.pinterest.com/GoldenGemsChannel/)

<p align="center">
  <img src="pins/2-esdras-the-book-where-a-man-puts-god-on-trial-and-gets-an-answer.jpg" width="30%" alt="Golden Gems pin: 2 Esdras">
  <img src="pins/stack-bundles-the-vault-that-vanished-and-the-far-rockaway-architect-who-built-i.jpg" width="30%" alt="Golden Gems pin: Stack Bundles">
  <img src="pins/the-jfk-files-the-vault-is-open-here-is-what-was-actually-inside.jpg" width="30%" alt="Golden Gems pin: The JFK Files">
</p>

## Read the stories

- **Medium:** [medium.com/@dathaze20](https://medium.com/@dathaze20) (every pin links to its full story here)
- **Substack (New York rap):** [abel883550.substack.com](https://abel883550.substack.com)
- **YouTube:** [@GoldenGemsChannel](https://www.youtube.com/@GoldenGemsChannel)
- **Support the work:** [buymeacoffee.com/dathaze20j](https://buymeacoffee.com/dathaze20j)

## Free Android apps by the same author

- [PocketPad](https://github.com/Dathaze20/PocketPad): turns an Android phone into a Bluetooth game controller
- [My Music](https://github.com/Dathaze20/Music-Player-Tagger): a music player that fixes missing song tags
- [Page Wallpaper](https://github.com/Dathaze20/Android-home-screen-widget): a different wallpaper on every home screen page

## How the pins are made

- `pins.csv` lists each story: its slug, its Medium cover image and its title.
- `make_pins.py` draws a 1000 x 1500 pin for each story: the Golden Gems header, the cover, the title and a "Read the full story" footer.
- The **Build pins** GitHub Action runs the script whenever `pins.csv` or `make_pins.py` changes, and commits the finished images to `pins/`.
