from setuptools import setup, find_packages

setup(
    name="mypackage",
    version="0.1.0",
    packages=find_packages(exclude=["tests*"]),
    license="MIT",
    description="My DataScience sample Python package",
    long_description=open("README.md").read(),
    install_requires=["numpy"],
    url="https://github.com/stanleychiedoziem2017-netizen/mypackage",
    author="Stanley Chiedoziem",
    author_email="stanleycfiedoziem2017@gmail.com"
)


