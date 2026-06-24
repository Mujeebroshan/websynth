class JSGenerator:
    def __init__(self, llm_client, env):
        self.llm = llm_client
        self.env = env
        self.template = env.get_template("vanilla_js.j2")

    async def generate(self) -> str:
        # Currently just a scaffold
        js_code = "console.log('App initialized');"
        return self.template.render(js_code=js_code)
