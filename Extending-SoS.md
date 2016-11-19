SoS can be extended to support data exchange between SoS and new languages and Jupyter kernels, preview of files in additional formats, and the execution of additional actions. This document describes how to extend SoS with these additional features.

## entry_points

**entry points** allows external modules to register their features in the file system so that another package can access them. It can be confusing from first sight but [this stack overflow ticket]http://stackoverflow.com/questions/774824/explain-python-entry-points] explains it quite well and one of the users went ahead and created [a project](https://github.com/RichardBronosky/entrypoint_demo demonstrates) to demonstrate how this feature works.

Basically, the magic happens in `setup.py` of your packages where you use option `entry_points` to specify features your package provides and option `extras_require` to specify additional dependent packages. For example, the following options are used by the `sos-R` package to provide support for the R language.

```
    entry_points={
		'sos-language': [
			'R = sos-R.kernel:sos_R [R]',
		]
	},
    extras_require = {
        'R': ['feather', 'pandas', 'numpy']
    }
```

With the installation of the `sos-R` package, `sos` would be able to obtain a class `sos-R` from module `sos-R.kernel`, and use it to work with the `R` language.

## Support for a language.

SoS needs to know a few things before it can support a language properly,

1. The Jupyter kernel this language uses to work with Jupyer, which is a `ir` kernel for language `R`.
2. How to translate a Python object to a **similar** object in this language
3. How to translate an object in this language to a **similar** object in Python.

It is important to understand that, instead of providing object that is native to the **sender** language (e.g. use [`rpy2`](http://rpy2.bitbucket.org/) to wrap R object in Python), SoS tries to provide object that is native to the **recipient** language. That is to say, although objects

```
a = 1
b = c(1, 2)
```

are of the same type `numeric` in R, they are translated to Python in different types

```
a = 1
b = [1, 2]
```

To support a new language, you will need to write a Python package that defines a class, say `mylanguage`, that provides the following attributes:

1. `kernel_name`: name of the kernel the language uses
2. `init_statements': a statement that will be executed by the sub-kernel when the kernel starts. This statement usually defines functions to convert object to Python.
3. `repr_of_py_obj': a function that represents a Python object in the language format. It accepts a name and a Python object, and should return a name and a string. The string will be executed by the **sub-kernel** to construct the object in subkernel.
   
    For example, to send a Python object `b = [1, 2]` to `R` (magic `%get`, SoS will

    1. call `repr_of_py_obj('b', b)`
    2. retrieve return value `('b', 'b <- c(1, 2)')`
    3. execute the returned expression in the subkernel to create variable `b` in it.

    Note that the function `repr_of_py_obj` can change the variable name because a valid variable name in Python might not be a valid variable name in another language. The function should return the new name to let SoS know that an object with a different name is created in the subkernel.

4. `py_repr_of_obj`: a function that represents an object in the subkernel in Python format. It accepts a name in the subkernel and returns a new name, and a statement in the subkernel language. 

5. `py_from_repr_of_obj`: a function that creates Python objects from the python expression of the objects. 

    For example, to send a `R` object `b <- c(1, 2)` from subkernel to `SoS` (magic `%put`), SoS will

    1. call `py_repr_of_obj('b')` to obtain a statement, which in this case is something like `py.repr(b)`
    2. execute the returned statement in the subkernel
    3. retrieve return value from the subkernel, which can be something like `[1] "b = [1, 2]"`. As you can see, because SoS has no control over how the subkernel returns a string, some further processing is needed.
    4. call `py_from_repr_of_obj` to process the returned value to get a dictionary `{'b': [1, 2]}`, which will then be merged to the SoS dictionary.



