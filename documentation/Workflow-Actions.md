A SoS step can have multiple statements involving multiple **SoS actions**. For example, the following SoS step defines two scripts,
execute one of them, and execute another one if the first script fails.

```python
script1 = ' ... '
script2 = ' ... '
try:
  run(script1)
except RuntimeError:
  run(script2)
```

Here `run` is a SoS-action that executes the specified scripts in a separate process. SoS defines many such actions, the biggest difference between SoS actions
and regular Python function is that they can behave differntly in different running mode. For example, most actions return 0 directly is the script is
run in dryrun mode. This allows the script to be executed to check for errors and running environment.

## Execute external scripts

The most frequently used actions in SoS are those that execute scripts in different languages. These include 

* `python(script, *args, **kwargs)`
* `python3(script, *args, **kwargs)`
* `run(script, *args, **kwargs)` for the execution of a single shell command
* `bash(script, *args, **kwargs)` bash script
* `R(script, *args, **kwargs)``
* `perl(script, *args, **kwargs)`

It is important to note that SoS prepares (string interpolation etc) scripts and execute them in separate processes without access to the 
SoS environment. For example, the following SoS step execute some python statements **within** SoS with direct access to SoS variables 
such as `input`, and with `result` writing directly to the SoS environment, 

```python
[10]
for filename in input:
    with open(filename) as data:
        result = filename + '.res'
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

## Utility actions

The following functions generate an error or produce an error after certain condition is met. These actions are designed
to work in both dyrun and run mode so that they can be used to check user input or running environment in dryrun mode.

For example, if a script contains step

```python
[100]
check_command('tophat')
run('tophat ...')
```

Command 'sos run script -d' would fail if command `tophat` does not exist, but will proceed without actually running
the `tophat ...` command.


* ``fail_if()`` Terminate the execution of the pipeline if some condition is not met. This is SoS's version of  CWL's `requirements` feature.

* ``warn_if()`` Give a warning message if some condition is not met.

* ``check_command()`` check the output of command. Used to check the version and/or existence of command.

