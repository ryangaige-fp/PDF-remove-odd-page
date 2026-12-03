"""PDF Odd Page Remover. Updated GUI, original PDF filtering behavior retained."""
import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from tkinterdnd2 import DND_FILES, TkinterDnD
from pypdf import PdfReader, PdfWriter

APP_TITLE = "PDF Odd Page Remover"
WINDOW_SIZE = "620x500"


def remove_odd_pages(input_pdf, output_pdf, progress_callback=None):
    """Keep even-numbered PDF pages in the original order."""
    reader = PdfReader(input_pdf)
    writer = PdfWriter()
    total = len(reader.pages)
    for i, page in enumerate(reader.pages):
        if (i + 1) % 2 == 0:
            writer.add_page(page)
        if progress_callback and (i % 10 == 0 or i == total - 1):
            progress_callback(5 + int(((i + 1) / max(total, 1)) * 85))
    with open(output_pdf, "wb") as output:
        writer.write(output)
    if progress_callback:
        progress_callback(95)


def process_file(filepath, progress_callback=None):
    """Original ZIP behavior: replace the input PDF with its even-page version."""
    filepath = filepath.strip("{}")
    if not filepath.lower().endswith(".pdf"):
        raise ValueError("Please select or drop a PDF file.")
    temp_output = filepath + ".tmp"
    try:
        remove_odd_pages(filepath, temp_output, progress_callback)
        os.replace(temp_output, filepath)
    finally:
        if os.path.exists(temp_output):
            try:
                os.remove(temp_output)
            except OSError:
                pass
    if progress_callback:
        progress_callback(100)
    return filepath


class PdfOddPageRemoverApp:
    def __init__(self):
        self.app = TkinterDnD.Tk()
        self.app.title(APP_TITLE)
        self.app.geometry(WINDOW_SIZE)
        self.app.minsize(620, 480)
        self.output_path = ""
        self.processing = False
        self.status_text = tk.StringVar(value="Ready")
        self.detail_text = tk.StringVar(value="Drop a PDF file below or choose one from your computer.")
        self.progress_text = tk.StringVar(value="0%")
        self._build_gui()

    def _build_gui(self):
        style = ttk.Style(self.app)
        try:
            style.theme_use("vista")
        except tk.TclError:
            pass

        main = ttk.Frame(self.app, padding=24)
        main.pack(fill="both", expand=True)
        ttk.Label(main, text="PDF Odd Page Remover", font=("Arial", 20, "bold")).pack(anchor="w")
        ttk.Label(
            main,
            text="Removes odd-numbered pages, keeps even pages in their original order, and replaces the original PDF.",
            font=("Arial", 10),
            wraplength=550,
        ).pack(anchor="w", pady=(4, 18))

        self.drop_frame = tk.Frame(
            main, bg="#f4f6f8", highlightbackground="#9aa4ad",
            highlightthickness=1, cursor="hand2", height=125,
        )
        self.drop_frame.pack(fill="x")
        self.drop_frame.pack_propagate(False)
        self.drop_label = tk.Label(
            self.drop_frame, text="Drag and drop a PDF file here",
            bg="#f4f6f8", fg="#263238", font=("Arial", 13, "bold"),
        )
        self.drop_label.pack(expand=True)
        for widget in (self.drop_frame, self.drop_label):
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind("<<Drop>>", self._on_drop)

        button_row = ttk.Frame(main)
        button_row.pack(fill="x", pady=(16, 10))
        self.browse_button = ttk.Button(button_row, text="Choose PDF", command=self._choose_file)
        self.browse_button.pack(side="left")
        self.open_folder_button = ttk.Button(
            button_row, text="Open Output Folder", command=self._open_output_folder, state="disabled"
        )
        self.open_folder_button.pack(side="left", padx=(10, 0))

        self.progress = ttk.Progressbar(main, mode="determinate", maximum=100)
        self.progress.pack(fill="x", pady=(0, 8))
        ttk.Label(main, textvariable=self.progress_text, font=("Arial", 9)).pack(anchor="e", pady=(0, 6))
        ttk.Label(main, textvariable=self.status_text, font=("Arial", 10, "bold")).pack(anchor="w")
        ttk.Label(
            main, textvariable=self.detail_text, font=("Arial", 9), wraplength=550
        ).pack(anchor="w", pady=(3, 0))

    def _set_progress(self, value):
        value = max(0, min(100, int(value)))
        self.progress["value"] = value
        self.progress_text.set(f"{value}%")

    def _choose_file(self):
        if self.processing:
            return
        path = filedialog.askopenfilename(title="Choose a PDF file", filetypes=[("PDF files", "*.pdf")])
        if path:
            self._start_processing(path)

    def _on_drop(self, event):
        if self.processing:
            return
        files = self.app.tk.splitlist(event.data)
        if files:
            self._start_processing(files[0])  # Preserve original single-file behavior.

    def _start_processing(self, filepath):
        filepath = filepath.strip("{}")
        if not filepath.lower().endswith(".pdf"):
            messagebox.showerror(APP_TITLE, "Please select or drop a PDF file.")
            return
        self.processing = True
        self.output_path = ""
        self.status_text.set("Processing...")
        self.detail_text.set(os.path.basename(filepath))
        self.browse_button.config(state="disabled")
        self.open_folder_button.config(state="disabled")
        self._set_progress(0)
        threading.Thread(target=self._process_in_background, args=(filepath,), daemon=True).start()

    def _process_in_background(self, filepath):
        try:
            # Tk operations are dispatched back to the main thread via a polled queue.
            from queue import Queue
            self._progress_queue = Queue()
            def report(value):
                self._progress_queue.put(("progress", value))
            self.app.after(50, self._drain_queue)
            output = process_file(filepath, report)
            self._progress_queue.put(("complete", output))
        except Exception as exc:
            self._progress_queue.put(("error", str(exc)))

    def _drain_queue(self):
        if not hasattr(self, "_progress_queue"):
            return
        from queue import Empty
        while True:
            try:
                kind, payload = self._progress_queue.get_nowait()
            except Empty:
                break
            if kind == "progress":
                self._set_progress(payload)
            elif kind == "complete":
                self._processing_complete(payload)
            elif kind == "error":
                self._processing_failed(payload)
        if self.processing:
            self.app.after(50, self._drain_queue)

    def _processing_complete(self, filepath):
        self.processing = False
        self.output_path = filepath
        self._set_progress(100)
        self.status_text.set("Done")
        self.detail_text.set(f"Saved (original PDF replaced): {filepath}")
        self.browse_button.config(state="normal")
        self.open_folder_button.config(state="normal")

    def _processing_failed(self, error_message):
        self.processing = False
        self._set_progress(0)
        self.status_text.set("Could not process the file")
        self.detail_text.set(error_message)
        self.browse_button.config(state="normal")
        self.open_folder_button.config(state="disabled")
        messagebox.showerror(APP_TITLE, error_message)

    def _open_output_folder(self):
        if self.output_path:
            os.startfile(os.path.dirname(self.output_path))

    def run(self):
        self.app.mainloop()


if __name__ == "__main__":
    PdfOddPageRemoverApp().run()
