**[Wiki Home](https://github.com/BoPeng/SOS/wiki)**

**10_Introduction**
- [Terminology & Grammar](10_Introduction#terminology--grammar)

**20_Syntax**
- [SoS Syntax](20_Syntax#sos-syntax)
    - [Raw multi-line strings](20_Syntax#raw-multi-line-strings)
    - [String interpolation](20_Syntax#string-interpolation)
    - [Section header for workflow steps](20_Syntax#section-header-for-workflow-steps)
    - [SoS directives](20_Syntax#sos-directives)
    - [Script style function](20_Syntax#script-style-function)
    - [`include` keyword](20_Syntax#include-keyword)

**30_Structure**
- [File Structure](30_Structure#file-structure)
    - [Global definitions](30_Structure#global-definitions)
    - [Command line options](30_Structure#command-line-options)
    - [Optional arguments](30_Structure#optional-arguments)
    - [Required arguments](30_Structure#required-arguments)

**40_Workflow**
- [Workflow definitions](40_Workflow#workflow-definitions)
    - [Single workflow](40_Workflow#single-workflow)
    - [Multiple workflows](40_Workflow#multiple-workflows)
    - [Shared workflow steps](40_Workflow#shared-workflow-steps)
    - [Subworkflow](40_Workflow#subworkflow)
    - [Combined workflow](40_Workflow#combined-workflow)
    - [Nested workflow](40_Workflow#nested-workflow)

**50_Steps**
- [Workflow steps](50_Steps#workflow-steps)
    - [Step options](50_Steps#step-options)
        - [Option `skip`](50_Steps#option-skip)
        - [Option `sigil`](50_Steps#option-sigil)
        - [Option `alias`](50_Steps#option-alias)
        - [Option `provides`](50_Steps#option-provides)
    - [Step input](50_Steps#step-input)
        - [Input files](50_Steps#input-files)
        - [Option `filetype`](50_Steps#option-filetype)
        - [Option `group_by`](50_Steps#option-group_by)
        - [Option `for_each`](50_Steps#option-for_each)
        - [Option `paired_with`](50_Steps#option-paired_with)
        - [Option `pattern`](50_Steps#option-pattern)
        - [Option `skip`](50_Steps#option-skip)
        - [`dynamic` input files](50_Steps#dynamic-input-files)
        - [Summary](50_Steps#summary)
    - [Step output](50_Steps#step-output)
        - [Output files](50_Steps#output-files)
        - [`dynamic` output files](50_Steps#dynamic-output-files)
    - [Step dependencies](50_Steps#step-dependencies)
    - [Step process](50_Steps#step-process)
        - [Step process](50_Steps#step-process)
        - [External `task`](50_Steps#external-task)
        - [Option `workdir`](50_Steps#option-workdir)
        - [Option `concurrent`](50_Steps#option-concurrent)

**60_MakeStyleSteps**
- [Makefile-style steps](60_MakeStyleSteps#makefile-style-steps)

**70_Actions**
- [Step action](70_Actions#step-action)
    - [Option `run_mode`](70_Actions#option-run_mode)
    - [Option `docker_image`](70_Actions#option-docker_image)
    - [Option `docker_file`](70_Actions#option-docker_file)
    - [Action `sos_run`](70_Actions#action-sos_run)
    - [Action `run`, `bash`, `sh`, `csh`, `tcsh`, `zsh`](70_Actions#action-run-bash-sh-csh-tcsh-zsh)
    - [Action `python` and `python3`](70_Actions#action-python-and-python3)
    - [Action `R` and `check_R_library`](70_Actions#action-r-and-check_r_library)
    - [Action `perl`, `ruby`](70_Actions#action-perl-ruby)
    - [Action `node`, `JavaScript`](70_Actions#action-node-javascript)
    - [Action `docker_build`](70_Actions#action-docker_build)
    - [Action `download`](70_Actions#action-download)
    - [Action `report`](70_Actions#action-report)
    - [Action `pandoc`](70_Actions#action-pandoc)
    - [Action `check_command`](70_Actions#action-check_command)
    - [Action `fail_if`](70_Actions#action-fail_if)
    - [Action `warn_if`](70_Actions#action-warn_if)
    - [Action `abort_if`](70_Actions#action-abort_if)
- [Utility functions and `logger`](70_Actions#utility-functions-and-logger)
    - [Function `get_output`](70_Actions#function-get_output)
    - [Function `expand_pattern`](70_Actions#function-expand_pattern)
    - [SoS `logger` object](70_Actions#sos-logger-object)

**80_Execution**
- [Execution of workflows](80_Execution#execution-of-workflows)
    - [`inspect`, `prepare`, and `run` mode](80_Execution#inspect-prepare-and-run-mode)
    - [Configuration file](80_Execution#configuration-file)
    - [Parallel execution](80_Execution#parallel-execution)

**90_User Interface**
- [Command `sos`](90_User-Interface#command-sos)
    - [subcommand `run`](90_User-Interface#subcommand-run)
        - [Run modes (option `-i`, `-p`, and `-f`)](90_User-Interface#run-modes-option-i-p-and-f)
        - [Use of configuration file (option `-c`)](90_User-Interface#use-of-configuration-file-option-c)
    - [subcommand `inspect` or `dryrun`](90_User-Interface#subcommand-inspect-or-dryrun)
    - [subcommand `prepare`](90_User-Interface#subcommand-prepare)
    - [subcommand `view` or `show`](90_User-Interface#subcommand-view-or-show)
    - [subcommand `config`](90_User-Interface#subcommand-config)
    - [subcommand `analyze` (or `summarize`) (Not Implemented)](90_User-Interface#subcommand-analyze-or-summarize-not-implemented)
    - [TBD Features (Not Implemented)](90_User-Interface#tbd-features-not-implemented)
- [Command `sos-runner`](90_User-Interface#command-sos-runner)

