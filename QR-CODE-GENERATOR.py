import qrcode
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser

def generate_qr():
    data = entry.get()
    if not data:
        messagebox.showerror("Error", "Please enter some data to encode!")
        return

    filename = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
    if not filename:
        return

    # Generate and save the QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color.get(), back_color=bg_color.get())
    img.save(filename)

    # Display success message
    messagebox.showinfo("Success", f"QR Code saved as {filename}")

def update_preview():
    data = entry.get()
    if not data:
        qr_canvas.delete("all")
        qr_canvas.create_text(125, 125, text="Enter data to preview QR Code", fill="gray", font=("Arial", 10))
        return

    # Generate the QR code image for preview
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color.get(), back_color=bg_color.get())

    # Resize the QR code to fit the canvas if necessary
    max_canvas_size = 250  # Canvas size
    img_width, img_height = img.size
    if img_width > max_canvas_size or img_height > max_canvas_size:
        scale_factor = min(max_canvas_size / img_width, max_canvas_size / img_height)
        img = img.resize(
            (int(img_width * scale_factor), int(img_height * scale_factor)),
            Image.Resampling.LANCZOS
        )

    # Convert the image to a format suitable for tkinter
    img_tk = ImageTk.PhotoImage(img)

    # Update the canvas with the QR code
    qr_canvas.delete("all")
    qr_canvas.create_image(max_canvas_size // 2, max_canvas_size // 2, image=img_tk, anchor="center")
    qr_canvas.image = img_tk  # Store reference to avoid garbage collection

def select_fill_color():
    color = colorchooser.askcolor(title="Select Fill Color")[1]
    if color:
        fill_color.set(color)
        update_preview()

def select_bg_color():
    color = colorchooser.askcolor(title="Select Background Color")[1]
    if color:
        bg_color.set(color)
        update_preview()

# Create the main window
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("500x600")
root.configure(bg="#f0f0f0")

# Variables for colors
fill_color = tk.StringVar(value="black")
bg_color = tk.StringVar(value="white")

# Frame for input and options
frame = tk.Frame(root, bg="#f0f0f0", pady=10)
frame.pack(fill=tk.BOTH)

# Input label and entry field
tk.Label(frame, text="Enter Data to Encode:", font=("Arial", 14), bg="#f0f0f0").grid(row=0, column=0, columnspan=2, pady=5, padx=10, sticky="w")
entry = tk.Entry(frame, font=("Arial", 14), width=30)
entry.grid(row=1, column=0, columnspan=2, pady=5, padx=10)

# Color selection buttons
fill_color_btn = tk.Button(frame, text="Select Fill Color", font=("Arial", 12), bg="blue", fg="white", command=select_fill_color)
fill_color_btn.grid(row=2, column=0, pady=5, padx=5)
bg_color_btn = tk.Button(frame, text="Select BG Color", font=("Arial", 12), bg="blue", fg="white", command=select_bg_color)
bg_color_btn.grid(row=2, column=1, pady=5, padx=5)

# Generate button
generate_btn = tk.Button(frame, text="Generate QR Code", font=("Arial", 14), bg="#4CAF50", fg="white", command=generate_qr)
generate_btn.grid(row=3, column=0, columnspan=2, pady=10, padx=10)

# Canvas to display the QR code preview
qr_canvas = tk.Canvas(root, width=250, height=250, bg="#f0f0f0", highlightthickness=0)
qr_canvas.pack(pady=20)
qr_canvas.create_text(125, 125, text="Enter data to preview QR Code", fill="gray", font=("Arial", 10))

# Real-time preview update on typing
entry.bind("<KeyRelease>", lambda event: update_preview())

# Run the application
root.mainloop()
