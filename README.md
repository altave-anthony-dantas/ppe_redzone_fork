# ForkliftPPERedZone

## Installation using Makefile

### Dependencies

- Ubuntu 20.04 LTS
- uv

### Description

Makefile installation aims to be as simple as possible. 

Having all dependencies installed, execute the command ```make install ``` on terminal having the root folder as the current working directory.

The ```make install ``` have some useful flags to customize some steps on installation. By default, it is gonna be installed pyenv with python 3.12.2, all applcation dependencies and development dependencies.

In case, some custom install is needed, follow the available flags:

- **DEV** (default: **true**): install development dependencies.

### Environments Variables

Export or include the following environments variable into a .env file:

**DESCRIBE ENVIRONMENT VARIABLES NEEDED**

### Tests

Run the command ```make test``` for performing tests.
