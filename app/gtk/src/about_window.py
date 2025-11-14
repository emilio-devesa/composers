# -*- coding: utf-8 -*-

import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk


class AboutWindow(Gtk.Window):

    def __init__(self, transient_for=None):
        super().__init__(title="Acerca De")
        if transient_for is not None:
            self.set_transient_for(transient_for)
            self.set_modal(True)
        self.set_default_size(320, 160)
        # Create label as instance attribute (creating widgets at class scope can break GObject init)
        self.label = Gtk.Label(label="""
        Emilio Devesa
        https://emiliodevesa.com/
        https://github.com/emilio-devesa/
        """)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        # use margins instead of the removed set_border_width
        box.set_margin_top(15)
        box.set_margin_bottom(15)
        box.set_margin_start(15)
        box.set_margin_end(15)
        box.append(self.label)
        self.set_child(box)
