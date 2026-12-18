## this setup.py is an essential part of packaging and it is used by setuptools to 
# define the configuration of the python projects , such as it's metadata,dependencies and more.

from setuptools import find_packages,setup
from typing import List

def get_requirements()->List[str]:
    '''
    This function will return the list of requirements
    '''
    requirement_lst:List[str]=[]
    try:
        with open('requirements.txt','r') as file:
            ## read the lines inside the file
            lines=file.readlines()
            #process each line
            for line in lines:
                requirement=line.strip()
                #ignore empty lines and -e.
                if requirement and requirement!='-e .':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print("Requirements.txt file is not found")

    return requirement_lst 

setup(
    name='networksecurity',
    version='0.0.1',
    author='Ashish Singh',
    author_email='ashishsingh0786.as@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements())
                                                






















