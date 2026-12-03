''' 
The setup.py file is used to define the package metadata and dependencies for a Python project.
It is typically used in conjunction with setuptools to create a distributable package that can be installed using pip.
In this case, the setup.py file is used to define the metadata and dependencies for a project called "Network-Security".
'''
from setuptools import find_packages, setup
from typing import List

def get_requirements()->List[str]:
    '''
    This function will return the list of requirements
    '''
    requirements_lst:List[str]=[]
    try:
        with open('requirements.txt','r') as file:
             #read the contents of the file and split it into a list of lines
            lines = file.readlines()
            # Process each line
            for line in lines:
                requirement = line.strip()  # Remove leading/trailing whitespace
                # ignore empty lines and -e .
                if requirement and requirement!="-e .":
                    requirements_lst.append(requirement)
    except FileNotFoundError:
        print ("requirements.txt  was not found.")
    return requirements_lst

setup(
    name="Network-Security",
    version="0.1.0",
    description="A simple network security package",
    author="Gautham manolla",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=get_requirements(), # This will call the get_requirements function to get the list of dependencies from requirements.txt
)