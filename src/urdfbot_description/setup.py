from setuptools import find_packages, setup
from glob import glob
import os 

package_name = 'urdfbot_description'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        
        # Install launch files
        (os.path.join('share', package_name, 'launch'),
        glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'meshes'),
        glob('meshes/*')),
        
	# Install URDF files
	(os.path.join('share', package_name, 'urdf'),
	glob('urdf/*.urdf')),
  ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='bino',
    maintainer_email='bino@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
