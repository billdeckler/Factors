#! /usr/bin/env python3

import tkinter as tk


class numdiv:
    def __init__(self, num=0):

        self.num = num
        self.fact_list = []

    def facts(self):
        self.fact_list = []

        for i in range(2, self.num):
            if self.num % i == 0:
                a = self.num // i

                if i > a:
                    break

                self.fact_list.append([i, a])

        if len(self.fact_list) > 0:
            return self.fact_list
        else:
            return 0

    def primes(self):
        self.fact_list = []

        temp = self.num
        for i in range(2, self.num):
            count = 0
            while temp % i == 0:
                temp = temp // i

                count = count + 1

            if count > 0:
                self.fact_list.append([i, count])

        if len(self.fact_list) > 0:
            return self.fact_list
        else:
            return 0


win = tk.Tk()
win.title("Factors of a number")

w_height = 600
w_width = 800
# win.geometry(f"{w_width}x{w_height}+500+200")

win.option_add("*font", "Sans 16")

win.rowconfigure(2, weight=1)

win.columnconfigure(0, weight=1)
win.columnconfigure(2, weight=1)
win.columnconfigure(3, weight=1)

invar = tk.StringVar()

num = numdiv()

sb_width = 20

in_lbl = tk.Label(win, text="Number: ")
in_lbl.grid(column=0, row=0)

in_ent = tk.Entry(win, textvariable=invar)
in_ent.grid(column=2, row=0, sticky=tk.EW)


def calc(ev=None):
    numstr = invar.get()

    if numstr.isdigit():
        fact_lst.delete(0, tk.END)
        prime_lst.delete(0, tk.END)

        num.num = int(numstr)
        a = num.facts()
        b = num.primes()

        if a != 0:
            for i, j in a:
                fstr = f"{i} x {j}"
                fact_lst.insert(tk.END, fstr)
        else:
            fact_lst.insert(tk.END, "prime")

        if b != 0:
            for i, j in b:
                fstr = f"{i} ^ {j}"
                prime_lst.insert(tk.END, fstr)
        else:
            prime_lst.insert(tk.END, "prime")


calc_btn = tk.Button(win, text="Calculate", command=calc)
calc_btn.grid(column=0, row=1, sticky=tk.NSEW)

win.bind("<Return>", calc)
win.bind("<KP_Enter>", calc)


def clearList(ev=None):
    invar.set("")

    fact_lst.delete(0, tk.END)
    prime_lst.delete(0, tk.END)


clear_btn = tk.Button(win, text="Clear", command=clearList)
clear_btn.grid(column=2, row=1, sticky=tk.NSEW)

win.bind("<Escape>", clearList)

done_btn = tk.Button(win, text="Quit", command=win.destroy)
done_btn.grid(column=3, row=1, sticky=tk.NSEW)

fact_lst = tk.Listbox(win)
fact_lst.grid(column=0, row=2, columnspan=2, sticky=tk.NSEW)

fsb = tk.Scrollbar(win, command=fact_lst.yview, width=sb_width)
fsb.grid(column=1, row=2, sticky=tk.NS)

fact_lst.config(yscrollcommand=fsb.set)

prime_lst = tk.Listbox(win)
prime_lst.grid(column=2, row=2, columnspan=2, sticky=tk.NSEW)

psb = tk.Scrollbar(win, command=prime_lst.yview, width=sb_width)
psb.grid(column=4, row=2, sticky=tk.NS)

prime_lst.config(yscrollcommand=psb.set)

helpVar = tk.StringVar()

try:
    with open("facts.help", "r", encoding="utf-8") as helpfile:
        helpVar.set(helpfile.read())

except Exception as e:
    print(f"Error: Missing help file!\n\n{e}")


def showHelp():
    helpwin = tk.Toplevel(win)

    helptxt = tk.Label(helpwin, textvariable=helpVar, justify=tk.LEFT)

    helptxt.grid(column=0, row=0, ipadx=16, ipady=9, sticky=tk.NSEW)

    closehelp_btn = tk.Button(helpwin, text="Close", command=helpwin.destroy)
    closehelp_btn.grid(row=1, column=0, sticky=tk.EW)


help_btn = tk.Button(win, text="Help", command=showHelp)
help_btn.grid(row=0, column=3, sticky=tk.EW)

win.mainloop()
