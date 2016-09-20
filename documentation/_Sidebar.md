**[Wiki Home](https://github.com/BoPeng/SOS/wiki)**

**Introduction**
- [Terminology & Grammar](Introduction#terminology--grammar)

**Syntax**
- [SoS Syntax](Syntax#sos-syntax)
    - [Raw multi-line strings](Syntax#raw-multi-line-strings)
    - [String interpolation](Syntax#string-interpolation)
    - [Section header for workflow steps](Syntax#section-header-for-workflow-steps)
    - [SoS directives](Syntax#sos-directives)
    - [Script style function](Syntax#script-style-function)
    - [`include` keyword](Syntax#include-keyword)

**Structure**
- [File Structure](Structure#file-structure)
    - [Global definitions](Structure#global-definitions)
    - [Command line options](Structure#command-line-options)
    - [Optional arguments](Structure#optional-arguments)
    - [Required arguments](Structure#required-arguments)

**Workflow**
- [Workflow definitions](Workflow#workflow-definitions)
    - [Single workflow](Workflow#single-workflow)
    - [Multiple workflows](Workflow#multiple-workflows)
    - [Shared workflow steps](Workflow#shared-workflow-steps)
    - [Subworkflow](Workflow#subworkflow)
    - [Combined workflow](Workflow#combined-workflow)
    - [Nested workflow](Workflow#nested-workflow)

**Steps**
- [Workflow steps](Steps#workflow-steps)
    - [Step options](Steps#step-options)
        - [Option `skip`](Steps#option-skip)
        - [Option `sigil`](Steps#option-sigil)
        - [Option `alias`](Steps#option-alias)
        - [Option `provides`](Steps#option-provides)
    - [Step input](Steps#step-input)
        - [Input files](Steps#input-files)
        - [Option `filetype`](Steps#option-filetype)
        - [Option `group_by`](Steps#option-group_by)
        - [Option `for_each`](Steps#option-for_each)
        - [Option `paired_with`](Steps#option-paired_with)
        - [Option `pattern`](Steps#option-pattern)
        - [Option `skip`](Steps#option-skip)
        - [`dynamic` input files](Steps#dynamic-input-files)
        - [Summary](Steps#summary)
    - [Step output](Steps#step-output)
        - [Output files](Steps#output-files)
        - [`dynamic` output files](Steps#dynamic-output-files)
    - [Step dependencies](Steps#step-dependencies)
    - [Step process](Steps#step-process)
        - [Step process](Steps#step-process)
        - [External `task`](Steps#external-task)
        - [Option `workdir`](Steps#option-workdir)
        - [Option `concurrent`](Steps#option-concurrent)

**Make Style Rules**
- [Makefile-style steps](Make-Style-Rules#makefile-style-steps)

**Actions**
- [Step action](Actions#step-action)
    - [Option `run_mode`](Actions#option-run_mode)
    - [Option `docker_image`](Actions#option-docker_image)
    - [Option `docker_file`](Actions#option-docker_file)
    - [Action `sos_run`](Actions#action-sos_run)
    - [Action `run`, `bash`, `sh`, `csh`, `tcsh`, `zsh`](Actions#action-run-bash-sh-csh-tcsh-zsh)
    - [Action `python` and `python3`](Actions#action-python-and-python3)
    - [Action `R` and `check_R_library`](Actions#action-r-and-check_r_library)
    - [Action `perl`, `ruby`](Actions#action-perl-ruby)
    - [Action `node`, `JavaScript`](Actions#action-node-javascript)
    - [Action `docker_build`](Actions#action-docker_build)
    - [Action `download`](Actions#action-download)
    - [Action `report`](Actions#action-report)
    - [Action `pandoc`](Actions#action-pandoc)
    - [Action `check_command`](Actions#action-check_command)
    - [Action `fail_if`](Actions#action-fail_if)
    - [Action `warn_if`](Actions#action-warn_if)
    - [Action `abort_if`](Actions#action-abort_if)
- [Utility functions and `logger`](Actions#utility-functions-and-logger)
    - [Function `get_output`](Actions#function-get_output)
    - [Function `expand_pattern`](Actions#function-expand_pattern)
    - [SoS `logger` object](Actions#sos-logger-object)

**Execution**
- [Execution of workflows](Execution#execution-of-workflows)
    - [`inspect`, `prepare`, and `run` mode](Execution#inspect-prepare-and-run-mode)
    - [Configuration file](Execution#configuration-file)
    - [Parallel execution](Execution#parallel-execution)

**User Interface**
- [Command `sos`](User-Interface#command-sos)
    - [subcommand `run`](User-Interface#subcommand-run)
        - [Run modes (option `-i`, `-p`, and `-f`)](User-Interface#run-modes-option-i-p-and-f)
        - [Use of configuration file (option `-c`)](User-Interface#use-of-configuration-file-option-c)
    - [subcommand `inspect` or `dryrun`](User-Interface#subcommand-inspect-or-dryrun)
    - [subcommand `prepare`](User-Interface#subcommand-prepare)
    - [subcommand `view` or `show`](User-Interface#subcommand-view-or-show)
    - [subcommand `config`](User-Interface#subcommand-config)
    - [subcommand `analyze` (or `summarize`) (Not Implemented)](User-Interface#subcommand-analyze-or-summarize-not-implemented)
    - [TBD Features (Not Implemented)](User-Interface#tbd-features-not-implemented)
- [Command `sos-runner`](User-Interface#command-sos-runner)

