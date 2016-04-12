This documentation is under development.

## What is docker and why it is helpful

This is a big question to answer but in essence you can think docker containers as virtual machines with applications but without the bulky OS part, 
or applications with stripped down OSes. Docker contains are much more lightweight than virtual machines because all docker containers share the
same core OS and related containers (e.g. different applications derived from the same CentOS or Ubuntu OS) share the same base container. Please
refer to the [docker website](https://www.docker.com/) and/or many youtube videos on docker.

The reason why docker is very helpful in building (bioinformatics) pipelines are that 

1. Applications are encapsulated in docker containers so that they do not interfere with the underlying OS, and with other applications. For example, 
  we can run a workflow with applications that based on different versions of Python2 and Python 3 without having to install them locally and calling
  the correct version of Python, because all applications use the specific version of Python and required libraries and tools inside their own container.

2. Workflows will be more stable and reproducible because unlike a local installation of Python that can be affected by other software and upgrades
  of python, Docker containers are stable and will not change.

3. The same docker containers can be executed on different OS (e.g. various version of Linux, MacOSX etc) so your workflow built on a Mac OS workstation
  can be executed on a cluster environment. 

There are of course some complexity in the use of docker but SoS has made it extremely easy to use docker in your workflows. 

## Installing and configuring docker

Docker is relatively new and is evolving very fast. It is crucial for you to install the latest version from [docker website](https://www.docker.com/).
This website provides very detailed step by step instruction and you should have no problem installing docker on your machine. 

After installation, you should be able to start a docker terminal (On Mac, it is called *Docker QuickStart Terminal*) and run command

```
docker run hello-world
```

as suggested by the documentation. 

If you are using a Mac machine, docker machines are executed under a VirtualBox virtual machine. This has two very important implications:

### Access folders outside of `/Users` (Mac)

The docker daemon cannot see anything outside of `/Users` so if your data resides in a large volume outside of `/Users`, you will not be able to access it from
inside a docker container and access it. This can be very frustrating because Mac OS X's boot disk is usually very small so all important data likely reside
in separate volumes under `/Volumes`.

Before docker adds support to share directories other than `/Users`, you have two options

1. Mount the disks under `/Users`. MacOSX is not flexible enough to allow you to create hard link or mount the volume under `/Users` automatically but 
  you can mount the disks manually using command line.

  * Record the name (`/dev/disk??`) of large volume by running command `mount`, and unmount the drive.
  * run command `sudo mount -t hfs /dev/disk6 /Users/username/bigdisk` to mount the disk manually. 


2. Add the volume to Virtual Box using the following command

```bash
VBoxManage sharedfolder add "${DOCKER_MACHINE_NAME}" --name Volumes --hostpath /Volumes --automount
```

and after docker is started, mount the volumes to the docker machine

```bash
docker-machine ssh "${DOCKER_MACHINE_NAME}" 'sudo mkdir -p /Volumes ; sudo  mount -t vboxsf Volumes /Volumes'
```

You will have to re-mount the volume under `/Users` each time after a reboot for option1, and re-mount `/Volumes` to docker machine each time docker is restarted. 
You might be able to find some way to automate this though.


### Using more than 2G of memory (Mac)

Unlike under linux for which the docker command can use all the memory of the host machine, the Virtual Box virtual machine has a fixed amount
of memory and you will find the default memory size of the virtual machine (2G) very limiting if you are running any serious bioinformatics
command. To fix this problem, you will have to run

```
docker-machine stop
docker-machine rm default
docker-machine create -d virtualbox --virtualbox-memory 30000 default
# test the new configuration
# start docker quickstart terminal
docker run -it ubuntu
top
```

Here I am allocating 30G of RAM but you can set it to a larger or smaller number depending on your host machine configuration. This needs to be done only once
after docker installation.

## Running a workflow with docker

## Building a docker image

## Writing a workflow with docker support
