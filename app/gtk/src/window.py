# -*- coding: utf-8 -*-

import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk
from cell import Cell
from about_window import AboutWindow


class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, application, data_source):
        super().__init__(application=application, title="Catálogo")
        self.set_default_size(800, 600)

        # Header
        header = Gtk.HeaderBar()
        try:
            header.set_title("Compositores")
        except Exception:
            # older/newer bindings may not expose set_title; ignore if unavailable
            pass
        try:
            header.set_subtitle("Grandes compositores europeos de los siglos XV a XX")
        except Exception:
            pass
        try:
            header.set_show_close_button(True)
        except Exception:
            pass
        self.set_titlebar(header)

        # FlowBox inside a ScrolledWindow
        self.flowbox = Gtk.FlowBox()
        self.flowbox.set_hexpand(True)
        self.flowbox.set_vexpand(True)
        self.flowbox.set_homogeneous(True)
        self.flowbox.set_min_children_per_line(2)
        self.flowbox.set_max_children_per_line(4)
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_hexpand(True)
        scrolled.set_vexpand(True)
        scrolled.set_child(self.flowbox)

        # Small about button in header as replacement for the old menu
        about_button = Gtk.Button(label="Acerca De")
        about_button.connect("clicked", self.on_help_about)
        try:
            header.pack_end(about_button)
        except Exception:
            # fallback if pack_end not available
            pass

        # Main vertical box
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        # Use margins on the main container instead of set_border_width
        vbox.set_margin_top(12)
        vbox.set_margin_bottom(12)
        vbox.set_margin_start(12)
        vbox.set_margin_end(12)
        vbox.append(scrolled)
        self.set_child(vbox)

        # Populate flowbox
        for item in data_source:
            cell = Cell(item.get("name"), item.get("gtk_image"), item.get("description"), item.get("biography"))
            self.flowbox.append(cell)

    def on_help_about(self, widget):
        print("Se ha pulsado la opcion 'Acerca De' del menu 'Ayuda'")
        about_window = AboutWindow(transient_for=self)
        about_window.present()
    
