import os

REPO_PATH = "./simple-springboot-app"


def analyze_impact(class_name):

    target = class_name.replace(".java", "")

    impacted = []

    for root, dirs, files in os.walk(REPO_PATH):

        for file in files:

            if not file.endswith(".java"):
                continue

            if file == f"{target}.java":
                continue

            path = os.path.join(root, file)

            try:

                with open(
                    path,
                    "r",
                    encoding="utf-8",
                    errors="ignore"
                ) as f:

                    content = f.read()

                if target in content:

                    impacted.append(file)

            except:
                pass

    return impacted