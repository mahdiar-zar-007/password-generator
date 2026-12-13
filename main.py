
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("Password Generator")
app.geometry("500x600")
app.resizable(False, False)

# Main container
main_frame = ctk.CTkFrame(
    app,
    width=400,
    height=500,
    corner_radius=20
)
main_frame.pack(padx=30, pady=40, fill="both", expand=True)

# Title
title = ctk.CTkLabel(
    main_frame,
    text="Password Generator",
    font=("Arial", 26, "bold")
)
title.pack(pady=(30, 25))

# Password entry
password_entry = ctk.CTkEntry(
    main_frame,
    width=300,
    height=45,
    placeholder_text="Your password will appear here..."
)
password_entry.pack(pady=15)

# Generate button
generate_button = ctk.CTkButton(
    main_frame,
    text="Generate Password",
    width=200,
    height=40
)
generate_button.pack(pady=20)

app.mainloop()
