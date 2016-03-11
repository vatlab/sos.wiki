**Script of Scripts (SoS)** is a lightweight workflow system that helps you oraganize your commands and scripts in different languages into readable workflows that can be easily understood and modified by others. It is an easy-to-use alternative to specialized workflow systems such as [CWL](http://common-workflow-language.github.io/draft-3/) which makes it an ideal tool for the creation and maintainance of workflows that need to be frequently updated and shared with others.

Compared to maintaining multiple scripts or using more specifilized workflow systems such as [YAWL](http://www.yawlfoundation.org/), [CWL](http://common-workflow-language.github.io/), and [Galaxy](https://galaxyproject.org/),

* **SoS offers a way to organize your scripts in a single file**, which makes it easy to execute and maintain. You can include small and freqently changed commands and scripts in SoS and keep large and stable scripts as separate scripts.
* **SoS scripts are human readable and writable**. In comparison, it would take a lot of time and practice to learn its syntax write a [CWL](http://common-workflow-language.github.io/) workflow (see [this CWL tutorial](https://github.com/common-workflow-language/workflows/wiki/Tutorial-DRAFT2) for an example).
* **SoS help you execute your scripts with advanced workflow features**. The workflow features of SoS is easy to use yet very powerful in helping you execute your pipelines efficiently not only locally, but also on cluster and cloud systems.

If you are afraid of being tied to a new workflow tool, rest assured that SoS allows you to **[export SoS scripts](doc/commandline.md#subcommand-export)** to a series of scripts called by a master bash (or windows .bat) script. This would allow you to execute your workflow in an environement without SoS installed.

Please refer to this **[tutorial](Quick-Start)** for a quick start on SoS and the rest of the wiki for more details.

## Unique features and limitations

The biggest difference between SoS and GNU make style workflow systems such as
[snakemake](https://bitbucket.org/johanneskoester/snakemake) is that **SoS is
input driven instead of output driven**. SoS will execute all steps in a
workflow even if some steps do not produce any output (but can for example
check input files and stop the execution if an error occurs). It can also
execute steps conditionally, repeatedly, or generate different outputs with
different input files. In contrast, make-style systems focus on output files
and ignore steps that are irrelevant to the final outcome.

Compared to XML or system-specific workflow lanaguges such as
[CWL](http://common-workflow-language.github.io/), **SoS emphasizes greatly
on readability**. The workflow steps are logically arranged (although actual
execution order might differ) and contain explict commands and scripts.
Most comments are significant and provide usable information in output such
as `sos show script`. This makes it easy for readers to read the workflow
and modify it if needed. This can be very useful for fields such as
bioinformatics where workflows need to be frequently updated to accomodate
new tools, reference genomes, and annotations.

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
The core of SoS has mostly been implemented in another project but we are re-designing and re-implementing it to make SoS more user-friendly and powerful. Your involvement and suggestions are very welcome. Please feel free to [contact me](mailto:ben.bob@gmail.com) if you have any comment on this project.
