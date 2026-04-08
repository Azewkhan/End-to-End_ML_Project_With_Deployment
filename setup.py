from setuptools import setup, find_packages
from typing import List

Hyphen_e_dot = "-e ."
def get_requirements(file_path):
    requirements = []
    with open(file_path) as file:
        requirements = file.readlines()
        requirements = [req.replace("\n", "") for req in requirements]

        if "-e ." in requirements:   # ✅ SAFE CHECK
            requirements.remove("-e .")

    return requirements

setup(
    name= "ML_project-with_Deployment",
    version="0.0.007",
    author = "Mohammad",
    author_email = "azeemkhn57@gmail.com",
    packages= find_packages(),
    install_requires= get_requirements("requirements.txt")

)
