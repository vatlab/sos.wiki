This documentation is under development.

## Setting up ipython

* Install ipython
* Get a copy of `misc/sos_magic.py` from [github](https://github.com/BoPeng/SOS/blob/master/misc/sos_magic.py) or your local SoS clone.
* Copy `misc/sos_magic.py` to `~/.ipython/extensions/`
* Load the extension using command `%load_ext sos_magic` after ipython starts. It is highly recommended that you edit `~/.ipython/profile_default/ipython_config.py` and add `sos_magic` to `c.InteractiveShellApp.extensions` so that the extension is loaded automatically. 

## SoS ipython magics

### Magic `sos`

```shell
$ ipython --no-banner

In [1]: sos a = 100

In [2]: sos 'a + 100 = ${a+100}'
Out[2]: 'a + 100 = 200'
```

Here `sos` is a ipython magic that execute the following SoS (python) expression or statement in SoS namespace. You can also use the full line version `%sos` and cell version `%%sos` as

```python
In [3]: %%sos
   ...: path=['a.txt', 'b.txt']
   ...: print('${path!r,}')
   ...: 
'a.txt','b.txt'
```


### Magic `sosdict`

You can get hold of SoS dict using magic `%sosdict`

```python
In [4]: d = %sosdict

In [5]: d.keys()
Out[5]: dict_keys(['python', 'SOS_FULL_VERSION', 'SoS_Action', 'tcsh', 'sos_step', 'execute_script', 'interpolate', 'SoS_Script', 'pandoc', 'get_output', 'download', 'utils', 'Rmarkdown', 'pattern', 'warn_if', 'R', 'bash', 'run', 'JavaScript', 'csh', 'signature', 'check_R_library', 'sh', 'ruby', 'path', 'logger', 'python3', 'sos_script', 'report', 'fail_if', 'node', 'expand_pattern', 'a', 'sos_executor', 'sos_eval', 'actions', 'zsh', 'sos_run', 'docker_build', 'docker_commit', 'perl', 'sos_syntax', 'check_command'])
```

### Magic `sospaste`

If you have some text copied to the clipboad, you can execute using magic `%sospaste`

For example, if I have the following text

```python
a  = '100'
b = '${a*5}'
```

selected, I can in ipython do

```python
In [6]: sospaste

In [7]: sos b
Out[7]: '100100100100100'

```

### Magic `sosrun`, `sosrunpaste`, and `sosreset`

Now you are working on a script and would like to run it interactively to debug it. Suppose the script is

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

```
In [3]: %%sosrun
   ...: resource   = '~/resources'
   ...: ref_genome = '${resource}/hg19'
   ...: 

WARNING: No SoS step is defined. Execute as statements.
```

The statements are executed as statements, so you can check the result using

```
In [2]: sos ref_genome
Out[2]: '~/resources/hg19'
```

An easier way to execute selected text is to use magic `sosrunpaste`

```python
In [3]: sosrunpaste
resource   = '~/resources'
ref_genome = '${resource}/hg19'

## -- End pasted text --
WARNING: No SoS step is defined. Execute as statements.
```

Now we select the global definition and the parameters section and execute it

```python
In [4]: sosrunpaste
resource   = '~/resources'
ref_genome = '${resource}/hg19'

[parameters]
rep = 5


## -- End pasted text --

In [5]: sos rep
Out[5]: 5
```

We can see the default parameter is passed. SoS/iPython allows you to pass parameters from the magic line, namely the line after the magic word. For example,

```
In [6]: sosrunpaste --rep 10
resource   = '~/resources'
ref_genome = '${resource}/hg19'

[parameters]
rep = 5


## -- End pasted text --

In [2]: %sos rep
Out[2]: 10
```

This method also allows you to pass workflow name, and other options `-d` (dryrun), `-p` (prepare), `-f` (force) that you would usually pass from command line.

Now, let us continue, you select the next step and see a big block of errors 

```python
In [3]: sosrunpaste 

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
In [4]: cat .sos/default_1.py
import time
print('sleep {} seconds.'.format(_seq))
time.sleep(_seq)
```

And you realize that `_seq` is not defined and we will need to use `${_rep}` for string interpolation. You make some changes to the script and run

```python
In [5]: sosrunpaste -p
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

Here we run the script in preparation mode (`-p`), which checks the syntax of the python script but does not really run it. To run the step, 

```python
In [6]: sosrunpaste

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

Using this method, you can execute your SoS script step by step and make sure everything works, before you execute it from a command line. During this process, if you think the SoS environment (dictionary) is messed up, you can use magic `%sosreset` to reset the dictionary and start from the beginning.

```
In [7]: sosreset
```
