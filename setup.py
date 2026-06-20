from setuptools import find_packages, setup
from typing import List

def get_requirements() -> List[str]:
    """
    This function returns the list of requirements
    """
    
    requirement_lst = []

    try:
        with open("requirements.txt", "r") as file:
            lines = file.readlines()

            for line in lines:
                requirement = line.strip()

                if requirement and requirement != "-e .":
                    requirement_lst.append(requirement)

    except FileNotFoundError:
        print("requirements.txt file not found")

    return requirement_lst


print(get_requirements())

setup(
    name="Network_security_project",
    version=0.1,
    author="Deepak Yadav",
    author_email="deepakitjob9892@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()


)