class JsLibraryDetector:
    def detect(self, scripts: list) -> list:
        libraries = []
        known_libs = {
            'react': ['react', 'react-dom'],
            'vue': ['vue'],
            'angular': ['angular'],
            'jquery': ['jquery'],
            'gsap': ['gsap', 'tweenmax'],
            'framer-motion': ['framer-motion'],
            'threejs': ['three'],
            'bootstrap': ['bootstrap'],
            'tailwind': ['tailwindcss']
        }
        
        for script in scripts:
            script_lower = script.lower()
            for lib, keywords in known_libs.items():
                if any(kw in script_lower for kw in keywords) and lib not in libraries:
                    libraries.append(lib)
                    
        return libraries
