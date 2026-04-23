import os
from tkinter import Tk, Label, Button, filedialog
from tkinterdnd2 import TkinterDnD, DND_FILES
from pypdf import PdfReader, PdfWriter


def remove_odd_pages(input_pdf, output_pdf):
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    for i, page in enumerate(reader.pages):
        if (i + 1) % 2 == 0:  # keep even pages only
            writer.add_page(page)

    with open(output_pdf, "wb") as f:
        writer.write(f)


def process_file(filepath):
    filepath = filepath.strip("{}")  # fix for Windows drag-drop formatting
    if not filepath.lower().endswith(".pdf"):
        status_label.config(text="Please drop a valid PDF file")
        return

    temp_output = filepath + ".tmp"

    try:
        # create temp file with even pages
        remove_odd_pages(filepath, temp_output)

        # overwrite original file
        os.replace(temp_output, filepath)

        status_label.config(text=f"Done: {os.path.basename(filepath)} (overwritten)")
    except Exception as e:
        status_label.config(text=f"Error: {str(e)}")


def on_drop(event):
    files = root.tk.splitlist(event.data)
    if files:
        process_file(files[0])


def browse_file():
    filepath = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    if filepath:
        process_file(filepath)


# Create app window
root = TkinterDnD.Tk()
root.title("PDF Odd Page Remover")
root.geometry("400x250")

# UI elements
Label(root, text="Drag & Drop PDF Here", font=("Arial", 14)).pack(pady=20)

drop_area = Label(root, text="Drop File", relief="ridge", width=30, height=5)
drop_area.pack(pady=10)

drop_area.drop_target_register(DND_FILES)
drop_area.dnd_bind("<<Drop>>", on_drop)

Button(root, text="Browse File", command=browse_file).pack(pady=10)

status_label = Label(root, text="", wraplength=350)
status_label.pack(pady=10)

root.mainloop()