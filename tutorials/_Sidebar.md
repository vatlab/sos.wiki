**[Wiki Home](https://github.com/BoPeng/SOS/wiki)**

**1. Quick Start**
- [Your first SoS script](1.-Quick-Start#your-first-sos-script)
- [Separate scripts into steps](1.-Quick-Start#separate-scripts-into-steps)
- [Make the script work for other input files](1.-Quick-Start#make-the-script-work-for-other-input-files)
- [Ignore steps that do not need to be rerun](1.-Quick-Start#ignore-steps-that-do-not-need-to-be-rerun)
- [Use make-rule to define resource-providing steps](1.-Quick-Start#use-make-rule-to-define-resource-providing-steps)
- [Execute long-running jobs externally](1.-Quick-Start#execute-long-running-jobs-externally)
- [Execute steps in parallel](1.-Quick-Start#execute-steps-in-parallel)

**3. Using SoS with iPython**
- [Setting up ipython](3.-Using-SoS-with-iPython#setting-up-ipython)
- [SoS ipython magics](3.-Using-SoS-with-iPython#sos-ipython-magics)
    - [Magic `sosdict`](3.-Using-SoS-with-iPython#magic-sosdict)
    - [Magic `sos`](3.-Using-SoS-with-iPython#magic-sos)
    - [Magic `sospaste`](3.-Using-SoS-with-iPython#magic-sospaste)
    - [Magics `sosget` and `sosput`](3.-Using-SoS-with-iPython#magics-sosget-and-sosput)
    - [Magic `sosset`](3.-Using-SoS-with-iPython#magic-sosset)
- [A complete example](3.-Using-SoS-with-iPython#a-complete-example)

**4. SoS Notebook Using Jupyter**
- [Installing the SoS kernel](4.-SoS-Notebook-Using-Jupyter#installing-the-sos-kernel)
- [Convert a SoS workflow to Jupyter notebook](4.-SoS-Notebook-Using-Jupyter#convert-a-sos-workflow-to-jupyter-notebook)
- [Using the SoS kernel](4.-SoS-Notebook-Using-Jupyter#using-the-sos-kernel)
- [SOS Magics](4.-SoS-Notebook-Using-Jupyter#sos-magics)
- [Convert `.ipynb` files to `.sos`](4.-SoS-Notebook-Using-Jupyter#convert-ipynb-files-to-sos)

**5. Using Spyder as SoS IDE**
- [Using SoS with spyder](5.-Using-Spyder-as-SoS-IDE#using-sos-with-spyder)
    - [Open and edit files, the `%edit` magic](5.-Using-Spyder-as-SoS-IDE#open-and-edit-files-the-edit-magic)
    - [Executing by line or by cell](5.-Using-Spyder-as-SoS-IDE#executing-by-line-or-by-cell)
- [Object inspector and Variable explorer](5.-Using-Spyder-as-SoS-IDE#object-inspector-and-variable-explorer)

**6. A Complete Example**
- [A RNA Seq data processing workflow](6.-A-Complete-Example#a-rna-seq-data-processing-workflow)
    - [Header](6.-A-Complete-Example#header)
    - [inclusion of auxiliary steps](6.-A-Complete-Example#inclusion-of-auxiliary-steps)
    - [Global definitions](6.-A-Complete-Example#global-definitions)
- [Workflow to install required tools](6.-A-Complete-Example#workflow-to-install-required-tools)

**6. SoS Docker Guide**
- [What is docker and why it is helpful](6.-SoS-Docker-Guide#what-is-docker-and-why-it-is-helpful)
- [Installing and configuring docker](6.-SoS-Docker-Guide#installing-and-configuring-docker)
    - [Configuration for Mac (older version of Docker running on VirtualBox)](6.-SoS-Docker-Guide#configuration-for-mac-older-version-of-docker-running-on-virtualbox)
- [Running a workflow with docker](6.-SoS-Docker-Guide#running-a-workflow-with-docker)
- [Building a docker image](6.-SoS-Docker-Guide#building-a-docker-image)
- [Writing a workflow with docker support](6.-SoS-Docker-Guide#writing-a-workflow-with-docker-support)
- [Limitations](6.-SoS-Docker-Guide#limitations)

**7. Generating Report with SoS**
- [Reporting features of Script of Scripts](7.-Generating-Report-with-SoS#reporting-features-of-script-of-scripts)
- [Action `report`](7.-Generating-Report-with-SoS#action-report)
- [Pandoc with HTML and pdf output](7.-Generating-Report-with-SoS#pandoc-with-html-and-pdf-output)
- [Rmarkdown](7.-Generating-Report-with-SoS#rmarkdown)
- [Multiple reports](7.-Generating-Report-with-SoS#multiple-reports)

