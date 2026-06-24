import tinycss2

class FontAnalyzer:
    def analyze(self, css_parsed: list) -> dict:
        fonts = {"families": set(), "sizes": set(), "weights": set()}
        for rule in css_parsed:
            if rule.type == 'qualified-rule' and rule.content:
                tokens = rule.content
                for i, token in enumerate(tokens):
                    if token.type == 'ident' and token.lower_value == 'font-family':
                        for next_tok in tokens[i+1:]:
                            if next_tok.type == 'literal' and next_tok.value == ';':
                                break
                            if next_tok.type in ('string', 'ident') and next_tok.value not in ('inherit', 'initial', 'unset'):
                                fonts["families"].add(next_tok.value)
                    if token.type == 'ident' and token.lower_value == 'font-size':
                        fonts["sizes"].add("found")
        return {k: list(v) for k, v in fonts.items()}
