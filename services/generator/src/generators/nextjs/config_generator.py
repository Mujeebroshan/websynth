import json

class ConfigGenerator:
    def __init__(self, env):
        self.env = env

    def generate(self, design_tokens) -> dict:
        next_config = self.env.get_template("next_config.j2").render()
        tsconfig = self.env.get_template("tsconfig.j2").render()
        package_json = self.env.get_template("package_json.j2").render()
        gitignore = self.env.get_template("gitignore.j2").render()
        
        return {
            "next.config.js": next_config,
            "tsconfig.json": tsconfig,
            "package.json": package_json,
            ".gitignore": gitignore
        }
