import pyperclip
import customtkinter as ctk
from generator import generate_password

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("Password Generator")
app.geometry("500x750+500+0")
app.resizable(False, False)

# Main container
main_frame = ctk.CTkFrame(
    app,
    width=400,
    height=500,
    corner_radius=20
)
main_frame.pack(padx=30, pady=(15, 40), fill="both", expand=True)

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
copy_status = ctk.CTkLabel(
    main_frame,
    text="",
    text_color="#55cc88"
)

copy_status.pack()

error_label = ctk.CTkLabel(
    main_frame,
    text="",
    text_color="#ff5555",
    font=("Arial", 12)
)
error_label.pack()

# Password options container
options_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)
options_frame.pack(pady=15, padx=30, fill="x")

# Options title
options_title = ctk.CTkLabel(
    options_frame,
    text="Password Options",
    font=("Arial", 16, "bold")
)
options_title.pack(anchor="w", pady=(0, 5))


uppercase_var = ctk.BooleanVar(value=True)
lowercase_var = ctk.BooleanVar(value=True)
numbers_var = ctk.BooleanVar(value=True)
symbols_var = ctk.BooleanVar(value=False)

uppercase_checkbox = ctk.CTkCheckBox(
    options_frame,
    text="Uppercase Letters (A-Z)",
    variable=uppercase_var
)
uppercase_checkbox.pack(anchor="w", pady=6)

lowercase_checkbox = ctk.CTkCheckBox(
    options_frame,
    text="Lowercase Letters (a-z)",
    variable=lowercase_var
)
lowercase_checkbox.pack(anchor="w", pady=6)

numbers_checkbox = ctk.CTkCheckBox(
    options_frame,
    text="Numbers (0-9)",
    variable=numbers_var
)
numbers_checkbox.pack(anchor="w", pady=6)

symbols_checkbox = ctk.CTkCheckBox(
    options_frame,
    text="Symbols (!@#$...)",
    variable=symbols_var
)
symbols_checkbox.pack(anchor="w", pady=6)


def update_length(value):
    length_value.configure(text=str(int(value)))
    
# Password length section
# Password length section
length_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)
length_frame.pack(padx=30, pady=15, fill="x")


# Update slider value
def update_length(value):
    length_value.configure(text=str(int(value)))


# Password length title
length_title = ctk.CTkLabel(
    length_frame,
    text="Password Length",
    font=("Arial", 16, "bold")
)
length_title.pack(anchor="w")


# Display selected length
length_value = ctk.CTkLabel(
    length_frame,
    text="16",
    font=("Arial", 14)
)
length_value.pack(anchor="e")


# Password length slider
length_slider = ctk.CTkSlider(
    length_frame,
    from_=8,
    to=32,
    number_of_steps=24,
    command=update_length
)
length_slider.set(16)
length_slider.pack(fill="x", pady=10)


def generate_new_password():
    length = int(length_slider.get())

    uppercase = uppercase_var.get()
    lowercase = lowercase_var.get()
    numbers = numbers_var.get()
    symbols = symbols_var.get()

    password = generate_password(
        length,
        uppercase,
        lowercase,
        numbers,
        symbols
    )

    if password is None:
        error_label.configure(
            text="Please select at least one character type."
        )
    else:
        error_label.configure(text="")
        password_entry.delete(0, "end")
        password_entry.insert(0, password)

# copy Password

def copy_password():
    password = password_entry.get()

    if password:
        pyperclip.copy(password)
        copy_status.configure(text="Password copied!")
    else:
        copy_status.configure(text="Nothing to copy!")
        
# Generate button
generate_button = ctk.CTkButton(
    main_frame,
    text="Generate Password",
    width=200,
    height=40,
    command=generate_new_password
)
generate_button.pack(pady=20)

copy_button = ctk.CTkButton(
    main_frame,
    text="Copy Password",
    width=200,
    height=40,
    fg_color="#2b8a66",
    hover_color="#236e53",
    command=copy_password
)
copy_button.pack(pady=10)

app.mainloop()