# MuffinPOS post tools

- `samples.py` – the design system: `page()`, `header()`, `footer()`, base CSS (Poppins, navy #0B1E40, green #1AA054, bright gradients), and `QA_JS` (overlap / clipping / edge / 9:16 safe-zone / image-ratio checks). Running it renders the 4 approved samples.
- `batch1.py` – examples of new posts built on the system (QR menu card, repair ticket, storefront). Copy a function, change the content, render, QA must return `[]`.
- `qr.py` – dependency-free QR encoder (`render(url)`); verify with `cv2.QRCodeDetector`.
- Brand files (logo, mark, real screenshots with demo data) are in `../brand/`.

Render: `MP_OUT=/home/claude/work/out/ python3 batch1.py` (needs Playwright Chromium + Poppins at /usr/share/fonts/truetype/google-fonts/).
