# maxlevdev — Engineering Portfolio & C++ Handbook

A static, privacy-conscious engineering portfolio with a standalone C++ Standard Library handbook.

## Run locally (Termux / Linux)

```sh
python3 -m http.server 8878 --bind 127.0.0.1
```

Open `http://127.0.0.1:8878/` on the same device.

## Structure

- `index.html`, `styles.css`, `script.js` — portfolio landing page
- `assets/mark.svg` — local favicon
- `handbook/index.html` — C++ Standard Library handbook
- `handbook/handbook.css` — responsive documentation and slide-in contents drawer
- `handbook/handbook.js` — chapter search, navigation, and accessible drawer controls

## Handbook coverage

STL architecture, containers, iterator categories, algorithms, container adaptors, C++20 Ranges and Views, complexity, iterator invalidation, and practical patterns.

## Public identity and privacy

- `maxlevdev` is the only public-facing identity/brand used by this site.
- No real name, school, student number, age, contact details, address, coordinates, or personal project paths.
- No analytics, tracking pixels, external fonts, third-party scripts, remote assets, or location APIs.
- No cookies or local storage. Page scripts do not send network requests.
- All site assets are served locally.
- Review commit metadata and repository history before publishing changes. Removing information from the current files does not erase it from earlier public commits, forks, caches, or archives.

## Publishing

The source repository is `maxlevdev/maxlevdev`. Local changes are not published automatically; review them before pushing to the public `main` branch.
