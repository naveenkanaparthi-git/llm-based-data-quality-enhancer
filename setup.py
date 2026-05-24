from setuptools import setup, find_packages

setup(
    name='data-quality-enhancer',
    version='0.1.0',
    description='LLM-powered tool for automated data quality improvement.',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/data-quality-enhancer',
    packages=find_packages(),
    python_requires='>=3.11',
    install_requires=[
        'langchain',
        'duckdb',
        'pydantic>=2.0,<3.0',
        'apache-beam',
        'fastapi',
    ],
    extras_require={
        'dev': [
            'pytest',
            'flake8',
            'black',
        ],
    },
    classifiers=[
        'Programming Language :: Python :: 3.11',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    entry_points={
        'console_scripts': [
            'data-quality-enhancer=data_quality_enhancer.cli:main',
        ],
    },
    include_package_data=True,
    zip_safe=False,
)