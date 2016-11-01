**[Wiki Home](https://github.com/BoPeng/SOS/wiki)**

**1. Introduction**
- [Overview of SoS concepts](1.-Introduction#overview-of-sos-concepts)
- [Formal definitions of terminology & grammar](1.-Introduction#formal-definitions-of-terminology--grammar)

**2. SoS Syntax**
- [String interpolation](2.-SoS-Syntax#string-interpolation)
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

**6. SoS Steps**
- [Targets](6.-SoS-Steps#targets)
    - [`executable` target](6.-SoS-Steps#executable-target)
    - [`sos_variable` target](6.-SoS-Steps#sos_variable-target)
    - [`env_variable` target](6.-SoS-Steps#env_variable-target)
    - [`dynamic` target](6.-SoS-Steps#dynamic-target)
- [Step name and alias](6.-SoS-Steps#step-name-and-alias)
- [Step options](6.-SoS-Steps#step-options)
    - [Option `skip`](6.-SoS-Steps#option-skip)
    - [Option `sigil`](6.-SoS-Steps#option-sigil)
    - [Option `shared`](6.-SoS-Steps#option-shared)
    - [Option `provides`](6.-SoS-Steps#option-provides)
- [Step input](6.-SoS-Steps#step-input)
    - [Input files](6.-SoS-Steps#input-files)
    - [Option `filetype`](6.-SoS-Steps#option-filetype)
    - [Option `group_by`](6.-SoS-Steps#option-group_by)
    - [Option `for_each`](6.-SoS-Steps#option-for_each)
    - [Option `paired_with`](6.-SoS-Steps#option-paired_with)
    - [Option `pattern`](6.-SoS-Steps#option-pattern)
    - [Option `skip`](6.-SoS-Steps#option-skip)
    - [`dynamic` input files](6.-SoS-Steps#dynamic-input-files)
    - [Summary](6.-SoS-Steps#summary)
- [Step output](6.-SoS-Steps#step-output)
    - [Output files](6.-SoS-Steps#output-files)
    - [`dynamic` output files](6.-SoS-Steps#dynamic-output-files)
- [Step dependencies](6.-SoS-Steps#step-dependencies)
- [Step process](6.-SoS-Steps#step-process)
- [External `task`](6.-SoS-Steps#external-task)
    - [Option `workdir`](6.-SoS-Steps#option-workdir)
    - [Option `concurrent`](6.-SoS-Steps#option-concurrent)
    - [Option `env`](6.-SoS-Steps#option-env)
    - [Option `prepend_path`](6.-SoS-Steps#option-prepend_path)
    - [Option `walltime`](6.-SoS-Steps#option-walltime)

**7. Make Style Rules**
- [Makefile-style steps](7.-Make-Style-Rules#makefile-style-steps)

**8. SoS Actions**
- [Option `run_mode`](8.-SoS-Actions#option-run_mode)
- [Option `docker_image`](8.-SoS-Actions#option-docker_image)
- [Option `docker_file`](8.-SoS-Actions#option-docker_file)
- [Action `sos_run`](8.-SoS-Actions#action-sos_run)
- [Action `run`, `bash`, `sh`, `csh`, `tcsh`, `zsh`](8.-SoS-Actions#action-run-bash-sh-csh-tcsh-zsh)
- [Action `python` and `python3`](8.-SoS-Actions#action-python-and-python3)
- [Action `R` and `check_R_library`](8.-SoS-Actions#action-r-and-check_r_library)
- [Action `perl`, `ruby`](8.-SoS-Actions#action-perl-ruby)
- [Action `node`, `JavaScript`](8.-SoS-Actions#action-node-javascript)
- [Action `docker_build`](8.-SoS-Actions#action-docker_build)
- [Action `download`](8.-SoS-Actions#action-download)
- [Action `report`](8.-SoS-Actions#action-report)
- [Action `pandoc`](8.-SoS-Actions#action-pandoc)
- [Action `check_command`](8.-SoS-Actions#action-check_command)
- [Action `fail_if`](8.-SoS-Actions#action-fail_if)
- [Action `warn_if`](8.-SoS-Actions#action-warn_if)
- [Action `abort_if`](8.-SoS-Actions#action-abort_if)
- [Utility functions and `logger`](8.-SoS-Actions#utility-functions-and-logger)
- [Function `get_output`](8.-SoS-Actions#function-get_output)
- [Function `expand_pattern`](8.-SoS-Actions#function-expand_pattern)
- [SoS `logger` object](8.-SoS-Actions#sos-logger-object)

**9. Workflow Execution**
- [Specification of workflow or targets](9.-Workflow-Execution#specification-of-workflow-or-targets)
- [DAG and Parallel execution](9.-Workflow-Execution#dag-and-parallel-execution)
- [Runtime signature](9.-Workflow-Execution#runtime-signature)
- [Removal of intermediate files](9.-Workflow-Execution#removal-of-intermediate-files)
- [Targets of workflow](9.-Workflow-Execution#targets-of-workflow)
- [Configuration file](9.-Workflow-Execution#configuration-file)
- [`inspect` and `prepare` workflows](9.-Workflow-Execution#inspect-and-prepare-workflows)
- [Alternative search path `$PATH`](9.-Workflow-Execution#alternative-search-path-path)

**10. User Interface**
- [Command `sos`](10.-User-Interface#command-sos)
- [subcommand `run`](10.-User-Interface#subcommand-run)
- [subcommand `dryrun`](10.-User-Interface#subcommand-dryrun)
- [subcommand `prepare`](10.-User-Interface#subcommand-prepare)
- [subcommand `convert`](10.-User-Interface#subcommand-convert)
- [subcommand `config`](10.-User-Interface#subcommand-config)
- [subcommand `remove`](10.-User-Interface#subcommand-remove)
- [subcommand `pack`](10.-User-Interface#subcommand-pack)
- [subcommand `unpack`](10.-User-Interface#subcommand-unpack)
- [Command `sos-runner`](10.-User-Interface#command-sos-runner)

