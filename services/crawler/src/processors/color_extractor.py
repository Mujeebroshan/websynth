import tinycss2

class ColorExtractor:
    def extract(self, css_parsed: list) -> dict:
        colors = {"hex": set(), "rgb": set(), "hsl": set(), "vars": set()}
        for rule in css_parsed:
            if rule.type == 'qualified-rule' and rule.content:
                for token in rule.content:
                    if token.type == 'ident' and token.value.startswith('--'):
                        colors["vars"].add(token.value)
                    if token.type == 'hash':
                        colors["hex"].add("#" + token.value)
                    if token.type == 'function' and token.lower_name in ('rgb', 'rgba'):
                        colors["rgb"].add("rgb")
                    if token.type == 'function' and token.lower_name in ('hsl', 'hsla'):
                        colors["hsl"].add("hsl")
        
        return {k: list(v) for k, v in colors.items()}
