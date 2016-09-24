**Script of Scripts (SoS)** is a lightweight workflow system that helps you organize your commands and scripts in different languages into readable workflows that can be easily understood and modified by others. It is an easy-to-use alternative to specialized workflow systems such as [CWL](http://common-workflow-language.github.io/draft-3/) which makes it an ideal tool for the creation and maintenance of workflows that need to be frequently updated and shared with others.

Compared to maintaining multiple scripts, or using more specialized workflow systems such as [YAWL](http://www.yawlfoundation.org/), [CWL](http://common-workflow-language.github.io/), and [Galaxy](https://galaxyproject.org/), or make-file style workflow system such as [snakemake](https://bitbucket.org/johanneskoester/snakemake), 

* **SoS offers a way to organize your scripts in a single file**, which makes it easy to execute and maintain. You can include small and frequently changed commands and scripts in SoS and keep large and stable scripts in separate files.
* **SoS scripts are human readable and writable**. The workflow steps are logically arranged and the scripts and commands are kept mostly in their original form so it is easy for others to read a SoS workflow and modify it if needed. It follows [Python](http://www.python.org) syntax which is easy to understand even for users who do not know Python. In comparison, it would take a lot of time and practice to learn its syntax and specialized language and write a [CWL](http://common-workflow-language.github.io/) workflow (see [this CWL tutorial](https://github.com/common-workflow-language/workflows/wiki/Tutorial-DRAFT2) for an example).
* **SoS allows for notebook-, forward- and make-style definitions of workflows**. SoS does not limit you to particular way of defining a workflow. You can use SoS as a notebook to keep track of steps of analysis (notebook-style), transform the notes to a real workflow (forward-style), and add dependency rules if needed (make-style).
* **You can use SoS interactively with [iPython](https://ipython.org/) or [Jupyter](http://jupyter.org/), write and debug SoS scripts in [Spyder](https://pythonhosted.org/spyder/), and execute scripts in batch mode**. 
* **SoS helps you execute your scripts with advanced workflow features**. The workflow features of SoS is easy to use yet very powerful in helping you execute your pipelines efficiently not only locally, but also on cluster and cloud systems.

Please refer to this **[tutorial](Quick-Start)** for a quick start on SoS and the rest of the wiki for more details.

## Limitations

SoS is essentially a tool to compose and execute commands and scripts. It
uses workflow variables (and their derived forms) and string substitution
to create scripts (from user-provided templates) and execute them with
their own interpreters. Therefore,

* SoS only supports command line tools. There is no plan to extend it for interactive or GUI usages.
* SoS does not understand the underlying tools and scripts and have no
control over exactly what they do. Incorrect use of workflow variables
might result in non-executable scripts.
* SoS workflow system is largely file based (although you can check environments such as environmental variables through SoS variables). It does not support features such as piping between steps (neither do systems such as CWL support it).

## Get involved
The core of SoS has been implemented but we are still improving the design of SoS to make it more user-friendly and powerful. Your involvement and suggestions are very welcome. Please feel free to [contact me](mailto:ben.bob@gmail.com) if you have any comment on this project.