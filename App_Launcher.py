import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os
import threading


class OCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("OCR Tool - Made by DuyLearningIT")
        self.root.geometry("600x500")

        # Simple UI
        tk.Label(root, text="OCR Tool", font=("Arial", 14, "bold")).pack(pady=10)

        self.btn_select = tk.Button(root, text="📂 Choose a file (PDF/Image)", command=self.select_file, height=2,
                                    bg="#4CAF50", fg="black")
        self.btn_select.pack(fill=tk.X, padx=20)

        self.txt_result = scrolledtext.ScrolledText(root, height=15)
        self.txt_result.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.btn_save = tk.Button(root, text="💾 Save with the format .txt", command=self.save_file, state=tk.DISABLED)
        self.btn_save.pack(pady=5)
        self.btn_exit = tk.Button(root, text="Exit", command=root.destroy)
        self.btn_exit.pack(pady=10, padx=20)
        self.text = ""

    def select_file(self):
        file_path = filedialog.askopenfilename(initialdir="/")
        self.text = ""
        if file_path:
            self.txt_result.delete(1.0, tk.END)
            self.txt_result.insert(tk.END, "⏳ Processing...\n")
            threading.Thread(target=self.process_ocr, args=(file_path,)).start()

    def process_ocr(self, file_path):
        try:
            check_pages = 0
            text_result = ""
            if file_path.lower().endswith('.pdf'):
                pages = convert_from_path(file_path)
                # Check the number of pages
                check_pages = len(pages)
                for i, page in enumerate(pages):
                    text_result += f"\n--- Page {i + 1} ---\n"
                    self.txt_result.insert(tk.END, f"⏳ Reading page: {i+1} / {check_pages}....\n")
                    self.text += pytesseract.image_to_string(page, lang='eng')
            else:
                img = Image.open(file_path)
                self.text = pytesseract.image_to_string(img, lang='eng')
            # If the number of pages is greater than 3--> Then don't show the text
            if check_pages > 3:
                self.root.after(0, lambda: self.show_result('Your text file is ready to download !'))
            else:
                self.root.after(0, lambda: self.show_result(self.text))

            self.btn_save.config(state=tk.NORMAL)
        except Exception as e:
            self.root.after(0, lambda: self.show_result(f"Error: {e}"))

    def show_result(self, text):
        self.txt_result.delete(1.0, tk.END)
        self.txt_result.insert(tk.END, text)

    def save_file(self):
        content = self.text
        save_path = filedialog.asksaveasfilename(defaultextension=".txt", initialdir="/")
        if save_path:
            with open(save_path, 'w', encoding='utf-8') as f:
                f.write(content)
            messagebox.showinfo("Done", "Saved the file successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = OCRApp(root)
    root.mainloop()