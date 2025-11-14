# -*- coding: utf-8 -*-

import gi
gi.require_version("Gtk", "4.0")
gi.require_version("GdkPixbuf", "2.0")
from gi.repository import Gtk, Gio
from load_window import LoadWindow


class ComposersApp(Gtk.Application):
	def __init__(self):
		super().__init__(application_id="com.emiliodevesa.composers", flags=Gio.ApplicationFlags.FLAGS_NONE)

	def do_activate(self):
		win = LoadWindow(application=self)
		win.present()


def main(argv=None):
	app = ComposersApp()
	return app.run(argv)


if __name__ == '__main__':
	import sys
	sys.exit(main(None))