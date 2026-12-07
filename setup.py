from setuptools import setup

import os

version = "4.0.2.dev0"


def read(*rnames):
    with open(os.path.join(os.path.dirname(__file__), *rnames)) as f:
        return f.read()


setup(
    name="plone.formwidget.geolocation",
    version=version,
    description="Geolocation field and widget",
    long_description="{}\n{}".format(
        read("README.rst"),
        read("CHANGES.rst"),
    ),
    classifiers=[
        "Framework :: Plone",
        "Framework :: Plone :: 6.2",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Programming Language :: Python :: 3.15",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Development Status :: 5 - Production/Stable",
    ],
    keywords="z3c form leaflet map field widget",
    author="David Glick",
    author_email="dglick@gmail.com",
    project_urls={
        "Homepage": "https://github.com/collective/plone.formwidget.geolocation",
        "Issues": "https://github.com/collective/plone.formwidget.geolocation/issues",
        "Changelog": "https://github.com/collective/plone.formwidget.geolocation/blob/master/CHANGES.rst",
    },
    license_expression="GPL-2.0-only",
    include_package_data=True,
    zip_safe=False,
    python_requires=">=3.11",
    install_requires=[
        "z3c.form",
        "Products.CMFPlone >= 6.2.0a1",
        "plone.api",
    ],
    extras_require={
        "test": [
            "plone.app.testing>=8.0.0a1",
            "plone.restapi",
            "plone.testing>=10.0.0a1",
            "mock",
        ]
    },
    entry_points="""
      # -*- Entry points: -*-
      [z3c.autoinclude.plugin]
      target = plone
      """,
)
