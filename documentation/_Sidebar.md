**[Wiki Home](https://github.com/BoPeng/SOS/wiki)**

**1. Introduction**
- [Terminology & Grammar](1. Introduction#terminology--grammar)

**2. SoS Syntax**
- [Raw multi-line strings](2.-SoS-Syntax#raw-multi-line-strings)
- [String interpolation](2.-SoS-Syntax#string-interpolation)
- [Section header for workflow steps](2.-SoS-Syntax#section-header-for-workflow-steps)
- [SoS directives](2.-SoS-Syntax#sos-directives)
- [Script style function](2.-SoS-Syntax#script-style-function)

**3. File Structure**
- [Global definitions](3.-File-Structure#global-definitions)
- [Command line options](3.-File-Structure#command-line-options)
    - [Optional arguments](3.-File-Structure#optional-arguments)
    - [Required arguments](3.-File-Structure#required-arguments)
    - [Redefinition of `parameter`](3.-File-Structure#redefinition-of-parameter)
- [`%include` preprocessor](3.-File-Structure#include-preprocessor)
- [`%if .. %elif ..%else .. %endif`](3.-File-Structure#if-elif-else-endif)

**4. Workflow Definition**
- [Single workflow](4. Workflow Definition#single-workflow)
- [Multiple workflows](4. Workflow Definition#multiple-workflows)
- [Shared workflow steps](4. Workflow Definition#shared-workflow-steps)
- [Subworkflow](4. Workflow Definition#subworkflow)
- [Combined workflow](4. Workflow Definition#combined-workflow)
- [Nested workflow](4. Workflow Definition#nested-workflow)

**5. SoS Steps**
- [Step options](5. SoS Steps#step-options)
    - [Option `skip`](5. SoS Steps#option-skip)
    - [Option `sigil`](5. SoS Steps#option-sigil)
    - [Option `alias`](5. SoS Steps#option-alias)
    - [Option `provides`](5. SoS Steps#option-provides)
- [Step input](5. SoS Steps#step-input)
    - [Input files](5. SoS Steps#input-files)
    - [Option `filetype`](5. SoS Steps#option-filetype)
    - [Option `group_by`](5. SoS Steps#option-group_by)
    - [Option `for_each`](5. SoS Steps#option-for_each)
    - [Option `paired_with`](5. SoS Steps#option-paired_with)
    - [Option `pattern`](5. SoS Steps#option-pattern)
    - [Option `skip`](5. SoS Steps#option-skip)
    - [`dynamic` input files](5. SoS Steps#dynamic-input-files)
    - [Summary](5. SoS Steps#summary)
- [Step output](5. SoS Steps#step-output)
    - [Output files](5. SoS Steps#output-files)
    - [`dynamic` output files](5. SoS Steps#dynamic-output-files)
- [Step dependencies](5. SoS Steps#step-dependencies)
- [Step process](5. SoS Steps#step-process)
    - [Step process](5. SoS Steps#step-process)
    - [External `task`](5. SoS Steps#external-task)
    - [Option `workdir`](5. SoS Steps#option-workdir)
    - [Option `concurrent`](5. SoS Steps#option-concurrent)

**6. Make Style Rules**
- [Makefile-style steps](6. Make Style Rules#makefile-style-steps)

**7. Actions**
- [Option `run_mode`](7. Actions#option-run_mode)
- [Option `docker_image`](7. Actions#option-docker_image)
- [Option `docker_file`](7. Actions#option-docker_file)
- [Action `sos_run`](7. Actions#action-sos_run)
- [Action `run`, `bash`, `sh`, `csh`, `tcsh`, `zsh`](7. Actions#action-run-bash-sh-csh-tcsh-zsh)
- [Action `python` and `python3`](7. Actions#action-python-and-python3)
- [Action `R` and `check_R_library`](7. Actions#action-r-and-check_r_library)
- [Action `perl`, `ruby`](7. Actions#action-perl-ruby)
- [Action `node`, `JavaScript`](7. Actions#action-node-javascript)
- [Action `docker_build`](7. Actions#action-docker_build)
- [Action `download`](7. Actions#action-download)
- [Action `report`](7. Actions#action-report)
- [Action `pandoc`](7. Actions#action-pandoc)
- [Action `check_command`](7. Actions#action-check_command)
- [Action `fail_if`](7. Actions#action-fail_if)
- [Action `warn_if`](7. Actions#action-warn_if)
- [Action `abort_if`](7. Actions#action-abort_if)
- [Utility functions and `logger`](7. Actions#utility-functions-and-logger)
- [Function `get_output`](7. Actions#function-get_output)
- [Function `expand_pattern`](7. Actions#function-expand_pattern)
- [SoS `logger` object](7. Actions#sos-logger-object)

**8. Workflow Execution**
- [`inspect`, `prepare`, and `run` mode](8. Workflow Execution#inspect-prepare-and-run-mode)
- [Configuration file](8. Workflow Execution#configuration-file)
- [Parallel execution](8. Workflow Execution#parallel-execution)

**9. User Interface**
- [subcommand `run`](9. User Interface#subcommand-run)
    - [Run modes (option `-i`, `-p`, and `-f`)](9. User Interface#run-modes-option-i-p-and-f)
    - [Use of configuration file (option `-c`)](9. User Interface#use-of-configuration-file-option-c)
- [subcommand `inspect` or `dryrun`](9. User Interface#subcommand-inspect-or-dryrun)
- [subcommand `prepare`](9. User Interface#subcommand-prepare)
- [subcommand `view` or `show`](9. User Interface#subcommand-view-or-show)
- [subcommand `config`](9. User Interface#subcommand-config)
- [subcommand `analyze` (or `summarize`) (Not Implemented)](9. User Interface#subcommand-analyze-or-summarize-not-implemented)
- [TBD Features (Not Implemented)](9. User Interface#tbd-features-not-implemented)
- [Command `sos-runner`](9. User Interface#command-sos-runner)

