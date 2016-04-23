# -*- coding: utf-8 -*-

import sys, os

source_suffix = '.md'
master_doc = 'documentation'

project = u'Script of Scripts'
copyright = u'2016, Bo Peng'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'pyramid_sphinx_themes'
    ]

pygments_style = 'sphinx'

# -- Options for HTML output ---------------------------------------------------

html_theme = 'ground'
html_theme_path = ['themes']
html_title = "Script of Scripts"
#html_short_title = None
#html_logo = None
#html_favicon = None
html_static_path = ['_static']
html_domain_indices = False
html_use_index = False
html_show_sphinx = False
# -- Options for LaTeX output --------------------------------------------------

latex_elements = {
     'papersize': '',
     'fontpkg': '',
     'fncychap': '',
     'maketitle': '\\cover',
     'pointsize': '',
     'preamble': '',
     'releasename': "",
     'babel': '',
     'printindex': '',
     'fontenc': '',
     'inputenc': '',
     'classoptions': '',
     'utf8extra': '',
     
}

latex_additional_files = ["mfgan-bw.sty", "mfgan.sty", "_static/cover.png"]

latex_documents = [
  ('index', 'music-for-geeks-and-nerds.tex', u'Music for Geeks and Nerds',
   u'Pedro Kroger', 'manual'),
]

latex_show_pagerefs = False
latex_domain_indices = False
latex_use_modindex = False
#latex_logo = None
#latex_show_urls = False

################################################################################


