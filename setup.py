import os
from glob import glob
from setuptools import setup

package_name = "launch_py"

setup(
    name=package_name,
    version="0.0.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Hilal-Cam",
    maintainer_email="hilalcam.eng@gmail.com",
    description="İki kaplumbağa launch ödevi",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "daire_param = launch_py.daire_param:main",
        ],
    },
)
