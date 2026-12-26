import qrcode

BOT = "YourBot"  # without @
SITES = ["site1", "yaba"]  # same as devices.code

for code in SITES:
    qrcode.make(f"https://t.me/{BOT}?start={code}").save(f"qr-{code}.png")