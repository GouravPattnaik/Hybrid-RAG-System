import os
import yaml

def create_structure(base_path, structure):
    for name, content in structure.items():

        path = os.path.join(base_path, name)

        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)

        else:
            os.makedirs(base_path, exist_ok=True)
            with open(path, "w") as f:
                pass


with open("project_structure.yaml") as f:
    structure = yaml.safe_load(f)

root = list(structure.keys())[0]

os.makedirs(root, exist_ok=True)

create_structure(root, structure[root])

print("✅ Project structure created successfully!")