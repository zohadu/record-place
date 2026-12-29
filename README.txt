RECORD PLACE - how to add pieces and put the site online

FOLDER
  index.html      the whole site
  sounds/         your audio files (MP3) and their waveform files
  make_peaks.py   makes the waveform files

ADD A NEW PIECE
  1. Export the composition and (optionally) the raw recording as MP3.
     Use simple file names without spaces, e.g. 2027-01-04-heuvel.mp3
     and 2027-01-04-heuvel-source.mp3. Put them in the sounds folder.
  2. Open index.html in a text editor (VS Code, BBEdit, Notepad++, TextEdit
     in plain-text mode). Find the "EDIT HERE" section near the bottom.
  3. Add a line, for a new walk add a whole block at the top of the list:

  { date: "2027-01-04", place: "Het Park, Rotterdam", recs: [
    { file: "sounds/2027-01-04-heuvel.mp3", source: "sounds/2027-01-04-heuvel-source.mp3",
      note: "Hill, wind, stretched", lat: 51.90612, lon: 4.46733 }
  ]},

     Watch the commas and brackets: each block and each line ends with a comma.
  4. Make the waveforms: in this folder run
       python3 make_peaks.py
     It writes a small NAME.peaks.json next to each new MP3, so the
     waveform shows instantly, even for a 20-minute piece. (Needs ffmpeg:
     on a Mac, "brew install ffmpeg".) Upload these files with the MP3s.
     Without them the site still works, but has to download the whole MP3
     first before it can draw the waveform.
  5. Coordinates: long-press the spot in Google Maps or tap it on
     openstreetmap.org and copy the two numbers.

TEST LOCALLY
  Waveforms need the page to be served, not double-clicked. In this folder run:
    python3 -m http.server
  and open http://localhost:8000

PUT IT ONLINE (pick one)
  Netlify Drop   app.netlify.com/drop  drag the whole folder onto the page.
                 Free. To update: drag the folder again in your site's Deploys tab.
  GitHub Pages   make a repository, upload the files, turn on Pages in Settings.
                 Free, and keeps a history of every change.
  Cloudflare Pages  similar to Netlify, also free.

OWN DOMAIN
  Buy a domain at a registrar (TransIP, Hostnet, Namecheap, Porkbun...),
  then add it under "Domain settings" in Netlify / GitHub Pages / Cloudflare
  and follow their DNS instructions.

AUDIO TIPS
  MP3 at 192-256 kbps stereo is a good balance of quality and loading speed.
  Long pieces are fine: a 20-minute piece at 192 kbps is about 30 MB.
  The player streams it, so it starts playing before it has fully loaded.
