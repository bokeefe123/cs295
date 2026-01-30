FROM ubuntu:latest
RUN apt-get update
RUN apt-get --fix-missing -y install llvm clang 
RUN apt-get --fix-missing -y install vim git python3-pip
RUN pip3 install atheris sympy
RUN mkdir -p /home/student
WORKDIR /home/student
COPY LabFiles LabFiles
#RUN git clone https://github.com/google/fuzzbench.git fuzzbench
