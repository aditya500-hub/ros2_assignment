from setuptools import setup

package_name = 'greetings_robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aditya',
    maintainer_email='suvvariaditya3@gmail.com',
    description='Greeting publisher',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'introduction = greetings_robot.introduction:main',
        ],
    },
)

