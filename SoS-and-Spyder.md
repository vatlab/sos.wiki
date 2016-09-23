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