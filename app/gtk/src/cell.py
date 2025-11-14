# -*- coding: utf-8 -*-

import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk
from detail_window import DetailWindow


class Cell(Gtk.Button):
    """A clickable cell representing a composer. Implemented as a Button with a child Box."""

    def __init__(self, name, image, description, biography):
        super().__init__()
        self.name = name
        self.pixbuf = image
        self.description = Gtk.Label(label="Imagen del compositor " + self.name)
        self.biography = Gtk.Label(label=biography)

        # Image
        try:
            imagen = Gtk.Image.new_from_pixbuf(self.pixbuf)
        except Exception:
            imagen = Gtk.Image()
            imagen.set_from_pixbuf(self.pixbuf)
        
        # Configure image to expand and fill available space
        imagen.set_hexpand(True)
        imagen.set_vexpand(True)
        imagen.set_halign(Gtk.Align.CENTER)
        imagen.set_valign(Gtk.Align.CENTER)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        box.set_hexpand(False)
        box.set_vexpand(False)
        label = Gtk.Label(label=name)
        label.set_wrap(True)
        box.append(label)
        box.append(imagen)

        # Put the box inside the button
        self.set_child(box)
        self.connect("clicked", self.on_click)

    def on_click(self, widget):
        print("Se ha clicado la celda de " + self.name)
        # Find the containing application/window to set as transient_for
        parent = None
        try:
            parent = widget.get_ancestor(Gtk.ApplicationWindow)
        except Exception:
            try:
                parent = widget.get_toplevel()
            except Exception:
                parent = None

        detail_win = DetailWindow(self.name, self.pixbuf, self.description, self.biography, transient_for=parent)
        detail_win.present()