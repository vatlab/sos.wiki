This documentation is under development.

## Setting up ipython

* Install ipython
* Get a copy of `misc/sos_magic.py` from [github](https://github.com/BoPeng/SOS/blob/master/misc/sos_magic.py) or your local SoS clone.
* Copy `misc/sos_magic.py` to `~/.ipython/extensions/`
* Edit `~/.ipython/profile_default/ipython_config.py` and add `sos_magic` to `c.InteractiveShellApp.extensions`

```python
c.InteractiveShellApp.extensions = [
    'autoreload',
    'sos_magic'
]
```

## Start ipython and try

### Magic `sos`

```ipython
$ ipython
Python 3.5.1 |Anaconda 4.0.0 (x86_64)| (default, Dec  7 2015, 11:24:55) 
Type "copyright", "credits" or "license" for more information.

IPython 4.1.2 -- An enhanced Interactive Python.
?         -> Introduction and overview of IPython's features.
%quickref -> Quick reference.
help      -> Python's own help system.
object?   -> Details about 'object', use 'object??' for extra details.

In [1]: sos a = 100

In [4]: sos 'a + 100 = ${a+100}'
Out[4]: 'a + 100 = 200'
```

Here `sos` is a ipython magic that execute the following SoS (python) expression or statement in SoS namespace. You can also use the full line version `%sos` and cell version `%%sos` as

```ipython
In [5]: %%sos path = ['a.txt', 'b.txt']
   ...: print('${path}')
   ...:


In [7]: %sos '${path}'
Out[7]: 'a.txt b.txt'
```


### Magic `sosdict`

You can get hold of SoS dict using magic `%sosdict`

```ipython
In [9]: d = %sosdict

In [10]: d.keys()
Out[10]: dict_keys(['SOS_FULL_VERSION', 'SoS_Script', 'SoS_Action', 'python', 'actions', 'python3', 'report', 'pandoc', 'sh', 'bash', 'sos_script', 'Rmarkdown', 'path', 'check_R_library', 'interpolate', 'sos_step', 'download', 'sos_executor', 'utils', 'node', 'JavaScript', 'run', 'docker_build', 'warn_if', 'tcsh', 'sos_syntax', 'zsh', 'logger', 'expand_pattern', 'docker_commit', '__builtins__', 'perl', 'sos_run', 'a', 'fail_if', 'ruby', 'get_output', 'R', 'signature', 'csh', 'execute_script', 'pattern', 'b', 'check_command', 'sos_eval'])
```

### Magic `sospaste`

If you have some text copied to the clipboad, you can execute using magic `%sospaste`

For example, if I have the following text

```python
a  = '100'
b = '${a*5}'
```

selected, I can in ipython do

```ipython
In [11]: sospaste

In [12]: sos b
Out[12]: '100100100100100'

```

### Execute SoS steps and workflows


