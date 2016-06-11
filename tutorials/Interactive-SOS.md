There are two ways to use SoS with [ipython](https://ipython.org/) and [Jupyter](http://jupyter.org/) (formerly ipython notebook).

The first method uses sos as a plugin to the **ipython interactive python shell** or **jupyter notebook with python kernel** (with a web interface), through a system called **ipython magic**. Under this system, you can enter any python statement (independent of SoS), magics (for example the execution of shell commands through shell magic), and interact with SoS through SoS ipython magic. This hybrid system offers great flexibility and can be very handy for the debugging of SoS scripts.

The second method is based on a **SoS kernel** in which everything is treated as SoS statement or directive. Some SoS magics are provided for convenience but they are handled by SoS, not ipython. You can use the sos kernel through a ipython console (e.g. `ipython console --kernel sos` or `ipython qtconsole --kernel sos`) but it is usually more convenient to use the kernel in **Jupyter notebook**  from which you can edit and debug SoS scripts, and save the result in Jupyter notebook (`.ipynb` files) or sos format. 

Both methods have their advantages and disadvantages but generally speaking the first method is suitable for (advanced) users who work directly with SoS scripts and use ipython for debugging purposes, and the second method is suitable for users who work with Jupyter notebook to create simple workflows with embedded outputs. 

## Using SoS with ipython

### Setting up ipython

sos magic is installed by default when you install sos. A profile has been created for you so that you can use it by command

```
ipython --profile sos 
```

You can slso load the extension using command `%load_ext sos_magic` after ipython starts in its default profile, or edit `~/.ipython/profile_default/ipython_config.py` and add `sos_magic` to `c.InteractiveShellApp.extensions` so that the extension is loaded automatically to your default profile. The latter is useful if you would like to use the ipython mode in Jupyter notebook (```jupyter notebook``` and select python as your kernel).

### SoS ipython magics

#### Magic `sosdict`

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

#### Magic `sos`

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
runs a shell script within iPython. Similarly, you can run arbitrary shell, R, perl, python code in ipython/SoS, with string interpolation. Note that ipython already has a magic called [`%%script`](https://ipython.org/ipython-doc/3/interactive/magics.html) that allows you to execute scripts in a cell. The difference here is that SoS process passed script with string interpolation before executing it.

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

#### Magic `sospaste`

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

#### Magic `sosset`

If you are tired of entering certain SoS options after magic `%%sos` or `%sospaste`, you can set these options persistently using magic `sosset`. For example, if you set

```
sosset -p
```

a transcription will be printed after all commands executed by `%%sos` and `%sospaste` (namely with string interpolation expanded). If you do not want the SoS kernel to actually execute anything, you can set

```
sosset -i -p
```

to running sos in `inspection` mode. This allows you to use ipython to interpret SoS script, for debugging, and for pasting expanded scripts to other programs such as RStudio for debugging.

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

# IGNORED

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


## Using SoS with Jupyter notebook

### Installing the SoS kernel

The SoS installation process will install a SoS kernel by default. To verify if you have the sos kernel installed, type

```
$ jupyter kernelspec list
Available kernels:
  python3    /Users/bpeng1/bin/anaconda/lib/python3.5/site-packages/ipykernel/resources
  sos        /usr/local/share/jupyter/kernels/sos
```
and check if you have `sos` listed as one of the kernels. If not, try to re-install SoS using `pip3 install sos --upgrade` or clone SoS locally and run `python setup.py install`. At the end of the installation process, you should see

```
IPython kernel named "sos" is installed.
```

If the kernel is installed, fire Jupyter using command

```
$ jupyter notebook
```

from the `New` button to the top right corner, select `SoS`, and create a SoS notebook.

### Creating a SoS Jupyter notebook

You can enter SoS expression and statement in Jupyter notebook, or you can convert an existing SoS script to the `.ipynb` format using command

```
$ sos convert myscript.sos --notebook myscript.ipynb
```

and open the resulting notebook from the web interface. Each section of the script will be converted to a code block of Jupyter notebook.

### Using the SoS kernel

You can enter any SoS expression and statements in a Jupyter notebook but each cell needs to be a valid SoS script. That is to say, 

* You can enter any Python expression and statements. For example, you can write pieces of SoS code

    ```python
    res_path = '/path/to/resource'
    ref_genome = '${res_path}/hg19'
    ```
    and evaluate them.

* You can enter any SoS actions in function or script format. For example, you can execute a shell script using

    ```python
    run:
        echo Reference genome is located at ${ref_genome}
    ```

* You can create markdown cells to document your workflow. They cannot be rendered in Jupyter notebook because Jupyter does not accept string interpolation for markdown cells. These cells will be saved as reports if you save notebook in .sos format.

* Enter complete SoS steps with or without headers. Section headers are usually ignored because the cells are executed interactively regardless of the specified step indexes. 

### SOS Magics

In addition to SoS statements, you can use a few SoS magics in Jupyter notebook. They are similar to ipython sos magics but the syntax are a bit different. More specifically,

* `%dict [reset|keys|all]` 

  The `%dict` magic lists or rests the content of SoS dict. Option `reset` resets the dictionary, `keys` lists the keys instead of keys and values, and option `all` lists all content of the SoS dict, including SoS functions.

* `%run [workflow] [command-options] [workflow-options]`

  The `%sos` magic allows you to specify the workflow to execute (if your notebook contains multiple workflows, which is discouraged), command line options such as `-p` (prepare), `-f` (force, ignore signature), `-v` (verbosity), and workflow-options for a `parameters` section.

* `%paste [workflow] [command-options] [workflow-options]`

  This magic is used only for SoS kernel on a console (e.g. `ipython qtconsole --kernel sos`) where you can grab and execute content from the clipboard.

* `%set command-options`

  The `%set` magic sets a persistent sos options so you do not have to enter them each time after `%run` or `%paste`. For example, if you set `%set -i`, you can execute the whole notebook in inspection mode.

* `%with kernel`, `%use kernel` and `%restart kernel`

   This magic sets an alternative jupyter kernel to which expanded code (with string interpolation) will be sent. Kernel specified by `%with kernel` will be reset as soon as the cell is executed whereas kernel set by `%use kernel` will be persistent, affecting all subsequent input, including text pasted using magic `%paste`. `%restart` specified kernel without affecting the current kernel choice. This option allows you to debug script in particular language (e.g. `R`) by switching to the Jupyter kernel of that language. You will of course need to install the kernel before using it. 

   `kernel` can be any [Jupyter supported kernels](https://github.com/ipython/ipython/wiki/IPython-kernels-for-other-languages). In particular, you can use `ir` for R kernel (alias `R` is also acceptable), `python3` for python3, `iperl` for perl, `bash` for bash. Please refer to [IRKernel](https://github.com/IRkernel/IRkernel) for instructions on how to install the `ir` kernel for `R`.

* `%cd`

   Change current working directory to specified directory. This magic currently does not support special syntax of the `%cd` magic of ipython.

* `%any-shell-command` such as `%ls` and `%pwd`

   If any other command is enterred after `%`, sos will treat the rest of the line as a shell command and execute it. Only single-line commands are supported.

### Convert `.ipynb` files to `.sos`

You can save the notebook to a SoS script using `File` -> `Download As` -> `SoS`, or using command

```
$ sos convert myscript.ipynb --sos myscript.sos
```

The conversion process will strip all results (which can be useful if you would like to version control your notebook without results) but keep cell information and SoS magics. However, **SoS files converted from Jupyter notebook cannot be executed by the `sos` command if they contain SoS magics such as `%use R`** because of non-interactive execution of SoS steps and more rigorous structure required for SoS scripts. You will generally need to 

1. Remove `%` magic from the notebook and replace cells with

    ```
    %with R
      R code
    ```
    to
    ```
    R:
      R code
    ```
    The latter quires the `R code` to be self-contained and does not require definitions from other cells.

2. Add section headers such as `[10]`, and `[human_10]` to the SoS steps if they are executed separately. 

These can be done either in Jupyter notebook or a text editor. Note that Jupyter notebooks converted from a working `.sos` file already have these features so they will work just fine if you convert back from Jupyter notebook, and you can keep your Jupyter notebook executable in batch mode by removing `%` magics after using them for debug, and use section headers for different steps.

## Using SoS with vim and ipython

If you are a vim (gvim/mvim) user, you might want to use SoS with vim and ipython so that you can send your lines directly to ipython. This section give you a quick tutorial on how to set it up and use it.

* SoS

    Install SoS with the sos kernel and vim-sos plugins. 
    ```
    pip install sos
    ```
    Because you are sending text directly from vim to ipython, you will need to use the sos kernel instead of the ipython sos magic. Use command
    ```
    jupyter kernelspec list
    ```
    to verify if the sos kernel is installed.

* ipython/jupyter

   Make sure that ipython is install for **both the system python and the python you are using**. If you are using another distribution of python (e.g. anaconda python), you might have to do something like

    ```
    # if you do not have system pip but have system easy_install
    /usr/bin/easy_install pip   
    /usr/local/bin/pip install ipython notebook
    ```
    for system python, and
    ```
    pip install ipython
    ```
    for your default python. Then, you can start an ipython console with sos kernel using command
    ```
    ipython qtconsole --kernel sos
    ```
    Running the command in the background does not seem to work.

* Vim/Gvim/Mvim
   
    Edit your `~/.vimrc` (or `~/.gvimrc) and make sure you have something like the following:
    ```
    autocmd BufNewFile,BufRead *.sos set filetype=sos
    syntax on
    filetype plugin on
    ```
    This instructs vim to look for the plugin in the sos-created `ftplugin/sos` folder when a file with type `sos` is loaded.

With SoS, iPython/Jupter, and vim configured, you can now open a `.sos` file, and enter 
```
:IPython
```
This will connect your vim to the qtconsole you just opened. You can enter commands in the qtconsole directly, or use `Shift-Enter` (or `Ctrl-S`) to send current line or selection to the ipython SoS kernel. In addition to SoS code, you could send pieces of R or shell scripts (or other languge) to sub-kernels of SoS, by using `%use R`, `%use python`, etc. SoS will expand the text (string interpolated) before they are sent to these kernels.

## Using SoS with spyder

spyder is a Python GUI that works well with ipython, and therefore SoS if you configure it properly. Spyder should be readily available if you use Anaconda python, or you can install spyder according to instructions on the [spyder website](https://pythonhosted.org/spyder/).

Therefore two ways to use spyder with SoS:

1. Connect spyder to an existing qtconsole with sos kernel

    * Start a qtconsole with sos kernel using command `jupyter qtconsole --kernel sos`
    * Record connection file id from command line, or by running `%connect_info` from the console if you cannot find it.
    * Start `spyder`, select `consoles` -> `Connect an existing kernel`. Put connection id and connect.

2. Make sos your default kernel by adding 

    ```
    c.IPKernelApp.kernel_class =  'pysos.kernel.SoS_Kernel'
    ```
    to `~/.ipython/profile_default/ipython_config.py` . You can then start `spyder` and use spyder as usual.

You can open and edit `.sos` files within spyder, and second pieces of SoS code to the embedded console. This makes `spyder` an excellent GUI for SoS.

## More notes:

1. Installing [imagemagick](http://www.imagemagick.org/script/index.php) and python package [`wand`](http://docs.wand-py.org/en/0.4.2/) helps SoS preview more image types. Please install imagemagick if some files cannot be previewed on your system.

2. You can make sos your default kernel of qtconsole if you add 

    ```
    c.IPKernelApp.kernel_class =  'pysos.kernel.SoS_Kernel'
    ```
    to `~/.ipython/profile_default/ipython_config.py` . With this setting, you can start a qtconsole with SoS kernel with command

    ```
    jupyter qtconsole
    ```