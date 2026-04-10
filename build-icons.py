#!/usr/bin/env python3
"""
Build CelebiPMD icon theme from source PNGs.
Maps filenames to freedesktop standard names, scales to 48/64/128.
"""

import os
import shutil
from pathlib import Path
from PIL import Image

SRC = Path("/home/deadgirl/Documents/linuxricing/celebi icons")
OUT = Path("/home/deadgirl/Documents/celebi-pmd-kde/icons/CelebiPMD-icons")
SIZES = [48, 64, 128]

# (source filename, category, freedesktop name)
# where there are duplicates, best variant is chosen
ICON_MAP = [
    # apps
    ("calculator.png",       "apps",      "accessories-calculator"),
    ("firefox.png",          "apps",      "firefox"),
    ("notepad.png",          "apps",      "accessories-text-editor"),
    ("paintbrush.png",       "apps",      "applications-graphics"),
    ("terminal.png",         "apps",      "utilities-terminal"),
    ("videogame.png",        "apps",      "applications-games"),
    ("camera.png",           "apps",      "camera-photo"),
    ("media.png",            "apps",      "applications-multimedia"),
    ("gamer.png",            "apps",      "applications-games-controller"),
    ("antivirus-shield.png", "apps",      "preferences-system-firewall"),

    # places
    ("home.png",             "places",    "user-home"),
    ("empty-folder.png",     "places",    "folder"),
    ("opencontainer.png",    "places",    "folder-open"),
    ("download.png",         "places",    "folder-download"),
    ("cloud.png",            "places",    "folder-remote"),
    ("cloud-upload.png",     "places",    "folder-upload"),
    ("computer.png",         "places",    "computer"),
    ("network-connect-link.png", "places","network-workgroup"),
    ("earth-planet.png",     "places",    "internet-web-browser"),
    ("empty-map.png",        "places",    "folder-publicshare"),

    # mimetypes
    ("file.png",             "mimetypes", "text-x-generic"),
    ("file-with-leaf.png",   "mimetypes", "text-x-generic-template"),
    ("image.png",            "mimetypes", "image-x-generic"),
    ("picture.png",          "mimetypes", "image-jpeg"),
    ("music-file.png",       "mimetypes", "audio-x-generic"),
    ("pdf.png",              "mimetypes", "application-pdf"),
    ("zip.png",              "mimetypes", "application-zip"),
    ("zipfolder.png",        "mimetypes", "application-x-archive"),
    ("powerpoint-slide.png", "mimetypes", "application-vnd.ms-powerpoint"),
    ("table.png",            "mimetypes", "x-office-spreadsheet"),
    ("data-sheet.png",       "mimetypes", "x-office-spreadsheet-template"),
    ("movie.png",            "mimetypes", "video-x-generic"),
    ("paper-scroll.png",     "mimetypes", "application-x-generic-document"),

    # devices
    ("printer.png",          "devices",   "printer"),
    ("mic.png",              "devices",   "audio-input-microphone"),
    ("screen-light.png",     "devices",   "video-display"),
    ("screen-dark.png",      "devices",   "video-display-off"),
    ("battery.png",          "devices",   "battery"),

    # actions
    ("edit.png",             "actions",   "document-edit"),
    ("search.png",           "actions",   "system-search"),
    ("settings-gear.png",    "actions",   "configure"),
    ("gear.png",             "actions",   "preferences-system"),
    ("power-button.png",     "actions",   "system-shutdown"),
    ("powerbutton-alt.png",  "actions",   "system-reboot"),
    ("download1.png",        "actions",   "document-save"),
    ("upload1.png",          "actions",   "document-send"),
    ("arrow-left.png",       "actions",   "go-previous"),
    ("arrow-right.png",      "actions",   "go-next"),
    ("repeat.png",           "actions",   "media-playlist-repeat"),
    ("rewind-refresh.png",   "actions",   "view-refresh"),
    ("star.png",             "actions",   "bookmark-new"),
    ("link.png",             "actions",   "insert-link"),
    ("tag2.png",             "actions",   "tag"),
    ("clipboard.png",        "actions",   "edit-paste"),
    ("lock.png",             "actions",   "system-lock-screen"),
    ("flag.png",             "actions",   "flag"),
    ("map-location.png",     "actions",   "mark-location"),
    ("news.png",             "actions",   "news-subscribe"),
    ("printer-2.png",        "actions",   "document-print"),
    ("screen-questionmark.png", "actions","help-browser"),

    # status
    ("volume-up.png",        "status",    "audio-volume-high"),
    ("volume-down.png",      "status",    "audio-volume-low"),
    ("wifi.png",             "status",    "network-wireless-signal-excellent"),
    ("signalstrength.png",   "status",    "network-cellular-signal-excellent"),
    ("alarmclock.png",       "status",    "appointment-soon"),
    ("questionmark.png",     "status",    "dialog-question"),
    ("messages.png",         "status",    "mail-message"),

    # people/misc
    ("user.png",             "apps",      "system-users"),
    ("two-people.png",       "apps",      "system-users-group"),
    ("contacts.png",         "apps",      "x-office-address-book"),
    ("mail-letter.png",      "apps",      "internet-mail"),
    ("chat-bubble.png",      "apps",      "user-available"),
    ("music.png",            "apps",      "audio-player"),
    ("notes2.png",           "apps",      "accessories-notes"),
    ("calendar.png",         "apps",      "office-calendar"),
    ("clock.png",            "apps",      "clock"),
    ("weather.png",          "apps",      "weather-overcast"),
    ("tools.png",            "apps",      "applications-system"),
    ("letter-weird.png",     "apps",      "font-x-generic"),

    # trash
    ("empty-bin.png",        "places",    "user-trash"),
    ("full-recycle-bin.png", "places",    "user-trash-full"),

    # sprite (extras)
    ("celebi-sprite.png",    "apps",      "celebi-pmd"),
]


def build():
    if OUT.exists():
        shutil.rmtree(OUT)

    # create size/category dirs
    for size in SIZES:
        for _, cat, _ in ICON_MAP:
            (OUT / f"{size}x{size}" / cat).mkdir(parents=True, exist_ok=True)

    placed = []
    skipped = []

    for src_name, cat, dest_name in ICON_MAP:
        src_path = SRC / src_name
        if not src_path.exists():
            skipped.append(src_name)
            continue

        img = Image.open(src_path).convert("RGBA")

        for size in SIZES:
            dest_dir = OUT / f"{size}x{size}" / cat
            dest_path = dest_dir / f"{dest_name}.png"
            resized = img.resize((size, size), Image.LANCZOS)
            resized.save(dest_path, "PNG")

        placed.append((src_name, dest_name, cat))

    write_index_theme()

    print(f"placed {len(placed)} icons across {len(SIZES)} sizes")
    if skipped:
        print(f"skipped (not found): {skipped}")
    return placed


def write_index_theme():
    categories = sorted(set(cat for _, cat, _ in ICON_MAP))
    dirs = []
    for size in SIZES:
        for cat in categories:
            dirs.append(f"{size}x{size}/{cat}")

    dir_entries = "\n".join(
        f"\n[{size}x{size}/{cat}]\nSize={size}\nContext={cat.capitalize()}\nType=Fixed"
        for size in SIZES
        for cat in categories
    )

    content = f"""[Icon Theme]
Name=Celebi PMD
Comment=Icon theme inspired by Shiny Celebi from Pokemon Mystery Dungeon: Explorers of Time
Inherits=breeze,hicolor
Directories={",".join(dirs)}
{dir_entries}
"""
    (OUT / "index.theme").write_text(content)


if __name__ == "__main__":
    build()
