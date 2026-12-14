# Notes

A small, dependency-free browser notebook. Create, edit, delete and search plain-text notes. Notes stay in your browser's local storage; they are not uploaded or synced.

## Run it

Open `index.html` in a desktop browser, or serve it from this directory:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open http://127.0.0.1:8000. Use the same address and browser profile to see your saved notes. Clearing site data removes them. Mobile browsers may not preserve data when opening a downloaded HTML file directly; use a consistent hosted URL if needed.
