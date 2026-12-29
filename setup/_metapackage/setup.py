import setuptools

with open('VERSION.txt', 'r') as f:
    version = f.read().strip()

setuptools.setup(
    name="odoo14-addons-open-synergy-ssi-school-remedial-enrichment",
    description="Meta package for open-synergy-ssi-school-remedial-enrichment Odoo addons",
    version=version,
    install_requires=[
        'odoo14-addon-ssi_school_remedial_enrichment',
        'odoo14-addon-ssi_school_remedial_enrichment_sub_subject',
    ],
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Odoo',
        'Framework :: Odoo :: 14.0',
    ]
)
