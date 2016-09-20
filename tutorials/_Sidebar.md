**[Wiki Home](https://github.com/BoPeng/SOS/wiki)**

**1. Quick Start**
- [Organize your scripts as a SoS script](1. Quick Start#organize-your-scripts-as-a-sos-script)
- [Make the script work for other input files](1. Quick Start#make-the-script-work-for-other-input-files)
- [Ignore steps that do not need to be rerun](1. Quick Start#ignore-steps-that-do-not-need-to-be-rerun)
- [Execute steps in parallel](1. Quick Start#execute-steps-in-parallel)
- [Writing in Makefile style](1. Quick Start#writing-in-makefile-style)
- [Generating reports for your analysis](1. Quick Start#generating-reports-for-your-analysis)

**2. Examples**
- [Feature list](2. Examples#feature-list)
- [Example 1: Update sidebars of SoS Wiki](2. Examples#example-1-update-sidebars-of-sos-wiki)
- [Example 2: String interpolation](2. Examples#example-2-string-interpolation)
- [Example 3: Use wildcards to derive output file names](2. Examples#example-3-use-wildcards-to-derive-output-file-names)
    - [Example 3: Use docker image to process data](2. Examples#example-3-use-docker-image-to-process-data)

**3. Interactive SoS**
- [Using SoS with ipython](3. Interactive SoS#using-sos-with-ipython)
    - [Setting up ipython](3. Interactive SoS#setting-up-ipython)
    - [SoS ipython magics](3. Interactive SoS#sos-ipython-magics)
        - [Magic `sosdict`](3. Interactive SoS#magic-sosdict)
        - [Magic `sos`](3. Interactive SoS#magic-sos)
        - [Magic `sospaste`](3. Interactive SoS#magic-sospaste)
        - [Magic `sosset`](3. Interactive SoS#magic-sosset)
    - [A complete example](3. Interactive SoS#a-complete-example)
- [Using SoS with Jupyter notebook](3. Interactive SoS#using-sos-with-jupyter-notebook)
    - [Installing the SoS kernel](3. Interactive SoS#installing-the-sos-kernel)
    - [Creating a SoS Jupyter notebook](3. Interactive SoS#creating-a-sos-jupyter-notebook)
    - [Using the SoS kernel](3. Interactive SoS#using-the-sos-kernel)
    - [SOS Magics](3. Interactive SoS#sos-magics)
    - [Convert `.ipynb` files to `.sos`](3. Interactive SoS#convert-ipynb-files-to-sos)
- [Using SoS with vim and ipython](3. Interactive SoS#using-sos-with-vim-and-ipython)
- [Using SoS with spyder](3. Interactive SoS#using-sos-with-spyder)
- [More notes:](3. Interactive SoS#more-notes)

**4. SoS Docker Guide**
- [What is docker and why it is helpful](4. SoS Docker Guide#what-is-docker-and-why-it-is-helpful)
- [Installing and configuring docker](4. SoS Docker Guide#installing-and-configuring-docker)
    - [Configuration for Mac](4. SoS Docker Guide#configuration-for-mac)
- [Running a workflow with docker](4. SoS Docker Guide#running-a-workflow-with-docker)
- [Building a docker image](4. SoS Docker Guide#building-a-docker-image)
- [Writing a workflow with docker support](4. SoS Docker Guide#writing-a-workflow-with-docker-support)
- [Limitations](4. SoS Docker Guide#limitations)

**5. SoS Reporting Guide**
- [Reporting features of Script of Scripts](5. SoS Reporting Guide#reporting-features-of-script-of-scripts)
- [Action `report`](5. SoS Reporting Guide#action-report)
- [Pandoc with HTML and pdf output](5. SoS Reporting Guide#pandoc-with-html-and-pdf-output)
- [Rmarkdown](5. SoS Reporting Guide#rmarkdown)
- [Multiple reports](5. SoS Reporting Guide#multiple-reports)

