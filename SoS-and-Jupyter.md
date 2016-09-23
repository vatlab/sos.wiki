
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

* `!any-shell-command` such as `!ls` and `!pwd`

   If any other command is enterred after `!`, sos will treat the rest of the line as a shell command and execute it. Only single-line commands are supported.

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

