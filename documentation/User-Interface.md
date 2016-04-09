## Command `sos`
Command `sos` accepts a number of subcommands (similar to `svn`, `git` etc). Its syntax follows

```bash
sos subcommand [subcommand-options]
```

You can use command

```bash
$ sos -h
usage: sos [-h] [--version] {run,dryrun,prepare,show} ...

A workflow system for the execution of commands and scripts in different
languages.

optional arguments:
  -h, --help            show this help message and exit
  --version             show program's version number and exit

subcommands:
  {run,dryrun,prepare,show}
    run                 Execute a SoS script
    dryrun              Execute a SoS script in dryrun mode
    prepare             Execute a SoS script in prepare mode
    show                Show details of a SoS script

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
usage: sos run [-h] [-j JOBS] [-c CONFIG_FILE] [-d] [-p] [-r] [-f]
               [-v {0,1,2,3,4}]
               SCRIPT [WORKFLOW]

Execute a workflow defined in script

positional arguments:
  SCRIPT                A SoS script that defines one or more workflows.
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
  -v {0,1,2,3,4}, --verbosity {0,1,2,3,4}
                        Output error (0), warning (1), info (2), debug (3) and
                        trace (4) information to standard output (default to
                        2).

Run mode options:
  SoS scripts are by default executed in run mode where all steps are
  executed. If one or more of the runmode options are specified (e.g. '-d'
  or '-dpr'), SoS will execute the script in dryrun mode, preparation mode,
  and run mode if respective options are specified, but will stop if an
  error occurs at one mode. This allows you to detect problems and download
  resources before running a script in full power.

  -d                    Execute the workflow in dryrun mode in which step
                        processes are executed normally but with most SoS
                        actions return directly. SoS also produces diagnoistic
                        warning messages in this mode.
  -p                    Execute the workflow in preparation mode in which SoS
                        prepare the execution of workflow by, for example,
                        download required resources and docker images.
  -r                    Execute the workflow in run mode in which all SoS
                        steps will be executed.
  -f                    Execute the workflow in a special run mode that
                        ignores saved runtime signatures and re-execute all
                        the steps. This option overrides '-r' if both are
                        specified.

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
sos run -d myscript align        # run align workflow in dryrun mode 
sos run -dpr myscript            # run a workflow in dryrun, prepare and then run mode 
```

Please refer to [documentation](Documentation#dryrun-prepare-and-run-mode) for details on executing a SoS script in `dryrun`, `prepare` and `run` mode.

The list of acceptable workflow options for `script` can be displayed using command

```bash
sos show script
```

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

### subcommand `dryrun`

This command execute the script in dryrun mode. It is alias to command `sos run -d`.

### subcommand `prepare`

This command execute the script in prepare mode. It is alias to command `sos run -p`.

### subcommand `show`

```bash
usage: sos show [-h] [-v {0,1,2,3,4}] SCRIPT [WORKFLOW]

The show command displays details of all workflows defined in a script,
including description of script, workflow, steps, and command line parameters.
The output can be limited to a specified workflow (which can be a subworkflow
or a combined workflow) if a workflow is specified.

positional arguments:
  SCRIPT                A SoS script that defines one or more workflows.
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
  -v {0,1,2,3,4}, --verbosity {0,1,2,3,4}
                        Output error (0), warning (1), info (2), debug (3) and
                        trace (4) information to standard output (default to
                        2).
```

Note that 

```bash
sos show script
```

lists the workflows defined in script and

```bash
sos show script workflow
```

displays detailed information of specified workflow.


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
  

### subcommand `export` (Not sure if it is useful)

```bash
sos export script [workflow:steps] [workflow-options] [-d OUTPUT_DIR] [-f] [-h]
```

Export `steps` of `workflow` defined in `script` to `script_dir`. This command will write `workflow_step.ext` for each `step` exported with appropriate file extension `ext` (e.g. `.R` for [R](https://www.r-project.org/) script) and `workflow.sh` to execute all the steps. Options of this command include

*  `-d` (output directory): directory to which scripts are written. Default to current directory.
*  `-f` (force): overwrite existing files with different content silently. If unspecified, the command will fail with an error message in such cases.
* `-h` (help): display help message.


### TBD Features (Not Implemented)

* subcommand **`convert`**:
  It might be useful to convert SoS scripts to other workflow language, at least partially. A complete translation is unlikely to be possible so SoS might simply export the SoS script to shell scripts (`sos export`) and create a pipeline for the master shell script.

* subcommand **`export`**:
  export the script to a set of scripts executable in an environment without SoS.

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
