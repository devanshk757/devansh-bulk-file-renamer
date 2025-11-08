# Devansh Karia | Enrollment: 92510133006 | BTech ICT, 3rd Sem

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from pathlib import Path

class DevanshRenamerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Bulk File Renamer – Devansh Karia")
        self.root.geometry("900x710")
        self.root.resizable(True, True)
        self.user_folder = tk.StringVar() 
        self.prefix_entry = tk.StringVar()
        self.suffix_entry = tk.StringVar()
        self.replace_old_entry = tk.StringVar()
        self.replace_new_entry = tk.StringVar()
        self.full_name_entry = tk.StringVar()
        self.file_ext_entry = tk.StringVar()
        self.recursive_flag = tk.BooleanVar(value=False)
        self.status_msg = tk.StringVar(value="Welcome, Devansh!")
        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="12")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        title_label = ttk.Label(main_frame, text="Bulk File Renamer – Devansh", font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 18))
        row = 1
        ttk.Label(main_frame, text="Folder:", font=("Arial", 10)).grid(row=row, column=0, sticky=tk.W)
        ttk.Entry(main_frame, textvariable=self.user_folder, width=55).grid(row=row, column=1, padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_folder).grid(row=row, column=2, pady=5)
        row += 1
        ttk.Separator(main_frame, orient='horizontal').grid(row=row, column=0, columnspan=3, sticky="ew", pady=12)
        row += 1
        ttk.Label(main_frame, text="Options", font=("Arial", 13)).grid(row=row, column=0, columnspan=3, pady=(0,6), sticky=tk.W)
        row += 1
        ttk.Label(main_frame, text="Prefix:").grid(row=row, column=0, sticky=tk.W)
        ttk.Entry(main_frame, textvariable=self.prefix_entry, width=48).grid(row=row, column=1, columnspan=2, padx=5, pady=3, sticky="ew")
        row += 1
        ttk.Label(main_frame, text="Suffix:").grid(row=row, column=0, sticky=tk.W)
        ttk.Entry(main_frame, textvariable=self.suffix_entry, width=48).grid(row=row, column=1, columnspan=2, padx=5, pady=3, sticky="ew")
        row += 1
        ttk.Label(main_frame, text="Replace:").grid(row=row, column=0, sticky=tk.W)
        rep_frame = ttk.Frame(main_frame)
        rep_frame.grid(row=row, column=1, columnspan=2, sticky="ew", padx=3, pady=3)
        ttk.Entry(rep_frame, textvariable=self.replace_old_entry, width=22).pack(side=tk.LEFT)
        ttk.Label(rep_frame, text="→").pack(side=tk.LEFT, padx=6)
        ttk.Entry(rep_frame, textvariable=self.replace_new_entry, width=22).pack(side=tk.LEFT, padx=(3,0))
        row += 1
        ttk.Label(main_frame, text="Full Rename (base name):").grid(row=row, column=0, sticky=tk.W)
        ttk.Entry(main_frame, textvariable=self.full_name_entry, width=48).grid(row=row, column=1, columnspan=2, padx=5, pady=3, sticky="ew")
        row += 1
        ttk.Label(main_frame, text="Extension:").grid(row=row, column=0, sticky=tk.W)
        ext_frame = ttk.Frame(main_frame)
        ext_frame.grid(row=row, column=1, columnspan=2, sticky="ew", padx=3, pady=3)
        ttk.Entry(ext_frame, textvariable=self.file_ext_entry, width=18).pack(side=tk.LEFT)
        ttk.Label(ext_frame, text="(e.g. .jpg .txt)").pack(side=tk.LEFT, padx=6)
        row += 1
        ttk.Checkbutton(main_frame, text="Recursive", variable=self.recursive_flag).grid(row=row, column=0, columnspan=3, sticky=tk.W, pady=7)
        row += 1
        ttk.Separator(main_frame, orient='horizontal').grid(row=row, column=0, columnspan=3, sticky="ew", pady=12)
        row += 1
        bframe = ttk.Frame(main_frame)
        bframe.grid(row=row, column=0, columnspan=3)
        ttk.Button(bframe, text="Preview", command=self.preview).grid(row=0, column=0, padx=7)
        ttk.Button(bframe, text="Rename", command=self.rename_files).grid(row=0, column=1, padx=7)
        ttk.Button(bframe, text="About Me", command=self.show_about).grid(row=0, column=2, padx=7)
        ttk.Button(bframe, text="Clear", command=self.reset_ui).grid(row=0, column=3, padx=7)
        row += 1
        ttk.Label(main_frame, text="Preview / Log", font=("Arial", 13)).grid(row=row, column=0, columnspan=3, pady=(10, 6), sticky=tk.W)
        row += 1
        self.log_area = scrolledtext.ScrolledText(main_frame, height=12, width=82, font=("Consolas", 10), wrap=tk.WORD)
        self.log_area.grid(row=row, column=0, columnspan=3, pady=4)
        main_frame.rowconfigure(row, weight=1)
        row += 1
        statusbar = ttk.Label(main_frame, textvariable=self.status_msg, relief=tk.SUNKEN, anchor=tk.W)
        statusbar.grid(row=row, column=0, columnspan=3, sticky="ew", pady=(10,0))

    def browse_folder(self):
        folder = filedialog.askdirectory(title="Select Folder")
        if folder:
            self.user_folder.set(folder)
            self.append_log(f"Folder selected: {folder}")

    def append_log(self, msg):
        self.log_area.insert(tk.END, msg + "\n")
        self.log_area.see(tk.END)

    def reset_ui(self):
        self.prefix_entry.set("")
        self.suffix_entry.set("")
        self.replace_old_entry.set("")
        self.replace_new_entry.set("")
        self.full_name_entry.set("")
        self.file_ext_entry.set("")
        self.recursive_flag.set(False)
        self.log_area.delete(1.0, tk.END)
        self.status_msg.set("Ready")

    def validate(self):
        if not self.user_folder.get():
            messagebox.showerror("Error", "Please select a folder.")
            return False
        if not Path(self.user_folder.get()).exists():
            messagebox.showerror("Error", "Selected folder does not exist.")
            return False
        if not any([self.prefix_entry.get(), self.suffix_entry.get(), self.replace_old_entry.get(), self.full_name_entry.get()]):
            messagebox.showerror("Error", "Enter at least one rename option.")
            return False
        return True

    def get_files(self):
        folder = Path(self.user_folder.get())
        ext = self.file_ext_entry.get().lower()
        recursive = self.recursive_flag.get()
        if recursive:
            files = [f for f in folder.rglob("*") if f.is_file()]
        else:
            files = [f for f in folder.glob("*") if f.is_file()]
        if ext:
            files = [f for f in files if f.suffix.lower() == ext]
        files = [f for f in files if not f.name.startswith('.') and not f.name.startswith('~$')]
        return files

    def make_new_name(self, file_path, index):
        if self.full_name_entry.get():
            ext = file_path.suffix
            return f"{self.full_name_entry.get()}{index}{ext}"
        name = file_path.stem
        ext = file_path.suffix
        if self.replace_old_entry.get() in name:
            name = name.replace(self.replace_old_entry.get(), self.replace_new_entry.get())
        if self.prefix_entry.get():
            name = self.prefix_entry.get() + name
        if self.suffix_entry.get():
            name = name + self.suffix_entry.get()
        return name + ext

    def preview(self):
        if not self.validate():
            return
        self.log_area.delete(1.0, tk.END)
        files = self.get_files()
        if not files:
            self.append_log("No files matched!")
            self.status_msg.set("No files found.")
            return
        self.append_log("="*48 + "\nPreview Mode | Devansh" + "\n" + "="*48)
        to_rename = []
        for idx, f in enumerate(files, 1):
            new_name = self.make_new_name(f, idx)
            if new_name != f.name or self.full_name_entry.get():
                to_rename.append((f, new_name))
                self.append_log(f"{f.name} --> {new_name}")
        self.status_msg.set(f"Preview: {len(to_rename)} file(s) will be renamed")
        self.append_log("="*48)

    def rename_files(self):
        if not self.validate():
            return
        go = messagebox.askyesno("Rename?", "Go ahead and rename? This cannot be undone.")
        if not go:
            return
        self.log_area.delete(1.0, tk.END)
        files = self.get_files()
        if not files:
            self.append_log("No files matched!")
            self.status_msg.set("No files found.")
            return
        success, errors = 0, 0
        for idx, f in enumerate(files, 1):
            new_name = self.make_new_name(f, idx)
            if new_name == f.name and not self.full_name_entry.get():
                continue
            new_path = f.parent / new_name
            try:
                if new_path.exists():
                    self.append_log(f"Skipped {f.name} (exists)")
                    errors += 1
                    continue
                f.rename(new_path)
                self.append_log(f"Renamed: {f.name} --> {new_name}")
                success += 1
            except Exception as e:
                self.append_log(f"Error: {f.name} ({e})")
                errors += 1
        self.status_msg.set(f"Renamed {success} | Errors {errors}")
        messagebox.showinfo("Done", f"Renamed: {success}\nErrors: {errors}")

    def show_about(self):
        messagebox.showinfo("About", "Bulk File Renamer\nCreated by Devansh Karia\nEnrollment: 92510133006\nBTech ICT, 3rd Sem")

def main():
    root = tk.Tk()
    DevanshRenamerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
