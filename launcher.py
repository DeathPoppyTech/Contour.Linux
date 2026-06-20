#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('WebKit2', '4.1')
from gi.repository import Gtk, WebKit2, Gdk

class YTTVLauncher:
    def __init__(self):
        self.window = Gtk.Window()
        self.window.connect("destroy", Gtk.main_quit)
        self.window.fullscreen()
        self.window.override_background_color(Gtk.StateFlags.NORMAL, Gdk.RGBA(0.04, 0.09, 0.18, 1.0))
        self.TV_USER_AGENT = "Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36 SmartTV"
        self.TARGET_URL = "https://www.youtube.com/tv"
        profile = WebKit2.WebsiteDataManager()
        self.web_context = WebKit2.WebContext.new_with_website_data_manager(profile)
        self.web_view = WebKit2.WebView.new_with_context(self.web_context)
        settings = self.web_view.get_settings()
        settings.set_user_agent(self.TV_USER_AGENT)
        settings.set_enable_javascript(True)
        settings.set_enable_webgl(True)
        settings.set_enable_media_stream(True)
        
        self.window.add(self.web_view)
        self.window.connect("key-press-event", self.on_key_press)
        
        # Fire up the application viewport
        self.web_view.load_uri(self.TARGET_URL)
        self.window.show_all()
        self.web_view.grab_focus()

    def on_key_press(self, widget, event):
        keyval = event.keyval
        if keyval == Gdk.KEY_F1:
            Gtk.main_quit()
            return True
        if keyval == Gdk.KEY_Escape:
            if self.web_view.can_go_back():
                self.web_view.go_back()
                return True
                
        return False

if __name__ == "__main__":
    app = YTTVLauncher()
    Gtk.main()
