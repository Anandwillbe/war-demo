# build_war.py
import zipfile

web_xml = """<?xml version="1.0" encoding="UTF-8"?>
<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="4.0">
  <display-name>demo</display-name>
</web-app>"""

with zipfile.ZipFile("demo.war", "w") as war:
    war.writestr("WEB-INF/web.xml", web_xml)
    war.writestr("index.html", "<h1>Hello from the war</h1>")

print("demo.war created")