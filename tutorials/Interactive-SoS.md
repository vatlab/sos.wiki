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

### Execute SoS steps and workflows

