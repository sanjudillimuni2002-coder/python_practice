import tkinter as tk

def draw():
    canvas.delete("all")

    if proc == 0:
        canvas.create_text(
            250,100,
            text="ゲームスタート")

        canvas.create_rectangle(
            170,200,330,260,
            fill="#00ccff")

        canvas.create_text(
            250,230,
            text="スタート")


    elif proc ==1:
        canvas.create_text(
            250,100,
            text="ゲームプレイ画面")

        canvas.create_rectangle(
            170,200,330,260,
            fill="#00ccff")

        canvas.create_text(
            250,230,
            text="スコア")


    elif proc ==2:
        canvas.create_text(
            250,100,
            text="結果画面")

        canvas.create_rectangle(
            170,200,330,260,
            fill="#00ccff")

        canvas.create_text(
            250,230,
            text="トップに戻る")

def click(e):
    global proc
    if proc==0:
        proc=1

    elif proc==1:
        proc=2

    elif proc==2:
        proc=0

    draw()

def main():
    canvas.bind("<Button-1>",click)
    draw()
    root.mainloop()


root=tk.Tk()
root.title("")
canvas=tk.Canvas(
    root,
    width=500,
    height=400,
    bg="white")
canvas.pack()
proc = 0
main()
            
            
