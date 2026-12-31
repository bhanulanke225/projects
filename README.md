I just built a CLI Password Manager in Python—starting from a basic file-handling script and upgrading it with Fernet symmetric encryption (cryptography).

Debugging taught me a lot more than just writing the code. A few problems I ran into and how I fixed them:

🔹 File not found crashes: Calling view() or search() before saving any password crashed with a FileNotFoundError. Fixed it with try/except error handling so the app fails gracefully.
🔹 Logic & loop bugs: My "not found" message kept printing inside the loop on every entry, and case sensitivity broke searches (GitHub vs github). Fixed it using a found flag checked after the loop and .lower() normalization.
🔹 Plain-text security: Storing passwords directly in a .txt file meant anyone could read them. Upgraded to symmetric encryption using Fernet with an auto-generated key.key file so saved passwords are stored encrypted and only decrypted when viewed.
🔹 Terminal workflow: Code Runner's output panel couldn't handle interactive input(), so I switched to running it directly in PowerShell.

Next up: adding a master password check and containerizing it with Docker as I keep building toward Cloud & AI engineering.

