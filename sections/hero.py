from nicegui import ui

def render():
    # big container
    with ui.element("div"):
     # navbar
     with ui.element("nav"):
        # logo
        ui.label("LOGO")
                 


        with ui.row():
           navlinks = [{"title": "Home", "path": "/"},
                    {"title": "Menu", "path": "/"},
                    {"title": "Gallery", "path":"/"},
                    {"title": "About", "path":"/"},
                    {"title": "Blog", "path":"/"},
                    {"title": "Contact", "path":"/"},
        ]
           

           for item in navlinks:
              ui.link(item["title"], item["path"])


              # socials
            #   with ui.row():

        