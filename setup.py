"""Python setup.py for cicd package"""
import io
import os
from setuptools import find_packages, setup


def read(*paths, **kwargs):
    """Read the contents of a text file safely.
    >>> read("cicd", "VERSION")
    '0.1.0'
    >>> read("README.md")
    ...
    """

    content = ""
    with io.open(
        os.path.join(os.path.dirname(__file__), *paths),
        encoding=kwargs.get("encoding", "utf8"),
    ) as open_file:
        content = open_file.read().strip()
    return content


def read_requirements(path):
    return [
        line.strip()
        for line in read(path).split("\n")
        if not line.startswith(('"', "#", "-", "git+"))
    ]


setup(
    name="cicd",
    version=read("cicd", "VERSION"),
    description="Awesome cicd created by sys555",
    url="https://github.com/sys555/cicd/",
    long_description=read("README.md"),
    long_description_content_type="text/markdown",
    author="sys555",
    packages=find_packages(exclude=["tests", ".github"]),
    install_requires=read_requirements("requirements.txt"),
    entry_points={
        "console_scripts": ["cicd = cicd.__main__:main"]
    },
    extras_require={"test": read_requirements("requirements-test.txt")},
)
