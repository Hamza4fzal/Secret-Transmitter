import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import secrets

# --- THE VERNAM LOGIC (Same as before, just cleaner) ---


def generate_pad(length):
    return [secrets.randbelow(256) for _ in range(length)]


def vernam_encrypt(plaintext, key):
    plaintext_int = [ord(char) for char in plaintext]
    ciphertext = [m ^ k for m, k in zip(plaintext_int, key)]
    return ciphertext


def vernam_decrypt(ciphertext, key):
    decrypted_int = [c ^ k for c, k in zip(ciphertext, key)]
    return "".join(chr(i) for i in decrypted_int)


def format_hex(int_list):
    return " ".join(f"{x:02X}" for x in int_list)

# --- THE GUI APPLICATION ---


class MilitaryCommsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("VERNAM SECURE TERMINAL - LEVEL 5 CLEARANCE")
        self.root.geometry("900x650")
        self.root.configure(bg="#0f0f0f")  # Dark background

        # Storage for the current transmission
        self.current_key = None
        self.current_ciphertext = None

        # Styles (Green on Black for that Matrix/Military look)
        self.style_bg = "#0f0f0f"
        self.style_fg = "#00ff00"  # Bright Green
        self.style_font = ("Courier New", 12)
        self.style_btn_bg = "#1a1a1a"

        self.setup_ui()

    def setup_ui(self):
        # --- HEADER ---
        header_frame = tk.Frame(self.root, bg=self.style_bg, pady=10)
        header_frame.pack(fill="x")

        tk.Label(header_frame, text="[ SECURE TACTICAL LINK: ACTIVE ]",
                 font=("Courier New", 18, "bold"), bg=self.style_bg, fg=self.style_fg).pack()

        # --- MAIN CONTENT AREA (Split into Left and Right) ---
        content_frame = tk.Frame(self.root, bg=self.style_bg)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # === LEFT SIDE: CHECKPOINT (SENDER) ===
        left_frame = tk.LabelFrame(content_frame, text=" CHECKPOINT ALPHA (SENDER) ",
                                   font=("Courier New", 10, "bold"), bg=self.style_bg, fg="cyan", bd=2, relief="groove")
        left_frame.pack(side="left", fill="both", expand=True, padx=10)

        tk.Label(left_frame, text="Enter Tactical Message:", bg=self.style_bg,
                 fg="cyan", font=self.style_font).pack(pady=5, anchor="w")

        self.input_text = tk.Entry(
            left_frame, bg="#222", fg="white", font=self.style_font, insertbackground="white")
        self.input_text.pack(fill="x", padx=10, pady=5)

        self.btn_encrypt = tk.Button(left_frame, text="GENERATE KEY & TRANSMIT >>",
                                     bg="#004400", fg="white", font=("Courier New", 11, "bold"),
                                     activebackground="#006600", activeforeground="white",
                                     command=self.encrypt_sequence)
        self.btn_encrypt.pack(pady=15)

        # Console Log for Sender
        tk.Label(left_frame, text="Transmission Log:", bg=self.style_bg,
                 fg="gray", font=("Courier New", 10)).pack(anchor="w", padx=10)
        self.sender_log = scrolledtext.ScrolledText(
            left_frame, height=15, bg="#111", fg=self.style_fg, font=("Courier New", 10))
        self.sender_log.pack(fill="both", expand=True, padx=10, pady=5)

        # === RIGHT SIDE: BATTLEFIELD (RECEIVER) ===
        right_frame = tk.LabelFrame(content_frame, text=" UNIT BRAVO (RECEIVER) ",
                                    font=("Courier New", 10, "bold"), bg=self.style_bg, fg="orange", bd=2, relief="groove")
        right_frame.pack(side="right", fill="both", expand=True, padx=10)

        # Status Indicator
        self.status_label = tk.Label(right_frame, text="WAITING FOR SIGNAL...",
                                     bg=self.style_bg, fg="gray", font=("Courier New", 12, "italic"))
        self.status_label.pack(pady=20)

        self.btn_decrypt = tk.Button(right_frame, text="<< DECRYPT SIGNAL",
                                     bg="#442200", fg="white", font=("Courier New", 11, "bold"),
                                     activebackground="#663300", activeforeground="white",
                                     state="disabled", command=self.decrypt_sequence)
        self.btn_decrypt.pack(pady=5)

        # Output Display
        tk.Label(right_frame, text="Decrypted Intel:", bg=self.style_bg,
                 fg="orange", font=self.style_font).pack(anchor="w", padx=10, pady=(20, 5))

        self.output_display = tk.Text(right_frame, height=4, bg="#222", fg="orange", font=(
            "Courier New", 14, "bold"), state="disabled")
        self.output_display.pack(fill="x", padx=10, pady=5)

        # Console Log for Receiver
        tk.Label(right_frame, text="Receiver Log (Hex Dump):", bg=self.style_bg,
                 fg="gray", font=("Courier New", 10)).pack(anchor="w", padx=10)
        self.receiver_log = scrolledtext.ScrolledText(
            right_frame, height=10, bg="#111", fg="orange", font=("Courier New", 10))
        self.receiver_log.pack(fill="both", expand=True, padx=10, pady=5)

    # --- LOGIC ---
    def log_sender(self, text):
        self.sender_log.insert(tk.END, text + "\n")
        self.sender_log.see(tk.END)

    def log_receiver(self, text):
        self.receiver_log.insert(tk.END, text + "\n")
        self.receiver_log.see(tk.END)

    def encrypt_sequence(self):
        msg = self.input_text.get()
        if not msg:
            messagebox.showwarning(
                "Command Error", "Field cannot be empty, soldier!")
            return

        self.sender_log.delete(1.0, tk.END)
        self.receiver_log.delete(1.0, tk.END)

        self.log_sender("[SYSTEM] Initiating Vernam Protocol...")

        # 1. Generate Key
        self.current_key = generate_pad(len(msg))
        key_hex = format_hex(self.current_key)
        self.log_sender(f"[KEY GEN] {key_hex}")

        # 2. Encrypt
        self.current_ciphertext = vernam_encrypt(msg, self.current_key)
        cipher_hex = format_hex(self.current_ciphertext)

        self.log_sender("[ENCRYPTING] XOR Operation complete.")
        self.log_sender(f"[TRANSMITTING] {cipher_hex}")
        self.log_sender(">>> SIGNAL SENT >>>")

        # 3. Update Receiver UI to simulate arrival
        self.status_label.config(text="ENCRYPTED SIGNAL RECEIVED", fg="red")
        self.log_receiver(f"[INCOMING HEX STREAM]\n{cipher_hex}")
        self.log_receiver("\n[WARNING] Content unreadable without key.")

        self.btn_decrypt.config(state="normal", bg="#cc6600")

        # Clear previous output
        self.output_display.config(state="normal")
        self.output_display.delete(1.0, tk.END)
        self.output_display.config(state="disabled")

    def decrypt_sequence(self):
        if not self.current_ciphertext or not self.current_key:
            return

        self.log_receiver("\n[SYSTEM] Applying One-Time Pad Key...")

        # Decrypt
        decrypted_msg = vernam_decrypt(
            self.current_ciphertext, self.current_key)

        self.log_receiver("[SUCCESS] Message reconstructed.")

        self.output_display.config(state="normal")
        self.output_display.delete(1.0, tk.END)
        self.output_display.insert(tk.END, decrypted_msg)
        self.output_display.config(state="disabled")

        self.status_label.config(
            text="SECURE CONNECTION ESTABLISHED", fg=self.style_fg)
        self.btn_decrypt.config(state="disabled", bg="#442200")


if __name__ == "__main__":
    root = tk.Tk()
    app = MilitaryCommsApp(root)
    root.mainloop()
