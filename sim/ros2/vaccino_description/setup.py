import os
from glob import glob
from setuptools import setup
p = "vaccino_description"
setup(
    name=p, version="1.0.0", packages=[p],
    data_files=[("share/ament_index/resource_index/packages", ["resource/" + p]), ("share/" + p, ["package.xml"]),
                (os.path.join("share", p, "launch"), glob("launch/*.py")), (os.path.join("share", p, "rviz"), glob("rviz/*.rviz")),
                (os.path.join("share", p, "urdf"), glob("urdf/*.urdf")), (os.path.join("share", p, "meshes"), glob("meshes/*.stl"))],
    install_requires=["setuptools"], zip_safe=True, maintainer="Vaccino Mekanik", maintainer_email="takim@example.com",
    description="Vaccino URDF + RViz sürüş", license="Apache-2.0", tests_require=["pytest"],
    entry_points={"console_scripts": ["surus_dugumu = vaccino_description.surus_dugumu:main"]})
