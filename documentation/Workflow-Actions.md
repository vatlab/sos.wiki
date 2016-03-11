A SoS step can have multiple statements involving multiple **SoS actions**. For example, the following SoS step defines two scripts, execute one of them, and execute another one if the first script fails.

```python
script1 = ' ... '
script2 = ' ... '
if run(script1) != 0:
    run(script2)
```

Here `run` is a SoS-action that executes the specified scripts in a separate process. SoS defines many such actions. All of them

* perform some function that is independent of the SoS running environment
* return 0 if executed successfully
* return 0 directly if the script is run in dryrun mode

### Execute external scripts

The most frequently used actions in SoS are those that execute scripts in different languages. The general interface of these actions is

```python
Action(
	script,
	stdout=None,
	stderr=None,
	interpreter=None,
	workdir=None,
	resource={'ncpu'=1, 'mem'=0},
  )
```

where
* `script`: the script to be executed
* `stdout` and `stderr`: standard output and standard error output of the script. These will be by default
   saved to the runtime directory.
* `interpreter`: command to execute the script. Additional command line options and commands can be used
   to execute the script in background (e.g. `bash {} &`), with additional option (e.g. `python -m module {}`),
   submit jobs (e.g. `cat {} | qsub -N `) or execute the script on another node (e.g. `ssh another bash {}`).
* `workdir`: directory where the command will be executed. Default to current working directory.
* `resource`: a parameter to specify the resource used by the action, which helps the scheduler how to
   execute the step. Without finer control of the resource, each action is assumed to use 1 cpu. If action sets
   `ncpu=4` it will take 4 cpus from the specified `-j` value.

Note that some options might be moved to the step level (e.g. resource). SoS currently defines the following actions:

* `python(script, *args, **kwargs)`
* `python3(script, *args, **kwargs)`
* `run(script, *args, **kwargs)` for the execution of a single shell command
* `bash(script, *args, **kwargs)` bash script
* `R(script, *args, **kwargs)``
* `perl(script, *args, **kwargs)`

It is important to note that SoS prepares (string interpolation etc) scripts and execute them in separate processes without access to the SoS environment. For example, the following SoS step execute some python statements **within** SoS with direct access to SoS variables such as `input`, and with `result` writing directly to the SoS environment, 

```python
[10]
for filename in input:
    with open(filename) as data:
        result = ${input!r} + '.res'
        ....
```

while

```python
[10]
input: group_by='single'

python('''
with open(${input!r}) as data:
   result = ${input!r} + '.res'
   ...
''')

```

composes a Python script for each input file and calls separate Python interpreters to execute them. 

### Utility actions

* ``fail_if()`` Terminate the execution of the pipeline if some condition is not met. This is SoS's version of  CWL's `requirements` feature.

* ``warn_if()`` Give a warning message if some condition is not met.

* ``show_vars()`` display all or specified pipeline variables

* ``check_cmd()`` check the output of command. Used to check the version and/or existence of command.

* ``import_module()`` import system or user-provided module.
