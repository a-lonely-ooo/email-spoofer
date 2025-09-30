#Give credits: @a_lonely_ooo, @we_are_kokalas

import requests
import tkinter as tk
from tkinter import messagebox

URL = "https://shahad.top/spoofer.php"

headers = {
    'authority': 'shahad.top',
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'max-age=0',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://shahad.top',
    'referer': 'https://shahad.top/spoofer.php',
    'sec-ch-ua': '"Not-A.Brand";v="99", "Chromium";v="124"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"Android"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36',
}

# email sending fuction
def send_email():
    data = {
        'license': 'atelegramuser',
        'sender_name': sender_name_entry.get(),
        'from_email': from_email_entry.get(),
        'to_email': to_email_entry.get(),
        'subject': subject_entry.get(),
        'message': message_text.get("1.0", tk.END),
        'submit': '1',
    }

    try:
        response = requests.post(URL, headers=headers, data=data)
        if response.status_code == 200:
            messagebox.showinfo("Success", "Email sent successfully!")
        else:
            messagebox.showerror("Error", f"Failed with status code {response.status_code}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

#===andi mandi sandi kisine ui copy iya/change kiya to.....===#
import tkinter as tk
from tkinter import messagebox
import threading

TOTAL_CREDITS_START = 50
credits_left = TOTAL_CREDITS_START

def ui_send_wrapper():
    """
    Calls your existing send_email() in a background thread,
    decrements credits if no exception raised. No confirmations.
    """
    global credits_left
    if credits_left <= 0:
        messagebox.showwarning("No credits", "Credits khatam ho gaye hain.")
        return

   
    send_btn.config(state="disabled", text="Sending...")

    def worker():
        global credits_left
        try:
          
            send_email()
        except Exception as e:
          
            messagebox.showerror("Send error", str(e))
        else:
          
            credits_left -= 1
            credits_label.after(0, lambda: credits_label.config(text=f"{credits_left} / {TOTAL_CREDITS_START} Credits left"))
        finally:
           
            send_btn.after(0, lambda: send_btn.config(state="normal", text="Send"))

    t = threading.Thread(target=worker, daemon=True)
    t.start()


# ---------- UI aur credit Badalne walo ki mkc ----------
root = tk.Tk()
root.title("Email Tool")
root.geometry("520x600")
root.configure(bg="#121212")
root.resizable(False, False)


title = tk.Label(root, text="📨 Email Tool", font=("Segoe UI", 16, "bold"), fg="#e6fff2", bg="#121212")
title.pack(pady=(12,6))


form = tk.Frame(root, bg="#181818")
form.pack(padx=16, pady=8, fill="both", expand=True)

lbl_style = {"font":("Segoe UI",10), "fg":"#dcdcdc", "bg":"#181818"}

def labeled_entry(parent, text):
    lbl = tk.Label(parent, text=text, **lbl_style)
    lbl.pack(anchor="w", padx=6, pady=(8,2))
    ent = tk.Entry(parent, font=("Segoe UI",11), bd=0, relief="flat",
                   highlightthickness=1, highlightbackground="#2b2b2b")
    ent.pack(fill="x", padx=6, pady=(0,6))
    return ent


sender_name_entry = labeled_entry(form, "Sender Name:")
from_email_entry = labeled_entry(form, "From Email:")
to_email_entry = labeled_entry(form, "To Email:")
subject_entry = labeled_entry(form, "Subject:")

msg_lbl = tk.Label(form, text="Message:", **lbl_style)
msg_lbl.pack(anchor="w", padx=6, pady=(8,2))
message_text = tk.Text(form, height=10, font=("Segoe UI",11), bd=0, wrap="word",
                       highlightthickness=1, highlightbackground="#2b2b2b")
message_text.pack(fill="both", padx=6, pady=(0,6), expand=False)


bottom = tk.Frame(root, bg="#121212")
bottom.pack(fill="x", padx=16, pady=(0,12))

send_btn = tk.Button(bottom, text="Send", command=ui_send_wrapper,
                     font=("Segoe UI",12,"bold"), bd=0, padx=14, pady=8)
send_btn.pack(side="left", padx=(0,8))

credits_label = tk.Label(bottom, text=f"{credits_left} / {TOTAL_CREDITS_START} Credits left",
                         font=("Segoe UI",11,"bold"), fg="#a8ffcf", bg="#121212")
credits_label.pack(side="right")


footer = tk.Label(root, text="Made by @a_lonely_ooo — UI only.", font=("Segoe UI",9),
                  fg="#9aa0a0", bg="#121212")
footer.pack(side="bottom", pady=(0,8))


if __name__ == "__main__":
    root.mainloop()
# ====== Repo Par star de dena bohot mehenat se banaya hun for free ======
