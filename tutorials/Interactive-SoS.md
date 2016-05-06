# Using SoS with ipython and jupyter notebook

There are two ways to use SoS with ipython and ipython (now called jupyter) notebook.

The first method uses sos as a plugin to the ipython interactive python shell, through a system called ipython magic. Under this system, you can enter any python statement (independent of SoS), magics (for example the execution of shell commands through shell magic), and interact with SoS through SoS ipython magic. This hybrid system offers great flexibility and can be very handy for the debugging of SoS scripts.

The second method is based on a SoS kernel in which everything is treated as SoS statement or directive. Some SoS magics are provided for convenience but they are handled by SoS, not ipython. You can use the sos kernel through a console (e.g. `ipython console --kernel sos` or `ipython qtconsole --kernel sos`) but it is much more convenient to use the kernel in Jupyter notebook with a web interface from which you can edit and debug SoS scripts, and save the result in Jupyter notebook (`.ipynb` files) or sos format. 

## Setting up ipython

* Install ipython
* Get a copy of `misc/sos_magic.py` from [github](https://github.com/BoPeng/SOS/blob/master/misc/sos_magic.py) or your local SoS clone.
* Copy `misc/sos_magic.py` to `~/.ipython/extensions/`
* Load the extension using command `%load_ext sos_magic` after ipython starts. It is highly recommended that you edit `~/.ipython/profile_default/ipython_config.py` and add `sos_magic` to `c.InteractiveShellApp.extensions` so that the extension is loaded automatically. 

## SoS ipython magics

### Magic `sosdict`

Let us starts with the basic. When you start an `ipython` interactive shell through `ipython` command or [ipython/Jupyter notebook](https://ipython.org/notebook.html), you are give a cell that you can enter python expression or statements, or iPython magic. There are two kinds of magics

* **Line magic** that starts with `%` or starts at the beginning of line without `%` if `automagic` is set to `True` (default). Line magic takes the words after it as parameter.
* **Cell magic** that starts with `%%` that takes both the words and lines after the magic word.

If the `sos_magic` extension is loaded, it already has a SoS dictionary. You can get the dictionary using line magic `%sosdict`, for example

```python
In [1]: sosdict
Out[1]: {}
``` 

The dictionary is empty because we have not assigned anything to it. Let us run a sos statement

```python
In [2]: sos a = 1

In [3]: sosdict
Out[3]: {'a': 1}
```
and you can see the sos dictionary contains one item. There are other usages of the `%sosdict` magic, you can get the dictionary by assigning the dictionary to a variable

```python
In [4]: d = %sosdict

In [5]: d.keys()
Out[5]: dict_keys(['a'])
```

You can get the keys of the dictionary easier using

```python
In [6]: %sosdict keys
Out[6]: {'a'}
```

If after a while you would like to reset the dictionary and run a SoS script from fresh, you can reset the dictionary using option `reset`

```python
In [7]: sosdict reset

In [8]: sosdict
Out[8]: {}
```

The SoS dictionary actually contains other items such as all the SoS actions and functions. If you would like to see all of them, use option `all`. For example,

```python
In [9]: sosdict keys all
Out[9]: dict_keys(['sos_run', 'bash', 'interpolate', 'sos_syntax', 'signature', 'R',
'check_R_library', 'docker_commit', 'Rmarkdown', 'check_command', 'utils', 'python',
'report', 'sh', 'logger', 'get_output', 'warn_if', 'python3', 'sos_step', 'node', 
'ruby', 'tcsh', 'sos_script', 'execute_script', 'csh', 'run', 'pattern', 'sos_eval',
'perl', 'pandoc', 'JavaScript', 'actions', 'expand_pattern', 'SoS_Script', 
'docker_build', 'SoS_Action', '__interactive__', 'SOS_FULL_VERSION', 'fail_if',
'zsh', 'download', '__builtins__', 'sos_executor'])
```

### Magic `sos`

Magic `sos` can be either a line magic or cell magic. Using `sos` as a line magic, it simply executes the SoS (python) expression or statement in SoS. For example,


```python
In [5]: sos a=10

In [6]: sos 'a + 100 = ${a+100}'
Out[6]: 'a + 100 = 110'

In [7]: sos b=['file1.txt', 'file2.txt']

In [8]: sos '${b!r,}'
Out[8]: "'file1.txt','file2.txt'"
```

If you would like to execute multi-line SoS statements or scripts, you will need to use the magic in cell mode (with `%%` prefix), for example,

```python
In [9]: %%sos
run:
    echo "something"
   ....: 
something
```
runs a shell script within iPython. Similarly, you can run arbitrary shell, R, perl, python code in ipython/SoS, with string interpolation.

You can also input one or more SoS steps and run the workflow

```python
In [10]: %%sos
   ...: resource   = '~/resources'
   ...: ref_genome = '${resource}/hg19'
   ...: [parameters]
   ...: rep = 5
   ...: 

```

Here a SoS script with a parameter section is executed, but without parameter. The `%%sos` cell magic allows you to pass command line arguments after `%%sos`, for example,

```python
In [11]: %%sos --rep 3
resource   = '~/resources'
ref_genome = '${resource}/hg19'
[parameters]
rep = 5
   ...: 
WARNING: readonly variable rep is changed from 5 to 3

In [12]: sos rep
Out[12]: 3
```

Here SoS executes the script but complains that a readonly variable `rep` is changed (which is set by a previous run).  This would cause the script to fail in command line but is allowed in interactive mode where changes to the script is expected. 

### Magic `sospaste`

You will soon notice a problem with the cell magic `%%sos` in that it does not accept blank new lines, which is problematic for large piece of code. In this case, you can use line magic `%sospaste` to read the content directly from clipboard. Using the same example, you can select the text (with newline), and run

```python
In [5]: sospaste --rep 4
resource   = '~/resources'
ref_genome = '${resource}/hg19'

[parameters]
rep = 5
## -- End pasted text --
WARNING: readonly variable rep is changed from 3 to 4
```

This is the most convenient way to execute pieces of SoS script in iPython and is used most frequently.

### A complete example

Suppose you are working on a script

```python
resource   = '~/resources'
ref_genome = '${resource}/hg19'

[parameters]
rep = 5

[1]
print(rep)
seq = range(rep)
input:  for_each='seq'

python:
  import time
  print('sleep {} seconds.'.format(_seq))
  time.sleep(_seq)
```

To check the global definition, you can copy and paste the definitions to ipython as

```python
In [1]: %%sos
   ...: resource   = '~/resources'
   ...: ref_genome = '${resource}/hg19'
   ...: 

```

The statements are executed and you can check the result using

```python
In [2]: sos ref_genome
Out[2]: '~/resources/hg19'
```

Now we select the global definition and the parameters section and execute it

```python
In [3]: sospaste
resource   = '~/resources'
ref_genome = '${resource}/hg19'

[parameters]
rep = 5
## -- End pasted text --

In [4]: sos rep
Out[4]: 5
```

We can see the default parameter is passed. If you want, you can set the parameter to 10,

```python
In [5]: sospaste --rep 10
resource   = '~/resources'
ref_genome = '${resource}/hg19'

[parameters]
rep = 5
## -- End pasted text --
WARNING: readonly variable rep is changed from 5 to 10

In [6]: sos rep
Out[6]: 10
```

Now, let us continue, select the next step, run `sospaste` and ....  a big block of errors! 

```python
In [7]: sospaste 

[1]
print(rep)
seq = range(rep)
input:  for_each='seq'

python:
  import time
  print('sleep {} seconds.'.format(_seq))
  time.sleep(_seq)
## -- End pasted text --
INFO: Execute default_1: 
10
INFO: input:   []
Traceback (most recent call last):
  File "/var/folders/ys/gnzk0qbx5wbdgm531v82xxljv5yqy8/T/tmpm5g6f7k7.py", line 2, in <module>
    print('sleep {} seconds.'.format(_seq))
NameError: name '_seq' is not defined
---------------------------------------------------------------------------
RuntimeError                              Traceback (most recent call last)
<ipython-input-3-afd5a76759ed> in <module>()
----> 1 get_ipython().magic('sosrunpaste ')

---- IGNORED -----

RuntimeError: Failed to execute process
"python(r'''import time
print('sleep {} seconds.'.format(_seq))
time.sleep(_seq)
''')
"
Failed to execute script. The script is saved to .sos/default_1.py. Please use command "python .sos/default_1.py" under /Users/bpeng1/SOS to test it.
```

Here 10 is printed so `rep` is valid. This means the `rep` we set last time is available and correct, then what might be the problem? Let us see what is saved in `.sos/default_1.py` using a bit magic of ipython

```python
In [8]: cat .sos/default_1.py
import time
print('sleep {} seconds.'.format(_seq))
time.sleep(_seq)
```

The error seems to be obvious, we need to use `${_rep}` for the value to be passed through string interpolation. Let us make some changes to the script, selct and run `sospaste` again:

```python
In [9]: sospaste -p
[1]
print(rep)
seq = range(rep)
input:  for_each='seq'

python:
  import time
  print('sleep ${_seq} seconds.')
  time.sleep(${_seq})
## -- End pasted text --
10
```

This time we run the script in preparation mode (`-p`), which checks the syntax of the python script but does not really run it. To run the step, execute `sospaste` again without option

```python
In [10]: sospaste

[1]
print(rep)
seq = range(rep)
input:  for_each='seq'

python:
  import time
  print('sleep ${_seq} seconds.')
  time.sleep(${_seq})
## -- End pasted text --
INFO: Execute default_1: 
10
INFO: input:   []
sleep 0 seconds.
sleep 1 seconds.
sleep 2 seconds.
sleep 3 seconds.
sleep 4 seconds.
sleep 5 seconds.
sleep 6 seconds.
sleep 7 seconds.
sleep 8 seconds.
sleep 9 seconds.
```

Using this method, you can execute your SoS script step by step and make sure everything works, before you execute it from a command line. 
