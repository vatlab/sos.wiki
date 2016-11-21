**[Wiki Home](https://github.com/BoPeng/SOS/wiki)**

**1. Introduction**
- [Overview of SoS concepts](1.-Introduction#overview-of-sos-concepts)
- [Formal definitions of terminology & grammar](1.-Introduction#formal-definitions-of-terminology--grammar)

**2. SoS Syntax**
- [String interpolation](2.-SoS-Syntax#string-interpolation)
    - [Inclusion of sigil in string](2.-SoS-Syntax#inclusion-of-sigil-in-string)
    - [Alternativer sigil](2.-SoS-Syntax#alternativer-sigil)
- [Section header for workflow steps](2.-SoS-Syntax#section-header-for-workflow-steps)
- [SoS directives](2.-SoS-Syntax#sos-directives)
- [Script style function](2.-SoS-Syntax#script-style-function)

**3. File Structure**
- [Global definitions](3.-File-Structure#global-definitions)
- [`%include` preprocessor](3.-File-Structure#include-preprocessor)
- [`%if .. %elif ..%else .. %endif`](3.-File-Structure#if-elif-else-endif)

**4. Command line options and configuration file**
- [Command line options](4.-Command-line-options-and-configuration-file#command-line-options)
    - [Optional arguments](4.-Command-line-options-and-configuration-file#optional-arguments)
    - [Required arguments](4.-Command-line-options-and-configuration-file#required-arguments)
    - [Redefinition of `parameter`](4.-Command-line-options-and-configuration-file#redefinition-of-parameter)
- [Configuration files](4.-Command-line-options-and-configuration-file#configuration-files)

**5. Workflow Definition**
- [Single workflow](5.-Workflow-Definition#single-workflow)
- [Multiple workflows](5.-Workflow-Definition#multiple-workflows)
- [Shared workflow steps](5.-Workflow-Definition#shared-workflow-steps)
- [Subworkflow](5.-Workflow-Definition#subworkflow)
- [Combined workflow](5.-Workflow-Definition#combined-workflow)
- [Nested workflow](5.-Workflow-Definition#nested-workflow)

**6. Targets**
- [Targets](6.-Targets#targets)
    - [`executable` target](6.-Targets#executable-target)
    - [`sos_variable` target](6.-Targets#sos_variable-target)
    - [`R_library` target](6.-Targets#r_library-target)
    - [`env_variable` target](6.-Targets#env_variable-target)
    - [`dynamic` target](6.-Targets#dynamic-target)

**7. SoS Steps**
- [Step name and alias](7.-SoS-Steps#step-name-and-alias)
- [Step options](7.-SoS-Steps#step-options)
    - [Option `skip`](7.-SoS-Steps#option-skip)
    - [Option `sigil`](7.-SoS-Steps#option-sigil)
    - [Option `shared`](7.-SoS-Steps#option-shared)
    - [Option `provides`](7.-SoS-Steps#option-provides)
- [Step input](7.-SoS-Steps#step-input)
    - [Input files](7.-SoS-Steps#input-files)
    - [Option `filetype`](7.-SoS-Steps#option-filetype)
    - [Option `group_by`](7.-SoS-Steps#option-group_by)
    - [Option `for_each`](7.-SoS-Steps#option-for_each)
    - [Option `paired_with`](7.-SoS-Steps#option-paired_with)
    - [Option `pattern`](7.-SoS-Steps#option-pattern)
    - [Option `skip`](7.-SoS-Steps#option-skip)
    - [`dynamic` input files](7.-SoS-Steps#dynamic-input-files)
    - [Summary](7.-SoS-Steps#summary)
- [Step output](7.-SoS-Steps#step-output)
    - [Output files](7.-SoS-Steps#output-files)
    - [`dynamic` output files](7.-SoS-Steps#dynamic-output-files)
- [Step dependencies](7.-SoS-Steps#step-dependencies)
- [Step process](7.-SoS-Steps#step-process)
- [External `task`](7.-SoS-Steps#external-task)
    - [Option `workdir`](7.-SoS-Steps#option-workdir)
    - [Option `concurrent`](7.-SoS-Steps#option-concurrent)
    - [Option `env`](7.-SoS-Steps#option-env)
    - [Option `prepend_path`](7.-SoS-Steps#option-prepend_path)
    - [Option `walltime`](7.-SoS-Steps#option-walltime)

**8. Make Style Rules**
- [Makefile-style steps](8.-Make-Style-Rules#makefile-style-steps)

**9. SoS Actions**
- [Option `run_mode`](9.-SoS-Actions#option-run_mode)
- [Option `docker_image`](9.-SoS-Actions#option-docker_image)
- [Option `docker_file`](9.-SoS-Actions#option-docker_file)
- [Action `sos_run`](9.-SoS-Actions#action-sos_run)
- [Action `run`, `bash`, `sh`, `csh`, `tcsh`, `zsh`](9.-SoS-Actions#action-run-bash-sh-csh-tcsh-zsh)
- [Action `python` and `python3`](9.-SoS-Actions#action-python-and-python3)
- [Action `R`](9.-SoS-Actions#action-r)
- [Action `perl`, `ruby`](9.-SoS-Actions#action-perl-ruby)
- [Action `node`, `JavaScript`](9.-SoS-Actions#action-node-javascript)
- [Action `docker_build`](9.-SoS-Actions#action-docker_build)
- [Action `download`](9.-SoS-Actions#action-download)
- [Action `report`](9.-SoS-Actions#action-report)
- [Action `pandoc`](9.-SoS-Actions#action-pandoc)
- [Action `fail_if`](9.-SoS-Actions#action-fail_if)
- [Action `warn_if`](9.-SoS-Actions#action-warn_if)
- [Action `abort_if`](9.-SoS-Actions#action-abort_if)
- [Utility functions and `logger`](9.-SoS-Actions#utility-functions-and-logger)
- [Function `get_output`](9.-SoS-Actions#function-get_output)
- [Function `expand_pattern`](9.-SoS-Actions#function-expand_pattern)
- [SoS `logger` object](9.-SoS-Actions#sos-logger-object)

**10. Workflow Execution**
- [Specification of workflow or targets](10.-Workflow-Execution#specification-of-workflow-or-targets)
- [DAG and Parallel execution](10.-Workflow-Execution#dag-and-parallel-execution)
- [Runtime signature](10.-Workflow-Execution#runtime-signature)
- [Removal of intermediate files](10.-Workflow-Execution#removal-of-intermediate-files)
- [Targets of workflow](10.-Workflow-Execution#targets-of-workflow)
- [Configuration file](10.-Workflow-Execution#configuration-file)
- [`inspect` and `prepare` workflows](10.-Workflow-Execution#inspect-and-prepare-workflows)
- [Alternative search path `$PATH`](10.-Workflow-Execution#alternative-search-path-path)

**11. User Interface**
- [Command `sos`](11.-User-Interface#command-sos)
- [subcommand `run`](11.-User-Interface#subcommand-run)
- [subcommand `dryrun`](11.-User-Interface#subcommand-dryrun)
- [subcommand `prepare`](11.-User-Interface#subcommand-prepare)
- [subcommand `convert`](11.-User-Interface#subcommand-convert)
- [subcommand `config`](11.-User-Interface#subcommand-config)
- [subcommand `remove`](11.-User-Interface#subcommand-remove)
- [subcommand `pack`](11.-User-Interface#subcommand-pack)
- [subcommand `unpack`](11.-User-Interface#subcommand-unpack)
- [Command `sos-runner`](11.-User-Interface#command-sos-runner)

**12. Extending SoS**
- [Understanding `entry_points`](12.-Extending-SoS#understanding-entry_points)
- [Additional actions and targets](12.-Extending-SoS#additional-actions-and-targets)
- [File format conversion](12.-Extending-SoS#file-format-conversion)
- [Preview additional formats](12.-Extending-SoS#preview-additional-formats)
- [Support for a language.](12.-Extending-SoS#support-for-a-language)

