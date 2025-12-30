import flet as ft

def main(page: ft.Page):
    page.title = "الشهرة لتوصيل الإعلانات"
    page.window_width = 600
    page.window_height = 400
    page.bgcolor = ft.colors.BLACK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    txt = ft.Text(
        "لعرض وتوصيل إعلانك\nأبعت إعلانك على رقم\n01001954254",
        color=ft.colors.WHITE,
        size=22,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
    )
    page.add(ft.Container(content=txt, alignment=ft.alignment.center))

if __name__ == "__main__":
    ft.app(target=main)
