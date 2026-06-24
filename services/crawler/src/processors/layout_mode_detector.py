import tinycss2

class LayoutModeDetector:
    def detect(self, css_parsed: list) -> dict:
        modes = {"flexbox": False, "grid": False, "float": False, "table": False}
        for rule in css_parsed:
            if rule.type == 'qualified-rule' and rule.content:
                for token in rule.content:
                    if token.type == 'ident' and token.lower_value == 'display':
                        if any(t.type == 'ident' and t.lower_value in ('flex', 'inline-flex') for t in rule.content):
                            modes["flexbox"] = True
                        if any(t.type == 'ident' and t.lower_value in ('grid', 'inline-grid') for t in rule.content):
                            modes["grid"] = True
        return modes
