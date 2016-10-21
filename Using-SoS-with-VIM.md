
2. You can make sos your default kernel of qtconsole if you add 

    ```
    c.IPKernelApp.kernel_class =  'pysos.kernel.SoS_Kernel'
    ```
    to `~/.ipython/profile_default/ipython_config.py` . With this setting, you can start a qtconsole with SoS kernel with command

    ```
    jupyter qtconsole
    ```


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

