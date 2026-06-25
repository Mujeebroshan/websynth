import json
from minio import Minio

mc = Minio("localhost:9000", access_key="admin", secret_key="admin123", secure=False)

# Check analysis result
try:
    resp = mc.get_object("websynth-assets", "test_example/analysis_result.json")
    data = json.loads(resp.read().decode("utf-8"))
    
    print("=== Analysis Result for test_example ===")
    print(f"Keys: {list(data.keys())}")
    
    if "component_tree" in data:
        ct = data["component_tree"]
        print(f"\nComponent tree id: {ct.get('id')}")
        print(f"Component tree type: {ct.get('type')}")
        children = ct.get("children", [])
        print(f"Children count: {len(children)}")
        for i, child in enumerate(children[:5]):
            print(f"  Child {i}: id={child.get('id')}, type={child.get('type')}")
    
    if "design_tokens" in data:
        dt = data["design_tokens"]
        print(f"\nDesign tokens keys: {list(dt.keys())}")
        print(f"Colors: {dt.get('colors', {})}")
        print(f"Typography: {json.dumps(dt.get('typography', {}), indent=2)[:300]}")
    
    if "animation_inventory" in data:
        print(f"\nAnimation inventory count: {len(data['animation_inventory'])}")
    
    if "interaction_map" in data:
        print(f"Interaction map count: {len(data['interaction_map'])}")
    
    # Verification
    print("\n=== VERIFICATION ===")
    has_components = len(data.get("component_tree", {}).get("children", [])) > 0
    has_colors = len(data.get("design_tokens", {}).get("colors", {})) > 0
    has_typography = len(data.get("design_tokens", {}).get("typography", {})) > 0
    
    print(f"  {'PASS' if has_components else 'FAIL'}: Component tree has children")
    print(f"  {'PASS' if has_colors else 'FAIL'}: Design tokens has colors")
    print(f"  {'PASS' if has_typography else 'FAIL'}: Design tokens has typography")
    
except Exception as e:
    print(f"Error: {e}")
