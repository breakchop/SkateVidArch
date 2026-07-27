import tkinter as tk
from tkinter import messagebox
import json
import os

# Metadata file location (same folder as this script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
METADATA_FILE = os.path.join(BASE_DIR, "metadata.json")


def load_metadata():
    if not os.path.exists(METADATA_FILE):
        with open(METADATA_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f, indent=4)

    with open(METADATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_metadata(data):
    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


metadata = load_metadata()


def refresh_video_list():
    video_list.delete(0, tk.END)

    for video_name in metadata:
        video_list.insert(tk.END, video_name)


def add_video():
    add_window = tk.Toplevel(root)
    add_window.title("Add Video")
    add_window.geometry("350x300")

    fields = [
        "Brand Name",
        "Title",
        "Release Year",
        "Skaters Featured"
    ]

    entries = {}

    for i, field in enumerate(fields):
        label = tk.Label(add_window, text=field)
        label.pack(anchor="w", padx=10)

        entry = tk.Entry(add_window, width=40)
        entry.pack(padx=10, pady=5)

        entries[field] = entry

    def save_video():
        brand = entries["Brand Name"].get().strip()
        title = entries["Title"].get().strip()
        year = entries["Release Year"].get().strip()
        skaters = entries["Skaters Featured"].get().strip()

        if not brand or not title:
            messagebox.showerror(
                "Missing Information",
                "Brand Name and Title are required."
            )
            return

        video_name = title

        metadata[video_name] = {
            "Brand Name": brand,
            "Title": title,
            "Release Year": year,
            "Skaters Featured": skaters
        }

        save_metadata(metadata)
        refresh_video_list()

        add_window.destroy()

    save_button = tk.Button(
        add_window,
        text="Save",
        command=save_video
    )
    save_button.pack(pady=15)


# Main window
root = tk.Tk()
root.title("Video Metadata Generator")
root.geometry("500x400")

title_label = tk.Label(
    root,
    text="Generated Videos",
    font=("Arial", 14)
)
title_label.pack(pady=10)

video_list = tk.Listbox(
    root,
    width=50,
    height=15
)
video_list.pack()

add_button = tk.Button(
    root,
    text="Add",
    width=15,
    command=add_video
)
add_button.pack(pady=20)

refresh_video_list()

root.mainloop()