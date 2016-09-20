## Execution of workflows

### `inspect`, `prepare`, and `run` mode

**A sos script will be by default executed three times**, in `inspect`, `prepare` and `run` modes. Basically,

* The `inspect` mode will check syntax errors of the script and execute actions that are executable in `inspect` mode (e.g. actions such as `check_command` to check the existence of commands). 
* The `prepare` mode will prepare the execution of the script by, for example, downloading required resources and execute actions that are executable in `prepare` mode (e.g. action `download` to download required resources).
* The `run` mode will execute all steps.

Syntax and basic execution errors are collected in `inspect` and `prepare` mode to be reported altogether, whereas other runtime errors will terminate the execution of script in `run` mode. In addition, **all expressions and statements will be terminated after 5 seconds in `inspect` mode** so all time-consuming actions should be executed only in `run` mode. If you are on a particularly slow machine, you can relax this by setting an option `sos_inspect_timeout` in `~/.sos/config.yaml` (see section [configuration file](#configuration-file) for details.

For example, with the following (incomplete) script

```python
[0]
download('hg19 reference genome')

[10]
check_command('fastqc')
run:
    fastqc ...

[20]
run: docker_image='ubuntu'
  script running in docker

[30]
check_command('tophat')
run:
   tophat ...
```

Running this script will
* execute the script in `inspect` mode to check the existence of commands `fastqc` and `tophat` and terminate if any of the commands does not exist. It also checks command `/bin/bash` for action `run`.
* execute the script in `prepare` mode to execute `download` action to download hg19 reference genome and pull the `ubuntu` docker image. This step will also check the syntax of scripts and give warning messages if syntax errors are found.
* execute the script in `run` mode to execute all steps.

You can execute a script in different mode using different subcommands
```bash
sos inspect script
sos prepare script
sos run script
```

or using options of the `run` subcommand

```bash
# inspect mode only
sos run -i script   
# inspect and prepare mode only
sos run -p script
# inspect prepare and run mode (default)
sos run script
```

or using the `sos-runner` command

```bash
sos-runner -i script   
sos-runner -p script
sos-runner script
```

### Configuration file

SoS reads a global (`~/.sos/config.yaml`) and a local (`.sos/config.yaml`) configuration files before executing any SoS script. The content of these files are available in the `CONFIG` variable. 

SoS currently support the following configuration variables

* `sos_path` (default to `[]`): A list of directories from which sos will try to locate a script if the script is not in the current directory. For example, if you set `sos_path` to `['~/scripts']`, `sos run myscript.sos` will execute `~/scripts/myscript.sos` if `myscript.sos` does not exist in the current directory. 
* `sos_inspect_timeout` (default to `5`): Time in seconds SoS waits for the completion of a SoS statement or action in `inspect` mode before it terminates the execution
* `sos_download_processes` (default to `5`): Number of download processes to download files specified in action `download`.

The default value of 5 seconds for option `sos_inspect_timeout` is usually good enough but you can set it to a longer time if you are working on a machine with, for example, slow disk access. To change this option, you will need to run

```bash
$ sos config --global --set 'sos_inspect_timeout=10'
```

You can put machine-dependent settings in this file (e.g. password to a MySQL database) to be used by all SoS scripts but please keep in mind that your script will become less portable with these global settings.

### Parallel execution
Logically speaking, for a given script and workflow, SoS will

* Evaluate parameters with either command line input or their default values
* Evaluate the rest of steps in numeric order

Actual execution order depends on step actions, input output options of SoS steps, and option `-j`.
In the sequential execution mode (by default),
all steps are executed one by one with auxiliary steps called when necessary. If a script is written without any step option and
input and output files, it will be executed sequentially even in parallel execution mode (with `-j` option).

If the steps are described with necessary input and output information, steps in SoS workflows can be executed in parallel. The
following figure illustrates the impact input/output options on the execution order of workflows. Note that a step with
unknown `input` (no `input` at present step and no `output` at previous step) can only be executed after all its previous steps
are completed can become bottlenecks of the workflow.

[[/media/workflow.jpg]]
