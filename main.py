from tkinter import *
from tkinter import messagebox

# -------------------------------
# Main Window
# -------------------------------
root = Tk()
root.title("Denomination Counter")
root.configure(bg="light blue")
root.geometry("650x400")

# Welcome Label
Label(
    root,
    text="Hey User! Welcome to Denomination Counter Application.",
    bg="light blue"
).place(relx=0.5, y=120, anchor=CENTER)

# -------------------------------
# Open New Window
# -------------------------------
def topwin():
    top = Toplevel(root)
    top.title("Denominations Calculator")
    top.configure(bg="light grey")
    top.geometry("600x350")

    Label(top, text="Enter total amount", bg="light grey").place(x=230, y=50)

    entry = Entry(top)
    entry.place(x=200, y=80)

    Label(
        top,
        text="Here are number of notes for each denomination",
        bg="light grey"
    ).place(x=140, y=170)

    denominations = [2000, 500, 100]
    entries = []

    # Create labels and entry boxes using a loop
    for i, value in enumerate(denominations):
        Label(
            top,
            text=str(value),
            bg="light grey"
        ).place(x=180, y=200 + i*30)

        e = Entry(top)
        e.place(x=270, y=200 + i*30)
        entries.append(e)

    # -------------------------------
    # Calculator Function
    # -------------------------------
    def calculator():
        try:
            amount = int(entry.get())

            for i, value in enumerate(denominations):
                notes = amount // value
                amount %= value

                entries[i].delete(0, END)
                entries[i].insert(END, str(notes))

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid number."
            )

    Button(
        top,
        text="Calculate",
        command=calculator,
        bg="brown",
        fg="white"
    ).place(x=240, y=120)


# -------------------------------
# Welcome Button
# -------------------------------
def msg():
    if messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denomination count?"
    ) == "ok":
        topwin()


Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="brown",
    fg="white"
).place(x=260, y=200)

# -------------------------------
# Start Main Loop
# -------------------------------
root.mainloop()