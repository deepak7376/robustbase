from setuptools import setup, find_packages
import subprocess

# Get the version from git tags
version = (
    subprocess.run(
        ["git", "describe", "--tags"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL
    )
    .stdout.decode("utf-8")
    .strip()
)

if version:
    if "-" in version:
        v, i, s = version.split("-")
        version = v + "+" + i + ".git." + s
    # Write the version to a file (shipped in the sdist via MANIFEST.in)
    with open("VERSION", "w", encoding="utf-8") as fh:
        fh.write("%s\n" % version)
else:
    # No git checkout (e.g. building a wheel from the sdist): use the VERSION file
    with open("VERSION", encoding="utf-8") as fh:
        version = fh.read().strip()

assert "-" not in version
assert "." in version

# Read the long description from the README file
with open('README.md', encoding='utf-8') as f:
    long_description = f.read()

# Setup function
setup(
    name='robustbase',
    version=version,
    description=(
        'A Python Based Library to Calculate Estimators (Sn, Qn, MAD, IQR, covComed)'
    ),
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/deepak7376/robustbase',
    author='Deepak Yadav',
    author_email='dky.united@gmail.com',
    license='MIT',
    packages=find_packages(),  # Automatically find packages
    include_package_data=True,
    project_urls={
        'Source': 'https://github.com/deepak7376/robustbase',
        'Tracker': 'https://github.com/deepak7376/robustbase/issues',
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
    ],
    keywords='robust statistics robustness Sn Qn MAD IQR',
    python_requires='>=3.9',
    install_requires=[
        'numpy>=1.18.0',
        'scipy>=1.13.1',
    ],
    extras_require={
        'dev': [
            'pytest>=6.0.0',
            'pytest-cov>=2.10.0',
            'coverage>=5.0',
            'flake8>=3.8.0',
        ],
    },
)
