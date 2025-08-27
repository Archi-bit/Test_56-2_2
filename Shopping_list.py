import flet as ft
from DB import Shopping_list_db as db


def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    items_column = ft.Column()
    current_filter = "all"

    def refresh_items():
        items_column.controls.clear()
        items = db.fetch_items(current_filter)
        for item_id, name, qty, purchased in items:
            items_column.controls.append(build_row(item_id, name, qty, purchased))
        page.update()

    def build_row(item_id, name, qty, purchased):
        name_field = ft.Text(f"{name} ({qty})", expand=True)

        def toggle_checked(e):
            db.update_status(item_id, 1 if e.control.value else 0)
            refresh_items()

        def delete_item(_):
            db.remove_item(item_id)
            refresh_items()

        checkbox = ft.Checkbox(value=bool(purchased), on_change=toggle_checked)
        delete_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_item)

        return ft.Row([checkbox, name_field, delete_btn],
                      alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    def add_item(_):
        if not name_input.value.strip():
            return
        qty = quantity_input.value.strip() or "1"
        db.insert_item(name_input.value.strip(), qty)
        name_input.value = ""
        quantity_input.value = ""
        page.update()
        refresh_items()

    def set_filter(filter_type):
        nonlocal current_filter
        current_filter = filter_type
        refresh_items()

    name_input = ft.TextField(label="Введите товар", expand=True)
    quantity_input = ft.TextField(label="Количество", width=100)
    add_btn = ft.ElevatedButton("Добавить", on_click=add_item)

    filter_all = ft.ElevatedButton("Все", on_click=lambda _: set_filter("all"))
    filter_bought = ft.ElevatedButton("Купленные", on_click=lambda _: set_filter("purchased"))
    filter_not_bought = ft.ElevatedButton("Некупленные", on_click=lambda _: set_filter("not_purchased"))

    page.add(
        ft.Column(
            [
                ft.Row([name_input, quantity_input, add_btn]),
                ft.Row([filter_all, filter_bought, filter_not_bought]),
                items_column,
            ]
        )
    )

    refresh_items()


if __name__ == "__main__":
    db.initialize()
    ft.app(target=main)
