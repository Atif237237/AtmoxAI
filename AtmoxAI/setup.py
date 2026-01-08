from setuptools import setup, find_packages

setup(
    name="AtmoxAI",  
    version="1.0.0",
    description="A library for Gas Dispersion, Leakage and Energy Flux Modeling",
    author=" Saleem",  
    packages=find_packages(),
    
    
    include_package_data=True,
    
    install_requires=[
        'numpy',
        'matplotlib',
        'scipy',
    ],
    
    # Python version requirement
    python_requires='>=3.6',
)  