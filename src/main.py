import flet as ft
from data import MISTAKES


def main(page: ft.Page):
    page.title = "Python 過ちあるある"
    page.padding = ft.Padding.only(top=100, left=20, right=20)

    bango = 0  # 今、何番目の誤りを表示しているか

    midashi = ft.Text("", size=16)
    batsu = ft.Text("", size=20, color=ft.Colors.RED_700)
    maru = ft.Text("", size=20, color=ft.Colors.GREEN_700)
    comment = ft.Text("", size=16)

    def hyouji():
        ayamari, tadashii, setsumei = MISTAKES[bango]
        midashi.value = f"{bango + 1} / {len(MISTAKES)}"
        batsu.value = f"×：{ayamari}"
        maru.value = f"○：{tadashii}"
        comment.value = setsumei
        page.update()

    def hansei(e):
        nonlocal bango
        bango = (bango + 1) % len(MISTAKES)  # 最後まで行ったら最初に戻る
        hyouji()

    page.add(
        ft.Text("Python 過ちあるある", size=24, weight=ft.FontWeight.BOLD),
        midashi,
        batsu,
        maru,
        comment,
        ft.Button("反省", on_click=hansei),
    )
    hyouji()


ft.run(main)
