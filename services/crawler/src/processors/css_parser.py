import tinycss2

class CssParser:
    def parse(self, css: str) -> list:
        return tinycss2.parse_stylesheet(css, skip_comments=True, skip_whitespace=True)
