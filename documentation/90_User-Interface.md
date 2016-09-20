## Command `sos`
Command `sos` accepts a number of subcommands (similar to `svn`, `git` etc). Its syntax follows

```bash
sos subcommand [subcommand-options]
```

You can use command

```bash
$ sos -h
usage: sos [-h] [--version] {run,inspect,dryrun,prepare,view,show,config} ...

A workflow system for the execution of commands and scripts in different
languages.

optional arguments:
  -h, --help            show this help message and exit
  --version             show program's version number and exit

subcommands:
  {run,inspect,dryrun,prepare,view,show,config}
    run                 Execute a SoS script
    inspect (dryrun)    Execute a SoS script in inspect mode
    prepare             Execute a SoS script in prepare mode
    view (show)         View a SoS script or workflow in various formats

Use 'sos cmd -h' for details about each subcommand. Please contact Bo Peng
(bpeng at mdanderson.org) if you have any question.
```

to get a list of subcommands with brief descriptions and

```bash
sos subcommand -h
```

to get detailed description of a particular subcommand.


### subcommand `run`

```
$ sos run -h
usage: sos run [-h] [-j JOBS] [-c CONFIG_FILE] [-r REPORT_FILE] [-i] [-p] [-f]
               [-F] [-v {0,1,2,3,4}]
               SCRIPT [WORKFLOW]

Execute a workflow defined in script

positional arguments:
  SCRIPT                A SoS script that defines one or more workflows. The
                        script can be a filename or a URL from which the
                        content of a SoS will be read. If a valid file cannot
                        be located or downloaded, SoS will search for the
                        script in a search path specified by variable
                        `sos_path` defined in the global SoS configuration
                        file (~/.sos/config.yaml).
  WORKFLOW              Name of the workflow to execute. This option can be
                        ignored if the script defines a default workflow (with
                        no name or with name `default`) or defines only a
                        single workflow. A subworkflow or a combined workflow
                        can also be specified, where a subworkflow executes a
                        subset of workflow (`name_steps` where `steps` can be
                        `n` (a step `n`), `-n` (up to step `n`), `n-m` (from
                        step `n` to `m`), and `n-` (from step `n`)), and a
                        combined workflow executes to multiple (sub)workflows
                        combined by `+` (e.g. `A_0+B+B`).

optional arguments:
  -h, --help            show this help message and exit
  -j JOBS               Number of concurrent process allowed. A workflow is by
                        default executed sequentially (-j 1). If a greater
                        than 1 number is specified SoS will execute the
                        workflow in parallel mode and execute up to specified
                        processes concurrently. These include looped processes
                        within a step (with runtime option `concurrent=True`)
                        and steps with non-missing required files.
  -c CONFIG_FILE        A configuration file in the format of YAML/JSON. The
                        content of the configuration file will be available as
                        a dictionary CONF in the SoS script being executed.
  -r REPORT_FILE        Name of file a file that record output from report
                        lines (lines starts with !) and report action of the
                        script.
  -v {0,1,2,3,4}, --verbosity {0,1,2,3,4}
                        Output error (0), warning (1), info (2), debug (3) and
                        trace (4) information to standard output (default to
                        2).

Run mode options:
  SoS scripts are by default executed in run mode where all the script is
  run in inspect mode to check syntax error, prepare mode to prepare
  resources, and run mode to execute the pipelines. Run mode options allow
  you to check the script or download resources without actually running the
  workflow.

  -i                    Execute the workflow in inspect mode in which step
                        processes are executed normally but with most SoS
                        actions return directly. SoS also produces diagnoistic
                        warning messages in this mode.
  -p                    Execute the workflow in dyrun mode, and then
                        preparation mode in which SoS prepare the execution of
                        workflow by, for example, download required resources
                        and docker images.
  -f                    Execute the workflow in a special run mode that
                        ignores saved runtime signatures and re-execute all
                        the steps.
  -F                    Execute the workflow in a special run mode that re-use
                        existing output files and recontruct runtime
                        signatures if output files exist.

Arbitrary parameters defined by the [parameters] step of the script, and
[parameters] steps of other scripts if nested workflows are defined in other
SoS files (option `source`). The name, default and type of the parameters are
specified in the script. Single value parameters should be passed using option
`--name value` and multi-value parameters should be passed using option
`--name value1 value2`.
```

Examples of the `sos run` include

```bash
sos run -h                       # get help message
sos run myscript                 # run default workflow defined in myscript
sos run myscript align           # run workflow align defined in myscript
sos run myscript align+call      # run a combined workflow align+call
sos run myscript align -h        # help message for the align workflow defined in myscript
sos run -i myscript align        # run align workflow in inspect mode 
```

The list of acceptable workflow options for `script` can be displayed using command

```bash
sos show script
```

#### Run modes (option `-i`, `-p`, and `-f`)

Please refer to [documentation](Documentation#inspect-prepare-and-run-mode) for details on executing a SoS script in `inspect`, `prepare` and `run` mode.

#### Use of configuration file (option `-c`)

The `-c` option allows the specification of a configuration file in YAML format. YAML is a superset of JSON so any configuration file in JSON format should also be acceptable. Variables defined in the configuration file are available in SoS script as a dictionary `CONFIG`. For example

```
gatk_path = CONFIG['gatk_path']
```

or equivalently

```
gatk_path = CONFIG.gatk_path
```

requires a configuration file with `gatk_path` defined. If you do not want to require a configuration file, you can define `gatk_path` as

```
gatk_path = CONFIG.get('gatk_path', '/path/to/default/gatk')
```

In this way, a default path would be used if no configuration file is specified (so `CONFIG` is an empty dictionary) or if `gatk_path` is not defined in the specified configuration file.

If you would further want to allow modification of this value from command line, you can place this definition in the `[parameters]` section

```
[parameters]
# path to gatk executable
gatk_path = CONFIG.get('gatk_path', '/path/to/default/gatk')
```

In this way, users have the freedom to use the default value, define a value in a configuration file, and provide another value from command line. 

### subcommand `inspect` or `dryrun`

This command execute the script in inspect mode. It is alias to command `sos run -i`.

### subcommand `prepare`

This command execute the script in prepare mode. It is alias to command `sos run -p`.

### subcommand `view` or `show`

```bash
$ sos view -h
usage: sos view [-h] [--html [FILENAME]] [--markdown FILENAME] [--term]
                [-v {0,1,2,3,4}]
                SCRIPT [WORKFLOW]

The show command displays details of all workflows defined in a script,
including description of script, workflow, steps, and command line parameters.
The output can be limited to a specified workflow (which can be a subworkflow
or a combined workflow) if a workflow is specified.

positional arguments:
  SCRIPT                A SoS script that defines one or more workflows. The
                        script can be a filename or a URL from which the
                        content of a SoS will be read. If a valid file cannot
                        be located or downloaded, SoS will search for the
                        script in a search path specified by variable
                        `sos_path` defined in the global SoS configuration
                        file (~/.sos/config.yaml).
  WORKFLOW              Name of the workflow to execute. This option can be
                        ignored if the script defines a default workflow (with
                        no name or with name `default`) or defines only a
                        single workflow. A subworkflow or a combined workflow
                        can also be specified, where a subworkflow executes a
                        subset of workflow (`name_steps` where `steps` can be
                        `n` (a step `n`), `-n` (up to step `n`), `n-m` (from
                        step `n` to `m`), and `n-` (from step `n`)), and a
                        combined workflow executes to multiple (sub)workflows
                        combined by `+` (e.g. `A_0+B+B`).

optional arguments:
  -h, --help            show this help message and exit
  --html [FILENAME]     Generate a syntax-highlighted HTML file, write it to a
                        specified file, or view in a browser if no filename is
                        specified. Additional argument --raw can be used to
                        specify a URL to raw file, arguments --linenos and
                        --style can be used to customize style of html output.
                        You can pass an arbitrary name to option --style get a
                        list of available styles.
  --markdown FILENAME   Generate a markdown version of script and save it to a
                        specified file.
  --term                Output syntax-highlighted script or workflow to the
                        terminal. Additional arguments --bg=light|dark
                        --lineno can be used to customized output.
  -v {0,1,2,3,4}, --verbosity {0,1,2,3,4}
                        Output error (0), warning (1), info (2), debug (3) and
                        trace (4) information to standard output (default to
                        2).

Extra command line argument could be specified to customize the style of html,
markdown, and terminal output.
```

Note that 

```bash
sos show script
```

lists the workflows defined in script and

```bash
sos view script workflow
```

displays detailed information of specified workflow.

The `--html` option is very useful in displaying SoS scripts with proper syntax highlighting for different embedded languages. It can be used to generate a nice-looking .html file if you run

```
sos view myscript.sos --html myscript.sos.html
```

or generate a temporary file and display it in a browser if you do not specify an output filename.

```
sos view myscript.sos --html myscript.sos.html
```

For example, the example in our [QuickStart Guide](https://github.com/bpeng2000/SOS/wiki/Quick-Start) can be displayed as

 [[/media/QuickStart.sos.html.png]]. 

It is also worth noting that you are a VIM user, it is highly recommended that you install the SoS syntax file so that your SoS scripts can be properly highlighted during editing. This is not only visually appealing but is very helpful in identifying syntax errors as you write. The same script in vim with a dark background would look look like 

 [[/media/QuickStart.sos.vim.png]]

### subcommand `config`

```
usage: sos config [-h] [-g] [-c CONFIG_FILE]
                  (--get [OPTION [OPTION ...]] | --unset OPTION [OPTION ...] | --set KEY VALUE [KEY VALUE ...])
                  [-v {0,1,2,3,4}]

The config command displays, set, and unset configuration variables defined in
global or local configuration files.

optional arguments:
  -h, --help            show this help message and exit
  -g, --global          If set, change global (~/.sos/config.yaml) instead of
                        local (.sos/config.yaml) configuration
  -c CONFIG_FILE, --config CONFIG_FILE
                        User specified configuration file in YAML format. This
                        file will not be automatically loaded by SoS but can
                        be specified using option `-c`
  --get [OPTION [OPTION ...]]
                        Display values of specified configuration. The
                        arguments of this option can be a single configuration
                        option or a list of option. Wildcard characters are
                        allowed to match more options (e.g. '*timeout',
                        quotation is needed to avoid shell expansion). If no
                        option is given, all options will be outputted.
  --unset OPTION [OPTION ...]
                        Unset (remove) settings for specified options. The
                        arguments of this option can be a single configuration
                        option or a list of option. Wildcard characters are
                        allowed to match more options (e.g. '*timeout', or '*'
                        for all options, quotation is needed to avoid shell
                        expansion).
  --set KEY VALUE [KEY VALUE ...]
                        --set KEY VALUE sets VALUE to variable KEY. The value
                        can be any valid python expression (e.g. 5 for integer
                        5 and '{"c": 2, "d": 1}' for a dictionary) with
                        invalid expression (e.g. val without quote) considered
                        as string. Syntax 'A.B=v' can be used to add {'B': v}
                        to dictionary 'A', and --set KEY VALUE1 VALUE2 ...
                        will create a list with multiple values.
  -v {0,1,2,3,4}, --verbosity {0,1,2,3,4}
                        Output error (0), warning (1), info (2), debug (3) and
                        trace (4) information to standard output (default to
                        2).

```

This subcommand can read/write three configuration files

1. **`~/.sos/config.yaml`** A global SoS configuration file. (option `--global`)
2. **`.sos/config.yaml`** Project specific SoS configuration file. (default)
3. **User specified** Any configuration file specified with option `-c` (`--config`).

The global and local configuration files will be loaded by default. Other configuration files can be specified using option `-c` of the `sos run` command. Options defined in these configuration file will be available to the script as dictionary `CONFIG`. 

Note that you can set complex datatypes from command line using Python expressions,

```
sos config --set a '{"b":1}'
```

although 

```
sos config --set a.b 1
```

is easier to write if you only need to set one key `b` in dictionary `a`.

### subcommand `analyze` (or `summarize`) (Not Implemented)

SoS saves runtime information during the execution of SoS script. Such information includes the start and end time of each step, CPU and memory usage, and the size of the current working directory. Users can learn the details of a previous run by running command

```bash
sos analyze
```

from the directory where the script was excuted. If the script has been executed multiple times, you can use option `-l` (list) to list all available runtime IDs,

```bash
sos analyze -l 
```

and use command

```bash
sos analyze ID
```

to display details of that particular run.

Other options include

* `-s`: summarize runtime information of all previous runs.
* `-o`: write a report to specified file
  


### TBD Features (Not Implemented)

* subcommand **`convert`**:
  It might be useful to convert SoS scripts to other workflow language, at least partially. A complete translation is unlikely to be possible so SoS might simply export the SoS script to shell scripts (`sos export`) and create a pipeline for the master shell script.

* subcommand **`export`**:

```bash
sos export script [workflow:steps] [workflow-options] [-d OUTPUT_DIR] [-f] [-h]
```

Export `steps` of `workflow` defined in `script` to `script_dir`. This command will write `workflow_step.ext` for each `step` exported with appropriate file extension `ext` (e.g. `.R` for [R](https://www.r-project.org/) script) and `workflow.py` to execute all the steps. 

* subcommand **`admin`**:
  Reserved for miscellaneous adminstrative actions such as the setting of user options.

* subcommand **`edit`**: potentially a GUI viewer and editor for SoS scripts.

These features might be implemented in the future when needs arise.

## Command `sos-runner`

Command `sos-runner` is a shortcut for ``sos run`` so

```bash
sos-runner script
```

is equivalent to

```bash
sos run script
```

This allows a SoS script to be executed directly if it is executable with shebang line

```
#!/usr/bin/env sos-runner
```