# -*- coding: utf-8 -*-

import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk


class DetailWindow(Gtk.Window):

    def __init__(self, name, pixbuf, description, biography, transient_for=None):
        super().__init__(title=name)
        if transient_for is not None:
            self.set_transient_for(transient_for)
            self.set_modal(True)
        self.set_default_size(480, 480)

        # Image
        try:
            image = Gtk.Image.new_from_pixbuf(pixbuf)
        except Exception:
            image = Gtk.Image()
            image.set_from_pixbuf(pixbuf)
        
        # Set explicit size for image to display properly
        image.set_size_request(400, 500)

        # Label adjustments
        biography.set_wrap(True)
        try:
            biography.set_justify(Gtk.Justification.FILL)
        except Exception:
            pass

        # Widgets
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        box.set_homogeneous(False)
        box.set_margin_top(12)
        box.set_margin_bottom(12)
        box.set_margin_start(12)
        box.set_margin_end(12)
        box.append(image)
        box.append(description)
        box.append(biography)

        scrolled = Gtk.ScrolledWindow()
        # ScrolledWindow policies removed in GTK4; set child instead
        scrolled.set_child(box)
        self.set_child(scrolled)