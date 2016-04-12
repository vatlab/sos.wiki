This documentation is under development.

## What is docker and why it is helpful

This is a big question to ask but in essence you can think docker containers as virtual machines with applications but 

## Installing docker

## Docker machine configuration

If you are using a Mac machine, docker machines are executed under a VirtualBox virtual machine. This has two very important implications:

### Docker volumes (Mac)

The docker daemon cannot see anything outside of `/User` so if your data resides in a large volume outside of '/User`, you will not be able to mount it inside a docker container and access it. This is very frustrating because Mac OSX is not flexible enough to allow you to create hard link or mount the volume under `/Users' automatically. My solution is to

* Unmount the big drive but remember is name by checking the output of command `mount`. 
* If the disk is called `/dev/disk6`, run command

```bash
sudo mount -t hfs /dev/disk6 /Users/username/bigdisk
```

You will have to do this each time when you reboot your machine because MacOSX will automatically mount your `/dev/disk6` to `/Volumes`.

### Memory of docker machine (Mac)

Unlike under linux for which the docker command can use all the memory of the host machine, the Virtual Box virtual machine has a fixed amount of memory and you will find the default memory size of the virtual machine (2G) very limiting if you are running any serious bioinformatics command. To fix this problem, you will have to run

```
docker-machine stop
docker-machine rm default
docker-machine create -d virtualbox --virtualbox-memory 30000 default
# test the new configuration
# start docker quickstart terminal
docker run -it ubuntu
top
```

Here I am allocating 30G of RAM but you can set it to a larger or smaller number depending on your host machine configuration.