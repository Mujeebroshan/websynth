import tinycss2

class AnimationDetector:
    def detect(self, css_parsed: list) -> dict:
        animations = {"keyframes": [], "transitions": []}
        for rule in css_parsed:
            if rule.type == 'at-rule' and rule.lower_at_keyword == 'keyframes':
                animations["keyframes"].append(rule.lower_at_keyword)
            if rule.type == 'qualified-rule' and rule.content:
                for token in rule.content:
                    if token.type == 'ident' and token.lower_value in ('transition', 'animation'):
                        animations["transitions"].append("found")
        return animations
