# -*- coding: utf-8 -*-

import gi, requests, threading, shutil
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, GLib, GdkPixbuf
from window import MainWindow


class LoadWindow(Gtk.ApplicationWindow):
    def __init__(self, application):
        super().__init__(application=application, title="")
        # Window properties
        self.set_resizable(False)
        self.set_default_size(320, 160)

        # UI elements
        self.label = Gtk.Label(label="Cargando elementos...")
        self.spinner = Gtk.Spinner()
        self.box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)

        # Start spinner
        try:
            self.spinner.start()
        except Exception:
            pass

        # set margins on the box instead of using set_border_width on the window
        self.box.set_margin_top(20)
        self.box.set_margin_bottom(20)
        self.box.set_margin_start(20)
        self.box.set_margin_end(20)

        self.box.append(self.label)
        self.box.append(self.spinner)
        self.set_child(self.box)
        self.launch_load()

    def launch_load(self):
        thread = threading.Thread(target=self.load_json, args=())
        thread.start()

    def load_json(self):
        response = requests.get("https://raw.githubusercontent.com/emilio-devesa/composers/resources/res/catalog.json")
        json_list = response.json()  # Asumimos que la petición se completó con éxito, o fallará si no lo ha hecho
        result = []
        for json_item in json_list:
            name = json_item.get("name")
            description = json_item.get("description")
            image_url = json_item.get("image_url")
            biography = json_item.get("biography")
            r = requests.get(image_url, stream=True)
            with open(".temp.png", "wb") as f:
                shutil.copyfileobj(r.raw, f)
            pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(".temp.png", 300, 400, True)
            result.append({"name": name, "description": description, "gtk_image": pixbuf, "biography": biography})
        GLib.idle_add(self.start_main_window, result)

    def start_main_window(self, loaded_items_list):
        app = self.get_application()
        win = MainWindow(application=app, data_source=loaded_items_list)
        win.present()
        # Close loader window
        self.destroy()
