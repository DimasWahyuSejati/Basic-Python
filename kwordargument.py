def create_html(tag, text, **atributes):
    html = f"<{tag}>"

    for key, value in atributes.items():
        html = html + f"{key}='{value}'"
    
    html = html + f">{tag}<{tag}>"
 
    return html

html = create_html("p", "hello python", style="paragraf")
print(html)
html = create_html("a", "ini link", href="kbr.com",style="paragraf")
print(html)
html = create_html("div", "ini div", style="contoh")
print(html)
